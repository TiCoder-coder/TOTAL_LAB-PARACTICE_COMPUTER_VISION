# PYTORCH_FRAMEWORK_RULES — PYTORCH ARCHITECTURE & DEVICE GOVERNANCE

> **Defines universal PyTorch engineering standards, device-agnostic execution rules, seeding protocols, and security practices.**
>
> **Primary principle:** Dynamic Device · Deterministic Seed · Safe Checkpoint Load · Eval-Only Inference

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Framework-PyTorch-0B1220?style=for-the-badge&logo=pytorch&logoColor=EE4C2C" alt="PyTorch" />
<img src="https://img.shields.io/badge/Device-CPU%20%2B%20CUDA-0B1220?style=for-the-badge&logo=nvidia&logoColor=76B900" alt="CPU + CUDA" />
<img src="https://img.shields.io/badge/Load-weights__only%3DTrue-0B1220?style=for-the-badge&logo=shield&logoColor=00C853" alt="Safe Load" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>5</strong><br/>Rule Chapters</td>
<td align="center"><strong>≤4GB</strong><br/>Default VRAM Ceiling</td>
<td align="center"><strong>5</strong><br/>RNG Sources Seeded</td>
<td align="center"><strong>5</strong><br/>Compliance Checklist Items</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>0</strong><br/>Hardcoded `cuda` / `cuda:0`</td>
<td align="center"><strong>100%</strong><br/>Determinism Enforced</td>
<td align="center"><strong>100%</strong><br/>`weights_only=True` Loaded</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `PYTORCH_FRAMEWORK_RULES.md` |
| **Purpose** | Behavior rule — PyTorch architecture & device governance |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `torch`, `torch.utils.data`; cross-references `LOGGING_CHECKPOINT_RULES.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> KHÔNG hardcode `cuda` hoặc `cuda:0`. Mọi `torch.load` PHẢI đặt `weights_only=True`. Seed: random/numpy/torch/CUDA + cuDNN deterministic + benchmark=False.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Device Agnostic Execution & VRAM Targets | [2](#sec-2) | Determinism & Seeding Protocol |
| [3](#sec-3) | Safe Checkpoint Serialization | [4](#sec-4) | Training Telemetry & Monitoring |
| [5](#sec-5) | PyTorch Compliance Checklist | [6](#sec-6) | Acknowledgement & Signatures |

---

<a id="sec-1"></a>

## 🧭 1. DEVICE AGNOSTIC EXECUTION & VRAM TARGETS

- **Motivation/Background**: Deep learning codebases fail across heterogeneous team hardware when device placement is hardcoded, seeds are omitted, VRAM ceilings are ignored, or checkpoints are loaded insecurely.
- **Purpose**: Define universal PyTorch engineering standards, device-agnostic execution rules, seeding protocols, and security practices.
- **Overview Pipeline**: Enforced across all model definitions (`src/models/`), dataloaders (`src/data/`), training loops (`src/training/`), and evaluations (`src/eval/`).
- **Detailed Plan**: §1 Device Agnostic Execution & VRAM Targets; §2 Determinism & Seeding; §3 Safe Checkpoint Serialization (`weights_only=True`); §4 Compliance Checklist.
- **References**: `torch`, `torch.utils.data`, `.agents/rules/LOGGING_CHECKPOINT_RULES.md`, `.agents/rules/COMPUTER_VISION_RULES.md`.
- **Created**: 2026-08-01T00:00:00+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

### 1.1 Dynamic Device Selection

Never hardcode `"cuda"` or `"cuda:0"`. Always select the device dynamically:

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
```

### 1.2 Headless & CI Execution

All models, dataloaders, and tests must be fully capable of executing on CPU without CUDA available.

### 1.3 VRAM Ceilings & Mixed Precision

- Design default configurations for modest GPU budgets (e.g. ≤4GB VRAM ceiling).
- Use mixed precision (`torch.cuda.amp.autocast()` or `torch.amp.autocast('cuda')`) where applicable.
- Use gradient accumulation when large effective batch sizes are required.

[⬆ Back to top](#pytorch_framework_rules--pytorch-architecture--device-governance)

---

<a id="sec-2"></a>

## 🧭 2. DETERMINISM & SEEDING PROTOCOL

All training entry points and deterministic experiments must invoke a canonical seeding function:

```python
import random
import numpy as np
import torch

def set_seed(seed: int = 42) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False
```

[⬆ Back to top](#pytorch_framework_rules--pytorch-architecture--device-governance)

---

<a id="sec-3"></a>

## 🧭 3. SAFE CHECKPOINT SERIALIZATION

### 3.1 Security Policy

Always load model weights with `weights_only=True` to prevent arbitrary code execution vulnerabilities:

```python
checkpoint = torch.load(checkpoint_path, map_location=device, weights_only=True)
```

### 3.2 Full-State Serialization

Checkpoints must save complete training state (`model_state_dict`, `optimizer_state_dict`, `scheduler_state_dict`, `epoch`, `global_step`, `rng_state`, `config`) per [.agents/rules/LOGGING_CHECKPOINT_RULES.md](LOGGING_CHECKPOINT_RULES.md).

[⬆ Back to top](#pytorch_framework_rules--pytorch-architecture--device-governance)

---

<a id="sec-4"></a>

## 🧭 4. TRAINING TELEMETRY & MONITORING

- Training loops should integrate real-time logging (e.g. TensorBoard or structured JSONL history).
- Log directories must be nested under `experiments/runs/<ts>_<run_name>/`.
- Evaluation must explicitly disable gradient computation (`@torch.no_grad()` or `with torch.no_grad():`) and set models to `.eval()`.

[⬆ Back to top](#pytorch_framework_rules--pytorch-architecture--device-governance)

---

<a id="sec-5"></a>

## 🧭 5. PYTORCH COMPLIANCE CHECKLIST

- [ ] Device selected dynamically via `torch.device`.
- [ ] Seeds initialized using `set_seed()`.
- [ ] All `torch.load` calls explicitly enforce `weights_only=True`.
- [ ] No CUDA assumption in test suites or base utility modules.
- [ ] Evaluation passes use `model.eval()` and `torch.no_grad()`.

[⬆ Back to top](#pytorch_framework_rules--pytorch-architecture--device-governance)

---

<a id="sec-6"></a>

## 🧭 6. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/rules/PYTORCH_FRAMEWORK_RULES.md](PYTORCH_FRAMEWORK_RULES.md); SHA-256 trước ký: `cffd8ee05a4a057b344cf1d17224b8c1388b8c8ef250783cb5aa8e1d930d763a`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#pytorch_framework_rules--pytorch-architecture--device-governance)
