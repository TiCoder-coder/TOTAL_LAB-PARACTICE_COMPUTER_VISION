"""Assemble self-contained HTML reports from Jinja2 templates.

Templates live in ``commons/templates`` and are rendered with autoescaping
enabled so dataset filenames or user text can never inject markup.
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

DEFAULT_TEMPLATE = "report.html.j2"


def build_environment(template_dir: Path) -> Environment:
    """Create an autoescaping Jinja2 environment for report templates."""

    if not template_dir.is_dir():
        raise FileNotFoundError(f"template directory does not exist: {template_dir}")
    return Environment(
        loader=FileSystemLoader(str(template_dir)),
        autoescape=select_autoescape(enabled_extensions=("html", "j2", "html.j2"), default=True),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )


def render_report(
    template_dir: Path,
    context: Mapping[str, object],
    *,
    template_name: str = DEFAULT_TEMPLATE,
    css_path: Path | None = None,
) -> str:
    """Render a report to an HTML string.

    Args:
        template_dir: directory holding the Jinja2 templates.
        context: template variables; missing variables fail loudly.
        template_name: template file to render.
        css_path: optional stylesheet inlined into the ``css`` variable.
    """

    environment = build_environment(template_dir)
    values = dict(context)
    if css_path is not None:
        values.setdefault("css", css_path.read_text(encoding="utf-8"))
    return environment.get_template(template_name).render(**values)


__all__ = ["DEFAULT_TEMPLATE", "build_environment", "render_report"]
