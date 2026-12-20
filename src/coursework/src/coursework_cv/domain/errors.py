"""Typed error hierarchy for the coursework package.

Every failure raised by the package derives from :class:`CourseworkError` so
callers (CLI, notebook facade, pipelines) can distinguish an expected
validation failure from a recoverable stage failure without inspecting
exception messages.
"""

from __future__ import annotations

from enum import Enum


class ErrorCode(str, Enum):
    """Stable machine-readable error codes recorded in ``StageResult``."""

    CONFIG_ERROR = "CONFIG_ERROR"
    DATA_INTEGRITY_ERROR = "DATA_INTEGRITY_ERROR"
    LEAKAGE_ERROR = "LEAKAGE_ERROR"
    PROTOCOL_ERROR = "PROTOCOL_ERROR"
    STAGE_ERROR = "STAGE_ERROR"
    APPROVAL_REQUIRED = "APPROVAL_REQUIRED"
    NOT_IMPLEMENTED = "NOT_IMPLEMENTED"
    PATH_ESCAPE = "PATH_ESCAPE"
    TRAINING_ERROR = "TRAINING_ERROR"
    CHECKPOINT_ERROR = "CHECKPOINT_ERROR"
    RESUME_ERROR = "RESUME_ERROR"
    RETRAINING_ERROR = "RETRAINING_ERROR"
    LINEAGE_ERROR = "LINEAGE_ERROR"
    DEVICE_ERROR = "DEVICE_ERROR"
    RUN_LOCK_ERROR = "RUN_LOCK_ERROR"


class CourseworkError(Exception):
    """Base error carrying a stable code and optional context."""

    code: ErrorCode = ErrorCode.STAGE_ERROR

    def __init__(self, message: str, *, context: dict[str, object] | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.context: dict[str, object] = dict(context or {})


class ConfigError(CourseworkError):
    """Invalid, missing or conflicting configuration value."""

    code = ErrorCode.CONFIG_ERROR


class DataIntegrityError(CourseworkError):
    """Manifest, checksum, archive or artifact reference is inconsistent."""

    code = ErrorCode.DATA_INTEGRITY_ERROR


class LeakageError(CourseworkError):
    """A split or data access rule would leak final-test information."""

    code = ErrorCode.LEAKAGE_ERROR


class ProtocolError(CourseworkError):
    """An evaluation or experimental protocol precondition is violated."""

    code = ErrorCode.PROTOCOL_ERROR


class StageError(CourseworkError):
    """A stage could not complete; details belong to the run manifest."""

    code = ErrorCode.STAGE_ERROR


class ApprovalRequiredError(StageError):
    """A write or execution action was requested without approval."""

    code = ErrorCode.APPROVAL_REQUIRED


class NotImplementedError_(StageError):
    """The requested capability is deferred to a later work package."""

    code = ErrorCode.NOT_IMPLEMENTED

    def __init__(self, capability: str, work_package: str) -> None:
        super().__init__(
            f"'{capability}' is not implemented yet; planned for {work_package}",
            context={"capability": capability, "work_package": work_package},
        )
        self.capability = capability
        self.work_package = work_package


class PathEscapeError(DataIntegrityError):
    """A resolved path escapes its declared root (traversal or symlink)."""

    code = ErrorCode.PATH_ESCAPE


class TrainingError(StageError):
    """The training engine could not complete a run."""

    code = ErrorCode.TRAINING_ERROR


class CheckpointError(DataIntegrityError):
    """A checkpoint is missing, corrupted, unexpected or incompatible."""

    code = ErrorCode.CHECKPOINT_ERROR


class ResumeError(ProtocolError):
    """A resume request violates the full-state recovery contract."""

    code = ErrorCode.RESUME_ERROR


class RetrainingError(ProtocolError):
    """A retraining request is invalid (bad mode, parent or initialization)."""

    code = ErrorCode.RETRAINING_ERROR


class LineageError(ProtocolError):
    """Parent-child run lineage is missing, inconsistent or forged."""

    code = ErrorCode.LINEAGE_ERROR


class DeviceError(StageError):
    """The requested compute backend is unavailable or failed."""

    code = ErrorCode.DEVICE_ERROR


class RunLockError(StageError):
    """A run is already locked by another process or session."""

    code = ErrorCode.RUN_LOCK_ERROR


__all__ = [
    "ApprovalRequiredError",
    "CheckpointError",
    "ConfigError",
    "CourseworkError",
    "DataIntegrityError",
    "DeviceError",
    "ErrorCode",
    "LeakageError",
    "LineageError",
    "NotImplementedError_",
    "PathEscapeError",
    "ProtocolError",
    "ResumeError",
    "RetrainingError",
    "RunLockError",
    "StageError",
    "TrainingError",
]
