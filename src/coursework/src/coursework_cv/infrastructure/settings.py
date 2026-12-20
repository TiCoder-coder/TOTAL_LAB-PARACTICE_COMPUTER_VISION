"""YAML configuration loading and validation.

Foundation validation loads every configuration file, checks required keys,
types, enums and ranges, and records owner-decision status. Stage execution is
separately guarded: :meth:`Settings.require_decision` refuses to run a stage
whose owner decision is still pending.

The loader never executes YAML content and never fills defaults to bypass a
missing required value.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from ..domain.errors import ConfigError
from .storage.integrity import sha256_json
from .storage.paths import CONFIG_FILES, PathResolver

APPROVED = "approved"
PENDING = "pending"


def _as_mapping(name: str, value: Any) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ConfigError(f"{name} must be a mapping")
    return value


def _require_keys(name: str, mapping: dict[str, Any], keys: tuple[str, ...]) -> None:
    missing = [key for key in keys if key not in mapping]
    if missing:
        raise ConfigError(f"{name} is missing required keys: {missing}")


def _number(name: str, value: Any) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ConfigError(f"{name} must be a number")
    return float(value)


def _ratio(name: str, value: Any) -> float:
    number = _number(name, value)
    if not 0.0 < number < 1.0:
        raise ConfigError(f"{name} must be strictly between 0 and 1")
    return number


def _integer(name: str, value: Any) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ConfigError(f"{name} must be an integer")
    return value


def _string(name: str, value: Any) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ConfigError(f"{name} must be a non-empty string")
    return value


@dataclass(frozen=True)
class Settings:
    """Validated, root-resolved configuration."""

    root: Path
    config_dir: Path
    digest: str
    values: dict[str, dict[str, Any]] = field(default_factory=dict)
    decisions: dict[str, str] = field(default_factory=dict)

    def section(self, name: str) -> dict[str, Any]:
        """Return a validated configuration section by file stem."""

        try:
            return self.values[name]
        except KeyError as exc:
            raise ConfigError(f"unknown configuration section: {name}") from exc

    def unresolved(self) -> tuple[str, ...]:
        """Return stage names whose owner decision is not approved."""

        return tuple(stage for stage, status in self.decisions.items() if status != APPROVED)

    def require_decision(self, stage: str) -> None:
        """Guard execution of a stage that depends on an owner decision."""

        status = self.decisions.get(stage, PENDING)
        if status != APPROVED:
            raise ConfigError(
                f"stage '{stage}' is blocked: owner decision is {status}",
                context={"stage": stage, "decision_status": status},
            )


_Validator = Callable[[str, dict[str, Any]], None]


def _validate_paths(name: str, data: dict[str, Any]) -> None:
    _require_keys(
        name,
        data,
        ("bronze_root", "silver_root", "gold_root", "artifacts_root", "commons_root", "notebook_root", "config_root"),
    )
    for key in ("bronze_root", "silver_root", "gold_root", "artifacts_root", "commons_root", "notebook_root", "config_root"):
        value = _string(f"{name}.{key}", data[key])
        if Path(value).is_absolute():
            raise ConfigError(f"{name}.{key} must be relative to the coursework root")


def _validate_datasets(name: str, data: dict[str, Any]) -> None:
    _require_keys(name, data, ("datasets", "owner_decision", "decision_status"))
    datasets = _as_mapping(f"{name}.datasets", data["datasets"])
    for dataset_id, entry in datasets.items():
        entry = _as_mapping(f"{name}.datasets.{dataset_id}", entry)
        _require_keys(f"{name}.datasets.{dataset_id}", entry, ("version", "task", "license_status", "packages"))
        _string(f"{name}.datasets.{dataset_id}.version", entry["version"])
        task = _string(f"{name}.datasets.{dataset_id}.task", entry["task"])
        if task not in {"segmentation", "depth"}:
            raise ConfigError(f"{name}.datasets.{dataset_id}.task must be segmentation or depth")
        packages = entry["packages"]
        if not isinstance(packages, list) or not packages:
            raise ConfigError(f"{name}.datasets.{dataset_id}.packages must be a non-empty list")
        for index, package in enumerate(packages):
            where = f"{name}.datasets.{dataset_id}.packages[{index}]"
            package = _as_mapping(where, package)
            _require_keys(where, package, ("package_id", "filename", "role", "requires_auth", "verified"))
            _string(f"{where}.package_id", package["package_id"])
            _string(f"{where}.filename", package["filename"])
            _string(f"{where}.role", package["role"])
            if not isinstance(package["requires_auth"], bool):
                raise ConfigError(f"{where}.requires_auth must be a boolean")
            if not isinstance(package["verified"], bool):
                raise ConfigError(f"{where}.verified must be a boolean")
            url = package.get("url")
            if url is not None:
                _string(f"{where}.url", url)
                if not str(url).startswith("https://"):
                    raise ConfigError(f"{where}.url must use https")


def _validate_split(name: str, data: dict[str, Any]) -> None:
    _require_keys(
        name,
        data,
        ("train_ratio", "test_ratio", "seed", "split_version", "group_strategy", "owner_decision", "decision_status"),
    )
    train_ratio = _ratio(f"{name}.train_ratio", data["train_ratio"])
    test_ratio = _ratio(f"{name}.test_ratio", data["test_ratio"])
    if abs(train_ratio + test_ratio - 1.0) > 1e-9:
        raise ConfigError(f"{name}.train_ratio + test_ratio must equal 1.0")
    if data.get("final_test_protected") is not True:
        raise ConfigError(f"{name}.final_test_protected must be true")
    _string(f"{name}.split_version", data["split_version"])
    seed = _integer(f"{name}.seed", data["seed"])
    if seed < 0:
        raise ConfigError(f"{name}.seed must be non-negative")
    groups = _as_mapping(f"{name}.group_strategy", data["group_strategy"])
    _require_keys(f"{name}.group_strategy", groups, ("cityscapes", "kitti"))


def _validate_processing(name: str, data: dict[str, Any]) -> None:
    _require_keys(name, data, ("ignore_id", "depth_decode_divisor", "max_gt_depth_m", "owner_decision", "decision_status"))
    if _integer(f"{name}.ignore_id", data["ignore_id"]) != 255:
        raise ConfigError(f"{name}.ignore_id must be 255")
    if _integer(f"{name}.depth_decode_divisor", data["depth_decode_divisor"]) != 256:
        raise ConfigError(f"{name}.depth_decode_divisor must be 256")
    if _number(f"{name}.max_gt_depth_m", data["max_gt_depth_m"]) <= 0:
        raise ConfigError(f"{name}.max_gt_depth_m must be positive")


def _validate_models(name: str, data: dict[str, Any]) -> None:
    _require_keys(name, data, ("models", "owner_decision", "decision_status"))
    models = _as_mapping(f"{name}.models", data["models"])
    for model_id, entry in models.items():
        entry = _as_mapping(f"{name}.models.{model_id}", entry)
        _require_keys(f"{name}.models.{model_id}", entry, ("task", "provider", "revision", "output_kind"))
        task = _string(f"{name}.models.{model_id}.task", entry["task"])
        if task not in {"segmentation", "depth"}:
            raise ConfigError(f"{name}.models.{model_id}.task must be segmentation or depth")
        output_kind = _string(f"{name}.models.{model_id}.output_kind", entry["output_kind"])
        if task == "depth" and output_kind not in {"metric_m", "relative_inverse"}:
            raise ConfigError(f"{name}.models.{model_id}.output_kind is not a depth kind")


def _validate_experiments(name: str, data: dict[str, Any]) -> None:
    _require_keys(name, data, ("experiments", "owner_decision", "decision_status"))
    experiments = _as_mapping(f"{name}.experiments", data["experiments"])
    allowed_strategies = {"EXP-A", "EXP-B", "EXP-C", "EXP-D", "EXP-E"}
    for experiment_id, entry in experiments.items():
        entry = _as_mapping(f"{name}.experiments.{experiment_id}", entry)
        _require_keys(f"{name}.experiments.{experiment_id}", entry, ("model_id", "strategy", "task"))
        strategy = _string(f"{name}.experiments.{experiment_id}.strategy", entry["strategy"])
        if strategy not in allowed_strategies:
            raise ConfigError(f"{name}.experiments.{experiment_id}.strategy is unsupported: {strategy}")
    lifecycle = data.get("training_lifecycle")
    if lifecycle is not None:
        lifecycle = _as_mapping(f"{name}.training_lifecycle", lifecycle)
        device = _string(f"{name}.training_lifecycle.device", lifecycle.get("device", "auto"))
        if device not in {"auto", "mps", "cuda", "cpu"}:
            raise ConfigError(f"{name}.training_lifecycle.device must be auto, mps, cuda or cpu")
        policy = _as_mapping(f"{name}.training_lifecycle.checkpoint_policy", lifecycle.get("checkpoint_policy", {}))
        for key in ("save_last", "save_best"):
            if not isinstance(policy.get(key, True), bool):
                raise ConfigError(f"{name}.training_lifecycle.checkpoint_policy.{key} must be a boolean")
        if _integer(f"{name}.training_lifecycle.checkpoint_policy.periodic_every", policy.get("periodic_every", 0)) < 0:
            raise ConfigError(f"{name}.training_lifecycle.checkpoint_policy.periodic_every must be non-negative")
        retraining = _as_mapping(f"{name}.training_lifecycle.retraining", lifecycle.get("retraining", {}))
        modes = retraining.get("modes", [])
        if not isinstance(modes, list) or any(mode not in {"scratch", "checkpoint", "pretrained"} for mode in modes):
            raise ConfigError(f"{name}.training_lifecycle.retraining.modes must list scratch/checkpoint/pretrained")
        if retraining.get("require_new_run_id") is not True:
            raise ConfigError(f"{name}.training_lifecycle.retraining.require_new_run_id must be true")
        if retraining.get("partial_weight_loading") is not False:
            raise ConfigError(f"{name}.training_lifecycle.retraining.partial_weight_loading must be false by default")


def _validate_evaluation(name: str, data: dict[str, Any]) -> None:
    _require_keys(
        name,
        data,
        ("ignore_label", "max_gt_depth_m", "metric_scale_alignment", "final_test_requires_approval", "owner_decision", "decision_status"),
    )
    if _integer(f"{name}.ignore_label", data["ignore_label"]) != 255:
        raise ConfigError(f"{name}.ignore_label must be 255")
    if _number(f"{name}.max_gt_depth_m", data["max_gt_depth_m"]) <= 0:
        raise ConfigError(f"{name}.max_gt_depth_m must be positive")
    if not isinstance(data["metric_scale_alignment"], bool):
        raise ConfigError(f"{name}.metric_scale_alignment must be a boolean")
    if data["final_test_requires_approval"] is not True:
        raise ConfigError(f"{name}.final_test_requires_approval must be true")


def _validate_demo(name: str, data: dict[str, Any]) -> None:
    _require_keys(name, data, ("class_count", "output_dir", "overlay_alpha", "owner_decision", "decision_status"))
    if _integer(f"{name}.class_count", data["class_count"]) != 19:
        raise ConfigError(f"{name}.class_count must be 19")
    alpha = _number(f"{name}.overlay_alpha", data["overlay_alpha"])
    if not 0.0 <= alpha <= 1.0:
        raise ConfigError(f"{name}.overlay_alpha must be within [0, 1]")
    _string(f"{name}.output_dir", data["output_dir"])


_VALIDATORS: dict[str, _Validator] = {
    "paths": _validate_paths,
    "datasets": _validate_datasets,
    "split": _validate_split,
    "processing": _validate_processing,
    "models": _validate_models,
    "experiments": _validate_experiments,
    "evaluation": _validate_evaluation,
    "demo": _validate_demo,
}


def _read_yaml(path: Path) -> dict[str, Any]:
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ConfigError(f"invalid YAML in {path.name}: {exc}") from exc
    if raw is None:
        raise ConfigError(f"configuration file is empty: {path.name}")
    if not isinstance(raw, dict):
        raise ConfigError(f"configuration file must contain a mapping: {path.name}")
    return raw


def load_settings(root: Path, config_dir: Path | None = None) -> Settings:
    """Load and validate every configuration file under the coursework root.

    Args:
        root: coursework root directory.
        config_dir: optional override for the configuration directory.

    Returns:
        Validated :class:`Settings` with a stable digest of all values.
    """

    resolver = PathResolver(root)
    resolved_config_dir = resolver.resolve(config_dir) if config_dir is not None else resolver.resolve(Path("src") / "config")
    if not resolved_config_dir.is_dir():
        raise ConfigError(f"configuration directory does not exist: {resolved_config_dir}")

    values: dict[str, dict[str, Any]] = {}
    decisions: dict[str, str] = {}
    for filename in CONFIG_FILES:
        path = resolved_config_dir / filename
        if not path.is_file():
            raise ConfigError(f"missing configuration file: {filename}")
        stem = path.stem
        data = _read_yaml(path)
        _VALIDATORS[stem](stem, data)
        status = data.get("decision_status")
        if status is not None and status not in {APPROVED, PENDING}:
            raise ConfigError(f"{stem}.decision_status must be '{APPROVED}' or '{PENDING}'")
        if status is not None:
            decisions[stem] = str(status)
        values[stem] = data

    digest = sha256_json({"values": values, "decisions": decisions})
    return Settings(root=resolver.root, config_dir=resolved_config_dir, digest=digest, values=values, decisions=decisions)


__all__ = ["APPROVED", "PENDING", "Settings", "load_settings"]
