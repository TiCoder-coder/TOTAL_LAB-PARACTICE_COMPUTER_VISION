"""Persistent metrics logging (append-only) for training runs."""

from __future__ import annotations

import csv
import json
from collections.abc import Sequence
from pathlib import Path

from ...domain.contracts import MetricRecord

_STEP_FIELDS = ("epoch", "step", "split", "name", "value")


class FileMetricsLogger:
    """Writes step/epoch metrics, a JSONL stream and a summary per run."""

    def __init__(self, run_dir: Path) -> None:
        self._metrics = run_dir / "metrics"
        self._metrics.mkdir(parents=True, exist_ok=True)

    def _append_csv(self, filename: str, record: MetricRecord) -> None:
        path = self._metrics / filename
        new_file = not path.exists()
        with path.open("a", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=_STEP_FIELDS)
            if new_file:
                writer.writeheader()
            writer.writerow(
                {"epoch": record.epoch, "step": record.step, "split": record.split, "name": record.name, "value": f"{record.value:.10g}"}
            )

    def log_step(self, record: MetricRecord) -> None:
        """Append one step-level metric to CSV and JSONL."""

        self._append_csv("step_metrics.csv", record)
        with (self._metrics / "metrics.jsonl").open("a", encoding="utf-8") as handle:
            handle.write(
                json.dumps({"epoch": record.epoch, "step": record.step, "split": record.split, "name": record.name, "value": record.value})
                + "\n"
            )

    def log_epoch(self, record: MetricRecord) -> None:
        """Append one epoch-level metric."""

        self._append_csv("epoch_metrics.csv", record)

    def read_history(self) -> Sequence[dict[str, object]]:
        """Return every committed metric record (for resume reconciliation)."""

        path = self._metrics / "metrics.jsonl"
        if not path.is_file():
            return ()
        records = []
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                records.append(json.loads(line))
        return tuple(records)

    def write_summary(self, summary: dict[str, object]) -> None:
        """Persist a run summary atomically."""

        path = self._metrics / "summary.json"
        tmp = path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")
        tmp.replace(path)


__all__ = ["FileMetricsLogger"]
