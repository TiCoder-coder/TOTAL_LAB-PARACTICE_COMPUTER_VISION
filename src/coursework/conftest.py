import csv
import shutil
from pathlib import Path

import numpy as np
import pytest
import yaml
from PIL import Image


@pytest.fixture
def cityscapes_eda_root(tmp_path: Path) -> Path:
    source = Path(__file__).parent
    shutil.copytree(source / "src/config", tmp_path / "src/config")
    config_file = tmp_path / "src/config/eda.yaml"
    config = yaml.safe_load(config_file.read_text())
    config.update(expected_width=2, expected_height=2, example_count=2, display_width=2)
    config_file.write_text(yaml.safe_dump(config))
    raw = tmp_path / "data/bronze/cityscapes/raw"
    for index, split in enumerate(("train", "test")):
        sample_id = f"aachen_000000_{index:06d}"
        image = raw / f"leftImg8bit/train/aachen/{sample_id}_leftImg8bit.png"
        label = raw / f"gtFine/train/aachen/{sample_id}_gtFine_labelIds.png"
        image.parent.mkdir(parents=True, exist_ok=True)
        label.parent.mkdir(parents=True, exist_ok=True)
        Image.fromarray(np.full((2, 2, 3), (255, 0, 0), dtype=np.uint8)).save(image)
        Image.fromarray(np.array([[7, 23], [26, 0]], dtype=np.uint8)).save(label)
        manifest = tmp_path / f"data/bronze/cityscapes/splits/{split}/manifest.csv"
        manifest.parent.mkdir(parents=True, exist_ok=True)
        with manifest.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["sample_id", "split"])
            writer.writeheader()
            writer.writerow({"sample_id": sample_id, "split": split})
    return tmp_path
