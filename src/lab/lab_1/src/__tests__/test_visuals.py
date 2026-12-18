import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pytest

from lab_1.src import figures
from lab_1.src.html_visualize import tables


def test_render_table_escapes_and_structure():
    columns = [("field", "Thuộc tính"), ("value", "Giá trị")]
    rows = [{"field": "<b>Tiêu đề</b>", "value": "A&B"}]
    html_text = tables.render_table("Bảng <test>", columns, rows)
    assert "<caption>Bảng &lt;test&gt;</caption>" in html_text
    assert "&lt;b&gt;Tiêu đề&lt;/b&gt;" in html_text
    assert "A&amp;B" in html_text
    assert "<th scope=\"col\">Thuộc tính</th>" in html_text
    assert html_text.index("Thuộc tính") < html_text.index("Giá trị")


def test_render_table_zero_visible():
    columns = [("bytes", "Byte")]
    rows = [{"bytes": 0}]
    html_text = tables.render_table("Zero", columns, rows)
    assert ">0<" in html_text


def test_render_table_empty_rows_keeps_columns():
    columns = [("a", "A"), ("b", "B")]
    html_text = tables.render_table("Empty", columns, [])
    assert "Chưa có dữ liệu" in html_text
    assert "colspan=\"2\"" in html_text
    assert "<th scope=\"col\">A</th>" in html_text


def test_render_table_status_classes():
    columns = [("status", "Trạng thái")]
    rows = [{"status": status} for status in tables.STATUSES]
    html_text = tables.render_table("Status", columns, rows)
    for status in tables.STATUSES:
        assert f"status-{status}" in html_text
        assert status in html_text


def test_css_scoped_to_table():
    columns = [("a", "A")]
    html_text = tables.render_table("CSS", columns, [{"a": 1}])
    css = html_text.split("<style>")[1].split("</style>")[0]
    for selector_line in css.split("}"):
        piece = selector_line.split("{")[0].strip()
        if not piece or piece.startswith("@"):
            continue
        assert piece.startswith(".lab1-table") or piece.startswith("\n.lab1-table")


def test_summarize_counts():
    rows = [{"status": "PASS"}, {"status": "PASS"}, {"status": "FAIL"}, {"status": "SKIP"}]
    counts = tables.summarize(rows)
    assert counts["PASS"] == 2
    assert counts["FAIL"] == 1
    assert counts["SKIP"] == 1
    assert counts["UNVERIFIED"] == 0


def test_grid_three_items_two_columns():
    items = [
        {"label": "A", "image": np.zeros((10, 20, 3), dtype=np.uint8)},
        {"label": "B", "image": np.zeros((10, 20), dtype=np.uint8), "cmap": "gray"},
        {"label": "C", "image": np.zeros((5, 8, 3), dtype=np.uint8)},
    ]
    figure = figures.grid(items, ncols=2)
    assert len(figure.axes) == 4
    titles = [axis.get_title() for axis in figure.axes]
    assert "A" in titles[0]
    assert "B" in titles[1]
    assert "C" in titles[2]
    assert titles[3] == ""
    plt.close(figure)


def test_grid_empty():
    figure = figures.grid([], ncols=3)
    assert figure is not None
    plt.close(figure)


def test_save_grid(tmp_path):
    items = [{"label": "A", "image": np.zeros((10, 10, 3), dtype=np.uint8)}]
    figure = figures.grid(items, ncols=1)
    out = figures.save_grid(figure, tmp_path / "grid.png")
    assert out.exists() and out.stat().st_size > 0
