"""Protected final-test evaluation boundary.

Every entry point requires a locked checkpoint and an owner approval ID; the
approval is checked before any evaluation code is reached.
"""

from __future__ import annotations

from ..domain.contracts import ArtifactRef, StageResult
from ..domain.errors import ApprovalRequiredError, NotImplementedError_
from .ports import EvaluatorPort


class EvaluationPipeline:
    """Use-case boundary for final-test validation and evaluation."""

    def __init__(self, evaluator: EvaluatorPort | None = None) -> None:
        self._evaluator = evaluator

    def validate(self, lock_ref: ArtifactRef, test_ref: ArtifactRef, approval_id: str | None) -> None:
        """Check approval, lock and test references before evaluation."""

        if not approval_id:
            raise ApprovalRequiredError("final-test evaluation requires an approval ID")
        if lock_ref.artifact_id == test_ref.artifact_id:
            raise ApprovalRequiredError("locked model and test manifest must be distinct artifacts")

    def final_test(
        self,
        lock_ref: ArtifactRef,
        test_ref: ArtifactRef,
        approval_id: str | None,
        *,
        execute: bool = False,
    ) -> StageResult:
        """Evaluate the locked model exactly once (WP10)."""

        self.validate(lock_ref, test_ref, approval_id)
        raise NotImplementedError_("final_test", "WP10")


__all__ = ["EvaluationPipeline"]
