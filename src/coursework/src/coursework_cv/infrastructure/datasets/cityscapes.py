"""Cityscapes adapter: raw discovery, RGB/gtFine pairing and group resolution.

Official structure (fine annotations)::

    leftImg8bit/{train,val,test}/<city>/<city>_<seq>_<frame>_leftImg8bit.png
    gtFine/{train,val,test}/<city>/<city>_<seq>_<frame>_gtFine_*.png

Images are paired with their semantic label file by the shared
``<city>_<seq>_<frame>`` prefix. The group identifier is the city, so a
group-based split can never separate frames of the same city.

No label is remapped and no image is decoded beyond its PNG header.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from .common import iter_files, read_png_size, relative_posix

LABEL_SUFFIX = "_gtFine_labelIds.png"
IMAGE_SUFFIX = "_leftImg8bit.png"
OFFICIAL_SPLITS = ("train", "val", "test")


@dataclass(frozen=True)
class CityscapesPair:
    """One discovered RGB/label pair (or an unpaired record)."""

    sample_id: str
    city: str
    official_split: str
    image_relpath: str | None
    annotation_relpath: str | None
    width: int | None = None
    height: int | None = None
    issues: tuple[str, ...] = field(default_factory=())


def _prefix(path: Path, suffix: str) -> str:
    name = path.name
    return name[: -len(suffix)] if name.endswith(suffix) else name


def _find_root(raw_root: Path, name: str) -> Path | None:
    """Locate an official Cityscapes folder (``leftImg8bit``/``gtFine``) under raw.

    The archive may have been extracted directly into ``raw/`` or into a
    per-archive directory (``raw/<archive-stem>/leftImg8bit/...``).
    """

    direct = raw_root / name
    if direct.is_dir():
        return direct
    candidates = sorted(path for path in raw_root.rglob(name) if path.is_dir())
    return candidates[0] if candidates else None


def scan_pairs(raw_root: Path, coursework_root: Path) -> list[CityscapesPair]:
    """Discover every Cityscapes RGB/label record under ``raw_root``.

    ``raw_root`` is the bronze ``raw/`` directory containing (possibly nested)
    ``leftImg8bit`` and ``gtFine`` folders. Unpaired or unreadable records are
    returned with ``issues`` populated instead of being silently dropped.
    """

    images_root = _find_root(raw_root, "leftImg8bit")
    labels_root = _find_root(raw_root, "gtFine")
    images: dict[str, Path] = {}
    if images_root is not None:
        for path in iter_files(images_root, ".png"):
            if path.name.endswith(IMAGE_SUFFIX):
                images[_prefix(path, IMAGE_SUFFIX)] = path
    labels: dict[str, Path] = {}
    if labels_root is not None:
        for path in iter_files(labels_root, ".png"):
            if path.name.endswith(LABEL_SUFFIX):
                labels[_prefix(path, LABEL_SUFFIX)] = path

    records: list[CityscapesPair] = []
    for prefix in sorted(set(images) | set(labels)):
        image = images.get(prefix)
        label = labels.get(prefix)
        official_split = ""
        city = ""
        if image is not None:
            official_split = image.relative_to(images_root).parts[0]
            city = image.parent.name
        elif label is not None:
            official_split = label.relative_to(labels_root).parts[0]
            city = label.parent.name
        issues: list[str] = []
        width = height = None
        if image is None:
            issues.append("missing_image")
        if label is None:
            issues.append("missing_annotation")
        if image is not None:
            try:
                width, height = read_png_size(image)
            except ValueError:
                issues.append("unreadable_image")
        records.append(
            CityscapesPair(
                sample_id=prefix,
                city=city,
                official_split=official_split,
                image_relpath=relative_posix(image, coursework_root) if image else None,
                annotation_relpath=relative_posix(label, coursework_root) if label else None,
                width=width,
                height=height,
                issues=tuple(issues),
            )
        )
    return records


__all__ = ["CityscapesPair", "OFFICIAL_SPLITS", "scan_pairs"]
