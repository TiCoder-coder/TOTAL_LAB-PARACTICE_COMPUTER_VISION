"""Clean Architecture boundary enforcement via AST import analysis."""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

PACKAGE = Path(__file__).resolve().parents[1] / "coursework_cv"

FORBIDDEN = {
    "domain": {"application", "infrastructure", "presentation", "torch", "numpy", "cv2", "pandas", "matplotlib", "yaml", "jinja2", "jsonschema"},
    "application": {"infrastructure", "presentation", "torch", "cv2", "pandas", "matplotlib"},
    "infrastructure": {"presentation"},
}

STDLIB_ONLY_DOMAIN = {"domain"}


def _iter_modules() -> list[Path]:
    return sorted(path for path in PACKAGE.rglob("*.py") if "__pycache__" not in path.parts)


def _layer_of(path: Path) -> str | None:
    relative = path.relative_to(PACKAGE)
    return relative.parts[0] if len(relative.parts) > 1 and relative.parts[0] in FORBIDDEN else ("root" if relative.name in {"bootstrap.py", "__init__.py", "__main__.py"} else None)


def _imported_roots(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    roots: set[str] = set()
    package_parts = path.relative_to(PACKAGE).parts[:-1]
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                base = list(package_parts[: len(package_parts) - (node.level - 1)])
                if node.module:
                    base.extend(node.module.split("."))
                if base:
                    roots.add(base[0])
            elif node.module:
                roots.add(node.module.split(".")[0])
    return roots


@pytest.mark.parametrize("path", _iter_modules(), ids=lambda p: str(p.relative_to(PACKAGE)))
def test_layer_import_boundaries(path: Path) -> None:
    layer = _layer_of(path)
    if layer is None or layer not in FORBIDDEN:
        return
    imported = _imported_roots(path)
    violations = imported & FORBIDDEN[layer]
    assert not violations, f"{path.relative_to(PACKAGE)} in layer '{layer}' imports forbidden {sorted(violations)}"


@pytest.mark.parametrize("path", [p for p in _iter_modules() if _layer_of(p) == "domain"], ids=lambda p: p.name)
def test_domain_imports_stdlib_only(path: Path) -> None:
    import sys

    imported = _imported_roots(path)
    non_stdlib = {name for name in imported if name not in sys.stdlib_module_names and name != "domain"}
    assert not non_stdlib, f"domain module {path.name} imports non-stdlib {sorted(non_stdlib)}"


def test_bootstrap_is_the_only_cross_layer_wiring_point() -> None:
    bootstrap = PACKAGE / "bootstrap.py"
    imported = _imported_roots(bootstrap)
    assert {"application", "infrastructure", "presentation"} <= imported
