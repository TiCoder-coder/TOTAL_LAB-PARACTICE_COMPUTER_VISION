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


__all__ = [
    "ApprovalRequiredError",
    "ConfigError",
    "CourseworkError",
    "DataIntegrityError",
    "ErrorCode",
    "LeakageError",
    "NotImplementedError_",
    "PathEscapeError",
    "ProtocolError",
    "StageError",
]
