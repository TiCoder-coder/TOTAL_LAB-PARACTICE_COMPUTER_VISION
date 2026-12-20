"""HTML visualization foundation."""

from .figures import render_bar_chart, render_confusion_matrix, render_histogram, render_split_summary
from .reports import build_environment, render_report
from .tables import render_status, render_table

__all__ = [
    "build_environment",
    "render_bar_chart",
    "render_confusion_matrix",
    "render_histogram",
    "render_report",
    "render_split_summary",
    "render_status",
    "render_table",
]
