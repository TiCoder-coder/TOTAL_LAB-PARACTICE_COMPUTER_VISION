# Coursework — Traffic Scene Understanding

**English:** Traffic Scene Understanding via Semantic Segmentation and Monocular Depth Estimation
**Vietnamese:** Hiểu ngữ cảnh giao thông thông qua phân đoạn ngữ nghĩa và ước lượng độ sâu đơn mắt.

Methodology: **CRISP-DM** · **Clean Architecture** · **Medallion (Bronze–Silver–Gold)** · PyTorch training on terminal/GPU.

> **Current state:** WP00–WP02 implemented and tested (architecture foundation, bronze acquisition, integrity audit, protected 80:20 Train/Test split). Training lifecycle infrastructure (device management, shared trainer, full checkpoints, resume, retraining, lineage) is implemented and verified with **synthetic** models only.
> No EDA, preprocessing, processing, real model training, retraining or final-test evaluation has run.
> Owner decisions CONFIRM 01 and CONFIRM 03 are approved; the remaining decisions are pending.

---

## 1. Project overview

This coursework builds a traffic-scene understanding system for road imagery. Given a camera image of a street, the system learns two complementary outputs:

| Output | Task | What it means |
|---|---|---|
| Semantic segmentation | per-pixel class labels | road, sidewalk, car, sky, person, vegetation, … (19 Cityscapes train IDs, void = 255) |
| Monocular depth | per-pixel distance | metric depth in meters (KITTI LiDAR ground truth) or relative inverse depth (diagnostic) |

Both outputs are aligned back to the original image grid and can be fused into a single scene summary (far later work package).

**Input (X):** RGB traffic images from Cityscapes (`leftImg8bit`) for segmentation and KITTI (`image_02`) for depth, plus their labels/ground truth.

**Output (Y):**
- Segmentation: a class-index mask (19 classes + ignore) and metrics (mIoU, pixel accuracy, per-class IoU, Dice).
- Depth: a dense depth map in meters (or relative inverse depth) and metrics (AbsRel, RMSE, MAE, SILog, δ1–δ3).
- Around the models: a versioned data pipeline, a protected test split, full training checkpoints, resumable runs, lineage-aware retraining and HTML/notebook reports.

**Scope of the data pipeline:** Bronze (raw official layout + frozen split manifests) → Silver (canonical, decoded targets) → Gold (model-ready manifests and loaders). Silver and Gold are **Train only**; the protected Test split is isolated at Bronze.

---

## 2. Problem statement

Traffic scenes are cluttered: many classes, strong class imbalance (road and sky dominate; pedestrians and riders are rare), varying lighting, and depth that is only partially annotated by LiDAR. The coursework must answer:

1. How well can semantic segmentation and monocular depth be learned on a shared traffic dataset under a fair, reproducible protocol?
2. How do different training strategies (pretrained inference, frozen transfer learning, partial/full fine-tuning, from scratch) compare on the same protected split?
3. How can the final test set stay genuinely unseen while the team still iterates, resumes interrupted runs and retrains models?

The engineering constraint is as important as the modelling one: every run must be reproducible, resumable after interruption, traceable to its parent run, and physically unable to read the test split during training, tuning, model selection or retraining.

---

## 3. Main features

- **Medallion data pipeline** with a frozen, group-aware 80:20 split at Bronze.
- **Protected holdout test set**: fail-closed guards on every training, resume and retraining path.
- **Clean Architecture** package (`domain` / `application` / `infrastructure` / `presentation`) with enforced import boundaries.
- **One shared training engine** for every execution mode (initial, resume, scratch retrain, pretrained retrain, warm-start retrain, fine-tune).
- **Full-state checkpoints**: model, optimizer, scheduler, scaler, epoch, global step, best metric, early stopping and RNG states.
- **Resume training** at epoch boundaries with metric reconciliation and identity validation.
- **Lineage-aware retraining**: every retraining is a new run with parent references, never an in-place mutation.
- **GPU/accelerator management** for `auto`, `mps`, `cuda`, `cpu` with no silent fallback.
- **Run store** with hierarchical artifact layout, atomic metadata writes and exclusive run locks.
- **Experiment tracking on local artifacts**, metrics in CSV/JSONL plus summaries.
- **Read-only notebook facade**; notebooks visualize, they never train.
- **CLI** for data stages, device inspection, training, resuming, retraining, run inspection and comparison.

---

## 4. System architecture

### 4.1 Clean Architecture layers

| Layer | Responsibility | May import |
|---|---|---|
| `domain` | immutable contracts, policies, enums, typed errors | standard library only |
| `application` | use cases, ports (Protocols), protection guards | `domain` |
| `infrastructure` | PyTorch trainer, device, checkpoints, run store, dataset adapters, settings | `domain` (implements `application` ports structurally) |
| `presentation` | CLI, notebook facade, HTML reports | application-facing |
| `bootstrap.py` | composition root: loads settings, constructs adapters, wires use cases | all layers (the only place) |

### 4.2 Medallion data architecture

```
Bronze  raw official archives/layout + inventory + audit + frozen split (train/test)
  |     Test is isolated here and never moves forward.
Silver  canonical decoded targets (segmentation train IDs, metric depth + valid mask)   [Train only]
  |
Gold    model-ready manifests and loaders                                               [Train only]
  |
Training  train + internal validation (inside the 80% train pool) -> checkpoints -> lock
  |
Final evaluation  locked checkpoint + protected test (approval required)
```

### 4.3 Continue-train pipeline (training lifecycle)

One engine, one loop. A mode only changes the **initial state** before the loop:

| Mode | Run ID | Optimizer / scheduler | Epoch / step | Weight source |
|---|---|---|---|---|
| `INITIAL_TRAINING` | new | fresh | reset | scratch / approved pretrained |
| `RESUME_TRAINING` | same (+ new session) | restored | restored (continues at N+1) | own `last.pt` |
| `RETRAIN_FROM_SCRATCH` | new | fresh | reset | random init |
| `RETRAIN_FROM_PRETRAINED` | new | fresh | reset | verified pretrained weights |
| `WARM_START_RETRAINING` | new | fresh | reset | parent checkpoint |
| `FINE_TUNING` | new | fresh (param groups) | reset | approved checkpoint |

Rules that are enforced in code and tests:

- **Resume ≠ retraining.** Resume keeps the run ID and restores optimizer/scheduler/step. Retraining always creates a new run and resets them.
- **Parent runs are immutable.** A retraining never writes to the parent run or its checkpoints.
- **Checkpoints are atomic.** A failed write keeps the last valid checkpoint; a corrupted `last.pt` never destroys `best.pt`.
- **Test is never a signal.** It is rejected in training, resume, retraining, tuning, early stopping and checkpoint selection.
- **No silent device fallback.** An unavailable explicit backend raises a typed error.

A run directory looks like:

```
artifacts/runs/<task>/<model_id>/<experiment_id>/<run_id>/
├── checkpoints/   last.pt  best.pt  epoch_N.pt  locked_model.pt
├── metrics/       step_metrics.csv  epoch_metrics.csv  metrics.jsonl  summary.json
├── logs/  tensorboard/  figures/
├── run_manifest.json   # identity + lineage (parent, source checkpoint + sha256, init mode, reason, config/data versions)
└── status.json         # CREATED / READY / RUNNING / INTERRUPTED / FAILED / BLOCKED / COMPLETED / LOCKED
```

---

## 5. Folder structure

```
src/coursework/
├── README.md
├── pyproject.toml
├── environment/                 # platform record; lock files DEFERRED
├── commons/                     # JSON schemas, report templates, schema tests
├── data/                        # bronze / silver / gold (populate from the shared Drive)
├── artifacts/                   # acquired_weights, data_reports, runs, evaluations, demos
├── notebook/                    # read-only notebooks + tests
│   ├── eda/                     # cityscapes/, kitti/
│   ├── preprocessing/           # cityscapes/, kitti/
│   └── processing/              # cityscapes/, kitti/
├── scripts/                     # dataset acquisition helpers
├── __tests__/                   # root-level safety tests
└── src/
    ├── config/                  # declarative YAML (paths, datasets, split, processing, models, experiments, evaluation, demo)
    ├── __tests__/               # unit + integration tests
    └── coursework_cv/           # the Python package
        ├── domain/              # contracts.py, policies.py, errors.py (stdlib only)
        ├── application/         # ports.py, data_pipeline.py, experiment_pipeline.py, protection.py, ...
        ├── infrastructure/
        │   ├── datasets/        # acquisition, extraction, cityscapes, kitti, quality, splitter, pipeline
        │   ├── storage/         # paths, integrity, artifact_store, run_store
        │   ├── models/          # registry
        │   ├── training/        # device, trainer, losses, strategies, optimizers, checkpoints,
        │   │                    # resume, retraining, metrics_logger, callbacks, synthetic
        │   ├── eda/             # placeholder (WP03)
        │   ├── preprocessing/   # placeholder (WP05, Silver)
        │   ├── processing/      # placeholder (WP06, Gold)
        │   ├── evaluation/      # placeholder (WP10)
        │   ├── fusion/          # placeholder (WP11)
        │   └── settings.py
        ├── presentation/        # cli.py, notebook_api.py, html_visualize/
        └── bootstrap.py         # composition root
```

Architecture rules are enforced by `src/__tests__/test_architecture.py`: `domain` is stdlib-only, `application` never imports concrete adapters, `infrastructure` never imports `presentation`, and `bootstrap.py` is the only cross-layer wiring point.

---

## 6. Installation / Run / Test

### 6.1 Data setup (required before running data stages)

Official dataset sources:

- **Cityscapes** (semantic segmentation): https://www.cityscapes-dataset.com/downloads/
- **KITTI Depth Prediction** (monocular depth): https://www.cvlibs.net/datasets/kitti/eval_depth.php?benchmark=depth_prediction

You do **not** need to download from the official portals by hand. The prepared layers are shared here:

**Download link:** https://drive.google.com/drive/folders/1_ekYIL0Mu1UyYleM4grXzbi-xDSczz7e?usp=sharing

Steps:

1. Create the data folder in this directory (`src/coursework`):

   | OS | Command |
   |---|---|
   | macOS / Linux | `mkdir -p data` |
   | Windows (PowerShell / cmd) | `mkdir data` |

2. Open the Drive link and download the three folders: **`bronze/`**, **`silver/`** and **`gold/`**.

3. Place them directly inside `data/` so the result is:

   ```
   src/coursework/data/
   ├── bronze/    # cityscapes/ kitti/ raw, inventory, audit, splits
   ├── silver/    # canonical targets (Train only)
   └── gold/      # model-ready manifests (Train only)
   ```

4. Verify the layout:

   | OS | Command |
   |---|---|
   | macOS / Linux | `find data -maxdepth 2 -type d \| sort` |
   | Windows | `dir data` |

The official portals are still the authoritative source of the raw archives; the Drive copy is the prepared Bronze/Silver/Gold state of this project. Cityscapes downloads require an owner account on the official portal, which is why the prepared copy is shared.

### 6.2 Environment setup (all platforms)

Requirements: **Python 3.10+**, disk space for the data copy, and (optional) PyTorch for training.

**macOS (Apple Silicon: MPS accelerated)**

```bash
cd "/path/to/TOTAL_LAB&PRACTICE_COMPUTER_VISION/src/coursework"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[core,notebook,dev]"
pip install -e ".[ml]"          # PyTorch stack, when approved
export PYTHONPATH=src
```

**Linux (CUDA or CPU)**

```bash
cd "/path/to/TOTAL_LAB&PRACTICE_COMPUTER_VISION/src/coursework"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[core,notebook,dev]"
# NVIDIA GPU: install the CUDA build of PyTorch first, then:
pip install -e ".[ml]"
export PYTHONPATH=src
```

**Windows (PowerShell)**

```powershell
cd "C:\path\to\TOTAL_LAB&PRACTICE_COMPUTER_VISION\src\coursework"
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[core,notebook,dev]"
pip install -e ".[ml]"
$env:PYTHONPATH = "src"
```

**Windows (cmd)**

```bat
cd "C:\path\to\TOTAL_LAB&PRACTICE_COMPUTER_VISION\src\coursework"
py -3 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -e ".[core,notebook,dev]"
pip install -e ".[ml]"
set PYTHONPATH=src
```

Notes:

- iOS/iPadOS cannot run this stack; use **macOS** on Apple hardware instead.
- On Apple Silicon the trainer resolves `auto` to `mps`. On NVIDIA machines it resolves to `cuda`. If you explicitly request a backend that is unavailable, the command fails with a typed error instead of falling back to CPU.
- Paths containing `&` or spaces must be quoted.
- ML dependencies are installed only after the owner approves the dependency set (CONFIRM 09).

### 6.3 Run

```bash
# From src/coursework, with the environment active
python -m coursework_cv --root "$PWD" status
python -m coursework_cv --root "$PWD" config
python -m coursework_cv --root "$PWD" device --device auto
```

Data stages are gated by an approval ID:

```bash
python -m coursework_cv --root "$PWD" --approval AP-WP02 inventory --dataset kitti --execute
python -m coursework_cv --root "$PWD" --approval AP-WP02 audit     --dataset kitti --execute
python -m coursework_cv --root "$PWD" --approval AP-WP02 split     --dataset kitti --execute
python -m coursework_cv --root "$PWD" verify-split
```

Training and retraining are read-only previews unless both `--execute` and `--approval` are given:

```bash
python -m coursework_cv train   --run-id RUN_ID --epochs 5 --device mps --execute --approval AP-01
python -m coursework_cv train   --run-id RUN_ID --resume latest --device mps --execute --approval AP-01
python -m coursework_cv retrain --from-run PARENT --init checkpoint --checkpoint best \
        --experiment-id EXP2 --new-run-id CHILD --execute --approval AP-01
python -m coursework_cv status-run --run-id RUN_ID
python -m coursework_cv checkpoints --run-id RUN_ID
python -m coursework_cv compare --left RUN_A --right RUN_B
```

CLI state:

| Command | State |
|---|---|
| `status`, `config`, `device`, `status-run`, `checkpoints`, `compare` | Implemented (read-only) |
| `acquire`, `extract`, `inventory`, `audit`, `split`, `verify-split` | Implemented (approval gated) |
| `train`, `retrain` | Implemented (preview by default; `--execute --approval` to run) |
| `eda`, `silver`, `gold`, `prepare`, `lock`, `evaluate`, `demo`, `report` | Registered; exit code 3 (NOT_IMPLEMENTED) with the owning work package |

Exit codes: `0` ok · `2` configuration error · `3` not implemented · `4` blocked / approval required · `5` usage.

### 6.4 Test

```bash
cd src/coursework
PYTHONPATH=src python -m pytest src/__tests__ -q          # unit + integration
PYTHONPATH=src python -m pytest __tests__ commons/__tests__ notebook/__tests__ -q
```

Training tests use tiny synthetic models and tensors. They never download weights and never touch a real dataset.

---

## 7. Example input → output

**Input:** one Bronze sample (Cityscapes `leftImg8bit/train/<city>/<file>.png` + `gtFine/train/<city>/<file>_labelIds.png`) during training; a batch is `(images: float tensor [B,3,H,W], targets: int64 mask [B,H,W])`.

**Output:** logits `[B,19,H,W]` → argmax mask `[B,H,W]` with 19 classes and `255` ignored.

**CLI example (real output):**

```console
$ python -m coursework_cv --root . device --device auto
{
  "python_version": "3.10.11",
  "torch_version": "2.14.1",
  "platform": "macOS-27.3-arm64-arm-64bit",
  "machine": "arm64",
  "requested": "auto",
  "effective": "mps",
  "available": ["cpu", "mps"],
  "precision": "float32",
  "known_limitations": [
    "float64 is not supported on MPS; use float32",
    "some reduction/index ops fall back to CPU internally",
    "bitwise reproducibility across backends is not guaranteed"
  ]
}
```

**Training preview (no execution):**

```console
$ python -m coursework_cv --root . train --run-id run_x --resume latest
{"preview": "train", "request": "TrainingRequest(run_id='run_x', training_mode=RESUME_TRAINING, ...)", "execute": false, "requires": "--execute --approval"}
```

**Run manifest snippet after a warm-start retraining:**

```json
{
  "run_id": "child_run",
  "experiment_id": "exp_child",
  "training_mode": "WARM_START_RETRAINING",
  "gold_ref": "data/gold/synthetic/v2",
  "lineage": {
    "parent_run_id": "parent_run",
    "source_checkpoint_ref": "parent_run/best.pt",
    "source_checkpoint_sha256": "<sha256>",
    "initialization_mode": "checkpoint",
    "retrain_reason": "new-gold-version"
  }
}
```

---

## 8. Results

No real model results exist yet. Nothing below is a benchmark claim.

| Item | Status | Evidence |
|---|---|---|
| Data pipeline (acquire → inventory → audit → split → verify) | VERIFIED on pruned datasets | `verify-split` passes for the frozen manifests |
| KITTI working subset | ~9,970 samples (41 drives) after size optimization | split manifests, 80:20 |
| Cityscapes working subset | 4,500 samples (3,607 train / 893 test) | split manifests, 80:20 |
| Semantic segmentation metrics (mIoU, …) | NOT_RUN | no trained model |
| Depth metrics (AbsRel, RMSE, SILog, δ) | NOT_RUN | no trained model |
| Training infrastructure | VERIFIED (synthetic only) | 213 tests in `src/__tests__`, 27 in the other scopes |
| Resume equivalence | VERIFIED on CPU | split-and-resume matches continuous training within `atol=1e-5` |
| Retraining scenarios (scratch, warm-start, new data ref) | VERIFIED | parent run unchanged, new run with lineage |
| Protected test rejection | VERIFIED | train, resume and retrain all reject test references |
| Corrupted checkpoint recovery | VERIFIED | `best.pt` survives a corrupted `last.pt` |
| MPS smoke test | VERIFIED on Apple Silicon | one epoch + checkpoint round-trip on `mps` |

---

## 9. Limitations

- No real dataset EDA, preprocessing, processing or model training has been executed.
- Real model adapters (SMP, transformers, MiDaS, Depth-Anything) are not wired; only a synthetic MLP exists for infrastructure verification.
- Checkpoint revisions and hashes of pretrained models remain `unverified` until WP07.
- Resume is epoch-boundary only; exact mid-epoch resume (batch position, worker/sampler state) is not implemented.
- Bitwise reproducibility across MPS/CUDA is not claimed; resume equivalence is verified on deterministic CPU fixtures.
- Mixed precision (AMP) is disabled until verified per backend.
- The project virtualenv may not include PyTorch; install the `ml` extra or use an interpreter that has it. PyTorch is a hard requirement to run training.
- Lock files are not resolved yet; dependency pins await owner approval.
- Cityscapes official download requires an owner account; the shared Drive copy avoids it.
- Near-duplicate detection beyond exact duplicates is not implemented.
- Only manual, CLI-triggered retraining exists; no scheduled or automatic retraining.

---

## 10. Future improvements

- Implement Silver/Gold adapters (`infrastructure/preprocessing`, `infrastructure/processing`) and wire `DataPipeline`.
- Implement EDA adapters under `infrastructure/eda` and expose them read-only in notebooks.
- Wire real model adapters and the model registry into the trainer (WP07/WP09).
- Add task metrics (mIoU, per-class IoU, AbsRel, SILog, δ) to the metrics logger.
- Add TensorBoard event logging and HTML training reports.
- Exact mid-epoch resume with sampler/worker state.
- Verified AMP support per backend.
- Automatic retraining triggers (deferred; only manual CLI retraining for the coursework).
- Locked-checkpoint evaluation protocol (WP10) and semantic-depth fusion demo (WP11).
- Dependency lock files for CPU and accelerated platforms.
- CI workflow running the full test suite.

---

## 11. Troubleshooting

- `ModuleNotFoundError: coursework_cv` → run from `src/coursework` with `PYTHONPATH=src` or install with `pip install -e .`.
- `error: coursework root does not exist` → pass `--root` as the absolute coursework path, quoted.
- `BLOCKED: stage ... owner decision is pending` → the owner must approve the decision; the code never self-approves.
- `DeviceError: requested device 'mps' is unavailable` → the backend is not present on this machine; check `python -m coursework_cv device`.
- `LeakageError: gold reference points at protected test data` → a training command was given a test-scoped Gold path; use the Train Gold manifest.
- `RunLockError: run ... is locked` → another process owns the run; wait for it or remove a stale lock only if its process is dead.
