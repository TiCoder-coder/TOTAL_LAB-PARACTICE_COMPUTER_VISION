import numpy as np
import pytest

from lab_1.src.processing import drawing

STYLE = {
    "base_size": (640, 360),
    "thickness": 2,
    "line": {"start": (32, 40), "end": (608, 40), "color": (255, 0, 0)},
    "circle": {"center": (160, 170), "radius": 65, "color": (0, 255, 0)},
    "rectangle": {"start": (320, 95), "end": (575, 245), "color": (0, 0, 255)},
    "text": {"origin": (32, 320), "font_scale": 0.8, "color": (255, 255, 255), "outline": (0, 0, 0)},
}


def _canvas(height=360, width=640):
    return np.full((height, width, 3), 128, dtype=np.uint8)


def test_annotate_changes_pixels():
    canvas = _canvas()
    out = drawing.annotate(canvas, "LAB 1", STYLE)
    assert out.shape == canvas.shape
    assert not np.array_equal(out, canvas)


def test_annotate_keeps_input():
    canvas = _canvas()
    original = canvas.copy()
    drawing.annotate(canvas, "LAB 1", STYLE)
    assert np.array_equal(canvas, original)


def test_annotate_contains_all_shape_colors():
    out = drawing.annotate(_canvas(), "LAB 1", STYLE)
    for color in ((255, 0, 0), (0, 255, 0), (0, 0, 255)):
        assert any((out == np.array(color, dtype=np.uint8)).all(axis=-1).ravel()), color


def test_annotate_scales_to_canvas():
    small = drawing.annotate(_canvas(180, 320), "LAB 1", STYLE)
    big = drawing.annotate(_canvas(720, 1280), "LAB 1", STYLE)
    assert small.shape == (180, 320, 3)
    assert big.shape == (720, 1280, 3)


def test_annotate_rejects_bad_canvas():
    with pytest.raises(ValueError):
        drawing.annotate(np.zeros((10, 10), dtype=np.uint8), "x", STYLE)
    with pytest.raises(ValueError):
        drawing.annotate(np.zeros((10, 10, 4), dtype=np.uint8), "x", STYLE)


def test_draw_unicode_missing_font_raises():
    with pytest.raises(OSError):
        drawing._draw_unicode(_canvas(100, 200), "xin chào", "/khong/co/font.ttf", STYLE, 1.0, 1.0)
