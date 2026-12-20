"""Configuration loading and validation tests."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
import yaml

from coursework_cv.domain.errors import ConfigError
from coursework_cv.infrastructure.settings import load_settings


@pytest.fixture()
def root(tmp_path: Path) -> Path:
    source = Path(__file__).resolve().parents[2] / "config"
    target = tmp_path / "src" / "config"
    shutil.copytree(source, target)
    return tmp_path


def _rewrite(root: Path, name: str, payload: object) -> None:
    path = root / "src" / "config" / name
    path.write_text(yaml.safe_dump(payload), encoding="utf-8")


def _read(root: Path, name: str) -> dict:
    return yaml.safe_load((root / "src" / "config" / name).read_text(encoding="utf-8"))


def test_valid_configuration_loads(root: Path) -> None:
    settings = load_settings(root)
    assert len(settings.values) == 8
    assert len(settings.digest) == 64
    assert "split" not in settings.unresolved()  # owner-approved in WP02
    assert "processing" in settings.unresolved()


def test_digest_is_stable(root: Path) -> None:
    assert load_settings(root).digest == load_settings(root).digest


def test_invalid_yaml_is_rejected(root: Path) -> None:
    (root / "src" / "config" / "split.yaml").write_text("outer_train_ratio: [unclosed\n", encoding="utf-8")
    with pytest.raises(ConfigError):
        load_settings(root)


def test_missing_required_key_is_rejected(root: Path) -> None:
    payload = _read(root, "split.yaml")
    payload.pop("seed")
    _rewrite(root, "split.yaml", payload)
    with pytest.raises(ConfigError, match="missing required keys"):
        load_settings(root)


@pytest.mark.parametrize("bad", [0.0, 1.0, 1.5, "0.8", True])
def test_invalid_ratio_is_rejected(root: Path, bad: object) -> None:
    payload = _read(root, "split.yaml")
    payload["train_ratio"] = bad
    _rewrite(root, "split.yaml", payload)
    with pytest.raises(ConfigError):
        load_settings(root)


def test_ratios_must_sum_to_one(root: Path) -> None:
    payload = _read(root, "split.yaml")
    payload["test_ratio"] = 0.3
    _rewrite(root, "split.yaml", payload)
    with pytest.raises(ConfigError, match="must equal 1.0"):
        load_settings(root)


def test_invalid_enum_is_rejected(root: Path) -> None:
    payload = _read(root, "experiments.yaml")
    payload["experiments"]["seg_unet_r34_exp_b"]["strategy"] = "EXP-Z"
    _rewrite(root, "experiments.yaml", payload)
    with pytest.raises(ConfigError, match="unsupported"):
        load_settings(root)


def test_invalid_depth_output_kind_is_rejected(root: Path) -> None:
    payload = _read(root, "models.yaml")
    payload["models"]["depth_midas_swin2_tiny"]["output_kind"] = "meters_guess"
    _rewrite(root, "models.yaml", payload)
    with pytest.raises(ConfigError):
        load_settings(root)


def test_absolute_path_is_rejected(root: Path) -> None:
    payload = _read(root, "paths.yaml")
    payload["bronze_root"] = "/abs/bronze"
    _rewrite(root, "paths.yaml", payload)
    with pytest.raises(ConfigError, match="relative"):
        load_settings(root)


def test_missing_file_is_rejected(root: Path) -> None:
    (root / "src" / "config" / "demo.yaml").unlink()
    with pytest.raises(ConfigError, match="missing configuration file"):
        load_settings(root)


def test_decision_status_must_be_known(root: Path) -> None:
    payload = _read(root, "split.yaml")
    payload["decision_status"] = "maybe"
    _rewrite(root, "split.yaml", payload)
    with pytest.raises(ConfigError):
        load_settings(root)


def test_stage_execution_guard_blocks_pending_decision(root: Path) -> None:
    settings = load_settings(root)
    with pytest.raises(ConfigError, match="blocked"):
        settings.require_decision("processing")


def test_stage_execution_guard_allows_approved_decision(root: Path) -> None:
    payload = _read(root, "split.yaml")
    payload["decision_status"] = "approved"
    _rewrite(root, "split.yaml", payload)
    settings = load_settings(root)
    settings.require_decision("split")
    assert "split" not in settings.unresolved()
