import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest
from PIL import Image

from coursework_cv.application.protection import ensure_train_only
from coursework_cv.bootstrap import build_session
from coursework_cv.domain.eda import EDARequest
from coursework_cv.domain.errors import (
    ApprovalRequiredError,
    ConfigError,
    DataIntegrityError,
    LeakageError,
    PathEscapeError,
    ProtocolError,
)
from coursework_cv.infrastructure.eda.cityscapes.adapter import CityscapesEDA
from coursework_cv.infrastructure.eda.cityscapes.advanced import advanced_statistics
from coursework_cv.infrastructure.eda.cityscapes.config import load_eda_config
from coursework_cv.infrastructure.eda.cityscapes.image_statistics import (
    image_statistics,
    rgb_summary,
    select_brightness_examples,
)
from coursework_cv.infrastructure.eda.cityscapes.inventory import discover
from coursework_cv.infrastructure.eda.cityscapes.labels import label_statistics, map_labels
from coursework_cv.presentation.cli import main


def test_raw_mapping_denominators_and_occurrence_oracle() -> None:
    raw = np.array([[7, 23], [26, 0]], dtype=np.uint8)
    assert map_labels(raw).tolist() == [[0, 10], [13, 255]]
    counts, coverage = label_statistics(raw)
    assert counts[[0, 10, 13]].tolist() == [1, 1, 1]
    assert int(counts.sum()) == 3
    assert coverage["ignore_ratio"] == 0.25
    assert coverage["valid_ratio"] == 0.75
    assert coverage["total_pixels"] == 4


def test_ignore_only_and_unknown_ids() -> None:
    counts, coverage = label_statistics(np.array([[0, 255]], dtype=np.uint8))
    assert int(counts.sum()) == 0
    assert coverage["all_ignore"] and coverage["ignore_ratio"] == 1
    with pytest.raises(DataIntegrityError, match="unknown raw"):
        map_labels(np.array([[34]], dtype=np.uint8))
    with pytest.raises(DataIntegrityError):
        map_labels(np.array([[7]], dtype=np.uint16))


def test_rgb_channel_order_and_moments() -> None:
    rgb = np.array([[[255, 0, 0], [0, 0, 255]]], dtype=np.uint8)
    hist, row = image_statistics(rgb)
    summary = rgb_summary(hist)
    assert summary["mean_rgb_0_255"] == [127.5, 0, 127.5]
    assert summary["std_rgb_0_255"] == [127.5, 0, 127.5]
    assert row["brightness_mean"] == pytest.approx((255 * 0.299 + 255 * 0.114) / 2, abs=1e-4)


def test_three_brightness_levels_use_rank_and_stable_sample_id_ties() -> None:
    rows = [
        {"sample_id": "z", "city": "c", "brightness_mean": 70.0},
        {"sample_id": "a", "city": "c", "brightness_mean": 25.0},
        {"sample_id": "b", "city": "d", "brightness_mean": 25.0},
        {"sample_id": "m", "city": "d", "brightness_mean": 80.0},
        {"sample_id": "x", "city": "e", "brightness_mean": 125.0},
    ]
    selected = select_brightness_examples(rows)
    assert [r["level"] for r in selected] == ["lowest", "median", "highest"]
    assert [r["sample_id"] for r in selected] == ["a", "z", "x"]
    assert [r["brightness_mean_0_255"] for r in selected] == [25.0, 70.0, 125.0]
    assert select_brightness_examples([rows[0]])[0]["sample_id"] == "z"
    with pytest.raises(DataIntegrityError, match="empty"):
        select_brightness_examples([])


def test_read_only_and_preview_do_not_write(cityscapes_eda_root: Path) -> None:
    session = build_session(cityscapes_eda_root)
    result = session.eda(scope="official_train")
    assert result.status.value == "NOT_RUN"
    assert not (cityscapes_eda_root / "artifacts").exists()
    with pytest.raises(ApprovalRequiredError):
        session.eda(scope="official_train", execute=True)
    with pytest.raises(ProtocolError):
        EDARequest(run_id="../../escape")


def test_fixture_run_counts_overlap_and_artifact_integrity(cityscapes_eda_root: Path) -> None:
    session = build_session(cityscapes_eda_root, execution_mode="approved", approval_id="fixture-approval")
    result = session.eda(scope="official_train", run_id="fixture-run", execute=True)
    assert result.succeeded
    report = session.eda_report("fixture-run")
    summary = report["summary"]
    assert summary["pairs"] == 2
    assert summary["total_pixels"] == 8 and summary["valid_pixels"] == 6 and summary["ignored_pixels"] == 2
    assert summary["coursework_test_overlap"] == 1
    assert summary["fit_for_coursework_training"] is False
    assert report["integrity"]["passed"]
    assert len(report["tables"]["gtfine/class_pixel_distribution.csv"]) == 19
    assert summary["advanced_gtfine_v2"] is True
    output = Path(report["output_root"])
    per_image = pd.read_csv(output / "gtfine/class_pixels_by_image.csv")
    by_city = pd.read_csv(output / "gtfine/class_by_city.csv")
    assert len(per_image) == 38 and len(by_city) == 19
    assert int(per_image.pixel_count.sum()) == summary["valid_pixels"]
    assert int(by_city.pixel_count.sum()) == summary["valid_pixels"]
    assert len(report["tables"]["gtfine/image_label_profile.csv"]) == 2
    assert (output / "gtfine/targeted_examples.html").exists()
    brightness = pd.read_csv(output / "leftimg8bit/brightness_examples.csv")
    assert brightness.level.tolist() == ["lowest", "median", "highest"]
    assert brightness.sample_id.tolist() == ["aachen_000000_000000", "aachen_000000_000000", "aachen_000000_000001"]
    assert summary["brightness_examples"][0]["sample_id"] == brightness.sample_id.iloc[0]
    assert (output / "leftimg8bit/brightness_examples.html").exists()
    assert all((output / "brightness_examples" / f"{level}.png").exists() for level in brightness.level)
    with pytest.raises(LeakageError):
        ensure_train_only("eda", [{"sample_id": "fixture", "split": "test"}])
    (output / "gtfine/class_occurrence.csv").write_text("tampered")
    with pytest.raises(DataIntegrityError, match="integrity mismatch"):
        session.eda_report("fixture-run")


def test_unselected_test_files_not_opened(cityscapes_eda_root: Path) -> None:
    forbidden = cityscapes_eda_root / "data/bronze/cityscapes/raw/leftImg8bit/test/aachen/corrupt.png"
    forbidden.parent.mkdir(parents=True)
    forbidden.write_bytes(b"not a PNG")
    backend = CityscapesEDA(cityscapes_eda_root)
    report = backend.run(EDARequest(run_id="test-scope"), execute=True, approval_id="fixture")
    assert report["pairs"] == 2


def test_missing_pair_and_symlink_escape_rejected(cityscapes_eda_root: Path, tmp_path: Path) -> None:
    config = load_eda_config(cityscapes_eda_root)
    label = next(config.annotation_root.rglob("*.png"))
    content = label.read_bytes()
    label.unlink()
    with pytest.raises(DataIntegrityError, match="missing"):
        discover(config)
    label.write_bytes(content)
    escape = config.image_root / "escape"
    escape.symlink_to(tmp_path.parent, target_is_directory=True)
    with pytest.raises(PathEscapeError):
        discover(config)


def test_duplicate_copy_excluded_without_deleting(cityscapes_eda_root: Path) -> None:
    config = load_eda_config(cityscapes_eda_root)
    image = next(config.image_root.rglob("*.png"))
    duplicate = image.with_name(image.stem + "(1).png")
    duplicate.write_bytes(image.read_bytes())
    pairs, excluded = discover(config)
    assert len(pairs) == 2 and len(excluded) == 1 and duplicate.exists()


def test_invalid_input_marks_run_failed(cityscapes_eda_root: Path) -> None:
    label = next((cityscapes_eda_root / "data/bronze/cityscapes/raw/gtFine/train").rglob("*.png"))
    Image.fromarray(np.full((2, 2), 99, dtype=np.uint8)).save(label)
    with pytest.raises(DataIntegrityError, match="unknown raw"):
        CityscapesEDA(cityscapes_eda_root).run(EDARequest(run_id="bad-label"), execute=True, approval_id="fixture")
    output = cityscapes_eda_root / "artifacts/data_reports/cityscapes/bad-label"
    assert json.loads((output / "status.json").read_text())["status"] == "FAILED"
    assert not (output / "summary.json").exists()


def test_cli_preview_and_execute_guard(cityscapes_eda_root: Path) -> None:
    assert main(["--root", str(cityscapes_eda_root), "eda"]) == 0
    assert main(["--root", str(cityscapes_eda_root), "eda", "--execute"]) == 4
    assert not (cityscapes_eda_root / "artifacts").exists()


def test_config_cannot_redirect_to_test(cityscapes_eda_root: Path) -> None:
    path = cityscapes_eda_root / "src/config/eda.yaml"
    path.write_text(path.read_text().replace("leftImg8bit/train", "leftImg8bit/test"))
    with pytest.raises(ConfigError):
        load_eda_config(cityscapes_eda_root)


@pytest.mark.parametrize("failure", ["wrong_shape", "corrupt_png"])
def test_decode_failure_is_explicit(cityscapes_eda_root: Path, failure: str) -> None:
    image = next((cityscapes_eda_root / "data/bronze/cityscapes/raw/leftImg8bit/train").rglob("*.png"))
    if failure == "wrong_shape":
        Image.fromarray(np.zeros((3, 2, 3), dtype=np.uint8)).save(image)
    else:
        image.write_bytes(b"invalid PNG")
    with pytest.raises((DataIntegrityError, OSError)):
        CityscapesEDA(cityscapes_eda_root).run(EDARequest(run_id="decode-failure"), execute=True, approval_id="fixture")
    status = cityscapes_eda_root / "artifacts/data_reports/cityscapes/decode-failure/status.json"
    assert json.loads(status.read_text())["status"] == "FAILED"


def test_input_mutation_is_detected(cityscapes_eda_root: Path, monkeypatch) -> None:
    from coursework_cv.infrastructure.eda.cityscapes import adapter

    original = adapter.save_example
    changed = False

    def mutate_after_decode(output, sample_id, rgb, raw, config):
        nonlocal changed
        original(output, sample_id, rgb, raw, config)
        if not changed:
            path = config.image_root / "aachen" / f"{sample_id}_leftImg8bit.png"
            path.write_bytes(path.read_bytes() + b"mutation")
            changed = True

    monkeypatch.setattr(adapter, "save_example", mutate_after_decode)
    with pytest.raises(DataIntegrityError, match="changed during"):
        CityscapesEDA(cityscapes_eda_root).run(EDARequest(run_id="mutated"), execute=True, approval_id="fixture")
    status = cityscapes_eda_root / "artifacts/data_reports/cityscapes/mutated/status.json"
    assert json.loads(status.read_text())["status"] == "FAILED"


def test_advanced_image_city_denominators_and_deterministic_examples() -> None:
    pairs = [
        SimpleNamespace(sample_id="a_001", city="a", sequence="001"),
        SimpleNamespace(sample_id="a_002", city="a", sequence="002"),
        SimpleNamespace(sample_id="b_001", city="b", sequence="001"),
    ]
    counts = [np.zeros(19, dtype=np.int64) for _ in pairs]
    counts[0][0] = 2
    counts[0][1] = 1
    counts[1][0] = 1
    counts[1][1] = 2
    coverage = [
        {"total_pixels": 4, "valid_pixels": 3, "ignored_pixels": 1, "ignore_ratio": 0.25},
        {"total_pixels": 4, "valid_pixels": 3, "ignored_pixels": 1, "ignore_ratio": 0.25},
        {"total_pixels": 4, "valid_pixels": 0, "ignored_pixels": 4, "ignore_ratio": 1.0},
    ]
    tables, selections = advanced_statistics(pairs, counts, coverage, 4)
    assert len(tables["gtfine/class_pixels_by_image.csv"]) == 57
    profile = tables["gtfine/image_label_profile.csv"]
    assert profile.loc[0, "dominant_class"] == "road"
    assert profile.loc[1, "dominant_class"] == "sidewalk"
    assert profile.loc[2, "class_present_count"] == 0
    assert pd.isna(profile.loc[2, "dominant_class"])
    city = tables["gtfine/class_by_city.csv"]
    assert len(city) == 38
    road_a = city[(city.city == "a") & (city.train_id == 0)].iloc[0]
    assert road_a.pixel_count == 3
    assert road_a.image_count_with_class == 2
    assert road_a.fraction_valid_pixels == 0.5
    ignored = tables["gtfine/ignore_by_city.csv"]
    assert ignored.set_index("city").loc["a", "ignore_fraction_weighted"] == 0.25
    assert ignored.set_index("city").loc["b", "ignore_fraction_weighted"] == 1.0
    rare = tables["gtfine/rare_class_summary.csv"]
    assert rare.train_id.tolist() == [0, 1]
    assert len(selections) <= 5
    assert {item["sample_id"] for item in selections} == {"a_001", "a_002", "b_001"}


@pytest.mark.parametrize("rank_count", [0, 20])
def test_advanced_rank_config_rejects_invalid_values(cityscapes_eda_root: Path, rank_count: int) -> None:
    config_file = cityscapes_eda_root / "src/config/eda.yaml"
    config_file.write_text(
        config_file.read_text().replace("rare_class_rank_count: 4", f"rare_class_rank_count: {rank_count}")
    )
    with pytest.raises(ConfigError, match="rare_class_rank_count"):
        load_eda_config(cityscapes_eda_root)
