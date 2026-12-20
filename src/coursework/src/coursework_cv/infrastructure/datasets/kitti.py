"""KITTI adapter: depth ground truth, RGB image_02, calibration and groups.

Official structures used::

    depth (data_depth_annotated.zip):
        {train,val}/<date>_drive_<drive>_sync/proj_depth/groundtruth/image_02/<frame>.png

    raw ( <drive>_sync.zip ):
        <date>/<date>_drive_<drive>_sync/image_02/data/<frame>.png
        <date>/<date>_drive_<drive>_sync/image_02/timestamps.txt
        <date>/calib_cam_to_cam.txt

A sample is identified by ``(date, drive, camera, frame)``. The group is the
drive, so a group split never separates consecutive frames of one sequence.
Depth PNGs are kept byte-for-byte; nothing is decoded into metres here.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from .common import iter_files, read_png_size, relative_posix

_DRIVE_RE = re.compile(r"^(?P<date>\d{4}_\d{2}_\d{2})_drive_(?P<drive>\d{4})_sync$")
_DATE_RE = re.compile(r"^\d{4}_\d{2}_\d{2}$")


@dataclass(frozen=True)
class KittiPair:
    """One discovered RGB/depth record (or an unpaired record)."""

    sample_id: str
    date: str
    drive_id: str
    camera_id: str
    frame_id: str
    official_split: str
    image_relpath: str | None
    depth_relpath: str | None
    calibration_relpath: str | None = None
    width: int | None = None
    height: int | None = None
    issues: tuple[str, ...] = field(default_factory=())

    @property
    def group_id(self) -> str:
        """Drive-level group identifier."""

        return f"{self.date}_drive_{self.drive_id}"


def _depth_entries(depth_root: Path) -> dict[tuple[str, str, str, str, str], Path]:
    """Map (official_split, date, drive, camera, frame) -> depth path."""

    found: dict[tuple[str, str, str, str, str], Path] = {}
    for path in iter_files(depth_root, ".png"):
        parts = path.relative_to(depth_root).parts
        # split/date_drive_sync/proj_depth/groundtruth/image_02/frame.png
        if len(parts) < 6 or "groundtruth" not in parts:
            continue
        match = _DRIVE_RE.match(parts[1])
        if not match:
            continue
        camera = parts[-2]
        frame = path.stem
        key = (parts[0], match.group("date"), match.group("drive"), camera, frame)
        found[key] = path
    return found


def _rgb_entries(raw_root: Path) -> dict[tuple[str, str, str, str], Path]:
    """Map (date, drive, camera, frame) -> RGB path under raw drives.

    The drive directory may be nested at any depth (e.g. when each
    ``<drive>_sync.zip`` was extracted into its own directory).
    """

    found: dict[tuple[str, str, str, str], Path] = {}
    for path in iter_files(raw_root, ".png"):
        parts = path.relative_to(raw_root).parts
        for index, part in enumerate(parts[:-3]):
            match = _DRIVE_RE.match(part)
            if match and parts[index + 2] == "data":
                found[(match.group("date"), match.group("drive"), parts[index + 1], path.stem)] = path
                break
    return found


def _calibration(raw_root: Path) -> dict[str, Path]:
    """Map capture date -> calib_cam_to_cam.txt (from <date>_calib.zip)."""

    found: dict[str, Path] = {}
    for path in sorted(raw_root.rglob("calib_cam_to_cam.txt")):
        date = next((part for part in path.parts if _DATE_RE.match(part)), None)
        if date:
            found.setdefault(date, path)
    return found


def scan_pairs(raw_root: Path, depth_root: Path, coursework_root: Path, *, camera: str = "image_02") -> list[KittiPair]:
    """Discover every KITTI depth/RGB record and resolve its group and calibration."""

    depth = _depth_entries(depth_root)
    rgb = _rgb_entries(raw_root)
    calibration = _calibration(raw_root)
    records: list[KittiPair] = []
    for (official_split, date, drive, cam, frame) in sorted(depth):
        if cam != camera:
            continue
        depth_path = depth[(official_split, date, drive, cam, frame)]
        image_path = rgb.get((date, drive, cam, frame))
        issues: list[str] = []
        width = height = None
        if image_path is None:
            issues.append("missing_image")
        else:
            try:
                width, height = read_png_size(image_path)
            except ValueError:
                issues.append("unreadable_image")
        try:
            read_png_size(depth_path)
        except ValueError:
            issues.append("unreadable_depth")
        calib = calibration.get(date)
        records.append(
            KittiPair(
                sample_id=f"{date}_drive_{drive}_{cam}_{frame}",
                date=date,
                drive_id=drive,
                camera_id=cam,
                frame_id=frame,
                official_split=official_split,
                image_relpath=relative_posix(image_path, coursework_root) if image_path else None,
                depth_relpath=relative_posix(depth_path, coursework_root),
                calibration_relpath=relative_posix(calib, coursework_root) if calib else None,
                width=width,
                height=height,
                issues=tuple(issues),
            )
        )
    return records


__all__ = ["KittiPair", "scan_pairs"]
