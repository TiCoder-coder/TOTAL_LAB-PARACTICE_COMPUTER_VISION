"""Minimal data integrity audit.

This is not EDA: it only decides which discovered records are usable for a
supervised split. It checks pairing, readability, duplicate sample IDs and
exact duplicates (by file digest), and produces an eligibility report plus
duplicate clusters that must stay together during splitting.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from ..storage.integrity import sha256_file


@dataclass
class AuditRecord:
    """Dataset-neutral view of one discovered record."""

    sample_id: str
    group_id: str
    official_split: str
    image_relpath: str | None
    annotation_relpath: str | None
    extra: dict[str, str] = field(default_factory=dict)
    issues: tuple[str, ...] = ()


@dataclass
class AuditReport:
    """Eligibility and duplicate summary for one dataset."""

    dataset_id: str
    discovered: int
    eligible: list[AuditRecord]
    invalid: list[AuditRecord]
    missing_pair: list[AuditRecord]
    duplicate_ids: list[str]
    duplicate_clusters: list[list[str]]

    def summary(self) -> dict[str, object]:
        return {
            "dataset_id": self.dataset_id,
            "discovered": self.discovered,
            "eligible": len(self.eligible),
            "invalid": len(self.invalid),
            "missing_pair": len(self.missing_pair),
            "duplicate_ids": len(self.duplicate_ids),
            "duplicate_clusters": len(self.duplicate_clusters),
        }


_PAIR_ISSUES = {"missing_image", "missing_annotation", "missing_depth"}


def _digest(root: Path, relpath: str | None) -> str | None:
    if relpath is None:
        return None
    path = root / relpath
    return sha256_file(path) if path.is_file() else None


def audit_records(dataset_id: str, records: list[AuditRecord], root: Path) -> AuditReport:
    """Classify records and detect duplicate sample IDs / exact duplicates."""

    id_counts: dict[str, int] = defaultdict(int)
    for record in records:
        id_counts[record.sample_id] += 1
    duplicate_ids = sorted(sample_id for sample_id, count in id_counts.items() if count > 1)

    eligible: list[AuditRecord] = []
    invalid: list[AuditRecord] = []
    missing_pair: list[AuditRecord] = []
    by_image: dict[str, list[str]] = defaultdict(list)
    by_annotation: dict[str, list[str]] = defaultdict(list)

    for record in records:
        if set(record.issues) & _PAIR_ISSUES:
            missing_pair.append(record)
            continue
        if record.issues:
            invalid.append(record)
            continue
        if id_counts[record.sample_id] > 1:
            invalid.append(record)
            continue
        image_digest = _digest(root, record.image_relpath)
        if image_digest is None:
            invalid.append(AuditRecord(**{**record.__dict__, "issues": ("unreadable_image",)}))
            continue
        by_image[image_digest].append(record.sample_id)
        if record.annotation_relpath:
            annotation_digest = _digest(root, record.annotation_relpath)
            if annotation_digest is None:
                invalid.append(AuditRecord(**{**record.__dict__, "issues": ("unreadable_annotation",)}))
                continue
            by_annotation[annotation_digest].append(record.sample_id)
        eligible.append(record)

    clusters: list[list[str]] = []
    parent: dict[str, str] = {}

    def find(node: str) -> str:
        parent.setdefault(node, node)
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    def union(a: str, b: str) -> None:
        root_a, root_b = find(a), find(b)
        if root_a != root_b:
            parent[max(root_a, root_b)] = min(root_a, root_b)

    for group in list(by_image.values()) + list(by_annotation.values()):
        if len(group) > 1:
            for other in group[1:]:
                union(group[0], other)
    grouped: dict[str, list[str]] = defaultdict(list)
    for sample_id in parent:
        grouped[find(sample_id)].append(sample_id)
    clusters = sorted(sorted(members) for members in grouped.values() if len(members) > 1)

    return AuditReport(
        dataset_id=dataset_id,
        discovered=len(records),
        eligible=eligible,
        invalid=invalid,
        missing_pair=missing_pair,
        duplicate_ids=duplicate_ids,
        duplicate_clusters=clusters,
    )


__all__ = ["AuditRecord", "AuditReport", "audit_records"]
