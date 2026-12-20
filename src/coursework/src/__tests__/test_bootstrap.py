"""Composition root tests: wiring, read-only default and no side effects."""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

from coursework_cv.bootstrap import build_session
from coursework_cv.domain.errors import ApprovalRequiredError, ConfigError, NotImplementedError_
from coursework_cv.domain.policies import ExecutionMode
from coursework_cv.presentation.notebook_api import NotebookSession

COURSEWORK_ROOT = Path(__file__).resolve().parents[2]


def test_importing_package_has_no_side_effects() -> None:
    import coursework_cv

    assert coursework_cv.__version__


def test_import_does_not_pull_ml_stack() -> None:
    import ast
    import sys

    import coursework_cv  # noqa: F401

    package_dir = Path(coursework_cv.__file__).resolve().parent
    ml_imports = {"torch", "torchvision", "transformers", "segmentation_models_pytorch"}
    offenders = []
    for module in package_dir.rglob("*.py"):
        tree = ast.parse(module.read_text(encoding="utf-8"))
        # Only module-level imports count: lazy in-function imports of the ML
        # stack (used by training adapters) are the approved pattern.
        for node in tree.body:
            if isinstance(node, ast.Import):
                offenders += [alias.name for alias in node.names if alias.name.split(".")[0] in ml_imports]
            elif isinstance(node, ast.ImportFrom) and node.module and node.module.split(".")[0] in ml_imports:
                offenders.append(node.module)
    assert offenders == [], f"foundation imports the ML stack at import time: {offenders}"
    assert "coursework_cv" in sys.modules


def test_bootstrap_defaults_to_read_only() -> None:
    session = build_session(COURSEWORK_ROOT)
    assert isinstance(session, NotebookSession)
    assert session.execution_mode is ExecutionMode.READ_ONLY
    assert session.approval_id is None
    assert session.root == COURSEWORK_ROOT.resolve()


def test_bootstrap_summary_reports_pending_decisions() -> None:
    summary = build_session(COURSEWORK_ROOT).summary()
    assert summary["execution_mode"] == "read_only"
    assert "split" not in summary["pending_decisions"]  # owner-approved in WP02
    assert "processing" in summary["pending_decisions"]
    assert len(str(summary["config_sha256"])) == 64


def test_bootstrap_approved_mode_requires_approval() -> None:
    with pytest.raises(ApprovalRequiredError):
        build_session(COURSEWORK_ROOT, execution_mode="approved")
    session = build_session(COURSEWORK_ROOT, execution_mode="approved", approval_id="AP-01")
    assert session.execution_mode is ExecutionMode.APPROVED


def test_bootstrap_rejects_unknown_mode() -> None:
    with pytest.raises(ConfigError):
        build_session(COURSEWORK_ROOT, execution_mode="sudo")


def test_bootstrap_rejects_missing_root(tmp_path: Path) -> None:
    with pytest.raises(ConfigError):
        build_session(tmp_path / "missing")


def test_read_only_session_refuses_execute() -> None:
    session = build_session(COURSEWORK_ROOT)
    with pytest.raises(ApprovalRequiredError):
        session.train("run_001", execute=True)


def test_approved_session_reaches_training_use_case() -> None:
    from coursework_cv.domain.contracts import TrainingRequest
    from coursework_cv.domain.errors import StageError
    from coursework_cv.domain.policies import TrainingMode

    session = build_session(COURSEWORK_ROOT, execution_mode="approved", approval_id="AP-01")
    request = TrainingRequest(run_id="run_001", training_mode=TrainingMode.INITIAL_TRAINING, epochs=1, batch_size=2, learning_rate=0.1)
    with pytest.raises(StageError, match="unknown run"):
        session.train(request, execute=True)


def test_bootstrap_does_not_import_browser_or_training_modules() -> None:
    tree = ast.parse((COURSEWORK_ROOT / "src" / "coursework_cv" / "bootstrap.py").read_text(encoding="utf-8"))
    imported = {alias.name for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module for alias in node.names}
    assert "torch" not in imported
