# KITTI Depth · Processing

Notebook: [`proessing_kitti_dataset.ipynb`](proessing_kitti_dataset.ipynb)

Silver → Gold for monocular depth:

1. **Setup** — read-only session, load the Silver manifests.
2. **Task-specific processing** — inverse-depth normalization, valid mask, consistent scale.
3. **Augmentation (train only)** — flip/crop/photo-metric from config; image and depth mask stay aligned.
4. **Tensor & loader contract** — verify shape, dtype, range and the `(image, depth)` loader output.
5. **Write Gold** — `data/gold/kitti/train/` with manifest and checksums.
6. **Checks** — no leakage, no NaN, counts match Silver, summary.
