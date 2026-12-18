# README — AI AGENT CONSTITUTION (`.agents/`)

> **Project-wide immutable governance layer for AI coding agents. Defines permanent behavior rules, quality gates, coding standards, and document skeletons that remain stable across all project phases.**
>
> **Primary principle:** Read-First · No Silent Drift · Audit Before Multi-File Tasks · Documentation Lives in `docs/`

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/AGENTS-Constitution-0B1220?style=for-the-badge&logo=openai&logoColor=FFFFFF" alt="Agent Constitution" />
<img src="https://img.shields.io/badge/Six--Stage-AUDIT→MERGE-0B1220?style=for-the-badge&logo=githubactions&logoColor=2F81F7" alt="Six-Stage Workflow" />
<img src="https://img.shields.io/badge/Scope-Immutable%20Rules-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="Immutable Rules" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>10</strong><br/>Shared Rule Chapters</td>
<td align="center"><strong>10</strong><br/>Standard Templates</td>
<td align="center"><strong>6</strong><br/>Engineering Lifecycle Stages</td>
<td align="center"><strong>0</strong><br/>Evolving Project Memory Here</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>0</strong><br/>Silent Drift Allowed</td>
<td align="center"><strong>0</strong><br/>Unverified AI Output</td>
<td align="center"><strong>100%</strong><br/>Reviewable Decisions</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `README.md` |
| **Purpose** | AI Agent constitution — immutable governance layer for AI coding agents |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/` directory; cross-references `docs/`, `.agents/rules/`, `.agents/templates/` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> `/agents` là **immutable constitution**, không phải nơi chứa tài liệu động. Mọi evolving project knowledge, research notes, phase specifications, experiment reports, bug reports và progress tracking PHẢI sống trong `/docs`, không phải ở đây. AI Agent phải đọc `.agents/rules/` và `.agents/templates/` trước khi thực hiện task.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Constitutional Architecture | [2](#sec-2) | Distinction Between `/agents` and `/docs` |
| [3](#sec-3) | Working Rules Summary | [4](#sec-4) | Document Inventory & Cross-References |
| [5](#sec-5) | Acknowledgement & Signatures | | |

---

<a id="sec-1"></a>

## 🧭 1. CONSTITUTIONAL ARCHITECTURE

- **Motivation/Background**: This directory serves as the immutable project-wide governance layer for AI coding agents. Mixing dynamic project status, research notes, and experiment outputs into `/agents` causes severe drift, context overload, and high consolidation overhead.
- **Purpose**: Define permanent behavior rules, quality gates, coding standards, and document skeletons that remain stable across all project phases.
- **Overview Pipeline**: Consulted at session initialization → enforced during implementation → verified before commits and merges.
- **Detailed Plan**: §1 Constitutional Architecture; §2 Active Rules Directory; §3 Standard Document Templates; §4 Strict Boundary Between `/agents` and `/docs`.
- **References**: `.agents/rules/`, `.agents/templates/`, `docs/`.
- **Created**: 2026-07-25T00:00:00+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

Per verified engineering standards, `/agents` is strictly an **immutable constitution**, containing only universal rules and reusable templates:

```text
agents/
├── README.md                          # This file (governance index)
├── rules/                             # What the AI agent MUST consistently do
│   ├── AGENT_AI.md                    # Core behavior layer, 6-stage workflow & prompting rules
│   ├── CODEBASE_AUDIT.md              # Drift audit procedure & gate
│   ├── COMMIT_CONVENTION.md           # Commit messages & Companion-Doc standard
│   ├── CREATE_FOLDER_STRUCTURE_TEMPLATE.md            # Canonical repository directory layout
│   ├── LOGGING_CHECKPOINT_RULES.md    # Script-only training & full-state checkpoint rules
│   ├── MD_CONVENTION.md               # Markdown formatting, timestamps & clickable link standards
│   ├── NAMING_CONVENTION.md           # File, code, and experiment naming rules
│   ├── NOTEBOOK_HEADER_CONVENTION.md  # Standardized notebook first-cell headers
│   ├── PYTORCH_FRAMEWORK_RULES.md     # PyTorch device/seed/VRAM/eval rules
│   ├── COMPUTER_VISION_RULES.md       # CV split/data/augmentation/metrics/evidence rules
│   └── RESULTS_REPORTING.md           # 5W1H empirical reporting protocol
└── templates/                         # Standardized document skeletons
    ├── BUG_TEMPLATE.md                # Bug report skeleton
    ├── CODEBASE_AUDIT_TEMPLATE.md     # Audit report skeleton
    ├── EXPERIMENT_TEMPLATE.md         # Experiment report skeleton
    ├── PHASE_DOC_TEMPLATE.md          # Pipeline phase specification skeleton
    ├── PROGRESS_STATUS_TEMPLATE.md    # Phase progress tracking skeleton
    ├── PROJECT_ROADMAP_TEMPLATE.md    # Milestone & execution roadmap skeleton
    └── SMOKE_TEST_CHECKLIST.md        # Pre-execution verification checklist
```

[⬆ Back to top](#readme--ai-agent-constitution-agents)

---

<a id="sec-2"></a>

## 🧭 2. DISTINCTION BETWEEN `/agents` AND `/docs`

To keep projects clean, verifiable, and free of context rot:

| Layer | Location | Content | Lifecycle |
|---|---|---|---|
| **Constitution** | `/agents` | ONLY universal rules and document templates that dictate what the agent MUST consistently do. | Immutable across phases; does NOT change or accumulate project outputs. |
| **Memory** | `/docs` | All evolving project knowledge, research briefs, stage phase specifications, experiment reports, bug reports, and progress tracking files. | Continuously updated as the project progresses. |

### Document Type Mapping (in `/docs`)

| Subfolder | Content | Example |
|---|---|---|
| `docs/phases/` | Technical phase specifications | `<PHASE>.md` |
| `docs/progress/` | Live task status files | `<PHASE>_STATUS.md` |
| `docs/experiments/` | Empirical logs and hypothesis reports | `EXP_<NN>_<DESC>.md` |
| `docs/bugs/` | Documented bug reports | `BUG_<NN>_<SHORT>.md` |
| `docs/shared/` | Shared SOPs, setup manuals, handoffs | `HOW_TO_SETUP_AI_AGENT.md` |

> [!TIP]
> Khi bạn muốn viết một tài liệu mới cho dự án, hãy tự hỏi: "Tài liệu này có phải quy tắc vĩnh viễn cho mọi phase, hay là kết quả/đầu vào cụ thể cho phase hiện tại?" Nếu là quy tắc → `/agents`. Nếu là kết quả cụ thể → `/docs`.

[⬆ Back to top](#readme--ai-agent-constitution-agents)

---

<a id="sec-3"></a>

## 🧭 3. WORKING RULES SUMMARY

| # | Rule | Anchor |
|---:|---|---|
| 1 | **Mandatory Codebase Audit**: Run [rules/CODEBASE_AUDIT.md](rules/CODEBASE_AUDIT.md) before multi-file tasks to prevent drift. | [→](rules/CODEBASE_AUDIT.md) |
| 2 | **Six-Stage Lifecycle**: Execute every task through `AUDIT → PLAN → IMPLEMENT → VERIFY → COMMIT → MERGE`. | [→](rules/AGENT_AI.md) |
| 3 | **Script-Only Training**: Training loops must run from `src/` scripts with full-state checkpointing; notebooks are strictly for testing, visualization, and analysis. | [→](rules/LOGGING_CHECKPOINT_RULES.md) |
| 4 | **Markdown Timestamps & Links**: All `.md` files must carry 7-field headers with ISO 8601 timestamps and active cross-reference links. | [→](rules/MD_CONVENTION.md) |
| 5 | **5W1H Results Reporting**: Every reported metric must include What, Why, When, Where, Who, and How context. | [→](rules/RESULTS_REPORTING.md) |
| 6 | **PyTorch Framework Hygiene**: Enforce `set_seed()`, device-agnostic execution, `weights_only=True`, and VRAM targets. | [→](rules/PYTORCH_FRAMEWORK_RULES.md) |
| 7 | **CV Data Discipline**: Split by source (no leakage), deterministic preprocessing fit on `train`, train-only augmentation, task-matched metrics, and visual evidence. | [→](rules/COMPUTER_VISION_RULES.md) |

[⬆ Back to top](#readme--ai-agent-constitution-agents)

---

<a id="sec-4"></a>

## 🧭 4. DOCUMENT INVENTORY & CROSS-REFERENCES

| File | Type | Purpose |
|---|---|---|
| [README.md](README.md) | Governance index | This file |
| [rules/AGENT_AI.md](rules/AGENT_AI.md) | Behavior rule | Core 6-stage workflow & hard constraints |
| [rules/CODEBASE_AUDIT.md](rules/CODEBASE_AUDIT.md) | Behavior rule | Drift audit checklist & gate |
| [rules/COMMIT_CONVENTION.md](rules/COMMIT_CONVENTION.md) | Behavior rule | Commit messages & `Companion-Doc:` trailer |
| [rules/LOGGING_CHECKPOINT_RULES.md](rules/LOGGING_CHECKPOINT_RULES.md) | Behavior rule | Script-only training & full-state checkpointing |
| [rules/MD_CONVENTION.md](rules/MD_CONVENTION.md) | Behavior rule | 7-field markdown headers & timestamps |
| [rules/NAMING_CONVENTION.md](rules/NAMING_CONVENTION.md) | Behavior rule | File/code/experiment naming |
| [rules/NOTEBOOK_HEADER_CONVENTION.md](rules/NOTEBOOK_HEADER_CONVENTION.md) | Behavior rule | Standardized notebook headers |
| [rules/PYTORCH_FRAMEWORK_RULES.md](rules/PYTORCH_FRAMEWORK_RULES.md) | Behavior rule | PyTorch device/seed/VRAM/eval |
| [rules/COMPUTER_VISION_RULES.md](rules/COMPUTER_VISION_RULES.md) | Behavior rule | CV splits/augmentation/metrics/visual evidence |
| [rules/RESULTS_REPORTING.md](rules/RESULTS_REPORTING.md) | Behavior rule | 5W1H empirical reporting |
| [templates/BUG_TEMPLATE.md](templates/BUG_TEMPLATE.md) | Document skeleton | Bug report |
| [templates/CODEBASE_AUDIT_TEMPLATE.md](templates/CODEBASE_AUDIT_TEMPLATE.md) | Document skeleton | Audit report |
| [templates/EXPERIMENT_TEMPLATE.md](templates/EXPERIMENT_TEMPLATE.md) | Document skeleton | Experiment report |
| [templates/PHASE_DOC_TEMPLATE.md](templates/PHASE_DOC_TEMPLATE.md) | Document skeleton | Phase specification |
| [templates/PROGRESS_STATUS_TEMPLATE.md](templates/PROGRESS_STATUS_TEMPLATE.md) | Document skeleton | Phase progress tracking |
| [templates/PROJECT_ROADMAP_TEMPLATE.md](templates/PROJECT_ROADMAP_TEMPLATE.md) | Document skeleton | Milestone roadmap |
| [templates/SMOKE_TEST_CHECKLIST.md](templates/SMOKE_TEST_CHECKLIST.md) | Document skeleton | Pre-execution verification |

[⬆ Back to top](#readme--ai-agent-constitution-agents)

---

<a id="sec-5"></a>

## 🧭 5. ACKNOWLEDGEMENT & SIGNATURES

This section preserves historical agent signatures exactly as recorded. The constitutional content above is stable; only `Last Updated` and signature metadata are refreshed under explicit Human authorization.

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/README.md](README.md); SHA-256 trước ký: `e7b547d7523cd18279ae898f87b1541fbd015469353ea7e96c61e7dc33c4edb4`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#readme--ai-agent-constitution-agents)
