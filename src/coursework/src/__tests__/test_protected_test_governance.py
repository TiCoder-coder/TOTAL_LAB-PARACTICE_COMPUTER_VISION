"""Protected test set governance for training, resume and retraining."""

from __future__ import annotations

from pathlib import Path

import pytest

from coursework_cv.application.protection import ensure_gold_train_only
from coursework_cv.domain.errors import LeakageError
from coursework_cv.domain.policies import TrainingMode
from coursework_cv.infrastructure.training.synthetic import SyntheticHarness


@pytest.mark.parametrize(
    "gold_ref",
    [
        "data/gold/cityscapes/test/manifest.json",
        "data/gold/kitti/final_test/manifest.json",
        "data/gold/cityscapes/holdout/manifest.json",
        "data\\gold\\kitti\\test\\manifest.json",
    ],
)
def test_test_references_are_rejected(gold_ref: str) -> None:
    with pytest.raises(LeakageError, match="protected test"):
        ensure_gold_train_only(gold_ref)


@pytest.mark.parametrize("gold_ref", ["data/gold/cityscapes/train/manifest.json", "data/gold/kitti/train", "data/gold/synthetic"])
def test_train_references_are_accepted(gold_ref: str) -> None:
    ensure_gold_train_only(gold_ref)


def test_declared_non_train_split_is_rejected() -> None:
    with pytest.raises(LeakageError, match="requires split"):
        ensure_gold_train_only("data/gold/cityscapes/train", declared_split="validation")


def test_training_use_case_rejects_test_gold(tmp_path: Path) -> None:
    """A run whose Gold reference points at test data cannot be trained on."""
    from coursework_cv.application.experiment_pipeline import ExperimentPipeline
    from coursework_cv.domain.contracts import RunLineage, RunManifest
    from coursework_cv.domain.policies import Task
    from coursework_cv.infrastructure.storage.run_store import FileSystemRunStore
    from coursework_cv.infrastructure.training.checkpoints import TorchCheckpointStore
    from coursework_cv.infrastructure.training.device import TorchDeviceResolver
    from coursework_cv.infrastructure.training.trainer import TorchTrainingEngine

    runs_root = tmp_path / "runs"
    store = FileSystemRunStore(runs_root)
    store.create_run(
        RunManifest(
            run_id="run_leak",
            experiment_id="exp_leak",
            model_id="synthetic_mlp",
            task=Task.SEGMENTATION,
            training_mode=TrainingMode.INITIAL_TRAINING,
            dataset_id="synthetic",
            data_version="v1",
            gold_ref="data/gold/cityscapes/test/manifest.json",
            split_version="s",
            config_sha256="0" * 64,
            code_version="t",
            lineage=RunLineage(
                parent_run_id=None,
                parent_experiment_id=None,
                source_checkpoint_ref=None,
                source_checkpoint_sha256=None,
                initialization_mode="scratch",
            ),
        )
    )
    store.write_status("run_leak", "READY")
    pipeline = ExperimentPipeline(
        run_store=store,
        checkpoints=TorchCheckpointStore(store.run_dir),
        device=TorchDeviceResolver(),
        engine=TorchTrainingEngine(TorchDeviceResolver(), TorchCheckpointStore(store.run_dir)),
    )
    request = __import__("coursework_cv.domain.contracts", fromlist=["TrainingRequest"]).TrainingRequest(
        run_id="run_leak", training_mode=TrainingMode.INITIAL_TRAINING, epochs=1, batch_size=2, learning_rate=0.1
    )
    with pytest.raises(LeakageError):
        pipeline.train(request, execute=True)
