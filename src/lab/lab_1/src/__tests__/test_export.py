import numpy as np
import pytest
from PIL import Image

from lab_1.src import export


@pytest.fixture
def small_rgb():
    rng = np.random.default_rng(0)
    return rng.integers(0, 255, (24, 32, 3), dtype=np.uint8)


def test_discover_formats_has_png_jpg_webp():
    specs = export.discover_formats([".png", ".jpg", ".webp"])
    exts = {(spec["ext"], spec["variant"]) for spec in specs}
    assert (".png", "default") in exts
    assert (".jpg", "default") in exts
    assert (".webp", "default") in exts
    assert (".webp", "lossless") in exts


def test_png_exact_match(small_rgb, tmp_path):
    specs = [s for s in export.discover_formats([".png"]) if s["variant"] == "default"]
    rows = export.export_variants(small_rgb, tmp_path / "out", "normalized", specs)
    row = rows[0]
    assert row["status"] == "PASS"
    assert row["mae"] == 0.0
    assert row["bytes"] > 0
    assert (tmp_path / "out" / "normalized.png").exists()


def test_jpg_and_webp_pass(tmp_path):
    ramp = np.linspace(0, 255, 64, dtype=np.float32)
    smooth = np.stack(np.meshgrid(ramp, ramp), axis=-1)
    smooth = np.dstack([smooth, (smooth[:, :, 0] + smooth[:, :, 1]) / 2]).astype(np.uint8)
    specs = export.discover_formats([".jpg", ".webp"])
    rows = export.export_variants(smooth, tmp_path / "out", "normalized", specs)
    by_name = {row["filename"]: row for row in rows}
    assert by_name["normalized.jpg"]["status"] == "PASS"
    assert by_name["normalized.webp"]["status"] == "PASS"
    assert by_name["normalized_lossless.webp"]["status"] == "PASS"
    assert by_name["normalized_lossless.webp"]["mae"] == 0.0


def test_equivalent_extensions_unique_attempts(tmp_path):
    ramp = np.linspace(0, 255, 64, dtype=np.float32)
    smooth = np.stack(np.meshgrid(ramp, ramp), axis=-1)
    smooth = np.dstack([smooth, (smooth[:, :, 0] + smooth[:, :, 1]) / 2]).astype(np.uint8)
    specs = export.discover_formats([".jpg", ".jpeg", ".jpe"])
    rows = export.export_variants(smooth, tmp_path / "out", "img", specs)
    names = {row["filename"] for row in rows}
    assert len(names) == len(rows)
    assert all(row["status"] == "PASS" for row in rows)


def test_missing_writer_is_skip(small_rgb, tmp_path):
    specs = [
        {
            "format": "XX",
            "ext": ".xx",
            "variant": "default",
            "writer": None,
            "options": {},
            "mode": "RGB",
            "reason": "Thiếu bộ ghi",
        }
    ]
    rows = export.export_variants(small_rgb, tmp_path / "out", "img", specs)
    assert rows[0]["status"] == "SKIP"
    assert rows[0]["reason"] == "Thiếu bộ ghi"


def test_existing_file_not_overwritten(small_rgb, tmp_path):
    folder = tmp_path / "out"
    folder.mkdir()
    target = folder / "img.png"
    target.write_bytes(b"existing")
    specs = [s for s in export.discover_formats([".png"]) if s["variant"] == "default"]
    rows = export.export_variants(small_rgb, folder, "img", specs)
    assert rows[0]["status"] == "SKIP"
    assert target.read_bytes() == b"existing"


def test_writer_error_marks_fail_and_continues(small_rgb, tmp_path):
    specs = [
        {
            "format": "BAD",
            "ext": ".bad",
            "variant": "default",
            "writer": "opencv",
            "options": {},
            "mode": "RGB",
            "reason": None,
        },
    ] + [s for s in export.discover_formats([".png"]) if s["variant"] == "default"]
    rows = export.export_variants(small_rgb, tmp_path / "out", "img", specs)
    assert rows[0]["status"] == "FAIL"
    assert rows[1]["status"] == "PASS"


def test_verify_image_missing(tmp_path):
    record = export.verify_image(tmp_path / "nope.png")
    assert record["status"] == "FAIL"


def test_verify_image_read_back(small_rgb, tmp_path):
    path = tmp_path / "ref.png"
    Image.fromarray(small_rgb).save(path)
    record = export.verify_image(path, reference=small_rgb, mode_hint=".png")
    assert record["status"] == "PASS"
    assert record["mode"] == "RGB"


def test_no_non_raster(tmp_path):
    specs = export.discover_formats([".pdf", ".mp4"])
    assert specs == []
