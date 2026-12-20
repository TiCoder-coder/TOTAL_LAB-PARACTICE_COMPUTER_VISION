"""WP02 tests: acquisition, extraction, auditing, splitting and protection.

All dataset fixtures are synthetic and built in temporary directories; no
real dataset is downloaded and the protected test partition is never used as
a fixture for later stages.
"""

from __future__ import annotations

import io
import struct
import threading
import zipfile
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

from coursework_cv.application.protection import ensure_final_test_access, ensure_train_only
from coursework_cv.domain.errors import DataIntegrityError, LeakageError
from coursework_cv.infrastructure.datasets.acquisition import DownloadManager, DownloadSpec
from coursework_cv.infrastructure.datasets.cityscapes import scan_pairs as scan_cityscapes
from coursework_cv.infrastructure.datasets.common import read_csv
from coursework_cv.infrastructure.datasets.extraction import SafeExtractor
from coursework_cv.infrastructure.datasets.kitti import scan_pairs as scan_kitti
from coursework_cv.infrastructure.datasets.quality import AuditRecord, audit_records
from coursework_cv.infrastructure.datasets.splitter import TEST, TRAIN, generate_split, verify_split


# -- fixtures ---------------------------------------------------------------

def _png(width: int, height: int, payload: bytes = b"") -> bytes:
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)

    def chunk(kind: bytes, body: bytes) -> bytes:
        import zlib

        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body) & 0xFFFFFFFF)

    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", payload or b"\x00") + chunk(b"IEND", b"")


def _cityscapes_tree(root: Path, cities: list[str], frames_per_city: int = 3) -> Path:
    for city in cities:
        for split in ("train", "val"):
            image_dir = root / "leftImg8bit" / split / city
            label_dir = root / "gtFine" / split / city
            image_dir.mkdir(parents=True, exist_ok=True)
            label_dir.mkdir(parents=True, exist_ok=True)
            for frame in range(frames_per_city):
                stem = f"{city}_{split}000000_{frame:06d}"
                (image_dir / f"{stem}_leftImg8bit.png").write_bytes(_png(2048, 1024, f"{city}{split}{frame}".encode()))
                (label_dir / f"{stem}_gtFine_labelIds.png").write_bytes(_png(2048, 1024, f"l{city}{split}{frame}".encode()))
    return root


def _kitti_tree(root: Path, drives: dict[str, int]) -> Path:
    raw = root / "raw"
    depth = raw / "data_depth_annotated"
    for drive, frames in drives.items():
        date, drive_id = drive.split("_drive_")
        drive_dir = f"{date}_drive_{drive_id}_sync"
        (raw / date / drive_dir / "image_02" / "data").mkdir(parents=True, exist_ok=True)
        (raw / date / "calib_cam_to_cam.txt").write_text("P_rect_02: 1\n", encoding="utf-8")
        depth_dir = depth / "train" / drive_dir / "proj_depth" / "groundtruth" / "image_02"
        depth_dir.mkdir(parents=True, exist_ok=True)
        for frame in range(frames):
            name = f"{frame:010d}.png"
            (raw / date / drive_dir / "image_02" / "data" / name).write_bytes(_png(1242, 375, f"{drive}{frame}".encode()))
            (depth_dir / name).write_bytes(_png(1242, 375, f"d{drive}{frame}".encode()))
    return raw


@pytest.fixture()
def cwd(tmp_path: Path) -> Path:
    return tmp_path


# -- T01/T02: registry & configuration ---------------------------------------

def test_t01_official_sources_are_https() -> None:
    import yaml

    config = Path(__file__).resolve().parents[1] / "config" / "datasets.yaml"
    payload = yaml.safe_load(config.read_text(encoding="utf-8"))
    for dataset in payload["datasets"].values():
        for package in dataset["packages"]:
            url = package.get("url")
            if url is not None:
                assert url.startswith("https://"), package["package_id"]
        assert dataset["source"].startswith("https://")


def test_t02_split_configuration_is_80_20() -> None:
    import yaml

    config = Path(__file__).resolve().parents[1] / "config" / "split.yaml"
    payload = yaml.safe_load(config.read_text(encoding="utf-8"))
    assert payload["train_ratio"] == 0.8
    assert payload["test_ratio"] == 0.2
    assert payload["group_strategy"]["cityscapes"] == "city"
    assert payload["group_strategy"]["kitti"] == "drive"
    assert payload["final_test_protected"] is True


# -- T03-T08: download & extraction ------------------------------------------

class _Server:
    """Local HTTP server supporting Range requests for download tests."""

    def __init__(self, payload: bytes, *, ranges: bool = True, fail_times: int = 0) -> None:
        self.payload = payload
        self.ranges = ranges
        self.fail_times = fail_times
        self.requests = 0
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):  # noqa: D401, ANN002
                pass

            def do_GET(self):  # noqa: N802
                outer.requests += 1
                if outer.fail_times and outer.requests <= outer.fail_times:
                    self.send_response(503)
                    self.end_headers()
                    return
                range_header = self.headers.get("Range")
                body = outer.payload
                start = 0
                if range_header and outer.ranges:
                    start = int(range_header.split("=")[1].split("-")[0])
                    self.send_response(206)
                else:
                    self.send_response(200)
                chunk = body[start:]
                self.send_header("Content-Length", str(len(chunk)))
                if outer.ranges:
                    self.send_header("Accept-Ranges", "bytes")
                self.end_headers()
                self.wfile.write(chunk)

        self._server = HTTPServer(("127.0.0.1", 0), Handler)
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self._server.server_port}/data.zip"

    def __enter__(self) -> "_Server":
        self._thread.start()
        return self

    def __exit__(self, *exc) -> None:
        self._server.shutdown()
        self._server.server_close()


def _fast_manager() -> DownloadManager:
    return DownloadManager(max_attempts=3, backoff_base=1.0, timeout=5.0, allow_insecure_localhost=True)


def test_t03_existing_valid_download_is_reused(tmp_path: Path) -> None:
    payload = b"archive-bytes" * 100
    destination = tmp_path / "archive.zip"
    destination.write_bytes(payload)
    from coursework_cv.infrastructure.storage.integrity import sha256_file

    spec = DownloadSpec("pkg", "https://example.invalid/archive.zip", destination, sha256_file(destination))
    result = _fast_manager().acquire(spec)
    assert result.status == "reused"
    assert result.sha256 == sha256_file(destination)


def test_t04_interrupted_download_resumes(tmp_path: Path) -> None:
    payload = b"0123456789" * 1000
    with _Server(payload) as server:
        partial = tmp_path / "archive.zip.part"
        partial.write_bytes(payload[:2000])
        result = _fast_manager().acquire(DownloadSpec("pkg", server.url, tmp_path / "archive.zip"))
    assert result.status == "resumed"
    assert (tmp_path / "archive.zip").read_bytes() == payload


def test_t05_http_error_is_retried_then_reported(tmp_path: Path) -> None:
    with _Server(b"payload", fail_times=10) as server:
        with pytest.raises(DataIntegrityError, match="after 3 attempts"):
            _fast_manager().acquire(DownloadSpec("pkg", server.url, tmp_path / "archive.zip"))
    assert not (tmp_path / "archive.zip").exists()


def test_t05b_non_https_url_is_rejected(tmp_path: Path) -> None:
    with pytest.raises(DataIntegrityError, match="non-https"):
        _fast_manager().acquire(DownloadSpec("pkg", "http://example.com/data.zip", tmp_path / "a.zip"))


def test_t06_checksum_is_verified(tmp_path: Path) -> None:
    payload = b"payload"
    with _Server(payload) as server:
        with pytest.raises(DataIntegrityError, match="checksum"):
            _fast_manager().acquire(DownloadSpec("pkg", server.url, tmp_path / "a.zip", expected_sha256="0" * 64))
    assert not (tmp_path / "a.zip").exists()


def test_t07_corrupted_archive_is_rejected(tmp_path: Path) -> None:
    archive = tmp_path / "bad.zip"
    archive.write_bytes(b"not a zip")
    with pytest.raises(DataIntegrityError):
        SafeExtractor().extract(archive, tmp_path / "out")


def test_t08_path_traversal_is_rejected(tmp_path: Path) -> None:
    archive = tmp_path / "evil.zip"
    with zipfile.ZipFile(archive, "w") as handle:
        handle.writestr("ok.txt", "fine")
        handle.writestr("../escape.txt", "bad")
    with pytest.raises(DataIntegrityError, match="unsafe"):
        SafeExtractor().extract(archive, tmp_path / "out")
    assert not (tmp_path / "escape.txt").exists()
    assert not (tmp_path / "out").exists()


def test_t09_extraction_is_idempotent(tmp_path: Path) -> None:
    archive = tmp_path / "good.zip"
    with zipfile.ZipFile(archive, "w") as handle:
        handle.writestr("nested/file.txt", "content")
    destination = tmp_path / "out"
    first = SafeExtractor().extract(archive, destination)
    second = SafeExtractor().extract(archive, destination)
    assert first.status == "extracted"
    assert second.status == "reused"
    assert (destination / "nested" / "file.txt").read_text(encoding="utf-8") == "content"


# -- T10-T14: auditing -------------------------------------------------------

def test_t10_cityscapes_pairing(cwd: Path) -> None:
    raw = _cityscapes_tree(cwd / "data" / "bronze" / "cityscapes" / "raw", ["aachen", "bochum"])
    pairs = scan_cityscapes(raw, cwd)
    assert len(pairs) == 12
    assert all(not p.issues for p in pairs)
    assert {p.city for p in pairs} == {"aachen", "bochum"}


def test_t11_kitti_pairing(cwd: Path) -> None:
    raw = _kitti_tree(cwd / "data" / "bronze" / "kitti", {"2011_09_26_drive_0001": 4, "2011_09_26_drive_0002": 2})
    pairs = scan_kitti(raw, raw / "data_depth_annotated", cwd)
    assert len(pairs) == 6
    assert all(not p.issues for p in pairs)
    assert all(p.calibration_relpath for p in pairs)
    assert {p.group_id for p in pairs} == {"2011_09_26_drive_0001", "2011_09_26_drive_0002"}


def test_t12_missing_pair_detection(cwd: Path) -> None:
    raw = _cityscapes_tree(cwd / "data" / "bronze" / "cityscapes" / "raw", ["aachen"], frames_per_city=2)
    label = sorted((raw / "gtFine" / "train" / "aachen").glob("*_gtFine_labelIds.png"))[0]
    label.unlink()
    pairs = scan_cityscapes(raw, cwd)
    missing = [p for p in pairs if "missing_annotation" in p.issues]
    assert len(missing) == 1


def test_t13_duplicate_sample_ids(cwd: Path) -> None:
    raw = _cityscapes_tree(cwd / "data" / "bronze" / "cityscapes" / "raw", ["aachen"], frames_per_city=1)
    pairs = scan_cityscapes(raw, cwd)
    record = AuditRecord(pairs[0].sample_id, pairs[0].city, pairs[0].official_split, pairs[0].image_relpath, pairs[0].annotation_relpath)
    report = audit_records("cityscapes", [record, record], cwd)
    assert report.duplicate_ids == [record.sample_id]
    assert report.eligible == []


def test_t14_exact_duplicate_is_clustered(cwd: Path) -> None:
    root = cwd / "data" / "bronze" / "cityscapes" / "raw"
    raw = _cityscapes_tree(root, ["aachen", "bochum"], frames_per_city=1)
    images = sorted((raw / "leftImg8bit" / "train").rglob("*_leftImg8bit.png"))
    images[1].write_bytes(images[0].read_bytes())  # identical content
    pairs = scan_cityscapes(raw, cwd)
    records = [
        AuditRecord(p.sample_id, p.city, p.official_split, p.image_relpath, p.annotation_relpath)
        for p in pairs
    ]
    report = audit_records("cityscapes", records, cwd)
    assert len(report.duplicate_clusters) == 1
    assert len(report.duplicate_clusters[0]) == 2


# -- T15-T18: splitting -------------------------------------------------------

def _records(groups: dict[str, int]) -> list[AuditRecord]:
    records = []
    for group, count in groups.items():
        for index in range(count):
            records.append(AuditRecord(f"{group}_{index}", group, "train", f"img/{group}/{index}.png", None))
    return records


def test_t15_splitting_is_deterministic() -> None:
    records = _records({f"city{a}": 5 for a in range(10)})
    first = generate_split("cityscapes", records, seed=42, split_version="v1")
    second = generate_split("cityscapes", records, seed=42, split_version="v1")
    assert first.assignments == second.assignments
    assert first.groups == second.groups


def test_t16_train_test_samples_are_disjoint() -> None:
    plan = generate_split("cityscapes", _records({f"city{a}": 4 for a in range(12)}), seed=42, split_version="v1")
    assert not set(plan.train_samples()) & set(plan.test_samples())
    assert set(plan.train_samples()) | set(plan.test_samples()) == set(plan.assignments)


def test_t17_groups_are_disjoint() -> None:
    plan = generate_split("kitti", _records({f"drive{a}": 6 for a in range(10)}), seed=42, split_version="v1")
    train_groups = {g for g, p in plan.groups.items() if p == TRAIN}
    test_groups = {g for g, p in plan.groups.items() if p == TEST}
    assert train_groups and test_groups
    assert not train_groups & test_groups


def test_t18_ratio_deviation_is_reported() -> None:
    plan = generate_split("cityscapes", _records({f"city{a}": 5 for a in range(10)}), seed=42, split_version="v1")
    report = plan.report(0.2)
    assert report["target_test_ratio"] == 0.2
    assert 0.0 <= report["ratio_deviation"] <= 0.2
    assert report["train_groups"] + report["test_groups"] == 10
    assert report["group_overlap"] == 0


def test_duplicate_cluster_is_never_split() -> None:
    records = _records({f"city{a}": 3 for a in range(8)})
    cluster = [records[0].sample_id, records[3].sample_id]  # city0 + city1
    plan = generate_split("cityscapes", records, seed=42, split_version="v1", duplicate_clusters=[cluster])
    assert plan.assignments[cluster[0]] == plan.assignments[cluster[1]]


def test_verify_split_detects_complete_coverage() -> None:
    records = _records({f"g{a}": 3 for a in range(6)})
    plan = generate_split("cityscapes", records, seed=42, split_version="v1")
    result = verify_split(plan, {r.sample_id for r in records})
    assert result["passed"] is True


# -- T19-T25: manifests, protection, idempotency ------------------------------

def test_t19_manifest_schema_validation(tmp_path: Path) -> None:
    import jsonschema

    from coursework_cv.infrastructure.datasets.common import write_csv
    from coursework_cv.infrastructure.datasets.pipeline import KITTI_MANIFEST_FIELDS

    path = write_csv(tmp_path / "manifest.csv", KITTI_MANIFEST_FIELDS, [{"sample_id": "s1", "split": "train"}])
    rows = read_csv(path)
    assert set(rows[0]) == set(KITTI_MANIFEST_FIELDS)
    schema = {
        "type": "object",
        "required": ["sample_id", "split"],
        "properties": {"split": {"enum": ["train", "test"]}},
    }
    jsonschema.validate({"sample_id": rows[0]["sample_id"], "split": rows[0]["split"]}, schema)


def test_t20_split_freeze_hash_is_stable() -> None:
    from coursework_cv.infrastructure.storage.integrity import sha256_json

    records = _records({f"g{a}": 2 for a in range(6)})
    first = generate_split("kitti", records, seed=42, split_version="v1")
    second = generate_split("kitti", list(reversed(records)), seed=42, split_version="v1")
    assert sha256_json(first.assignments) == sha256_json(second.assignments)


def test_t21_test_set_access_is_protected() -> None:
    with pytest.raises(LeakageError):
        ensure_final_test_access(None, model_locked=True)
    with pytest.raises(LeakageError):
        ensure_final_test_access("AP-01", model_locked=False)
    ensure_final_test_access("AP-01", model_locked=True)


def test_t22_future_stages_accept_train_only() -> None:
    for stage in ("eda", "silver", "gold", "train"):
        ensure_train_only(stage, [{"sample_id": "s1", "split": "train"}])
        with pytest.raises(LeakageError):
            ensure_train_only(stage, [{"sample_id": "s2", "split": "test"}])


def test_t23_no_test_artifacts_in_silver_or_gold() -> None:
    root = Path(__file__).resolve().parents[2]
    for layer in ("silver", "gold"):
        for dataset in ("cityscapes", "kitti"):
            assert not (root / "data" / layer / dataset / "test").exists()


def test_t24_rerun_extraction_is_idempotent(tmp_path: Path) -> None:
    archive = tmp_path / "a.zip"
    with zipfile.ZipFile(archive, "w") as handle:
        handle.writestr("x.txt", "1")
    extractor = SafeExtractor()
    extractor.extract(archive, tmp_path / "out")
    assert extractor.extract(archive, tmp_path / "out").status == "reused"


def test_t25_no_modification_outside_coursework_scope() -> None:
    coursework = Path(__file__).resolve().parents[2]
    repository = coursework.parents[1]
    assert (coursework / "src" / "coursework_cv").is_dir()
    assert not (coursework / "data" / "sliver").exists()
    assert (repository / "src" / "coursework").resolve() == coursework.resolve()
