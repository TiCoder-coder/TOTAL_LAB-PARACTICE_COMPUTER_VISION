from __future__ import annotations

import numpy as np

from ....domain.errors import DataIntegrityError

CLASS_NAMES = (
    "road",
    "sidewalk",
    "building",
    "wall",
    "fence",
    "pole",
    "traffic light",
    "traffic sign",
    "vegetation",
    "terrain",
    "sky",
    "person",
    "rider",
    "car",
    "truck",
    "bus",
    "train",
    "motorcycle",
    "bicycle",
)
RAW_IDS = (7, 8, 11, 12, 13, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 31, 32, 33)
COLORS = (
    (128, 64, 128),
    (244, 35, 232),
    (70, 70, 70),
    (102, 102, 156),
    (190, 153, 153),
    (153, 153, 153),
    (250, 170, 30),
    (220, 220, 0),
    (107, 142, 35),
    (152, 251, 152),
    (70, 130, 180),
    (220, 20, 60),
    (255, 0, 0),
    (0, 0, 142),
    (0, 0, 70),
    (0, 60, 100),
    (0, 80, 100),
    (0, 0, 230),
    (119, 11, 32),
)
IGNORE_ID = 255
KNOWN_RAW_IDS = frozenset(range(34)) | {255}


def map_labels(raw: np.ndarray) -> np.ndarray:
    if raw.dtype != np.uint8 or raw.ndim != 2:
        raise DataIntegrityError("labelIds must be a two-dimensional uint8 array")
    observed = set(np.unique(raw).tolist())
    unknown = observed - KNOWN_RAW_IDS
    if unknown:
        raise DataIntegrityError(f"unknown raw label IDs: {sorted(unknown)}")
    lookup = np.full(256, IGNORE_ID, dtype=np.uint8)
    lookup[list(RAW_IDS)] = np.arange(19, dtype=np.uint8)
    return lookup[raw]


def label_statistics(raw: np.ndarray) -> tuple[np.ndarray, dict[str, int | float | bool]]:
    mapped = map_labels(raw)
    bins = np.bincount(mapped.ravel(), minlength=256).astype(np.int64)
    total = raw.size
    valid = int(bins[:19].sum())
    ignored = int(bins[IGNORE_ID])
    if valid + ignored != total:
        raise DataIntegrityError("class/ignore pixel counts do not reconcile")
    return bins[:19], {
        "total_pixels": total,
        "valid_pixels": valid,
        "ignored_pixels": ignored,
        "unknown_pixels": 0,
        "valid_ratio": valid / total,
        "ignore_ratio": ignored / total,
        "all_ignore": valid == 0,
    }
