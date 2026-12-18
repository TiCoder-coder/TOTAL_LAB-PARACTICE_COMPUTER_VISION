MATTE_RGB = (255, 255, 255)

ROI_FRACTIONS = (0.10, 0.20, 0.70, 0.80)

CROP_RATIOS = (
    (1, 1),
    (5, 4),
    (4, 3),
    (3, 2),
    (16, 10),
    (16, 9),
    (2, 1),
    (21, 9),
    (4, 5),
    (3, 4),
    (2, 3),
    (10, 16),
    (9, 16),
    (1, 2),
    (9, 21),
    (7, 5),
    (37, 20),
)

CROP_KEEPS = (0.25, 0.50, 0.75, 1.00)

ANCHORS = ((0.0, 0.0), (0.5, 0.5), (1.0, 1.0))

SCAN_ALL_RATIOS = True

RESIZE_SCALES = (0.25, 0.50, 0.75, 1.00, 1.50, 2.00)

MAIN_RATIO = (16, 9)
MAIN_SIZE = (640, 360)

FALLBACK_RATIO = (1, 1)
FALLBACK_SIZE = (512, 512)

JPEG_QUALITY = 95
WEBP_QUALITY = 90

FORMAT_EXTENSIONS = (
    ".png",
    ".jpg",
    ".jpeg",
    ".jpe",
    ".webp",
    ".bmp",
    ".dib",
    ".tif",
    ".tiff",
    ".gif",
    ".pbm",
    ".pgm",
    ".ppm",
    ".pnm",
    ".pam",
    ".pfm",
    ".xbm",
    ".jp2",
    ".j2k",
    ".avif",
    ".heic",
    ".heif",
    ".jxl",
    ".tga",
    ".pcx",
    ".qoi",
    ".sgi",
    ".dds",
    ".ras",
    ".sr",
    ".ico",
    ".icns",
    ".hdr",
    ".pic",
    ".exr",
)

TEXT = "LAB 1 - COMPUTER VISION"
FONT_PATH = None

DRAW_STYLE = {
    "base_size": (640, 360),
    "thickness": 2,
    "line": {"start": (32, 40), "end": (608, 40), "color": (255, 0, 0)},
    "circle": {"center": (160, 170), "radius": 65, "color": (0, 255, 0)},
    "rectangle": {"start": (320, 95), "end": (575, 245), "color": (0, 0, 255)},
    "text": {"origin": (32, 320), "font_scale": 0.8, "color": (255, 255, 255), "outline": (0, 0, 0)},
}
