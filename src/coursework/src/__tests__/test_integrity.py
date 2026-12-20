"""Path resolver, integrity and artifact-store tests."""

from __future__ import annotations

import io
import tarfile
import zipfile
from pathlib import Path

import pytest

from coursework_cv.domain.contracts import ArtifactRef
from coursework_cv.domain.errors import ConfigError, DataIntegrityError, PathEscapeError, StageError
from coursework_cv.infrastructure.storage import PathResolver, sha256_file, validate_archive, verify_hash
from coursework_cv.infrastructure.storage.artifact_store import FileSystemArtifactStore


@pytest.fixture()
def root(tmp_path: Path) -> Path:
    (tmp_path / "data" / "bronze").mkdir(parents=True)
    (tmp_path / "artifacts" / "data_reports").mkdir(parents=True)
    return tmp_path


def test_relative_path_resolves_under_root(root: Path) -> None:
    resolver = PathResolver(root)
    assert resolver.resolve("data/bronze") == (root / "data" / "bronze").resolve()


def test_path_with_spaces_and_ampersand(root: Path) -> None:
    target = root / "data" / "a & b c" / "file.txt"
    target.parent.mkdir(parents=True)
    target.write_text("x", encoding="utf-8")
    resolver = PathResolver(root)
    assert resolver.resolve("data/a & b c/file.txt", must_exist=True) == target.resolve()


def test_absolute_path_is_rejected(root: Path) -> None:
    with pytest.raises(ConfigError):
        PathResolver(root).resolve("/etc/passwd")


def test_traversal_is_rejected(root: Path) -> None:
    with pytest.raises(PathEscapeError):
        PathResolver(root).resolve("../../etc")


@pytest.mark.skipif(not Path("/tmp").exists(), reason="needs POSIX tmp")
def test_symlink_escape_is_rejected(root: Path) -> None:
    outside = root.parent / "outside_target"
    outside.mkdir(exist_ok=True)
    link = root / "escape"
    link.symlink_to(outside, target_is_directory=True)
    with pytest.raises(PathEscapeError):
        PathResolver(root).resolve("escape")


def test_missing_required_path_is_rejected(root: Path) -> None:
    with pytest.raises(ConfigError, match="does not exist"):
        PathResolver(root).resolve("data/gold", must_exist=True)


def test_data_and_artifact_layers_are_constrained(root: Path) -> None:
    resolver = PathResolver(root)
    assert resolver.data_path("bronze", "cityscapes") == (root / "data" / "bronze" / "cityscapes").resolve()
    with pytest.raises(ConfigError):
        resolver.data_path("sliver")
    with pytest.raises(ConfigError):
        resolver.artifact_path("models")


def test_sha256_and_verify(root: Path) -> None:
    file = root / "payload.bin"
    file.write_bytes(b"coursework")
    digest = sha256_file(file)
    assert len(digest) == 64
    assert verify_hash(file, digest.upper())
    assert not verify_hash(file, "0" * 64)


def test_archive_validation_rejects_traversal(tmp_path: Path) -> None:
    archive = tmp_path / "evil.zip"
    with zipfile.ZipFile(archive, "w") as handle:
        handle.writestr("ok/file.txt", "fine")
        handle.writestr("../escape.txt", "bad")
    with pytest.raises(DataIntegrityError, match="unsafe"):
        validate_archive(archive)


def test_archive_validation_accepts_safe_archive(tmp_path: Path) -> None:
    archive = tmp_path / "good.tar.gz"
    payload = b"hello"
    with tarfile.open(archive, "w:gz") as handle:
        info = tarfile.TarInfo("nested/file.txt")
        info.size = len(payload)
        handle.addfile(info, io.BytesIO(payload))
    report = validate_archive(archive)
    assert report["safe"] is True
    assert report["entries"] == 1


def _ref(relative: str, digest: str, artifact_id: str = "report_v001") -> ArtifactRef:
    return ArtifactRef(
        kind="report",
        artifact_id=artifact_id,
        schema_version="1.0.0",
        relative_path=relative,
        sha256=digest,
    )


def test_artifact_store_reads_verified_manifest(root: Path) -> None:
    manifest = root / "artifacts" / "data_reports" / "manifest.json"
    manifest.write_text('{"ok": true}', encoding="utf-8")
    store = FileSystemArtifactStore(PathResolver(root))
    assert store.read_manifest(_ref("artifacts/data_reports/manifest.json", sha256_file(manifest))) == {"ok": True}


def test_artifact_store_rejects_hash_mismatch(root: Path) -> None:
    manifest = root / "artifacts" / "data_reports" / "manifest.json"
    manifest.write_text('{"ok": true}', encoding="utf-8")
    store = FileSystemArtifactStore(PathResolver(root))
    with pytest.raises(DataIntegrityError):
        store.read_manifest(_ref("artifacts/data_reports/manifest.json", "0" * 64))


def test_artifact_store_commit_refuses_overwrite(root: Path) -> None:
    store = FileSystemArtifactStore(PathResolver(root))
    destination = root / "artifacts" / "data_reports" / "stage_v001"
    destination.mkdir()
    with pytest.raises(StageError, match="refusing to overwrite"):
        store.commit_stage(_ref("artifacts/data_reports/stage_v001", "0" * 64), [])


def test_artifact_store_commit_is_atomic(root: Path) -> None:
    source = root / "payload.json"
    source.write_text("{}", encoding="utf-8")
    store = FileSystemArtifactStore(PathResolver(root))
    ref = _ref("artifacts/data_reports/stage_v002", "0" * 64)
    store.commit_stage(ref, [source])
    committed = root / "artifacts" / "data_reports" / "stage_v002"
    assert committed.is_dir()
    assert any(committed.iterdir())
    assert not list((root / "artifacts" / "data_reports").glob(".staging-*"))


def test_run_reservation_is_unique(root: Path) -> None:
    store = FileSystemArtifactStore(PathResolver(root))
    run_dir = store.reserve_run("run_001")
    assert (run_dir / "run.lock").is_file()
    with pytest.raises(StageError, match="already reserved"):
        store.reserve_run("run_001")
