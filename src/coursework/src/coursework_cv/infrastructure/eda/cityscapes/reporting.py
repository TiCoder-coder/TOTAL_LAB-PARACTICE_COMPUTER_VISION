from __future__ import annotations

import base64
import json
from html import escape
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from PIL import Image

from .config import EDAConfig
from .labels import CLASS_NAMES, COLORS, IGNORE_ID, map_labels


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def save_plot(path: Path, title: str, labels: list[str], values: list[float], *, ylabel: str) -> None:
    figure = Figure(figsize=(11, 5), layout="constrained")
    FigureCanvasAgg(figure)
    axis = figure.subplots()
    axis.bar(labels, values, color="#246b8e")
    axis.set_title(title)
    axis.set_ylabel(ylabel)
    axis.tick_params(axis="x", labelrotation=70)
    axis.grid(axis="y", alpha=0.2)
    figure.savefig(path, dpi=130)


def save_histogram(path: Path, title: str, values: list[float], *, xlabel: str) -> None:
    figure = Figure(figsize=(9, 4), layout="constrained")
    FigureCanvasAgg(figure)
    axis = figure.subplots()
    axis.hist(values, bins=30, color="#246b8e")
    axis.set(title=title, xlabel=xlabel, ylabel="Images")
    figure.savefig(path, dpi=130)


def save_example(output: Path, sample_id: str, rgb: np.ndarray, raw: np.ndarray, config: EDAConfig) -> None:
    mapped = map_labels(raw)
    palette = np.zeros((256, 3), dtype=np.uint8)
    palette[:19] = COLORS
    palette[IGNORE_ID] = (255, 0, 255)
    width = min(config.display_width, rgb.shape[1])
    size = (width, max(1, round(rgb.shape[0] * width / rgb.shape[1])))
    image = Image.fromarray(rgb).resize(size, Image.Resampling.LANCZOS)
    mask = Image.fromarray(palette[mapped]).resize(size, Image.Resampling.NEAREST)
    overlay = Image.blend(image, mask, config.overlay_alpha)
    ignore = Image.fromarray(np.where(mapped == IGNORE_ID, 255, 0).astype(np.uint8)).resize(
        size, Image.Resampling.NEAREST
    )
    for part, picture in (("rgb", image), ("mask", mask), ("overlay", overlay), ("ignore", ignore)):
        picture.save(output / f"{sample_id}_{part}.png")


def image_html(path: Path) -> str:
    payload = base64.b64encode(path.read_bytes()).decode("ascii")
    return f'<img alt="{escape(path.stem)}" src="data:image/png;base64,{payload}" style="max-width:100%">'


def save_brightness_thumbnail(source: Path, target: Path, display_width: int) -> None:
    with Image.open(source) as image:
        if image.mode != "RGB":
            raise ValueError(f"brightness example is not RGB: {source}")
        width = min(display_width, image.width)
        height = max(1, round(image.height * width / image.width))
        image.resize((width, height), Image.Resampling.LANCZOS).save(target)


def render_brightness_examples(output: Path, selections: list[dict[str, object]]) -> None:
    cards = []
    for row in selections:
        level = str(row["level"])
        cards.append(
            '<figure><div class="brightness-image">'
            + image_html(output / "brightness_examples" / f"{level}.png")
            + "</div><figcaption><strong>"
            + escape(level)
            + "</strong><br>"
            + escape(str(row["sample_id"]))
            + " · "
            + escape(str(row["city"]))
            + f"<br>Mean luminance: {float(row['brightness_mean_0_255']):.2f} / 255"
            + "</figcaption></figure>"
        )
    css = (
        "<style>:root{color-scheme:light dark}body{font:16px system-ui;max-width:1300px;margin:auto;"
        "padding:20px;background:#f4f7fb;color:#0b1f3a}.brightness-grid{display:grid;"
        "grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}figure{margin:0;padding:12px;"
        "background:#eaf1f8;border:1px solid #c7d3e0;border-radius:10px}img{width:100%;height:auto}"
        "figcaption{line-height:1.5;margin-top:8px;overflow-wrap:anywhere}"
        "@media(max-width:750px){.brightness-grid{grid-template-columns:1fr}}"
        "@media(prefers-color-scheme:dark){body{background:#0b1220;color:#e5eef9}"
        "figure{background:#13243d;border-color:#374151}}</style>"
    )
    (output / "leftimg8bit/brightness_examples.html").write_text(
        '<!doctype html><html lang="vi"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        "<title>Cityscapes — three brightness levels</title>"
        + css
        + "<h1>Cityscapes — ba mức sáng</h1>"
        + "<p>Ảnh lấy từ official raw train. Xếp theo mean luminance Rec. 601 trên RGB gốc, "
        "thang 0–255; ảnh thu nhỏ chỉ để xem. Đây không phải nhãn ngày/đêm hoặc mùa vụ.</p>"
        + '<div class="brightness-grid">'
        + "".join(cards)
        + "</div></html>",
        encoding="utf-8",
    )


def html_document(title: str, body: str) -> str:
    return (
        '<!doctype html><html lang="vi"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{escape(title)}</title><style>body{{font:16px system-ui;max-width:1200px;margin:32px auto;padding:16px;color:#183044}}"
        "table{border-collapse:collapse;display:block;overflow:auto}td,th{padding:7px;border:1px solid #ccd6dd}"
        "figure{margin:20px 0}a{color:#146a92}pre{white-space:pre-wrap}</style>"
        f"<h1>{escape(title)}</h1>{body}</html>"
    )


def render_reports(output: Path, summary: dict[str, object], tables: dict[str, pd.DataFrame]) -> None:
    note = (
        "<p>Scope: official_train, chỉ leftImg8bit/train và gtFine/train. "
        "Đây là EDA mô tả, không phải thống kê fit cho coursework training. "
        "Số mẫu overlap với coursework test được ghi trong summary và lineage.</p>"
        f"<pre>{escape(json.dumps(summary, ensure_ascii=False, indent=2))}</pre>"
    )
    for part in ("leftimg8bit", "gtfine"):
        body = note
        for relative, table in tables.items():
            if relative.startswith(part + "/"):
                filename = Path(relative).name
                body += f'<h2>{escape(filename)}</h2><p><a href="{escape(filename)}">CSV đầy đủ</a></p>'
                body += table.head(20).to_html(index=False, escape=True)
        for figure in sorted((output / part).glob("*.png")):
            body += image_html(figure)
        if part == "gtfine":
            if (output / "gtfine/targeted_examples.html").exists():
                body += '<p><a href="targeted_examples.html">Targeted rare-class and ignore examples</a></p>'
            body += "<p>Ignore hiển thị màu magenta; ignore mask: trắng = ignored, đen = valid.</p>"
            body += (
                "<p>Palette: "
                + escape(", ".join(f"{name}={color}" for name, color in zip(CLASS_NAMES, COLORS, strict=True)))
                + "</p>"
            )
        if part == "leftimg8bit" and (output / "leftimg8bit/brightness_examples.html").exists():
            body += '<p><a href="brightness_examples.html">Ba mức sáng: lowest / median / highest</a></p>'
        for image in sorted((output / "examples").glob("*.png")):
            if (part == "leftimg8bit" and image.stem.endswith("_rgb")) or (part == "gtfine"):
                body += f"<figure><figcaption>{escape(image.stem)}</figcaption>{image_html(image)}</figure>"
        (output / part / "report.html").write_text(html_document(f"Cityscapes {part} — EDA", body), encoding="utf-8")
    (output / "gtfine/semantic_examples.html").write_text(
        html_document(
            "Cityscapes — semantic examples",
            "".join(image_html(p) for p in sorted((output / "examples").glob("*.png"))),
        ),
        encoding="utf-8",
    )
    (output / "report.html").write_text(
        html_document(
            "Cityscapes — EDA official train",
            note
            + '<p><a href="leftimg8bit/report.html">Ảnh RGB</a> · <a href="gtfine/report.html">Annotation</a></p>'
            + '<p><a href="inventory.csv">Inventory</a> · <a href="exclusions.csv">Exclusions</a> · '
            '<a href="integrity_report.json">Integrity report</a></p>',
        ),
        encoding="utf-8",
    )
