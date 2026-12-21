# Notebook Tests

- `test_notebook_contract.py` — shared structure, public facade, read-only default, no committed outputs and kernel metadata for all three EDA notebooks.
- Execution smoke tests live in `cityscapes/__tests__/test_notebook_smoke.py` and `kitti/__tests__/test_notebook_smoke.py`. Cityscapes uses a small fixture; KITTI requires `EDA_RUN_ID` pointing to a completed report.

Run from `src/coursework`: `python -m pytest notebook/eda/__tests__ notebook/eda/cityscapes/__tests__ notebook/eda/kitti/__tests__ -q --import-mode=importlib`. Set `EDA_RUN_ID=kitti-coursework-train-full53-v1-20261221` to execute KITTI smoke on the local artifact.
