from __future__ import annotations

import re
from dataclasses import dataclass

from .errors import ProtocolError


@dataclass(frozen=True)
class EDARequest:
    dataset_id: str = "cityscapes"
    scope: str = "official_train"
    run_id: str | None = None

    def __post_init__(self) -> None:
        if (self.dataset_id, self.scope) not in {("cityscapes", "official_train"), ("kitti", "coursework_train")}:
            raise ProtocolError("EDA supports cityscapes/official_train or kitti/coursework_train")
        if self.run_id is not None and not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,95}", self.run_id):
            raise ProtocolError("EDA run_id must be a lowercase slug of at most 96 characters")
