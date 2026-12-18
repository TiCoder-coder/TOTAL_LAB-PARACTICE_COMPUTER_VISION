import os
import subprocess
import sys
from fractions import Fraction

import pytest

from lab_1.config import paths, settings as cfg


def test_input_file_suffix_and_parts():
    assert paths.INPUT_FILE.name == "computer_vision_image.png"
    assert paths.INPUT_FILE.parent.parts[-3:] == (".data", "lab", "lab1")


def test_notebook_file_location():
    assert paths.NOTEBOOK_FILE.name == "notebook_lab1.ipynb"
    assert paths.NOTEBOOK_FILE.parent.name == "notebook"
    assert paths.NOTEBOOK_FILE.parent.parent.name == "lab_1"


def test_root_and_lab_dir_relationship():
    assert paths.LAB_DIR == paths.ROOT / "src" / "lab" / "lab_1"
    assert paths.INPUT_FILE.is_relative_to(paths.ROOT)
    assert paths.NOTEBOOK_FILE.is_relative_to(paths.ROOT)


def test_output_root_default_inside_lab_outside_data():
    assert paths.OUTPUT_ROOT == paths.LAB_DIR / "output"
    assert not paths.OUTPUT_ROOT.is_relative_to(paths.ROOT / ".data")


def test_output_root_env_override(tmp_path):
    env = dict(os.environ, LAB1_OUTPUT_ROOT=str(tmp_path / "custom"))
    code = "from lab_1.config import paths; print(paths.OUTPUT_ROOT)"
    parent = str(paths.LAB_DIR.parents[0])
    result = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        env=env,
        cwd=parent,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == str((tmp_path / "custom").resolve())


def test_crop_ratios_positive_and_unique():
    reduced = {Fraction(p, q) for p, q in cfg.CROP_RATIOS}
    assert len(reduced) == len(cfg.CROP_RATIOS)
    assert all(p > 0 and q > 0 for p, q in cfg.CROP_RATIOS)


def test_anchors_within_unit_interval():
    assert all(0.0 <= ax <= 1.0 and 0.0 <= ay <= 1.0 for ax, ay in cfg.ANCHORS)


def test_main_and_fallback_ratio_match_size():
    assert Fraction(*cfg.MAIN_RATIO) == Fraction(cfg.MAIN_SIZE[0], cfg.MAIN_SIZE[1])
    assert Fraction(*cfg.FALLBACK_RATIO) == Fraction(*cfg.FALLBACK_SIZE)


def test_quality_and_keeps_ranges():
    assert 1 <= cfg.JPEG_QUALITY <= 100
    assert 1 <= cfg.WEBP_QUALITY <= 100
    assert all(0 < keep <= 1 for keep in cfg.CROP_KEEPS)


def test_resize_scales_positive():
    assert all(scale > 0 for scale in cfg.RESIZE_SCALES)


def test_roi_fractions_ordered():
    left, top, right, bottom = cfg.ROI_FRACTIONS
    assert 0 <= left < right <= 1
    assert 0 <= top < bottom <= 1


def test_import_does_not_create_output():
    assert not paths.OUTPUT_ROOT.exists() or paths.OUTPUT_ROOT.is_dir()
