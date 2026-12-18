import math

import cv2
import numpy as np


def fraction_box(size, fractions):
    width, height = size
    left, top, right, bottom = fractions
    if not (0.0 <= left < right <= 1.0 and 0.0 <= top < bottom <= 1.0):
        raise ValueError(f"Tỷ phần không hợp lệ: {fractions}")
    x0 = int(math.floor(left * width))
    y0 = int(math.floor(top * height))
    x1 = int(math.ceil(right * width))
    y1 = int(math.ceil(bottom * height))
    x0 = max(0, min(x0, width - 1))
    y0 = max(0, min(y0, height - 1))
    x1 = max(x0 + 1, min(x1, width))
    y1 = max(y0 + 1, min(y1, height))
    return (x0, y0, x1, y1)


def _reduce(p, q):
    if not (isinstance(p, int) and isinstance(q, int)):
        raise ValueError(f"Tỷ lệ phải là số nguyên: {(p, q)}")
    if p <= 0 or q <= 0:
        raise ValueError(f"Tỷ lệ phải dương: {(p, q)}")
    g = math.gcd(p, q)
    return p // g, q // g


def ratio_box(size, ratio, anchor=(0.5, 0.5), keep=1.0):
    width, height = size
    ax, ay = anchor
    if not (0.0 <= ax <= 1.0 and 0.0 <= ay <= 1.0):
        raise ValueError(f"Neo ngoài miền [0, 1]: {anchor}")
    if not (0.0 < keep <= 1.0):
        raise ValueError(f"Mức giữ lại ngoài (0, 1]: {keep}")
    p, q = _reduce(int(ratio[0]), int(ratio[1]))
    k_max = min(width // p, height // q)
    if k_max < 1:
        return None
    k = max(1, int(round(keep * k_max)))
    w = k * p
    h = k * q
    x0 = int(math.floor((width - w) * ax))
    y0 = int(math.floor((height - h) * ay))
    return (x0, y0, x0 + w, y0 + h)


def iter_ratios(size):
    width, height = size
    for p in range(1, width + 1):
        for q in range(1, height + 1):
            if math.gcd(p, q) == 1:
                yield p, q


def scan_ratios(rgb):
    height, width = rgb.shape[:2]
    candidates = 0
    passed = 0
    failures = []
    samples = []
    for p, q in iter_ratios((width, height)):
        candidates += 1
        box = ratio_box((width, height), (p, q))
        if box is None:
            failures.append((p, q, "không khả thi"))
            continue
        x0, y0, x1, y1 = box
        region = rgb[y0:y1, x0:x1]
        w = x1 - x0
        h = y1 - y0
        if region.shape[0] == h and region.shape[1] == w and w * q == h * p:
            passed += 1
            if len(samples) < 6:
                samples.append((p, q, box))
        else:
            failures.append((p, q, "kích thước sai"))
    return {
        "candidates": candidates,
        "passed": passed,
        "failed": len(failures),
        "examples": failures[:6],
        "samples": samples,
    }


def resize_scaled(rgb, scale, interpolation=None):
    if not math.isfinite(scale) or scale <= 0:
        raise ValueError(f"Hệ số không hợp lệ: {scale}")
    height, width = rgb.shape[:2]
    target = (max(1, int(round(width * scale))), max(1, int(round(height * scale))))
    if interpolation is None:
        interpolation = cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR
    return cv2.resize(rgb, target, interpolation=interpolation)


def resize_frame(rgb, size, mode, fill=(255, 255, 255)):
    if mode not in ("fit", "cover"):
        raise ValueError(f"Mode không hợp lệ: {mode}")
    target_w, target_h = size
    if target_w <= 0 or target_h <= 0:
        raise ValueError(f"Kích thước đích không hợp lệ: {size}")
    height, width = rgb.shape[:2]
    if mode == "fit":
        scale = min(target_w / width, target_h / height)
        new_w = max(1, min(target_w, int(round(width * scale))))
        new_h = max(1, min(target_h, int(round(height * scale))))
        resized = cv2.resize(rgb, (new_w, new_h), interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR)
        canvas = np.full((target_h, target_w, rgb.shape[2]), fill, dtype=rgb.dtype)
        off_x = (target_w - new_w) // 2
        off_y = (target_h - new_h) // 2
        canvas[off_y:off_y + new_h, off_x:off_x + new_w] = resized
        return canvas
    scale = max(target_w / width, target_h / height)
    new_w = max(target_w, int(math.ceil(width * scale)))
    new_h = max(target_h, int(math.ceil(height * scale)))
    resized = cv2.resize(rgb, (new_w, new_h), interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR)
    off_x = (new_w - target_w) // 2
    off_y = (new_h - target_h) // 2
    return resized[off_y:off_y + target_h, off_x:off_x + target_w].copy()


def draw_box_preview(rgb, box, color=(255, 0, 0), thickness=2):
    preview = rgb.copy()
    x0, y0, x1, y1 = box
    cv2.rectangle(preview, (x0, y0), (x1 - 1, y1 - 1), color, thickness)
    return preview
