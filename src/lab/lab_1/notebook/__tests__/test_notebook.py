import ast
import io
import tokenize

import nbformat
import pytest

from lab_1.config import paths

NOTEBOOK = paths.NOTEBOOK_FILE


@pytest.fixture(scope="module")
def node():
    assert NOTEBOOK.exists(), f"Thiếu notebook tại {NOTEBOOK}"
    nb = nbformat.read(NOTEBOOK, as_version=4)
    nbformat.validate(nb)
    return nb


def _code_cells(node):
    return [cell for cell in node.cells if cell.cell_type == "code"]


def test_notebook_valid(node):
    assert node.nbformat == 4


def test_cell_counts(node):
    markdown = [cell for cell in node.cells if cell.cell_type == "markdown"]
    code = _code_cells(node)
    assert len(markdown) >= 9
    assert len(code) >= 18


def test_markdown_covers_five_topics(node):
    text = "\n".join(cell.source for cell in node.cells if cell.cell_type == "markdown").lower()
    for keyword in ("grayscale", "hsv", "cielab", "cắt", "kích thước", "vẽ", "văn bản"):
        assert keyword in text


def test_code_syntax_valid(node):
    for cell in _code_cells(node):
        ast.parse(cell.source)


def test_no_comments_in_code(node):
    for cell in _code_cells(node):
        tokens = tokenize.generate_tokens(io.StringIO(cell.source).readline)
        for tok in tokens:
            assert tok.type != tokenize.COMMENT, f"Chú thích trong cell: {tok.string}"


def test_imports_via_package(node):
    text = "\n".join(cell.source for cell in _code_cells(node))
    assert "from lab_1" in text
    assert "import *" not in text
    assert "from src import" not in text


def test_direct_reading_present(node):
    text = "\n".join(cell.source for cell in _code_cells(node))
    assert "Image.open" in text
    assert "cv2.imread" in text
    assert "cv2.cvtColor" in text


def test_html_tables_used(node):
    text = "\n".join(cell.source for cell in _code_cells(node))
    assert "tables.render_table" in text
    assert "display(HTML(" in text


def test_no_hardcoded_execution_state(node):
    for cell in _code_cells(node):
        assert "execution_count" not in cell.source
        assert "In [" not in cell.source
