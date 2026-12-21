"""KITTI §5.3 statistics over the frozen coursework train selection."""

from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

from ....domain.errors import DataIntegrityError

PERCENTILES = (5, 25, 50, 75, 95, 99)


def depth_quantiles(counts: np.ndarray) -> dict[str, float | None]:
    valid = int(counts[1:].sum())
    cumulative = np.cumsum(counts[1:])
    return {
        f"p{percent}_m": float((np.searchsorted(cumulative, (valid * percent + 99) // 100, side="left") + 1) / 256)
        if valid
        else None
        for percent in PERCENTILES
    }


def depth_extension(counts: np.ndarray, total: int, max_depth_m: int) -> dict[str, object]:
    valid = int(counts[1:].sum())
    threshold = max_depth_m * 256
    within = int(counts[1 : threshold + 1].sum())
    beyond = valid - within
    return {
        "valid_pixels": valid,
        "zero_pixels": int(counts[0]),
        "total_pixels": total,
        "native_valid_fraction_all": valid / total,
        "within_80m_pixels": within,
        "above_80m_pixels": beyond,
        "within_80m_fraction_all": within / total,
        "within_80m_fraction_valid": within / valid if valid else None,
        "min_m": float((np.flatnonzero(counts[1:])[0] + 1) / 256) if valid else None,
        "max_m": float((np.flatnonzero(counts[1:])[-1] + 1) / 256) if valid else None,
        **depth_quantiles(counts),
    }


class SpatialCoverage:
    def __init__(self, grid_width: int, grid_height: int) -> None:
        self.width = grid_width
        self.height = grid_height
        self.by_resolution: dict[tuple[int, int], tuple[np.ndarray, np.ndarray]] = {}

    def add(self, raw: np.ndarray) -> None:
        height, width = raw.shape
        if width < self.width or height < self.height:
            raise DataIntegrityError("coverage grid exceeds KITTI image resolution")
        x_edges = np.linspace(0, width, self.width + 1, dtype=int)
        y_edges = np.linspace(0, height, self.height + 1, dtype=int)
        valid = np.add.reduceat(
            np.add.reduceat((raw > 0).astype(np.int32), y_edges[:-1], axis=0), x_edges[:-1], axis=1
        ).astype(np.int64)
        total = np.outer(np.diff(y_edges), np.diff(x_edges)).astype(np.int64)
        key = (width, height)
        if key not in self.by_resolution:
            self.by_resolution[key] = (np.zeros_like(valid), np.zeros_like(total))
        counts, denominators = self.by_resolution[key]
        counts += valid
        denominators += total

    def rows(self) -> list[dict[str, object]]:
        result = []
        for resolution, arrays in [
            ("all", self._all()),
            *[(f"{w}x{h}", v) for (w, h), v in sorted(self.by_resolution.items())],
        ]:
            valid, total = arrays
            for y in range(self.height):
                for x in range(self.width):
                    result.append(
                        {
                            "resolution": resolution,
                            "grid_x": x,
                            "grid_y": y,
                            "valid_pixels": int(valid[y, x]),
                            "total_pixels": int(total[y, x]),
                            "valid_fraction": float(valid[y, x] / total[y, x]) if total[y, x] else None,
                        }
                    )
        return result

    def _all(self) -> tuple[np.ndarray, np.ndarray]:
        valid = np.zeros((self.height, self.width), dtype=np.int64)
        total = np.zeros_like(valid)
        for v, t in self.by_resolution.values():
            valid += v
            total += t
        return valid, total


def coverage_distribution(depth_rows: list[dict[str, object]]) -> list[dict[str, object]]:
    fractions = np.array([float(r["valid_fraction"]) for r in depth_rows])
    edges = np.linspace(0, 1, 21)
    bins, _ = np.histogram(fractions, bins=edges)
    return [
        {
            "start_fraction": float(edges[i]),
            "end_fraction": float(edges[i + 1]),
            "image_count": int(n),
            "fraction_images": float(n / len(fractions)),
        }
        for i, n in enumerate(bins)
    ]


def drive_coverage(depth_rows: list[dict[str, object]]) -> list[dict[str, object]]:
    groups: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in depth_rows:
        groups[str(row["group_id"])].append(row)
    result = []
    for group, records in sorted(groups.items()):
        coverage = np.array([float(r["valid_fraction"]) for r in records])
        valid = sum(int(r["valid_pixels"]) for r in records)
        total = sum(int(r["total_pixels"]) for r in records)
        result.append(
            {
                "group_id": group,
                "sample_count": len(records),
                "valid_pixels": valid,
                "total_pixels": total,
                "valid_fraction_weighted": valid / total,
                "mean_image_coverage": float(coverage.mean()),
                "median_image_coverage": float(np.median(coverage)),
                "min_image_coverage": float(coverage.min()),
                "max_image_coverage": float(coverage.max()),
            }
        )
    return result


def camera_metadata(
    rows: list[dict[str, str]],
    calibrations: dict[Path, np.ndarray],
    sha_by_path: dict[str, str],
    root: Path,
    image_rows: list[dict[str, object]],
) -> list[dict[str, object]]:
    counts = Counter((r["date"], r["calibration_path"]) for r in rows)
    sizes: dict[str, set[tuple[int, int]]] = defaultdict(set)
    for row, image in zip(rows, image_rows, strict=True):
        sizes[row["calibration_path"]].add((int(image["width"]), int(image["height"])))
    result = []
    for (date, relative), count in sorted(counts.items()):
        matrix = calibrations[root / relative].reshape(3, 4)
        result.append(
            {
                "date": date,
                "calibration_path": relative,
                "calibration_sha256": sha_by_path[relative],
                "sample_count": count,
                "image_sizes": ";".join(f"{w}x{h}" for w, h in sorted(sizes[relative])),
                "fx": float(matrix[0, 0]),
                "fy": float(matrix[1, 1]),
                "cx": float(matrix[0, 2]),
                "cy": float(matrix[1, 2]),
            }
        )
    return result


def sequences(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    groups: dict[str, list[int]] = defaultdict(list)
    for row in rows:
        groups[row["group_id"]].append(int(row["frame_id"]))
    result = []
    for group, frames in sorted(groups.items()):
        frames.sort()
        steps = np.diff(frames)
        result.append(
            {
                "date": group[:10],
                "group_id": group,
                "annotated_frame_count": len(frames),
                "first_annotated_frame": frames[0],
                "last_annotated_frame": frames[-1],
                "median_annotated_step": float(np.median(steps)) if len(steps) else None,
                "annotated_steps_gt_1": int((steps > 1).sum()),
                "max_annotated_step": int(steps.max()) if len(steps) else None,
            }
        )
    return result


def perceptual_hash(image: Image.Image) -> int:
    import cv2

    small = np.asarray(image.convert("L").resize((32, 32), Image.Resampling.LANCZOS), dtype=np.float32)
    low = cv2.dct(small)[:8, :8].ravel()
    bits = low > np.median(low[1:])
    bits[0] = False
    value = 0
    for bit in bits:
        value = (value << 1) | int(bit)
    return value


def duplicate_diagnostics(
    rows: list[dict[str, str]], image_hashes: list[int], sha_by_path: dict[str, str], threshold: int
) -> tuple[list[dict[str, object]], list[dict[str, object]], list[dict[str, object]]]:
    exact = []
    by_sha: dict[str, list[int]] = defaultdict(list)
    for i, row in enumerate(rows):
        by_sha[sha_by_path[row["image_path"]]].append(i)
    for digest, indices in sorted(by_sha.items()):
        if len(indices) > 1:
            exact.append(
                {
                    "sha256": digest,
                    "sample_count": len(indices),
                    "sample_ids": ";".join(rows[i]["sample_id"] for i in indices),
                    "drive_count": len({rows[i]["group_id"] for i in indices}),
                }
            )

    parent = list(range(len(rows)))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    buckets: dict[tuple[int, int], list[int]] = defaultdict(list)
    matches = []
    segments = ((0, 13), (13, 13), (26, 13), (39, 13), (52, 12))
    for i, value in enumerate(image_hashes):
        keys = [(part, (value >> shift) & ((1 << length) - 1)) for part, (shift, length) in enumerate(segments)]
        candidates = set().union(*(buckets[key] for key in keys))
        for j in sorted(candidates):
            distance = (value ^ image_hashes[j]).bit_count()
            if distance <= threshold:
                left, right = find(i), find(j)
                if left != right:
                    parent[right] = left
                matches.append(
                    {
                        "left_sample_id": rows[j]["sample_id"],
                        "right_sample_id": rows[i]["sample_id"],
                        "hamming_distance": distance,
                        "left_drive": rows[j]["group_id"],
                        "right_drive": rows[i]["group_id"],
                        "frame_delta": abs(int(rows[i]["frame_id"]) - int(rows[j]["frame_id"])),
                    }
                )
        for key in keys:
            buckets[key].append(i)
    components: dict[int, list[int]] = defaultdict(list)
    for i in range(len(rows)):
        components[find(i)].append(i)
    groups = [
        {
            "group_index": k,
            "sample_count": len(indices),
            "drive_count": len({rows[i]["group_id"] for i in indices}),
            "sample_ids": ";".join(rows[i]["sample_id"] for i in indices),
        }
        for k, indices in enumerate((v for v in components.values() if len(v) > 1), start=1)
    ]
    return exact, matches, groups


def select_examples(
    rows: list[dict[str, str]], depth_rows: list[dict[str, object]], count: int
) -> list[dict[str, object]]:
    order = sorted(range(len(rows)), key=lambda i: (float(depth_rows[i]["valid_fraction"]), rows[i]["sample_id"]))
    selections: dict[int, str] = {}
    for index, reason in (
        (order[0], "lowest_coverage"),
        (order[len(order) // 2], "median_coverage"),
        (order[-1], "highest_coverage"),
    ):
        selections[index] = reason
    dates = sorted({r["date"] for r in rows})
    for date in dates:
        if not any(rows[i]["date"] == date for i in selections):
            index = next(i for i, row in enumerate(rows) if row["date"] == date)
            selections[index] = f"date_{date}"
    for index in np.linspace(0, len(rows) - 1, min(len(rows), count), dtype=int):
        if len(selections) >= count:
            break
        selections.setdefault(int(index), "evenly_spaced")
    return [
        {
            "sample_id": rows[i]["sample_id"],
            "reason": reason,
            "valid_fraction": depth_rows[i]["valid_fraction"],
            "index": i,
        }
        for i, reason in sorted(selections.items())
    ]


def write_extended_tables(
    output: Path, tables: dict[str, pd.DataFrame], summary: dict[str, object], grid_width: int, grid_height: int
) -> None:
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    spatial = tables["spatial_valid_coverage.csv"]
    for resolution in ("all", *sorted(set(spatial.resolution) - {"all"})):
        values = (
            spatial.loc[spatial.resolution == resolution, "valid_fraction"].to_numpy().reshape(grid_height, grid_width)
        )
        fig, ax = plt.subplots(figsize=(10, 5))
        image = ax.imshow(values, cmap="viridis", vmin=0, vmax=1, aspect="auto")
        ax.set(
            title=f"Valid depth coverage: {resolution} (normalized {grid_width}x{grid_height} grid)",
            xlabel="Normalized image x",
            ylabel="Normalized image y",
        )
        fig.colorbar(image, ax=ax, label="Valid / all pixels in grid cell")
        fig.tight_layout()
        fig.savefig(output / f"spatial_coverage_{resolution}.png", dpi=140)
        plt.close(fig)
