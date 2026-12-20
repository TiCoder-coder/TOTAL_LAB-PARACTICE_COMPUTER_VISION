"""Filesystem-backed artifact store.

WP01 implements the read/verify/reserve foundation. Transactional stage commit
(atomic publish with manifest hashing) is implemented here as a minimal, tested
path: a stage directory is written to a temporary sibling and renamed into
place, and refused when the destination already exists (no overwrite).
"""

from __future__ import annotations

import json
import os
import shutil
import tempfile
import uuid
from collections.abc import Iterable
from pathlib import Path

from ...domain.contracts import ArtifactRef
from ...domain.errors import DataIntegrityError, StageError
from .integrity import sha256_file
from .paths import PathResolver


class FileSystemArtifactStore:
    """Artifact store rooted at ``artifacts/`` inside the coursework root."""

    def __init__(self, resolver: PathResolver) -> None:
        self._resolver = resolver

    def read_manifest(self, ref: ArtifactRef) -> dict[str, object]:
        """Read a manifest JSON file and verify its digest against the reference."""

        manifest_path = self._resolver.resolve(ref.relative_path, must_exist=True)
        actual = sha256_file(manifest_path)
        if actual != ref.sha256:
            raise DataIntegrityError(
                f"manifest hash mismatch for {ref.artifact_id}",
                context={"expected": ref.sha256, "actual": actual},
            )
        try:
            payload = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise DataIntegrityError(f"manifest is not valid JSON: {ref.relative_path}") from exc
        if not isinstance(payload, dict):
            raise DataIntegrityError(f"manifest must be a JSON object: {ref.relative_path}")
        return payload

    def commit_stage(self, stage_ref: ArtifactRef, files: Iterable[Path]) -> ArtifactRef:
        """Atomically publish a stage directory; never overwrites an existing one."""

        destination = self._resolver.resolve(stage_ref.relative_path)
        if destination.exists():
            raise StageError(
                f"artifact already exists, refusing to overwrite: {stage_ref.relative_path}",
                context={"artifact_id": stage_ref.artifact_id},
            )
        destination.parent.mkdir(parents=True, exist_ok=True)
        staging = Path(tempfile.mkdtemp(prefix=f".staging-{stage_ref.artifact_id}-", dir=destination.parent))
        try:
            for index, source in enumerate(sorted(files, key=lambda p: p.name)):
                target = staging / f"{index:04d}_{source.name}"
                shutil.copy2(source, target)
            os.replace(staging, destination)
        except Exception:
            shutil.rmtree(staging, ignore_errors=True)
            raise
        return stage_ref

    def verify_ref(self, ref: ArtifactRef) -> bool:
        """Return whether the referenced manifest still matches its digest."""

        try:
            self.read_manifest(ref)
        except (DataIntegrityError, StageError):
            return False
        return True

    def reserve_run(self, run_id: str) -> Path:
        """Create a unique run directory or fail when it is already reserved."""

        if not run_id:
            raise StageError("run_id must not be empty")
        base = self._resolver.artifact_path("runs")
        base.mkdir(parents=True, exist_ok=True)
        run_dir = base / run_id
        try:
            run_dir.mkdir()
        except FileExistsError as exc:
            raise StageError(f"run already reserved: {run_id}") from exc
        (run_dir / "run.lock").write_text(
            json.dumps({"run_id": run_id, "token": uuid.uuid4().hex}), encoding="utf-8"
        )
        return run_dir


__all__ = ["FileSystemArtifactStore"]
