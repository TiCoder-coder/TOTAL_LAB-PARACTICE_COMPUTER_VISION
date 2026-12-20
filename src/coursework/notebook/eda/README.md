# EDA Notebooks

Exploratory Data Analysis for each dataset **before** any Silver/Gold processing.
Notebooks are analysis-only: they read Bronze manifests and reports, render tables and
figures, and never download data, train models or touch the protected final test.

## Layout

| Path | Dataset | Focus |
|---|---|---|
| [`kitti/`](kitti/) | KITTI Depth | RGB `image_02` ↔ depth ground-truth pairing, depth histogram, split sanity |
| [`cityscapes/`](cityscapes/) | Cityscapes | RGB ↔ `gtFine` label pairing, 19-class distribution, ignore ratio, split sanity |

## Rules

- Read-only session (`build_session(root)`); no heavy stage calls.
- Reuse artifacts under `artifacts/data_reports/<dataset>/` instead of recomputing metrics.
- Record findings that require an owner decision (dummy test labels, quarantine thresholds, input size).
- Committed notebooks carry no outputs.
