import hashlib
from pathlib import Path

import cv2
import numpy as np

from lab_1.config import paths, settings as cfg
from lab_1.src import export
from lab_1.src.processing import drawing, geometry, pixels


def _synthetic_rgb():
    width, height = 320, 240
    ys, xs = np.mgrid[0:height, 0:width]
    red = (xs / width * 255).astype(np.uint8)
    green = (ys / height * 255).astype(np.uint8)
    blue = ((xs + ys) % 256).astype(np.uint8)
    return np.dstack([red, green, blue])


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def test_end_to_end_flow(tmp_path):
    rgb_source = _synthetic_rgb()
    bgr = cv2.cvtColor(rgb_source, cv2.COLOR_RGB2BGR)
    original_bgr = bgr.copy()

    rgb, rgba = pixels.normalize(bgr, matte=cfg.MATTE_RGB)
    assert np.array_equal(rgb, rgb_source)
    assert rgba is None
    height, width = rgb.shape[:2]

    specs = export.discover_formats([".png", ".jpg", ".webp"])
    first = export.export_variants(rgb, tmp_path / "run", "normalized", specs)
    assert any(row["filename"] == "normalized.png" and row["status"] == "PASS" for row in first)
    assert any(row["filename"] == "normalized.jpg" and row["status"] == "PASS" for row in first)
    assert any(row["filename"] == "normalized.webp" and row["status"] == "PASS" for row in first)

    box = geometry.ratio_box((width, height), cfg.MAIN_RATIO)
    assert box is not None
    x0, y0, x1, y1 = box
    roi = rgb[y0:y1, x0:x1].copy()
    canvas = cv2.resize(roi, cfg.MAIN_SIZE, interpolation=cv2.INTER_AREA)
    assert canvas.shape == (cfg.MAIN_SIZE[1], cfg.MAIN_SIZE[0], 3)

    annotated = drawing.annotate(canvas, text=cfg.TEXT, style=cfg.DRAW_STYLE)
    assert annotated.shape == canvas.shape
    assert not np.array_equal(annotated, canvas)

    final = export.export_variants(annotated, tmp_path / "run", "annotated", specs)
    png_row = next(row for row in final if row["filename"] == "annotated.png")
    assert png_row["status"] == "PASS"
    assert png_row["mae"] == 0.0

    from PIL import Image

    with Image.open(png_row["path"]) as image:
        image.load()
        reloaded = np.asarray(image.convert("RGB"))
    assert reloaded.shape == (360, 640, 3)
    assert np.array_equal(reloaded, annotated)

    assert np.array_equal(bgr, original_bgr)
    names = {p.name for p in (tmp_path / "run").iterdir()}
    assert {"annotated.png", "normalized.png"} <= names
    assert all(str(p).startswith(str(tmp_path)) for p in (tmp_path / "run").iterdir())


def test_input_image_unchanged_if_present():
    if not paths.INPUT_FILE.exists():
        return
    before = _sha(paths.INPUT_FILE)
    raw = cv2.imread(str(paths.INPUT_FILE), cv2.IMREAD_UNCHANGED)
    pixels.normalize(raw)
    after = _sha(paths.INPUT_FILE)
    assert before == after
