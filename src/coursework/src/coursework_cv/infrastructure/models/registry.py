"""Model registry backed by ``src/config/models.yaml``.

The registry only describes approved variants; it never downloads weights.
A synthetic task model is available for infrastructure verification and is
clearly labelled as such (never registered as a real benchmark model).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ...domain.errors import ConfigError
from ...domain.policies import Task


@dataclass(frozen=True)
class RegisteredModel:
    """One model entry resolved from configuration."""

    model_id: str
    task: str
    provider: str
    revision: str
    checkpoint_id: str
    output_kind: str
    input_policy: dict[str, Any] = field(default_factory=dict)


class ModelRegistry:
    """Read-only registry over the validated ``models.yaml`` section."""

    def __init__(self, models_config: dict[str, Any]) -> None:
        entries = models_config.get("models")
        if not isinstance(entries, dict) or not entries:
            raise ConfigError("models.yaml must define a non-empty 'models' mapping")
        self._entries = entries

    def list(self) -> tuple[str, ...]:
        """Return every registered model ID."""

        return tuple(sorted(self._entries))

    def get(self, model_id: str) -> RegisteredModel:
        """Return one registered model.

        Raises:
            ConfigError: when the model is not registered.
        """

        entry = self._entries.get(model_id)
        if entry is None:
            raise ConfigError(
                f"unknown model_id: {model_id!r}",
                context={"registered": self.list()},
            )
        return RegisteredModel(
            model_id=model_id,
            task=str(entry["task"]),
            provider=str(entry["provider"]),
            revision=str(entry["revision"]),
            checkpoint_id=str(entry["checkpoint_id"]),
            output_kind=str(entry["output_kind"]),
            input_policy=dict(entry.get("input_policy") or {}),
        )

    def by_task(self, task: Task) -> tuple[RegisteredModel, ...]:
        """Return every model registered for a task."""

        return tuple(self.get(model_id) for model_id in self.list() if self._entries[model_id].get("task") == task.value)


__all__ = ["ModelRegistry", "RegisteredModel"]
