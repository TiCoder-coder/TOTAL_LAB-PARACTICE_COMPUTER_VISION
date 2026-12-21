import os
import sys
from pathlib import Path

import nbformat
from jupyter_client import KernelManager
from nbclient import NotebookClient

from coursework_cv.bootstrap import build_session


def test_two_notebooks_execute_independently(cityscapes_eda_root: Path, monkeypatch) -> None:
    environment = Path(__file__).resolve().parents[4]
    session = build_session(cityscapes_eda_root, execution_mode="approved", approval_id="notebook-fixture")
    session.eda(scope="official_train", run_id="notebook-fixture", execute=True)
    monkeypatch.setenv("EDA_COURSEWORK_ROOT", str(cityscapes_eda_root))
    monkeypatch.setenv("EDA_ENVIRONMENT_ROOT", str(environment))
    monkeypatch.setenv("EDA_RUN_ID", "notebook-fixture")
    monkeypatch.setenv("PYTHONPATH", str(environment / "src"))
    for part in ("leftimg8bit", "gtfine"):
        path = Path(__file__).resolve().parents[1] / f"eda_cityscapes_{part}_train.ipynb"
        notebook = nbformat.read(path, as_version=4)
        manager = KernelManager(kernel_name="python3")
        manager.kernel_spec.argv = [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"]
        client = NotebookClient(
            notebook,
            km=manager,
            timeout=120,
            resources={"metadata": {"path": str(cityscapes_eda_root)}},
            allow_errors=False,
        )
        try:
            executed = client.execute(env=dict(os.environ))
            cells = [cell for cell in executed.cells if cell.cell_type == "code"]
            assert cells and all(cell.execution_count is not None for cell in cells)
            assert not [output for cell in cells for output in cell.outputs if output.output_type == "error"]
        finally:
            if manager.has_kernel:
                manager.shutdown_kernel(now=True)
