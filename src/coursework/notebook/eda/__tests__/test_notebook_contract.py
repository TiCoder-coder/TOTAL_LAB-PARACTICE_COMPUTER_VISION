"""Notebook contract tests: structure, imports and read-only defaults."""

from __future__ import annotations

from pathlib import Path

import pytest

nbformat = pytest.importorskip("nbformat")

NOTEBOOK = Path(__file__).resolve().parents[1] / "notebook_coursework.ipynb"

HEAVY_CALLS = ("train(", "acquire(", "final_test(", "analyze_scene(", "execute=True")


@pytest.fixture(scope="module")
def notebook() -> nbformat.NotebookNode:
    return nbformat.read(NOTEBOOK, as_version=4)


def test_notebook_is_valid(notebook: nbformat.NotebookNode) -> None:
    nbformat.validate(notebook)


def test_notebook_has_markdown_and_code(notebook: nbformat.NotebookNode) -> None:
    kinds = {cell.cell_type for cell in notebook.cells}
    assert {"markdown", "code"} <= kinds


def test_notebook_imports_public_facade_only(notebook: nbformat.NotebookNode) -> None:
    code = "\n".join(cell.source for cell in notebook.cells if cell.cell_type == "code")
    assert "from coursework_cv.bootstrap import build_session" in code
    assert "sys.path.append" not in code
    assert "infrastructure." not in code
    assert "import torch" not in code


def test_notebook_does_not_execute_heavy_stages_by_default(notebook: nbformat.NotebookNode) -> None:
    for cell in notebook.cells:
        if cell.cell_type != "code":
            continue
        active = "\n".join(line for line in cell.source.splitlines() if not line.strip().startswith("#"))
        for call in HEAVY_CALLS:
            assert call not in active, f"default cell executes {call!r}"


def test_notebook_default_session_is_read_only(notebook: nbformat.NotebookNode) -> None:
    code = "\n".join(cell.source for cell in notebook.cells if cell.cell_type == "code")
    assert "build_session(coursework_root)" in code


def test_no_outputs_are_committed(notebook: nbformat.NotebookNode) -> None:
    for cell in notebook.cells:
        if cell.cell_type == "code":
            assert cell.get("outputs", []) == []
            assert cell.get("execution_count") is None


def test_kernel_metadata_present(notebook: nbformat.NotebookNode) -> None:
    assert notebook.metadata.kernelspec.name
    assert notebook.metadata.language_info.name == "python"
