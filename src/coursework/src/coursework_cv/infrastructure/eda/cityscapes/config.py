from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

from ....domain.errors import ConfigError, PathEscapeError
from ...storage.integrity import sha256_file
from ...storage.paths import PathResolver


@dataclass(frozen=True)
class EDAConfig:
    root: Path
    image_root: Path
    annotation_root: Path
    output_root: Path
    width: int
    height: int
    example_count: int
    rare_class_rank_count: int
    display_width: int
    overlay_alpha: float
    mapping_source: str
    digest: str
    values: dict[str, object]


def load_eda_config(root: Path) -> EDAConfig:
    resolver = PathResolver(root)
    config_path = resolver.resolve("src/config/eda.yaml", must_exist=True)
    values = yaml.safe_load(config_path.read_text())
    fixed = {
        "schema_version": 1,
        "dataset_id": "cityscapes",
        "scope": "official_train",
        "image_root": "data/bronze/cityscapes/raw/leftImg8bit/train",
        "annotation_root": "data/bronze/cityscapes/raw/gtFine/train",
        "output_root": "artifacts/data_reports/cityscapes",
    }
    if not isinstance(values, dict) or any(values.get(k) != v for k, v in fixed.items()):
        raise ConfigError("EDA config must target the two Cityscapes official train roots")
    for key in ("expected_width", "expected_height", "example_count", "display_width"):
        if type(values.get(key)) is not int or values[key] <= 0:
            raise ConfigError(f"EDA {key} must be a positive integer")
    if type(values.get("rare_class_rank_count")) is not int or not 1 <= values["rare_class_rank_count"] <= 19:
        raise ConfigError("EDA rare_class_rank_count must be an integer in [1, 19]")
    alpha = values.get("overlay_alpha")
    if type(alpha) not in (int, float) or not 0 <= alpha <= 1:
        raise ConfigError("EDA overlay_alpha must be in [0, 1]")
    source = values.get("mapping_source")
    if not isinstance(source, str) or "/9f0aa8d3fa937c42bd5f21e0180a6546f077539f/" not in source:
        raise ConfigError("EDA mapping source must identify the verified official revision")
    paths = []
    for key in ("image_root", "annotation_root", "output_root"):
        lexical = resolver.root / values[key]
        if any(p.is_symlink() for p in (lexical, *lexical.parents) if p != resolver.root.parent):
            raise PathEscapeError(f"EDA root must not use symlinks: {lexical}")
        resolved = resolver.resolve(values[key], must_exist=key != "output_root")
        paths.append(resolved)
    return EDAConfig(
        resolver.root,
        *paths,
        values["expected_width"],
        values["expected_height"],
        values["example_count"],
        values["rare_class_rank_count"],
        values["display_width"],
        float(alpha),
        source,
        sha256_file(config_path),
        values,
    )
