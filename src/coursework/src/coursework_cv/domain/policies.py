"""Enumerations, invariants and stage lifecycle rules.

Pure Python only: this module must not import tensor, imaging or IO libraries.
"""

from __future__ import annotations

from enum import Enum, IntEnum

from .errors import ProtocolError, StageError

IGNORE_LABEL = 255
SEGMENTATION_CLASS_COUNT = 19
VALID_SEGMENTATION_IDS = frozenset(range(SEGMENTATION_CLASS_COUNT)) | {IGNORE_LABEL}


class Task(str, Enum):
    """Computer-vision task a component serves."""

    SEGMENTATION = "segmentation"
    DEPTH = "depth"
    FUSION = "fusion"


class Split(str, Enum):
    """Experiment split labels kept separate from official dataset splits."""

    TRAIN = "train"
    VALIDATION = "validation"
    TEST = "test"


class DepthKind(str, Enum):
    """Depth representation; metric depth is never implied for inverse output."""

    METRIC_M = "metric_m"
    RELATIVE_INVERSE = "relative_inverse"


class StageStatus(str, Enum):
    """Lifecycle status of a pipeline stage or artifact."""

    NOT_RUN = "NOT_RUN"
    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    BLOCKED = "BLOCKED"
    QUARANTINED = "QUARANTINED"


class Stage(str, Enum):
    """Stable stage names shared by CLI, manifests and artifact layout."""

    ACQUIRE = "acquire"
    AUDIT = "audit"
    EDA = "eda"
    SPLIT = "split"
    SILVER = "silver"
    GOLD = "gold"
    PREPARE = "prepare"
    TRAIN = "train"
    LOCK = "lock"
    EVALUATE = "evaluate"
    DEMO = "demo"
    REPORT = "report"


class ExecutionMode(str, Enum):
    """Session execution mode; read-only is the mandatory default."""

    READ_ONLY = "read_only"
    APPROVED = "approved"


_TERMINAL_STATUSES = frozenset(
    {StageStatus.SUCCESS, StageStatus.FAILED, StageStatus.BLOCKED, StageStatus.QUARANTINED}
)

_ALLOWED_TRANSITIONS: dict[StageStatus, frozenset[StageStatus]] = {
    StageStatus.NOT_RUN: frozenset({StageStatus.RUNNING, StageStatus.BLOCKED}),
    StageStatus.RUNNING: frozenset(
        {StageStatus.SUCCESS, StageStatus.FAILED, StageStatus.BLOCKED, StageStatus.QUARANTINED}
    ),
    StageStatus.FAILED: frozenset({StageStatus.RUNNING}),
    StageStatus.BLOCKED: frozenset({StageStatus.RUNNING}),
    StageStatus.QUARANTINED: frozenset(),
    StageStatus.SUCCESS: frozenset(),
}


def is_terminal(status: StageStatus) -> bool:
    """Return whether a status can no longer transition."""

    return status in _TERMINAL_STATUSES


def validate_transition(current: StageStatus, target: StageStatus) -> StageStatus:
    """Validate a stage status transition and return the target.

    Raises:
        StageError: if the transition is not part of the lifecycle graph.
    """

    if target not in _ALLOWED_TRANSITIONS[current]:
        raise StageError(
            f"invalid stage transition {current.value} -> {target.value}",
            context={"current": current.value, "target": target.value},
        )
    return target


def validate_split_assignment(split: str) -> Split:
    """Validate an experiment split label.

    Raises:
        ProtocolError: if the label is not one of train/validation/test.
    """

    try:
        return Split(split)
    except ValueError as exc:
        raise ProtocolError(f"unknown split label: {split!r}") from exc


class RunStatus(str, Enum):
    """Lifecycle status of a training run."""

    CREATED = "CREATED"
    READY = "READY"
    RUNNING = "RUNNING"
    INTERRUPTED = "INTERRUPTED"
    FAILED = "FAILED"
    BLOCKED = "BLOCKED"
    COMPLETED = "COMPLETED"
    LOCKED = "LOCKED"


class TrainingMode(str, Enum):
    """How a training session was started."""

    INITIAL_TRAINING = "INITIAL_TRAINING"
    RESUME_TRAINING = "RESUME_TRAINING"
    RETRAIN_FROM_SCRATCH = "RETRAIN_FROM_SCRATCH"
    RETRAIN_FROM_PRETRAINED = "RETRAIN_FROM_PRETRAINED"
    WARM_START_RETRAINING = "WARM_START_RETRAINING"
    FINE_TUNING = "FINE_TUNING"


class InitializationMode(str, Enum):
    """Where the initial weights come from."""

    SCRATCH = "scratch"
    PRETRAINED = "pretrained"
    CHECKPOINT = "checkpoint"


class DeviceKind(str, Enum):
    """Requested compute backend; ``auto`` resolves at runtime."""

    AUTO = "auto"
    MPS = "mps"
    CUDA = "cuda"
    CPU = "cpu"


_RUN_TRANSITIONS: dict[RunStatus, frozenset[RunStatus]] = {
    RunStatus.CREATED: frozenset({RunStatus.READY, RunStatus.BLOCKED}),
    RunStatus.READY: frozenset({RunStatus.RUNNING, RunStatus.BLOCKED}),
    RunStatus.RUNNING: frozenset({RunStatus.COMPLETED, RunStatus.INTERRUPTED, RunStatus.FAILED}),
    RunStatus.INTERRUPTED: frozenset({RunStatus.RUNNING, RunStatus.FAILED}),
    RunStatus.FAILED: frozenset({RunStatus.RUNNING}),
    RunStatus.BLOCKED: frozenset({RunStatus.READY}),
    RunStatus.COMPLETED: frozenset({RunStatus.LOCKED}),
    RunStatus.LOCKED: frozenset(),
}

RETRAINING_MODES = frozenset(
    {
        TrainingMode.RETRAIN_FROM_SCRATCH,
        TrainingMode.RETRAIN_FROM_PRETRAINED,
        TrainingMode.WARM_START_RETRAINING,
        TrainingMode.FINE_TUNING,
    }
)


def validate_run_transition(current: RunStatus, target: RunStatus) -> RunStatus:
    """Validate a run lifecycle transition.

    Raises:
        ProtocolError: when the transition is not allowed.
    """

    if target not in _RUN_TRANSITIONS[current]:
        raise ProtocolError(
            f"invalid run transition {current.value} -> {target.value}",
            context={"current": current.value, "target": target.value},
        )
    return target


def validate_initialization_mode(mode: str) -> InitializationMode:
    """Validate an initialization mode string.

    Raises:
        ProtocolError: when the mode is unknown.
    """

    try:
        return InitializationMode(mode)
    except ValueError as exc:
        raise ProtocolError(f"unknown initialization mode: {mode!r}") from exc


def validate_device_kind(kind: str) -> DeviceKind:
    """Validate a requested device string.

    Raises:
        ProtocolError: when the device is unknown.
    """

    try:
        return DeviceKind(kind)
    except ValueError as exc:
        raise ProtocolError(f"unknown device: {kind!r}") from exc


def validate_segmentation_id(label_id: int) -> int:
    """Validate a train-ID segmentation label (0..18 or ignore 255)."""

    if label_id not in VALID_SEGMENTATION_IDS:
        raise ProtocolError(f"invalid segmentation train ID: {label_id}")
    return label_id


class CityscapesTrainId(IntEnum):
    """Official Cityscapes train IDs used for the 19 evaluation classes."""

    ROAD = 0
    SIDEWALK = 1
    BUILDING = 2
    WALL = 3
    FENCE = 4
    POLE = 5
    TRAFFIC_LIGHT = 6
    TRAFFIC_SIGN = 7
    VEGETATION = 8
    TERRAIN = 9
    SKY = 10
    PERSON = 11
    RIDER = 12
    CAR = 13
    TRUCK = 14
    BUS = 15
    TRAIN = 16
    MOTORCYCLE = 17
    BICYCLE = 18


__all__ = [
    "IGNORE_LABEL",
    "RETRAINING_MODES",
    "SEGMENTATION_CLASS_COUNT",
    "VALID_SEGMENTATION_IDS",
    "CityscapesTrainId",
    "DepthKind",
    "DeviceKind",
    "ExecutionMode",
    "InitializationMode",
    "RunStatus",
    "Split",
    "Stage",
    "StageStatus",
    "Task",
    "TrainingMode",
    "is_terminal",
    "validate_device_kind",
    "validate_initialization_mode",
    "validate_run_transition",
    "validate_segmentation_id",
    "validate_split_assignment",
    "validate_transition",
]
