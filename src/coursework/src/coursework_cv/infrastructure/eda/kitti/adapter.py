"""Manifest-scoped KITTI depth EDA. Only coursework train pixels are decoded."""

from __future__ import annotations

import csv
import json
import time
from collections import Counter
from datetime import datetime, timezone
from html import escape
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from PIL import Image, ImageDraw

from ....domain.eda import EDARequest
from ....domain.errors import ConfigError, DataIntegrityError, PathEscapeError
from ...storage.integrity import sha256_file, sha256_json
from ...storage.paths import PathResolver
from .extended import (
    SpatialCoverage,
    camera_metadata,
    coverage_distribution,
    depth_extension,
    drive_coverage,
    duplicate_diagnostics,
    perceptual_hash,
    select_examples,
    sequences,
    write_extended_tables,
)


def _write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _read_manifest(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {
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
        }
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise DataIntegrityError(
                f"KITTI manifest missing columns: {sorted(required - set(reader.fieldnames or []))}"
            )
        rows = list(reader)
    if not rows:
        raise DataIntegrityError(f"empty KITTI manifest: {path}")
    return rows


def _select_path(resolver: PathResolver, raw_root: Path, value: str, suffix: str) -> Path:
    if not value or Path(value).is_absolute() or ".." in Path(value).parts:
        raise PathEscapeError(f"unsafe KITTI manifest path: {value}")
    path = resolver.resolve(value, must_exist=True)
    if not path.is_relative_to(raw_root) or path.suffix.lower() != suffix or not path.is_file():
        raise DataIntegrityError(f"invalid KITTI input path: {value}")
    return path


def _save_example(output: Path, row: dict[str, str], rgb: Image.Image, raw: np.ndarray, width: int) -> None:
    from matplotlib import colormaps

    size = (width, round(rgb.height * width / rgb.width))
    rgb.thumbnail(size)
    rgb.save(output / f"{row['sample_id']}_rgb.png")
    valid_mask = Image.fromarray(np.where(raw > 0, 255, 0).astype(np.uint8), mode="L")
    valid_mask.thumbnail(size, resample=Image.Resampling.NEAREST)
    valid_mask.save(output / f"{row['sample_id']}_valid_mask.png")
    depth = raw.astype(np.float32) / 256
    color = (colormaps["viridis"](np.clip(depth, 0, 80) / 80)[:, :, :3] * 255).astype(np.uint8)
    color[raw == 0] = (24, 31, 47)
    image = Image.fromarray(color, mode="RGB")
    image.thumbnail(size, resample=Image.Resampling.NEAREST)
    canvas = Image.new("RGB", (image.width, image.height + 47), (255, 255, 255))
    canvas.paste(image, (0, 0))
    draw = ImageDraw.Draw(canvas)
    left, right = 8, max(9, image.width - 8)
    for x in range(left, right):
        shade = tuple(int(c * 255) for c in colormaps["viridis"]((x - left) / max(1, right - left - 1))[:3])
        draw.line((x, image.height + 5, x, image.height + 16), fill=shade)
    draw.text((left, image.height + 20), "0 m", fill=(20, 30, 45))
    draw.text((right - 28, image.height + 20), "80 m", fill=(20, 30, 45))
    draw.rectangle(
        (max(0, image.width // 2 - 50), image.height + 30, max(0, image.width // 2 - 40), image.height + 40),
        fill=(24, 31, 47),
    )
    draw.text((image.width // 2 - 35, image.height + 28), "missing", fill=(20, 30, 45))
    canvas.save(output / f"{row['sample_id']}_depth.png")


class KittiEDA:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()

    def _config(self) -> tuple[dict[str, object], Path, Path, Path, Path, Path]:
        resolver = PathResolver(self.root)
        config_path = resolver.resolve("src/config/eda_kitti.yaml", must_exist=True)
        values = yaml.safe_load(config_path.read_text(encoding="utf-8"))
        fixed = {
            "schema_version": 1,
            "dataset_id": "kitti",
            "scope": "coursework_train",
            "manifest": "data/bronze/kitti/splits/train/manifest.csv",
            "test_manifest": "data/bronze/kitti/splits/test/manifest.csv",
            "raw_root": "data/bronze/kitti/raw",
            "output_root": "artifacts/data_reports/kitti",
            "camera": "image_02",
            "depth_decode_divisor": 256,
            "valid_depth_rule": "gt_zero",
        }
        if not isinstance(values, dict) or any(values.get(k) != v for k, v in fixed.items()):
            raise ConfigError("KITTI EDA config must use the frozen train manifest and image_02 depth / 256")
        for key in (
            "histogram_bin_meters",
            "example_count",
            "display_width",
            "coverage_grid_width",
            "coverage_grid_height",
            "diagnostic_max_depth_m",
        ):
            if type(values.get(key)) is not int or values[key] <= 0:
                raise ConfigError(f"KITTI EDA {key} must be positive integer")
        if values["diagnostic_max_depth_m"] != 80:
            raise ConfigError("KITTI §5.3 diagnostic depth window must be 80 m")
        threshold = values.get("phash_distance_threshold")
        if type(threshold) is not int or not 0 <= threshold <= 4:
            raise ConfigError("KITTI pHash diagnostic threshold must be an integer in [0, 4]")
        datasets = yaml.safe_load(resolver.resolve("src/config/datasets.yaml", must_exist=True).read_text())
        metadata = datasets["datasets"]["kitti"]
        if metadata["depth_decode_divisor"] != 256:
            raise ConfigError("KITTI depth divisor disagrees with datasets.yaml")
        manifest = resolver.resolve(str(values["manifest"]), must_exist=True)
        test_manifest = resolver.resolve(str(values["test_manifest"]), must_exist=True)
        raw_root = resolver.resolve(str(values["raw_root"]), must_exist=True)
        output_root = resolver.resolve(str(values["output_root"]))
        return values, config_path, manifest, test_manifest, raw_root, output_root

    def run(self, request: EDARequest, *, execute: bool = False, approval_id: str | None = None) -> dict[str, object]:
        if request.dataset_id != "kitti" or request.scope != "coursework_train":
            raise DataIntegrityError("KITTI EDA requires coursework_train")
        values, config_path, manifest, test_manifest, raw_root, output_root = self._config()
        if not execute:
            return {
                "status": "NOT_RUN",
                "dataset_id": "kitti",
                "scope": request.scope,
                "manifest": str(manifest.relative_to(self.root)),
                "raw_root": str(raw_root.relative_to(self.root)),
            }
        if not approval_id:
            raise DataIntegrityError("KITTI EDA execution requires approval lineage")
        run_id = request.run_id or datetime.now(timezone.utc).strftime("eda-kitti-%Y%m%d-%H%M%S-%f")
        output = output_root / run_id
        output.mkdir(parents=True, exist_ok=False)
        _write_json(output / "status.json", {"status": "RUNNING", "run_id": run_id})
        started = time.monotonic()
        try:
            result = self._execute(values, config_path, manifest, test_manifest, raw_root, output, run_id, approval_id)
            _write_json(output / "status.json", {"status": "SUCCESS", "run_id": run_id})
            result["elapsed_seconds"] = round(time.monotonic() - started, 3)
            _write_json(output / "summary.json", result)
            _write_json(
                output / "artifacts.json",
                {
                    str(p.relative_to(output)): sha256_file(p)
                    for p in sorted(output.rglob("*"))
                    if p.is_file() and p.name not in {"status.json", "artifacts.json"}
                },
            )
            return {
                **result,
                "relative_path": str((output / "summary.json").relative_to(self.root)),
                "sha256": sha256_file(output / "summary.json"),
            }
        except Exception as exc:
            _write_json(output / "status.json", {"status": "FAILED", "run_id": run_id, "error": str(exc)})
            raise

    def _execute(
        self,
        values: dict[str, object],
        config_path: Path,
        manifest: Path,
        test_manifest: Path,
        raw_root: Path,
        output: Path,
        run_id: str,
        approval_id: str,
    ) -> dict[str, object]:
        resolver = PathResolver(self.root)
        train = _read_manifest(manifest)
        dataset_version = yaml.safe_load(resolver.resolve("src/config/datasets.yaml", must_exist=True).read_text())[
            "datasets"
        ]["kitti"]["version"]
        test = _read_manifest(test_manifest)
        train_ids = [r["sample_id"] for r in train]
        test_ids = [r["sample_id"] for r in test]
        train_groups = {r["group_id"] for r in train}
        test_groups = {r["group_id"] for r in test}
        if len(train_ids) != len(set(train_ids)) or len(test_ids) != len(set(test_ids)):
            raise DataIntegrityError("duplicate KITTI sample_id in frozen manifest")
        if set(train_ids) & set(test_ids) or train_groups & test_groups:
            raise DataIntegrityError("KITTI train/test sample or drive leakage")
        if any(r["split"] != "train" for r in train) or any(r["split"] != "test" for r in test):
            raise DataIntegrityError("KITTI manifest split column mismatch")
        ratio = len(train) / (len(train) + len(test))
        split_values = yaml.safe_load(resolver.resolve("src/config/split.yaml", must_exist=True).read_text())
        if abs(ratio - float(split_values["train_ratio"])) > float(split_values["acceptable_ratio_deviation"]):
            raise DataIntegrityError("KITTI train ratio outside approved tolerance")
        image_paths: list[Path] = []
        depth_paths: list[Path] = []
        calibration_paths: list[Path] = []
        keys = set()
        for row in train:
            key = tuple(row[k] for k in ("date", "drive_id", "camera_id", "frame_id"))
            if (
                key in keys
                or not all(key)
                or row["camera_id"] != "image_02"
                or row["dataset_id"] != "kitti"
                or row["data_version"] != dataset_version
            ):
                raise DataIntegrityError(f"invalid or duplicate KITTI frame key: {row['sample_id']}")
            keys.add(key)
            drive = f"{row['date']}_drive_{row['drive_id']}"
            if row["group_id"] != drive or row["sample_id"] != f"{drive}_image_02_{row['frame_id']}":
                raise DataIntegrityError(f"KITTI manifest identity mismatch: {row['sample_id']}")
            image = _select_path(resolver, raw_root, row["image_path"], ".png")
            depth = _select_path(resolver, raw_root, row["depth_path"], ".png")
            calibration = _select_path(resolver, raw_root, row["calibration_path"], ".txt")
            if not image.as_posix().endswith(f"{drive}_sync/image_02/data/{row['frame_id']}.png"):
                raise DataIntegrityError(f"KITTI RGB path/frame mismatch: {row['sample_id']}")
            if not depth.as_posix().endswith(f"{drive}_sync/proj_depth/groundtruth/image_02/{row['frame_id']}.png"):
                raise DataIntegrityError(f"KITTI depth path/frame mismatch: {row['sample_id']}")
            if calibration.name != "calib_cam_to_cam.txt" or calibration.parent.name != row["date"]:
                raise DataIntegrityError(f"KITTI calibration/date mismatch: {row['sample_id']}")
            image_paths.append(image)
            depth_paths.append(depth)
            calibration_paths.append(calibration)
        if len(set(image_paths)) != len(train) or len(set(depth_paths)) != len(train):
            raise DataIntegrityError("KITTI manifest reuses image or depth path")
        projections: dict[Path, np.ndarray] = {}
        for calibration in set(calibration_paths):
            lines = calibration.read_text(encoding="utf-8").splitlines()
            projection = next((line.partition(":")[2].split() for line in lines if line.startswith("P_rect_02:")), [])
            if len(projection) != 12:
                raise DataIntegrityError(f"KITTI calibration P_rect_02 missing or malformed: {calibration}")
            try:
                numbers = np.asarray([float(item) for item in projection])
            except ValueError as exc:
                raise DataIntegrityError(f"KITTI calibration P_rect_02 not numeric: {calibration}") from exc
            if not np.isfinite(numbers).all() or numbers[0] <= 0 or numbers[5] <= 0:
                raise DataIntegrityError(f"KITTI calibration focal lengths invalid: {calibration}")
            projections[calibration] = numbers
        input_paths = sorted({manifest, test_manifest, config_path, *image_paths, *depth_paths, *calibration_paths})
        before = [
            {"path": str(p.relative_to(self.root)), "bytes": p.stat().st_size, "sha256": sha256_file(p)}
            for p in input_paths
        ]
        _write_json(output / "inputs_before.json", before)
        _write_json(output / "config.json", values)
        sha_by_path = {str(record["path"]): str(record["sha256"]) for record in before}
        examples = output / "examples"
        examples.mkdir()
        inventory = []
        image_rows = []
        depth_rows = []
        depth_extension_rows = []
        image_hashes = []
        spatial = SpatialCoverage(int(values["coverage_grid_width"]), int(values["coverage_grid_height"]))
        histogram = np.zeros(65536, dtype=np.int64)
        dimensions = Counter()
        drives = Counter()
        for index, (row, ipath, dpath) in enumerate(zip(train, image_paths, depth_paths, strict=True)):
            with Image.open(ipath) as im:
                if im.mode != "RGB":
                    raise DataIntegrityError(f"KITTI RGB mode mismatch: {row['sample_id']}")
                image_hashes.append(perceptual_hash(im))
                width, height = im.size
            with Image.open(dpath) as im:
                if im.mode != "I;16" or im.size != (width, height):
                    raise DataIntegrityError(f"KITTI depth mode/size mismatch: {row['sample_id']}")
                raw = np.asarray(im)
            if raw.dtype != np.uint16:
                raise DataIntegrityError(f"KITTI depth dtype mismatch: {row['sample_id']}")
            counts = np.bincount(raw.ravel(), minlength=65536)
            histogram += counts
            valid = int(raw.size - counts[0])
            spatial.add(raw)
            depth_extension_rows.append(
                {
                    "sample_id": row["sample_id"],
                    "group_id": row["group_id"],
                    "date": row["date"],
                    **depth_extension(counts, raw.size, int(values["diagnostic_max_depth_m"])),
                }
            )
            dimensions[(width, height)] += 1
            drives[row["group_id"]] += 1
            inventory.append(
                {
                    "sample_id": row["sample_id"],
                    "group_id": row["group_id"],
                    "image_path": row["image_path"],
                    "depth_path": row["depth_path"],
                    "calibration_path": row["calibration_path"],
                    "original_split": row["original_split"],
                    "coursework_split": "train",
                    "status": "selected",
                }
            )
            image_rows.append(
                {
                    "sample_id": row["sample_id"],
                    "group_id": row["group_id"],
                    "width": width,
                    "height": height,
                    "mode": "RGB",
                }
            )
            depth_rows.append(
                {
                    "sample_id": row["sample_id"],
                    "group_id": row["group_id"],
                    "width": width,
                    "height": height,
                    "dtype": "uint16",
                    "valid_pixels": valid,
                    "zero_pixels": int(counts[0]),
                    "total_pixels": int(raw.size),
                    "valid_fraction": valid / raw.size,
                    "min_m": float(raw[raw > 0].min() / 256) if valid else None,
                    "max_m": float(raw.max() / 256) if valid else None,
                }
            )
            if (index + 1) % 500 == 0:
                print(f"KITTI EDA: {index + 1}/{len(train)} pairs", flush=True)
        valid_pixels = int(histogram[1:].sum())
        total_pixels = int(histogram.sum())
        if len(inventory) != len(train) or sum(r["total_pixels"] for r in depth_rows) != total_pixels:
            raise DataIntegrityError("KITTI sample or pixel totals do not reconcile")
        spatial_rows = spatial.rows()
        spatial_all = [r for r in spatial_rows if r["resolution"] == "all"]
        if (
            sum(int(r["valid_pixels"]) for r in spatial_all) != valid_pixels
            or sum(int(r["total_pixels"]) for r in spatial_all) != total_pixels
        ):
            raise DataIntegrityError("KITTI spatial grid pixel totals do not reconcile")
        native_window = depth_extension(histogram, total_pixels, int(values["diagnostic_max_depth_m"]))
        if sum(int(r["within_80m_pixels"]) for r in depth_extension_rows) != native_window["within_80m_pixels"]:
            raise DataIntegrityError("KITTI diagnostic 80 m counts do not reconcile")
        exact, near_pairs, duplicate_groups = duplicate_diagnostics(
            train, image_hashes, sha_by_path, int(values["phash_distance_threshold"])
        )
        selections = select_examples(train, depth_rows, int(values["example_count"]))
        for selection in selections:
            i = int(selection["index"])
            with Image.open(image_paths[i]) as rgb_image, Image.open(depth_paths[i]) as depth_image:
                _save_example(
                    examples, train[i], rgb_image.copy(), np.asarray(depth_image), int(values["display_width"])
                )
        nonzero_cumulative = np.cumsum(histogram[1:])
        percentiles = {
            f"p{p}_m": (
                float((np.searchsorted(nonzero_cumulative, valid_pixels * p / 100, side="left") + 1) / 256)
                if valid_pixels
                else None
            )
            for p in (5, 25, 50, 75, 95, 99)
        }
        bin_raw = int(values["histogram_bin_meters"]) * 256
        histogram_rows = [
            {
                "start_m": start / 256,
                "end_m": min(start + bin_raw, 65536) / 256,
                "pixel_count": int(histogram[start : min(start + bin_raw, 65536)].sum()),
                "fraction_valid": (
                    int(histogram[start : min(start + bin_raw, 65536)].sum()) / valid_pixels if valid_pixels else 0
                ),
            }
            for start in range(1, 65536, bin_raw)
        ]
        tables = {
            "inventory.csv": pd.DataFrame(inventory),
            "image_statistics.csv": pd.DataFrame(image_rows),
            "depth_statistics.csv": pd.DataFrame(depth_rows),
            "drive_distribution.csv": pd.DataFrame(
                [{"group_id": k, "sample_count": v} for k, v in sorted(drives.items())]
            ),
            "depth_histogram.csv": pd.DataFrame(histogram_rows),
            "pairing_issues.csv": pd.DataFrame(columns=["sample_id", "reason"]),
            "depth_coverage.csv": pd.DataFrame(depth_extension_rows)[
                [
                    "sample_id",
                    "group_id",
                    "date",
                    "valid_pixels",
                    "zero_pixels",
                    "total_pixels",
                    "native_valid_fraction_all",
                    "within_80m_pixels",
                    "above_80m_pixels",
                    "within_80m_fraction_all",
                    "within_80m_fraction_valid",
                ]
            ],
            "depth_stats.csv": pd.DataFrame(depth_extension_rows)[
                ["sample_id", "group_id", "min_m", "p5_m", "p25_m", "p50_m", "p75_m", "p95_m", "p99_m", "max_m"]
            ],
            "valid_depth_distribution.csv": pd.DataFrame(coverage_distribution(depth_rows)),
            "drive_coverage.csv": pd.DataFrame(drive_coverage(depth_rows)),
            "spatial_valid_coverage.csv": pd.DataFrame(spatial_rows),
            "camera_metadata.csv": pd.DataFrame(
                camera_metadata(train, projections, sha_by_path, self.root, image_rows)
            ),
            "sequence_distribution.csv": pd.DataFrame(sequences(train)),
            "exact_duplicates.csv": pd.DataFrame(
                exact, columns=["sha256", "sample_count", "sample_ids", "drive_count"]
            ),
            "near_duplicate_pairs.csv": pd.DataFrame(
                near_pairs,
                columns=[
                    "left_sample_id",
                    "right_sample_id",
                    "hamming_distance",
                    "left_drive",
                    "right_drive",
                    "frame_delta",
                ],
            ),
            "duplicate_group_summary.csv": pd.DataFrame(
                duplicate_groups, columns=["group_index", "sample_count", "drive_count", "sample_ids"]
            ),
        }
        for name, frame in tables.items():
            frame.to_csv(output / name, index=False)
        split_integrity = {
            "coursework_train_rows": len(train),
            "protected_test_rows": len(test),
            "coursework_train_fraction_of_outer_split": ratio,
            "coursework_train_drives": len(train_groups),
            "protected_test_drives": len(test_groups),
            "sample_overlap": 0,
            "drive_overlap": 0,
            "validation_created_by_eda": False,
            "validation_policy": "Create a train/validation split only after processing, from eligible coursework training data.",
        }
        _write_json(output / "split_integrity.json", split_integrity)
        source_split_metadata = {
            "field": "original_split",
            "counts_within_coursework_train": dict(Counter(r["original_split"] for r in train)),
            "interpretation": "Original source-dataset metadata only; not a coursework validation split.",
        }
        _write_json(output / "source_split_metadata.json", source_split_metadata)
        _write_json(
            output / "depth_range_summary.json",
            {
                "native_valid_definition": "raw > 0",
                "diagnostic_window_m": "0 < depth_m <= 80",
                "diagnostic_window_not_training_or_evaluation_policy": True,
                **native_window,
            },
        )
        write_extended_tables(
            output, tables, {}, int(values["coverage_grid_width"]), int(values["coverage_grid_height"])
        )
        self._render_depth_examples(output, selections)
        summary = {
            "status": "SUCCESS",
            "dataset_id": "kitti",
            "scope": "coursework_train",
            "run_id": run_id,
            "approval_id": approval_id,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "pairs": len(train),
            "drives": len(train_groups),
            "dimensions": [{"width": w, "height": h, "count": n} for (w, h), n in sorted(dimensions.items())],
            "total_pixels": total_pixels,
            "valid_pixels": valid_pixels,
            "zero_pixels": int(histogram[0]),
            "valid_fraction": valid_pixels / total_pixels,
            "min_m": float((np.flatnonzero(histogram[1:])[0] + 1) / 256) if valid_pixels else None,
            "max_m": float((np.flatnonzero(histogram[1:])[-1] + 1) / 256) if valid_pixels else None,
            **percentiles,
            "percentile_method": "exact uint16 histogram",
            "depth_decode_divisor": 256,
            "valid_depth_rule": "raw > 0",
            "manifest_sha256": sha256_file(manifest),
            "config_sha256": sha256_file(config_path),
            "input_sha256": sha256_json(before),
            "sample_ids_sha256": sha256_json(train_ids),
            "example_ids": [r["sample_id"] for r in selections],
            "full_5_3": True,
            "within_80m_pixels": native_window["within_80m_pixels"],
            "above_80m_pixels": native_window["above_80m_pixels"],
            "spatial_grid": [int(values["coverage_grid_width"]), int(values["coverage_grid_height"])],
            "camera_calibrations": len(projections),
            "exact_duplicate_groups": len(exact),
            "near_duplicate_pairs": len(near_pairs),
            "near_duplicate_groups": len(duplicate_groups),
            "accepted_samples": len(train),
            "excluded_samples": 0,
        }
        self._render(output, summary, tables)
        after = [
            {"path": str(p.relative_to(self.root)), "bytes": p.stat().st_size, "sha256": sha256_file(p)}
            for p in input_paths
        ]
        _write_json(output / "inputs_after.json", after)
        if before != after:
            raise DataIntegrityError("KITTI EDA input changed during execution")
        _write_json(
            output / "integrity_report.json",
            {
                "passed": True,
                "files_checked": len(before),
                "before_sha256": sha256_json(before),
                "after_sha256": sha256_json(after),
                "selected_pairs": len(train),
            },
        )
        return summary

    @staticmethod
    def _render_depth_examples(output: Path, selections: list[dict[str, object]]) -> None:
        figures = []
        for selection in selections:
            sample_id = str(selection["sample_id"])
            figures.append(
                '<section class="sample"><h2>'
                + escape(sample_id)
                + "</h2><p>Rule: "
                + escape(str(selection["reason"]))
                + "; valid depth "
                + f"{float(selection['valid_fraction']):.2%}"
                + '</p><div class="grid">'
                + "".join(
                    f'<figure><img src="examples/{escape(sample_id)}_{part}.png" alt="{escape(part)}">'
                    f"<figcaption>{escape(part)}</figcaption></figure>"
                    for part in ("rgb", "depth", "valid_mask")
                )
                + "</div></section>"
            )
        (output / "depth_examples.html").write_text(
            '<!doctype html><html lang="vi"><meta charset="utf-8"><title>KITTI depth examples</title>'
            "<style>:root{color-scheme:light dark}body{font:16px system-ui;max-width:1200px;margin:28px auto;padding:12px}"
            ".sample{border:1px solid #8697a8;border-radius:10px;padding:14px;margin:16px 0}"
            ".grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:10px}"
            "figure{margin:0}img{max-width:100%}</style><h1>KITTI train-only depth examples</h1>"
            "<p>Depth colours show 0–80 m; darker navy means no valid depth. "
            "The separate mask is white where raw depth &gt; 0. Examples are selected by fixed rules from train.</p>"
            + "".join(figures)
            + "</html>",
            encoding="utf-8",
        )

    @staticmethod
    def _render(output: Path, summary: dict[str, object], tables: dict[str, pd.DataFrame]) -> None:
        import matplotlib

        matplotlib.use("Agg")
        from matplotlib import pyplot as plt

        histogram = tables["depth_histogram.csv"]
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.bar(histogram["start_m"], histogram["pixel_count"], width=1, color="#174a74")
        ax.set(xlabel="Depth (m)", ylabel="Valid pixels", title="KITTI coursework train depth distribution")
        fig.tight_layout()
        fig.savefig(output / "depth_histogram.png", dpi=140)
        plt.close(fig)
        body = "<p>Scope: coursework train manifest; RGB image_02 and ground-truth depth. Zero means missing depth.</p>"
        body += f"<pre>{escape(json.dumps(summary, ensure_ascii=False, indent=2))}</pre>"
        body += '<img src="depth_histogram.png" alt="Depth histogram" style="max-width:100%">'
        for name in (
            "drive_distribution.csv",
            "drive_coverage.csv",
            "depth_coverage.csv",
            "depth_stats.csv",
            "valid_depth_distribution.csv",
            "camera_metadata.csv",
            "sequence_distribution.csv",
            "exact_duplicates.csv",
            "near_duplicate_pairs.csv",
            "duplicate_group_summary.csv",
            "image_statistics.csv",
            "split_integrity.json",
            "source_split_metadata.json",
        ):
            body += f'<h2>{escape(name)}</h2><a href="{escape(name)}">Full data</a>'
            if name.endswith(".csv"):
                body += tables[name].head(15).to_html(index=False, escape=True)
        body += "<h2>Spatial coverage</h2><p>Cell values are valid / total pixels on a normalized grid.</p>"
        body += '<a href="spatial_valid_coverage.csv">Full spatial counts</a>'
        body += "".join(
            f'<figure><img src="{escape(p.name)}" alt="{escape(p.stem)}" style="max-width:100%"></figure>'
            for p in sorted(output.glob("spatial_coverage_*.png"))
        )
        body += '<h2>Examples</h2><p><a href="depth_examples.html">RGB, depth and valid mask gallery</a></p>'
        body += '<p><a href="depth_range_summary.json">Native depth versus diagnostic 80 m window</a></p>'
        (output / "report.html").write_text(
            '<!doctype html><html lang="vi"><meta charset="utf-8"><title>KITTI Depth EDA</title>'
            "<style>body{font:16px system-ui;max-width:1100px;margin:30px auto;color:#142a43}"
            "table{border-collapse:collapse}td,th{border:1px solid #aab9c8;padding:6px}"
            "a{color:#225b88}pre{white-space:pre-wrap}</style><h1>KITTI Depth EDA</h1>" + body + "</html>",
            encoding="utf-8",
        )

    def read_report(self, run_id: str) -> dict[str, object]:
        EDARequest("kitti", "coursework_train", run_id)
        output = PathResolver(self.root).resolve(f"artifacts/data_reports/kitti/{run_id}", must_exist=True)
        if json.loads((output / "status.json").read_text())["status"] != "SUCCESS":
            raise DataIntegrityError("KITTI EDA report is not a successful run")
        hashes = json.loads((output / "artifacts.json").read_text())
        for relative, digest in hashes.items():
            path = (output / relative).resolve()
            if not path.is_relative_to(output) or sha256_file(path) != digest:
                raise DataIntegrityError(f"KITTI EDA artifact mismatch: {relative}")
        tables = {}
        for relative in hashes:
            if relative.endswith(".csv"):
                with (output / relative).open(newline="") as handle:
                    tables[relative] = list(csv.DictReader(handle))[:20]
        return {
            "summary": json.loads((output / "summary.json").read_text()),
            "tables": tables,
            "output_root": str(output),
            "figures": [str(output / p) for p in hashes if p.endswith(".png")],
            "integrity": json.loads((output / "integrity_report.json").read_text()),
        }
