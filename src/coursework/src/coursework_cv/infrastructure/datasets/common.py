"""Shared helpers for dataset adapters.

Only standard-library code lives here: PNG header parsing (so dimensions can be
read without an imaging dependency), CSV/JSON manifest IO and path helpers.
Nothing here transforms image or label content.
"""

from __future__ import annotations

import csv
import json
import struct
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_size(path: Path) -> tuple[int, int]:
    """Return ``(width, height)`` from a PNG IHDR header.

    Raises:
        ValueError: when the file is not a PNG or is truncated.
    """

    with path.open("rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise ValueError(f"not a readable PNG: {path.name}")
    width, height = struct.unpack(">II", header[16:24])
    return int(width), int(height)


def relative_posix(path: Path, root: Path) -> str:
    """Return a POSIX relative path of ``path`` under ``root``."""

    return path.resolve().relative_to(root.resolve()).as_posix()


def iter_files(root: Path, suffix: str) -> Iterable[Path]:
    """Yield files with ``suffix`` under ``root`` in deterministic order."""

    if not root.is_dir():
        return
    yield from sorted(p for p in root.rglob(f"*{suffix}") if p.is_file())


def write_json(path: Path, payload: object) -> Path:
    """Write a JSON document with stable formatting."""

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
    return path


def read_json(path: Path) -> object:
    """Read a JSON document."""

    return json.loads(path.read_text(encoding="utf-8"))


def write_csv(path: Path, fieldnames: Sequence[str], rows: Iterable[Mapping[str, object]]) -> Path:
    """Write rows as CSV with a fixed column order."""

    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(fieldnames), extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)
    return path


def read_csv(path: Path) -> list[dict[str, str]]:
    """Read a CSV document into a list of dictionaries."""

    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


__all__ = [
    "PNG_SIGNATURE",
    "iter_files",
    "read_csv",
    "read_json",
    "read_png_size",
    "relative_posix",
    "write_csv",
    "write_json",
]
