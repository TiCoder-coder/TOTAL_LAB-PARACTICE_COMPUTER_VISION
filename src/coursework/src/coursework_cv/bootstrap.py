"""Composition root.

The only module allowed to import every layer: it loads configuration,
constructs the path resolver, wires the foundation adapters into the
application pipelines and returns a :class:`NotebookSession`.

Importing this module has no side effects. Nothing downloads data or weights,
initializes a GPU backend or runs a model until a stage is explicitly executed.
"""

from __future__ import annotations

from pathlib import Path

from .application.data_pipeline import DataPipeline
from .application.evaluation_pipeline import EvaluationPipeline
from .application.experiment_pipeline import ExperimentPipeline
from .application.scene_pipeline import ScenePipeline
from .domain.errors import ApprovalRequiredError, ConfigError
from .domain.policies import ExecutionMode
from .infrastructure.datasets.pipeline import BronzePipeline
from .infrastructure.settings import Settings, load_settings
from .infrastructure.storage.paths import PathResolver
from .presentation.notebook_api import NotebookSession

VALID_EXECUTION_MODES = frozenset(mode.value for mode in ExecutionMode)


def build_session(
    root: Path | str,
    config_dir: Path | str | None = None,
    execution_mode: str = ExecutionMode.READ_ONLY.value,
    approval_id: str | None = None,
) -> NotebookSession:
    """Build a wired session for the given coursework root.

    Args:
        root: coursework root directory.
        config_dir: optional configuration directory override (relative to root).
        execution_mode: ``read_only`` (default) or ``approved``.
        approval_id: required when ``execution_mode`` is ``approved``.

    Raises:
        ConfigError: invalid root, configuration or execution mode.
        ApprovalRequiredError: approved mode without an approval ID.
    """

    try:
        mode = ExecutionMode(execution_mode)
    except ValueError as exc:
        raise ConfigError(
            f"unknown execution mode: {execution_mode!r}",
            context={"allowed": sorted(VALID_EXECUTION_MODES)},
        ) from exc
    if mode is ExecutionMode.APPROVED and not approval_id:
        raise ApprovalRequiredError("approved execution mode requires an approval ID")

    root_path = Path(root)
    settings: Settings = load_settings(root_path, Path(config_dir) if config_dir is not None else None)
    resolver = PathResolver(settings.root)
    if not resolver.is_within_root(settings.config_dir):
        raise ConfigError("configuration directory escapes the coursework root")

    bronze_backend = BronzePipeline(settings.root, settings)
    return NotebookSession(
        settings,
        execution_mode=mode,
        approval_id=approval_id,
        data_pipeline=DataPipeline(bronze_backend),
        experiment_pipeline=ExperimentPipeline(),
        evaluation_pipeline=EvaluationPipeline(),
        scene_pipeline=ScenePipeline(),
    )


__all__ = ["build_session"]
