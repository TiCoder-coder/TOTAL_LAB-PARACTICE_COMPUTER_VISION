import cv2
import numpy as np


def _apply_orientation(array, orientation):
    if orientation in (None, 1):
        return array
    if orientation == 2:
        return np.fliplr(array)
    if orientation == 3:
        return np.rot90(array, 2)
    if orientation == 4:
        return np.flipud(array)
    if orientation == 5:
        return np.swapaxes(array, 0, 1)
    if orientation == 6:
        return np.rot90(array, 3)
    if orientation == 7:
        return np.flip(np.swapaxes(array, 0, 1), axis=(0, 1))
    if orientation == 8:
        return np.rot90(array, 1)
    raise ValueError(f"Orientation khong hop le: {orientation}")


def _to_8bit(array):
    if array.dtype == np.uint16:
        return np.round(array.astype(np.float64) * 255.0 / 65535.0).astype(np.uint8)
    if array.dtype == np.uint8:
        return array
    if np.issubdtype(array.dtype, np.floating):
        clipped = np.clip(array.astype(np.float64), 0.0, 1.0)
        return np.round(clipped * 255.0).astype(np.uint8)
    raise TypeError(f"Kieu du lieu anh khong ho tro: {array.dtype}")


def normalize(raw, orientation=1, matte=(255, 255, 255)):
    if raw is None or raw.size == 0:
        raise ValueError("Mang anh rong")
    if raw.ndim == 2:
        data = _to_8bit(raw)
        data = _apply_orientation(data, orientation)
        rgb = cv2.cvtColor(data, cv2.COLOR_GRAY2RGB)
        return rgb, None
    if raw.ndim != 3 or raw.shape[2] not in (3, 4):
        raise ValueError(f"So kenh khong hop le: {raw.shape}")
    data = _to_8bit(raw)
    data = _apply_orientation(data, orientation)
    matte_array = np.array(matte, dtype=np.float64)
    if data.shape[2] == 4:
        rgba = np.ascontiguousarray(data)
        alpha = data[:, :, 3:4].astype(np.float64) / 255.0
        color = data[:, :, :3][:, :, ::-1].astype(np.float64)
        blended = np.round(alpha * color + (1.0 - alpha) * matte_array).astype(np.uint8)
        return blended, rgba
    rgb = cv2.cvtColor(data, cv2.COLOR_BGR2RGB)
    return np.ascontiguousarray(rgb), None


def mae(reference, decoded):
    a = np.asarray(reference)
    b = np.asarray(decoded)
    if a.shape != b.shape:
        raise ValueError(f"Hinh dang khac nhau: {a.shape} != {b.shape}")
    return float(np.mean(np.abs(a.astype(np.float32) - b.astype(np.float32))))


def center_pixel(array):
    height, width = array.shape[:2]
    return array[height // 2, width // 2]
