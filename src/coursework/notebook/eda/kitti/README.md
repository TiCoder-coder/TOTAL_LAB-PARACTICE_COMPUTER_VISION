# KITTI Depth · EDA

Notebook: [`eda_kitti_dataset.ipynb`](eda_kitti_dataset.ipynb)

Reads a completed EDA report for the 7,976 rows of the frozen coursework train manifest.
RGB and depth come from `data/bronze/kitti/raw` using the paths in each manifest row.
Test is consulted only for split metadata; no test image/depth pixels are decoded.
The notebook opens a read-only session and renders the saved report; it does not
create a validation split and does not write artifacts when Run All is pressed.
KITTI `original_split=train/val` is source provenance, not coursework validation
membership. Validation is derived only after processing from eligible coursework
training data.

Generate a new report with approved CLI:
`python -m coursework_cv --root . eda --dataset kitti --scope coursework_train --run-id <new-run-id> --execute --approval kitti-full53-plan-v2-vien`
from `src/coursework` using Python 3.10, then set `EDA_RUN_ID` to open it. Without
`EDA_RUN_ID`, the notebook selects the newest `summary.json` under
`artifacts/data_reports/kitti/`. Run directories cannot be overwritten.
See the dataset download guide in [`coursework/README.md`](../../../README.md).
