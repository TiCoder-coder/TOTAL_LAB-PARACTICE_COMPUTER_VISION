# Processing Notebooks

Turns **Silver** into **Gold**: task-specific transforms, train-only augmentation and the
loader contract that training consumes.

## Layout

| Path | Dataset | Processing |
|---|---|---|
| [`kitti/`](kitti/) | KITTI Depth | inverse-depth normalization, valid mask, scale consistency |
| [`cityscapes/`](cityscapes/) | Cityscapes | label encoding for segmentation loss, optional class weights |

## Flow of every notebook

1. **Setup** — read-only session, load the Silver manifests.
2. **Task-specific processing** — encode/normalize targets for the loss.
3. **Augmentation (train only)** — flip/crop/photo-metric per config; image and target stay in sync.
4. **Tensor & loader contract** — verify shape, dtype, range of sample batches and `(image, target)` pairs.
5. **Write Gold** — `data/gold/<dataset>/train/` with manifest and checksums.
6. **Checks** — no leakage, no NaN, sample counts match Silver, final summary.

> Note: folder is named `proessing/` (typo kept as created); it means *processing*.
