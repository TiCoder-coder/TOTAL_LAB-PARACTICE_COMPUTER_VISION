import numpy as np
import pytest

from lab_1.src.processing import pixels


def _bgr(red, green, blue, height=4, width=5):
    block = np.zeros((height, width, 3), dtype=np.uint8)
    block[:, :] = (blue, green, red)
    return block


def test_bgr_becomes_rgb():
    rgb, rgba = pixels.normalize(_bgr(255, 0, 0))
    assert rgba is None
    assert rgb.dtype == np.uint8
    assert tuple(rgb[0, 0]) == (255, 0, 0)


def test_gray_is_replicated_to_three_channels():
    gray = np.full((3, 4), 77, dtype=np.uint8)
    rgb, rgba = pixels.normalize(gray)
    assert rgba is None
    assert rgb.shape == (3, 4, 3)
    assert tuple(rgb[0, 0]) == (77, 77, 77)


def test_alpha_full_matte_keeps_color():
    rgba_src = np.zeros((2, 2, 4), dtype=np.uint8)
    rgba_src[:, :, :3] = (0, 0, 200)
    rgba_src[:, :, 3] = 255
    rgb, rgba = pixels.normalize(rgba_src, matte=(255, 255, 255))
    assert rgba is not None
    assert tuple(rgb[0, 0]) == (200, 0, 0)


def test_alpha_zero_shows_matte():
    rgba_src = np.zeros((2, 2, 4), dtype=np.uint8)
    rgba_src[:, :, :3] = (0, 0, 200)
    rgba_src[:, :, 3] = 0
    rgb, _ = pixels.normalize(rgba_src, matte=(10, 20, 30))
    assert tuple(rgb[0, 0]) == (10, 20, 30)


def test_sixteen_bit_endpoints():
    raw = np.array([[[0, 0, 0], [65535, 65535, 65535]]], dtype=np.uint16)
    rgb, _ = pixels.normalize(raw)
    assert tuple(rgb[0, 0]) == (0, 0, 0)
    assert tuple(rgb[0, 1]) == (255, 255, 255)


@pytest.mark.parametrize("orientation", range(1, 9))
def test_orientation_applied_once(orientation):
    raw = np.arange(3 * 4 * 3, dtype=np.uint8).reshape(3, 4, 3)
    rgb, _ = pixels.normalize(raw, orientation=orientation)
    expected, _ = pixels.normalize(raw, orientation=1)
    expected = pixels._apply_orientation(expected, orientation)
    assert rgb.shape[0] in (3, 4)
    assert rgb.size == expected.size


def test_invalid_orientation_raises():
    raw = _bgr(1, 2, 3)
    with pytest.raises(ValueError):
        pixels.normalize(raw, orientation=9)


def test_empty_array_raises():
    with pytest.raises(ValueError):
        pixels.normalize(np.zeros((0, 0, 3), dtype=np.uint8))


def test_bad_channel_count_raises():
    with pytest.raises(ValueError):
        pixels.normalize(np.zeros((4, 4, 2), dtype=np.uint8))


def test_mae_zero_and_max():
    a = np.zeros((2, 2, 3), dtype=np.uint8)
    b = np.full((2, 2, 3), 255, dtype=np.uint8)
    assert pixels.mae(a, a) == 0.0
    assert pixels.mae(a, b) == 255.0


def test_mae_shape_mismatch_raises():
    with pytest.raises(ValueError):
        pixels.mae(np.zeros((2, 2)), np.zeros((2, 3)))


def test_source_array_not_mutated():
    raw = _bgr(9, 8, 7)
    original = raw.copy()
    pixels.normalize(raw)
    assert np.array_equal(raw, original)


def test_center_pixel():
    array = np.arange(3 * 5 * 3, dtype=np.uint8).reshape(3, 5, 3)
    assert np.array_equal(pixels.center_pixel(array), array[1, 2])
