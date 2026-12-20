"""Full training-state recovery helpers.

Resume is validated against the checkpoint identity before any state is
restored: a mismatching run, model, task, dataset or split reference is
rejected instead of silently continuing.
"""

from __future__ import annotations

from collections.abc import Mapping

from ...domain.errors import ResumeError

# Fields that must match exactly for a resume to be meaningful.
RESUME_COMPAT_KEYS = (
    "run_id",
    "model_id",
    "task",
    "dataset_version",
    "gold_ref",
    "split_version",
    "num_classes",
    "depth_kind",
)


def validate_resume_identity(identity: Mapping[str, object], expected: Mapping[str, object]) -> None:
    """Raise :class:`ResumeError` when a resume identity mismatches.

    Args:
        identity: identity block stored inside the checkpoint.
        expected: identity of the resuming request.
    """

    mismatches = {
        key: {"checkpoint": identity.get(key), "request": expected.get(key)}
        for key in RESUME_COMPAT_KEYS
        if key in expected and identity.get(key) != expected.get(key)
    }
    if mismatches:
        raise ResumeError("checkpoint is incompatible with this resume request", context={"mismatches": mismatches})


def reconcile_metrics(committed_epochs: int, checkpoint_epoch: int) -> int:
    """Return how many committed epochs belong to the checkpoint.

    Records written after the last committed checkpoint belong to an epoch
    that never finished, so they are discarded rather than double-counted.

    Raises:
        ResumeError: when committed metrics are missing epochs the checkpoint
            already contains (metrics were lost or truncated).
    """

    if committed_epochs < checkpoint_epoch:
        raise ResumeError(
            "committed metrics are behind the checkpoint",
            context={"committed_epochs": committed_epochs, "checkpoint_epoch": checkpoint_epoch},
        )
    return checkpoint_epoch


def next_epoch(checkpoint_epoch: int) -> int:
    """Epoch to start from after restoring an epoch-boundary checkpoint."""

    return checkpoint_epoch + 1


__all__ = ["RESUME_COMPAT_KEYS", "next_epoch", "reconcile_metrics", "validate_resume_identity"]
