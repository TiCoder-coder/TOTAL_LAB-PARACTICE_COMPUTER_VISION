"""Device resolution for CPU, CUDA and Apple MPS.

Resolution never falls back silently: an explicitly requested backend that is
unavailable raises :class:`DeviceError` naming the backend and the reason.
"""

from __future__ import annotations

import platform
import sys

from ...domain.errors import DeviceError
from ...domain.policies import DeviceKind, validate_device_kind

# Backends that cannot be relied on for every numerical op. Documented, not hidden.
_KNOWN_LIMITATIONS: dict[str, tuple[str, ...]] = {
    "mps": (
        "float64 is not supported on MPS; use float32",
        "some reduction/index ops fall back to CPU internally",
        "bitwise reproducibility across backends is not guaranteed",
    ),
    "cuda": ("bitwise reproducibility across GPUs is not guaranteed",),
    "cpu": (),
}


def _torch():
    try:
        import torch  # noqa: PLC0415  (optional heavy dependency)
    except ImportError as exc:  # pragma: no cover - environment dependent
        raise DeviceError("PyTorch is not installed in this environment") from exc
    return torch


def available_devices() -> list[str]:
    """Return the backends available in this environment (without loading tensors)."""

    devices = ["cpu"]
    try:
        torch = _torch()
    except DeviceError:
        return devices
    if getattr(torch.backends, "mps", None) is not None and torch.backends.mps.is_available():
        devices.append("mps")
    if torch.cuda.is_available():
        devices.append("cuda")
    return devices


class TorchDeviceResolver:
    """Resolve ``auto``/``mps``/``cuda``/``cpu`` to a concrete torch device."""

    def resolve(self, requested: str) -> dict[str, object]:
        """Return the effective device description.

        Args:
            requested: one of ``auto``, ``mps``, ``cuda``, ``cpu``.

        Raises:
            DeviceError: when an explicitly requested backend is unavailable.
        """

        kind = validate_device_kind(requested)
        torch = _torch()
        available = available_devices()
        if kind is DeviceKind.AUTO:
            effective = "mps" if "mps" in available else "cuda" if "cuda" in available else "cpu"
        else:
            effective = kind.value
            if effective not in available:
                raise DeviceError(
                    f"requested device {effective!r} is unavailable",
                    context={"requested": requested, "available": available},
                )
        device = torch.device(effective)
        description: dict[str, object] = {
            "python_version": sys.version.split()[0],
            "torch_version": torch.__version__,
            "platform": platform.platform(),
            "machine": platform.machine(),
            "requested": requested,
            "effective": effective,
            "available": available,
            "precision": "float32",
            "known_limitations": list(_KNOWN_LIMITATIONS.get(effective, ())),
        }
        if effective == "cuda":
            description["device_name"] = torch.cuda.get_device_name(device)
        return description

    def torch_device(self, requested: str):
        """Return a ``torch.device`` for the requested backend."""

        torch = _torch()
        return torch.device(str(self.resolve(requested)["effective"]))


__all__ = ["TorchDeviceResolver", "available_devices"]
