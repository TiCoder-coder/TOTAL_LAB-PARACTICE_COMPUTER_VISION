# Coursework — Traffic Scene Understanding

**Research:** Traffic Scene Understanding via Semantic Segmentation and Monocular Depth Estimation
**Vietnamese:** Hiểu ngữ cảnh giao thông thông qua phân đoạn ngữ nghĩa và ước lượng độ sâu đơn mắt.

Methodology: CRISP-DM · Clean Architecture · Medallion (Bronze–Silver–Gold).

> Current state: **WP00–WP02 implemented and tested** (architecture foundation + bronze
> acquisition / integrity audit / protected 80:20 Train-Test split).
> No EDA, preprocessing, processing, model training or final-test evaluation has run.
> Owner decisions CONFIRM 01 and CONFIRM 03 are approved; the remaining decisions are pending.

## Plans (source of truth)

- Overview: `../../docs/plan/plan_overview/coursework/plan_overview.html`
- Detail: `../../docs/plan/plan_detail/coursework/plan_detail.html`

## Layout

```
src/coursework/
├── pyproject.toml / .gitignore
├── environment/            # platform record; lock files DEFERRED
├── commons/                # JSON schemas, report templates, schema tests
├── data/                   # bronze / silver / gold (empty placeholders only)
├── artifacts/              # weights, data_reports, runs, evaluations, demos
├── notebook/               # read-only presentation notebook + tests
├── src/config/             # 8 declarative YAML files + config tests
└── src/coursework_cv/       # the Python package
    ├── domain/             # contracts, policies, errors (stdlib only)
    ├── application/        # ports + use-case boundaries
    ├── infrastructure/     # settings, storage, deferred adapter packages
    ├── presentation/       # CLI, notebook facade, HTML visualization
    └── bootstrap.py        # composition root
```

## Architecture rules

- `domain` imports only the standard library.
- `application` imports `domain` and its own ports; never concrete adapters.
- `infrastructure` implements ports; never imports `presentation`.
- `presentation` talks to use cases through the facade.
- `bootstrap.py` is the only cross-layer wiring point.
- These rules are enforced by `src/__tests__/test_architecture.py`.

## Quick start (foundation only)

```bash
cd "/path/to/TOTAL_LAB&PRACTICE_COMPUTER_VISION/src/coursework"
export PYTHONPATH=src
python -m coursework_cv --root "$PWD" status
python -m coursework_cv --root "$PWD" config
python -m pytest -q
```

Paths containing `&` or spaces must be quoted.

## CLI

| Command | State |
|---|---|
| `status` | Implemented (read-only summary, pending decisions) |
| `config` | Implemented (validated digest) |
| `acquire` `extract` `inventory` `audit` `split` `verify-split` | Implemented (WP02); require `--execute` and an approval ID |
| `eda silver gold prepare train lock evaluate demo report` | Registered; exit code 3 (NOT_IMPLEMENTED) with the owning work package |

Exit codes: `0` ok, `2` configuration error, `3` not implemented, `4` blocked/approval required, `5` usage.

## Data acquisition and protected splitting (WP02)

### Official sources

| Dataset | Source | Access |
|---|---|---|
| Cityscapes (segmentation) | https://www.cityscapes-dataset.com/downloads/ | Official portal **login required** (`leftImg8bit_trainvaltest.zip`, `gtFine_trainvaltest.zip`) |
| KITTI Depth Prediction | https://www.cvlibs.net/datasets/kitti/eval_depth.php?benchmark=depth_prediction | Public official S3 endpoint, no login |

Cityscapes archives cannot be downloaded without an owner account. Place them in
`data/bronze/cityscapes/raw/` and rerun the pipeline; the downloader reuses any
existing valid archive. KITTI is fetched automatically from the official endpoint
(`data_depth_annotated.zip` for depth ground truth, `<drive>_sync.zip` for the RGB
`image_02` stream and calibration).

### Data directory (medallion)

```
data/
├── bronze/
│   ├── {cityscapes,kitti}/raw/              # original archives + extracted official layout
│   ├── {cityscapes,kitti}/splits/{train,test}/manifest.csv   # projection of the frozen split
│   └── metadata/
├── silver/{cityscapes,kitti}/train/         # structure only (Train only)
└── gold/{cityscapes,kitti}/train/           # structure only (Train only)
```

### Split policy

- Per dataset, independently: **80% Train / 20% Test**, no top-level validation set.
- Group-based: Cityscapes by `city`, KITTI by `drive`; exact-duplicate clusters stay together.
- Deterministic: seed `42`, ordering by seeded SHA-256 digest.
- Test is isolated at bronze; it never enters silver/gold, EDA, training or tuning.
- Canonical artifacts: `artifacts/data_reports/<dataset>/<data_version>/splits/<split_version>/`
  (`train.csv`, `test.csv`, `split_manifest.json`, `split_report.json`, `leakage_report.json`).

### Commands

```bash
export PYTHONPATH=src
PY=/path/to/venv/bin/python
$PY -m coursework_cv --root "$PWD" --approval AP-WP02 acquire  --dataset kitti --execute
$PY -m coursework_cv --root "$PWD" --approval AP-WP02 extract  --dataset kitti --execute
$PY -m coursework_cv --root "$PWD" --approval AP-WP02 inventory --dataset kitti --execute
$PY -m coursework_cv --root "$PWD" --approval AP-WP02 audit    --dataset kitti --execute
$PY -m coursework_cv --root "$PWD" --approval AP-WP02 split    --dataset kitti --execute
$PY -m coursework_cv --root "$PWD" verify-split
```

Recovery: interrupted archives resume from `*.part` via HTTP Range; a rerun
reuses a completed archive and reuses an already extracted directory.

Known limitations: Cityscapes awaits owner download; near-duplicate detection
beyond exact duplicates is not implemented in this work package.

## How to download KITTI (reproduce the Bronze dataset)

The KITTI Depth Prediction data is public and needs no login. Follow these steps to
rebuild exactly the layout used in this project.

### 1. Prerequisites

- Python 3.10+ and this repository's virtual environment (or `pip install PyYAML jsonschema Jinja2 certifi`).
- About **90 GB** free disk (the depth archive is ~14 GB; after the raw RGB streams are
  trimmed to `image_02` only, Bronze is ~65 GB).
- The script `scripts/acquire_kitti_raw.py` (already in this repository).

### 2. Install and activate the environment

| OS | Commands |
|---|---|
| **macOS / Linux** | `python3 -m venv venv`<br>`source venv/bin/activate`<br>`pip install -e .` (from `src/coursework`) |
| **Windows (PowerShell)** | `py -3 -m venv venv`<br>`.\venv\Scripts\Activate.ps1`<br>`pip install -e .` |
| **Windows (cmd)** | `py -3 -m venv venv`<br>`venv\Scripts\activate.bat`<br>`pip install -e .` |

### 3. Download the depth ground truth

| OS | Command |
|---|---|
| **macOS / Linux** | `curl -L -C - -o data/bronze/kitti/raw/data_depth_annotated.zip https://s3.eu-central-1.amazonaws.com/avg-kitti/data_depth_annotated.zip` |
| **Windows (PowerShell)** | `curl.exe -L -C - -o data/bronze/kitti/raw/data_depth_annotated.zip https://s3.eu-central-1.amazonaws.com/avg-kitti/data_depth_annotated.zip` |

Then extract it into `data/bronze/kitti/raw/data_depth_annotated/` (macOS/Linux:
`unzip data/bronze/kitti/raw/data_depth_annotated.zip -d data/bronze/kitti/raw/data_depth_annotated`;
Windows: `Expand-Archive data/bronze/kitti/raw/data_depth_annotated.zip data/bronze/kitti/raw/data_depth_annotated`).

### 4. Download the RGB streams and calibration (resumable)

This fetches each `<drive>_sync.zip` and the per-date `<date>_calib.zip`, keeps only the
`image_02` camera stream, and deletes the archives afterwards.

| OS | Command (from `src/coursework`) |
|---|---|
| **macOS / Linux** | `python scripts/acquire_kitti_raw.py --workers 4` |
| **Windows (PowerShell / cmd)** | `python scripts\acquire_kitti_raw.py --workers 4` |

Use `--keep-archives` if you want to keep the downloaded zip files.

### 5. Build inventory, audit and the protected split

| OS | Command |
|---|---|
| **macOS / Linux** | `PYTHONPATH=src python -m coursework_cv --root "$PWD" --approval AP-WP02 acquire --dataset kitti --execute`<br>`PYTHONPATH=src python -m coursework_cv --root "$PWD" --approval AP-WP02 inventory --dataset kitti --execute`<br>`PYTHONPATH=src python -m coursework_cv --root "$PWD" --approval AP-WP02 audit --dataset kitti --execute`<br>`PYTHONPATH=src python -m coursework_cv --root "$PWD" --approval AP-WP02 split --dataset kitti --execute`<br>`PYTHONPATH=src python -m coursework_cv --root "$PWD" verify-split` |
| **Windows (PowerShell)** | `$env:PYTHONPATH="src"`<br>`python -m coursework_cv --root "$PWD" --approval AP-WP02 acquire --dataset kitti --execute`<br>`python -m coursework_cv --root "$PWD" --approval AP-WP02 inventory --dataset kitti --execute`<br>`python -m coursework_cv --root "$PWD" --approval AP-WP02 audit --dataset kitti --execute`<br>`python -m coursework_cv --root "$PWD" --approval AP-WP02 split --dataset kitti --execute`<br>`python -m coursework_cv --root "$PWD" verify-split` |

### 6. Resulting layout (what you should end up with)

```
data/bronze/kitti/
├── raw/
│   ├── data_depth_annotated/{train,val}/<date>_drive_<drive>_sync/proj_depth/groundtruth/image_02/*.png
│   ├── <date>/calib_cam_to_cam.txt
│   └── <date>_drive_<drive>_sync/<date>/<date>_drive_<drive>_sync/image_02/{data/*.png,timestamps.txt}
└── splits/
    ├── train/manifest.csv
    └── test/manifest.csv
```

Small differences in nesting are tolerated: the scanner locates `image_02` and `calib_cam_to_cam.txt`
anywhere under `raw/`. The archive is resumable: re-running the commands continues from a partial file.

### 7. Reference counts (verified dataset)

151 drives · 47,889 RGB `image_02` frames · 46,375 depth frames (every depth frame has a matching RGB frame) · split 37,091 Train / 9,284 Test.

## Implementation coverage register

| Component (Plan Detail §1.3 / §2) | Status |
|---|---|
| `coursework_cv/__init__.py`, `__main__.py` | IMPLEMENTED |
| `bootstrap.py` (`build_session`) | IMPLEMENTED |
| `domain/contracts.py`, `policies.py`, `errors.py` | IMPLEMENTED |
| `application/ports.py` | IMPLEMENTED (Protocols) |
| `application/data_pipeline.py` | IMPLEMENTED (bronze acquire/audit/split dispatch) |
| `application/protection.py` | IMPLEMENTED (train-only and final-test guards) |
| `application/experiment_pipeline.py`, `evaluation_pipeline.py`, `scene_pipeline.py` | SCAFFOLDED (contracts raise typed errors) |
| `infrastructure/settings.py` | IMPLEMENTED |
| `infrastructure/storage/paths.py`, `integrity.py`, `artifact_store.py` | IMPLEMENTED (foundation ops) |
| `infrastructure/datasets/*` | IMPLEMENTED (acquisition, extraction, cityscapes, kitti, quality, splitter, pipeline) |
| `infrastructure/processing/*` | DEFERRED_TO_WP05–WP06 |
| `infrastructure/models/*` | DEFERRED_TO_WP07 |
| `infrastructure/training/*` | DEFERRED_TO_WP09 |
| `infrastructure/evaluation/*` | DEFERRED_TO_WP10 |
| `infrastructure/fusion/*` | DEFERRED_TO_WP11 |
| `presentation/cli.py` | IMPLEMENTED (status/config; future commands blocked) |
| `presentation/notebook_api.py` | IMPLEMENTED (facade, read-only default) |
| `presentation/html_visualize/tables.py`, `figures.py`, `reports.py` | IMPLEMENTED |
| `src/config/*.yaml` (8 files) | IMPLEMENTED (proposed values, owner pending) |
| `commons/schemas/*.json`, `commons/templates/*` | IMPLEMENTED |
| `environment/requirements-*.lock` | DEFERRED (needs approved dependency resolution) |
| Root `__tests__` integration/E2E suites (`test_pipeline_e2e`, `test_split_isolation`, `test_stage_idempotency`, `test_final_test_gate`) | DEFERRED_TO_WP04+ (only `test_foundation_safety.py` at WP01) |
| Notebook `test_notebook_smoke.py` | IMPLEMENTED (read-only smoke) |

## Known limitations

- No real dataset EDA, split, training or evaluation has been executed.
- Lock files are not resolved; the shared repository virtual environment is used.
- Model checkpoint revisions and hashes are `unverified` until WP07.
- `data/sliver` was already absent at WP01; only `data/silver` exists (no migration needed).

## Troubleshooting

- `ModuleNotFoundError: coursework_cv` → run from this directory with `PYTHONPATH=src` or install with `pip install -e .`.
- `error: coursework root does not exist` → pass `--root` as the absolute coursework path, quoted.
- `BLOCKED: stage ... owner decision is pending` → the owner must approve the decision before the stage can run; the skeleton never self-approves.
