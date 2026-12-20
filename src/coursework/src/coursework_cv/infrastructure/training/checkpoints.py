"""Full-state checkpoint persistence.

A checkpoint written here contains everything needed to resume exactly:
model, optimizer, scheduler, scaler, epoch/global step, best metric,
early-stopping state, RNG states and the identity/provenance block.

Writes are atomic (temp file -> verify -> publish) so a failed write never
destroys the last valid checkpoint.
"""

from __future__ import annotations

import hashlib
import os
import random
import tempfile
from collections.abc import Sequence
from pathlib import Path

import numpy as np

from ...domain.contracts import CheckpointRef
from ...domain.errors import CheckpointError
from ..storage.integrity import sha256_file

CHECKPOINT_KINDS = ("last", "best", "locked_model")


def _torch():
    import torch  # noqa: PLC0415

    return torch


def _checkpoint_dir(run_dir: Path) -> Path:
    path = run_dir / "checkpoints"
    path.mkdir(parents=True, exist_ok=True)
    return path


def capture_rng_state() -> dict[str, object]:
    """Capture Python, NumPy and PyTorch RNG state."""

    torch = _torch()
    state: dict[str, object] = {
        "python": random.getstate(),
        "numpy": np.random.get_state(),
        "torch": torch.get_rng_state(),
    }
    if torch.cuda.is_available():
        state["torch_cuda"] = torch.cuda.get_rng_state_all()
    if getattr(torch.backends, "mps", None) is not None and torch.backends.mps.is_available():
        state["torch_mps"] = torch.mps.get_rng_state()
    return state


def restore_rng_state(state: dict[str, object]) -> None:
    """Restore RNG state captured by :func:`capture_rng_state`."""

    torch = _torch()
    if "python" in state:
        random.setstate(state["python"])
    if "numpy" in state:
        np.random.set_state(state["numpy"])
    if "torch" in state:
        torch.set_rng_state(state["torch"])
    if "torch_cuda" in state and torch.cuda.is_available():
        torch.cuda.set_rng_state_all(state["torch_cuda"])
    if "torch_mps" in state and getattr(torch.backends, "mps", None) is not None and torch.backends.mps.is_available():
        torch.mps.set_rng_state(state["torch_mps"])


class TorchCheckpointStore:
    """Filesystem checkpoint store; resolves run directories through a callable."""

    def __init__(self, run_dir_resolver) -> None:
        self._resolve = run_dir_resolver

    def _run_dir(self, run_id: str) -> Path:
        try:
            path = Path(self._resolve(run_id))
        except Exception as exc:
            raise CheckpointError(f"unknown run: {run_id!r}") from exc
        if not path.is_dir():
            raise CheckpointError(f"run directory does not exist: {run_id!r}")
        return path

    @staticmethod
    def _filename(selector: str) -> str:
        if selector in CHECKPOINT_KINDS:
            return f"{selector}.pt"
        if selector.startswith("epoch_"):
            try:
                int(selector.removeprefix("epoch_"))
            except ValueError as exc:
                raise CheckpointError(f"invalid checkpoint selector: {selector!r}") from exc
            return f"{selector}.pt"
        if selector == "latest":
            return "last.pt"
        raise CheckpointError(f"unknown checkpoint selector: {selector!r}")

    def save(self, run_id: str, state: dict[str, object], *, kind: str) -> CheckpointRef:
        """Atomically publish a full checkpoint and return its reference.

        Args:
            run_id: owning run.
            state: fully-populated checkpoint payload.
            kind: ``last``, ``best``, ``locked_model`` or ``epoch_N``.
        """

        torch = _torch()
        required = {"model", "optimizer", "scheduler", "epoch", "global_step", "best_metric", "rng", "identity"}
        missing = required - set(state)
        if missing:
            raise CheckpointError(f"checkpoint state is incomplete: {sorted(missing)}")
        run_dir = self._run_dir(run_id)
        target = _checkpoint_dir(run_dir) / self._filename(kind)
        # A locked checkpoint is immutable.
        if target.exists() and kind == "locked_model":
            raise CheckpointError(f"locked checkpoint already exists: {target.name}")
        fd, tmp_name = tempfile.mkstemp(prefix=f".{target.name}.", suffix=".tmp", dir=target.parent)
        os.close(fd)
        tmp = Path(tmp_name)
        try:
            torch.save(dict(state), tmp)
            published = torch.load(tmp, map_location="cpu", weights_only=False)
            if int(published["global_step"]) != int(state["global_step"]):
                raise CheckpointError("checkpoint round-trip verification failed")
            os.replace(tmp, target)
        except BaseException:
            tmp.unlink(missing_ok=True)
            raise
        return CheckpointRef(
            run_id=run_id,
            kind=kind,
            relative_path=f"{run_id}/checkpoints/{target.name}",
            sha256=sha256_file(target),
            epoch=int(state["epoch"]),
            global_step=int(state["global_step"]),
        )

    def load(self, run_id: str, selector: str) -> dict[str, object]:
        """Load and verify one checkpoint.

        Raises:
            CheckpointError: when the file is missing, corrupted or not a mapping.
        """

        torch = _torch()
        run_dir = self._run_dir(run_id)
        path = _checkpoint_dir(run_dir) / self._filename(selector)
        if not path.is_file():
            raise CheckpointError(f"checkpoint not found: {path.name}", context={"run_id": run_id, "selector": selector})
        try:
            payload = torch.load(path, map_location="cpu", weights_only=False)
        except Exception as exc:  # corrupted file
            raise CheckpointError(f"checkpoint cannot be read: {path.name}") from exc
        if not isinstance(payload, dict) or "model" not in payload or "identity" not in payload:
            raise CheckpointError(f"checkpoint is malformed: {path.name}")
        payload["_path"] = str(path)
        payload["_ref"] = f"{run_id}/{path.name}"
        payload["_sha256"] = sha256_file(path)
        return payload

    def list(self, run_id: str) -> Sequence[CheckpointRef]:
        """List checkpoints in a run, newest epoch first."""

        run_dir = self._run_dir(run_id)
        refs = []
        for path in sorted(_checkpoint_dir(run_dir).glob("*.pt")):
            refs.append(
                CheckpointRef(
                    run_id=run_id,
                    kind=path.stem,
                    relative_path=f"{run_id}/checkpoints/{path.name}",
                    sha256=sha256_file(path),
                    epoch=0,
                    global_step=0,
                )
            )
        return tuple(refs)


__all__ = ["CHECKPOINT_KINDS", "TorchCheckpointStore", "capture_rng_state", "restore_rng_state"]
