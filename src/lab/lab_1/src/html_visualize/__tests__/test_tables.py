from lab_1.src.html_visualize import tables


def test_render_table_structure_and_order():
    columns = [("a", "Cột A"), ("b", "Cột B")]
    html_text = tables.render_table("Tiêu đề", columns, [{"a": 1, "b": 2}])
    assert "<caption>Tiêu đề</caption>" in html_text
    assert html_text.index("Cột A") < html_text.index("Cột B")
    assert '<div class="lab1-table-scroll">' in html_text


def test_render_table_escapes_html():
    html_text = tables.render_table("T", [("x", "X")], [{"x": "<script>&" }])
    assert "&lt;script&gt;" in html_text
    assert "&amp;" in html_text
    assert "<script>" not in html_text


def test_render_table_none_and_empty_become_dash():
    html_text = tables.render_table("T", [("x", "X"), ("y", "Y")], [{"x": None, "y": ""}])
    assert html_text.count("&mdash;") == 2


def test_render_table_float_formatted():
    html_text = tables.render_table("T", [("mae", "MAE")], [{"mae": 0.3524}])
    assert "0.3524" in html_text


def test_render_table_empty_rows_message():
    html_text = tables.render_table("T", [("a", "A"), ("b", "B")], [])
    assert "Chưa có dữ liệu" in html_text
    assert 'colspan="2"' in html_text


def test_status_span_and_class():
    html_text = tables.render_table("T", [("status", "Trạng thái")], [{"status": "fail"}])
    assert '<span class="status-FAIL">FAIL</span>' in html_text
    assert 'class="status-FAIL wrap"' in html_text


def test_numeric_and_wrap_classes():
    html_text = tables.render_table("T", [("bytes", "Byte"), ("filename", "Tệp")], [{"bytes": 10, "filename": "a.png"}])
    assert 'class="num"' in html_text
    assert 'class="wrap"' in html_text


def test_summarize_counts_unknown_ignored():
    rows = [{"status": "PASS"}, {"status": "pass"}, {"status": "FAIL"}, {"status": "???"}]
    counts = tables.summarize(rows)
    assert counts == {"PASS": 2, "SKIP": 0, "FAIL": 1, "UNVERIFIED": 0}
