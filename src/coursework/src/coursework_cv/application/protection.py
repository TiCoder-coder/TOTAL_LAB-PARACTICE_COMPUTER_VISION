"""Protected test-set access rules.

The test partition is isolated at bronze and must never flow into any
training-oriented stage (EDA, silver, gold, training, tuning, selection).
These helpers fail closed: anything not explicitly labelled ``train`` is
rejected, and test access is only allowed for the final evaluation use case
with an approval ID.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping

from ..domain.errors import LeakageError
from ..domain.policies import Split

TRAIN_ONLY_STAGES = frozenset({"eda", "silver", "gold", "train", "tune", "select"})


def ensure_train_only(stage: str, assignments: Iterable[Mapping[str, str]]) -> None:
    """Raise when any record for a train-only stage is not in the train split.

    Args:
        stage: stage name that consumes the records.
        assignments: mappings containing a ``split`` (or ``experiment_split``)
            key per record.

    Raises:
        LeakageError: when a non-train record is passed to a train-only stage.
        LeakageError: when an unknown stage is used.
    """

    if stage not in TRAIN_ONLY_STAGES:
        raise LeakageError(f"stage {stage!r} has no train-only contract defined")
    offenders = []
    for record in assignments:
        split = record.get("split") or record.get("experiment_split")
        if split != Split.TRAIN.value:
            offenders.append(record.get("sample_id", "<unknown>"))
    if offenders:
        raise LeakageError(
            f"stage {stage!r} received non-train records",
            context={"stage": stage, "offenders": offenders[:10], "count": len(offenders)},
        )


def ensure_final_test_access(approval_id: str | None, *, model_locked: bool) -> None:
    """Allow test access only for a locked model with an approval ID.

    Raises:
        LeakageError: when the model is not locked or no approval is given.
    """

    if not model_locked:
        raise LeakageError("final test access requires a locked model and protocol")
    if not approval_id:
        raise LeakageError("final test access requires an approval ID")


_TEST_SEGMENTS = frozenset({"test", "final_test", "holdout"})


def ensure_gold_train_only(gold_ref: str, *, declared_split: str | None = None) -> None:
    """Reject a Gold reference that points at protected test data.

    This is a fail-closed guard used before every training, resume and
    retraining session. It rejects path segments that denote the protected
    test partition and an explicit non-train split declaration.

    Raises:
        LeakageError: when the reference targets the protected test set.
    """

    parts = {part.lower() for part in gold_ref.replace("\\", "/").split("/") if part}
    offenders = parts & _TEST_SEGMENTS
    if offenders:
        raise LeakageError(
            f"gold reference points at protected test data: {gold_ref}",
            context={"gold_ref": gold_ref, "segments": sorted(offenders)},
        )
    if declared_split is not None and declared_split != Split.TRAIN.value:
        raise LeakageError(
            f"training requires split 'train', got {declared_split!r}",
            context={"declared_split": declared_split},
        )


__all__ = [
    "TRAIN_ONLY_STAGES",
    "ensure_final_test_access",
    "ensure_gold_train_only",
    "ensure_train_only",
]
