# Cityscapes Segmentation · Processing

Notebook: [`proessing_cityscapes_dataset.ipynb`](proessing_cityscapes_dataset.ipynb)

Silver → Gold for semantic segmentation:

1. **Setup** — read-only session, load the Silver manifests.
2. **Task-specific processing** — encode labels for the segmentation loss, compute class
   weights if the distribution is imbalanced.
3. **Augmentation (train only)** — flip/crop/photo-metric from config; image and mask stay in sync.
4. **Tensor & loader contract** — verify shape, dtype, range and the `(image, mask)` loader output.
5. **Write Gold** — `data/gold/cityscapes/train/` with manifest and checksums.
6. **Checks** — no leakage, no NaN, counts match Silver, summary.
