"""JSON schema validation tests for commons/schemas."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

jsonschema = pytest.importorskip("jsonschema")
from jsonschema import Draft202012Validator, FormatChecker, RefResolver  # noqa: E402

SCHEMAS = Path(__file__).resolve().parents[1] / "schemas"


def _load(name: str) -> dict:
    return json.loads((SCHEMAS / name).read_text(encoding="utf-8"))


def _validator(name: str) -> Draft202012Validator:
    schema = _load(name)
    store = {f"https://coursework.local/schemas/{n}": _load(n) for n in ("manifest.schema.json", "run_manifest.schema.json", "metrics.schema.json")}
    resolver = RefResolver(base_uri=f"https://coursework.local/schemas/{name}", referrer=schema, store=store)
    return Draft202012Validator(schema, resolver=resolver, format_checker=FormatChecker())


DIGEST = "b" * 64
ARTIFACT_REF = {
    "kind": "report",
    "artifact_id": "split_v001",
    "schema_version": "1.0.0",
    "relative_path": "artifacts/data_reports/split.json",
    "sha256": DIGEST,
    "parent_ids": [],
}

VALID_MANIFEST = {
    "schema_version": "1.0.0",
    "artifact_id": "cityscapes_fine_v001",
    "kind": "dataset",
    "layer": "bronze",
    "dataset_id": "cityscapes",
    "data_version": "cityscapes_fine_v001",
    "parent_ids": [],
    "files": [{"relative_path": "leftImg8bit/aachen/x.png", "sha256": DIGEST, "bytes": 10}],
    "created_at": "2026-12-19T12:00:00Z",
    "config_sha256": DIGEST,
}

VALID_RUN = {
    "schema_version": "1.0.0",
    "run_id": "run_001",
    "stage": "split",
    "status": "SUCCESS",
    "execution_mode": "approved",
    "approval_id": "AP-01",
    "input_refs": [ARTIFACT_REF],
    "output_refs": [ARTIFACT_REF],
    "error_code": None,
    "warnings": [],
    "config_sha256": DIGEST,
    "code_version": {"git_commit_or_dirty_digest": "dirty:abc"},
    "started_at": "2026-12-19T12:00:00Z",
    "finished_at": "2026-12-19T12:01:00Z",
    "elapsed_seconds": 60.0,
}

VALID_METRICS = {
    "schema_version": "1.0.0",
    "protocol_id": "semantic_primary_v1",
    "task": "segmentation",
    "status": "NOT_RUN",
    "sample_count": 0,
    "metrics": {"mIoU": None, "pixel_accuracy": None},
    "per_class": [],
    "limitations": ["not evaluated yet"],
}


@pytest.mark.parametrize(
    ("name", "payload"),
    [
        ("manifest.schema.json", VALID_MANIFEST),
        ("run_manifest.schema.json", VALID_RUN),
        ("metrics.schema.json", VALID_METRICS),
    ],
)
def test_positive_examples(name: str, payload: dict) -> None:
    _validator(name).validate(payload)


@pytest.mark.parametrize(
    ("name", "payload", "field"),
    [
        ("manifest.schema.json", VALID_MANIFEST, "files"),
        ("run_manifest.schema.json", VALID_RUN, "config_sha256"),
        ("metrics.schema.json", VALID_METRICS, "protocol_id"),
    ],
)
def test_missing_required_field_is_rejected(name: str, payload: dict, field: str) -> None:
    broken = dict(payload)
    broken.pop(field)
    with pytest.raises(jsonschema.ValidationError):
        _validator(name).validate(broken)


def test_success_run_cannot_carry_error_code() -> None:
    broken = dict(VALID_RUN, error_code="LEAKAGE_ERROR")
    with pytest.raises(jsonschema.ValidationError):
        _validator("run_manifest.schema.json").validate(broken)


def test_approved_run_requires_approval_id() -> None:
    broken = dict(VALID_RUN, approval_id=None)
    with pytest.raises(jsonschema.ValidationError):
        _validator("run_manifest.schema.json").validate(broken)


def test_manifest_rejects_absolute_file_path() -> None:
    broken = dict(VALID_MANIFEST, files=[{"relative_path": "/abs/x.png", "sha256": DIGEST, "bytes": 1}])
    with pytest.raises(jsonschema.ValidationError):
        _validator("manifest.schema.json").validate(broken)


def test_manifest_rejects_traversal_path() -> None:
    broken = dict(VALID_MANIFEST, files=[{"relative_path": "../x.png", "sha256": DIGEST, "bytes": 1}])
    with pytest.raises(jsonschema.ValidationError):
        _validator("manifest.schema.json").validate(broken)


def test_manifest_rejects_bad_hash() -> None:
    broken = dict(VALID_MANIFEST, config_sha256="XYZ")
    with pytest.raises(jsonschema.ValidationError):
        _validator("manifest.schema.json").validate(broken)


def test_metrics_reject_unknown_status() -> None:
    broken = dict(VALID_METRICS, status="DONE")
    with pytest.raises(jsonschema.ValidationError):
        _validator("metrics.schema.json").validate(broken)


def test_metrics_reject_out_of_range_iou() -> None:
    broken = dict(VALID_METRICS, metrics={"mIoU": 1.5})
    with pytest.raises(jsonschema.ValidationError):
        _validator("metrics.schema.json").validate(broken)
