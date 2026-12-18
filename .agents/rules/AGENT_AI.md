# AGENT_AI — AI AGENT BEHAVIOR, ENGINEERING PHILOSOPHY & WORKFLOW

> **Defines the binding engineering philosophy, communication rules, six-stage workflow lifecycle, and operational constraints for AI agents working in this repository.**
>
> **Primary principle:** Read-First · No Silent Drift · Verified Evidence · AUDIT → PLAN → IMPLEMENT → VERIFY → COMMIT → MERGE

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/AGENT-Engineering%20Assistant-0B1220?style=for-the-badge&logo=openai&logoColor=FFFFFF" alt="AI Engineering Assistant" />
<img src="https://img.shields.io/badge/Workflow-Six--Stage-0B1220?style=for-the-badge&logo=githubactions&logoColor=2F81F7" alt="Six-Stage Workflow" />
<img src="https://img.shields.io/badge/Scope-Constitutional%20Rule-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="Constitutional Rule" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>4</strong><br/>Rule Chapters</td>
<td align="center"><strong>6</strong><br/>Workflow Stages</td>
<td align="center"><strong>5</strong><br/>Handoff Anchors</td>
<td align="center"><strong>4</strong><br/>Hard Operational Constraints</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>0</strong><br/>Silent Drift Allowed</td>
<td align="center"><strong>0</strong><br/>Unverified Claims</td>
<td align="center"><strong>100%</strong><br/>Evidence-Based Reporting</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `AGENT_AI.md` |
| **Purpose** | Behavior rule — Core agent philosophy, 6-stage workflow, inter-agent handoff, hard constraints |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/rules/AGENT_AI.md`; cross-references `CODEBASE_AUDIT.md`, `MD_CONVENTION.md`, `CREATE_FOLDER_STRUCTURE_TEMPLATE.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Mọi AI agent phải đọc file rule này và toàn bộ `.agents/rules/` trước khi bắt đầu task. Không silent drift giữa tài liệu và code; mọi divergence phải được báo cáo, không tự "sửa".

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Core Agent Philosophy | [2](#sec-2) | The Six-Stage Workflow Lifecycle |
| [3](#sec-3) | Inter-Agent Handoff Protocol | [4](#sec-4) | Hard Operational Constraints |
| [5](#sec-5) | Acknowledgement & Signatures | | |

---

<a id="sec-1"></a>

## 🧭 1. CORE AGENT PHILOSOPHY

- **Motivation/Background**: AI agent interactions often suffer from ungrounded assumptions, silent hallucinated path changes, drift between documentation and code, and lack of structured verification before code execution.
- **Purpose**: Define the binding engineering philosophy, communication rules, six-stage workflow lifecycle, and operational constraints for AI agents working in this repository.
- **Overview Pipeline**: Derived from lessons learned in multi-phase project consolidation and codified as an immutable constitutional governance rule.
- **Detailed Plan**: §1 Core Agent Philosophy; §2 Six-Stage Engineering Workflow (AUDIT → PLAN → IMPLEMENT → VERIFY → COMMIT → MERGE); §3 Inter-Agent Handoff Standards; §4 Hard Operational Constraints.
- **References**: `.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md`, `.agents/rules/CODEBASE_AUDIT.md`, `.agents/rules/MD_CONVENTION.md`.
- **Created**: 2026-07-25T00:00:00+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

### 1.1 Philosophical Pillars

| # | Pillar | Description |
|---:|---|---|
| 1 | **Second Brain, Not Second-Guesser** | The agent maintains project memory through structured documentation so human engineers and subsequent agents do not suffer context burnout. |
| 2 | **Read First, Act Second** | Before executing code changes, the agent must read the constitutional rules under `.agents/rules/` and current project state in `docs/`. |
| 3 | **No Silent Drift** | Any divergence between documentation and code is a blocker to be reported, not something to silently "fix" without human alignment. |
| 4 | **Verified Evidence Over Claims** | Never state that tests passed or a model works without citing exact commands, execution logs, and 5W1H empirical context. |

[⬆ Back to top](#agent_ai--ai-agent-behavior-engineering-philosophy--workflow)

---

<a id="sec-2"></a>

## 🧭 2. THE SIX-STAGE WORKFLOW LIFECYCLE

All non-trivial engineering tasks MUST progress through these six distinct stages:

```text
AUDIT ──► PLAN ──► IMPLEMENT ──► VERIFY ──► COMMIT ──► MERGE
```

### 2.1 Stage 1 — AUDIT (Strictly Read-Only)

- Inspect the current working tree, Git status, and active dependencies.
- Catch drift between documentation claims and real source code per [.agents/rules/CODEBASE_AUDIT.md](CODEBASE_AUDIT.md).
- Identify risks, constraints, and dependencies before modifying any file.

### 2.2 Stage 2 — PLAN (Proposal & Design)

- Formulate a minimal, concrete implementation plan.
- Map out files to be created, modified, or moved.
- State verification steps in advance.
- Present plan to human engineer for approval when design choices exist.

### 2.3 Stage 3 — IMPLEMENT (Minimal Targeted Execution)

- Modify only authorized files.
- Adhere strictly to [.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md](../templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md) and [.agents/rules/NAMING_CONVENTION.md](NAMING_CONVENTION.md).
- Keep implementation modular, preserving existing working interfaces.
- Update timestamps on all touched `.md` files per [.agents/rules/MD_CONVENTION.md](MD_CONVENTION.md).

### 2.4 Stage 4 — VERIFY (Local Non-Destructive Testing)

- Run smoke tests on modified scripts before full execution.
- Run the test suite: `pytest tests/ -q`.
- Check dependency integrity: `python -m pip check`.
- Verify package imports cleanly from root: `python -c "import src"`.
- Run restricted linter: `ruff check`.

### 2.5 Stage 5 — COMMIT (Atomic & Descriptive)

- Stage only intended files (never stage secrets, `.venv`, or untracked binary data).
- Write conventional commit messages: `feat(...)`, `fix(...)`, `chore(...)`, `docs(...)`.
- Verify clean working tree after commit.

### 2.6 Stage 6 — MERGE (Controlled Integration Gate)

- Run pre-merge verification.
- Always use `--no-ff` when merging feature/consolidation branches into `main` to preserve explicit architectural history.
- Tag significant release milestones (e.g. `v1.0.0`).

> [!NOTE]
> Mỗi stage có output riêng và verification riêng. Không được skip stage; nếu skip vì "không quan trọng", phải nêu lý do trong plan và được Human đồng ý.

[⬆ Back to top](#agent_ai--ai-agent-behavior-engineering-philosophy--workflow)

---

<a id="sec-3"></a>

## 🧭 3. INTER-AGENT HANDOFF PROTOCOL

When work is paused, interrupted, or handed off between sessions/agents:

### 3.1 Mandatory Steps

| # | Step | Description |
|---:|---|---|
| 1 | **Document Current State** | Update the active status file (`docs/progress/<PHASE>_STATUS.md`) or write a dedicated handoff note (`docs/shared/HANDOFF_<TOPIC>.md`). |
| 2 | **Record 5 Key Anchors** | See anchor table below. |

### 3.2 The 5 Key Anchors

| # | Anchor | Description |
|---:|---|---|
| 1 | Exact Git branch and HEAD commit hash. | Pinpoint revision state. |
| 2 | Cleanliness of working tree. | `git status --short` result. |
| 3 | Exact state of passing/failing tests. | `pytest tests/ -q` snapshot. |
| 4 | Blockers or open decisions requiring human resolution. | What is waiting on Human. |
| 5 | Immediate next step command to resume execution. | Single concrete next command. |

[⬆ Back to top](#agent_ai--ai-agent-behavior-engineering-philosophy--workflow)

---

<a id="sec-4"></a>

## 🧭 4. HARD OPERATIONAL CONSTRAINTS

| # | Constraint | Reference |
|---:|---|---|
| 1 | **Never Train in Notebooks:** All training loops must execute as reproducible scripts with full-state checkpointing. | [→ rules/LOGGING_CHECKPOINT_RULES.md](LOGGING_CHECKPOINT_RULES.md) |
| 2 | **Never Overwrite Raw Data:** `data/raw/` is strictly read-only. | — |
| 3 | **No Unbounded Package Versions:** Avoid unpinned wildcards in core deep learning dependencies. | — |
| 4 | **No Destructive Operations Without Confirmation:** Never reset Git history, delete checkpoints, or purge runs directories without explicit human authorization. | — |

[⬆ Back to top](#agent_ai--ai-agent-behavior-engineering-philosophy--workflow)

---

<a id="sec-5"></a>

## 🧭 5. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/rules/AGENT_AI.md](AGENT_AI.md); SHA-256 trước ký: `5bb210bbcaa1a5090a2d8896361066cf1312d1569857bc7e71f177db38f1cccf`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#agent_ai--ai-agent-behavior-engineering-philosophy--workflow)
