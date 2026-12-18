import cv2
import numpy as np
import pytest

from lab_1.src.processing import geometry


@pytest.fixture
def fake_1200x800():
    return np.zeros((800, 1200, 3), dtype=np.uint8)


def test_ratio_box_1200x800(fake_1200x800):
    size = (1200, 800)
    assert geometry.ratio_box(size, (16, 9)) == (0, 62, 1200, 737)
    assert geometry.ratio_box(size, (9, 16)) == (375, 0, 825, 800)
    assert geometry.ratio_box(size, (1, 1)) == (200, 0, 1000, 800)


def test_ratio_box_reduces():
    box = geometry.ratio_box((30, 10), (21, 9))
    assert box is not None
    x0, y0, x1, y1 = box
    assert (x1 - x0) * 3 == (y1 - y0) * 7


def test_ratio_box_not_feasible():
    assert geometry.ratio_box((1, 1), (16, 9)) is None


def test_ratio_box_invalid_params():
    with pytest.raises(ValueError):
        geometry.ratio_box((100, 100), (-1, 2))
    with pytest.raises(ValueError):
        geometry.ratio_box((100, 100), (1, 2), anchor=(1.5, 0.5))
    with pytest.raises(ValueError):
        geometry.ratio_box((100, 100), (1, 2), keep=0.0)


def test_ratio_box_anchor_positions():
    size = (1000, 1000)
    top_left = geometry.ratio_box(size, (1, 1), anchor=(0.0, 0.0))
    center = geometry.ratio_box(size, (1, 1), anchor=(0.5, 0.5))
    bottom_right = geometry.ratio_box(size, (1, 1), anchor=(1.0, 1.0))
    assert top_left == (0, 0, 1000, 1000)
    assert center == (0, 0, 1000, 1000)
    assert bottom_right == (0, 0, 1000, 1000)


def test_ratio_box_keep_levels():
    size = (1200, 800)
    full = geometry.ratio_box(size, (16, 9), keep=1.0)
    half = geometry.ratio_box(size, (16, 9), keep=0.5)
    w_full = full[2] - full[0]
    w_half = half[2] - half[0]
    assert w_half < w_full


def test_iter_ratios_3x2():
    ratios = set(geometry.iter_ratios((3, 2)))
    assert ratios == {(1, 1), (1, 2), (2, 1), (3, 1), (3, 2)}
    assert len(ratios) == 5


def test_iter_ratios_coprime_only():
    for p, q in geometry.iter_ratios((10, 10)):
        import math
        assert math.gcd(p, q) == 1


def test_scan_ratios_counts():
    rgb = np.zeros((4, 6, 3), dtype=np.uint8)
    result = geometry.scan_ratios(rgb)
    expected = sum(1 for _ in geometry.iter_ratios((6, 4)))
    assert result["candidates"] == expected
    assert result["passed"] == expected
    assert result["failed"] == 0


def test_fraction_box_basic():
    box = geometry.fraction_box((100, 200), (0.1, 0.2, 0.7, 0.8))
    assert box == (10, 40, 70, 160)


def test_fraction_box_invalid():
    with pytest.raises(ValueError):
        geometry.fraction_box((100, 100), (0.5, 0.2, 0.4, 0.8))


def test_resize_scaled_half():
    rgb = np.zeros((800, 1200, 3), dtype=np.uint8)
    out = geometry.resize_scaled(rgb, 0.5)
    assert out.shape == (400, 600, 3)


def test_resize_scaled_invalid():
    with pytest.raises(ValueError):
        geometry.resize_scaled(np.zeros((10, 10, 3), dtype=np.uint8), 0)
    with pytest.raises(ValueError):
        geometry.resize_scaled(np.zeros((10, 10, 3), dtype=np.uint8), float("inf"))


def test_resize_frame_fit():
    rgb = np.full((800, 1200, 3), 10, dtype=np.uint8)
    out = geometry.resize_frame(rgb, (640, 360), "fit")
    assert out.shape == (360, 640, 3)
    assert out[180, 0, 0] == 255
    assert out[180, 320, 0] == 10


def test_resize_frame_cover():
    rgb = np.zeros((800, 1200, 3), dtype=np.uint8)
    out = geometry.resize_frame(rgb, (640, 360), "cover")
    assert out.shape == (360, 640, 3)


def test_resize_frame_invalid_mode():
    with pytest.raises(ValueError):
        geometry.resize_frame(np.zeros((10, 10, 3), dtype=np.uint8), (5, 5), "bad")


def test_resize_independent_from_source():
    rng = np.random.default_rng(0)
    rgb = rng.integers(0, 255, (120, 160, 3), dtype=np.uint8)
    original = rgb.copy()
    geometry.resize_scaled(rgb, 0.5)
    geometry.resize_frame(rgb, (100, 100), "fit")
    assert np.array_equal(rgb, original)


def test_draw_box_preview_preserves_source():
    rgb = np.zeros((50, 50, 3), dtype=np.uint8)
    original = rgb.copy()
    preview = geometry.draw_box_preview(rgb, (10, 10, 40, 40))
    assert np.array_equal(rgb, original)
    assert not np.array_equal(preview, rgb)
