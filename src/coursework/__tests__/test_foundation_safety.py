"""Filesystem and repository safety checks for the WP01 setup."""

from __future__ import annotations

import subprocess
from pathlib import Path

COURSEWORK_ROOT = Path(__file__).resolve().parents[1]

EXPECTED_MEDALLION = ("bronze", "silver", "gold")
EXPECTED_ARTIFACTS = ("acquired_weights", "data_reports", "runs", "evaluations", "demos")


def test_medallion_layers_exist_without_duplicate_silver_root() -> None:
    for layer in EXPECTED_MEDALLION:
        assert (COURSEWORK_ROOT / "data" / layer).is_dir()
    assert not (COURSEWORK_ROOT / "data" / "sliver").exists()


def test_artifact_kinds_exist() -> None:
    for kind in EXPECTED_ARTIFACTS:
        assert (COURSEWORK_ROOT / "artifacts" / kind).is_dir()


def test_no_real_dataset_or_weights_were_created() -> None:
    # WP02 may populate bronze with acquired raw data; silver/gold stay empty
    # until their work packages run, and no weights are ever acquired here.
    for layer in ("silver", "gold"):
        contents = [p for p in (COURSEWORK_ROOT / "data" / layer).rglob("*") if p.is_file() and p.name != ".gitkeep"]
        assert contents == [], f"unexpected files in data/{layer}: {contents[:5]}"
    weights = [p for p in (COURSEWORK_ROOT / "artifacts" / "acquired_weights").rglob("*") if p.is_file() and p.name != ".gitkeep"]
    assert weights == []
    for layer in ("silver", "gold"):
        for dataset in ("cityscapes", "kitti"):
            assert not (COURSEWORK_ROOT / "data" / layer / dataset / "test").exists()


def test_no_credentials_inside_coursework() -> None:
    forbidden_names = {".env", "id_rsa", "id_ed25519"}
    found = [p for p in COURSEWORK_ROOT.rglob("*") if p.is_file() and (p.name in forbidden_names or p.suffix in {".pem", ".key"})]
    assert found == []


def test_existing_notebook_is_preserved() -> None:
    assert (COURSEWORK_ROOT / "notebook" / "notebook_coursework.ipynb").exists()


def test_no_unexpected_deletions_in_git_status() -> None:
    try:
        output = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=COURSEWORK_ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return
    deleted = [line for line in output.splitlines() if line.strip().startswith("D ")]
    assert deleted == [], f"tracked files were deleted: {deleted}"
