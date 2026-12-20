"""Notebook smoke test on an in-memory copy via nbclient.

The cell that references the local absolute coursework root is rewritten to the
actual root of this checkout, and the notebook is executed without network
access or heavy stages. The original notebook file is never modified.
"""

from __future__ import annotations

from pathlib import Path

import pytest

nbformat = pytest.importorskip("nbformat")
nbclient = pytest.importorskip("nbclient")

NOTEBOOK = Path(__file__).resolve().parents[1] / "notebook_coursework.ipynb"
COURSEWORK_ROOT = Path(__file__).resolve().parents[2]


def test_notebook_read_only_smoke(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import os

    src_dir = COURSEWORK_ROOT / "src"
    monkeypatch.setenv("PYTHONPATH", os.pathsep.join(filter(None, [str(src_dir), os.environ.get("PYTHONPATH")])))
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    for cell in notebook.cells:
        if cell.cell_type == "code" and "coursework_root = Path(" in cell.source:
            lines = cell.source.splitlines()
            cell.source = "\n".join(
                f'coursework_root = Path({str(COURSEWORK_ROOT)!r})' if line.startswith("coursework_root = Path(") else line
                for line in lines
            )
    notebook.metadata.kernelspec.name = "python3"

    client = nbclient.NotebookClient(
        notebook,
        kernel_name="python3",
        timeout=180,
        resources={"metadata": {"path": str(tmp_path)}},
    )
    executed = client.execute()
    code_cells = [cell for cell in executed.cells if cell.cell_type == "code"]
    assert code_cells
    for cell in code_cells:
        errors = [output for output in cell.outputs if output.output_type == "error"]
        assert not errors, f"notebook cell failed: {errors}"
