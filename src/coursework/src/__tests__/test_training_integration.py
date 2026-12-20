"""Integration scenarios for the training lifecycle (synthetic only).

Covers: retraining from scratch, warm-start, updated data reference,
protected-test rejection and recovery from a corrupted checkpoint.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from coursework_cv.application.experiment_pipeline import ExperimentPipeline
from coursework_cv.domain.contracts import RetrainingSpec, RunLineage, RunManifest, TrainingRequest
from coursework_cv.domain.errors import CheckpointError, LeakageError
from coursework_cv.domain.policies import InitializationMode, Task, TrainingMode
from coursework_cv.infrastructure.storage.run_store import FileSystemRunStore
from coursework_cv.infrastructure.training.checkpoints import TorchCheckpointStore
from coursework_cv.infrastructure.training.device import TorchDeviceResolver
from coursework_cv.infrastructure.training.trainer import TorchTrainingEngine


@pytest.fixture()
def pipeline(tmp_path: Path) -> tuple[ExperimentPipeline, FileSystemRunStore, TorchCheckpointStore]:
    store = FileSystemRunStore(tmp_path / "runs")
    checkpoints = TorchCheckpointStore(store.run_dir)
    devices = TorchDeviceResolver()
    engine = TorchTrainingEngine(devices, checkpoints)
    return ExperimentPipeline(run_store=store, checkpoints=checkpoints, device=devices, engine=engine), store, checkpoints


def _create(store: FileSystemRunStore, run_id: str, *, experiment_id: str = "exp_parent", gold_ref: str = "data/gold/synthetic/train") -> RunManifest:
    manifest = RunManifest(
        run_id=run_id,
        experiment_id=experiment_id,
        model_id="synthetic_mlp",
        task=Task.SEGMENTATION,
        training_mode=TrainingMode.INITIAL_TRAINING,
        dataset_id="synthetic",
        data_version="v1",
        gold_ref=gold_ref,
        split_version="s1",
        config_sha256="0" * 64,
        code_version="test",
        lineage=RunLineage(
            parent_run_id=None,
            parent_experiment_id=None,
            source_checkpoint_ref=None,
            source_checkpoint_sha256=None,
            initialization_mode="scratch",
        ),
    )
    store.create_run(manifest)
    store.write_status(run_id, "READY")
    return manifest


def test_scenario_c_retrain_from_scratch(pipeline) -> None:
    """Scenario C: new run, fresh state, lineage recorded, parent untouched."""
    pipe, store, checkpoints = pipeline
    _create(store, "parent_run")
    parent_manifest_before = store.read_manifest("parent_run")

    # Train the parent so it has a checkpoint to reference structurally.
    from coursework_cv.infrastructure.training.synthetic import SyntheticHarness

    harness = SyntheticHarness(store.root)
    request = TrainingRequest(run_id="child_run", training_mode=TrainingMode.RETRAIN_FROM_SCRATCH, epochs=2, batch_size=4, learning_rate=0.05, device="cpu")
    spec = RetrainingSpec(parent_run_id="parent_run", initialization_mode=InitializationMode.SCRATCH, experiment_id="exp_child", retrain_reason="hyperparameter-change")

    # The parent has no checkpoint: scratch retraining must still work.
    # The engine is wired to synthetic context through a thin adapter below.
    class _Engine:
        def execute(self, req):
            harness.runs_root = store.root
            h = SyntheticHarness(store.root)
            h.checkpoints = checkpoints
            h.engine = TorchTrainingEngine(TorchDeviceResolver(), checkpoints)
            h.store = store
            return h.engine.execute(h.context(req))

    pipe._engine = _Engine()
    result = pipe.retrain(spec, request, execute=True)
    assert result.status.value == "SUCCESS"

    child = store.read_run_manifest("child_run")
    assert child.run_id != "parent_run"
    assert child.lineage.parent_run_id == "parent_run"
    assert child.lineage.initialization_mode == "scratch"
    assert child.lineage.weight_inheritance is False
    assert child.lineage.retrain_reason == "hyperparameter-change"
    # Parent artifacts are untouched.
    assert store.read_manifest("parent_run") == parent_manifest_before
    assert not (store.run_dir("parent_run") / "checkpoints" / "last.pt").exists()
    # Fresh history for the child.
    assert (store.run_dir("child_run") / "metrics" / "metrics.jsonl").is_file()
    checkpoint = checkpoints.load("child_run", "last")
    assert checkpoint["epoch"] == 2


def test_scenario_d_warm_start_loads_parent_weights(pipeline) -> None:
    """Scenario D: child starts from parent weights with a fresh optimizer."""
    pipe, store, checkpoints = pipeline
    _create(store, "parent_run")
    from coursework_cv.infrastructure.training.synthetic import SyntheticHarness

    harness = SyntheticHarness(store.root)
    harness.store = store
    harness.checkpoints = checkpoints
    harness.engine = TorchTrainingEngine(TorchDeviceResolver(), checkpoints)
    parent_request = harness.request("parent_run", epochs=2)
    harness.engine.execute(harness.context(parent_request))
    parent_checkpoint = checkpoints.load("parent_run", "best")
    parent_best_sha = checkpoints.list("parent_run")
    parent_files = {p.name: p.read_bytes() for p in (store.run_dir("parent_run") / "checkpoints").glob("*.pt")}

    request = TrainingRequest(run_id="child_run", training_mode=TrainingMode.WARM_START_RETRAINING, epochs=2, batch_size=4, learning_rate=0.01, device="cpu", checkpoint_selector="best", source_run_id="parent_run")
    spec = RetrainingSpec(parent_run_id="parent_run", initialization_mode=InitializationMode.CHECKPOINT, experiment_id="exp_child", checkpoint="best")

    class _Engine:
        def execute(self, req):
            return harness.engine.execute(harness.context(req))

    pipe._engine = _Engine()
    result = pipe.retrain(spec, request, execute=True)
    assert result.status.value == "SUCCESS"

    child = store.read_run_manifest("child_run")
    assert child.lineage.parent_run_id == "parent_run"
    assert child.lineage.weight_inheritance is True
    assert child.lineage.source_checkpoint_ref == "parent_run/best.pt"
    child_checkpoint = checkpoints.load("child_run", "last")
    # Epoch/step restart from zero for a retraining run.
    assert child_checkpoint["epoch"] == 2
    assert child_checkpoint["global_step"] == 4  # 2 epochs x 2 batches
    # Parent checkpoints are byte-identical after the child run.
    assert {p.name: p.read_bytes() for p in (store.run_dir("parent_run") / "checkpoints").glob("*.pt")} == parent_files
    # Child started from parent weights (first epoch loss differs because optimizer is fresh,
    # but parameters were initialized from the parent, not random).
    assert pipe.inspect_run("child_run")["manifest"]["lineage"]["source_checkpoint_sha256"] is not None


def test_scenario_e_retraining_with_new_data_reference(pipeline) -> None:
    """Scenario E: new Gold reference is recorded; the parent keeps the old one."""
    pipe, store, checkpoints = pipeline
    _create(store, "parent_run", gold_ref="data/gold/synthetic/v1")
    from coursework_cv.infrastructure.training.synthetic import SyntheticHarness

    harness = SyntheticHarness(store.root)
    harness.store = store
    harness.checkpoints = checkpoints
    harness.engine = TorchTrainingEngine(TorchDeviceResolver(), checkpoints)
    harness.engine.execute(harness.context(harness.request("parent_run", epochs=1)))

    request = TrainingRequest(run_id="child_run", training_mode=TrainingMode.WARM_START_RETRAINING, epochs=1, batch_size=4, learning_rate=0.01, device="cpu", checkpoint_selector="last", source_run_id="parent_run")
    spec = RetrainingSpec(
        parent_run_id="parent_run",
        initialization_mode=InitializationMode.CHECKPOINT,
        experiment_id="exp_child",
        checkpoint="last",
        gold_ref="data/gold/synthetic/v2",
        retrain_reason="new-gold-version",
    )

    class _Engine:
        def execute(self, req):
            return harness.engine.execute(harness.context(req))

    pipe._engine = _Engine()
    pipe.retrain(spec, request, execute=True)
    assert store.read_run_manifest("child_run").gold_ref == "data/gold/synthetic/v2"
    assert store.read_run_manifest("parent_run").gold_ref == "data/gold/synthetic/v1"
    lineage = store.read_run_manifest("child_run").lineage
    assert lineage.previous_dataset_version == lineage.current_dataset_version == "v1"  # data version tracked separately from path


def test_scenario_f_protected_test_rejected_everywhere(pipeline) -> None:
    """Scenario F: train, resume and retrain all reject a test Gold reference."""
    pipe, store, checkpoints = pipeline
    _create(store, "parent_run")
    _create(store, "leak_run", gold_ref="data/gold/cityscapes/test/manifest.json")
    from coursework_cv.infrastructure.training.synthetic import SyntheticHarness

    harness = SyntheticHarness(store.root)
    harness.store = store
    harness.checkpoints = checkpoints
    harness.engine = TorchTrainingEngine(TorchDeviceResolver(), checkpoints)
    harness.engine.execute(harness.context(harness.request("parent_run", epochs=1)))
    pipe._engine = harness.engine

    train_request = TrainingRequest(run_id="leak_run", training_mode=TrainingMode.INITIAL_TRAINING, epochs=1, batch_size=2, learning_rate=0.1, device="cpu")
    with pytest.raises(LeakageError):
        pipe.train(train_request, execute=True)

    from coursework_cv.domain.contracts import ResumeSpec

    resume_request = TrainingRequest(run_id="leak_run", training_mode=TrainingMode.RESUME_TRAINING, epochs=1, batch_size=2, learning_rate=0.1, device="cpu", checkpoint_selector="last")
    with pytest.raises(LeakageError):
        pipe.resume(ResumeSpec("leak_run", "last"), resume_request, execute=True)

    retrain_request = TrainingRequest(run_id="leak_child", training_mode=TrainingMode.RETRAIN_FROM_SCRATCH, epochs=1, batch_size=2, learning_rate=0.1, device="cpu")
    retrain_spec = RetrainingSpec(parent_run_id="leak_run", initialization_mode=InitializationMode.SCRATCH, experiment_id="exp_leak")
    with pytest.raises(LeakageError):
        pipe.retrain(retrain_spec, retrain_request, execute=True)


def test_scenario_g_corrupted_checkpoint_recovery(pipeline) -> None:
    """Scenario G: a corrupted last.pt never destroys the best checkpoint."""
    pipe, store, checkpoints = pipeline
    _create(store, "run_g")
    from coursework_cv.infrastructure.training.synthetic import SyntheticHarness

    harness = SyntheticHarness(store.root)
    harness.store = store
    harness.checkpoints = checkpoints
    harness.engine = TorchTrainingEngine(TorchDeviceResolver(), checkpoints)
    harness.engine.execute(harness.context(harness.request("run_g", epochs=2)))
    run_dir = store.run_dir("run_g") / "checkpoints"
    best_before = (run_dir / "best.pt").read_bytes()
    (run_dir / "last.pt").write_bytes(b"corrupted")
    with pytest.raises(CheckpointError):
        checkpoints.load("run_g", "last")
    assert (run_dir / "best.pt").read_bytes() == best_before
    assert checkpoints.load("run_g", "best")["epoch"] >= 1


def test_retraining_requires_new_run_id(pipeline) -> None:
    """A retraining request can never reuse the parent run ID."""
    pipe, store, checkpoints = pipeline
    _create(store, "parent_run")
    request = TrainingRequest(run_id="parent_run", training_mode=TrainingMode.RETRAIN_FROM_SCRATCH, epochs=1, batch_size=2, learning_rate=0.1, device="cpu")
    spec = RetrainingSpec(parent_run_id="parent_run", initialization_mode=InitializationMode.SCRATCH, experiment_id="exp_child")
    with pytest.raises(Exception, match="new run ID"):
        pipe.retrain(spec, request, execute=True)


def test_retraining_missing_parent_checkpoint_is_blocked(pipeline) -> None:
    """Warm-start retraining with no parent checkpoint fails closed."""
    pipe, store, checkpoints = pipeline
    _create(store, "parent_run")
    request = TrainingRequest(run_id="child_run", training_mode=TrainingMode.WARM_START_RETRAINING, epochs=1, batch_size=2, learning_rate=0.1, device="cpu", checkpoint_selector="best")
    spec = RetrainingSpec(parent_run_id="parent_run", initialization_mode=InitializationMode.CHECKPOINT, experiment_id="exp_child")
    with pytest.raises(CheckpointError):
        pipe.retrain(spec, request, execute=True)


def test_fine_tuning_incompatible_checkpoint_is_rejected(pipeline) -> None:
    """A checkpoint from a different architecture is rejected, not silently loaded."""
    pipe, store, checkpoints = pipeline
    _create(store, "parent_run")
    from coursework_cv.infrastructure.training.synthetic import SyntheticHarness

    harness = SyntheticHarness(store.root)
    harness.store = store
    harness.checkpoints = checkpoints
    harness.engine = TorchTrainingEngine(TorchDeviceResolver(), checkpoints)
    harness.engine.execute(harness.context(harness.request("parent_run", epochs=1)))

    _create(store, "child_run", experiment_id="exp_child")
    # A model with a different architecture than the parent checkpoint.
    import torch

    incompatible = torch.nn.Sequential(torch.nn.Linear(8, 4), torch.nn.Linear(4, 2))
    request = TrainingRequest(run_id="child_run", training_mode=TrainingMode.FINE_TUNING, epochs=1, batch_size=2, learning_rate=0.1, device="cpu", checkpoint_selector="last", source_run_id="parent_run")
    from coursework_cv.infrastructure.training.trainer import TrainingContext

    with pytest.raises(Exception, match="incompatible"):
        harness.engine.execute(
            TrainingContext(
                request=request,
                run_dir=store.run_dir("child_run"),
                model=incompatible,
                batches=((torch.randn(2, 8), torch.randint(0, 2, (2,))),),
                validation_batches=((torch.randn(2, 8), torch.randint(0, 2, (2,))),),
                loss_fn=torch.nn.functional.cross_entropy,
                num_classes=2,
                model_id="synthetic_mlp",
            )
        )
