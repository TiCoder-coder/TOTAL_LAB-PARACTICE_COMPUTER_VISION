import numpy as np
import pytest

from lab_1.src.processing import geometry


def test_fraction_box_exact_bounds():
    assert geometry.fraction_box((100, 200), (0.10, 0.20, 0.70, 0.80)) == (10, 40, 70, 160)


def test_fraction_box_minimum_one_pixel():
    x0, y0, x1, y1 = geometry.fraction_box((10, 10), (0.99, 0.99, 1.0, 1.0))
    assert x1 - x0 >= 1 and y1 - y0 >= 1


@pytest.mark.parametrize("bad", [(0.5, 0.1, 0.4, 0.9), (-0.1, 0.1, 0.5, 0.5), (0.1, 0.5, 0.9, 0.4)])
def test_fraction_box_rejects_invalid(bad):
    with pytest.raises(ValueError):
        geometry.fraction_box((100, 100), bad)


def test_ratio_box_16_9_on_1200x800():
    x0, y0, x1, y1 = geometry.ratio_box((1200, 800), (16, 9))
    assert (x1 - x0, y1 - y0) == (1200, 675)
    assert (x1 - x0) * 9 == (y1 - y0) * 16


def test_ratio_box_reduces_ratio():
    assert geometry.ratio_box((1200, 800), (32, 18)) == geometry.ratio_box((1200, 800), (16, 9))


def test_ratio_box_infeasible_returns_none():
    assert geometry.ratio_box((10, 10), (20, 1)) is None


@pytest.mark.parametrize("kwargs", [{"anchor": (1.5, 0.5)}, {"keep": 0.0}, {"keep": 1.5}])
def test_ratio_box_rejects_bad_params(kwargs):
    with pytest.raises(ValueError):
        geometry.ratio_box((100, 100), (1, 1), **kwargs)


def test_ratio_box_anchor_corners():
    size = (100, 100)
    tl = geometry.ratio_box(size, (1, 1), anchor=(0.0, 0.0), keep=0.5)
    br = geometry.ratio_box(size, (1, 1), anchor=(1.0, 1.0), keep=0.5)
    assert tl[0] == 0 and tl[1] == 0
    assert br[2] == 100 and br[3] == 100


def test_ratio_box_keep_scales_size():
    full = geometry.ratio_box((300, 300), (1, 1), keep=1.0)
    half = geometry.ratio_box((300, 300), (1, 1), keep=0.5)
    assert (full[2] - full[0]) // 2 == half[2] - half[0]


def test_iter_ratios_are_coprime_and_bounded():
    pairs = list(geometry.iter_ratios((5, 3)))
    assert all(1 <= p <= 5 and 1 <= q <= 3 for p, q in pairs)
    from math import gcd

    assert all(gcd(p, q) == 1 for p, q in pairs)


def test_scan_ratios_all_passed():
    rgb = np.zeros((6, 8, 3), dtype=np.uint8)
    report = geometry.scan_ratios(rgb)
    assert report["candidates"] == report["passed"]
    assert report["failed"] == 0


def test_resize_scaled_output_size():
    rgb = np.zeros((40, 60, 3), dtype=np.uint8)
    assert geometry.resize_scaled(rgb, 0.5).shape[:2] == (20, 30)
    assert geometry.resize_scaled(rgb, 2.0).shape[:2] == (80, 120)


@pytest.mark.parametrize("scale", [0, -1, float("nan"), float("inf")])
def test_resize_scaled_rejects_bad(scale):
    with pytest.raises(ValueError):
        geometry.resize_scaled(np.zeros((4, 4, 3), dtype=np.uint8), scale)


def test_resize_frame_fit_pads():
    rgb = np.zeros((100, 50, 3), dtype=np.uint8)
    out = geometry.resize_frame(rgb, (200, 200), "fit")
    assert out.shape == (200, 200, 3)
    assert np.all(out[:, 0] == 255)


def test_resize_frame_cover_fills():
    rgb = np.zeros((100, 50, 3), dtype=np.uint8)
    out = geometry.resize_frame(rgb, (200, 200), "cover")
    assert out.shape == (200, 200, 3)


def test_resize_frame_rejects_bad_mode():
    with pytest.raises(ValueError):
        geometry.resize_frame(np.zeros((4, 4, 3), dtype=np.uint8), (10, 10), "stretch")


def test_resize_frame_rejects_bad_size():
    with pytest.raises(ValueError):
        geometry.resize_frame(np.zeros((4, 4, 3), dtype=np.uint8), (0, 10), "fit")


def test_draw_box_preview_does_not_mutate():
    rgb = np.zeros((20, 20, 3), dtype=np.uint8)
    original = rgb.copy()
    preview = geometry.draw_box_preview(rgb, (2, 2, 10, 10))
    assert np.array_equal(rgb, original)
    assert preview.sum() > 0
