"""Integrity helpers: streaming hashes and archive path safety.

Archive *validation* (member inspection) is implemented here; actual
extraction belongs to the acquisition adapter in WP02 and is not implemented.
"""

from __future__ import annotations

import hashlib
import json
import tarfile
import zipfile
from pathlib import Path, PurePosixPath

from ...domain.errors import DataIntegrityError

_CHUNK = 1024 * 1024


def sha256_file(path: Path) -> str:
    """Return the lowercase hex SHA-256 of a file, streamed in chunks."""

    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(_CHUNK), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_bytes(payload: bytes) -> str:
    """Return the lowercase hex SHA-256 of an in-memory payload."""

    return hashlib.sha256(payload).hexdigest()


def sha256_json(payload: object) -> str:
    """Return a stable SHA-256 digest for a JSON-serializable object."""

    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str).encode("utf-8")
    return sha256_bytes(encoded)


def verify_hash(path: Path, expected: str) -> bool:
    """Return whether a file matches an expected SHA-256 digest."""

    return sha256_file(path) == expected.lower()


def is_safe_member(name: str) -> bool:
    """Reject absolute, parent-traversal and drive-qualified archive members."""

    if not name or name.startswith(("/", "\\")):
        return False
    if ":" in name.split("/", 1)[0] and len(name.split("/", 1)[0]) == 2:
        return False
    parts = PurePosixPath(name.replace("\\", "/")).parts
    return ".." not in parts


def _list_zip(path: Path) -> list[str]:
    with zipfile.ZipFile(path) as archive:
        return [info.filename for info in archive.infolist()]


def _list_tar(path: Path) -> list[str]:
    with tarfile.open(path, mode="r:*") as archive:
        return [member.name for member in archive.getmembers()]


def list_archive_members(path: Path) -> list[str]:
    """List archive member names without extracting anything."""

    if zipfile.is_zipfile(path):
        return _list_zip(path)
    if tarfile.is_tarfile(path):
        return _list_tar(path)
    raise DataIntegrityError(f"unsupported archive format: {path.name}")


def validate_archive(path: Path, *, max_entries: int = 100_000) -> dict[str, object]:
    """Inspect an archive for unsafe members without extracting it.

    Returns a report with member count and rejected names. Raises when the
    archive is unreadable or exceeds the entry limit.
    """

    members = list_archive_members(path)
    if len(members) > max_entries:
        raise DataIntegrityError(f"archive has too many entries: {len(members)}")
    unsafe = [name for name in members if not is_safe_member(name)]
    report: dict[str, object] = {
        "archive": path.name,
        "sha256": sha256_file(path),
        "entries": len(members),
        "unsafe_entries": unsafe,
        "safe": not unsafe,
    }
    if unsafe:
        raise DataIntegrityError(
            f"archive contains unsafe members: {unsafe[:5]}",
            context={"archive": path.name, "report": report},
        )
    return report


__all__ = [
    "is_safe_member",
    "list_archive_members",
    "sha256_bytes",
    "sha256_file",
    "sha256_json",
    "validate_archive",
    "verify_hash",
]
