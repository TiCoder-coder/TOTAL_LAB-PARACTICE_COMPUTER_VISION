"""Synthetic verification harness for the training lifecycle.

This module builds tiny in-memory models/datasets so the training engine,
checkpoint store, resume and retraining paths can be exercised end-to-end
without downloading weights or touching real datasets. It is also what the
integration tests drive.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ...domain.contracts import RunLineage, RunManifest, TrainingRequest
from ...domain.policies import InitializationMode, Task, TrainingMode
from ..storage.run_store import FileSystemRunStore
from .checkpoints import TorchCheckpointStore
from .device import TorchDeviceResolver
from .trainer import TorchTrainingEngine, TrainingContext, build_synthetic_model, classification_loss, synthetic_batches

SYNTHETIC_MODEL_ID = "synthetic_mlp"
SYNTHETIC_TASK = Task.SEGMENTATION


@dataclass
class SyntheticHarness:
    """Wired run store, checkpoint store and training engine for one root."""

    runs_root: Path

    def __post_init__(self) -> None:
        self.store = FileSystemRunStore(self.runs_root)
        self.checkpoints = TorchCheckpointStore(self.store.run_dir)
        self.devices = TorchDeviceResolver()
        self.engine = TorchTrainingEngine(self.devices, self.checkpoints)

    def create_run(self, run_id: str, experiment_id: str = "exp_synthetic", *, lineage: RunLineage | None = None) -> RunManifest:
        manifest = RunManifest(
            run_id=run_id,
            experiment_id=experiment_id,
            model_id=SYNTHETIC_MODEL_ID,
            task=SYNTHETIC_TASK,
            training_mode=TrainingMode.INITIAL_TRAINING,
            dataset_id="synthetic",
            data_version="synthetic-v1",
            gold_ref="data/gold/synthetic/train",
            split_version="synthetic-split-v1",
            config_sha256="0" * 64,
            code_version="test",
            lineage=lineage
            or RunLineage(
                parent_run_id=None,
                parent_experiment_id=None,
                source_checkpoint_ref=None,
                source_checkpoint_sha256=None,
                initialization_mode=InitializationMode.SCRATCH.value,
            ),
        )
        self.store.create_run(manifest)
        self.store.write_status(run_id, "READY")
        return manifest

    def request(self, run_id: str, mode: TrainingMode = TrainingMode.INITIAL_TRAINING, *, epochs: int = 3, device: str = "cpu", checkpoint: str | None = None) -> TrainingRequest:
        return TrainingRequest(
            run_id=run_id,
            training_mode=mode,
            epochs=epochs,
            batch_size=4,
            learning_rate=0.05,
            device=device,
            seed=7,
            checkpoint_selector=checkpoint,
        )

    def context(self, request: TrainingRequest, *, seed: int = 0) -> TrainingContext:
        batches = synthetic_batches(2, request.batch_size, seed=seed)
        return TrainingContext(
            request=request,
            run_dir=self.store.run_dir(request.run_id),
            model=build_synthetic_model(seed=11),
            batches=batches,
            validation_batches=batches,
            loss_fn=classification_loss(),
            model_id=SYNTHETIC_MODEL_ID,
            num_classes=3,
            dataset_version="synthetic-v1",
            gold_ref="data/gold/synthetic/train",
            split_version="synthetic-split-v1",
            early_stopping_patience=0,
        )


__all__ = ["SYNTHETIC_MODEL_ID", "SyntheticHarness"]
