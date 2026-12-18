# CODEBASE_AUDIT — DRIFT AUDIT PROCEDURE & ACCEPTANCE GATE

> **Defines the mandatory pre-task codebase audit checklist to catch drift between documentation claims and physical repository state before performing non-trivial modifications.**
>
> **Primary principle:** Catch Drift Early · Read-Only Audit · Rectify or Acknowledge Before Proceeding

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/AUDIT-Pre--Task%20Gate-0B1220?style=for-the-badge&logo=checkmarx&logoColor=00C853" alt="Audit Gate" />
<img src="https://img.shields.io/badge/Steps-5%20Inspections-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="5 Inspection Steps" />
<img src="https://img.shields.io/badge/Mode-Strictly%20Read--Only-0B1220?style=for-the-badge&logo=git&logoColor=F05032" alt="Read-Only" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>5</strong><br/>Rule Chapters</td>
<td align="center"><strong>5</strong><br/>Inspection Steps</td>
<td align="center"><strong>3</strong><br/>Finding Statuses</td>
<td align="center"><strong>2</strong><br/>Acceptance Outcomes</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>0</strong><br/>Silent Drift Allowed</td>
<td align="center"><strong>0</strong><br/>Unverified Claims</td>
<td align="center"><strong>100%</strong><br/>Evidence-Based Audit</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `CODEBASE_AUDIT.md` |
| **Purpose** | Behavior rule — Drift audit procedure & acceptance gate |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/rules/CODEBASE_AUDIT.md`; cross-references `CREATE_FOLDER_STRUCTURE_TEMPLATE.md`, `templates/CODEBASE_AUDIT_TEMPLATE.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Audit PHẢI là strictly read-only. Nếu phát hiện critical discrepancy, KHÔNG được phép tiếp tục task kỹ thuật cho đến khi drift được sửa hoặc Human acknowledge rõ ràng.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Audit Scope & Trigger Points | [2](#sec-2) | Five-Step Inspection Checklist |
| [3](#sec-3) | Output Format | [4](#sec-4) | Hard Acceptance Gate |
| [5](#sec-5) | Audit Lifecycle & Finding Resolution | [6](#sec-6) | Acknowledgement & Signatures |

---

<a id="sec-1"></a>

## 🧭 1. AUDIT SCOPE & TRIGGER POINTS

- **Motivation/Background**: In multi-stage projects, documentation, configuration, and implementation rapidly diverge. Building upon outdated documentation or false assumptions causes compounding errors and expensive refactoring.
- **Purpose**: Define the mandatory pre-task codebase audit checklist to catch drift between documentation claims and physical repository state before performing non-trivial modifications.
- **Overview Pipeline**: Executed at the start of a session or prior to any multi-file refactor.
- **Detailed Plan**: §1 Audit Scope; §2 Five-Step Inspection Checklist; §3 Output Format; §4 Hard Acceptance Gate; §5 Audit Lifecycle & Logging.
- **References**: `.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md`, `.agents/templates/CODEBASE_AUDIT_TEMPLATE.md`.
- **Created**: 2026-07-25T00:00:00+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

### 1.1 When to Run

| Trigger | Description |
|---|---|
| **Session Start** | Whenever an agent begins work in an existing or resumed repository. |
| **Pre-Refactoring** | Before any refactoring touching multiple files or changing package structure. |
| **Pre-Merge** | Prior to merging feature branches into `main`. |

### 1.2 When NOT to Run

- Trivial, localized single-file edits or documentation typo fixes.

[⬆ Back to top](#codebase_audit--drift-audit-procedure--acceptance-gate)

---

<a id="sec-2"></a>

## 🧭 2. FIVE-STEP INSPECTION CHECKLIST

| # | Inspection | What to Check |
|---:|---|---|
| 1 | **Filesystem vs `CREATE_FOLDER_STRUCTURE_TEMPLATE.md`** | List files in `src/`, `tests/`, `configs/`, and `docs/` (or track/unit directories). Compare against [.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md](../templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md). Identify any unversioned, undocumented files or stale directory layouts. |
| 2 | **Import & Module Integrity** | Inspect package imports across `src/` and `tests/`. Ensure all internal imports resolve via the canonical package name (e.g. `from src.data...` or `from src.labX...`). Flag deprecated, un-namespaced, or circular imports. |
| 3 | **Artifact Claims vs Reality** | Cross-check claims in status reports (`docs/progress/*_STATUS.md` or unit status files). If a status doc claims training is complete, verify that the physical checkpoint file exists in `experiments/runs/` or `experiments/results/`. |
| 4 | **Naming & Convention Compliance** | Check recently modified files against [.agents/rules/NAMING_CONVENTION.md](NAMING_CONVENTION.md). |
| 5 | **Git Working Tree State** | Verify `git status --short`. Note any untracked or unstaged changes before starting new work. |

[⬆ Back to top](#codebase_audit--drift-audit-procedure--acceptance-gate)

---

<a id="sec-3"></a>

## 🧭 3. OUTPUT FORMAT

Summarize findings as a concise, structured report:

```markdown
### Codebase Drift Audit Summary
- **Branch / Revision:** `<branch_name> (HEAD: <commit_hash>)`
- **Working Tree:** `[Clean | N unstaged files]`
- **Findings:**
  - ✅ FOLDER_STRUCTURE alignment: [Verified / Discrepancies noted]
  - ✅ Package imports: [Clean / Stale imports found]
  - ✅ Claimed artifacts: [Verified on disk / Missing]
- **Verdict:** `[CLEAN - PROCEED | DRIFT DETECTED - BLOCKED]`
```

[⬆ Back to top](#codebase_audit--drift-audit-procedure--acceptance-gate)

---

<a id="sec-4"></a>

## 🧭 4. HARD ACCEPTANCE GATE

> [!WARNING]
> HARD RULE: Do NOT proceed with the requested engineering task if critical discrepancies or unverified claims are discovered, until:
> 1. The drift is rectified in code/docs, OR
> 2. The human engineer explicitly acknowledges the finding and approves proceeding.

[⬆ Back to top](#codebase_audit--drift-audit-procedure--acceptance-gate)

---

<a id="sec-5"></a>

## 🧭 5. AUDIT LIFECYCLE & FINDING RESOLUTION

### 5.1 Audit Archiving

- Routine pre-task audit summaries are output directly to the conversation.
- Formal milestone or pre-merge audit reports generated from [.agents/templates/CODEBASE_AUDIT_TEMPLATE.md](../templates/CODEBASE_AUDIT_TEMPLATE.md) must be saved into `docs/shared/AUDIT_<TOPIC>.md` with active ISO 8601 timestamps.

### 5.2 Individual Finding Resolution Status Vocabulary

Every finding listed in an audit report's **Findings Summary** must track its own remediation status:

| Status | Definition |
|---|---|
| `RESOLVED` | The specific defect/risk has been completely remediated, validated by automated tests or physical inspection, and verified on disk. |
| `PARTIALLY RESOLVED` | An interim mitigation, partial patch, or workaround has been applied, but remaining work or pending verification is required for complete resolution. |
| `NOT RESOLVED` | The finding has been diagnosed and documented, but no corrective engineering action has yet been taken. |

> [!NOTE]
> The finding status tracks whether **that specific finding** has been addressed, independent of whether the broader audit or milestone is complete.

[⬆ Back to top](#codebase_audit--drift-audit-procedure--acceptance-gate)

---

<a id="sec-6"></a>

## 🧭 6. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/rules/CODEBASE_AUDIT.md](CODEBASE_AUDIT.md); SHA-256 trước ký: `2fba482ce75f133a06057803cff1bcf891098dbcf131fc2b8f57f52bf4bff8fb`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#codebase_audit--drift-audit-procedure--acceptance-gate)
