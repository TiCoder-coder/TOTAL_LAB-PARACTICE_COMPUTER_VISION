import cv2
import numpy as np
import pytest

from lab_1.src.processing import pixels


def test_bgr_red_becomes_rgb_red():
    raw = np.zeros((2, 2, 3), dtype=np.uint8)
    raw[:, :, 2] = 255
    rgb, rgba = pixels.normalize(raw)
    assert rgba is None
    assert tuple(rgb[0, 0]) == (255, 0, 0)


def test_grayscale_replicated_three_channels():
    raw = np.full((3, 4), 128, dtype=np.uint8)
    rgb, rgba = pixels.normalize(raw)
    assert rgb.shape == (3, 4, 3)
    assert np.all(rgb[:, :, 0] == rgb[:, :, 1])
    assert np.all(rgb[:, :, 1] == rgb[:, :, 2])
    assert rgba is None


def test_alpha_zero_is_matte_white():
    raw = np.zeros((1, 1, 4), dtype=np.uint8)
    raw[0, 0] = (0, 0, 255, 0)
    rgb, rgba = pixels.normalize(raw, matte=(255, 255, 255))
    assert tuple(rgb[0, 0]) == (255, 255, 255)
    assert rgba is not None and rgba.shape[2] == 4


def test_alpha_full_keeps_color():
    raw = np.zeros((1, 1, 4), dtype=np.uint8)
    raw[0, 0] = (0, 0, 255, 255)
    rgb, _ = pixels.normalize(raw)
    assert tuple(rgb[0, 0]) == (255, 0, 0)


def test_sixteen_bit_endpoints():
    raw = np.array([[0, 65535]], dtype=np.uint16)
    rgb, _ = pixels.normalize(raw)
    assert rgb[0, 0, 0] == 0
    assert rgb[0, 1, 0] == 255


def test_orientation_applied_once():
    raw = np.zeros((2, 3, 3), dtype=np.uint8)
    raw[0, 0] = (10, 20, 30)
    rotated, _ = pixels.normalize(raw, orientation=6)
    assert rotated.shape[:2] == (3, 2)


def test_orientation_invalid():
    raw = np.zeros((2, 2, 3), dtype=np.uint8)
    with pytest.raises(ValueError):
        pixels.normalize(raw, orientation=9)


def test_empty_raises():
    with pytest.raises(ValueError):
        pixels.normalize(np.array([], dtype=np.uint8))


def test_mae_extremes():
    a = np.zeros((2, 2), dtype=np.uint8)
    b = np.full((2, 2), 255, dtype=np.uint8)
    assert pixels.mae(a, b) == 255.0
    assert pixels.mae(a, a) == 0.0


def test_mae_shape_mismatch():
    with pytest.raises(ValueError):
        pixels.mae(np.zeros((2, 2)), np.zeros((2, 3)))


def test_input_preserved():
    raw = np.random.default_rng(0).integers(0, 255, (5, 5, 3), dtype=np.uint8)
    original = raw.copy()
    pixels.normalize(raw)
    assert np.array_equal(raw, original)


def test_matches_pillow_reference():
    from PIL import Image

    raw = np.random.default_rng(1).integers(0, 255, (6, 7, 3), dtype=np.uint8)
    rgb, _ = pixels.normalize(raw)
    pil = np.asarray(Image.fromarray(cv2.cvtColor(raw, cv2.COLOR_BGR2RGB)))
    assert np.array_equal(rgb, pil)
