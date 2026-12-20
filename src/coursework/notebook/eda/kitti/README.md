# KITTI Depth · EDA

Notebook: [`eda_kitti_dataset.ipynb`](eda_kitti_dataset.ipynb)

Explores the KITTI Depth Bronze layer before it becomes Silver:

1. **Inventory & pairing** — discovered samples, valid RGB/depth pairs, quarantined records
   (`invalid_records.csv`, `missing_pairs.csv`) reconciled against `bronze_inventory.json`.
2. **Image & label statistics** — image size, depth PNG dtype, per-drive frame counts.
3. **Target distribution** — depth histogram in metres (`pixel / 256`), valid-pixel ratio,
   min / max / percentiles.
4. **Split sanity** — the frozen 80:20 coursework split: unique samples, disjoint groups,
   no test leakage into silver/gold, ratio deviation within tolerance.
5. **Findings** — evidence-backed notes and owner decisions.

Inputs come from `data/bronze/kitti/splits/` and `artifacts/data_reports/kitti/`.
See the dataset download guide in [`coursework/README.md`](../../../README.md).
