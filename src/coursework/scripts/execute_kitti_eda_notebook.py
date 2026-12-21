"""Execute the read-only KITTI EDA notebook against a completed report."""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
import platform
import sys
from pathlib import Path

import nbformat
from jupyter_client import KernelManager
from nbclient import NotebookClient

from coursework_cv.bootstrap import build_session


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    report = build_session(root).eda_report(args.run_id)
    if report["summary"]["dataset_id"] != "kitti":
        raise ValueError("run ID must identify a KITTI EDA report")
    output = Path(report["output_root"])
    source = root / "notebook/eda/kitti/eda_kitti_dataset.ipynb"
    package_names = ("numpy", "Pillow", "pandas", "matplotlib", "nbclient", "nbformat", "ipykernel")
    (output / "environment.json").write_text(json.dumps({
        "python": sys.version, "executable": sys.executable, "prefix": sys.prefix,
        "platform": platform.platform(),
        "packages": {name: importlib.metadata.version(name) for name in package_names},
    }, indent=2) + "\n")
    code_files = sorted((root / "src/coursework_cv/infrastructure/eda/kitti").glob("*.py"))
    code_files += [root / p for p in (
        "src/coursework_cv/infrastructure/eda/router.py", "src/coursework_cv/domain/eda.py",
        "src/coursework_cv/application/data_pipeline.py", "src/coursework_cv/bootstrap.py",
        "src/coursework_cv/presentation/cli.py", "src/coursework_cv/presentation/notebook_api.py",
        "scripts/execute_kitti_eda_notebook.py")]
    (output / "code_snapshot.json").write_text(json.dumps({
        str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in code_files
    }, indent=2) + "\n")
    notebook = nbformat.read(source, as_version=4)
    manager = KernelManager(kernel_name="python3")
    manager.kernel_spec.argv = [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"]
    client = NotebookClient(
        notebook, km=manager, timeout=180, resources={"metadata": {"path": str(root)}}, allow_errors=False
    )
    environment = {
        **os.environ,
        "EDA_COURSEWORK_ROOT": str(root),
        "EDA_RUN_ID": args.run_id,
        "PYTHONPATH": str(root / "src"),
    }
    try:
        executed = client.execute(env=environment)
    finally:
        if manager.has_kernel:
            manager.shutdown_kernel(now=True)
    target = output / "notebooks"
    target.mkdir(exist_ok=True)
    nbformat.write(executed, target / source.name)
    cells = [c for c in executed.cells if c.cell_type == "code"]
    result = {
        "notebook": source.name,
        "status": "SUCCESS",
        "code_cells": len(cells),
        "executed_cells": sum(c.execution_count is not None for c in cells),
        "errors": sum(o.output_type == "error" for c in cells for o in c.outputs),
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "executable": sys.executable,
    }
    (output / "notebook_execution.json").write_text(json.dumps(result, indent=2) + "\n")
    artifacts = {
        str(p.relative_to(output)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(output.rglob("*"))
        if p.is_file() and p.name not in {"artifacts.json", "status.json"}
    }
    (output / "artifacts.json").write_text(json.dumps(artifacts, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
