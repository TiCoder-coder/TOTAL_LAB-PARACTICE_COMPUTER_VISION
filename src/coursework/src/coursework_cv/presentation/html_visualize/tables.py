"""HTML table rendering with explicit escaping.

Tables never claim data exists: a missing artifact renders an explicit status
cell instead of an empty or fabricated row.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from html import escape


def render_table(headers: Sequence[str], rows: Iterable[Sequence[object]], *, caption: str | None = None) -> str:
    """Render an escaped HTML table.

    Args:
        headers: column titles.
        rows: row values; every value is escaped with ``html.escape``.
        caption: optional caption rendered above the header row.
    """

    head = "".join(f"<th scope=\"col\">{escape(str(header))}</th>" for header in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{escape(str(cell))}</td>" for cell in row) + "</tr>" for row in rows
    )
    caption_html = f"<caption>{escape(caption)}</caption>" if caption else ""
    return f"<table>{caption_html}<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def render_status(status: str, *, detail: str = "") -> str:
    """Render a status badge; NOT_RUN and BLOCKED are always explicit."""

    normalized = status.strip().upper()
    safe_status = escape(normalized)
    detail_html = f"<span class=\"status-detail\">{escape(detail)}</span>" if detail else ""
    return f"<span class=\"status status-{safe_status.lower()}\">{safe_status}</span>{detail_html}"


__all__ = ["render_status", "render_table"]
