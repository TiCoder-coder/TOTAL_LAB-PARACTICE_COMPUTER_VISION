from __future__ import annotations

from ...domain.eda import EDARequest
from ...domain.errors import DataIntegrityError
from .cityscapes.adapter import CityscapesEDA
from .kitti.adapter import KittiEDA


class EDARouter:
    def __init__(self, cityscapes: CityscapesEDA, kitti: KittiEDA) -> None:
        self.cityscapes = cityscapes
        self.kitti = kitti

    def run(self, request: EDARequest, *, execute: bool = False, approval_id: str | None = None) -> dict[str, object]:
        adapter = self.cityscapes if request.dataset_id == "cityscapes" else self.kitti
        return adapter.run(request, execute=execute, approval_id=approval_id)

    def read_report(self, run_id: str) -> dict[str, object]:
        EDARequest(run_id=run_id)
        root = self.kitti.root / "artifacts/data_reports"
        paths = [p for p in (root / "cityscapes" / run_id, root / "kitti" / run_id) if p.is_dir()]
        if len(paths) != 1:
            raise DataIntegrityError(f"EDA run ID missing or ambiguous: {run_id}")
        return (self.cityscapes if paths[0].parent.name == "cityscapes" else self.kitti).read_report(run_id)
