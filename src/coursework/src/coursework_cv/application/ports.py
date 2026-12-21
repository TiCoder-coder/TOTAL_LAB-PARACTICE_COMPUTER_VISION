"""Ports (interfaces) consumed by application use cases.

Ports are declared with :class:`typing.Protocol` so infrastructure adapters
can satisfy them structurally without importing the application layer being
required the other way around. No concrete adapter is imported here.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Protocol, runtime_checkable

from ..domain.contracts import ArtifactRef, SampleRecord, SplitAssignment, StageResult
from ..domain.eda import EDARequest


class OfficialTrainEDA(Protocol):
    def run(self, request: EDARequest, *, execute: bool = False, approval_id: str | None = None) -> dict[str, object]: ...

    def read_report(self, run_id: str) -> dict[str, object]: ...


@runtime_checkable
class DatasetSource(Protocol):
    """Discover and pair raw dataset records from the bronze layer."""

    def scan(self, dataset_id: str) -> Sequence[SampleRecord]:
        """Return every discovered sample record for a dataset."""


@runtime_checkable
class ArtifactStore(Protocol):
    """Persist and verify versioned artifacts."""

    def read_manifest(self, ref: ArtifactRef) -> dict[str, object]:
        """Read and hash-verify the manifest behind an artifact reference."""

    def commit_stage(self, stage_ref: ArtifactRef, files: Iterable[Path]) -> ArtifactRef:
        """Atomically publish a stage output and return its reference."""

    def verify_ref(self, ref: ArtifactRef) -> bool:
        """Return whether an artifact reference still resolves to valid bytes."""

    def reserve_run(self, run_id: str) -> Path:
        """Reserve a unique run directory or fail if it is already locked."""


@runtime_checkable
class DataQuality(Protocol):
    """Audit raw records for pairing, shape, dtype and duplicate issues."""

    def audit_records(self, records: Sequence[SampleRecord]) -> dict[str, object]:
        """Return eligible, rejected and duplicate-cluster metadata."""


@runtime_checkable
class EDAService(Protocol):
    """Produce descriptive statistics for inventory or training scopes."""

    def summarize_inventory(self, records: Sequence[SampleRecord]) -> dict[str, object]:
        """Summarize test-neutral metadata before splitting."""

    def summarize_training(self, split: Sequence[SplitAssignment]) -> dict[str, object]:
        """Summarize only the training split for model-fit decisions."""


@runtime_checkable
class SplitEngine(Protocol):
    """Generate deterministic, group-aware split assignments."""

    def generate_split(self, records: Sequence[SampleRecord], config: dict[str, object]) -> Sequence[SplitAssignment]:
        """Assign every eligible sample to exactly one experiment split."""

    def validate_disjoint(self, assignments: Sequence[SplitAssignment]) -> None:
        """Raise if any group or sample leaks across splits."""


@runtime_checkable
class Processor(Protocol):
    """Build canonical (silver) or model-ready (gold) representations."""

    def build_semantic_record(self, record: SampleRecord) -> dict[str, object]:
        """Return canonical semantic target metadata for one sample."""

    def build_depth_record(self, record: SampleRecord) -> dict[str, object]:
        """Return canonical metric depth and valid-mask metadata for one sample."""


@runtime_checkable
class ModelRuntime(Protocol):
    """Lazy-loaded model adapter; implementations must never download on import."""

    @property
    def is_loaded(self) -> bool:
        """Return whether weights have been resolved and loaded."""

    def load(self) -> None:
        """Resolve approved local weights and load the model."""

    def predict(self, inputs: object) -> object:
        """Run a forward pass on prepared inputs."""


@runtime_checkable
class TrainerPort(Protocol):
    """Training lifecycle limited to train/validation data."""

    def fit(self, run_id: str, config: dict[str, object]) -> StageResult:
        """Train and return the stage result; must not access the final test."""


@runtime_checkable
class EvaluatorPort(Protocol):
    """Protected final-test evaluation."""

    def evaluate(self, lock_ref: ArtifactRef, test_ref: ArtifactRef, approval_id: str) -> StageResult:
        """Evaluate a locked model against a protected test manifest."""


@runtime_checkable
class SceneFusionPort(Protocol):
    """Align semantic and depth outputs and summarize a traffic scene."""

    def align_outputs(self, semantic: object, depth: object) -> object:
        """Map both predictions back onto the original image grid."""

    def summarize_scene(self, fused: object) -> dict[str, object]:
        """Return class statistics and a deterministic scene summary."""


@runtime_checkable
class DeviceResolverPort(Protocol):
    """Resolve the requested compute backend without silent fallback."""

    def resolve(self, requested: str) -> dict[str, object]:
        """Return the effective device description or raise on failure."""


@runtime_checkable
class ModelFactoryPort(Protocol):
    """Build a trainable model from a registered specification."""

    def build(self, model_id: str, task: str, *, seed: int) -> object:
        """Return a fresh model instance (no implicit weight download)."""


@runtime_checkable
class TrainingEnginePort(Protocol):
    """Execute one training session for a run and return its stage result."""

    def execute(self, request: object) -> StageResult:
        """Run (or resume) training without ever touching the final test."""


@runtime_checkable
class RunStorePort(Protocol):
    """Persist run manifests, lineage, status and locks."""

    def create_run(self, manifest: object) -> Path:
        """Create a new run directory and write its manifest (fails if it exists)."""

    def read_manifest(self, run_id: str) -> dict[str, object]:
        """Read a run manifest by run ID."""

    def write_status(self, run_id: str, status: str) -> None:
        """Atomically persist the run lifecycle status."""

    def read_status(self, run_id: str) -> str:
        """Return the persisted run lifecycle status."""

    def list_runs(self, experiment_id: str | None = None) -> Sequence[str]:
        """List run IDs, optionally filtered by experiment."""

    def acquire_lock(self, run_id: str, session_id: str) -> Path:
        """Take an exclusive run lock or fail if another owner holds it."""

    def release_lock(self, run_id: str) -> None:
        """Release the run lock held by this process."""

    def run_dir(self, run_id: str) -> Path:
        """Return the run directory path."""


@runtime_checkable
class CheckpointStorePort(Protocol):
    """Persist and load complete training checkpoints."""

    def save(self, run_id: str, state: object, *, kind: str) -> object:
        """Atomically publish a checkpoint and return its reference."""

    def load(self, run_id: str, selector: str) -> object:
        """Load and verify a checkpoint by selector (``last``/``best``/``epoch_N``)."""

    def list(self, run_id: str) -> Sequence[object]:
        """List available checkpoint references."""


@runtime_checkable
class MetricsLoggerPort(Protocol):
    """Persist metrics durably and append-only."""

    def log_step(self, run_id: str, record: object) -> None:
        """Append one metric record."""

    def log_epoch(self, run_id: str, record: object) -> None:
        """Append one epoch-level record."""

    def read_history(self, run_id: str) -> Sequence[dict[str, object]]:
        """Return the committed metric history for reconciliation."""


__all__ = [
    "ArtifactStore",
    "CheckpointStorePort",
    "DataQuality",
    "DatasetSource",
    "DeviceResolverPort",
    "EDAService",
    "EvaluatorPort",
    "MetricsLoggerPort",
    "ModelFactoryPort",
    "ModelRuntime",
    "Processor",
    "RunStorePort",
    "SceneFusionPort",
    "SplitEngine",
    "TrainerPort",
    "TrainingEnginePort",
]
