"""Scene understanding: infer on one RGB image, align and fuse outputs.

Weight loading is delegated to lazy :class:`ModelRuntime` adapters so importing
this module never touches the network or a GPU.
"""

from __future__ import annotations

from ..domain.contracts import ArtifactRef, StageResult
from ..domain.errors import NotImplementedError_
from .ports import SceneFusionPort


class ScenePipeline:
    """Use-case boundary for the semantic-depth demo."""

    def __init__(self, fusion: SceneFusionPort | None = None) -> None:
        self._fusion = fusion

    def analyze_scene(
        self,
        image_path: str,
        segmentation_ref: ArtifactRef,
        depth_ref: ArtifactRef,
        *,
        execute: bool = False,
    ) -> StageResult:
        """Run both models on one image and fuse outputs (WP11)."""

        raise NotImplementedError_("analyze_scene", "WP11")


__all__ = ["ScenePipeline"]
