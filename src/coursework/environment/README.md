# Environment

Status: foundation documented; lock files DEFERRED.

## Actual platform (audited 2026-12-19)

| Item | Value |
|---|---|
| OS | macOS 27.3 (Darwin arm64) |
| CPU | Apple M5, 16 GiB RAM |
| Python interpreter in use | 3.10.11 (shared repository `venv`) |
| ML backend | MPS available (torch 2.14.1 in the shared venv); not used at WP01 |

No new virtual environment was created at WP01. The shared repository `venv/`
already provides PyYAML, jsonschema, Jinja2, pytest, nbformat and nbclient,
which is sufficient for the foundation and its tests.

## Optional dependency groups

Declared in `pyproject.toml`: `core`, `ml`, `notebook`, `dev`. Only `PyYAML`,
`jsonschema` and `Jinja2` are runtime requirements of the foundation itself.

## Lock files

`requirements-cpu.lock` and `requirements-accelerated.lock` are **DEFERRED**.
They must be produced by an actual dependency resolution on the target
platform/backend after the owner approves the dependency set (CONFIRM 09).
Fabricated pins or checksums are never committed here.

## Install (after approval)

    cd "$COURSEWORK_ROOT"
    python -m venv .venv            # only if a new environment is approved
    source .venv/bin/activate
    python -m pip install -e ".[dev]"
    python -m pip install -e ".[ml,notebook]"   # only when the ML stack is approved

Paths containing `&` or spaces must be quoted.
