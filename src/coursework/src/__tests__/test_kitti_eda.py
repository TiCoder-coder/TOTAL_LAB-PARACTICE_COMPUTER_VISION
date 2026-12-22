from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from coursework_cv.domain.eda import EDARequest
from coursework_cv.domain.errors import DataIntegrityError, PathEscapeError
from coursework_cv.infrastructure.eda.kitti.adapter import KittiEDA
from coursework_cv.infrastructure.eda.kitti.extended import SpatialCoverage, depth_extension, sequences

FIELDS = [
    "sample_id",
    "dataset_id",
    "data_version",
    "group_id",
    "date",
    "drive_id",
    "camera_id",
    "frame_id",
    "image_path",
    "depth_path",
    "calibration_path",
    "original_split",
    "split",
    "duplicate_group_id",
]


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _manifest(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def _row(drive_id: str, split: str) -> dict[str, str]:
    date = "2011_09_26"
    group = f"{date}_drive_{drive_id}"
    frame = "0000000001"
    return dict(
        sample_id=f"{group}_image_02_{frame}",
        dataset_id="kitti",
        data_version="kitti_dp_left_v001",
        group_id=group,
        date=date,
        drive_id=drive_id,
        camera_id="image_02",
        frame_id=frame,
        image_path=f"data/bronze/kitti/raw/{group}_sync/{date}/{group}_sync/image_02/data/{frame}.png",
        depth_path=f"data/bronze/kitti/raw/data_depth_annotated/train/{group}_sync/proj_depth/groundtruth/image_02/{frame}.png",
        calibration_path=f"data/bronze/kitti/raw/{date}/calib_cam_to_cam.txt",
        original_split="train",
        split=split,
        duplicate_group_id="",
    )


@pytest.fixture
def fixture_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path / "mpl"))
    root = tmp_path / "coursework"
    _write(
        root / "src/config/eda_kitti.yaml",
        """schema_version: 1
dataset_id: kitti
scope: coursework_train
manifest: data/bronze/kitti/splits/train/manifest.csv
test_manifest: data/bronze/kitti/splits/test/manifest.csv
raw_root: data/bronze/kitti/raw
output_root: artifacts/data_reports/kitti
camera: image_02
depth_decode_divisor: 256
valid_depth_rule: gt_zero
histogram_bin_meters: 1
example_count: 1
display_width: 8
coverage_grid_width: 2
coverage_grid_height: 2
diagnostic_max_depth_m: 80
phash_distance_threshold: 4
""",
    )
    _write(
        root / "src/config/datasets.yaml",
        "datasets:\n  kitti:\n    version: kitti_dp_left_v001\n    depth_decode_divisor: 256\n",
    )
    _write(root / "src/config/split.yaml", "train_ratio: 0.6666666667\nacceptable_ratio_deviation: 0.01\n")
    train = [_row("0001", "train"), _row("0002", "train")]
    test = [_row("0003", "test")]
    _manifest(root / "data/bronze/kitti/splits/train/manifest.csv", train)
    _manifest(root / "data/bronze/kitti/splits/test/manifest.csv", test)
    for row in train:
        rgb = root / row["image_path"]
        depth = root / row["depth_path"]
        rgb.parent.mkdir(parents=True, exist_ok=True)
        depth.parent.mkdir(parents=True, exist_ok=True)
        Image.new("RGB", (2, 2), (10, 20, 30)).save(rgb)
        Image.fromarray(np.array([[0, 256], [512, 0]], dtype=np.uint16)).save(depth)
    _write(root / train[0]["calibration_path"], "P_rect_02: 1 0 0 0 0 1 0 0 0 0 1 0\n")
    return root


def test_kitti_train_only_depth_contract(fixture_root: Path) -> None:
    eda = KittiEDA(fixture_root)
    preview = eda.run(EDARequest("kitti", "coursework_train"))
    assert preview["status"] == "NOT_RUN"
    result = eda.run(
        EDARequest("kitti", "coursework_train", "fixture-kitti"), execute=True, approval_id="fixture-approval"
    )
    assert result["pairs"] == 2
    assert result["total_pixels"] == 8
    assert result["zero_pixels"] == 4
    assert result["valid_pixels"] == 4
    assert result["p50_m"] == 1
    assert result["max_m"] == 2
    report = eda.read_report("fixture-kitti")
    assert report["integrity"]["passed"]
    assert report["summary"]["scope"] == "coursework_train"
    assert result["full_5_3"] is True
    split_integrity = (fixture_root / "artifacts/data_reports/kitti/fixture-kitti/split_integrity.json").read_text()
    source_split_metadata = (fixture_root / "artifacts/data_reports/kitti/fixture-kitti/source_split_metadata.json").read_text()
    assert '"validation_created_by_eda": false' in split_integrity
    assert "not a coursework validation split" in source_split_metadata
    assert not (fixture_root / "artifacts/data_reports/kitti/fixture-kitti/validation_manifest.csv").exists()
    assert result["within_80m_pixels"] == 4
    assert result["above_80m_pixels"] == 0
    assert result["camera_calibrations"] == 1
    assert result["exact_duplicate_groups"] == 1
    assert result["near_duplicate_pairs"] == 1
    output = fixture_root / "artifacts/data_reports/kitti/fixture-kitti"
    with (output / "spatial_valid_coverage.csv").open(newline="") as handle:
        grid = [r for r in csv.DictReader(handle) if r["resolution"] == "all"]
    assert sum(int(r["valid_pixels"]) for r in grid) == 4
    assert sum(int(r["total_pixels"]) for r in grid) == 8
    assert (output / "depth_examples.html").is_file()
    assert not (fixture_root / _row("0003", "test")["image_path"]).exists()


def test_kitti_rejects_drive_overlap(fixture_root: Path) -> None:
    test_path = fixture_root / "data/bronze/kitti/splits/test/manifest.csv"
    _manifest(test_path, [_row("0001", "test")])
    with pytest.raises(DataIntegrityError, match="leakage"):
        KittiEDA(fixture_root).run(
            EDARequest("kitti", "coursework_train", "overlap"), execute=True, approval_id="fixture-approval"
        )


def test_kitti_rejects_manifest_path_escape(fixture_root: Path) -> None:
    path = fixture_root / "data/bronze/kitti/splits/train/manifest.csv"
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    rows[0]["image_path"] = "../../outside.png"
    _manifest(path, rows)
    with pytest.raises(PathEscapeError, match="unsafe KITTI manifest path"):
        KittiEDA(fixture_root).run(
            EDARequest("kitti", "coursework_train", "escape"), execute=True, approval_id="fixture-approval"
        )


def test_kitti_rejects_depth_size_mismatch(fixture_root: Path) -> None:
    target = fixture_root / _row("0001", "train")["depth_path"]
    Image.fromarray(np.zeros((3, 2), dtype=np.uint16)).save(target)
    with pytest.raises(DataIntegrityError, match="depth mode/size mismatch"):
        KittiEDA(fixture_root).run(
            EDARequest("kitti", "coursework_train", "mismatch"), execute=True, approval_id="fixture-approval"
        )


def test_kitti_handles_zero_valid_pixels(fixture_root: Path) -> None:
    for drive in ("0001", "0002"):
        target = fixture_root / _row(drive, "train")["depth_path"]
        Image.fromarray(np.zeros((2, 2), dtype=np.uint16)).save(target)
    result = KittiEDA(fixture_root).run(
        EDARequest("kitti", "coursework_train", "all-zero"), execute=True, approval_id="fixture-approval"
    )
    assert result["valid_pixels"] == 0
    assert result["p50_m"] is None
    assert result["valid_fraction"] == 0


def test_kitti_diagnostic_window_and_per_image_quantiles(fixture_root: Path) -> None:
    target = fixture_root / _row("0001", "train")["depth_path"]
    Image.fromarray(np.array([[0, 256], [512, 80 * 256 + 1]], dtype=np.uint16)).save(target)
    result = KittiEDA(fixture_root).run(
        EDARequest("kitti", "coursework_train", "window"), execute=True, approval_id="fixture-approval"
    )
    assert result["valid_pixels"] == 5
    assert result["within_80m_pixels"] == 4
    assert result["above_80m_pixels"] == 1
    output = fixture_root / "artifacts/data_reports/kitti/window"
    with (output / "depth_stats.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert float(rows[0]["p50_m"]) == 2.0
    with (output / "camera_metadata.csv").open(newline="") as handle:
        camera = list(csv.DictReader(handle))
    assert len(camera) == 1 and float(camera[0]["fx"]) == 1.0


def test_spatial_grid_reconciles_two_image_sizes() -> None:
    grid = SpatialCoverage(2, 2)
    grid.add(np.array([[0, 1], [1, 0]], dtype=np.uint16))
    grid.add(np.array([[0, 1, 1, 0], [1, 1, 0, 0], [0, 0, 1, 1], [1, 0, 1, 0]], dtype=np.uint16))
    rows = grid.rows()
    all_cells = [r for r in rows if r["resolution"] == "all"]
    assert {r["resolution"] for r in rows} == {"all", "2x2", "4x4"}
    assert sum(r["total_pixels"] for r in all_cells) == 20
    assert sum(r["valid_pixels"] for r in all_cells) == 10


def test_sequence_gaps_are_annotated_frame_steps() -> None:
    rows = [dict(_row("0001", "train"), frame_id=frame) for frame in ("0000000001", "0000000004", "0000000007")]
    sequence = sequences(rows)[0]
    assert sequence["annotated_frame_count"] == 3
    assert sequence["median_annotated_step"] == 3
    assert sequence["annotated_steps_gt_1"] == 2


def test_native_and_diagnostic_window_counts() -> None:
    counts = np.zeros(65536, dtype=np.int64)
    counts[[0, 256, 20480, 20481]] = 1
    result = depth_extension(counts, 4, 80)
    assert result["valid_pixels"] == 3
    assert result["within_80m_pixels"] == 2
    assert result["above_80m_pixels"] == 1
    assert result["p50_m"] == 80
