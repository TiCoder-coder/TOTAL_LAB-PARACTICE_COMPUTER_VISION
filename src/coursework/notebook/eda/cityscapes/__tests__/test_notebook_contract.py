from pathlib import Path

import nbformat
import pytest

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = [ROOT / f"eda_cityscapes_{part}_train.ipynb" for part in ("leftimg8bit", "gtfine")]


@pytest.mark.parametrize("path", NOTEBOOKS)
def test_cityscapes_notebook_contract(path: Path) -> None:
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    header = notebook.cells[0].source
    for field in ("Created", "Last Updated", "Author", "Objective", "References"):
        assert field in header
    code = "\n".join(cell.source for cell in notebook.cells if cell.cell_type == "code")
    assert "from coursework_cv.bootstrap import build_session" in code
    assert "build_session(coursework_root)" in code
    assert "session.eda_report(run_id)" in code
    assert "infrastructure" not in code and "execute=True" not in code
    assert "sys.path" not in code
    assert 'summary["scope"] == "official_train"' in code
    for cell in notebook.cells:
        if cell.cell_type == "code":
            assert cell.outputs == [] and cell.execution_count is None


def test_exactly_two_cityscapes_notebooks() -> None:
    assert set(ROOT.glob("*.ipynb")) == set(NOTEBOOKS)
