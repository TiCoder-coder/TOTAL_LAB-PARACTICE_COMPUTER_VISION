"""Optimizer and scheduler factories built from resolved configuration."""

from __future__ import annotations

from ...domain.errors import ConfigError

_OPTIMIZERS = ("adamw", "adam", "sgd")
_SCHEDULERS = ("cosine", "step", "none")


def build_optimizer(model, name: str = "adamw", *, learning_rate: float = 1e-3, weight_decay: float = 0.0):
    """Return an optimizer over the model's trainable parameters."""

    import torch  # noqa: PLC0415

    parameters = [p for p in model.parameters() if p.requires_grad]
    if not parameters:
        raise ConfigError("model has no trainable parameters")
    key = name.lower()
    if key == "adamw":
        return torch.optim.AdamW(parameters, lr=learning_rate, weight_decay=weight_decay)
    if key == "adam":
        return torch.optim.Adam(parameters, lr=learning_rate, weight_decay=weight_decay)
    if key == "sgd":
        return torch.optim.SGD(parameters, lr=learning_rate, momentum=0.9, weight_decay=weight_decay)
    raise ConfigError(f"unknown optimizer: {name!r}", context={"allowed": list(_OPTIMIZERS)})


def build_scheduler(optimizer, name: str = "none", *, epochs: int = 1, step_size: int = 5, gamma: float = 0.1):
    """Return a learning-rate scheduler (or ``None``)."""

    import torch  # noqa: PLC0415

    key = name.lower()
    if key == "none":
        return None
    if key == "cosine":
        return torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=max(1, epochs))
    if key == "step":
        return torch.optim.lr_scheduler.StepLR(optimizer, step_size=max(1, step_size), gamma=gamma)
    raise ConfigError(f"unknown scheduler: {name!r}", context={"allowed": list(_SCHEDULERS)})


__all__ = ["build_optimizer", "build_scheduler"]
