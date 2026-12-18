import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def _scale_point(point, sx, sy):
    return (int(round(point[0] * sx)), int(round(point[1] * sy)))


def annotate(canvas, text, style, font_path=None):
    if canvas.ndim != 3 or canvas.shape[2] != 3:
        raise ValueError(f"Canvas phải là RGB (H, W, 3), nhận {canvas.shape}")
    height, width = canvas.shape[:2]
    base_w, base_h = style["base_size"]
    sx = width / base_w
    sy = height / base_h
    s = min(sx, sy)
    thickness = max(1, int(round(style["thickness"] * s)))
    bgr = cv2.cvtColor(canvas.copy(), cv2.COLOR_RGB2BGR)

    line = style["line"]
    start = _scale_point(line["start"], sx, sy)
    end = _scale_point(line["end"], sx, sy)
    cv2.line(bgr, start, end, tuple(reversed(line["color"])), thickness, cv2.LINE_AA)

    circle = style["circle"]
    center = _scale_point(circle["center"], sx, sy)
    radius = max(1, int(round(circle["radius"] * s)))
    cv2.circle(bgr, center, radius, tuple(reversed(circle["color"])), thickness, cv2.LINE_AA)

    rect = style["rectangle"]
    r_start = _scale_point(rect["start"], sx, sy)
    r_end = _scale_point(rect["end"], sx, sy)
    cv2.rectangle(bgr, r_start, r_end, tuple(reversed(rect["color"])), thickness, cv2.LINE_AA)

    text_cfg = style["text"]
    origin = _scale_point(text_cfg["origin"], sx, sy)
    font_scale = text_cfg["font_scale"] * s
    text_thickness = max(1, int(round(1 * s)))
    (tw, th), baseline = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, font_scale, text_thickness)
    origin = (min(origin[0], max(0, width - tw - 1)), min(origin[1], max(th + 1, height - baseline - 1)))
    cv2.putText(bgr, text, origin, cv2.FONT_HERSHEY_SIMPLEX, font_scale, tuple(reversed(text_cfg["outline"])), text_thickness + 2, cv2.LINE_AA)
    cv2.putText(bgr, text, origin, cv2.FONT_HERSHEY_SIMPLEX, font_scale, tuple(reversed(text_cfg["color"])), text_thickness, cv2.LINE_AA)

    result = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)

    if font_path:
        result = _draw_unicode(result, text, font_path, style, sx, sy)

    return result


def _draw_unicode(rgb, text, font_path, style, sx, sy):
    image = Image.fromarray(rgb)
    draw = ImageDraw.Draw(image)
    size = max(8, int(round(28 * min(sx, sy))))
    try:
        font = ImageFont.truetype(font_path, size)
    except OSError as exc:
        raise OSError(f"Không nạp được phông Unicode tại {font_path}: {exc}") from exc
    origin = _scale_point(style["text"]["origin"], sx, sy)
    bbox = draw.textbbox((0, 0), text, font=font)
    x = min(origin[0], max(0, image.width - (bbox[2] - bbox[0]) - 1))
    y = min(origin[1] - (bbox[3] - bbox[1]), max(0, image.height - (bbox[3] - bbox[1]) - 1))
    draw.text((x, y), text, font=font, fill=tuple(style["text"]["color"]))
    return np.asarray(image)
