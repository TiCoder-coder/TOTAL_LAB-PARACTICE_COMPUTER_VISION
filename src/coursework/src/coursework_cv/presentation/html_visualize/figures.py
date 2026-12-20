"""Figure helpers built on matplotlib with a non-interactive backend.

The backend is selected at call time so importing this module never requires a
display, and figures are always closed after rendering.
"""

from __future__ import annotations

import base64
from collections.abc import Mapping, Sequence
from io import BytesIO


def _pyplot():
    import matplotlib

    matplotlib.use("Agg", force=True)
    import matplotlib.pyplot as plt

    return plt


def render_bar_chart(labels: Sequence[str], values: Sequence[float], *, title: str, ylabel: str) -> str:
    """Render a bar chart and return an inline base64 PNG data URI."""

    if len(labels) != len(values):
        raise ValueError("labels and values must have equal length")
    plt = _pyplot()
    figure, axes = plt.subplots(figsize=(7, 3.5))
    try:
        axes.bar(list(labels), list(values), color="#176c9c")
        axes.set_title(title)
        axes.set_ylabel(ylabel)
        axes.tick_params(axis="x", rotation=45)
        figure.tight_layout()
        buffer = BytesIO()
        figure.savefig(buffer, format="png", dpi=110)
    finally:
        plt.close(figure)
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def render_histogram(values: Sequence[float], *, title: str, xlabel: str, bins: int = 30) -> str:
    """Render a histogram and return an inline base64 PNG data URI."""

    plt = _pyplot()
    figure, axes = plt.subplots(figsize=(7, 3.5))
    try:
        axes.hist(list(values), bins=bins, color="#137568")
        axes.set_title(title)
        axes.set_xlabel(xlabel)
        axes.set_ylabel("count")
        figure.tight_layout()
        buffer = BytesIO()
        figure.savefig(buffer, format="png", dpi=110)
    finally:
        plt.close(figure)
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def render_confusion_matrix(matrix: Sequence[Sequence[int]], labels: Sequence[str], *, title: str) -> str:
    """Render a confusion-matrix heatmap as an inline base64 PNG data URI."""

    plt = _pyplot()
    figure, axes = plt.subplots(figsize=(6, 5))
    try:
        image = axes.imshow(matrix, cmap="Blues")
        axes.set_title(title)
        axes.set_xticks(range(len(labels)), labels, rotation=90, fontsize=6)
        axes.set_yticks(range(len(labels)), labels, fontsize=6)
        figure.colorbar(image, ax=axes, fraction=0.046)
        figure.tight_layout()
        buffer = BytesIO()
        figure.savefig(buffer, format="png", dpi=110)
    finally:
        plt.close(figure)
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def render_split_summary(counts: Mapping[str, int], *, title: str) -> str:
    """Render a split-count bar chart from actual counts only."""

    return render_bar_chart(tuple(counts), tuple(counts.values()), title=title, ylabel="samples")


__all__ = ["render_bar_chart", "render_confusion_matrix", "render_histogram", "render_split_summary"]
