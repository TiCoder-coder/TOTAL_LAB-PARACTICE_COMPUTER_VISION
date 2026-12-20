"""Domain contract and policy tests (no external libraries)."""

from __future__ import annotations

import pytest

from coursework_cv.domain.contracts import ArtifactRef, ModelSpec, SampleRecord, StageResult, TransformTrace
from coursework_cv.domain.errors import ProtocolError, StageError
from coursework_cv.domain.policies import (
    DepthKind,
    Stage,
    StageStatus,
    Task,
    validate_segmentation_id,
    validate_split_assignment,
    validate_transition,
)

DIGEST = "a" * 64


def test_artifact_ref_valid() -> None:
    ref = ArtifactRef(kind="report", artifact_id="split_v001", schema_version="1.0.0", relative_path="artifacts/data_reports/x.json", sha256=DIGEST)
    assert ref.parent_ids == ()


@pytest.mark.parametrize("bad", ["not-a-hash", "A" * 64, "a" * 63])
def test_artifact_ref_rejects_bad_hash(bad: str) -> None:
    with pytest.raises(ProtocolError):
        ArtifactRef(kind="report", artifact_id="x", schema_version="1.0.0", relative_path="a/b.json", sha256=bad)


def test_artifact_ref_rejects_absolute_path() -> None:
    with pytest.raises(ProtocolError):
        ArtifactRef(kind="report", artifact_id="x", schema_version="1.0.0", relative_path="/abs/x.json", sha256=DIGEST)


def test_artifact_ref_rejects_traversal() -> None:
    with pytest.raises(ProtocolError):
        ArtifactRef(kind="report", artifact_id="x", schema_version="1.0.0", relative_path="a/../x.json", sha256=DIGEST)


def test_sample_record_valid() -> None:
    record = SampleRecord(
        sample_id="cityscapes:aachen:1:2",
        dataset_id="cityscapes",
        image_relpath="data/bronze/x.png",
        annotation_relpath="data/bronze/y.png",
        image_sha256=DIGEST,
        annotation_sha256=DIGEST,
        official_split="train",
        width=2048,
        height=1024,
        group_id="aachen",
    )
    assert record.camera_id is None


def test_sample_record_rejects_zero_shape() -> None:
    with pytest.raises(ProtocolError):
        SampleRecord(
            sample_id="s", dataset_id="kitti", image_relpath="a.png", annotation_relpath=None,
            image_sha256=DIGEST, annotation_sha256=None, official_split="train", width=0, height=10, group_id="d",
        )


@pytest.mark.parametrize("split", ["train", "validation", "test"])
def test_split_assignment_valid(split: str) -> None:
    validate_split_assignment(split)


def test_split_assignment_invalid() -> None:
    with pytest.raises(ProtocolError):
        validate_split_assignment("final")


@pytest.mark.parametrize("label", [0, 18, 255])
def test_segmentation_ids_valid(label: int) -> None:
    assert validate_segmentation_id(label) == label


@pytest.mark.parametrize("label", [-1, 19, 254, 256])
def test_segmentation_ids_invalid(label: int) -> None:
    with pytest.raises(ProtocolError):
        validate_segmentation_id(label)


@pytest.mark.parametrize(
    ("current", "target"),
    [
        (StageStatus.NOT_RUN, StageStatus.RUNNING),
        (StageStatus.RUNNING, StageStatus.SUCCESS),
        (StageStatus.RUNNING, StageStatus.FAILED),
        (StageStatus.RUNNING, StageStatus.BLOCKED),
        (StageStatus.FAILED, StageStatus.RUNNING),
    ],
)
def test_valid_transitions(current: StageStatus, target: StageStatus) -> None:
    assert validate_transition(current, target) is target


@pytest.mark.parametrize(
    ("current", "target"),
    [
        (StageStatus.NOT_RUN, StageStatus.SUCCESS),
        (StageStatus.SUCCESS, StageStatus.RUNNING),
        (StageStatus.BLOCKED, StageStatus.SUCCESS),
        (StageStatus.QUARANTINED, StageStatus.RUNNING),
    ],
)
def test_invalid_transitions(current: StageStatus, target: StageStatus) -> None:
    with pytest.raises(StageError):
        validate_transition(current, target)


def test_stage_result_success_cannot_carry_error() -> None:
    with pytest.raises(ProtocolError):
        StageResult(status=StageStatus.SUCCESS, stage=Stage.SPLIT, run_id="r1", error_code="LEAKAGE_ERROR")


def test_stage_result_transition_returns_copy() -> None:
    result = StageResult(status=StageStatus.NOT_RUN, stage=Stage.SPLIT, run_id="r1")
    running = result.transition(StageStatus.RUNNING)
    assert running.status is StageStatus.RUNNING
    assert result.status is StageStatus.NOT_RUN


def test_model_spec_depth_requires_depth_kind() -> None:
    with pytest.raises(ProtocolError):
        ModelSpec(model_id="depth_x", task=Task.DEPTH, provider="p", revision="r", checkpoint_id="c", output_kind="class_logits")
    spec = ModelSpec(model_id="depth_x", task=Task.DEPTH, provider="p", revision="r", checkpoint_id="c", output_kind=DepthKind.METRIC_M.value)
    assert spec.output_kind == "metric_m"


def test_transform_trace_rejects_negative_padding() -> None:
    with pytest.raises(ProtocolError):
        TransformTrace(origin_hw=(10, 10), resized_hw=(10, 10), padding_ltrb=(-1, 0, 0, 0))
