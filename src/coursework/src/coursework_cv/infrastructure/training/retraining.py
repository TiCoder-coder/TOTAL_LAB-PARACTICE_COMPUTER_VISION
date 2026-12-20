"""Retraining preparation: mode semantics and lineage construction.

This module only decides *how a new run starts*. Orchestration (creating the
run, writing lineage, invoking training) belongs to the application layer.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ...domain.contracts import RetrainingSpec, RunLineage
from ...domain.errors import RetrainingError
from ...domain.policies import InitializationMode, TrainingMode

# How each retraining mode treats inherited state.
MODE_SEMANTICS: dict[TrainingMode, dict[str, bool]] = {
    TrainingMode.RETRAIN_FROM_SCRATCH: {"load_weights": False, "keep_optimizer": False, "keep_epoch": False},
    TrainingMode.RETRAIN_FROM_PRETRAINED: {"load_weights": True, "keep_optimizer": False, "keep_epoch": False},
    TrainingMode.WARM_START_RETRAINING: {"load_weights": True, "keep_optimizer": False, "keep_epoch": False},
    TrainingMode.FINE_TUNING: {"load_weights": True, "keep_optimizer": False, "keep_epoch": False},
    TrainingMode.RESUME_TRAINING: {"load_weights": True, "keep_optimizer": True, "keep_epoch": True},
    TrainingMode.INITIAL_TRAINING: {"load_weights": False, "keep_optimizer": False, "keep_epoch": False},
}


@dataclass(frozen=True)
class RetrainingPlan:
    """Resolved plan for a retraining session."""

    mode: TrainingMode
    initialization: InitializationMode
    parent_run_id: str
    source_checkpoint: str | None
    load_weights: bool
    keep_optimizer: bool
    keep_epoch: bool
    lineage: RunLineage
    frozen_modules: tuple[str, ...] = field(default=())

    @property
    def fresh_optimizer(self) -> bool:
        return not self.keep_optimizer


def plan_retraining(
    spec: RetrainingSpec,
    mode: TrainingMode,
    *,
    parent_experiment_id: str,
    parent_config_hash: str,
    current_config_hash: str,
    parent_dataset_version: str,
    current_dataset_version: str,
) -> RetrainingPlan:
    """Validate a retraining spec and produce its plan and lineage.

    Raises:
        RetrainingError: when the mode or initialization is inconsistent.
    """

    semantics = MODE_SEMANTICS.get(mode)
    if semantics is None or mode is TrainingMode.RESUME_TRAINING or mode is TrainingMode.INITIAL_TRAINING:
        raise RetrainingError(f"{mode.value} is not a retraining mode")
    if mode is TrainingMode.RETRAIN_FROM_SCRATCH and spec.initialization_mode is not InitializationMode.SCRATCH:
        raise RetrainingError("RETRAIN_FROM_SCRATCH requires scratch initialization")
    if mode is TrainingMode.WARM_START_RETRAINING and spec.initialization_mode is not InitializationMode.CHECKPOINT:
        raise RetrainingError("WARM_START_RETRAINING requires checkpoint initialization")
    if mode is TrainingMode.RETRAIN_FROM_PRETRAINED and spec.initialization_mode is not InitializationMode.PRETRAINED:
        raise RetrainingError("RETRAIN_FROM_PRETRAINED requires pretrained initialization")
    lineage = RunLineage(
        parent_run_id=spec.parent_run_id,
        parent_experiment_id=parent_experiment_id,
        source_checkpoint_ref=None if spec.initialization_mode is InitializationMode.SCRATCH else f"{spec.parent_run_id}/{spec.checkpoint}",
        source_checkpoint_sha256=None,
        initialization_mode=spec.initialization_mode.value,
        retrain_reason=spec.retrain_reason,
        previous_config_hash=parent_config_hash,
        current_config_hash=current_config_hash,
        previous_dataset_version=parent_dataset_version,
        current_dataset_version=current_dataset_version,
    )
    return RetrainingPlan(
        mode=mode,
        initialization=spec.initialization_mode,
        parent_run_id=spec.parent_run_id,
        source_checkpoint=None if spec.initialization_mode is InitializationMode.SCRATCH else spec.checkpoint,
        load_weights=semantics["load_weights"],
        keep_optimizer=semantics["keep_optimizer"],
        keep_epoch=semantics["keep_epoch"],
        lineage=lineage,
    )


__all__ = ["MODE_SEMANTICS", "RetrainingPlan", "plan_retraining"]
