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
from .infrastructure.eda.cityscapes.adapter import CityscapesEDA
from .infrastructure.eda.kitti.adapter import KittiEDA
from .infrastructure.eda.router import EDARouter
from .infrastructure.settings import Settings, load_settings
from .infrastructure.storage.paths import PathResolver
from .infrastructure.storage.run_store import FileSystemRunStore
from .infrastructure.training.checkpoints import TorchCheckpointStore
from .infrastructure.training.device import TorchDeviceResolver
from .infrastructure.training.trainer import TorchTrainingEngine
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
    runs_root = PathResolver(settings.root).artifact_path("runs")
    run_store = FileSystemRunStore(runs_root)
    checkpoint_store = TorchCheckpointStore(run_store.run_dir)
    device_resolver = TorchDeviceResolver()
    experiment_pipeline = ExperimentPipeline(
        run_store=run_store,
        checkpoints=checkpoint_store,
        device=device_resolver,
        engine=TorchTrainingEngine(device_resolver, checkpoint_store),
    )
    return NotebookSession(
        settings,
        execution_mode=mode,
        approval_id=approval_id,
        data_pipeline=DataPipeline(bronze_backend, EDARouter(CityscapesEDA(settings.root), KittiEDA(settings.root))),
        experiment_pipeline=experiment_pipeline,
        evaluation_pipeline=EvaluationPipeline(),
        scene_pipeline=ScenePipeline(),
    )


__all__ = ["build_session"]
