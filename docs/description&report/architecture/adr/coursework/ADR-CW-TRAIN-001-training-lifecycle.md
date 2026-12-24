# ADR-CW-TRAIN-001 · Shared Training Engine, Full Resume and Lineage-aware Retraining

| Field | Value |
|---|---|
| Status | Accepted (infrastructure) |
| Date | 2026-12-20 |
| Subproject | Coursework |
| Scope | `src/coursework/src/coursework_cv/{domain,application,infrastructure,presentation}` |
| Verification | Synthetic models/datasets only |

## Context

Training, resume and retraining had no implementation: `infrastructure/training/` held only `__init__.py`, `ExperimentPipeline` raised `NotImplementedError_`, and there was no run-level artifact store. Every execution mode needed the same loop, the same checkpoint discipline and the same protection against test leakage, but nothing existed to reuse.

## Decision

1. **One engine.** `infrastructure/training/trainer.py::TorchTrainingEngine` owns the only training loop. Execution modes only prepare initial state before the loop:
   - `RESUME_TRAINING` restores full state via `resume.py`.
   - `WARM_START_RETRAINING` / `FINE_TUNING` load parent weights via `strategies.py`.
   - `INITIAL_TRAINING` / `RETRAIN_FROM_SCRATCH` start fresh.
2. **Full-state checkpoints.** `checkpoints.py` persists model, optimizer, scheduler, scaler, epoch, global step, best metric, early-stopping state, Python/NumPy/Torch RNG and an identity block. Writes are atomic and verified by round-trip before publication.
3. **Retraining is a new run.** `application/experiment_pipeline.py::retrain` creates a new run, records lineage and never mutates the parent. `infrastructure/training/retraining.py` defines mode semantics (`MODE_SEMANTICS`) so a mode cannot be confused with resume.
4. **Resume is not retraining.** Resume keeps the run ID and continues epoch N+1; retraining always resets optimizer, scheduler, early stopping and step counters.
5. **Protection is reused.** `application/protection.py::ensure_gold_train_only` fails closed for train, resume and retrain; no second mechanism was introduced.
6. **Runs are hierarchical.** `infrastructure/storage/run_store.py` manages `artifacts/runs/<task>/<model_id>/<experiment_id>/<run_id>/` with atomic metadata writes and exclusive run locks.

## Consequences

- Infrastructure is testable without downloading weights or using real data.
- Real model adapters (SMP, transformers, MiDaS, Depth-Anything) remain deferred: only a synthetic MLP exists.
- Exact mid-epoch resume is not claimed; resume is epoch-boundary and validated by an equivalence test.
- Bitwise reproducibility across MPS/CUDA is not claimed.
- Training requires PyTorch in the active interpreter; the coursework venv does not currently include it.

## Alternatives rejected

- Separate loops per mode (copy-paste drift, divergent checkpoint logic).
- Retraining in-place on the parent run (destroys provenance).
- `strict=False` weight loading by default (silently hides architecture mismatch).
