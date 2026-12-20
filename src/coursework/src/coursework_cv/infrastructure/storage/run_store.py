"""Run store: hierarchical run directories, manifests, status and locking.

Layout (under ``artifacts/runs/``)::

    <task>/<model_id>/<experiment_id>/<run_id>/
        checkpoints/ metrics/ logs/ tensorboard/ figures/
        config.yaml environment.json run_manifest.json status.json

All metadata writes are atomic (temp file + rename) and every mutation of a run
must hold its run-level lock.
"""

from __future__ import annotations

import json
import os
import socket
import tempfile
import uuid
from collections.abc import Mapping, Sequence
from datetime import datetime, timezone
from pathlib import Path
from ...domain.contracts import RunLineage, RunManifest
from ...domain.errors import RunLockError, StageError
from ...domain.policies import Task, TrainingMode

RUN_SUBDIRS = ("checkpoints", "metrics", "logs", "tensorboard", "figures")
MANIFEST_FILE = "run_manifest.json"
STATUS_FILE = "status.json"
LOCK_FILE = ".run.lock"


def _atomic_write_json(path: Path, payload: Mapping[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, default=str)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise


def _manifest_payload(manifest: RunManifest) -> dict[str, object]:
    return {
        "run_id": manifest.run_id,
        "experiment_id": manifest.experiment_id,
        "model_id": manifest.model_id,
        "task": manifest.task.value,
        "training_mode": manifest.training_mode.value,
        "dataset_id": manifest.dataset_id,
        "data_version": manifest.data_version,
        "gold_ref": manifest.gold_ref,
        "split_version": manifest.split_version,
        "config_sha256": manifest.config_sha256,
        "code_version": manifest.code_version,
        "created_at": manifest.created_at.isoformat(),
        "lineage": {
            "parent_run_id": manifest.lineage.parent_run_id,
            "parent_experiment_id": manifest.lineage.parent_experiment_id,
            "source_checkpoint_ref": manifest.lineage.source_checkpoint_ref,
            "source_checkpoint_sha256": manifest.lineage.source_checkpoint_sha256,
            "initialization_mode": manifest.lineage.initialization_mode,
            "retrain_reason": manifest.lineage.retrain_reason,
            "previous_config_hash": manifest.lineage.previous_config_hash,
            "current_config_hash": manifest.lineage.current_config_hash,
            "previous_dataset_version": manifest.lineage.previous_dataset_version,
            "current_dataset_version": manifest.lineage.current_dataset_version,
            "created_at": manifest.lineage.created_at.isoformat(),
        },
    }


class FileSystemRunStore:
    """Filesystem run store rooted at ``artifacts/runs``."""

    def __init__(self, runs_root: Path) -> None:
        self._root = runs_root
        self._locks: dict[str, Path] = {}

    @property
    def root(self) -> Path:
        return self._root

    # ------------------------------------------------------------ discovery

    def _find(self, run_id: str) -> Path:
        matches = list(self._root.glob(f"*/*/*/{run_id}")) if self._root.is_dir() else []
        if not matches:
            raise StageError(f"unknown run: {run_id!r}", context={"runs_root": str(self._root)})
        if len(matches) > 1:
            raise StageError(f"run ID is ambiguous: {run_id!r}", context={"matches": [str(m) for m in matches]})
        return matches[0]

    def run_dir(self, run_id: str) -> Path:
        """Return the run directory path."""

        return self._find(run_id)

    # -------------------------------------------------------------- creation

    def create_run(self, manifest: RunManifest) -> Path:
        """Create a new run directory with manifest, status and subdirectories.

        Raises:
            StageError: when the run ID already exists (never overwrite).
        """

        run_dir = self._root / manifest.task.value / manifest.model_id / manifest.experiment_id / manifest.run_id
        if run_dir.exists():
            raise StageError(f"run already exists: {manifest.run_id}", context={"path": str(run_dir)})
        try:
            run_dir.mkdir(parents=True)
        except FileExistsError as exc:  # concurrent creation
            raise StageError(f"run already exists: {manifest.run_id}") from exc
        for sub in RUN_SUBDIRS:
            (run_dir / sub).mkdir()
        _atomic_write_json(run_dir / MANIFEST_FILE, _manifest_payload(manifest))
        _atomic_write_json(
            run_dir / STATUS_FILE,
            {"run_id": manifest.run_id, "status": "CREATED", "updated_at": datetime.now(timezone.utc).isoformat(), "sessions": []},
        )
        return run_dir

    # ------------------------------------------------------------- metadata

    def _read_raw(self, run_id: str) -> dict[str, object]:
        path = self._find(run_id) / MANIFEST_FILE
        if not path.is_file():
            raise StageError(f"run manifest missing for {run_id!r}")
        return json.loads(path.read_text(encoding="utf-8"))

    def read_manifest(self, run_id: str) -> dict[str, object]:
        """Read the persisted run manifest JSON by run ID."""

        return self._read_raw(run_id)

    def read_run_manifest(self, run_id: str) -> RunManifest:
        """Rehydrate a persisted manifest into its domain contract."""

        payload = self._read_raw(run_id)
        lineage = payload.get("lineage") or {}
        try:
            return RunManifest(
                run_id=str(payload["run_id"]),
                experiment_id=str(payload["experiment_id"]),
                model_id=str(payload["model_id"]),
                task=Task(str(payload["task"])),
                training_mode=TrainingMode(str(payload["training_mode"])),
                dataset_id=str(payload["dataset_id"]),
                data_version=str(payload["data_version"]),
                gold_ref=str(payload["gold_ref"]),
                split_version=str(payload["split_version"]),
                config_sha256=str(payload["config_sha256"]),
                code_version=str(payload["code_version"]),
                created_at=datetime.fromisoformat(str(payload["created_at"])),
                lineage=RunLineage(
                    parent_run_id=lineage.get("parent_run_id"),
                    parent_experiment_id=lineage.get("parent_experiment_id"),
                    source_checkpoint_ref=lineage.get("source_checkpoint_ref"),
                    source_checkpoint_sha256=lineage.get("source_checkpoint_sha256"),
                    initialization_mode=str(lineage.get("initialization_mode", "scratch")),
                    retrain_reason=lineage.get("retrain_reason"),
                    previous_config_hash=lineage.get("previous_config_hash"),
                    current_config_hash=lineage.get("current_config_hash"),
                    previous_dataset_version=lineage.get("previous_dataset_version"),
                    current_dataset_version=lineage.get("current_dataset_version"),
                    created_at=datetime.fromisoformat(str(lineage["created_at"])) if lineage.get("created_at") else datetime.now(timezone.utc),
                ),
            )
        except (KeyError, ValueError) as exc:
            raise StageError(f"run manifest is malformed for {run_id!r}: {exc}") from exc

    def write_status(self, run_id: str, status: str, *, session_id: str | None = None) -> None:
        """Atomically persist the run status, recording sessions."""

        path = self._find(run_id) / STATUS_FILE
        payload = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {"run_id": run_id, "sessions": []}
        payload["status"] = status
        payload["updated_at"] = datetime.now(timezone.utc).isoformat()
        if session_id and session_id not in payload.get("sessions", []):
            payload.setdefault("sessions", []).append(session_id)
        _atomic_write_json(path, payload)

    def read_status(self, run_id: str) -> str:
        """Return the persisted run status."""

        path = self._find(run_id) / STATUS_FILE
        if not path.is_file():
            return "CREATED"
        return str(json.loads(path.read_text(encoding="utf-8"))["status"])

    def list_runs(self, experiment_id: str | None = None) -> Sequence[str]:
        """List run IDs, optionally filtered by experiment."""

        pattern = f"*/*/{experiment_id}/*" if experiment_id else "*/*/*/*"
        if not self._root.is_dir():
            return ()
        return tuple(sorted(path.name for path in self._root.glob(pattern) if path.is_dir()))

    # --------------------------------------------------------------- locking

    def acquire_lock(self, run_id: str, session_id: str) -> Path:
        """Take an exclusive run lock or fail when another owner holds it.

        Raises:
            RunLockError: when the lock exists and its owner is still alive.
        """

        run_dir = self._find(run_id)
        lock = run_dir / LOCK_FILE
        payload = {
            "run_id": run_id,
            "session_id": session_id,
            "pid": os.getpid(),
            "host": socket.gethostname(),
            "token": uuid.uuid4().hex,
            "acquired_at": datetime.now(timezone.utc).isoformat(),
        }
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            try:
                owner = json.loads(lock.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                owner = {}
            if owner.get("host") == socket.gethostname() and _pid_alive(int(owner.get("pid", -1))):
                raise RunLockError(
                    f"run {run_id!r} is locked by session {owner.get('session_id')}",
                    context={"owner": owner},
                ) from None
            lock.unlink(missing_ok=True)  # stale lock from a dead process
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(payload, handle)
        self._locks[run_id] = lock
        return lock

    def release_lock(self, run_id: str) -> None:
        """Release the lock held by this process."""

        lock = self._locks.pop(run_id, None)
        if lock is not None:
            lock.unlink(missing_ok=True)

    def is_locked(self, run_id: str) -> bool:
        """Return whether a run currently holds a lock file."""

        return (self._find(run_id) / LOCK_FILE).exists()


def _pid_alive(pid: int) -> bool:
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


__all__ = ["FileSystemRunStore", "LOCK_FILE", "MANIFEST_FILE", "RUN_SUBDIRS", "STATUS_FILE"]
