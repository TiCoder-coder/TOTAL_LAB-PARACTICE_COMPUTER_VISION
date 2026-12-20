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
    "SEGMENTATION_CLASS_COUNT",
    "VALID_SEGMENTATION_IDS",
    "CityscapesTrainId",
    "DepthKind",
    "ExecutionMode",
    "Split",
    "Stage",
    "StageStatus",
    "Task",
    "is_terminal",
    "validate_segmentation_id",
    "validate_split_assignment",
    "validate_transition",
]
