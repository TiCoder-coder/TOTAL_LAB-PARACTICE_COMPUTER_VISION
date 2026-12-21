from __future__ import annotations

import numpy as np
from PIL import Image

from ....domain.errors import DataIntegrityError
from .config import EDAConfig
from .inventory import Pair


def decode(pair: Pair, config: EDAConfig) -> tuple[np.ndarray, np.ndarray]:
    with Image.open(pair.image) as image:
        if image.mode != "RGB" or image.size != (config.width, config.height):
            raise DataIntegrityError(f"unexpected RGB mode or resolution: {pair.sample_id}")
        rgb = np.asarray(image).copy()
    with Image.open(pair.label) as label:
        if label.mode != "L" or label.size != (config.width, config.height):
            raise DataIntegrityError(f"unexpected label mode or resolution: {pair.sample_id}")
        raw = np.asarray(label).copy()
    if rgb.dtype != np.uint8 or raw.dtype != np.uint8:
        raise DataIntegrityError(f"unexpected dtype: {pair.sample_id}")
    return rgb, raw


def image_statistics(rgb: np.ndarray) -> tuple[np.ndarray, dict[str, float]]:
    if rgb.ndim != 3 or rgb.shape[2] != 3 or rgb.dtype != np.uint8:
        raise DataIntegrityError("image must be RGB uint8")
    hist = np.stack([np.bincount(rgb[..., c].ravel(), minlength=256) for c in range(3)])
    levels = np.arange(256, dtype=np.float64)
    means = hist @ levels / (rgb.shape[0] * rgb.shape[1])
    luminance = np.einsum("ijk,k->ij", rgb, np.array([0.299, 0.587, 0.114], dtype=np.float32))
    return hist, {
        "mean_r": float(means[0]),
        "mean_g": float(means[1]),
        "mean_b": float(means[2]),
        "brightness_mean": float(luminance.mean(dtype=np.float64)),
        "brightness_std": float(luminance.std(dtype=np.float64)),
    }


def rgb_summary(hist: np.ndarray) -> dict[str, list[float]]:
    counts = hist.sum(axis=1)
    levels = np.arange(256, dtype=np.float64)
    means = hist @ levels / counts
    variance = np.maximum(hist @ (levels**2) / counts - means**2, 0)
    return {
        "mean_rgb_0_255": means.tolist(),
        "std_rgb_0_255": np.sqrt(variance).tolist(),
        "mean_rgb_0_1": (means / 255).tolist(),
        "std_rgb_0_1": (np.sqrt(variance) / 255).tolist(),
    }


def select_brightness_examples(image_rows: list[dict[str, object]]) -> list[dict[str, object]]:
    """Choose full-resolution mean-luminance minimum, median rank and maximum."""
    if not image_rows:
        raise DataIntegrityError("cannot select brightness examples from an empty Cityscapes run")
    ordered = sorted(
        range(len(image_rows)),
        key=lambda i: (float(image_rows[i]["brightness_mean"]), str(image_rows[i]["sample_id"])),
    )
    return [
        {
            "level": level,
            "sample_id": image_rows[index]["sample_id"],
            "city": image_rows[index]["city"],
            "brightness_mean_0_255": float(image_rows[index]["brightness_mean"]),
            "image_index": index,
        }
        for level, index in (
            ("lowest", ordered[0]),
            ("median", ordered[(len(ordered) - 1) // 2]),
            ("highest", ordered[-1]),
        )
    ]
