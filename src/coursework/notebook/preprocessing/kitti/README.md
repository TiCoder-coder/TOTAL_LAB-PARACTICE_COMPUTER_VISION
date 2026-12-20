# KITTI Depth · Preprocessing

Notebook: [`preprocessing_kitti_dataset.ipynb`](preprocessing_kitti_dataset.ipynb)

Bronze → Silver for monocular depth:

1. **Setup** — read-only session, load the frozen Bronze manifests.
2. **Decode & validate** — read RGB/depth pairs, check size match, drop broken records.
3. **Canonical target** — depth in metres (`pixel / 256`), valid mask (`> 0`), clip to the
   configured range.
4. **Geometry & normalization** — resize/crop to model size, image mean/std from
   `src/config/processing.yaml`. No augmentation beyond the train split.
5. **Write Silver** — `data/silver/kitti/train/` with a reference manifest; Bronze untouched.
6. **Validation report** — counts in/out, sample before/after, report saved to `artifacts/`.
