# EDA Notebooks

- **Motivation/Background**: Separate dataset EDA from Silver/Gold processing.
- **Purpose**: Describe notebook scopes and artifact consumption.
- **Overview Pipeline**: Approved CLI EDA produces reports; read-only notebooks present them.
- **Detailed Plan**: Layout, dataset scopes and notebook rules.
- **References**: [Cityscapes guide](cityscapes/README.md), [KITTI guide](kitti/README.md).
- **Created**: 2026-12-21T17:25:46+07:00
- **Last Updated**: 2026-12-21T17:25:46+07:00

---

Exploratory Data Analysis for each dataset **before** any Silver/Gold processing.
Notebooks are analysis-only: they read reports and render tables/figures. Cityscapes
uses the two official raw train roots per owner approval, independently of the
coursework split. Its overlap with coursework test is recorded in the report;
the resulting statistics are descriptive and are not fit statistics for training.
KITTI uses `splits/train/manifest.csv` to select 7,976 left-camera RGB/depth pairs
from raw; test is consulted only for split metadata. Its completed report and
notebook are under `artifacts/data_reports/kitti/`.

## Layout

| Path | Dataset | Focus |
|---|---|---|
| [`kitti/`](kitti/) | KITTI Depth | Train-only RGB/depth pairing, per-image depth and coverage, spatial maps, camera/sequence, duplicate diagnostics, examples and split sanity |
| [`cityscapes/`](cityscapes/) | Cityscapes | Two notebooks: RGB image EDA and gtFine annotation EDA on official train; gtFine V2 adds per-image/per-city class statistics and targeted examples |

## Rules

- Read-only session (`build_session(root)`); no heavy stage calls.
- Reuse artifacts under `artifacts/data_reports/<dataset>/` instead of recomputing metrics.
- Record findings that require an owner decision (dummy test labels, quarantine thresholds, input size).
- Committed notebooks carry no outputs.
