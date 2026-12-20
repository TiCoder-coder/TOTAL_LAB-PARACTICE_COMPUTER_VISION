# Preprocessing Notebooks

Turns Bronze records into **Silver**: canonical targets, geometry and normalization.
Parameters come from `src/config/processing.yaml`; nothing is hard-coded in the notebook.

## Layout

| Path | Dataset | Canonical target |
|---|---|---|
| [`kitti/`](kitti/) | KITTI Depth | depth in metres (`pixel / 256`), valid mask, clip range |
| [`cityscapes/`](cityscapes/) | Cityscapes | 34 ids → 19 trainIds, `ignore` = 255 |

## Flow of every notebook

1. **Setup** — read-only session, load the frozen Bronze train/test manifests.
2. **Decode & validate** — check format, matching sizes, drop broken records.
3. **Canonical target** — map labels / convert depth units.
4. **Geometry & normalization** — resize/crop to model size, mean/std. Augmentation is train-only.
5. **Write Silver** — `data/silver/<dataset>/train/` plus a reference manifest; Bronze is never overwritten.
6. **Validation report** — input/output counts, before/after samples, report under `artifacts/`.
