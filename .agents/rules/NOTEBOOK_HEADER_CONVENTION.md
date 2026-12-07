# NOTEBOOK_HEADER_CONVENTION — STANDARDIZED NOTEBOOK HEADERS

> **Defines the mandatory first-cell markdown header for all interactive notebooks.**
>
> **Primary principle:** Discoverable Context · Working Cross-References · No Training Loop in Notebooks

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Notebooks-Standardized-0B1220?style=for-the-badge&logo=jupyter&logoColor=FA571D" alt="Notebooks Standardized" />
<img src="https://img.shields.io/badge/Output-Script%20Only-0B1220?style=for-the-badge&logo=files&logoColor=FFFFFF" alt="Script-Only Output" />
<img src="https://img.shields.io/badge/Header-First%20Cell-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="First-Cell Header" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>3</strong><br/>Rule Chapters</td>
<td align="center"><strong>5</strong><br/>Header Required Fields</td>
<td align="center"><strong>2</strong><br/>Prohibited Behaviors</td>
<td align="center"><strong>3</strong><br/>Ref Block Categories</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>0</strong><br/>Training Loops in Notebooks</td>
<td align="center"><strong>100%</strong><br/>Working Relative Links</td>
<td align="center"><strong>100%</strong><br/>Upstream Module Links Listed</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `NOTEBOOK_HEADER_CONVENTION.md` |
| **Purpose** | Behavior rule — Standardized notebook headers |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/rules/NOTEBOOK_HEADER_CONVENTION.md`; cross-references `MD_CONVENTION.md`, `LOGGING_CHECKPOINT_RULES.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Cell đầu tiên của MỌI notebook PHẢI là Markdown cell với 5 field bắt buộc (Created, Last Updated, Author, Objective) + ## References block. KHÔNG được chứa training loop.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Standard First-Cell Template | [2](#sec-2) | Mandatory References Block |
| [3](#sec-3) | Prohibited Notebook Behaviors | [4](#sec-4) | Acknowledgement & Signatures |

---

<a id="sec-1"></a>

## 🧭 1. STANDARD FIRST-CELL TEMPLATE

- **Motivation/Background**: Jupyter notebooks frequently lack context, obscuring where their inputs come from, what scripts they depend on, or which experiment they analyze.
- **Purpose**: Define the mandatory first-cell markdown header for all interactive notebooks.
- **Overview Pipeline**: Validated during pre-commit reviews and codebase audits.
- **Detailed Plan**: §1 Standard First-Cell Template; §2 Mandatory References Block; §3 Prohibited Notebook Behaviors.
- **References**: `agents/rules/MD_CONVENTION.md`, `agents/rules/LOGGING_CHECKPOINT_RULES.md`.
- **Created**: 2026-07-25T00:00:00+07:00
- **Last Updated**: 2026-10-08T05:18:00+07:00

The very first cell of every Jupyter notebook in `notebooks/` MUST be a Markdown cell with the following structure:

```markdown
# <Notebook Title>
### <Subtitle / Context>

- **Created**: YYYY-MM-DDTHH:MM:SS±HH:MM
- **Last Updated**: YYYY-MM-DDTHH:MM:SS±HH:MM
- **Author**: <Author / Team>
- **Objective**: 1–2 sentences explaining what this notebook explores or validates.

---

## References & Consumed Artifacts

- **Source Code**: [`src/...`](../src/...)
- **Checkpoints**: [`experiments/runs/...`](../experiments/runs/...)
- **Configuration**: [`configs/...`](../configs/...)
- **Governing Rule**: [`agents/rules/LOGGING_CHECKPOINT_RULES.md`](../agents/rules/LOGGING_CHECKPOINT_RULES.md)
```

[⬆ Back to top](#notebook_header_convention--standardized-notebook-headers)

---

<a id="sec-2"></a>

## 🧭 2. MANDATORY REFERENCES BLOCK

- Every notebook must explicitly list and link all upstream Python modules from `src/` that it imports.
- Every notebook analyzing trained models must link the exact checkpoint or results file under `experiments/`.
- All links must use working relative paths.

[⬆ Back to top](#notebook_header_convention--standardized-notebook-headers)

---

<a id="sec-3"></a>

## 🧭 3. PROHIBITED NOTEBOOK BEHAVIORS

| # | Prohibition |
|---:|---|
| 1 | **NO TRAINING IN NOTEBOOKS:** Training loops (`for epoch in range(epochs):`) are strictly prohibited in notebooks. All training must be executed from scripts. |
| 2 | **NO UNTRACKED OUTPUTS:** Derived figures or tables intended for reports must be exported by scripts into `experiments/results/`. |

[⬆ Back to top](#notebook_header_convention--standardized-notebook-headers)

---

<a id="sec-4"></a>

## 🧭 4. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/rules/NOTEBOOK_HEADER_CONVENTION.md](NOTEBOOK_HEADER_CONVENTION.md); SHA-256 trước ký: `247375b053289625d573fa1d020e5170943e8de8e4632003adc487094f288ba5`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#notebook_header_convention--standardized-notebook-headers)
