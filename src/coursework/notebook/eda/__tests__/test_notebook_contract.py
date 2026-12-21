"""Shared structural contract for the three coursework EDA notebooks."""

from __future__ import annotations

from pathlib import Path

import nbformat
import pytest

EDA_ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = (
    EDA_ROOT / "cityscapes/eda_cityscapes_leftimg8bit_train.ipynb",
    EDA_ROOT / "cityscapes/eda_cityscapes_gtfine_train.ipynb",
    EDA_ROOT / "kitti/eda_kitti_dataset.ipynb",
)
HEAVY_CALLS = ("train(", "acquire(", "final_test(", "analyze_scene(", "execute=True")


def test_expected_eda_notebooks_exist() -> None:
    assert set(EDA_ROOT.rglob("*.ipynb")) == set(NOTEBOOKS)


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda path: path.stem)
def test_eda_notebook_contract(path: Path) -> None:
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    assert {"markdown", "code"} <= {cell.cell_type for cell in notebook.cells}
    header = notebook.cells[0].source
    assert all(field in header for field in ("Created", "Last Updated", "Author", "Objective", "References"))
    assert notebook.metadata.kernelspec.name
    assert notebook.metadata.language_info.name == "python"

    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    code = "\n".join(cell.source for cell in code_cells)
    assert "from coursework_cv.bootstrap import build_session" in code
    assert "build_session(coursework_root)" in code
    assert "session.eda_report(run_id)" in code
    assert "sys.path.append" not in code
    assert "infrastructure." not in code
    assert "import torch" not in code
    for cell in code_cells:
        active = "\n".join(line for line in cell.source.splitlines() if not line.strip().startswith("#"))
        assert all(call not in active for call in HEAVY_CALLS)
        assert cell.outputs == []
        assert cell.execution_count is None
