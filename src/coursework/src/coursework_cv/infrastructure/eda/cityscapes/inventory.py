from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from pathlib import Path

from ....domain.errors import DataIntegrityError, PathEscapeError
from ...storage.integrity import sha256_file
from .config import EDAConfig


@dataclass(frozen=True)
class Pair:
    sample_id: str
    city: str
    sequence: str
    image: Path
    label: Path


def train_files(config: EDAConfig) -> list[Path]:
    files = []
    for root in (config.image_root, config.annotation_root):
        for path in sorted(root.rglob("*")):
            if path.is_symlink():
                raise PathEscapeError(f"symlink inside EDA input: {path}")
            if not path.resolve().is_relative_to(root):
                raise PathEscapeError(f"EDA input escapes its train root: {path}")
            if path.is_file() and path.name != ".DS_Store":
                files.append(path)
    return files


def discover(config: EDAConfig) -> tuple[list[Pair], list[dict[str, str]]]:
    files = train_files(config)
    images: dict[str, Path] = {}
    labels: dict[str, Path] = {}
    exclusions = []
    for path in files:
        target = images if path.is_relative_to(config.image_root) else labels
        suffix = "_leftImg8bit.png" if target is images else "_gtFine_labelIds.png"
        if path.name.endswith(suffix):
            sample_id = path.name.removesuffix(suffix)
            if not re.fullmatch(r"[a-z]+_\d{6}_\d{6}", sample_id) or path.parent.name != sample_id.split("_")[0]:
                raise DataIntegrityError(f"invalid sample path: {path}")
            if sample_id in target:
                raise DataIntegrityError(f"ambiguous sample ID: {sample_id}")
            target[sample_id] = path
        elif target is images:
            canonical = path.with_name(re.sub(r"\(\d+\)(?=\.png$)", "", path.name))
            if canonical != path and canonical.is_file() and sha256_file(path) == sha256_file(canonical):
                exclusions.append(
                    {"path": str(path.relative_to(config.root)), "reason": "duplicate_noncanonical_filename"}
                )
            else:
                raise DataIntegrityError(f"unrecognized image file: {path}")
    if not images or images.keys() != labels.keys():
        raise DataIntegrityError(
            "missing image/label pairs",
            context={
                "missing_labels": sorted(images.keys() - labels.keys()),
                "missing_images": sorted(labels.keys() - images.keys()),
            },
        )
    pairs = [Pair(s, s.split("_")[0], s.split("_")[1], images[s], labels[s]) for s in sorted(images)]
    return pairs, exclusions


def snapshot(config: EDAConfig) -> list[dict[str, object]]:
    files = train_files(config)
    metadata_root = config.root / "data/bronze/cityscapes/splits"
    for split in ("train", "test"):
        path = metadata_root / split / "manifest.csv"
        if path.exists():
            if path.is_symlink() or not path.resolve().is_relative_to(config.root):
                raise PathEscapeError("manifest metadata escapes coursework root")
            files.append(path)
    return [
        {"path": str(p.relative_to(config.root)), "bytes": p.stat().st_size, "sha256": sha256_file(p)}
        for p in sorted(files)
    ]


def coursework_assignments(config: EDAConfig) -> dict[str, str]:
    assignments = {}
    for split in ("train", "test"):
        path = config.root / f"data/bronze/cityscapes/splits/{split}/manifest.csv"
        if not path.exists():
            continue
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                sample_id = row["sample_id"]
                if sample_id in assignments:
                    raise DataIntegrityError(f"duplicate coursework assignment: {sample_id}")
                assignments[sample_id] = row["split"]
    return assignments
