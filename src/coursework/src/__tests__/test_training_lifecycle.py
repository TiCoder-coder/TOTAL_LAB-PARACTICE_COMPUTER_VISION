"""Training lifecycle: device, checkpoint, resume and retraining policies."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from coursework_cv.domain.contracts import RunLineage
from coursework_cv.domain.errors import DeviceError, RetrainingError, ResumeError
from coursework_cv.domain.policies import InitializationMode, TrainingMode, validate_run_transition, RunStatus
from coursework_cv.infrastructure.training.device import TorchDeviceResolver, available_devices
from coursework_cv.infrastructure.training.retraining import plan_retraining
from coursework_cv.infrastructure.training.resume import reconcile_metrics, validate_resume_identity
from coursework_cv.infrastructure.training.synthetic import SyntheticHarness
from coursework_cv.domain.contracts import RetrainingSpec


@pytest.fixture()
def harness(tmp_path: Path) -> SyntheticHarness:
    return SyntheticHarness(tmp_path / "runs")


def test_device_auto_resolves_and_reports_metadata() -> None:
    description = TorchDeviceResolver().resolve("auto")
    assert description["effective"] in available_devices()
    assert description["precision"] == "float32"
    for key in ("python_version", "torch_version", "platform", "requested", "effective", "known_limitations"):
        assert key in description


def test_device_explicit_cpu_always_available() -> None:
    assert TorchDeviceResolver().resolve("cpu")["effective"] == "cpu"


def test_device_unknown_backend_is_rejected() -> None:
    from coursework_cv.domain.errors import ProtocolError

    with pytest.raises(ProtocolError, match="unknown device"):
        TorchDeviceResolver().resolve("tpu")


def test_mps_synthetic_round_trip_when_available(harness: SyntheticHarness) -> None:
    if "mps" not in available_devices():
        pytest.skip("MPS backend not available")
    harness.create_run("run_mps")
    result = harness.engine.execute(harness.context(harness.request("run_mps", epochs=1, device="mps")))
    assert result.status.value == "SUCCESS"
    checkpoint = harness.checkpoints.load("run_mps", "last")
    assert checkpoint["identity"]["run_id"] == "run_mps"


def test_checkpoint_round_trip_contains_full_state(harness: SyntheticHarness) -> None:
    harness.create_run("run_full")
    harness.engine.execute(harness.context(harness.request("run_full", epochs=2)))
    payload = harness.checkpoints.load("run_full", "last")
    for key in ("model", "optimizer", "scheduler", "epoch", "global_step", "best_metric", "rng", "identity", "training_state", "early_stopping"):
        assert key in payload
    assert payload["epoch"] == 2
    assert payload["identity"]["gold_ref"] == "data/gold/synthetic/train"


def test_resume_equivalence_matches_continuous_run(harness: SyntheticHarness) -> None:
    """Scenario A vs B: split-and-resume must match the continuous run."""
    harness.create_run("run_cont")
    harness.engine.execute(harness.context(harness.request("run_cont", epochs=3)))

    harness.create_run("run_split")
    harness.engine.execute(harness.context(harness.request("run_split", epochs=1)))
    harness.engine.execute(
        harness.context(harness.request("run_split", TrainingMode.RESUME_TRAINING, epochs=3, checkpoint="last"))
    )

    cont = harness.checkpoints.load("run_cont", "last")
    split = harness.checkpoints.load("run_split", "last")
    assert split["epoch"] == cont["epoch"] == 3
    assert split["global_step"] == cont["global_step"]
    for name, tensor in cont["model"].items():
        torch = pytest.importorskip("torch")
        assert torch.allclose(split["model"][name], tensor, atol=1e-5), name


def test_resume_rejects_incompatible_identity() -> None:
    with pytest.raises(ResumeError, match="incompatible"):
        validate_resume_identity(
            {"run_id": "r1", "model_id": "m1", "task": "segmentation", "dataset_version": "v1", "gold_ref": "g", "split_version": "s", "num_classes": 19, "depth_kind": None},
            {"run_id": "r2", "model_id": "m1", "task": "segmentation", "dataset_version": "v1", "gold_ref": "g", "split_version": "s", "num_classes": 19, "depth_kind": None},
        )


def test_resume_metrics_reconciliation_rejects_lost_history() -> None:
    assert reconcile_metrics(5, 3) == 3
    with pytest.raises(ResumeError, match="behind"):
        reconcile_metrics(1, 3)


def test_corrupted_checkpoint_is_rejected(harness: SyntheticHarness) -> None:
    harness.create_run("run_corrupt")
    harness.engine.execute(harness.context(harness.request("run_corrupt", epochs=1)))
    last = harness.store.run_dir("run_corrupt") / "checkpoints" / "last.pt"
    last.write_bytes(b"not a checkpoint")
    with pytest.raises(Exception):
        harness.checkpoints.load("run_corrupt", "last")


def test_missing_checkpoint_is_rejected(harness: SyntheticHarness) -> None:
    harness.create_run("run_missing")
    with pytest.raises(Exception):
        harness.checkpoints.load("run_missing", "last")


def test_warm_start_requires_checkpoint_source() -> None:
    spec = RetrainingSpec(parent_run_id="parent", initialization_mode=InitializationMode.CHECKPOINT, experiment_id="exp2")
    plan = plan_retraining(spec, TrainingMode.WARM_START_RETRAINING, parent_experiment_id="exp1", parent_config_hash="a" * 64, current_config_hash="a" * 64, parent_dataset_version="v1", current_dataset_version="v1")
    assert plan.load_weights is True
    assert plan.keep_optimizer is False
    assert plan.keep_epoch is False
    assert plan.lineage.parent_run_id == "parent"
    assert plan.lineage.weight_inheritance is True


def test_scratch_retraining_has_no_weight_inheritance() -> None:
    spec = RetrainingSpec(parent_run_id="parent", initialization_mode=InitializationMode.SCRATCH, experiment_id="exp2")
    plan = plan_retraining(spec, TrainingMode.RETRAIN_FROM_SCRATCH, parent_experiment_id="exp1", parent_config_hash="b" * 64, current_config_hash="c" * 64, parent_dataset_version="v1", current_dataset_version="v2")
    assert plan.load_weights is False
    assert plan.lineage.weight_inheritance is False
    assert plan.lineage.previous_dataset_version == "v1"
    assert plan.lineage.current_dataset_version == "v2"


def test_retraining_mode_initialization_mismatch_is_rejected() -> None:
    spec = RetrainingSpec(parent_run_id="parent", initialization_mode=InitializationMode.SCRATCH, experiment_id="exp2")
    with pytest.raises(RetrainingError):
        plan_retraining(spec, TrainingMode.WARM_START_RETRAINING, parent_experiment_id="exp1", parent_config_hash="a" * 64, current_config_hash="a" * 64, parent_dataset_version="v1", current_dataset_version="v1")


def test_resume_is_not_a_retraining_mode() -> None:
    spec = RetrainingSpec(parent_run_id="parent", initialization_mode=InitializationMode.CHECKPOINT, experiment_id="exp2")
    with pytest.raises(RetrainingError):
        plan_retraining(spec, TrainingMode.RESUME_TRAINING, parent_experiment_id="exp1", parent_config_hash="a" * 64, current_config_hash="a" * 64, parent_dataset_version="v1", current_dataset_version="v1")


def test_run_status_transitions() -> None:
    assert validate_run_transition(RunStatus.READY, RunStatus.RUNNING) is RunStatus.RUNNING
    with pytest.raises(Exception):
        validate_run_transition(RunStatus.LOCKED, RunStatus.RUNNING)


def test_lineage_requires_source_for_weight_inheritance() -> None:
    with pytest.raises(Exception):
        RunLineage(parent_run_id="p", parent_experiment_id="e", source_checkpoint_ref=None, source_checkpoint_sha256=None, initialization_mode="checkpoint")
