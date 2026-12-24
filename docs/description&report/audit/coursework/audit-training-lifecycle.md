# Audit · Coursework Training Lifecycle (AS-IS → TO-BE)

Date: 2026-12-20 · Scope: training, checkpoint, resume, retraining, lineage, artifacts, CLI.

## AS-IS (measured before changes)

| Component | State | Evidence |
|---|---|---|
| `infrastructure/training/` | MISSING (only `__init__.py`) | file tree |
| `infrastructure/models/` | MISSING (only `__init__.py`) | file tree |
| `ExperimentPipeline` | SCAFFOLDED (`NotImplementedError_`) | `application/experiment_pipeline.py` |
| Run store | MISSING (`artifacts/runs/` absent) | `artifacts/` listing |
| Checkpoints | MISSING | no `.pt` handling anywhere |
| Resume | MISSING | no code |
| Retraining | MISSING | no code |
| Lineage | MISSING (schema had no lineage) | `run_manifest.schema.json` |
| Test protection | EXISTING (`ensure_train_only`, `ensure_final_test_access`) | `application/protection.py` |
| Device management | MISSING | no device code |
| CLI training | DEFERRED (`train`/`lock` → NOT_IMPLEMENTED) | `presentation/cli.py` |
| PyTorch in venv | MISSING | `venv/bin/pip list` (numpy only); system Python has torch 2.14.1 with MPS |

## TO-BE / final classification

| Component | Classification | Result |
|---|---|---|
| `domain/contracts.py` | EXISTING_NEEDS_UPDATE → done | ExperimentSpec, RunManifest, RunLineage, TrainingState, CheckpointRef, ResumeSpec, RetrainingSpec, TrainingRequest, MetricRecord |
| `domain/policies.py` | EXISTING_NEEDS_UPDATE → done | RunStatus, TrainingMode, InitializationMode, DeviceKind, run transition validation |
| `domain/errors.py` | EXISTING_NEEDS_UPDATE → done | Training/Checkpoint/Resume/Retraining/Lineage/Device/RunLock errors |
| `application/ports.py` | EXISTING_NEEDS_UPDATE → done | DeviceResolver, ModelFactory, TrainingEngine, RunStore, CheckpointStore, MetricsLogger |
| `application/experiment_pipeline.py` | MISSING → done | prepare, train, resume, retrain, inspect_run, compare_runs, lock |
| `application/protection.py` | EXISTING_COMPATIBLE → extended | `ensure_gold_train_only` |
| `infrastructure/training/*` | MISSING → done | device, trainer, losses, strategies, optimizers, schedulers, checkpoints, resume, retraining, metrics_logger, callbacks, synthetic |
| `infrastructure/storage/run_store.py` | MISSING → done | hierarchical runs, atomic metadata, locking |
| `infrastructure/models/registry.py` | MISSING → done | config-backed registry, no downloads |
| `presentation/cli.py` | EXISTING_NEEDS_UPDATE → done | device, train, retrain, status-run, checkpoints, compare |
| `src/config/experiments.yaml` | EXISTING_NEEDS_UPDATE → done | `training_lifecycle` block |
| `commons/schemas/run_manifest.schema.json` | EXISTING_NEEDS_UPDATE → done | training_mode, run_status, lineage (backward compatible) |

## Conflicts / blocks

- **PyTorch missing from the project venv** (BLOCKED for running training inside it; the shared system interpreter provides torch 2.14.1 with MPS).
- Notebook typo `proessing` was left untouched: unrelated to training refactoring and referenced by existing notebooks/tests.
- Real model adapters are DEFERRED: no authorized weights, and downloading them is prohibited in this task.

## Verification

- `pytest src/__tests__`: 213 passed.
- `pytest __tests__ commons/__tests__ notebook/__tests__`: 27 passed.
- Synthetic CPU training, MPS smoke (when available), resume equivalence, retraining scenarios C–E, protected-test rejection (F), corrupted checkpoint recovery (G) all pass.
- Real dataset training / retraining / fine-tuning / final test evaluation: NOT_RUN (prohibited).
