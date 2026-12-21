"""Per-image and per-city gtFine statistics for Cityscapes official train."""

from __future__ import annotations

from collections import defaultdict
from html import escape
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

from ....domain.errors import DataIntegrityError
from .labels import CLASS_NAMES
from .reporting import image_html


def advanced_statistics(
    pairs: list[object],
    counts_by_image: list[np.ndarray],
    coverage_rows: list[dict[str, object]],
    rare_class_rank_count: int,
) -> tuple[dict[str, pd.DataFrame], list[dict[str, str]]]:
    if len(pairs) != len(counts_by_image) or len(pairs) != len(coverage_rows) or not pairs:
        raise DataIntegrityError("Cityscapes advanced EDA inputs do not align")
    class_rows: list[dict[str, object]] = []
    profile_rows: list[dict[str, object]] = []
    city_indices: dict[str, list[int]] = defaultdict(list)
    matrix = np.stack(counts_by_image).astype(np.int64)
    if matrix.shape[1] != len(CLASS_NAMES):
        raise DataIntegrityError("Cityscapes advanced class count width must be 19")
    for index, (pair, counts, coverage) in enumerate(zip(pairs, matrix, coverage_rows, strict=True)):
        total = int(coverage["total_pixels"])
        valid = int(coverage["valid_pixels"])
        ignored = int(coverage["ignored_pixels"])
        if int(counts.sum()) != valid or valid + ignored != total:
            raise DataIntegrityError(f"Cityscapes per-image class totals do not reconcile: {pair.sample_id}")
        city_indices[pair.city].append(index)
        common = {"sample_id": pair.sample_id, "city": pair.city, "sequence": pair.sequence}
        for train_id, pixels in enumerate(counts):
            amount = int(pixels)
            class_rows.append(
                {
                    **common,
                    "train_id": train_id,
                    "class_name": CLASS_NAMES[train_id],
                    "pixel_count": amount,
                    "present": amount > 0,
                    "total_pixels": total,
                    "valid_pixels": valid,
                    "fraction_all_pixels": amount / total,
                    "fraction_valid_pixels": amount / valid if valid else None,
                }
            )
        dominant_id = int(np.argmax(counts)) if valid else None
        profile_rows.append(
            {
                **common,
                "total_pixels": total,
                "valid_pixels": valid,
                "ignored_pixels": ignored,
                "ignore_ratio": ignored / total,
                "class_present_count": int(np.count_nonzero(counts)),
                "dominant_train_id": dominant_id,
                "dominant_class": CLASS_NAMES[dominant_id] if dominant_id is not None else None,
                "dominant_fraction_valid": float(counts[dominant_id] / valid) if dominant_id is not None else None,
            }
        )

    city_class_rows: list[dict[str, object]] = []
    ignore_city_rows: list[dict[str, object]] = []
    for city, indices in sorted(city_indices.items()):
        city_counts = matrix[indices].sum(axis=0)
        city_valid = sum(int(coverage_rows[i]["valid_pixels"]) for i in indices)
        city_ignored = sum(int(coverage_rows[i]["ignored_pixels"]) for i in indices)
        city_total = sum(int(coverage_rows[i]["total_pixels"]) for i in indices)
        if int(city_counts.sum()) != city_valid or city_valid + city_ignored != city_total:
            raise DataIntegrityError(f"Cityscapes city class totals do not reconcile: {city}")
        ratios = np.array([float(coverage_rows[i]["ignore_ratio"]) for i in indices])
        ignore_city_rows.append(
            {
                "city": city,
                "image_count": len(indices),
                "total_pixels": city_total,
                "valid_pixels": city_valid,
                "ignored_pixels": city_ignored,
                "ignore_fraction_weighted": city_ignored / city_total,
                "median_image_ignore_ratio": float(np.quantile(ratios, 0.5, method="linear")),
                "p95_image_ignore_ratio": float(np.quantile(ratios, 0.95, method="linear")),
            }
        )
        for train_id, pixels in enumerate(city_counts):
            occurrence = int(np.count_nonzero(matrix[indices, train_id]))
            city_class_rows.append(
                {
                    "city": city,
                    "train_id": train_id,
                    "class_name": CLASS_NAMES[train_id],
                    "pixel_count": int(pixels),
                    "fraction_all_pixels": int(pixels) / city_total,
                    "fraction_valid_pixels": int(pixels) / city_valid if city_valid else None,
                    "image_count_with_class": occurrence,
                    "fraction_images_city": occurrence / len(indices),
                    "city_image_count": len(indices),
                    "city_valid_pixels": city_valid,
                    "city_total_pixels": city_total,
                }
            )

    global_occurrence = np.count_nonzero(matrix, axis=0)
    selected_classes = sorted(
        (i for i, n in enumerate(global_occurrence) if n > 0), key=lambda i: (int(global_occurrence[i]), i)
    )[:rare_class_rank_count]
    reasons: dict[int, list[str]] = defaultdict(list)
    rare_rows = []
    for rank, train_id in enumerate(selected_classes, start=1):
        candidate = min(
            (i for i in range(len(pairs)) if matrix[i, train_id] > 0),
            key=lambda i: (-int(matrix[i, train_id]), pairs[i].sample_id),
        )
        reasons[candidate].append(f"rare_rank_{rank}_{CLASS_NAMES[train_id]}")
        rare_rows.append(
            {
                "rank": rank,
                "train_id": train_id,
                "class_name": CLASS_NAMES[train_id],
                "image_count": int(global_occurrence[train_id]),
                "pixel_count": int(matrix[:, train_id].sum()),
                "city_count": sum(bool(np.any(matrix[indices, train_id])) for indices in city_indices.values()),
                "example_sample_id": pairs[candidate].sample_id,
            }
        )
    ordered = sorted(range(len(pairs)), key=lambda i: (float(coverage_rows[i]["ignore_ratio"]), pairs[i].sample_id))
    for index, reason in (
        (ordered[0], "lowest_ignore"),
        (ordered[(len(ordered) - 1) // 2], "median_ignore"),
        (ordered[-1], "highest_ignore"),
    ):
        reasons[index].append(reason)
    selections = [
        {"sample_id": pairs[i].sample_id, "city": pairs[i].city, "reason": ";".join(reasons[i]), "index": i}
        for i in sorted(reasons, key=lambda j: pairs[j].sample_id)
    ]
    tables = {
        "gtfine/class_pixels_by_image.csv": pd.DataFrame(class_rows),
        "gtfine/image_label_profile.csv": pd.DataFrame(profile_rows),
        "gtfine/class_by_city.csv": pd.DataFrame(city_class_rows),
        "gtfine/ignore_by_city.csv": pd.DataFrame(ignore_city_rows),
        "gtfine/rare_class_summary.csv": pd.DataFrame(
            rare_rows,
            columns=["rank", "train_id", "class_name", "image_count", "pixel_count", "city_count", "example_sample_id"],
        ),
        "gtfine/targeted_examples.csv": pd.DataFrame(selections)[["sample_id", "city", "reason"]],
    }
    return tables, selections


def save_advanced_figures(output: Path, tables: dict[str, pd.DataFrame]) -> None:
    frame = tables["gtfine/class_by_city.csv"]
    cities = sorted(frame.city.unique())
    values = np.array(
        [
            frame.loc[frame.city == city].sort_values("train_id").fraction_valid_pixels.fillna(0).to_numpy()
            for city in cities
        ]
    )
    figure = Figure(figsize=(13, 8), layout="constrained")
    FigureCanvasAgg(figure)
    axis = figure.subplots()
    heatmap = axis.imshow(values, cmap="viridis", vmin=0, aspect="auto")
    axis.set(
        title="Class prevalence by city (valid pixels only)",
        xlabel="Cityscapes trainId class",
        ylabel="City",
        xticks=np.arange(len(CLASS_NAMES)),
        yticks=np.arange(len(cities)),
        xticklabels=CLASS_NAMES,
        yticklabels=cities,
    )
    axis.tick_params(axis="x", labelrotation=70)
    figure.colorbar(heatmap, ax=axis, label="Class pixels / valid pixels in city")
    figure.savefig(output / "gtfine/class_by_city.png", dpi=140)

    ignored = tables["gtfine/ignore_by_city.csv"]
    figure = Figure(figsize=(12, 5), layout="constrained")
    FigureCanvasAgg(figure)
    axis = figure.subplots()
    axis.bar(ignored.city, ignored.ignore_fraction_weighted, color="#246b8e")
    axis.set(title="Ignored pixels by city", ylabel="Ignored / all city pixels", xlabel="City")
    axis.tick_params(axis="x", labelrotation=70)
    figure.savefig(output / "gtfine/ignore_by_city.png", dpi=140)


def write_targeted_gallery(output: Path, selections: list[dict[str, str]]) -> None:
    body = [
        "<p>Official raw train, descriptive only. Samples selected by rare-class pixel maximum and ignore-ratio "
        "minimum/median/maximum. Ignore mask: white = ignored; magenta in palette = ignored.</p>"
    ]
    for item in selections:
        sample_id = item["sample_id"]
        body.append(
            f"<section><h2>{escape(sample_id)}</h2><p>City: {escape(item['city'])}; "
            f"reason: {escape(item['reason'])}</p>"
            + "".join(
                f"<figure><figcaption>{part}</figcaption>"
                + image_html(output / "targeted_examples" / f"{sample_id}_{part}.png")
                + "</figure>"
                for part in ("rgb", "mask", "overlay", "ignore")
            )
            + "</section>"
        )
    css = (
        "<style>:root{color-scheme:light dark}body{font:16px system-ui;max-width:1200px;margin:auto;padding:20px;"
        "background:#f4f7fb;color:#0b1f3a}section{background:#eaf1f8;border-left:5px solid #1f4e79;"
        "padding:14px;margin:20px 0;border-radius:8px}figure{display:inline-block;max-width:48%;margin:1%}"
        "img{max-width:100%}@media(prefers-color-scheme:dark){body{background:#0b1220;color:#e5eef9}"
        "section{background:#13243d;border-color:#75a9e4}}</style>"
    )
    (output / "gtfine/targeted_examples.html").write_text(
        '<!doctype html><html lang="vi"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        "<title>Cityscapes targeted gtFine examples</title>"
        + css
        + "<h1>Cityscapes — Targeted gtFine examples</h1>"
        + "".join(body)
        + "</html>",
        encoding="utf-8",
    )
