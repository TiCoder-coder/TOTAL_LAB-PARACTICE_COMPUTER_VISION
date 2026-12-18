import os
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[1]
ROOT = LAB_DIR.parents[2]
INPUT_FILE = ROOT / ".data" / "lab" / "lab1" / "computer_vision_image.png"
NOTEBOOK_FILE = LAB_DIR / "notebook" / "notebook_lab1.ipynb"
OUTPUT_ROOT = Path(os.environ.get("LAB1_OUTPUT_ROOT", LAB_DIR / "output")).expanduser().resolve()
