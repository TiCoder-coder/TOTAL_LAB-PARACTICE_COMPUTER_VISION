"""Training strategies: initialization and fine-tuning policies.

Strategy objects decide *how* a model is initialized before the shared training
engine runs. They never train and never touch the test set.
"""

from __future__ import annotations

from dataclasses import dataclass

from ...domain.errors import RetrainingError
from ...domain.policies import InitializationMode


@dataclass(frozen=True)
class InitializationPlan:
    """Resolved initialization decision for a run."""

    mode: InitializationMode
    source_run_id: str | None = None
    source_checkpoint: str | None = None
    frozen_modules: tuple[str, ...] = ()
    missing_keys: tuple[str, ...] = ()
    unexpected_keys: tuple[str, ...] = ()
    reinitialized: tuple[str, ...] = ()


def plan_initialization(mode: InitializationMode, *, source_run_id: str | None = None, source_checkpoint: str | None = None, freeze: tuple[str, ...] = ()) -> InitializationPlan:
    """Build an initialization plan and validate its preconditions.

    Raises:
        RetrainingError: when a weight-inheriting mode has no source.
    """

    if mode is not InitializationMode.SCRATCH and not (source_run_id and source_checkpoint):
        raise RetrainingError(
            f"initialization mode {mode.value!r} requires a source run and checkpoint",
            context={"mode": mode.value},
        )
    return InitializationPlan(
        mode=mode,
        source_run_id=source_run_id,
        source_checkpoint=source_checkpoint,
        frozen_modules=freeze,
    )


def apply_freeze(model, module_prefixes: tuple[str, ...]) -> tuple[str, ...]:
    """Freeze parameters whose qualified name starts with a prefix.

    Returns the frozen parameter names.
    """

    frozen = []
    for name, parameter in model.named_parameters():
        if any(name.startswith(prefix) for prefix in module_prefixes):
            parameter.requires_grad = False
            frozen.append(name)
    return tuple(frozen)


def load_initial_weights(model, state_dict: dict, *, policy: str = "strict") -> InitializationPlan:
    """Load parent weights into a fresh model and report the outcome.

    ``policy='strict'`` rejects any mismatch. ``policy='partial'`` allows a
    mismatch only when explicitly requested, and reports what was reloaded.

    Raises:
        RetrainingError: when the checkpoint is incompatible under the policy.
    """

    model_keys = dict(model.named_parameters())
    model_keys.update(dict(model.named_buffers()))
    missing = tuple(sorted(set(model_keys) - set(state_dict)))
    unexpected = tuple(sorted(set(state_dict) - set(model_keys)))
    shape_mismatch = tuple(
        sorted(
            key
            for key in set(model_keys) & set(state_dict)
            if tuple(model_keys[key].shape) != tuple(state_dict[key].shape)
        )
    )
    if policy == "strict" and (missing or unexpected or shape_mismatch):
        raise RetrainingError(
            "parent checkpoint is incompatible with the target model",
            context={"missing": missing[:10], "unexpected": unexpected[:10], "shape_mismatch": shape_mismatch[:10]},
        )
    compatible = {key: value for key, value in state_dict.items() if key in model_keys and key not in shape_mismatch}
    model.load_state_dict(compatible, strict=False)
    return InitializationPlan(
        mode=InitializationMode.CHECKPOINT,
        missing_keys=missing,
        unexpected_keys=unexpected,
        reinitialized=shape_mismatch,
    )


__all__ = ["InitializationPlan", "apply_freeze", "load_initial_weights", "plan_initialization"]
