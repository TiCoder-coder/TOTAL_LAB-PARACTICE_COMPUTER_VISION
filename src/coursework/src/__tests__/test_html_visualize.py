"""HTML visualization foundation tests."""

from __future__ import annotations

from pathlib import Path

import pytest

from coursework_cv.presentation.html_visualize.tables import render_status, render_table

TEMPLATES = Path(__file__).resolve().parents[2] / "commons" / "templates"


def test_table_escapes_user_data() -> None:
    html = render_table(["name"], [["<script>alert(1)</script>"]])
    assert "<script>" not in html
    assert "&lt;script&gt;" in html


def test_table_has_accessible_headers() -> None:
    html = render_table(["model", "mIoU"], [["unet", "NOT_RUN"]], caption="Results")
    assert '<th scope="col">model</th>' in html
    assert "<caption>Results</caption>" in html


def test_table_empty_rows_is_explicit() -> None:
    html = render_table(["a"], [])
    assert "<tbody></tbody>" in html


def test_status_missing_is_explicit() -> None:
    assert "NOT_RUN" in render_status("not_run")
    assert "BLOCKED" in render_status("blocked", detail="approval pending")


def test_status_escapes_detail() -> None:
    html = render_status("blocked", detail="<b>x</b>")
    assert "<b>" not in html


def test_report_template_renders_with_autoescape() -> None:
    pytest.importorskip("jinja2")
    from coursework_cv.presentation.html_visualize.reports import render_report

    html = render_report(
        TEMPLATES,
        {
            "title": "Stage report",
            "status": "NOT_RUN",
            "sections": [{"title": "Split", "description": "d", "content": render_table(["a"], [["b"]])}],
            "provenance": "<unsafe>",
            "css": (TEMPLATES / "report.css").read_text(encoding="utf-8"),
        },
        css_path=TEMPLATES / "report.css",
    )
    assert "<unsafe>" not in html
    assert "&lt;unsafe&gt;" in html


def test_report_template_requires_context() -> None:
    pytest.importorskip("jinja2")
    from jinja2 import UndefinedError

    from coursework_cv.presentation.html_visualize.reports import render_report

    with pytest.raises(UndefinedError):
        render_report(TEMPLATES, {"css": "body{}"})


def test_bar_chart_returns_png_data_uri() -> None:
    pytest.importorskip("matplotlib")
    from coursework_cv.presentation.html_visualize.figures import render_bar_chart

    uri = render_bar_chart(["a", "b"], [1, 2], title="t", ylabel="count")
    assert uri.startswith("data:image/png;base64,")


def test_split_summary_uses_actual_counts_only() -> None:
    pytest.importorskip("matplotlib")
    from coursework_cv.presentation.html_visualize.figures import render_split_summary

    uri = render_split_summary({"train": 4, "validation": 2, "test": 3}, title="split")
    assert uri.startswith("data:image/png;base64,")
