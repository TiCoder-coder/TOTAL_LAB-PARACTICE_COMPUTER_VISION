import html
from pathlib import Path

STATUSES = ("PASS", "SKIP", "FAIL", "UNVERIFIED")
NUMERIC_COLUMNS = ("bytes", "mae", "w", "h", "width", "height", "k_max", "count", "ratio_value")
WRAP_COLUMNS = ("filename", "file", "reason", "box", "path", "detail")


def _theme():
    return Path(__file__).with_name("theme.css").read_text(encoding="utf-8")


def _cell_class(key, value):
    classes = []
    if key in NUMERIC_COLUMNS:
        classes.append("num")
    if key in WRAP_COLUMNS:
        classes.append("wrap")
    text = str(value).strip().upper()
    if key == "status" and text in STATUSES:
        classes.append(f"status-{text}")
        classes.append("wrap")
    return " ".join(classes)


def _render_value(key, value):
    if value is None:
        text = "&mdash;"
    elif isinstance(value, float):
        text = html.escape(f"{value:.4f}", quote=True)
    else:
        text = html.escape(str(value), quote=True)
        if str(value).strip() == "":
            text = "&mdash;"
    if key == "status":
        upper = str(value).strip().upper()
        if upper in STATUSES:
            return f'<span class="status-{upper}">{html.escape(upper, quote=True)}</span>'
    return text


def render_table(title, columns, rows):
    head = "".join(
        f'<th scope="col">{html.escape(label, quote=True)}</th>' for _, label in columns
    )
    if rows:
        body = []
        for row in rows:
            cells = []
            for key, _ in columns:
                value = row.get(key)
                css = _cell_class(key, value)
                class_attr = f' class="{css}"' if css else ""
                cells.append(f"<td{class_attr}>{_render_value(key, value)}</td>")
            body.append("<tr>" + "".join(cells) + "</tr>")
        body_html = "".join(body)
    else:
        body_html = (
            f'<tr><td colspan="{len(columns)}" class="wrap">Chưa có dữ liệu</td></tr>'
        )
    caption = html.escape(title, quote=True)
    return (
        f"<style>{_theme()}</style>"
        '<div class="lab1-table-scroll">'
        f'<table class="lab1-table"><caption>{caption}</caption>'
        f"<thead><tr>{head}</tr></thead><tbody>{body_html}</tbody></table>"
        "</div>"
    )


def summarize(rows):
    counts = {status: 0 for status in STATUSES}
    for row in rows:
        status = str(row.get("status", "")).strip().upper()
        if status in counts:
            counts[status] += 1
    return counts
