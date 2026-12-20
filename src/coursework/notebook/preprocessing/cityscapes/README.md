# Cityscapes Segmentation · Preprocessing

Notebook: [`preprocessing_cityscapes_dataset.ipynb`](preprocessing_cityscapes_dataset.ipynb)

Bronze → Silver for semantic segmentation:

1. **Setup** — read-only session, load the frozen Bronze manifests.
2. **Decode & validate** — pair `leftImg8bit` with `gtFine_labelIds`, check dimensions.
3. **Canonical target** — map the 34 raw ids to 19 trainIds, set `ignore` = 255.
4. **Geometry & normalization** — resize/crop to model size, image mean/std from
   `src/config/processing.yaml`. Augmentation is train-only and must transform image and mask together.
5. **Write Silver** — `data/silver/cityscapes/train/` with a reference manifest; Bronze untouched.
6. **Validation report** — counts in/out, class coverage, sample before/after, report to `artifacts/`.
