# KITTI Depth EDA adapter

`adapter.py` implements the `coursework_train` EDA scope. It reads only the
7,976 entries selected by `data/bronze/kitti/splits/train/manifest.csv` and
resolves RGB `image_02`, ground-truth depth `image_02`, and calibration from
`data/bronze/kitti/raw`. Test manifest metadata is used to verify sample and
drive isolation; test image/depth pixels are not decoded.

Depth is a 16-bit PNG: `raw > 0` is valid and metres = `raw / 256`. The exact
16-bit histogram provides percentiles without retaining all pixels in RAM.
`extended.py` adds per-image percentiles, a diagnostic 0–80 m window, native
valid-depth coverage on a normalized 32×16 grid, calibration intrinsics,
annotated-frame steps, and SHA-256/pHash duplicate diagnostics within train.
Near duplicates are review flags; no samples are excluded. The gallery shows
RGB, depth and a separate binary valid mask.
Inputs are hashed before and after execution. The adapter writes versioned
reports to `artifacts/data_reports/kitti/<run-id>/`, and the read facade checks
artifact checksums before returning the report to the notebook.
