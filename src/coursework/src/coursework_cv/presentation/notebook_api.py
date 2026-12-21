"""Notebook facade over the application layer.

Notebook cells call ``build_session`` once and then only these methods. The
session defaults to read-only and refuses write/execute actions unless it was
constructed with ``execution_mode='approved'`` and an approval ID.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from ..domain.errors import ApprovalRequiredError
from ..domain.policies import ExecutionMode

if TYPE_CHECKING:
    from ..application.data_pipeline import DataPipeline
    from ..application.evaluation_pipeline import EvaluationPipeline
    from ..application.experiment_pipeline import ExperimentPipeline
    from ..application.scene_pipeline import ScenePipeline
    from ..domain.contracts import ArtifactRef, StageResult
    from ..infrastructure.settings import Settings


class NotebookSession:
    """Read-only-by-default facade exposed to notebook cells and the CLI."""

    def __init__(
        self,
        settings: Settings,
        *,
        execution_mode: ExecutionMode = ExecutionMode.READ_ONLY,
        approval_id: str | None = None,
        data_pipeline: DataPipeline | None = None,
        experiment_pipeline: ExperimentPipeline | None = None,
        evaluation_pipeline: EvaluationPipeline | None = None,
        scene_pipeline: ScenePipeline | None = None,
    ) -> None:
        if execution_mode is ExecutionMode.APPROVED and not approval_id:
            raise ApprovalRequiredError("approved execution mode requires an approval ID")
        self._settings = settings
        self._execution_mode = execution_mode
        self._approval_id = approval_id
        self._data = data_pipeline
        self._experiment = experiment_pipeline
        self._evaluation = evaluation_pipeline
        self._scene = scene_pipeline

    @property
    def settings(self) -> Settings:
        """Validated configuration backing this session."""

        return self._settings

    @property
    def root(self) -> Path:
        """Resolved coursework root."""

        return self._settings.root

    @property
    def execution_mode(self) -> ExecutionMode:
        """Current execution mode (read-only by default)."""

        return self._execution_mode

    @property
    def approval_id(self) -> str | None:
        """Approval identifier for approved sessions."""

        return self._approval_id

    def _guard_execution(self, execute: bool) -> None:
        if not execute:
            return
        if self._execution_mode is not ExecutionMode.APPROVED:
            raise ApprovalRequiredError("execute=True requires an approved session")
        if not self._approval_id:
            raise ApprovalRequiredError("execute=True requires an approval ID")

    def summary(self) -> dict[str, object]:
        """Return a small status dictionary for the notebook's setup section."""

        return {
            "root": str(self._settings.root),
            "config_dir": str(self._settings.config_dir),
            "config_sha256": self._settings.digest,
            "execution_mode": self._execution_mode.value,
            "pending_decisions": list(self._settings.unresolved()),
        }

    def acquire(self, dataset_id: str, archive_paths: tuple[str, ...] = (), *, execute: bool = False) -> StageResult:
        """Acquire a dataset into bronze."""

        self._guard_execution(execute)
        if self._data is None:
            raise ApprovalRequiredError("data pipeline is not wired in this session")
        return self._data.acquire(dataset_id, archive_paths, execute=execute)

    def extract(self, dataset_id: str, *, execute: bool = False) -> StageResult:
        """Extract acquired archives into bronze/raw."""

        self._guard_execution(execute)
        if self._data is None:
            raise ApprovalRequiredError("data pipeline is not wired in this session")
        return self._data.extract(dataset_id, execute=execute)

    def inventory(self, dataset_id: str, *, execute: bool = False) -> StageResult:
        """Write the bronze raw inventory."""

        self._guard_execution(execute)
        if self._data is None:
            raise ApprovalRequiredError("data pipeline is not wired in this session")
        return self._data.inventory(dataset_id, execute=execute)

    def audit(self, dataset_id: str, bronze_ref: ArtifactRef | None = None, *, execute: bool = False) -> StageResult:
        """Audit bronze records and build eligibility artifacts."""

        self._guard_execution(execute)
        if self._data is None:
            raise ApprovalRequiredError("data pipeline is not wired in this session")
        return self._data.audit(dataset_id, bronze_ref, execute=execute)

    def eda(self, audit_ref: ArtifactRef | None = None, *, scope: str = "inventory",
            split_ref: ArtifactRef | None = None, dataset_id: str = "cityscapes",
            run_id: str | None = None, execute: bool = False) -> StageResult:
        self._guard_execution(execute)
        if self._data is None:
            raise ApprovalRequiredError("data pipeline is not wired in this session")
        return self._data.eda(audit_ref, scope=scope, split_ref=split_ref, dataset_id=dataset_id,
                              run_id=run_id, execute=execute, approval_id=self._approval_id)

    def eda_report(self, run_id: str) -> dict[str, object]:
        if self._data is None:
            raise ApprovalRequiredError("data pipeline is not wired in this session")
        return self._data.eda_report(run_id)

    def split(self, audit_ref: ArtifactRef | None, split_config: dict[str, object], *, execute: bool = False) -> StageResult:
        """Generate and freeze the protected split."""

        self._guard_execution(execute)
        if self._data is None:
            raise ApprovalRequiredError("data pipeline is not wired in this session")
        return self._data.split(audit_ref, split_config, execute=execute)

    def verify_splits(self) -> StageResult:
        """Re-verify every frozen split manifest against bronze projections."""

        from ..domain.contracts import StageResult
        from ..domain.policies import Stage, StageStatus

        report = self._data.verify_splits() if self._data is not None else None
        if report is None:
            raise ApprovalRequiredError("data pipeline is not wired in this session")
        status = StageStatus.SUCCESS if report.get("passed") else StageStatus.FAILED
        return StageResult(status=status, stage=Stage.SPLIT, run_id="verify-split", warnings=(str(report),) if status is StageStatus.FAILED else ())

    def preprocess(self, audit_ref: ArtifactRef, split_ref: ArtifactRef, *, execute: bool = False) -> StageResult:
        """Build silver targets (deferred to WP05)."""

        self._guard_execution(execute)
        if self._data is None:
            raise ApprovalRequiredError("data pipeline is not wired in this session")
        return self._data.preprocess(audit_ref, split_ref, execute=execute)

    def process(self, silver_ref: ArtifactRef, split_ref: ArtifactRef, *, execute: bool = False) -> StageResult:
        """Build gold manifests (deferred to WP06)."""

        self._guard_execution(execute)
        if self._data is None:
            raise ApprovalRequiredError("data pipeline is not wired in this session")
        return self._data.process(silver_ref, split_ref, execute=execute)

    def prepare_experiment(self, experiment_id: str, gold_ref: ArtifactRef, *, execute: bool = False) -> StageResult:
        """Prepare a training run (deferred to WP08)."""

        self._guard_execution(execute)
        if self._experiment is None:
            raise ApprovalRequiredError("experiment pipeline is not wired in this session")
        return self._experiment.prepare(experiment_id, gold_ref, execute=execute)

    def train(self, request, *, execute: bool = False) -> StageResult:
        """Train a reserved run with a fully-resolved training request."""

        self._guard_execution(execute)
        if self._experiment is None:
            raise ApprovalRequiredError("experiment pipeline is not wired in this session")
        return self._experiment.train(request, execute=execute)

    def resume(self, spec, request, *, execute: bool = False) -> StageResult:
        """Resume an existing run from a committed checkpoint."""

        self._guard_execution(execute)
        if self._experiment is None:
            raise ApprovalRequiredError("experiment pipeline is not wired in this session")
        return self._experiment.resume(spec, request, execute=execute)

    def retrain(self, spec, request, *, execute: bool = False) -> StageResult:
        """Create a new run derived from a parent run and train it."""

        self._guard_execution(execute)
        if self._experiment is None:
            raise ApprovalRequiredError("experiment pipeline is not wired in this session")
        return self._experiment.retrain(spec, request, execute=execute)

    def inspect_run(self, run_id: str) -> dict[str, object]:
        """Read-only view of a run's manifest, status and lineage."""

        if self._experiment is None:
            raise ApprovalRequiredError("experiment pipeline is not wired in this session")
        return self._experiment.inspect_run(run_id)

    def compare_runs(self, left: str, right: str) -> dict[str, object]:
        """Compare two runs (read-only)."""

        if self._experiment is None:
            raise ApprovalRequiredError("experiment pipeline is not wired in this session")
        return self._experiment.compare_runs((left, right))

    def lock(self, run_id: str, validation_report_ref: ArtifactRef, approval_id: str, *, execute: bool = False) -> StageResult:
        """Lock a validated checkpoint (deferred to WP09)."""

        self._guard_execution(execute)
        if self._experiment is None:
            raise ApprovalRequiredError("experiment pipeline is not wired in this session")
        return self._experiment.lock(run_id, validation_report_ref, approval_id, execute=execute)

    def final_test(self, lock_ref: ArtifactRef, test_ref: ArtifactRef, approval_id: str, *, execute: bool = False) -> StageResult:
        """Protected final evaluation (deferred to WP10)."""

        self._guard_execution(execute)
        if self._evaluation is None:
            raise ApprovalRequiredError("evaluation pipeline is not wired in this session")
        return self._evaluation.final_test(lock_ref, test_ref, approval_id, execute=execute)

    def analyze_scene(self, image_path: str, segmentation_ref: ArtifactRef, depth_ref: ArtifactRef, *, execute: bool = False) -> StageResult:
        """Fuse semantic and depth predictions on one image (deferred to WP11)."""

        self._guard_execution(execute)
        if self._scene is None:
            raise ApprovalRequiredError("scene pipeline is not wired in this session")
        return self._scene.analyze_scene(image_path, segmentation_ref, depth_ref, execute=execute)

    def render(self, html: str) -> str:
        """Return prepared HTML for display in a notebook cell."""

        return html


__all__ = ["NotebookSession"]
