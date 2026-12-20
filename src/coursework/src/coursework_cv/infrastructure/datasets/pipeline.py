"""End-to-end bronze workflow: acquire -> extract -> inventory -> audit -> split.

Each stage is a separate method so it can be executed (and resumed)
independently. A stage never publishes a success manifest when a prerequisite
failed. Splitting runs on the eligible manifest only, writes canonical
artifacts under ``artifacts/data_reports`` and projects the frozen membership
into ``data/bronze/<dataset>/splits/{train,test}/manifest.csv``.
"""

from __future__ import annotations

import json
import logging
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

from ...domain.errors import DataIntegrityError, StageError
from ..storage.integrity import sha256_file, sha256_json
from .acquisition import DownloadManager, DownloadSpec
from .cityscapes import scan_pairs as scan_cityscapes
from .common import iter_files, read_csv, write_csv, write_json
from .extraction import SafeExtractor
from .kitti import scan_pairs as scan_kitti
from .quality import AuditRecord, AuditReport, audit_records
from .splitter import SplitPlan, generate_split, verify_split

LOGGER = logging.getLogger(__name__)

CITYSCAPES_MANIFEST_FIELDS = (
    "sample_id",
    "dataset_id",
    "data_version",
    "group_id",
    "image_path",
    "annotation_path",
    "original_split",
    "split",
    "duplicate_group_id",
)

KITTI_MANIFEST_FIELDS = (
    "sample_id",
    "dataset_id",
    "data_version",
    "group_id",
    "date",
    "drive_id",
    "camera_id",
    "frame_id",
    "image_path",
    "depth_path",
    "calibration_path",
    "original_split",
    "split",
    "duplicate_group_id",
)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _package_entry(settings_datasets: dict, dataset_id: str, package_id: str) -> dict:
    entry = settings_datasets["datasets"][dataset_id]
    for package in entry["packages"]:
        if package["package_id"] == package_id:
            return package
    raise DataIntegrityError(f"unknown package {package_id!r} for {dataset_id}")


@dataclass
class BronzeState:
    """Persisted acquisition state for one dataset."""

    dataset_id: str
    data_version: str
    packages: dict[str, dict]
    extracted: bool = False

    @property
    def complete(self) -> bool:
        return self.extracted and all(p.get("status") for p in self.packages.values())


class BronzePipeline:
    """Dataset acquisition, inventory, audit and protected splitting."""

    def __init__(self, root: Path, settings, *, downloader: DownloadManager | None = None, extractor: SafeExtractor | None = None) -> None:
        self._root = root
        self._settings = settings
        self._downloader = downloader or DownloadManager()
        self._extractor = extractor or SafeExtractor()
        self._datasets_cfg = settings.section("datasets")
        self._split_cfg = settings.section("split")

    # -- paths --------------------------------------------------------------

    def bronze_dir(self, dataset_id: str) -> Path:
        return self._root / "data" / "bronze" / self._datasets_cfg["datasets"][dataset_id]["raw_subdir"]

    def raw_dir(self, dataset_id: str) -> Path:
        return self.bronze_dir(dataset_id) / "raw"

    def splits_dir(self, dataset_id: str) -> Path:
        return self.bronze_dir(dataset_id) / "splits"

    def artifacts_dir(self, dataset_id: str) -> Path:
        data_version = self._datasets_cfg["datasets"][dataset_id]["version"]
        return self._root / "artifacts" / "data_reports" / dataset_id / data_version

    def state_path(self, dataset_id: str) -> Path:
        return self.bronze_dir(dataset_id) / "acquisition_state.json"

    def _load_state(self, dataset_id: str) -> BronzeState:
        path = self.state_path(dataset_id)
        data_version = self._datasets_cfg["datasets"][dataset_id]["version"]
        if not path.is_file():
            return BronzeState(dataset_id, data_version, {})
        payload = json.loads(path.read_text(encoding="utf-8"))
        return BronzeState(payload["dataset_id"], payload["data_version"], payload.get("packages", {}), payload.get("extracted", False))

    def _save_state(self, state: BronzeState) -> None:
        write_json(self.state_path(state.dataset_id), asdict(state))

    # -- acquire ------------------------------------------------------------

    def acquire(self, dataset_id: str, *, extra_packages: tuple[str, ...] = ()) -> dict[str, object]:
        """Download every configured package (plus requested extras)."""

        state = self._load_state(dataset_id)
        entry = self._datasets_cfg["datasets"][dataset_id]
        packages = [p for p in entry["packages"] if p["package_id"] in {"data_depth_annotated"} or p["package_id"] in extra_packages]
        if dataset_id == "cityscapes":
            packages = list(entry["packages"])
        results: list[dict] = []
        for package in packages:
            url = package.get("url")
            if not url:
                results.append({"package_id": package["package_id"], "status": "BLOCKED_AUTH", "reason": "official portal login required"})
                LOGGER.warning("%s/%s requires authentication", dataset_id, package["package_id"])
                continue
            destination = self.raw_dir(dataset_id) / package["filename"]
            spec = DownloadSpec(package["package_id"], url, destination)
            result = self._downloader.acquire(spec)
            state.packages[package["package_id"]] = {
                "status": result.status,
                "path": result.path.relative_to(self._root).as_posix(),
                "bytes": result.bytes,
                "sha256": result.sha256,
                "sha256_kind": "local",
                "source_url": url,
                "verified": package["verified"],
                "acquired_at": _now(),
            }
            results.append({"package_id": package["package_id"], **state.packages[package["package_id"]]})
        self._save_state(state)
        return {"dataset_id": dataset_id, "packages": results}

    # -- extract ------------------------------------------------------------

    def extract(self, dataset_id: str) -> dict[str, object]:
        """Safely extract every acquired archive into ``raw/``."""

        state = self._load_state(dataset_id)
        results = []
        for package_id, info in state.packages.items():
            if not info.get("path"):
                continue
            archive = self._root / info["path"]
            destination = self.raw_dir(dataset_id) / archive.stem
            report = self._extractor.extract(archive, destination)
            results.append(
                {
                    "package_id": package_id,
                    "status": report.status,
                    "entries": report.extracted_entries,
                    "bytes": report.extracted_bytes,
                    "destination": report.destination.relative_to(self._root).as_posix(),
                }
            )
        state.extracted = True
        self._save_state(state)
        return {"dataset_id": dataset_id, "extractions": results}

    # -- inventory ----------------------------------------------------------

    def inventory(self, dataset_id: str) -> dict[str, object]:
        """Write a raw file inventory (relative path, bytes, sha256)."""

        raw = self.raw_dir(dataset_id)
        files = [p for p in sorted(raw.rglob("*")) if p.is_file() and p.suffix != ".part"]
        rows = []
        for path in files:
            rows.append(
                {
                    "relative_path": path.relative_to(self._root).as_posix(),
                    "bytes": path.stat().st_size,
                    "sha256": sha256_file(path),
                }
            )
        payload = {
            "dataset_id": dataset_id,
            "data_version": self._datasets_cfg["datasets"][dataset_id]["version"],
            "generated_at": _now(),
            "file_count": len(rows),
            "total_bytes": sum(r["bytes"] for r in rows),
            "files": rows,
        }
        path = write_json(self.artifacts_dir(dataset_id) / "inventory" / "bronze_inventory.json", payload)
        return {"dataset_id": dataset_id, "inventory": path.relative_to(self._root).as_posix(), "file_count": len(rows)}

    # -- audit --------------------------------------------------------------

    def _records(self, dataset_id: str) -> list[AuditRecord]:
        raw = self.raw_dir(dataset_id)
        if dataset_id == "cityscapes":
            pairs = scan_cityscapes(raw, self._root)
            return [
                AuditRecord(
                    sample_id=p.sample_id,
                    group_id=p.city,
                    official_split=p.official_split,
                    image_relpath=p.image_relpath,
                    annotation_relpath=p.annotation_relpath,
                    issues=p.issues,
                )
                for p in pairs
            ]
        if dataset_id == "kitti":
            depth_root = raw / "data_depth_annotated"
            pairs = scan_kitti(raw, depth_root, self._root)
            return [
                AuditRecord(
                    sample_id=p.sample_id,
                    group_id=p.group_id,
                    official_split=p.official_split,
                    image_relpath=p.image_relpath,
                    annotation_relpath=p.depth_relpath,
                    extra={
                        "date": p.date,
                        "drive_id": p.drive_id,
                        "camera_id": p.camera_id,
                        "frame_id": p.frame_id,
                        "calibration_path": p.calibration_relpath or "",
                    },
                    issues=p.issues,
                )
                for p in pairs
            ]
        raise DataIntegrityError(f"unknown dataset: {dataset_id}")

    def audit(self, dataset_id: str) -> AuditReport:
        """Run the minimal integrity audit and persist eligibility artifacts."""

        report = audit_records(dataset_id, self._records(dataset_id), self._root)
        out = self.artifacts_dir(dataset_id) / "integrity"
        cluster_of = {sid: f"dup_{index:04d}" for index, cluster in enumerate(report.duplicate_clusters) for sid in cluster}

        def rows(records: list[AuditRecord]) -> list[dict]:
            return [
                {
                    "sample_id": r.sample_id,
                    "group_id": r.group_id,
                    "official_split": r.official_split,
                    "image_path": r.image_relpath or "",
                    "annotation_path": r.annotation_relpath or "",
                    "issues": ";".join(r.issues),
                    "duplicate_group_id": cluster_of.get(r.sample_id, ""),
                    **r.extra,
                }
                for r in records
            ]

        common = ("sample_id", "group_id", "official_split", "image_path", "annotation_path", "issues", "duplicate_group_id", "date", "drive_id", "camera_id", "frame_id", "calibration_path")
        write_csv(out / "eligible_manifest.csv", common, rows(report.eligible))
        write_csv(out / "invalid_records.csv", common, rows(report.invalid))
        write_csv(out / "missing_pairs.csv", common, rows(report.missing_pair))
        write_json(
            out / "integrity_report.json",
            {
                **report.summary(),
                "duplicate_ids": report.duplicate_ids[:50],
                "duplicate_clusters": report.duplicate_clusters[:50],
                "generated_at": _now(),
            },
        )
        return report

    # -- split --------------------------------------------------------------

    def split(self, dataset_id: str, *, freeze: bool = True) -> dict[str, object]:
        """Generate, verify, freeze and project a protected 80:20 split."""

        eligible_path = self.artifacts_dir(dataset_id) / "integrity" / "eligible_manifest.csv"
        if not eligible_path.is_file():
            raise StageError(f"eligible manifest missing; run audit first: {eligible_path}")
        rows = read_csv(eligible_path)
        records = [
            AuditRecord(
                sample_id=row["sample_id"],
                group_id=row["group_id"],
                official_split=row["official_split"],
                image_relpath=row["image_path"],
                annotation_relpath=row["annotation_path"],
            )
            for row in rows
        ]
        if not records:
            raise StageError(f"no eligible records for {dataset_id}; cannot split")
        integrity = json.loads((eligible_path.parent / "integrity_report.json").read_text(encoding="utf-8"))
        clusters: list[list[str]] = []
        if self._split_cfg.get("duplicate_closure", True):
            clusters = self._reload_clusters(rows)
        if integrity.get("duplicate_clusters"):
            LOGGER.info("%s: %d duplicate clusters kept together", dataset_id, len(clusters))

        seed = int(self._split_cfg["seed"])
        split_version = str(self._split_cfg["split_version"])
        test_ratio = float(self._split_cfg["test_ratio"])
        plan = generate_split(
            dataset_id,
            records,
            seed=seed,
            split_version=split_version,
            test_ratio=test_ratio,
            duplicate_clusters=clusters,
        )
        verification = verify_split(plan, {r.sample_id for r in records})
        if not verification["passed"]:
            raise StageError(f"split verification failed for {dataset_id}: {verification}")

        report = plan.report(test_ratio)
        acceptable = float(self._split_cfg.get("acceptable_ratio_deviation", 0.02))
        report["within_accepted_deviation"] = report["ratio_deviation"] <= acceptable
        report["acceptable_ratio_deviation"] = acceptable
        report["seed"] = seed

        cluster_of = {sid: f"dup_{index:04d}" for index, cluster in enumerate(clusters) for sid in cluster}
        split_dir = self.artifacts_dir(dataset_id) / "splits" / split_version
        fields = CITYSCAPES_MANIFEST_FIELDS if dataset_id == "cityscapes" else KITTI_MANIFEST_FIELDS
        data_version = self._datasets_cfg["datasets"][dataset_id]["version"]
        train_rows, test_rows = [], []
        for row in rows:
            part = plan.assignments[row["sample_id"]]
            record = {
                "sample_id": row["sample_id"],
                "dataset_id": dataset_id,
                "data_version": data_version,
                "group_id": row["group_id"],
                "original_split": row["official_split"],
                "split": part,
                "duplicate_group_id": cluster_of.get(row["sample_id"], ""),
            }
            if dataset_id == "cityscapes":
                record.update(image_path=row["image_path"], annotation_path=row["annotation_path"])
            else:
                record.update(
                    date=row.get("date", ""),
                    drive_id=row.get("drive_id", ""),
                    camera_id=row.get("camera_id", ""),
                    frame_id=row.get("frame_id", ""),
                    image_path=row["image_path"],
                    depth_path=row["annotation_path"],
                    calibration_path=row.get("calibration_path", ""),
                )
            (train_rows if part == "train" else test_rows).append(record)

        if freeze:
            write_csv(split_dir / "train.csv", fields, train_rows)
            write_csv(split_dir / "test.csv", fields, test_rows)
            for name, payload in (("split_report.json", report),):
                write_json(split_dir / name, payload)
            write_json(
                split_dir / "split_manifest.json",
                {
                    "dataset_id": dataset_id,
                    "data_version": data_version,
                    "split_version": split_version,
                    "seed": seed,
                    "test_ratio": test_ratio,
                    "group_strategy": self._split_cfg["group_strategy"][dataset_id],
                    "duplicate_closure": self._split_cfg.get("duplicate_closure", True),
                    "eligible_manifest_sha256": sha256_file(eligible_path),
                    "config_sha256": self._settings.digest,
                    "frozen_at": _now(),
                    "membership_sha256": sha256_json(plan.assignments),
                },
            )
            write_json(
                split_dir / "leakage_report.json",
                {
                    "dataset_id": dataset_id,
                    "sample_overlap": len(set(plan.train_samples()) & set(plan.test_samples())),
                    "group_overlap": len({g for g, p in plan.groups.items() if p == "train"} & {g for g, p in plan.groups.items() if p == "test"}),
                    "duplicate_overlap": sum(1 for c in clusters if len({plan.assignments[s] for s in c if s in plan.assignments}) > 1),
                    "checks": verification["checks"],
                    "passed": verification["passed"],
                },
            )
            for part_name, part_rows in (("train", train_rows), ("test", test_rows)):
                write_csv(self.splits_dir(dataset_id) / part_name / "manifest.csv", fields, part_rows)
        return report

    @staticmethod
    def _reload_clusters(rows: list[dict[str, str]]) -> list[list[str]]:
        grouped: dict[str, list[str]] = {}
        for row in rows:
            cluster_id = row.get("duplicate_group_id") or ""
            if cluster_id:
                grouped.setdefault(cluster_id, []).append(row["sample_id"])
        return [sorted(members) for _, members in sorted(grouped.items())]

    # -- verify -------------------------------------------------------------

    def verify_splits(self) -> dict[str, object]:
        """Independently re-verify every frozen split and its bronze projection."""

        split_version = str(self._split_cfg["split_version"])
        results: dict[str, object] = {}
        for dataset_id in ("cityscapes", "kitti"):
            split_dir = self.artifacts_dir(dataset_id) / "splits" / split_version
            train_path = split_dir / "train.csv"
            test_path = split_dir / "test.csv"
            if not train_path.is_file() or not test_path.is_file():
                results[dataset_id] = {"status": "MISSING", "passed": False}
                continue
            train = read_csv(train_path)
            test = read_csv(test_path)
            bronze_train = self.splits_dir(dataset_id) / "train" / "manifest.csv"
            bronze_test = self.splits_dir(dataset_id) / "test" / "manifest.csv"
            projection_ok = bronze_train.is_file() and bronze_test.is_file() and (
                sha256_file(bronze_train) == sha256_file(train_path)
                and sha256_file(bronze_test) == sha256_file(test_path)
            )
            train_ids = {row["sample_id"] for row in train}
            test_ids = {row["sample_id"] for row in test}
            train_groups = {row["group_id"] for row in train}
            test_groups = {row["group_id"] for row in test}
            checks = {
                "train_unique": len(train_ids) == len(train),
                "test_unique": len(test_ids) == len(test),
                "sample_disjoint": not (train_ids & test_ids),
                "group_disjoint": not (train_groups & test_groups),
                "test_partition_present": bool(test),
                "bronze_projection_matches": projection_ok,
                "no_test_in_silver": not any((self._root / "data" / "silver" / dataset_id).rglob("*test*")),
                "no_test_in_gold": not any((self._root / "data" / "gold" / dataset_id).rglob("*test*")),
            }
            results[dataset_id] = {"status": "VERIFIED" if all(checks.values()) else "FAILED", "checks": checks}
        passed = all(
            (entry.get("status") == "VERIFIED" and entry.get("checks"))
            for entry in results.values()
            if isinstance(entry, dict)
        ) and len(results) == 2
        return {"dataset": "all", "passed": passed, "results": results}


__all__ = ["BronzePipeline", "BronzeState", "CITYSCAPES_MANIFEST_FIELDS", "KITTI_MANIFEST_FIELDS"]
