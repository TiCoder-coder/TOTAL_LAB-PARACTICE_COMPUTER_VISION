import numpy as np
import pytest

from lab_1.config import settings as cfg
from lab_1.src.processing import drawing


def _canvas(w, h):
    return np.zeros((h, w, 3), dtype=np.uint8)


def _region_has(array, color, box, tol=40):
    x0, y0, x1, y1 = box
    region = array[y0:y1, x0:x1].reshape(-1, 3).astype(int)
    target = np.array(color, dtype=int)
    return bool(np.any(np.all(np.abs(region - target) <= tol, axis=1)))


@pytest.mark.parametrize("size", [(640, 360), (512, 512)])
def test_shapes_present(size):
    w, h = size
    canvas = _canvas(w, h)
    original = canvas.copy()
    out = drawing.annotate(canvas, text=cfg.TEXT, style=cfg.DRAW_STYLE, font_path=cfg.FONT_PATH)
    assert out.shape == canvas.shape
    assert out.dtype == np.uint8
    assert np.array_equal(canvas, original)
    sx = w / 640
    sy = h / 360
    line_color = cfg.DRAW_STYLE["line"]["color"]
    circle_color = cfg.DRAW_STYLE["circle"]["color"]
    rect_color = cfg.DRAW_STYLE["rectangle"]["color"]
    assert _region_has(out, line_color, (int(30 * sx), int(35 * sy), int(610 * sx), int(46 * sy)))
    cx, cy = cfg.DRAW_STYLE["circle"]["center"]
    r = cfg.DRAW_STYLE["circle"]["radius"]
    assert _region_has(out, circle_color, (int((cx - r) * sx), int((cy - r) * sy), int((cx + r) * sx), int((cy + r) * sy)))
    rx0, ry0 = cfg.DRAW_STYLE["rectangle"]["start"]
    rx1, ry1 = cfg.DRAW_STYLE["rectangle"]["end"]
    assert _region_has(out, rect_color, (int(rx0 * sx), int(ry0 * sy), int(rx1 * sx), int(ry1 * sy)))


def test_text_changes_pixels():
    canvas = _canvas(640, 360)
    out = drawing.annotate(canvas, text=cfg.TEXT, style=cfg.DRAW_STYLE)
    ox, oy = cfg.DRAW_STYLE["text"]["origin"]
    text_region = out[oy - 30:oy + 10, ox:ox + 260]
    assert np.count_nonzero(text_region) > 0


def test_circle_not_elliptical():
    canvas = _canvas(800, 400)
    out = drawing.annotate(canvas, text=cfg.TEXT, style=cfg.DRAW_STYLE)
    green = np.all(np.abs(out.astype(int) - np.array(cfg.DRAW_STYLE["circle"]["color"])) <= 40, axis=2)
    ys, xs = np.where(green)
    if len(xs) > 0:
        span_x = xs.max() - xs.min()
        span_y = ys.max() - ys.min()
        assert abs(span_x - span_y) <= 6


def test_invalid_canvas_raises():
    with pytest.raises(ValueError):
        drawing.annotate(np.zeros((10, 10), dtype=np.uint8), text="x", style=cfg.DRAW_STYLE)
