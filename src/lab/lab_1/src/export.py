from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from .processing import pixels

NON_RASTER_EXTENSIONS = {
    ".pdf",
    ".eps",
    ".ps",
    ".mp4",
    ".avi",
    ".mov",
    ".mpeg",
    ".webm",
    ".fli",
    ".flc",
    ".msp",
    ".mpo",
}

MODES = {
    ".jpg": "RGB",
    ".jpeg": "RGB",
    ".jpe": "RGB",
    ".webp": "RGB",
    ".png": "RGB",
    ".bmp": "RGB",
    ".dib": "RGB",
    ".tif": "RGB",
    ".tiff": "RGB",
    ".gif": "P",
    ".pbm": "1",
    ".pgm": "L",
    ".ppm": "RGB",
    ".pnm": "RGB",
    ".pam": "RGB",
    ".pfm": "F",
    ".xbm": "1",
    ".jp2": "RGB",
    ".j2k": "RGB",
    ".avif": "RGB",
    ".heic": "RGB",
    ".heif": "RGB",
    ".jxl": "RGB",
    ".tga": "RGB",
    ".pcx": "P",
    ".qoi": "RGB",
    ".sgi": "RGB",
    ".dds": "RGB",
    ".ras": "RGB",
    ".sr": "RGB",
    ".ico": "RGBA",
    ".icns": "RGBA",
    ".hdr": "RGB",
    ".pic": "RGB",
    ".exr": "RGB",
}

LOSSLESS_EXTENSIONS = {".png", ".bmp", ".dib", ".tif", ".tiff", ".pbm", ".pgm", ".ppm", ".pnm", ".pam", ".tga", ".qoi", ".pcx", ".xbm"}


def _pillow_formats():
    Image.init()
    mapping = {}
    for ext, fmt in Image.registered_extensions().items():
        if fmt in Image.SAVE:
            mapping[ext.lower()] = fmt
    return mapping


def _opencv_supports(ext):
    try:
        return bool(cv2.haveImageWriter(ext))
    except cv2.error:
        return False


def discover_formats(extensions):
    pillow = _pillow_formats()
    specs = []
    seen = set()
    for ext in extensions:
        ext = ext.lower()
        if ext in NON_RASTER_EXTENSIONS or ext in seen:
            continue
        seen.add(ext)
        writer = None
        if ext in pillow:
            writer = "pillow"
        elif _opencv_supports(ext):
            writer = "opencv"
        if writer is None:
            specs.append(
                {
                    "format": ext.lstrip(".").upper(),
                    "ext": ext,
                    "variant": "default",
                    "writer": None,
                    "options": {},
                    "mode": MODES.get(ext, "RGB"),
                    "reason": "Thiếu bộ ghi trong môi trường",
                }
            )
            continue
        specs.append(
            {
                "format": pillow.get(ext, ext.lstrip(".").upper()),
                "ext": ext,
                "variant": "default",
                "writer": writer,
                "options": _default_options(ext),
                "mode": MODES.get(ext, "RGB"),
                "reason": None,
            }
        )
        if ext == ".webp":
            specs.append(
                {
                    "format": "WEBP",
                    "ext": ext,
                    "variant": "lossless",
                    "writer": "pillow",
                    "options": {"lossless": True},
                    "mode": "RGB",
                    "reason": None,
                }
            )
    return specs


def _default_options(ext):
    if ext in (".jpg", ".jpeg", ".jpe"):
        return {"quality": 95}
    if ext == ".webp":
        return {"quality": 90}
    if ext in (".avif", ".jxl", ".heic", ".heif"):
        return {"quality": 90}
    return {}


def _filename(stem, spec):
    suffix = "" if spec["variant"] == "default" else f"_{spec['variant']}"
    return f"{stem}{suffix}{spec['ext']}"


def _prepare(array, mode):
    image = Image.fromarray(array)
    if image.mode == mode:
        return image
    if mode == "RGB":
        return image.convert("RGB")
    if mode == "RGBA":
        return image.convert("RGBA")
    if mode == "L":
        return image.convert("L")
    if mode == "1":
        return image.convert("L").convert("1", dither=Image.Dither.NONE)
    if mode == "P":
        return image.convert("RGB").convert("P", palette=Image.Palette.ADAPTIVE)
    if mode == "F":
        return image.convert("F")
    return image.convert(mode)


def _write_pillow(path, array, spec, rgba):
    source = rgba if (spec["mode"] == "RGBA" and rgba is not None) else array
    image = _prepare(source, spec["mode"])
    options = dict(spec["options"])
    fmt = spec.get("format")
    if fmt and fmt.upper() in Image.SAVE:
        options["format"] = fmt.upper()
    image.save(path, **options)
    return image.mode


def _write_opencv(path, array, spec, rgba):
    source = rgba if (spec["mode"] == "RGBA" and rgba is not None) else array
    if source.ndim == 3 and source.shape[2] == 4:
        data = cv2.cvtColor(source, cv2.COLOR_RGBA2BGRA)
    elif source.ndim == 3:
        data = cv2.cvtColor(source, cv2.COLOR_RGB2BGR)
    else:
        data = source
    ok, buffer = cv2.imencode(spec["ext"], data)
    if not ok:
        raise ValueError("cv2.imencode thất bại")
    buffer.tofile(str(path))
    return source.shape


def verify_image(path, reference=None, mode_hint=None):
    path = Path(path)
    record = {
        "file": path.name,
        "path": str(path),
        "bytes": path.stat().st_size if path.exists() else 0,
        "format": None,
        "mode": None,
        "size": None,
        "mae": None,
        "status": "UNVERIFIED",
        "reason": None,
    }
    if not path.exists() or record["bytes"] == 0:
        record["status"] = "FAIL"
        record["reason"] = "Tệp thiếu hoặc rỗng"
        return record
    try:
        with Image.open(path) as image:
            image.load()
            record["format"] = image.format
            record["mode"] = image.mode
            record["size"] = f"{image.size[0]} x {image.size[1]}"
            if image.mode == "P":
                decoded = np.asarray(image.convert("RGB"))
            elif image.mode == "1":
                decoded = np.asarray(image).astype(np.uint8) * 255
            else:
                decoded = np.asarray(image)
    except Exception as exc:
        record["status"] = "UNVERIFIED"
        record["reason"] = f"Đã ghi nhưng không giải mã lại được: {exc}"
        return record
    if reference is not None:
        ref = np.asarray(reference)
        if decoded.ndim == 2:
            base = cv2.cvtColor(ref.astype(np.uint8), cv2.COLOR_RGB2GRAY) if ref.ndim == 3 else ref
            if record["mode"] == "1":
                ref_cmp = (base > 127).astype(np.uint8) * 255
                decoded_cmp = decoded.astype(np.float32)
            else:
                ref_cmp = base
                decoded_cmp = decoded
        elif decoded.ndim == 3 and decoded.shape[2] == 4:
            ref_cmp = ref[:, :, :3] if ref.ndim == 3 else ref
            decoded_cmp = decoded[:, :, :3]
        else:
            ref_cmp = ref
            decoded_cmp = decoded
        if ref_cmp.shape[:2] != decoded_cmp.shape[:2]:
            record["status"] = "UNVERIFIED"
            record["reason"] = f"Bộ ghi đổi kích thước: đọc lại {decoded.shape} so với nguồn {ref.shape}"
            return record
        try:
            record["mae"] = pixels.mae(ref_cmp.astype(np.float32), decoded_cmp.astype(np.float32))
        except ValueError as exc:
            record["status"] = "FAIL"
            record["reason"] = str(exc)
            return record
        lossless = mode_hint in LOSSLESS_EXTENSIONS and record["mode"] == "RGB"
        if lossless and record["mae"] == 0.0:
            record["status"] = "PASS"
        elif lossless:
            record["status"] = "FAIL"
            record["reason"] = f"Không khớp chính xác, MAE={record['mae']:.4f}"
        else:
            record["status"] = "PASS" if record["mae"] <= 12.0 else "FAIL"
            if record["status"] == "FAIL":
                record["reason"] = f"MAE={record['mae']:.4f} vượt ngưỡng 12.0"
    else:
        record["status"] = "UNVERIFIED"
        record["reason"] = "Không có ảnh tham chiếu"
    return record


def export_variants(array, folder, stem, specs, rgba=None):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    rows = []
    for spec in specs:
        filename = _filename(stem, spec)
        path = folder / filename
        row = {
            "filename": filename,
            "format": spec["format"],
            "variant": spec["variant"],
            "writer": spec.get("writer") or "-",
            "size": "-",
            "bytes": 0,
            "mae": None,
            "status": "SKIP",
            "reason": spec.get("reason"),
            "path": str(path),
            "mode": "-",
        }
        if spec.get("writer") is None:
            rows.append(row)
            continue
        if path.exists():
            row["status"] = "SKIP"
            row["reason"] = "Tệp đã tồn tại, không ghi đè"
            rows.append(row)
            continue
        try:
            if spec["writer"] == "pillow":
                written_mode = _write_pillow(path, array, spec, rgba)
            else:
                _write_opencv(path, array, spec, rgba)
                written_mode = spec["mode"]
            row["mode"] = written_mode
        except Exception as exc:
            row["status"] = "FAIL"
            row["reason"] = f"Ghi lỗi: {exc}"
            if path.exists() and path.stat().st_size == 0:
                path.unlink()
            rows.append(row)
            continue
        check = verify_image(path, reference=array, mode_hint=spec["ext"])
        row["bytes"] = check["bytes"]
        row["size"] = check["size"] or "-"
        row["mae"] = check["mae"]
        row["status"] = check["status"]
        row["reason"] = check["reason"]
        row["mode"] = check["mode"] or row["mode"]
        rows.append(row)
    return rows
