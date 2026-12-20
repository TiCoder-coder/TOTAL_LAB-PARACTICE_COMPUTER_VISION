"""Shared Training Engine.

One loop serves every execution mode. The mode only changes *initial state*
(see :mod:`strategies`, :mod:`resume`, :mod:`retraining`); the loop itself is
never duplicated.

The engine is dataset-agnostic: it consumes an iterable of ``(inputs, targets)``
batches, so real dataset adapters and synthetic fixtures use the same path.
"""

from __future__ import annotations

import logging
import random
import signal
import threading
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

from ...domain.contracts import MetricRecord, StageResult, TrainingRequest, TrainingState
from ...domain.errors import CheckpointError, TrainingError
from ...domain.policies import Stage, StageStatus, TrainingMode
from .callbacks import CheckpointPolicy, EarlyStopping, EpochTimer
from .checkpoints import capture_rng_state, restore_rng_state
from .metrics_logger import FileMetricsLogger
from .optimizers import build_optimizer, build_scheduler
from .resume import next_epoch, validate_resume_identity
from .strategies import load_initial_weights

LOGGER = logging.getLogger("coursework_cv.training")

Batch = tuple[Any, Any]


@dataclass
class TrainingContext:
    """Everything the shared loop needs for one session."""

    request: TrainingRequest
    run_dir: Path
    model: Any
    batches: Iterable[Batch]
    validation_batches: Iterable[Batch] = field(default_factory=tuple)
    optimizer_name: str = "adamw"
    scheduler_name: str = "none"
    loss_fn: Any = None
    task: str = "segmentation"
    num_classes: int = 19
    dataset_version: str = "synthetic-v1"
    gold_ref: str = "data/gold/synthetic"
    split_version: str = "synthetic-v1"
    model_id: str = "synthetic_seg"
    early_stopping_patience: int = 0
    checkpoint_policy: CheckpointPolicy = field(default_factory=CheckpointPolicy)
    selection_metric: str = "val_loss"

    def identity(self) -> dict[str, object]:
        return {
            "run_id": self.request.run_id,
            "model_id": self.model_id,
            "task": self.task,
            "dataset_version": self.dataset_version,
            "gold_ref": self.gold_ref,
            "split_version": self.split_version,
            "num_classes": self.num_classes,
            "depth_kind": "metric_m" if self.task == "depth" else None,
        }


class _Interrupt:
    """Cooperative Ctrl+C handling: stop at the next epoch boundary."""

    def __init__(self) -> None:
        self.requested = False
        self._previous: Any = None

    def __enter__(self) -> "_Interrupt":
        try:
            self._previous = signal.getsignal(signal.SIGINT)
            signal.signal(signal.SIGINT, self._handle)
        except ValueError:  # not in the main thread
            self._previous = None
        return self

    def _handle(self, signum: int, frame: Any) -> None:
        self.requested = True
        LOGGER.warning("interrupt received; stopping at the next epoch boundary")

    def __exit__(self, *exc: object) -> None:
        if self._previous is not None and threading.current_thread() is threading.main_thread():
            signal.signal(signal.SIGINT, self._previous)


def _seed_everything(seed: int) -> None:
    import torch  # noqa: PLC0415

    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


def _move(batch: Batch, device: Any) -> Batch:
    inputs, targets = batch
    if hasattr(inputs, "to"):
        inputs = inputs.to(device)
    if hasattr(targets, "to"):
        targets = targets.to(device)
    return inputs, targets


class TorchTrainingEngine:
    """Concrete TrainingEnginePort backed by PyTorch."""

    def __init__(self, device_resolver, checkpoints) -> None:
        self._devices = device_resolver
        self._checkpoints = checkpoints

    # ---------------------------------------------------------------- public

    def execute(self, context: TrainingContext) -> StageResult:
        """Run or resume one session and return a stage result."""

        import torch  # noqa: PLC0415

        request = context.request
        description = self._devices.resolve(request.device)
        device = torch.device(str(description["effective"]))
        _seed_everything(request.seed)

        model = context.model.to(device)
        optimizer = build_optimizer(model, context.optimizer_name, learning_rate=request.learning_rate)
        scheduler = build_scheduler(optimizer, context.scheduler_name, epochs=request.epochs)
        metrics = FileMetricsLogger(context.run_dir)
        early = EarlyStopping(patience=max(1, context.early_stopping_patience), mode="min")
        state = TrainingState(epoch=0, global_step=0, best_metric=float("inf"), epochs_without_improvement=0)
        start_epoch = 1

        if request.training_mode is TrainingMode.RESUME_TRAINING:
            checkpoint = self._checkpoints.load(request.run_id, request.checkpoint_selector or "last")
            validate_resume_identity(checkpoint["identity"], context.identity())
            model.load_state_dict(checkpoint["model"])
            optimizer.load_state_dict(checkpoint["optimizer"])
            if scheduler is not None and checkpoint.get("scheduler") is not None:
                scheduler.load_state_dict(checkpoint["scheduler"])
            restore_rng_state(checkpoint["rng"])
            state = TrainingState(**checkpoint["training_state"])
            early.restore(checkpoint.get("early_stopping") or {})
            committed = len({int(r["epoch"]) for r in metrics.read_history()})
            from .resume import reconcile_metrics  # noqa: PLC0415

            reconcile_metrics(committed, state.epoch)
            start_epoch = next_epoch(state.epoch)
        elif request.training_mode in {
            TrainingMode.WARM_START_RETRAINING,
            TrainingMode.FINE_TUNING,
        }:
            if not request.source_run_id:
                raise TrainingError(f"{request.training_mode.value} requires a source run to initialize weights")
            checkpoint = self._checkpoints.load(request.source_run_id, request.checkpoint_selector or "best")
            load_initial_weights(model, checkpoint["model"])

        timer = EpochTimer()
        stopped_early = False
        interrupted = False
        with _Interrupt() as interrupt:
            for epoch in range(start_epoch, request.epochs + 1):
                if interrupt.requested:
                    interrupted = True
                    break
                timer.reset()
                train_loss, state = self._train_epoch(model, optimizer, context, device, epoch, state, metrics)
                val_loss, val_metric = self._validate(model, context, device, epoch, metrics)
                if scheduler is not None:
                    scheduler.step()
                improved = val_loss < state.best_metric
                should_stop = bool(context.early_stopping_patience) and early.step(val_loss, epoch)
                state = TrainingState(
                    epoch=epoch,
                    global_step=state.global_step,
                    best_metric=min(state.best_metric, val_loss),
                    epochs_without_improvement=early.epochs_without_improvement,
                    validation_history=state.validation_history + (val_loss,),
                    train_loss_history=state.train_loss_history + (train_loss,),
                )
                LOGGER.info("epoch %d train_loss=%.6f val_loss=%.6f", epoch, train_loss, val_loss)
                self._save(context, model, optimizer, scheduler, state, early, improved)
                if should_stop:
                    stopped_early = True
                    break

        summary = {
            "run_id": request.run_id,
            "training_mode": request.training_mode.value,
            "epochs_completed": state.epoch,
            "global_step": state.global_step,
            "best_metric": state.best_metric,
            "stopped_early": stopped_early,
            "interrupted": interrupted,
            "device": description,
            "elapsed_seconds": timer.elapsed(),
        }
        metrics.write_summary(summary)
        status = StageStatus.SUCCESS if not interrupted else StageStatus.BLOCKED
        return StageResult(status=status, stage=Stage.TRAIN, run_id=request.run_id)

    # --------------------------------------------------------------- internals

    def _train_epoch(self, model, optimizer, context, device, epoch, state, metrics) -> tuple[float, TrainingState]:
        model.train()
        total, count = 0.0, 0
        for inputs, targets in context.batches:
            inputs, targets = _move((inputs, targets), device)
            optimizer.zero_grad(set_to_none=True)
            outputs = model(inputs)
            loss = context.loss_fn(outputs, targets)
            loss.backward()
            optimizer.step()
            state = TrainingState(
                epoch=epoch,
                global_step=state.global_step + 1,
                best_metric=state.best_metric,
                epochs_without_improvement=state.epochs_without_improvement,
                validation_history=state.validation_history,
                train_loss_history=state.train_loss_history,
            )
            value = float(loss.detach().cpu())
            total += value
            count += 1
            metrics.log_step(MetricRecord(epoch=epoch, step=state.global_step, name="train_loss", value=value, split="train"))
        if count == 0:
            raise TrainingError("training produced no batches")
        return total / count, state

    def _validate(self, model, context, device, epoch, metrics) -> tuple[float, float]:
        import torch  # noqa: PLC0415

        model.eval()
        total, count = 0.0, 0
        with torch.no_grad():
            for inputs, targets in context.validation_batches:
                inputs, targets = _move((inputs, targets), device)
                loss = float(context.loss_fn(model(inputs), targets).detach().cpu())
                total += loss
                count += 1
        value = total / count if count else float("nan")
        metrics.log_epoch(MetricRecord(epoch=epoch, step=epoch, name=context.selection_metric, value=value, split="validation"))
        return value, value

    def _save(self, context, model, optimizer, scheduler, state, early, improved: bool) -> None:
        payload = {
            "model": model.state_dict(),
            "optimizer": optimizer.state_dict(),
            "scheduler": scheduler.state_dict() if scheduler is not None else None,
            "scaler": None,
            "epoch": state.epoch,
            "global_step": state.global_step,
            "best_metric": state.best_metric,
            "training_state": {
                "epoch": state.epoch,
                "global_step": state.global_step,
                "best_metric": state.best_metric,
                "epochs_without_improvement": state.epochs_without_improvement,
                "validation_history": state.validation_history,
                "train_loss_history": state.train_loss_history,
            },
            "early_stopping": early.state(),
            "rng": capture_rng_state(),
            "identity": context.identity(),
        }
        if context.checkpoint_policy.save_last:
            self._checkpoints.save(context.request.run_id, payload, kind="last")
        if context.checkpoint_policy.save_best and improved:
            self._checkpoints.save(context.request.run_id, payload, kind="best")
        if context.checkpoint_policy.wants_periodic(state.epoch):
            self._checkpoints.save(context.request.run_id, payload, kind=f"epoch_{state.epoch}")


def synthetic_batches(num_batches: int, batch_size: int, *, input_dim: int = 8, num_classes: int = 3, seed: int = 0):
    """Deterministic synthetic classification batches for verification."""

    import torch  # noqa: PLC0415

    generator = torch.Generator().manual_seed(seed)
    batches = []
    for _ in range(num_batches):
        inputs = torch.randn(batch_size, input_dim, generator=generator)
        targets = torch.randint(0, num_classes, (batch_size,), generator=generator)
        batches.append((inputs, targets))
    return tuple(batches)


def build_synthetic_model(input_dim: int = 8, num_classes: int = 3, *, seed: int = 0):
    """Small deterministic MLP used for infrastructure tests (never a benchmark model)."""

    import torch  # noqa: PLC0415

    torch.manual_seed(seed)
    return torch.nn.Sequential(torch.nn.Linear(input_dim, 16), torch.nn.ReLU(), torch.nn.Linear(16, num_classes))


def classification_loss():
    import torch.nn.functional as F  # noqa: PLC0415

    def loss(logits, target):
        return F.cross_entropy(logits, target.long())

    return loss


__all__ = [
    "TorchTrainingEngine",
    "TrainingContext",
    "build_synthetic_model",
    "classification_loss",
    "synthetic_batches",
]
