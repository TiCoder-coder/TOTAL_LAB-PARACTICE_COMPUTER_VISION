# MD_CONVENTION — MARKDOWN FORMATTING & METADATA STANDARD

> **Defines the mandatory 7-field header (including metadata and update timestamps), anchor/TOC rules, clickable cross-reference standards, and lifecycle conventions for all `.md` files.**
>
> **Primary principle:** Consistent Header · ISO 8601 Timestamps · Working Cross-References · Lifecycle Status Visible

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Header-7%20Fields-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="7-Field Header" />
<img src="https://img.shields.io/badge/Time-ISO%208601-0B1220?style=for-the-badge&logo=clockify&logoColor=00C853" alt="ISO 8601" />
<img src="https://img.shields.io/badge/Links-Active%20Refs-0B1220?style=for-the-badge&logo=link&logoColor=FFFFFF" alt="Active References" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>6</strong><br/>Rule Chapters</td>
<td align="center"><strong>7</strong><br/>Mandatory Header Fields</td>
<td align="center"><strong>5</strong><br/>Lifecycle Statuses</td>
<td align="center"><strong>0</strong><br/>Bare Numbers Allowed</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>100%</strong><br/>Last Updated Refreshed</td>
<td align="center"><strong>0</strong><br/>Bare Path Mentions</td>
<td align="center"><strong>100%</strong><br/>Working Cross-Reference Links</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `MD_CONVENTION.md` |
| **Purpose** | Behavior rule — Markdown formatting & metadata standard |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/rules/MD_CONVENTION.md`; cross-references `CREATE_FOLDER_STRUCTURE_TEMPLATE.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Mọi file `.md` trong repo PHẢI mở đầu bằng header 7-field đúng thứ tự. Mỗi lần agent chỉnh sửa file PHẢI refresh `Last Updated` về thời điểm hiện tại.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Required Header Specification (7 Fields) | [2](#sec-2) | Markdown Update-Timestamp Standard |
| [3](#sec-3) | Document Lifecycle Statuses | [4](#sec-4) | Mandatory Cross-Reference Links |
| [5](#sec-5) | Conventions | [6](#sec-6) | Self-Review Before Finalizing |
| [7](#sec-7) | Acknowledgement & Signatures | | |

---

<a id="sec-1"></a>

## 🧭 1. REQUIRED HEADER SPECIFICATION (7 FIELDS)

- **Motivation/Background**: Project documentation across audits, phase specifications, bug reports, and experiment records requires consistent structure and strict temporal traceability to avoid confusion between current, stale, and superseded artifacts.
- **Purpose**: Define the mandatory 7-field header (including metadata and update timestamps), anchor/TOC rules, clickable cross-reference standards, and lifecycle conventions for all `.md` files.
- **Overview Pipeline**: Formulated during project consolidation refactoring and applied universally across all project documentation.
- **Detailed Plan**: §1 Required Header Specification; §2 Markdown Update-Timestamp Standard; §3 Document Lifecycle Statuses; §4 Mandatory Cross-Reference Links; §5 Conventions Table; §6 Self-Review Checklist.
- **References**: `.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md`, `.agents/rules/MD_CONVENTION.md`.
- **Created**: 2026-07-25T00:00:00+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

Every Markdown file created or updated in this repository MUST start with the standard 7-field header block in exact order:

```markdown
# <Title>

- **Motivation/Background**: 1–3 sentences — why this doc exists.
- **Purpose**: one sentence — what this doc achieves.
- **Overview Pipeline**: 1–2 sentences — the process that produced this content.
- **Detailed Plan**: compact list of sections/subsections and what each covers.
- **References**: comma-separated libraries/tools/frameworks/rules used.
- **Created**: YYYY-MM-DDTHH:MM:SS±HH:MM (ISO 8601 with explicit timezone offset)
- **Last Updated**: YYYY-MM-DDTHH:MM:SS±HH:MM (ISO 8601 with explicit timezone offset)

---
```

[⬆ Back to top](#md_convention--markdown-formatting--metadata-standard)

---

<a id="sec-2"></a>

## 🧭 2. MARKDOWN UPDATE-TIMESTAMP STANDARD

### 2.1 Exact Rules

| # | Rule | Detail |
|---:|---|---|
| 1 | **Format** | Standard ISO 8601 extended format with explicit timezone offset: `YYYY-MM-DDTHH:MM:SS±HH:MM` (e.g. `2026-09-06T20:55:00+07:00`). |
| 2 | **Timezone Convention** | Use the local project timezone offset (e.g. `+07:00` or UTC `Z`). Never omit the timezone designator. |
| 3 | **Creation Timestamp (`Created`)** | Set once when the file is created. Never modified afterwards. |
| 4 | **Update Timestamp (`Last Updated`)** | Must be updated **every time** the file is edited or touched by an agent or human. Any agent performing modifications to a `.md` file is strictly required to refresh `Last Updated` to the current execution time. |
| 5 | **Handling Existing Markdown Files Without Timestamps** | When an agent encounters an older `.md` file lacking timestamp fields, the agent **must not** blindly overwrite the file just to add timestamps. However, when the agent is legitimately modifying or updating an existing `.md` file as part of a task, it **must backfill** both `Created` (estimated from git history or set to current timestamp) and `Last Updated` (current execution time). |

[⬆ Back to top](#md_convention--markdown-formatting--metadata-standard)

---

<a id="sec-3"></a>

## 🧭 3. DOCUMENT LIFECYCLE STATUSES

For documents that track plans, audits, bug fixes, or phase specifications, include a lifecycle badge or status line directly beneath the header:

| Status | Meaning |
|---|---|
| `[STATUS: DRAFT]` | Initial proposal under active creation. |
| `[STATUS: ACTIVE]` | Current authoritative source of truth for implementation. |
| `[STATUS: COMPLETED]` | Milestone, experiment, or task successfully completed and verified. |
| `[STATUS: SUPERSEDED by <relative_link>]` | Retained for historical provenance, but replaced by a newer specification. |
| `[STATUS: ARCHIVED]` | Preserved historical record, no longer maintained. |

[⬆ Back to top](#md_convention--markdown-formatting--metadata-standard)

---

<a id="sec-4"></a>

## 🧭 4. MANDATORY CROSS-REFERENCE LINKS

- **Whenever a file, module, notebook, rule, or artifact path is mentioned in AI-generated Markdown, it MUST be a working cross-reference link** — never bare text. This prevents silent path rot and documentation drift.
- **Link Formats:**

| Format | Example |
|---|---|
| Same tree / relative link | `src/training/train_model.py`, `notebooks/01_eda.ipynb` |
| Section jumps | `.agents/rules/LOGGING_CHECKPOINT_RULES.md#5-resume-procedure` |
| External documentation | Canonical URLs (`https://pytorch.org/docs/...`) |
| Canonical Model/Dataset Hubs | Direct markdown links to model repositories (e.g. Hugging Face [`distilbert-base-uncased`](https://huggingface.co/distilbert-base-uncased)) or official dataset sites. |

[⬆ Back to top](#md_convention--markdown-formatting--metadata-standard)

---

<a id="sec-5"></a>

## 🧭 5. CONVENTIONS

| Rule | Requirement |
|---|---|
| **Header Timestamps** | Mandatory `Created` and `Last Updated` in ISO 8601 (`YYYY-MM-DDTHH:MM:SS±HH:MM`). |
| **Single-variable principle** | One changed factor per experiment; explicitly state what is held constant. |
| **Cross-reference links** | Mandatory relative markdown links for all code, notebook, config, and doc paths. |
| **Output dirs** | `experiments/runs/<ts>_<run>/` (run state), `experiments/results/<experiment>/` (consolidated outputs). |
| **Notebook headers** | Follow `NOTEBOOK_HEADER_CONVENTION.md` including `## References` and timestamp. |
| **Results (5W1H)** | Every reported metric carries full 5W1H context per `RESULTS_REPORTING.md`. |
| **Separators** | `---` after header and between major sections. |

[⬆ Back to top](#md_convention--markdown-formatting--metadata-standard)

---

<a id="sec-6"></a>

## 🧭 6. SELF-REVIEW BEFORE FINALIZING

- [ ] All 7 required header fields present (including `Created` and `Last Updated`).
- [ ] `Last Updated` timestamp refreshed to current time.
- [ ] Table of Contents anchors resolve cleanly.
- [ ] Every file, notebook, script, and directory mention is an active, working relative link.
- [ ] Document lifecycle status indicated if applicable (e.g. active vs superseded).
- [ ] No stale, hardcoded paths copied from other projects.

[⬆ Back to top](#md_convention--markdown-formatting--metadata-standard)

---

<a id="sec-7"></a>

## 🧭 7. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/rules/MD_CONVENTION.md](MD_CONVENTION.md); SHA-256 trước ký: `570868d001235fcd244cf382b0f65678ef1843980c9b33e4b909a77b95dca83d`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#md_convention--markdown-formatting--metadata-standard)
