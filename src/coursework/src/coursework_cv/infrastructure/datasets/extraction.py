"""Safe archive extraction into the bronze layer.

Extraction never writes directly into a populated dataset directory: the
archive is expanded into a staging directory next to the destination, every
member is validated against path traversal / absolute paths / symlinks, and
the staging tree is only published (renamed) once the whole extraction
succeeded. A failed extraction leaves no partial dataset behind.
"""

from __future__ import annotations

import logging
import os
import shutil
import tarfile
import tempfile
import zipfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from ...domain.errors import DataIntegrityError
from ..storage.integrity import is_safe_member, validate_archive

LOGGER = logging.getLogger(__name__)


@dataclass(frozen=True)
class ExtractionReport:
    """Outcome of one safe extraction."""

    archive: str
    destination: Path
    extracted_entries: int
    extracted_bytes: int
    status: str  # extracted | reused
    archive_sha256: str


class SafeExtractor:
    """Validate-then-extract archive helper."""

    def __init__(self, *, max_total_bytes: int = 200 * 1024**3) -> None:
        self._max_total_bytes = max_total_bytes

    def extract(self, archive: Path, destination: Path) -> ExtractionReport:
        """Extract ``archive`` into ``destination`` (published atomically)."""

        return self._extract(archive, destination, keep=None)

    def extract_selected(self, archive: Path, destination: Path, keep: Callable[[str], bool]) -> ExtractionReport:
        """Extract only members accepted by ``keep`` (path is the archive member).

        Used to retain the required sensor stream (e.g. ``image_02``) while
        discarding unrelated streams, without ever modifying the archive.
        """

        return self._extract(archive, destination, keep=keep)

    def _extract(self, archive: Path, destination: Path, *, keep: Callable[[str], bool] | None) -> ExtractionReport:
        report = validate_archive(archive)
        archive_digest = str(report["sha256"])
        if destination.is_dir() and any(destination.iterdir()):
            LOGGER.info("destination already populated, reusing: %s", destination)
            entries, total = self._measure(destination)
            return ExtractionReport(archive.name, destination, entries, total, "reused", archive_digest)

        destination.parent.mkdir(parents=True, exist_ok=True)
        staging = Path(tempfile.mkdtemp(prefix=f".extract-{archive.stem}-", dir=destination.parent))
        try:
            if zipfile.is_zipfile(archive):
                entries, total = self._extract_zip(archive, staging, keep)
            elif tarfile.is_tarfile(archive):
                entries, total = self._extract_tar(archive, staging, keep)
            else:
                raise DataIntegrityError(f"unsupported archive format: {archive.name}")
            if total > self._max_total_bytes:
                raise DataIntegrityError(
                    f"archive expands beyond the size limit: {archive.name}",
                    context={"bytes": total, "limit": self._max_total_bytes},
                )
            self._check_space(destination.parent, total)
            if destination.exists():
                destination.rmdir()  # empty placeholder created by the repo layout
            os.replace(staging, destination)
        except Exception:
            shutil.rmtree(staging, ignore_errors=True)
            raise
        LOGGER.info("extracted %s -> %s (%d entries)", archive.name, destination, entries)
        return ExtractionReport(archive.name, destination, entries, total, "extracted", archive_digest)

    # -- internals ----------------------------------------------------------

    def _extract_zip(self, archive: Path, staging: Path, keep: Callable[[str], bool] | None = None) -> tuple[int, int]:
        entries = 0
        total = 0
        with zipfile.ZipFile(archive) as handle:
            for info in handle.infolist():
                name = info.filename
                if not is_safe_member(name):
                    raise DataIntegrityError(f"unsafe archive member rejected: {name!r}")
                if keep is not None and not keep(name):
                    continue
                target = self._target(staging, name)
                if info.is_dir() or name.endswith("/"):
                    target.mkdir(parents=True, exist_ok=True)
                    continue
                mode = (info.external_attr >> 16) & 0o777
                if mode & 0o111:
                    LOGGER.warning("archive member has executable bits: %s", name)
                target.parent.mkdir(parents=True, exist_ok=True)
                with handle.open(info) as source, target.open("wb") as sink:
                    shutil.copyfileobj(source, sink, length=1024 * 1024)
                total += info.file_size
                entries += 1
        return entries, total

    def _extract_tar(self, archive: Path, staging: Path, keep: Callable[[str], bool] | None = None) -> tuple[int, int]:
        entries = 0
        total = 0
        with tarfile.open(archive, mode="r:*") as handle:
            for member in handle.getmembers():
                if not is_safe_member(member.name):
                    raise DataIntegrityError(f"unsafe archive member rejected: {member.name!r}")
                if keep is not None and not keep(member.name):
                    continue
                if member.issym() or member.islnk():
                    raise DataIntegrityError(f"archive links are not allowed: {member.name!r}")
                target = self._target(staging, member.name)
                if member.isdir():
                    target.mkdir(parents=True, exist_ok=True)
                    continue
                if not member.isfile():
                    LOGGER.warning("skipping non-regular tar member: %s", member.name)
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                source = handle.extractfile(member)
                if source is None:
                    raise DataIntegrityError(f"unreadable tar member: {member.name}")
                with source, target.open("wb") as sink:
                    shutil.copyfileobj(source, sink, length=1024 * 1024)
                total += member.size
                entries += 1
        return entries, total

    @staticmethod
    def _target(staging: Path, name: str) -> Path:
        target = (staging / name).resolve()
        if not str(target).startswith(str(staging.resolve())):
            raise DataIntegrityError(f"archive member escapes staging directory: {name!r}")
        return target

    @staticmethod
    def _measure(root: Path) -> tuple[int, int]:
        files = [p for p in root.rglob("*") if p.is_file()]
        return len(files), sum(p.stat().st_size for p in files)

    @staticmethod
    def _check_space(directory: Path, needed: int) -> None:
        free = shutil.disk_usage(directory).free
        if needed > free:
            raise DataIntegrityError(
                f"insufficient disk space to extract into {directory}: need {needed}, free {free}",
                context={"needed": needed, "free": free},
            )


__all__ = ["ExtractionReport", "SafeExtractor"]
