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


__all__ = [
    "ArtifactStore",
    "DataQuality",
    "DatasetSource",
    "EDAService",
    "EvaluatorPort",
    "ModelRuntime",
    "Processor",
    "SceneFusionPort",
    "SplitEngine",
    "TrainerPort",
]
