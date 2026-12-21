# KITTI Depth · EDA

Notebook: [`eda_kitti_dataset.ipynb`](eda_kitti_dataset.ipynb)

Reads a completed EDA report for the 7,976 rows of the frozen coursework train manifest.
RGB and depth come from `data/bronze/kitti/raw` using the paths in each manifest row.
Test is consulted only for split metadata; no test image/depth pixels are decoded.

1. Inventory, pairing and integrity.
2. RGB dimensions and 16-bit depth coverage.
3. Exact depth percentiles and histogram in metres (`raw / 256`, valid when `raw > 0`).
4. Native and 0–80 m depth coverage per image; 32×16 normalized spatial coverage maps for both image sizes.
5. Camera intrinsics by date, annotated-frame spacing by drive, and train-only exact/near-duplicate diagnostics.
6. Deterministic RGB/depth/valid-mask examples, split sanity, and findings.

Run `python -m coursework_cv --root . eda --dataset kitti --scope coursework_train --run-id <new-run-id> --execute --approval kitti-full53-plan-v2-vien` from `src/coursework` with `.venv` active. Then run `python scripts/execute_kitti_eda_notebook.py --run-id <new-run-id>` with the same interpreter. The completed §5.3 report is at [`artifacts/data_reports/kitti/kitti-coursework-train-full53-v1-20261221/`](../../../artifacts/data_reports/kitti/kitti-coursework-train-full53-v1-20261221/). Use a fresh run ID; run directories cannot be overwritten. Earlier V1–V3 reports remain available.
See the dataset download guide in [`coursework/README.md`](../../../README.md).
