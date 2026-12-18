import hashlib
import os

import nbformat
import pytest
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

from lab_1.config import paths


def _sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _kernel_available():
    try:
        from jupyter_client.kernelspec import KernelSpecManager

        return "cv-lab1" in KernelSpecManager().find_kernel_specs()
    except Exception:
        return False


@pytest.mark.skipif(not paths.INPUT_FILE.exists(), reason="Thiếu ảnh nguồn")
@pytest.mark.skipif(not _kernel_available(), reason="Thiếu kernel cv-lab1")
def test_run_notebook_clean_kernel(tmp_path, monkeypatch):
    monkeypatch.setenv("LAB1_OUTPUT_ROOT", str(tmp_path / "outputs"))
    before = _sha(paths.INPUT_FILE)

    node = nbformat.read(paths.NOTEBOOK_FILE, as_version=4)
    for cell in node.cells:
        if cell.cell_type == "code":
            cell.outputs = []
            cell.execution_count = None

    client = NotebookClient(
        node,
        kernel_name="cv-lab1",
        timeout=600,
        allow_errors=False,
        resources={"metadata": {"path": str(paths.NOTEBOOK_FILE.parent)}},
    )
    try:
        client.execute()
    except CellExecutionError as exc:
        pytest.fail(f"Notebook lỗi khi chạy: {exc}")

    code_cells = [cell for cell in node.cells if cell.cell_type == "code"]
    assert all(cell.execution_count for cell in code_cells)
    errors = [output for cell in code_cells for output in cell.outputs if output.output_type == "error"]
    assert errors == []

    html_outputs = sum(1 for cell in code_cells for output in cell.outputs if "text/html" in output.get("data", {}))
    image_outputs = sum(1 for cell in code_cells for output in cell.outputs if "image/png" in output.get("data", {}))
    assert html_outputs >= 5
    assert image_outputs >= 5

    output_dirs = [p for p in (tmp_path / "outputs").iterdir() if p.is_dir()]
    assert len(output_dirs) >= 1
    run_dir = output_dirs[0]
    for name in ("normalized.png", "normalized.jpg", "normalized.webp", "annotated.png", "annotated.jpg", "annotated.webp", "canvas.png"):
        assert (run_dir / name).exists(), f"Thiếu {name}"

    assert _sha(paths.INPUT_FILE) == before
