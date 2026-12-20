"""Task-specific loss functions (segmentation and depth).

Torch is imported lazily so importing this module never requires PyTorch.
"""

from __future__ import annotations


def segmentation_loss(num_classes: int = 19, ignore_index: int = 255):
    """Return a cross-entropy loss that ignores the void label."""

    import torch  # noqa: PLC0415
    import torch.nn.functional as F  # noqa: PLC0415

    def loss(logits, target):
        return F.cross_entropy(logits, target.long(), ignore_index=ignore_index)

    return loss


def depth_l1_loss(valid_mask_value: float = 0.0):
    """Return masked L1 depth loss (invalid pixels are excluded)."""

    def loss(prediction, target):
        mask = target > valid_mask_value
        if mask.sum() == 0:
            return prediction.sum() * 0.0
        return (prediction[mask] - target[mask]).abs().mean()

    return loss


def silog_loss(variance_focus: float = 0.85):
    """Return the scale-invariant logarithmic loss used for depth evaluation."""

    import torch  # noqa: PLC0415

    def loss(prediction, target):
        mask = target > 0
        if mask.sum() == 0:
            return prediction.sum() * 0.0
        d = torch.log(prediction[mask]) - torch.log(target[mask])
        return torch.sqrt((d**2).mean() - variance_focus * (d.mean() ** 2) + 1e-8)

    return loss


LOSSES = {
    "segmentation_cross_entropy": segmentation_loss,
    "depth_l1": depth_l1_loss,
    "depth_silog": silog_loss,
}

__all__ = ["LOSSES", "depth_l1_loss", "segmentation_loss", "silog_loss"]
