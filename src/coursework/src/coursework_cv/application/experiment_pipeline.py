"""Experiment lifecycle: prepare, train, resume, retrain, inspect, compare, lock.

The final test is intentionally absent from this module so training code has no
code path to it. Every use case here accepts only train-scoped Gold
references, enforced by :func:`coursework_cv.application.protection.ensure_gold_train_only`.
"""

from __future__ import annotations

import uuid
from collections.abc import Mapping
from dataclasses import replace

from ..domain.contracts import (
    ArtifactRef,
    ExperimentSpec,
    ResumeSpec,
    RetrainingSpec,
    RunLineage,
    RunManifest,
    StageResult,
    TrainingRequest,
)
from ..domain.errors import LineageError, ProtocolError, RetrainingError, ResumeError, StageError
from ..domain.policies import (
    InitializationMode,
    RunStatus,
    Stage,
    StageStatus,
    Task,
    TrainingMode,
    validate_run_transition,
)
from .ports import (
    CheckpointStorePort,
    DeviceResolverPort,
    MetricsLoggerPort,
    ModelFactoryPort,
    RunStorePort,
    TrainingEnginePort,
)
from .protection import ensure_gold_train_only


class ExperimentPipeline:
    """Use-case boundary for training, resume, retraining and model locking.

    All dependencies are ports; no concrete adapter is imported here.
    """

    def __init__(
        self,
        *,
        run_store: RunStorePort | None = None,
        checkpoints: CheckpointStorePort | None = None,
        metrics: MetricsLoggerPort | None = None,
        device: DeviceResolverPort | None = None,
        models: ModelFactoryPort | None = None,
        engine: TrainingEnginePort | None = None,
    ) -> None:
        self._runs = run_store
        self._checkpoints = checkpoints
        self._metrics = metrics
        self._device = device
        self._models = models
        self._engine = engine

    # ------------------------------------------------------------------ helpers

    @staticmethod
    def _session_id() -> str:
        return f"sess_{uuid.uuid4().hex[:12]}"

    def _require(self, *ports: object) -> None:
        missing = [name for name, port in zip(("run_store", "checkpoints", "metrics", "device", "models", "engine"), ports) if port is None]
        if missing:
            raise StageError(
                "experiment pipeline is not wired for this session",
                context={"missing_ports": missing},
            )

    def _new_run(self, manifest: RunManifest) -> RunStatus:
        if self._runs is None:
            raise StageError("run store is not wired")
        self._runs.create_run(manifest)
        self._runs.write_status(manifest.run_id, RunStatus.READY.value)
        return RunStatus.READY

    def _execute(self, request: TrainingRequest, manifest: RunManifest) -> StageResult:
        if self._runs is None or self._engine is None:
            raise StageError("training engine is not wired")
        session_id = self._session_id()
        self._runs.acquire_lock(manifest.run_id, session_id)
        try:
            current = RunStatus(self._runs.read_status(manifest.run_id))
            target = RunStatus.RUNNING
            if current is not RunStatus.RUNNING:
                validate_run_transition(current, target)
            self._runs.write_status(manifest.run_id, target.value)
            try:
                result = self._engine.execute(request)
            except BaseException:
                self._runs.write_status(manifest.run_id, RunStatus.FAILED.value)
                raise
            if result.status is StageStatus.SUCCESS:
                self._runs.write_status(manifest.run_id, RunStatus.COMPLETED.value)
            else:
                self._runs.write_status(manifest.run_id, RunStatus.INTERRUPTED.value)
            return result
        finally:
            self._runs.release_lock(manifest.run_id)

    # ------------------------------------------------------------- use cases

    def prepare(self, experiment_id: str, gold_ref: ArtifactRef, *, execute: bool = False) -> StageResult:
        """Validate lineage/configuration and reserve a run directory."""

        ensure_gold_train_only(gold_ref.relative_path)
        if not execute:
            return StageResult(status=StageStatus.NOT_RUN, stage=Stage.PREPARE, run_id=experiment_id)
        self._require(self._runs)
        run_id = f"{experiment_id}_run_{uuid.uuid4().hex[:6]}"
        manifest = RunManifest(
            run_id=run_id,
            experiment_id=experiment_id,
            model_id=str(gold_ref.kind),
            task=Task.SEGMENTATION,
            training_mode=TrainingMode.INITIAL_TRAINING,
            dataset_id=str(gold_ref.kind),
            data_version="pending",
            gold_ref=gold_ref.relative_path,
            split_version="pending",
            config_sha256=gold_ref.sha256,
            code_version="working-tree",
            lineage=RunLineage(
                parent_run_id=None,
                parent_experiment_id=None,
                source_checkpoint_ref=None,
                source_checkpoint_sha256=None,
                initialization_mode=InitializationMode.SCRATCH.value,
            ),
        )
        self._new_run(manifest)
        return StageResult(status=StageStatus.SUCCESS, stage=Stage.PREPARE, run_id=run_id)

    def train(self, request: TrainingRequest, *, execute: bool = False) -> StageResult:
        """Run an initial training session for an already reserved run."""

        if self._runs is None:
            raise StageError("run store is not wired")
        manifest = self._runs.read_run_manifest(request.run_id)
        ensure_gold_train_only(manifest.gold_ref)
        if request.training_mode is not TrainingMode.INITIAL_TRAINING:
            raise StageError(f"train() only accepts INITIAL_TRAINING, got {request.training_mode.value}")
        if not execute:
            return StageResult(status=StageStatus.NOT_RUN, stage=Stage.TRAIN, run_id=request.run_id)
        return self._execute(request, manifest)

    def resume(self, spec: ResumeSpec, request: TrainingRequest, *, execute: bool = False) -> StageResult:
        """Continue an existing run from its latest committed checkpoint."""

        if self._runs is None or self._checkpoints is None:
            raise StageError("run store or checkpoints are not wired")
        if spec.run_id != request.run_id:
            raise ResumeError("resume spec and training request must target the same run")
        manifest = self._runs.read_run_manifest(spec.run_id)
        ensure_gold_train_only(manifest.gold_ref)
        self._checkpoints.load(spec.run_id, spec.checkpoint)  # raises when missing/corrupt
        if request.training_mode is not TrainingMode.RESUME_TRAINING:
            raise ResumeError("resume() requires TrainingMode.RESUME_TRAINING")
        if not execute:
            return StageResult(status=StageStatus.NOT_RUN, stage=Stage.TRAIN, run_id=spec.run_id)
        return self._execute(request, manifest)

    def retrain(self, spec: RetrainingSpec, request: TrainingRequest, *, execute: bool = False) -> StageResult:
        """Create a brand-new run derived from a parent run and train it."""

        if self._runs is None or self._checkpoints is None:
            raise StageError("run store or checkpoints are not wired")
        if request.training_mode not in {
            TrainingMode.RETRAIN_FROM_SCRATCH,
            TrainingMode.RETRAIN_FROM_PRETRAINED,
            TrainingMode.WARM_START_RETRAINING,
            TrainingMode.FINE_TUNING,
        }:
            raise RetrainingError(f"{request.training_mode.value} is not a retraining mode")
        parent = self._runs.read_run_manifest(spec.parent_run_id)
        ensure_gold_train_only(parent.gold_ref)
        source_ref = None
        source_sha = None
        if spec.initialization_mode is not InitializationMode.SCRATCH:
            checkpoint = self._checkpoints.load(spec.parent_run_id, spec.checkpoint)
            source_ref = checkpoint.get("_ref")
            source_sha = checkpoint.get("_sha256")
            if not source_ref or not source_sha:
                raise RetrainingError("parent checkpoint reference is incomplete")
        gold_ref = spec.gold_ref or parent.gold_ref
        ensure_gold_train_only(gold_ref)
        if parent.lineage.parent_run_id == parent.run_id or parent.run_id == request.run_id:
            raise LineageError("a retraining run must have a new run ID")
        if not execute:
            return StageResult(status=StageStatus.NOT_RUN, stage=Stage.TRAIN, run_id=request.run_id)
        manifest = RunManifest(
            run_id=request.run_id,
            experiment_id=spec.experiment_id,
            model_id=parent.model_id,
            task=parent.task,
            training_mode=request.training_mode,
            dataset_id=parent.dataset_id,
            data_version=parent.data_version,
            gold_ref=gold_ref,
            split_version=parent.split_version,
            config_sha256=parent.config_sha256,
            code_version=parent.code_version,
            lineage=RunLineage(
                parent_run_id=parent.run_id,
                parent_experiment_id=parent.experiment_id,
                source_checkpoint_ref=source_ref,
                source_checkpoint_sha256=source_sha,
                initialization_mode=spec.initialization_mode.value,
                retrain_reason=spec.retrain_reason,
                previous_config_hash=parent.config_sha256,
                current_config_hash=parent.config_sha256,
                previous_dataset_version=parent.data_version,
                current_dataset_version=parent.data_version,
            ),
        )
        self._new_run(manifest)
        request = replace(
            request,
            source_run_id=None if spec.initialization_mode is InitializationMode.SCRATCH else parent.run_id,
            source_checkpoint=None if spec.initialization_mode is InitializationMode.SCRATCH else spec.checkpoint,
        )
        return self._execute(request, manifest)

    def inspect_run(self, run_id: str) -> dict[str, object]:
        """Return the persisted manifest, status and lineage of a run."""

        if self._runs is None:
            raise StageError("run store is not wired")
        manifest = self._runs.read_manifest(run_id)
        return {"run_id": run_id, "status": self._runs.read_status(run_id), "manifest": manifest}

    def compare_runs(self, run_ids: tuple[str, str]) -> dict[str, object]:
        """Compare two runs on identity, lineage and status."""

        left, right = (self.inspect_run(run_id) for run_id in run_ids)
        keys = ("model_id", "task", "dataset_id", "data_version", "training_mode")
        differences = {
            key: {"left": left["manifest"].get(key), "right": right["manifest"].get(key)}
            for key in keys
            if left["manifest"].get(key) != right["manifest"].get(key)
        }
        return {
            "runs": list(run_ids),
            "comparable": left["manifest"].get("task") == right["manifest"].get("task"),
            "differences": differences,
        }

    def lock(self, run_id: str, validation_ref: ArtifactRef, approval_id: str, *, execute: bool = False) -> StageResult:
        """Freeze the best checkpoint after owner approval."""

        if self._runs is None:
            raise StageError("run store is not wired")
        if not approval_id:
            raise ProtocolError("locking requires an approval ID")
        current = RunStatus(self._runs.read_status(run_id))
        validate_run_transition(current, RunStatus.LOCKED)
        if not execute:
            return StageResult(status=StageStatus.NOT_RUN, stage=Stage.LOCK, run_id=run_id)
        self._runs.write_status(run_id, RunStatus.LOCKED.value)
        return StageResult(status=StageStatus.SUCCESS, stage=Stage.LOCK, run_id=run_id)


__all__ = ["ExperimentPipeline"]
