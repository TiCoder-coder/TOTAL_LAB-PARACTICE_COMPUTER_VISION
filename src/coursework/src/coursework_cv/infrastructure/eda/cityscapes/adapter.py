from __future__ import annotations

import csv
import json
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from ....domain.eda import EDARequest
from ....domain.errors import DataIntegrityError
from ...storage.integrity import sha256_file, sha256_json
from ...storage.paths import PathResolver
from .advanced import advanced_statistics, save_advanced_figures, write_targeted_gallery
from .config import load_eda_config
from .image_statistics import decode, image_statistics, rgb_summary, select_brightness_examples
from .inventory import coursework_assignments, discover, snapshot
from .labels import CLASS_NAMES, COLORS, RAW_IDS, label_statistics
from .reporting import (
    render_brightness_examples,
    render_reports,
    save_brightness_thumbnail,
    save_example,
    save_histogram,
    save_plot,
    write_json,
)


class CityscapesEDA:
    def __init__(self, root: Path) -> None:
        self.root = root

    def run(self, request: EDARequest, *, execute: bool = False, approval_id: str | None = None) -> dict[str, object]:
        config = load_eda_config(self.root)
        if not execute:
            return {
                "status": "NOT_RUN",
                "scope": request.scope,
                "dataset_id": request.dataset_id,
                "image_root": config.values["image_root"],
                "annotation_root": config.values["annotation_root"],
            }
        if not approval_id:
            raise DataIntegrityError("EDA execution requires approval lineage")
        run_id = request.run_id or datetime.now(timezone.utc).strftime("eda-cityscapes-%Y%m%d-%H%M%S-%f")
        output = config.output_root / run_id
        output.mkdir(parents=True, exist_ok=False)
        write_json(output / "status.json", {"status": "RUNNING", "run_id": run_id})
        started = time.monotonic()
        try:
            before = snapshot(config)
            write_json(output / "inputs_before.json", before)
            write_json(output / "config.json", config.values)
            pairs, exclusions = discover(config)
            assignments = coursework_assignments(config)
            for part in ("leftimg8bit", "gtfine", "examples", "targeted_examples", "brightness_examples"):
                (output / part).mkdir()
            image_rows = []
            coverage_rows = []
            counts_by_image = []
            inventory = []
            class_counts = np.zeros(19, dtype=np.int64)
            occurrences = np.zeros(19, dtype=np.int64)
            histogram = np.zeros((3, 256), dtype=np.int64)
            example_indices = set(
                np.linspace(0, len(pairs) - 1, min(config.example_count, len(pairs)), dtype=int).tolist()
            )
            raw_counts = np.zeros(256, dtype=np.int64)
            for index, pair in enumerate(pairs):
                rgb, raw = decode(pair, config)
                hist, image_row = image_statistics(rgb)
                bins, coverage = label_statistics(raw)
                histogram += hist
                class_counts += bins
                occurrences += bins > 0
                counts_by_image.append(bins)
                raw_counts += np.bincount(raw.ravel(), minlength=256)
                common = {"sample_id": pair.sample_id, "city": pair.city, "sequence": pair.sequence}
                image_rows.append(
                    {
                        **common,
                        "width": rgb.shape[1],
                        "height": rgb.shape[0],
                        "channels": 3,
                        "dtype": str(rgb.dtype),
                        **image_row,
                    }
                )
                coverage_rows.append({**common, **coverage})
                inventory.append(
                    {
                        **common,
                        "official_split": "train",
                        "coursework_split": assignments.get(pair.sample_id, "unassigned"),
                        "image_path": str(pair.image.relative_to(config.root)),
                        "annotation_path": str(pair.label.relative_to(config.root)),
                        "status": "selected",
                    }
                )
                if index in example_indices:
                    save_example(output / "examples", pair.sample_id, rgb, raw, config)
                if (index + 1) % 250 == 0:
                    print(f"Cityscapes EDA: {index + 1}/{len(pairs)} pairs", flush=True)
            total = len(pairs) * config.width * config.height
            valid = int(class_counts.sum())
            ignored = sum(int(r["ignored_pixels"]) for r in coverage_rows)
            if valid + ignored != total or int(histogram.sum()) != total * 3:
                raise DataIntegrityError("global pixel denominators do not reconcile")
            cities = Counter(p.city for p in pairs)
            sequences = Counter((p.city, p.sequence) for p in pairs)
            class_rows = [
                {
                    "train_id": i,
                    "raw_id": RAW_IDS[i],
                    "class_name": name,
                    "pixel_count": int(class_counts[i]),
                    "fraction_all_pixels": int(class_counts[i]) / total,
                    "fraction_valid_pixels": int(class_counts[i]) / valid if valid else 0.0,
                }
                for i, name in enumerate(CLASS_NAMES)
            ]
            tables = {
                "leftimg8bit/image_resolution.csv": pd.DataFrame(image_rows),
                "leftimg8bit/city_distribution.csv": pd.DataFrame(
                    [{"city": c, "image_count": n} for c, n in sorted(cities.items())]
                ),
                "leftimg8bit/sequence_distribution.csv": pd.DataFrame(
                    [{"city": c, "sequence": s, "image_count": n} for (c, s), n in sorted(sequences.items())]
                ),
                "leftimg8bit/rgb_histogram.csv": pd.DataFrame(
                    [
                        {"intensity": i, **{c: int(histogram[k, i]) for k, c in enumerate(("red", "green", "blue"))}}
                        for i in range(256)
                    ]
                ),
                "gtfine/class_pixel_distribution.csv": pd.DataFrame(class_rows),
                "gtfine/class_occurrence.csv": pd.DataFrame(
                    [
                        {
                            "train_id": i,
                            "class_name": name,
                            "image_count": int(occurrences[i]),
                            "fraction_images": int(occurrences[i]) / len(pairs),
                        }
                        for i, name in enumerate(CLASS_NAMES)
                    ]
                ),
                "gtfine/semantic_coverage.csv": pd.DataFrame(coverage_rows),
                "gtfine/raw_label_distribution.csv": pd.DataFrame(
                    [{"raw_id": i, "pixel_count": int(n)} for i, n in enumerate(raw_counts) if n]
                ),
            }
            brightness_examples = select_brightness_examples(image_rows)
            tables["leftimg8bit/brightness_examples.csv"] = pd.DataFrame(brightness_examples)[
                ["level", "sample_id", "city", "brightness_mean_0_255"]
            ]
            advanced_tables, targeted_selections = advanced_statistics(
                pairs, counts_by_image, coverage_rows, config.rare_class_rank_count
            )
            tables.update(advanced_tables)
            city_classes = tables["gtfine/class_by_city.csv"]
            if (
                city_classes.groupby("train_id").pixel_count.sum().sort_index().tolist() != class_counts.tolist()
                or city_classes.groupby("train_id").image_count_with_class.sum().sort_index().tolist()
                != occurrences.tolist()
                or len(tables["gtfine/class_pixels_by_image.csv"]) != len(pairs) * len(CLASS_NAMES)
            ):
                raise DataIntegrityError("Cityscapes advanced city/global class totals do not reconcile")
            annotation_counts = Counter(
                Path(str(r["path"])).name.split("_gtFine_")[-1] for r in before if "_gtFine_" in str(r["path"])
            )
            tables["gtfine/annotation_inventory.csv"] = pd.DataFrame(
                [{"annotation_type": k, "file_count": v} for k, v in sorted(annotation_counts.items())]
            )
            for name, frame in tables.items():
                frame.to_csv(output / name, index=False)
            pd.DataFrame(inventory).to_csv(output / "inventory.csv", index=False)
            pd.DataFrame(exclusions, columns=["path", "reason"]).to_csv(output / "exclusions.csv", index=False)
            for selection in targeted_selections:
                pair = pairs[int(selection["index"])]
                rgb, raw = decode(pair, config)
                save_example(output / "targeted_examples", pair.sample_id, rgb, raw, config)
            for selection in brightness_examples:
                pair = pairs[int(selection["image_index"])]
                save_brightness_thumbnail(
                    pair.image, output / "brightness_examples" / f"{selection['level']}.png", config.display_width
                )
            render_brightness_examples(output, brightness_examples)
            save_advanced_figures(output, tables)
            write_targeted_gallery(output, targeted_selections)
            groups: dict[str, list[str]] = defaultdict(list)
            for record in before:
                if str(record["path"]).endswith("_leftImg8bit.png"):
                    groups[str(record["sha256"])].append(str(record["path"]))
            write_json(output / "content_duplicates.json", [v for v in groups.values() if len(v) > 1])
            save_plot(
                output / "leftimg8bit/city_distribution.png",
                "Official train images by city",
                list(cities),
                list(cities.values()),
                ylabel="Images",
            )
            save_plot(
                output / "leftimg8bit/resolutions.png",
                "Image resolutions",
                [f"{config.width}×{config.height}"],
                [len(pairs)],
                ylabel="Images",
            )
            save_histogram(
                output / "leftimg8bit/brightness.png",
                "Per-image luminance (Rec. 601)",
                [float(r["brightness_mean"]) for r in image_rows],
                xlabel="Mean luminance, 0–255",
            )
            save_plot(
                output / "gtfine/class_pixel_distribution.png",
                "Class prevalence: fraction of all pixels",
                list(CLASS_NAMES),
                [int(n) / total for n in class_counts],
                ylabel="Fraction of all pixels (ignore included in denominator)",
            )
            save_plot(
                output / "gtfine/class_occurrence.png",
                "Images containing each class",
                list(CLASS_NAMES),
                occurrences.tolist(),
                ylabel="Images",
            )
            save_histogram(
                output / "gtfine/ignore_coverage.png",
                "Ignored pixel fraction per image",
                [float(r["ignore_ratio"]) for r in coverage_rows],
                xlabel="Ignored / total pixels",
            )
            summary = {
                "status": "SUCCESS",
                "dataset_id": "cityscapes",
                "scope": "official_train",
                "run_id": run_id,
                "created_at": datetime.now(timezone.utc).isoformat(),
                "approval_id": approval_id,
                "pairs": len(pairs),
                "cities": len(cities),
                "sequences": len(sequences),
                "discovered_images": len(pairs) + len(exclusions),
                "excluded_images": len(exclusions),
                "total_pixels": total,
                "valid_pixels": valid,
                "ignored_pixels": ignored,
                "ignore_fraction": ignored / total,
                "unknown_pixels": 0,
                "all_ignore_images": sum(bool(r["all_ignore"]) for r in coverage_rows),
                "coursework_test_overlap": sum(r["coursework_split"] == "test" for r in inventory),
                "fit_for_coursework_training": False,
                "mapping_source": config.mapping_source,
                "mapping_sha256": sha256_json({"names": CLASS_NAMES, "raw_ids": RAW_IDS, "colors": COLORS}),
                "config_sha256": config.digest,
                "input_sha256": sha256_json(before),
                "sample_ids_sha256": sha256_json([p.sample_id for p in pairs]),
                "example_ids": [pairs[i].sample_id for i in sorted(example_indices)],
                "advanced_gtfine_v2": True,
                "rare_class_rank_count": config.rare_class_rank_count,
                "rare_class_names": tables["gtfine/rare_class_summary.csv"].class_name.tolist(),
                "targeted_example_ids": [item["sample_id"] for item in targeted_selections],
                "brightness_examples": [
                    {key: item[key] for key in ("level", "sample_id", "city", "brightness_mean_0_255")}
                    for item in brightness_examples
                ],
                **rgb_summary(histogram),
            }
            render_reports(output, summary, tables)
            after = snapshot(config)
            write_json(output / "inputs_after.json", after)
            if before != after or sha256_file(config.root / "src/config/eda.yaml") != config.digest:
                raise DataIntegrityError("input files or EDA config changed during execution")
            write_json(
                output / "integrity_report.json",
                {
                    "passed": True,
                    "files_checked": len(before),
                    "before_sha256": sha256_json(before),
                    "after_sha256": sha256_json(after),
                    "selected_pairs": len(pairs),
                    "missing_pairs": 0,
                    "unknown_pixels": 0,
                },
            )
            summary["elapsed_seconds"] = round(time.monotonic() - started, 3)
            write_json(output / "summary.json", summary)
            write_json(
                output / "artifacts.json",
                {
                    str(p.relative_to(output)): sha256_file(p)
                    for p in sorted(output.rglob("*"))
                    if p.is_file() and p.name not in {"status.json", "artifacts.json"}
                },
            )
            write_json(output / "status.json", {"status": "SUCCESS", "run_id": run_id})
            return {
                **summary,
                "relative_path": str((output / "summary.json").relative_to(config.root)),
                "sha256": sha256_file(output / "summary.json"),
            }
        except Exception as exc:
            write_json(output / "status.json", {"status": "FAILED", "run_id": run_id, "error": str(exc)})
            raise

    def read_report(self, run_id: str) -> dict[str, object]:
        EDARequest(run_id=run_id)
        resolver = PathResolver(self.root)
        output = resolver.resolve(f"artifacts/data_reports/cityscapes/{run_id}", must_exist=True)
        if json.loads((output / "status.json").read_text())["status"] != "SUCCESS":
            raise DataIntegrityError("EDA report is not a successful completed run")
        hashes = json.loads((output / "artifacts.json").read_text())
        for relative, digest in hashes.items():
            path = (output / relative).resolve()
            if not path.is_relative_to(output) or sha256_file(path) != digest:
                raise DataIntegrityError(f"EDA artifact integrity mismatch: {relative}")
        tables = {}
        for relative in hashes:
            if relative.endswith(".csv"):
                with (output / relative).open(newline="") as handle:
                    tables[relative] = list(csv.DictReader(handle))[:20]
        return {
            "summary": json.loads((output / "summary.json").read_text()),
            "tables": tables,
            "output_root": str(output),
            "figures": [str(output / p) for p in hashes if p.endswith(".png") and not p.startswith("examples/")],
            "examples": [str(output / p) for p in hashes if p.startswith("examples/")],
            "integrity": json.loads((output / "integrity_report.json").read_text()),
        }
