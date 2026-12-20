# Cityscapes Segmentation · EDA

Notebook: [`eda_cityscapes_dataset.ipynb`](eda_cityscapes_dataset.ipynb)

Explores the Cityscapes Bronze layer before it becomes Silver:

1. **Inventory & pairing** — discovered samples, valid `leftImg8bit` ↔ `gtFine` pairs,
   quarantined records reconciled against the integrity report.
2. **Image & label statistics** — image size (2048×1024), `_labelIds.png` dtype, ignore/void
   ratio, images per city.
3. **Target distribution** — pixel histogram over the 19 trainIds (road, car, sky, …),
   highlighting rare classes.
4. **Split sanity** — the frozen 80:20 coursework split (grouped by city).
5. **Findings** — evidence-backed notes and owner decisions (e.g. dropping dummy test labels).

Inputs come from `data/bronze/cityscapes/splits/` and `artifacts/data_reports/cityscapes/`.
See the dataset download guide in [`coursework/README.md`](../../../README.md).
