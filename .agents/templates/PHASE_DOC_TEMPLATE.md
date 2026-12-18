# PHASE_DOC_TEMPLATE — PIPELINE PHASE TECHNICAL SPECIFICATION TEMPLATE

> **Comprehensive specification of a single pipeline phase, including I/O contracts, execution commands, and edge cases. Place at `docs/phases/<PHASE_NAME>.md`.**
>
> **Primary principle:** Scope Clear · I/O Contracts Explicit · Edge Cases Captured · Acceptance Testable

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Doc-Phase%20Spec-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="Phase Spec" />
<img src="https://img.shields.io/badge/Sections-5%20Chapters-0B1220?style=for-the-badge&logo=layers&logoColor=FFFFFF" alt="5 Chapters" />
<img src="https://img.shields.io/badge/Acceptance-Testable-0B1220?style=for-the-badge&logo=checkmarx&logoColor=00C853" alt="Testable" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>5</strong><br/>Template Sections</td>
<td align="center"><strong>4</strong><br/>Metadata Fields</td>
<td align="center"><strong>4</strong><br/>Status States</td>
<td align="center"><strong>0</strong><br/>Vague Contracts Allowed</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>100%</strong><br/>Inputs/Outputs Declared</td>
<td align="center"><strong>100%</strong><br/>Edge Cases Captured</td>
<td align="center"><strong>100%</strong><br/>Command Reproducible</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `PHASE_DOC_TEMPLATE.md` |
| **Purpose** | Standardized skeleton — Pipeline phase technical specification |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/rules/MD_CONVENTION.md`, `.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Phase spec PHẢI chứa: I/O contracts (shape, type), execution command, edge cases, và acceptance criteria. KHÔNG mơ hồ "phase hỗ trợ X" — phải nói rõ shape, dtype, range.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Scope & Objective | [2](#sec-2) | Input & Output Contracts |
| [3](#sec-3) | Execution Pipeline | [4](#sec-4) | Technical Specification & Edge Cases |
| [5](#sec-5) | Associated Links | [6](#sec-6) | Acknowledgement & Signatures |

---

<a id="header-skeleton"></a>

## 📋 TEMPLATE HEADER (COPY-PASTE INTO NEW PHASE FILE)

> **Bản skeleton phía dưới được giữ nguyên — đây là phần người dùng copy khi tạo phase spec mới.**

```markdown
# <PHASE_NAME>.md — Pipeline Phase Technical Specification

- **Motivation/Background**: Deep learning pipeline phases (data prep, feature engineering, modeling, training, evaluation) fail when interfaces, expected shapes, and failure modes are unstated.
- **Purpose**: Provide a comprehensive specification of a single pipeline phase, including I/O contracts, execution commands, and edge cases.
- **Overview Pipeline**: Copy to `docs/phases/<PHASE_NAME>.md` when planning a new pipeline stage.
- **Detailed Plan**: §1 Name & Scope; §2 Input & Output Contracts; §3 Execution Pipeline; §4 Technical Specification & Edge Cases; §5 Associated Links.
- **References**: `.agents/rules/MD_CONVENTION.md`, `.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md`.
- **Created**: YYYY-MM-DDTHH:MM:SS±HH:MM
- **Last Updated**: YYYY-MM-DDTHH:MM:SS±HH:MM
```

### Metadata

- **Phase ID**: `<e.g. PHASE-02>`
- **Phase Name**: `<e.g. Data Loading & Augmentation Pipeline>`
- **Status**: [To Do | In Progress | Completed | Blocked]
- **Target Modules**: [`src/data/...`](...)

[⬆ Back to top](#phase_doc_template--pipeline-phase-technical-specification-template)

---

<a id="sec-1"></a>

## 🧭 1. SCOPE & OBJECTIVE

### 1.1 Background

<Why this phase exists. What problem it addresses in the overall project lifecycle.>

### 1.2 Goals & Acceptance Criteria

- [ ] Concretely what "done" looks like for this phase
- [ ] Deterministic output shapes and types verified
- What this phase explicitly does **NOT** attempt to solve

---

<a id="sec-2"></a>

## 🧭 2. INPUT & OUTPUT CONTRACTS

- **Inputs**:
  - Source data: [`data/raw/...`](...)
  - Config file: [`configs/...`](...)
- **Outputs**:
  - Processed artifacts: [`data/processed/...`](...)
  - Verified schema: tensor shape `(B, C, H, W)`, dtype `torch.float32`

---

<a id="sec-3"></a>

## 🧭 3. EXECUTION PIPELINE

```text
src/data/dataset.py ──► src/data/transforms.py ──► src/data/dataloader.py
```

Command-line invocation:

```bash
python -m src.data.inspection --config configs/data.yaml
```

---

<a id="sec-4"></a>

## 🧭 4. TECHNICAL SPECIFICATION & EDGE CASES

- **Parameters & Hyperparameters**: <e.g. batch size, num workers, normalization constants>
- **Known Gotchas & Failure Modes**: <e.g. multi-processing worker deadlocks, memory leaks>
- **Code Links**: [`src/data/transforms.py`](...)

---

<a id="sec-5"></a>

## 🧭 5. ASSOCIATED LINKS

- Live Progress Status: [`docs/progress/<PHASE>_STATUS.md`](...)
- Unit Tests: [`tests/test_dataloader.py`](...)
- Master Overview: [`docs/README.md`](...)

---

<a id="sec-6"></a>

## 🧭 6. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/templates/PHASE_DOC_TEMPLATE.md](PHASE_DOC_TEMPLATE.md); SHA-256 trước ký: `b2f31da5a27fa1994f588c51c519523b640ee8bc5261d2f5dcaa5fe13dd0ee51`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#phase_doc_template--pipeline-phase-technical-specification-template)
