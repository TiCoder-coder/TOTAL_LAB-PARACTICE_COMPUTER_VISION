"""Central path resolver.

All paths are resolved from the coursework root so behavior never depends on
the process working directory. Every resolved path is checked for containment,
including after symbolic-link resolution, so a stage cannot write outside its
declared root.
"""

from __future__ import annotations

from pathlib import Path

from ...domain.errors import ConfigError, PathEscapeError

DATA_LAYERS = ("bronze", "silver", "gold")
ARTIFACT_KINDS = ("acquired_weights", "data_reports", "runs", "evaluations", "demos")
CONFIG_FILES = (
    "paths.yaml",
    "datasets.yaml",
    "split.yaml",
    "processing.yaml",
    "models.yaml",
    "experiments.yaml",
    "evaluation.yaml",
    "demo.yaml",
)


class PathResolver:
    """Root-anchored path builder with containment checks."""

    def __init__(self, root: Path) -> None:
        if not root.exists():
            raise ConfigError(f"coursework root does not exist: {root}")
        if not root.is_dir():
            raise ConfigError(f"coursework root is not a directory: {root}")
        self._root = root.resolve(strict=True)

    @property
    def root(self) -> Path:
        """The resolved coursework root."""
        return self._root

    def resolve(self, relative: str | Path, *, must_exist: bool = False) -> Path:
        """Resolve a root-relative path and assert containment.

        Args:
            relative: path relative to the coursework root (POSIX or native).
            must_exist: require the resolved path to exist.

        Raises:
            ConfigError: for empty, absolute or non-existent required paths.
            PathEscapeError: when the resolved path leaves the root.
        """

        raw = Path(relative)
        if str(relative).strip() == "":
            raise ConfigError("relative path must not be empty")
        if raw.is_absolute():
            raise ConfigError(f"absolute paths are not allowed: {relative}")
        candidate = self._root / raw
        resolved = candidate.resolve()
        self._assert_contained(resolved)
        if must_exist and not resolved.exists():
            raise ConfigError(f"required path does not exist: {relative}")
        return resolved

    def data_path(self, layer: str, *parts: str) -> Path:
        """Resolve a path inside a medallion layer (bronze/silver/gold)."""

        if layer not in DATA_LAYERS:
            raise ConfigError(f"unknown data layer: {layer!r}")
        return self.resolve(Path("data") / layer / Path(*parts))

    def artifact_path(self, kind: str, *parts: str) -> Path:
        """Resolve a path inside an artifact kind."""

        if kind not in ARTIFACT_KINDS:
            raise ConfigError(f"unknown artifact kind: {kind!r}")
        return self.resolve(Path("artifacts") / kind / Path(*parts))

    def config_path(self, name: str) -> Path:
        """Resolve a configuration file under src/config."""

        if name not in CONFIG_FILES:
            raise ConfigError(f"unknown configuration file: {name!r}")
        return self.resolve(Path("src") / "config" / name)

    def is_within_root(self, path: Path) -> bool:
        """Return whether a path (after resolution) stays inside the root."""

        try:
            self._assert_contained(path.resolve())
        except PathEscapeError:
            return False
        return True

    def _assert_contained(self, resolved: Path) -> None:
        try:
            resolved.relative_to(self._root)
        except ValueError as exc:
            raise PathEscapeError(
                f"path escapes coursework root: {resolved}",
                context={"root": str(self._root), "path": str(resolved)},
            ) from exc


__all__ = ["ARTIFACT_KINDS", "CONFIG_FILES", "DATA_LAYERS", "PathResolver"]
