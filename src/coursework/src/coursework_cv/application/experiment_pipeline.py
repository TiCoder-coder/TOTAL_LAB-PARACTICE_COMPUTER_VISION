"""Experiment lifecycle: prepare, train on train/validation, lock a model.

The final test is intentionally absent from this module so training code has no
code path to it.
"""

from __future__ import annotations

from ..domain.contracts import ArtifactRef, StageResult
from ..domain.errors import NotImplementedError_


class ExperimentPipeline:
    """Use-case boundary for training and model locking."""

    def prepare(self, experiment_id: str, gold_ref: ArtifactRef, *, execute: bool = False) -> StageResult:
        """Validate lineage/configuration and reserve a run (WP07-WP08)."""

        raise NotImplementedError_("prepare", "WP08")

    def train(self, run_id: str, *, execute: bool = False) -> StageResult:
        """Run a pilot or training job without final-test access (WP09)."""

        raise NotImplementedError_("train", "WP09")

    def lock(self, run_id: str, validation_ref: ArtifactRef, approval_id: str, *, execute: bool = False) -> StageResult:
        """Freeze the best checkpoint after owner approval (WP09)."""

        raise NotImplementedError_("lock", "WP09")


__all__ = ["ExperimentPipeline"]
