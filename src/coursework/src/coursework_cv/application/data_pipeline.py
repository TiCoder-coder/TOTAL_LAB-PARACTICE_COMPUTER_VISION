"""Bronze -> audit -> split orchestration (WP02 scope).

The use-case boundary owns the stage contract and the authorization guard.
Concrete IO lives behind an injected backend (the bronze pipeline adapter in
the infrastructure layer), so the application layer never imports it.

Only acquisition, integrity audit and protected splitting are implemented in
this work package. Silver/Gold/EDA remain deferred and raise explicitly.
"""

from __future__ import annotations

from typing import Protocol

from ..domain.contracts import ArtifactRef, StageResult
from ..domain.eda import EDARequest
from ..domain.errors import NotImplementedError_
from ..domain.policies import Stage, StageStatus
from .ports import OfficialTrainEDA


class BronzeBackend(Protocol):
    """Infrastructure capability consumed by the data pipeline."""

    def acquire(self, dataset_id: str, *, extra_packages: tuple[str, ...] = ()) -> dict[str, object]:
        """Download configured packages for a dataset."""

    def extract(self, dataset_id: str) -> dict[str, object]:
        """Safely extract acquired archives."""

    def inventory(self, dataset_id: str) -> dict[str, object]:
        """Write the bronze inventory."""

    def audit(self, dataset_id: str) -> object:
        """Run the minimal integrity audit."""

    def split(self, dataset_id: str, *, freeze: bool = True) -> dict[str, object]:
        """Generate and freeze the protected split."""

    def verify_splits(self) -> dict[str, object]:
        """Re-verify frozen splits against bronze projections."""


class DataPipeline:
    """Use-case boundary for the data preparation stages."""

    stage = Stage.ACQUIRE

    def __init__(self, backend: BronzeBackend | None = None, eda_backend: OfficialTrainEDA | None = None) -> None:
        self._backend = backend
        self._eda_backend = eda_backend

    def _require_backend(self) -> BronzeBackend:
        if self._backend is None:
            raise NotImplementedError_("data pipeline backend", "WP02")
        return self._backend

    def acquire(self, dataset_id: str, archive_paths: tuple[str, ...] = (), *, execute: bool = False) -> StageResult:
        """Acquire a dataset into bronze and build the raw layer."""

        if not execute:
            return StageResult(status=StageStatus.NOT_RUN, stage=Stage.ACQUIRE, run_id=f"acquire-{dataset_id}-dryrun")
        backend = self._require_backend()
        result = backend.acquire(dataset_id, extra_packages=archive_paths)
        return StageResult(status=StageStatus.SUCCESS, stage=Stage.ACQUIRE, run_id=f"acquire-{dataset_id}", warnings=tuple(
            f"{p['package_id']}:{p['status']}" for p in result.get("packages", []) if p.get("status") != "downloaded"
        ))

    def extract(self, dataset_id: str, *, execute: bool = False) -> StageResult:
        """Extract acquired archives into bronze/raw."""

        if not execute:
            return StageResult(status=StageStatus.NOT_RUN, stage=Stage.ACQUIRE, run_id=f"extract-{dataset_id}-dryrun")
        self._require_backend().extract(dataset_id)
        return StageResult(status=StageStatus.SUCCESS, stage=Stage.ACQUIRE, run_id=f"extract-{dataset_id}")

    def inventory(self, dataset_id: str, *, execute: bool = False) -> StageResult:
        """Write the bronze raw inventory."""

        if not execute:
            return StageResult(status=StageStatus.NOT_RUN, stage=Stage.AUDIT, run_id=f"inventory-{dataset_id}-dryrun")
        self._require_backend().inventory(dataset_id)
        return StageResult(status=StageStatus.SUCCESS, stage=Stage.AUDIT, run_id=f"inventory-{dataset_id}")

    def audit(self, dataset_id: str, bronze_ref: ArtifactRef | None = None, *, execute: bool = False) -> StageResult:
        """Audit pairing and duplicates, then persist eligibility artifacts."""

        if not execute:
            return StageResult(status=StageStatus.NOT_RUN, stage=Stage.AUDIT, run_id=f"audit-{dataset_id}-dryrun")
        self._require_backend().audit(dataset_id)
        return StageResult(status=StageStatus.SUCCESS, stage=Stage.AUDIT, run_id=f"audit-{dataset_id}")

    def eda(self, audit_ref: ArtifactRef | None = None, *, scope: str = "inventory",
            split_ref: ArtifactRef | None = None, dataset_id: str = "cityscapes",
            run_id: str | None = None, execute: bool = False, approval_id: str | None = None) -> StageResult:
        if self._eda_backend is None:
            raise NotImplementedError_("eda backend", "WP03")
        request = EDARequest(dataset_id, scope, run_id)
        report = self._eda_backend.run(request, execute=execute, approval_id=approval_id)
        refs = ()
        if execute:
            refs = (ArtifactRef("eda", str(report["run_id"]), "1.0.0",
                                str(report["relative_path"]), str(report["sha256"])),)
        return StageResult(status=StageStatus.SUCCESS if execute else StageStatus.NOT_RUN,
                           stage=Stage.EDA, run_id=str(report.get("run_id", run_id or "eda-preview")),
                           output_refs=refs, warnings=(f"{dataset_id}/{scope} descriptive EDA",))

    def eda_report(self, run_id: str) -> dict[str, object]:
        if self._eda_backend is None:
            raise NotImplementedError_("eda report", "WP03")
        return self._eda_backend.read_report(run_id)

    def split(self, audit_ref: ArtifactRef | None, split_config: dict[str, object] | None, *, execute: bool = False) -> StageResult:
        """Create the frozen group-aware split."""

        if not execute:
            return StageResult(status=StageStatus.NOT_RUN, stage=Stage.SPLIT, run_id="split-dryrun")
        dataset_id = str((split_config or {}).get("dataset_id", ""))
        if not dataset_id:
            raise NotImplementedError_("split without dataset_id", "WP04")
        self._require_backend().split(dataset_id, freeze=bool((split_config or {}).get("freeze", True)))
        return StageResult(status=StageStatus.SUCCESS, stage=Stage.SPLIT, run_id=f"split-{dataset_id}")

    def preprocess(self, audit_ref: ArtifactRef, split_ref: ArtifactRef, *, execute: bool = False) -> StageResult:
        """Build canonical silver targets (deferred to WP05)."""

        raise NotImplementedError_("silver", "WP05")

    def verify_splits(self) -> dict[str, object] | None:
        """Verify frozen splits through the bronze backend, if wired."""

        if self._backend is None:
            return None
        return self._backend.verify_splits()

    def process(self, silver_ref: ArtifactRef, split_ref: ArtifactRef, *, execute: bool = False) -> StageResult:
        """Build model-ready gold manifests and loaders (deferred to WP06)."""

        raise NotImplementedError_("gold", "WP06")

    @staticmethod
    def not_run(stage: Stage, run_id: str) -> StageResult:
        """Return an explicit NOT_RUN result for dry-run/status reporting."""

        return StageResult(status=StageStatus.NOT_RUN, stage=stage, run_id=run_id)


__all__ = ["BronzeBackend", "DataPipeline"]
