# EDA Notebooks

- **Motivation/Background**: Separate dataset EDA from Silver/Gold processing.
- **Purpose**: Describe notebook scopes and artifact consumption.
- **Overview Pipeline**: Approved CLI / `NotebookSession.eda(...)` → dataset adapter `.py` → immutable run artifacts → read-only notebook `eda_report()` → HTML/tables/figures.
- **References**: [Cityscapes guide](cityscapes/README.md), [KITTI guide](kitti/README.md).

Exploratory Data Analysis runs before Silver/Gold processing. Computation stays in
`coursework_cv/infrastructure/eda/`; approved EDA execution writes an immutable report
under `artifacts/data_reports/<dataset>/<run_id>/`, and read-only notebooks consume it
through `eda_report()`. EDA never creates a coursework train/validation split:
validation is derived only after processing from eligible coursework-training data.

Cityscapes uses the two official raw train roots, independently of the coursework
split. Its overlap with coursework test is recorded in the report; these descriptive
statistics are not fit statistics for training. KITTI uses the frozen train manifest
to select left-camera RGB/depth pairs; test is consulted only for split metadata and
no test pixels are decoded.

## Layout

| Path | Dataset | Focus |
|---|---|---|
| [`kitti/`](kitti/) | KITTI Depth | Train-only RGB/depth pairing, per-image depth and coverage, spatial maps, camera/sequence, duplicate diagnostics, examples and outer split integrity |
| [`cityscapes/`](cityscapes/) | Cityscapes | RGB image and gtFine annotation statistics, examples and integrity |

## Rules

- Generate reports with approved CLI / `NotebookSession.eda(..., execute=True)`; notebooks themselves open a read-only session (`build_session(root)`).
- Never choose test data for EDA inputs; KITTI test is used only to verify split metadata.
- EDA only verifies the frozen outer train/test manifests; it must not create a validation split.
- EDA run directories are immutable. Use a new run ID for a fresh report.
- Committed notebooks carry no outputs.
