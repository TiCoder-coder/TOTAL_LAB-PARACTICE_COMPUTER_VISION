"""Immutable domain contracts shared across layers.

Only the Python standard library may be imported here. Contracts validate
their own invariants on construction and never perform IO.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import datetime, timezone

from .errors import ProtocolError
from .policies import (
    DepthKind,
    InitializationMode,
    Stage,
    StageStatus,
    Task,
    TrainingMode,
    validate_device_kind,
    validate_initialization_mode,
    validate_transition,
)

_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_.:-]*$")
_SCHEMA_VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ProtocolError(message)


def _validate_sha256(value: str, field_name: str) -> str:
    _require(bool(_SHA256_RE.match(value)), f"{field_name} must be a lowercase hex SHA-256")
    return value


def _validate_id(value: str, field_name: str) -> str:
    _require(bool(_ID_RE.match(value)), f"{field_name} must be a lowercase slug identifier")
    return value


def _validate_relative_path(value: str, field_name: str) -> str:
    _require(bool(value), f"{field_name} must not be empty")
    _require(not value.startswith(("/", "\\")), f"{field_name} must be relative to the coursework root")
    _require(".." not in value.split("/"), f"{field_name} must not contain '..'")
    _require("\\" not in value, f"{field_name} must use POSIX separators")
    return value


def _validate_schema_version(value: str) -> str:
    _require(bool(_SCHEMA_VERSION_RE.match(value)), "schema_version must look like MAJOR.MINOR.PATCH")
    return value


def _freeze(mapping: Mapping[str, object] | None) -> Mapping[str, object]:
    return dict(mapping or {})


@dataclass(frozen=True, slots=True)
class ArtifactRef:
    """Immutable reference to a versioned artifact."""

    kind: str
    artifact_id: str
    schema_version: str
    relative_path: str
    sha256: str
    parent_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        _validate_id(self.kind, "kind")
        _validate_id(self.artifact_id, "artifact_id")
        _validate_schema_version(self.schema_version)
        _validate_relative_path(self.relative_path, "relative_path")
        _validate_sha256(self.sha256, "sha256")
        for parent in self.parent_ids:
            _validate_id(parent, "parent_id")


@dataclass(frozen=True, slots=True)
class SampleRecord:
    """One dataset sample discovered in the bronze layer."""

    sample_id: str
    dataset_id: str
    image_relpath: str
    annotation_relpath: str | None
    image_sha256: str
    annotation_sha256: str | None
    official_split: str
    width: int
    height: int
    group_id: str
    camera_id: str | None = None
    calibration_ref: str | None = None

    def __post_init__(self) -> None:
        _validate_id(self.dataset_id, "dataset_id")
        _validate_relative_path(self.image_relpath, "image_relpath")
        if self.annotation_relpath is not None:
            _validate_relative_path(self.annotation_relpath, "annotation_relpath")
        _validate_sha256(self.image_sha256, "image_sha256")
        if self.annotation_sha256 is not None:
            _validate_sha256(self.annotation_sha256, "annotation_sha256")
        _require(self.width > 0 and self.height > 0, "width and height must be positive")
        _require(bool(self.official_split), "official_split must not be empty")
        _require(bool(self.group_id), "group_id must not be empty")


@dataclass(frozen=True, slots=True)
class SplitAssignment:
    """Exactly one experiment split assignment per sample."""

    sample_id: str
    group_id: str
    split_version: str
    experiment_split: str
    official_split: str

    def __post_init__(self) -> None:
        from .policies import validate_split_assignment

        _require(bool(self.sample_id), "sample_id must not be empty")
        _require(bool(self.group_id), "group_id must not be empty")
        _require(bool(self.split_version), "split_version must not be empty")
        validate_split_assignment(self.experiment_split)


@dataclass(frozen=True, slots=True)
class TransformTrace:
    """Geometry trace allowing a prediction to be inverted to the native grid."""

    origin_hw: tuple[int, int]
    resized_hw: tuple[int, int]
    crop_box: tuple[int, int, int, int] | None = None
    padding_ltrb: tuple[int, int, int, int] = (0, 0, 0, 0)
    flip: bool = False

    def __post_init__(self) -> None:
        _require(self.origin_hw[0] > 0 and self.origin_hw[1] > 0, "origin_hw must be positive")
        _require(self.resized_hw[0] > 0 and self.resized_hw[1] > 0, "resized_hw must be positive")
        _require(all(p >= 0 for p in self.padding_ltrb), "padding must be non-negative")


@dataclass(frozen=True, slots=True)
class ModelSpec:
    """Registry description of an approved model variant."""

    model_id: str
    task: Task
    provider: str
    revision: str
    checkpoint_id: str
    output_kind: str
    input_policy: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        _validate_id(self.model_id, "model_id")
        _require(bool(self.provider), "provider must not be empty")
        _require(bool(self.revision), "revision must not be empty")
        _require(bool(self.checkpoint_id), "checkpoint_id must not be empty")
        _require(bool(self.output_kind), "output_kind must not be empty")
        if self.task is Task.DEPTH:
            _require(
                self.output_kind in {k.value for k in DepthKind},
                f"depth output_kind must be one of {[k.value for k in DepthKind]}",
            )


@dataclass(frozen=True, slots=True)
class PredictionMeta:
    """Metadata attached to a single model prediction."""

    sample_id: str
    model_id: str
    output_shape: tuple[int, ...]
    depth_kind: DepthKind | None
    trace: TransformTrace
    invalid_pixels: int = 0
    failed: bool = False

    def __post_init__(self) -> None:
        _require(bool(self.sample_id), "sample_id must not be empty")
        _require(bool(self.output_shape), "output_shape must not be empty")
        _require(all(d > 0 for d in self.output_shape), "output_shape dimensions must be positive")
        _require(self.invalid_pixels >= 0, "invalid_pixels must be non-negative")


@dataclass(frozen=True, slots=True)
class StageResult:
    """Result of a pipeline stage invocation."""

    status: StageStatus
    stage: Stage
    run_id: str
    input_refs: tuple[ArtifactRef, ...] = ()
    output_refs: tuple[ArtifactRef, ...] = ()
    error_code: str | None = None
    warnings: tuple[str, ...] = ()
    config_sha256: str | None = None
    elapsed_seconds: float | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        _require(bool(self.run_id), "run_id must not be empty")
        if self.config_sha256 is not None:
            _validate_sha256(self.config_sha256, "config_sha256")
        if self.elapsed_seconds is not None:
            _require(self.elapsed_seconds >= 0, "elapsed_seconds must be non-negative")
        if self.status is StageStatus.SUCCESS:
            _require(self.error_code is None, "a SUCCESS stage cannot carry an error_code")

    def transition(self, target: StageStatus) -> StageResult:
        """Return a copy with a validated lifecycle transition."""

        validate_transition(self.status, target)
        return StageResult(
            status=target,
            stage=self.stage,
            run_id=self.run_id,
            input_refs=self.input_refs,
            output_refs=self.output_refs,
            error_code=self.error_code,
            warnings=self.warnings,
            config_sha256=self.config_sha256,
            elapsed_seconds=self.elapsed_seconds,
            created_at=self.created_at,
        )

    @property
    def succeeded(self) -> bool:
        """Return whether the stage completed successfully."""

        return self.status is StageStatus.SUCCESS


@dataclass(frozen=True, slots=True)
class ExperimentSpec:
    """Immutable description of one experiment configuration."""

    experiment_id: str
    model_id: str
    task: Task
    strategy: str
    config_sha256: str
    dataset_id: str
    data_version: str
    gold_ref: str
    split_version: str
    seed: int = 42
    hyperparameters: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        _validate_id(self.experiment_id, "experiment_id")
        _validate_id(self.model_id, "model_id")
        _require(bool(self.strategy), "strategy must not be empty")
        _validate_sha256(self.config_sha256, "config_sha256")
        _validate_id(self.dataset_id, "dataset_id")
        _require(bool(self.data_version), "data_version must not be empty")
        _validate_relative_path(self.gold_ref, "gold_ref")
        _require(bool(self.split_version), "split_version must not be empty")
        _require(self.seed >= 0, "seed must be non-negative")


@dataclass(frozen=True, slots=True)
class CheckpointRef:
    """Immutable reference to one checkpoint file with its digest."""

    run_id: str
    kind: str
    relative_path: str
    sha256: str
    epoch: int
    global_step: int
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        _validate_id(self.run_id, "run_id")
        _validate_id(self.kind, "kind")
        _validate_relative_path(self.relative_path, "relative_path")
        _validate_sha256(self.sha256, "sha256")
        _require(self.epoch >= 0, "epoch must be non-negative")
        _require(self.global_step >= 0, "global_step must be non-negative")


@dataclass(frozen=True, slots=True)
class RunLineage:
    """Parent-child relationship of a run (weights or specification only)."""

    parent_run_id: str | None
    parent_experiment_id: str | None
    source_checkpoint_ref: str | None
    source_checkpoint_sha256: str | None
    initialization_mode: str
    retrain_reason: str | None = None
    previous_config_hash: str | None = None
    current_config_hash: str | None = None
    previous_dataset_version: str | None = None
    current_dataset_version: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        validate_initialization_mode(self.initialization_mode)
        if self.parent_run_id is not None:
            _validate_id(self.parent_run_id, "parent_run_id")
        if self.source_checkpoint_sha256 is not None:
            _validate_sha256(self.source_checkpoint_sha256, "source_checkpoint_sha256")
        if self.initialization_mode != "scratch":
            _require(bool(self.source_checkpoint_ref), "non-scratch lineage requires a source checkpoint")

    @property
    def weight_inheritance(self) -> bool:
        """Return whether the child inherits weights from the parent."""

        return self.initialization_mode in {"checkpoint", "pretrained"}


@dataclass(frozen=True, slots=True)
class RunManifest:
    """Persisted identity and state of a run."""

    run_id: str
    experiment_id: str
    model_id: str
    task: Task
    training_mode: TrainingMode
    dataset_id: str
    data_version: str
    gold_ref: str
    split_version: str
    config_sha256: str
    code_version: str
    lineage: RunLineage
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        _validate_id(self.run_id, "run_id")
        _validate_id(self.experiment_id, "experiment_id")
        _validate_id(self.model_id, "model_id")
        _validate_sha256(self.config_sha256, "config_sha256")
        _require(bool(self.code_version), "code_version must not be empty")
        _validate_relative_path(self.gold_ref, "gold_ref")
        if self.training_mode is TrainingMode.RESUME_TRAINING:
            _require(self.lineage.parent_run_id == self.run_id, "resume lineage must point at the same run")


@dataclass(frozen=True, slots=True)
class TrainingState:
    """Complete, restorable training state stored in a full checkpoint."""

    epoch: int
    global_step: int
    best_metric: float
    epochs_without_improvement: int
    validation_history: tuple[float, ...] = ()
    train_loss_history: tuple[float, ...] = ()

    def __post_init__(self) -> None:
        _require(self.epoch >= 0, "epoch must be non-negative")
        _require(self.global_step >= 0, "global_step must be non-negative")
        _require(self.epochs_without_improvement >= 0, "early-stopping counter must be non-negative")


@dataclass(frozen=True, slots=True)
class MetricRecord:
    """One persisted metric observation."""

    epoch: int
    step: int
    name: str
    value: float
    split: str = "train"

    def __post_init__(self) -> None:
        _require(bool(self.name), "metric name must not be empty")
        _require(self.epoch >= 0 and self.step >= 0, "epoch/step must be non-negative")


@dataclass(frozen=True, slots=True)
class ResumeSpec:
    """Instruction for resuming an existing run."""

    run_id: str
    checkpoint: str = "last"

    def __post_init__(self) -> None:
        _validate_id(self.run_id, "run_id")
        _require(bool(self.checkpoint), "checkpoint selector must not be empty")


@dataclass(frozen=True, slots=True)
class RetrainingSpec:
    """Instruction for creating a new run derived from a parent run."""

    parent_run_id: str
    initialization_mode: InitializationMode
    experiment_id: str
    checkpoint: str = "best"
    retrain_reason: str | None = None
    gold_ref: str | None = None
    config_overrides: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        _validate_id(self.parent_run_id, "parent_run_id")
        _validate_id(self.experiment_id, "experiment_id")
        _require(bool(self.checkpoint), "checkpoint selector must not be empty")
        if self.initialization_mode is not InitializationMode.SCRATCH:
            _require(bool(self.checkpoint), "non-scratch retraining needs a checkpoint selector")


@dataclass(frozen=True, slots=True)
class TrainingRequest:
    """Fully-resolved instruction for one training session."""

    run_id: str
    training_mode: TrainingMode
    epochs: int
    batch_size: int
    learning_rate: float
    device: str = "auto"
    seed: int = 42
    checkpoint_selector: str | None = None
    initialization_mode: InitializationMode = InitializationMode.SCRATCH
    source_run_id: str | None = None
    source_checkpoint: str | None = None
    config: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        _validate_id(self.run_id, "run_id")
        _require(self.epochs > 0, "epochs must be positive")
        _require(self.batch_size > 0, "batch_size must be positive")
        _require(self.learning_rate > 0, "learning_rate must be positive")
        _require(self.seed >= 0, "seed must be non-negative")
        validate_device_kind(self.device)
        if self.training_mode in {TrainingMode.RESUME_TRAINING, TrainingMode.WARM_START_RETRAINING, TrainingMode.FINE_TUNING}:
            _require(bool(self.checkpoint_selector), f"{self.training_mode.value} requires a checkpoint selector")


__all__ = [
    "ArtifactRef",
    "CheckpointRef",
    "ExperimentSpec",
    "MetricRecord",
    "ModelSpec",
    "PredictionMeta",
    "ResumeSpec",
    "RetrainingSpec",
    "RunLineage",
    "RunManifest",
    "SampleRecord",
    "SplitAssignment",
    "StageResult",
    "TrainingRequest",
    "TrainingState",
    "TransformTrace",
]
