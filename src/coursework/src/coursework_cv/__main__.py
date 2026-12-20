"""Entrypoint for ``python -m coursework_cv``."""

from __future__ import annotations

import sys

from .presentation.cli import main

if __name__ == "__main__":
    sys.exit(main())
