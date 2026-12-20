"""Acquire the KITTI raw sensor stream needed for depth pairing.

For every drive present in the depth annotations this script downloads the
official ``<drive>_sync.zip`` from the KITTI endpoint, extracts only the
``image_02`` stream (plus timestamps), publishes it under
``data/bronze/kitti/raw/<drive>_sync/``, then deletes the archive. The
official ``<date>_calib.zip`` is fetched once per capture date.

Only official sources are used. Nothing is transformed; discarded streams
(image_00/01/03, velodyne, oxts) are simply not extracted. Existing extracted
drives are reused, so the script is resumable.

Usage:
    python scripts/acquire_kitti_raw.py [--workers 4] [--keep-archives]
"""

from __future__ import annotations

import argparse
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from coursework_cv.infrastructure.datasets.acquisition import DownloadManager, DownloadSpec  # noqa: E402
from coursework_cv.infrastructure.datasets.extraction import SafeExtractor  # noqa: E402

BASE_URL = "https://s3.eu-central-1.amazonaws.com/avg-kitti/raw_data"


def _drives(raw: Path) -> list[str]:
    depth = raw / "data_depth_annotated"
    drives = {path.name.removesuffix("_sync") for path in (depth / "train").iterdir() if path.is_dir()}
    drives |= {path.name.removesuffix("_sync") for path in (depth / "val").iterdir() if path.is_dir()}
    return sorted(drives)


def _keep_image_02(name: str) -> bool:
    return "/image_02/" in name or name.endswith("image_02/timestamps.txt")


def _acquire_drive(raw: Path, drive: str, *, keep_archives: bool) -> tuple[str, str]:
    destination = raw / f"{drive}_sync"
    if destination.is_dir() and any(destination.rglob("image_02")):
        return drive, "reused"
    archive = raw / f"{drive}_sync.zip"
    DownloadManager().acquire(DownloadSpec(drive, f"{BASE_URL}/{drive}/{drive}_sync.zip", archive))
    SafeExtractor().extract_selected(archive, destination, _keep_image_02)
    if not keep_archives:
        archive.unlink()
    return drive, "acquired"


def _acquire_calib(raw: Path, date: str) -> None:
    target = raw / date / "calib_cam_to_cam.txt"
    if target.is_file():
        return
    archive = raw / f"{date}_calib.zip"
    DownloadManager().acquire(DownloadSpec(f"calib_{date}", f"{BASE_URL}/{date}_calib.zip", archive))
    staging = raw / f".calib_staging_{date}"
    SafeExtractor().extract(archive, staging)
    target.parent.mkdir(parents=True, exist_ok=True)
    for name in ("calib_cam_to_cam.txt", "calib_imu_to_velo.txt", "calib_velo_to_cam.txt"):
        if (staging / name).is_file():
            (staging / name).replace(target.parent / name)
    archive.unlink(missing_ok=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--keep-archives", action="store_true")
    args = parser.parse_args(argv)

    raw = args.root / "data" / "bronze" / "kitti" / "raw"
    drives = _drives(raw)
    dates = sorted({drive[:10] for drive in drives})
    for date in dates:
        _acquire_calib(raw, date)
    started = time.time()
    failures: list[str] = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(_acquire_drive, raw, drive, keep_archives=args.keep_archives): drive for drive in drives}
        for index, future in enumerate(as_completed(futures), start=1):
            drive = futures[future]
            try:
                _, status = future.result()
            except Exception as exc:  # noqa: BLE001 - report and continue
                failures.append(drive)
                print(f"[{index}/{len(drives)}] {drive}: FAILED {exc}", flush=True)
                continue
            print(f"[{index}/{len(drives)}] {drive}: {status}", flush=True)
    print(f"done in {time.time() - started:.0f}s, failures={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
