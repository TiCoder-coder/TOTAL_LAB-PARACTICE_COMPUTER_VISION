"""Dataset acquisition: streaming downloader with resume and integrity.

The downloader never loads an archive into memory, never overwrites a valid
archive and only finalizes a download after the HTTP status, byte count and
(optional) SHA-256 checksum have been verified. Interrupted transfers resume
through an HTTP Range request when the server advertises byte ranges.
"""

from __future__ import annotations

import http.client
import logging
import shutil
import ssl
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

from ...domain.errors import DataIntegrityError
from ..storage.integrity import sha256_file

LOGGER = logging.getLogger(__name__)

_CHUNK = 1024 * 1024
_USER_AGENT = "coursework-cv-acquisition/1.0"


def _ssl_context() -> ssl.SSLContext:
    """Return a verified SSL context using a usable CA bundle.

    Some Python builds ship without a default CA file. ``certifi`` is used when
    installed; otherwise the standard-library default paths are tried.
    """

    try:
        import certifi  # noqa: PLC0415 - optional at runtime

        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


@dataclass(frozen=True)
class DownloadSpec:
    """One archive to acquire from an official endpoint."""

    package_id: str
    url: str
    destination: Path
    expected_sha256: str | None = None


@dataclass(frozen=True)
class DownloadResult:
    """Outcome of one acquisition attempt."""

    package_id: str
    path: Path
    status: str  # downloaded | resumed | reused
    bytes: int
    sha256: str
    source_verified: bool


class _TransientHttpError(Exception):
    """Retryable HTTP failure."""


class DownloadManager:
    """Streaming, resumable HTTP downloader."""

    def __init__(
        self,
        *,
        timeout: float = 60.0,
        max_attempts: int = 5,
        backoff_base: float = 2.0,
        backoff_cap: float = 60.0,
        allow_insecure_localhost: bool = False,
    ) -> None:
        if max_attempts < 1:
            raise ValueError("max_attempts must be >= 1")
        self._timeout = timeout
        self._max_attempts = max_attempts
        self._backoff_base = backoff_base
        self._backoff_cap = backoff_cap
        self._allow_insecure_localhost = allow_insecure_localhost
        self._ssl_context = _ssl_context()

    def _validate_url(self, url: str) -> None:
        if url.startswith("https://"):
            return
        if self._allow_insecure_localhost and url.startswith(("http://127.0.0.1:", "http://localhost:")):
            return
        raise DataIntegrityError(f"refusing non-https dataset URL: {url}")

    # -- public API ---------------------------------------------------------

    def acquire(self, spec: DownloadSpec) -> DownloadResult:
        """Download, resume or reuse the archive described by ``spec``."""

        self._validate_url(spec.url)
        destination = spec.destination
        destination.parent.mkdir(parents=True, exist_ok=True)
        partial = destination.with_suffix(destination.suffix + ".part")

        if destination.exists():
            digest = sha256_file(destination)
            if spec.expected_sha256 and digest != spec.expected_sha256.lower():
                raise DataIntegrityError(
                    f"existing archive checksum mismatch: {destination.name}",
                    context={"expected": spec.expected_sha256, "actual": digest},
                )
            LOGGER.info("reusing existing archive %s", destination.name)
            return DownloadResult(spec.package_id, destination, "reused", destination.stat().st_size, digest, True)

        remote_size = self._probe(spec.url)
        if remote_size is not None:
            partial_size = partial.stat().st_size if partial.exists() else 0
            self._require_space(destination.parent, max(remote_size - partial_size, 0))

        status = "downloaded"
        attempts = 0
        while True:
            attempts += 1
            try:
                status = self._fetch(spec.url, partial)
                break
            except _TransientHttpError as exc:
                if attempts >= self._max_attempts:
                    raise DataIntegrityError(f"download failed after {attempts} attempts: {spec.url}: {exc}") from exc
                delay = min(self._backoff_cap, self._backoff_base ** attempts)
                LOGGER.warning("transient download error (attempt %d): %s; retrying in %.0fs", attempts, exc, delay)
                time.sleep(delay)

        digest = sha256_file(partial)
        if spec.expected_sha256 and digest != spec.expected_sha256.lower():
            raise DataIntegrityError(
                f"downloaded archive checksum mismatch: {partial.name}",
                context={"expected": spec.expected_sha256, "actual": digest},
            )
        size = partial.stat().st_size
        partial.replace(destination)
        LOGGER.info("finalized %s (%d bytes, sha256=%s)", destination.name, size, digest)
        return DownloadResult(spec.package_id, destination, status, size, digest, True)

    # -- internals ----------------------------------------------------------

    def _request(self, url: str, *, headers: dict[str, str] | None = None) -> urllib.request.Request:
        merged = {"User-Agent": _USER_AGENT}
        merged.update(headers or {})
        return urllib.request.Request(url, headers=merged)

    def _probe(self, url: str) -> int | None:
        """Return the advertised content length, or ``None`` when unknown."""

        try:
            with urllib.request.urlopen(
                self._request(url, headers={"Range": "bytes=0-0"}), timeout=self._timeout, context=self._ssl_context
            ) as response:
                length = response.headers.get("Content-Length")
                return int(length) if length and length.isdigit() else None
        except (urllib.error.URLError, http.client.HTTPException, OSError) as exc:
            LOGGER.warning("could not probe %s: %s", url, exc)
            return None

    def _fetch(self, url: str, partial: Path) -> str:
        """Download into ``partial``; return ``downloaded`` or ``resumed``."""

        offset = partial.stat().st_size if partial.exists() else 0
        headers = {"Range": f"bytes={offset}-"} if offset else {}
        request = self._request(url, headers=headers)
        try:
            response = urllib.request.urlopen(request, timeout=self._timeout, context=self._ssl_context)
        except urllib.error.HTTPError as exc:
            if exc.code == 416 and offset:
                return "resumed"  # already complete
            if exc.code in {408, 425, 429, 500, 502, 503, 504}:
                raise _TransientHttpError(f"HTTP {exc.code}") from exc
            raise DataIntegrityError(f"HTTP {exc.code} for {url}") from exc
        except (urllib.error.URLError, http.client.HTTPException, OSError) as exc:
            raise _TransientHttpError(str(exc)) from exc

        with response:
            status = getattr(response, "status", 200)
            if status not in {200, 206}:
                raise DataIntegrityError(f"unexpected HTTP status {status} for {url}")
            mode = "ab" if offset and status == 206 else "wb"
            resumed = mode == "ab"
            if offset and status == 200:
                LOGGER.info("server ignored Range; restarting %s", partial.name)
            expected = response.headers.get("Content-Length")
            expected_bytes = int(expected) if expected and expected.isdigit() else None
            written = 0
            with partial.open(mode) as handle:
                while True:
                    chunk = response.read(_CHUNK)
                    if not chunk:
                        break
                    handle.write(chunk)
                    written += len(chunk)
                    if written % (_CHUNK * 64) == 0:
                        LOGGER.info("downloaded %d MiB of %s", written // _CHUNK, url)
            if expected_bytes is not None and written != expected_bytes:
                raise _TransientHttpError(f"short read: {written} of {expected_bytes} bytes")
        return "resumed" if resumed else "downloaded"

    @staticmethod
    def _require_space(directory: Path, needed: int) -> None:
        free = shutil.disk_usage(directory).free
        if needed > free:
            raise DataIntegrityError(
                f"insufficient disk space in {directory}: need {needed} bytes, free {free} bytes",
                context={"needed": needed, "free": free},
            )


__all__ = ["DownloadManager", "DownloadResult", "DownloadSpec"]
