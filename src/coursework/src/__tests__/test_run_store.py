"""Run store: layout, immutability, status and locking."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from coursework_cv.domain.contracts import RunLineage
from coursework_cv.domain.errors import RunLockError, StageError
from coursework_cv.infrastructure.storage.run_store import FileSystemRunStore
from coursework_cv.infrastructure.training.synthetic import SyntheticHarness


@pytest.fixture()
def harness(tmp_path: Path) -> SyntheticHarness:
    return SyntheticHarness(tmp_path / "runs")


def test_run_layout_is_hierarchical(harness: SyntheticHarness) -> None:
    harness.create_run("run_001", "exp_001")
    run_dir = harness.store.run_dir("run_001")
    assert run_dir.parts[-4:] == ("segmentation", "synthetic_mlp", "exp_001", "run_001")
    for sub in ("checkpoints", "metrics", "logs", "tensorboard", "figures"):
        assert (run_dir / sub).is_dir()
    assert (run_dir / "run_manifest.json").is_file()
    assert (run_dir / "status.json").is_file()


def test_run_creation_never_overwrites(harness: SyntheticHarness) -> None:
    harness.create_run("run_dup")
    with pytest.raises(StageError, match="already exists"):
        harness.create_run("run_dup")


def test_run_status_is_persisted(harness: SyntheticHarness) -> None:
    harness.create_run("run_status")
    assert harness.store.read_status("run_status") == "READY"
    harness.store.write_status("run_status", "RUNNING", session_id="sess_1")
    assert harness.store.read_status("run_status") == "RUNNING"
    status = json.loads((harness.store.run_dir("run_status") / "status.json").read_text())
    assert status["sessions"] == ["sess_1"]


def test_manifest_records_lineage(harness: SyntheticHarness) -> None:
    harness.create_run("parent")
    harness.create_run(
        "child",
        "exp_child",
        lineage=RunLineage(
            parent_run_id="parent",
            parent_experiment_id="exp_synthetic",
            source_checkpoint_ref="parent/best",
            source_checkpoint_sha256="a" * 64,
            initialization_mode="checkpoint",
            retrain_reason="dataset-v2",
        ),
    )
    manifest = harness.store.read_manifest("child")
    assert manifest["lineage"]["parent_run_id"] == "parent"
    assert manifest["lineage"]["initialization_mode"] == "checkpoint"
    assert manifest["lineage"]["retrain_reason"] == "dataset-v2"


def test_list_runs_can_filter_by_experiment(harness: SyntheticHarness) -> None:
    harness.create_run("run_x", "exp_a")
    harness.create_run("run_y", "exp_b")
    assert set(harness.store.list_runs()) == {"run_x", "run_y"}
    assert harness.store.list_runs("exp_a") == ("run_x",)


def test_run_lock_is_exclusive(harness: SyntheticHarness) -> None:
    harness.create_run("run_lock")
    harness.store.acquire_lock("run_lock", "sess_a")
    assert harness.store.is_locked("run_lock")
    with pytest.raises(RunLockError, match="locked"):
        harness.store.acquire_lock("run_lock", "sess_b")
    harness.store.release_lock("run_lock")
    assert not harness.store.is_locked("run_lock")


def test_stale_lock_from_dead_process_is_reclaimed(harness: SyntheticHarness) -> None:
    harness.create_run("run_stale")
    lock = harness.store.run_dir("run_stale") / ".run.lock"
    lock.write_text(json.dumps({"pid": 999999999, "host": __import__("socket").gethostname(), "session_id": "dead"}))
    harness.store.acquire_lock("run_stale", "sess_new")
    assert json.loads(lock.read_text())["session_id"] == "sess_new"


def test_unknown_run_is_reported(harness: SyntheticHarness) -> None:
    with pytest.raises(StageError, match="unknown run"):
        harness.store.read_manifest("does_not_exist")


def test_runs_root_resolver(tmp_path: Path) -> None:
    store = FileSystemRunStore(tmp_path / "runs")
    assert store.root == tmp_path / "runs"
