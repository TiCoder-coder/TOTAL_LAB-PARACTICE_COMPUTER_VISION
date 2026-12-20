"""Deterministic, group-aware protected Train/Test splitting.

The splitter works on *groups* (Cityscapes: city, KITTI: drive), optionally
merging duplicate clusters so identical samples can never land in different
partitions. Groups are ordered by a seeded digest (never by filesystem order
or Python hash randomization) and greedily assigned to the Test partition
until the target sample count is reached, keeping group isolation intact
rather than forcing an exact ratio.

Only group identifiers and group sizes are used; labels, class frequencies
and depth statistics are never inspected.
"""

from __future__ import annotations

import hashlib
from collections import defaultdict
from dataclasses import dataclass

from .quality import AuditRecord

TRAIN = "train"
TEST = "test"


@dataclass(frozen=True)
class SplitPlan:
    """Frozen assignment of every eligible sample to one partition."""

    dataset_id: str
    split_version: str
    seed: int
    assignments: dict[str, str]  # sample_id -> train|test
    groups: dict[str, str]  # group_id -> train|test

    def train_samples(self) -> list[str]:
        return sorted(sid for sid, part in self.assignments.items() if part == TRAIN)

    def test_samples(self) -> list[str]:
        return sorted(sid for sid, part in self.assignments.items() if part == TEST)

    def report(self, target_test_ratio: float) -> dict[str, object]:
        total = len(self.assignments)
        train = len(self.train_samples())
        test = len(self.test_samples())
        actual_test_ratio = test / total if total else 0.0
        train_groups = {g for g, part in self.groups.items() if part == TRAIN}
        test_groups = {g for g, part in self.groups.items() if part == TEST}
        return {
            "dataset_id": self.dataset_id,
            "split_version": self.split_version,
            "seed": self.seed,
            "total_samples": total,
            "train_samples": train,
            "test_samples": test,
            "train_ratio": round(train / total, 6) if total else 0.0,
            "test_ratio": round(actual_test_ratio, 6),
            "target_test_ratio": target_test_ratio,
            "ratio_deviation": round(abs(actual_test_ratio - target_test_ratio), 6),
            "train_groups": len(train_groups),
            "test_groups": len(test_groups),
            "group_overlap": len(train_groups & test_groups),
        }


def _ordered_groups(groups: dict[str, list[str]], seed: int, dataset_id: str) -> list[str]:
    def key(group_id: str) -> str:
        return hashlib.sha256(f"{dataset_id}|{seed}|{group_id}".encode("utf-8")).hexdigest()

    return sorted(groups, key=key)


def generate_split(
    dataset_id: str,
    records: list[AuditRecord],
    *,
    seed: int,
    split_version: str,
    test_ratio: float = 0.2,
    duplicate_clusters: list[list[str]] | None = None,
) -> SplitPlan:
    """Assign every eligible record to exactly one partition, by group."""

    if not 0.0 < test_ratio < 1.0:
        raise ValueError("test_ratio must be strictly between 0 and 1")

    group_of = {record.sample_id: record.group_id for record in records}
    # Merge duplicate clusters into a single super-group.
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

    for group_id in set(group_of.values()):
        find(group_id)
    for cluster in duplicate_clusters or []:
        members = [group_of[sid] for sid in cluster if sid in group_of]
        for other in members[1:]:
            union(members[0], other)

    merged: dict[str, list[str]] = defaultdict(list)
    for record in records:
        merged[find(group_of[record.sample_id])].append(record.sample_id)

    total = len(records)
    target_test = round(total * test_ratio)
    group_partition: dict[str, str] = {}
    test_count = 0
    for group_id in _ordered_groups(merged, seed, dataset_id):
        size = len(merged[group_id])
        if test_count < target_test and (target_test - test_count) >= size / 2:
            group_partition[group_id] = TEST
            test_count += size
        else:
            group_partition[group_id] = TRAIN

    assignments = {record.sample_id: group_partition[find(group_of[record.sample_id])] for record in records}
    groups = {group_id: group_partition[find(group_id)] for group_id in group_of.values()}
    return SplitPlan(dataset_id, split_version, seed, assignments, groups)


def verify_split(plan: SplitPlan, eligible_sample_ids: set[str]) -> dict[str, object]:
    """Independent verification of a frozen split plan."""

    train = set(plan.train_samples())
    test = set(plan.test_samples())
    train_groups = {g for g, part in plan.groups.items() if part == TRAIN}
    test_groups = {g for g, part in plan.groups.items() if part == TEST}
    checks = {
        "train_unique": len(train) == len(plan.train_samples()),
        "test_unique": len(test) == len(plan.test_samples()),
        "sample_disjoint": not (train & test),
        "group_disjoint": not (train_groups & test_groups),
        "covers_eligible": (train | test) == eligible_sample_ids,
    }
    return {"checks": checks, "passed": all(checks.values())}


__all__ = ["SplitPlan", "TRAIN", "TEST", "generate_split", "verify_split"]
