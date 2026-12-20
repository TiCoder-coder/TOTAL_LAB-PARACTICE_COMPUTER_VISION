"""Callback policies for checkpointing, early stopping and progress."""

from __future__ import annotations

import time
from dataclasses import dataclass, field


@dataclass
class EarlyStopping:
    """Stop training when a monitored metric stops improving."""

    patience: int
    mode: str = "min"
    best: float = field(default=float("inf"))
    epochs_without_improvement: int = 0
    best_epoch: int = 0

    def __post_init__(self) -> None:
        if self.patience <= 0:
            raise ValueError("patience must be positive")
        if self.mode not in {"min", "max"}:
            raise ValueError("mode must be 'min' or 'max'")
        if self.mode == "max" and self.best == float("inf"):
            self.best = float("-inf")

    def is_improvement(self, value: float) -> bool:
        return value < self.best if self.mode == "min" else value > self.best

    def step(self, value: float, epoch: int) -> bool:
        """Update state; return ``True`` when training should stop."""

        if self.is_improvement(value):
            self.best = value
            self.epochs_without_improvement = 0
            self.best_epoch = epoch
            return False
        self.epochs_without_improvement += 1
        return self.epochs_without_improvement >= self.patience

    def state(self) -> dict[str, object]:
        return {
            "patience": self.patience,
            "mode": self.mode,
            "best": self.best,
            "epochs_without_improvement": self.epochs_without_improvement,
            "best_epoch": self.best_epoch,
        }

    def restore(self, state: dict[str, object]) -> None:
        self.best = float(state.get("best", self.best))
        self.epochs_without_improvement = int(state.get("epochs_without_improvement", 0))
        self.best_epoch = int(state.get("best_epoch", 0))


@dataclass
class CheckpointPolicy:
    """Decide which checkpoints to write."""

    save_last: bool = True
    save_best: bool = True
    periodic_every: int = 0

    def wants_periodic(self, epoch: int) -> bool:
        return self.periodic_every > 0 and epoch % self.periodic_every == 0


@dataclass
class EpochTimer:
    """Measure epoch duration and throughput."""

    started: float = field(default_factory=time.perf_counter)

    def elapsed(self) -> float:
        return time.perf_counter() - self.started

    def reset(self) -> None:
        self.started = time.perf_counter()


__all__ = ["CheckpointPolicy", "EarlyStopping", "EpochTimer"]
