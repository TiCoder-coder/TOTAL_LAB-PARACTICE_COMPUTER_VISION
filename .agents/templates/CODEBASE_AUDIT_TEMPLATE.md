# CODEBASE_AUDIT_TEMPLATE — CODEBASE AUDIT REPORT TEMPLATE

> **Comprehensive template for codebase audit reports covering code quality, security, dependencies, architecture, tests, performance, compliance, and prioritized actions.**
>
> **Primary principle:** Lint Is Hygiene · Correctness/Reproducibility/Security Are the Real Audit Goals · Status Tracked Per Finding

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Doc-Audit%20Report-0B1220?style=for-the-badge&logo=checkmarx&logoColor=00C853" alt="Audit Report" />
<img src="https://img.shields.io/badge/Sections-12%20Chapters-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="12 Chapters" />
<img src="https://img.shields.io/badge/Priorities-P0%20%E2%86%92%20P2-0B1220?style=for-the-badge&logo=layers&logoColor=FFFFFF" alt="P0 → P2" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>12</strong><br/>Report Sections</td>
<td align="center"><strong>5</strong><br/>Severity Levels</td>
<td align="center"><strong>3</strong><br/>Finding Statuses</td>
<td align="center"><strong>3</strong><br/>Priority Bands</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>0</strong><br/>Lint-Only Findings Block Release</td>
<td align="center"><strong>100%</strong><br/>Findings Have Status Vocabulary</td>
<td align="center"><strong>100%</strong><br/>Findings Linked to Action Plan</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `CODEBASE_AUDIT_TEMPLATE.md` |
| **Purpose** | Standardized skeleton for codebase audit reports |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `git`, `grep`, `pip`/`importlib.metadata`, project rulebase (`.agents/rules/`), previous audit |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Trong AI-era audit: lint/style chỉ là hygiene; findings PHẢI tập trung vào correctness, reproducibility, security, runtime behavior. Style-only findings (whitespace, import order, line length, unused imports) là Info tối đa — KHÔNG BAO GIỜ chặn release.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Executive Summary | [2](#sec-2) | Findings Summary |
| [3](#sec-3) | Code Quality | [4](#sec-4) | Security Vulnerabilities |
| [5](#sec-5) | Dependency Health | [6](#sec-6) | Architecture Consistency |
| [7](#sec-7) | Test Coverage | [8](#sec-8) | Performance Bottlenecks |
| [9](#sec-9) | Compliance | [10](#sec-10) | Detailed Risk Analysis |
| [11](#sec-11) | Overall Project Health | [12](#sec-12) | Prioritized Action Plan |
| [13](#sec-13) | Acknowledgement & Signatures | | |

---

<a id="header-skeleton"></a>

## 📋 TEMPLATE HEADER (COPY-PASTE INTO NEW AUDIT FILE)

> **Bản skeleton phía dưới được giữ nguyên — đây là phần người dùng copy khi tạo audit report mới.**

```markdown
# Codebase Audit Report — <Project or Branch Name>

- **Motivation/Background**: Why this audit exists — e.g. a major release, branch merge, security review, or post-mortem. 1–3 sentences.
- **Purpose**: One sentence — what this report establishes (baseline of code quality, security, deps, architecture, tests, performance for <branch>).
- **Overview Pipeline**: 1–2 sentences — the audit process: git-tree inspection, static grep of `src/`/`tests`/`notebooks`, dependency matrix vs active environment, compliance check against the project rulebase.
- **Detailed Plan**: sections covered — Executive Summary, Findings Summary, per-area findings (code quality, security, dependencies, architecture, tests, performance), Compliance, Risk Analysis, Overall Health, Prioritized Action Plan.
- **References**: `git`, `grep`, `pip`/`importlib.metadata`, project rulebase (`.agents/rules/`), previous audit.
- **Created**: YYYY-MM-DDTHH:MM:SS±HH:MM
- **Last Updated**: YYYY-MM-DDTHH:MM:SS±HH:MM
```

> [!NOTE]
> **AI-era audit perspective (read first):** Trong Agent-AI-driven codebase, strict lint / style / naming conformance là **low-priority** signal — hầu hết code được đọc và bảo trì bởi AI, vốn tolerate stylistic variance. Focus findings vào những gì thực sự quan trọng: **correctness, reproducibility, security, runtime behavior**. Lint-only items (whitespace, import order, line length, unused-import nits) là informational tối đa và must never block a release. Nếu có lint gate (e.g. ruff), treat it as a hygiene helper for humans, not as an audit acceptance criterion.

[⬆ Back to top](#codebase_audit_template--codebase-audit-report-template)

---

<a id="sec-1"></a>

## 🧭 1. EXECUTIVE SUMMARY

> **Scope:** branch/revision audited, date, method (1–2 sentences).

Brief verdict: what is strong (≤3 bullets) and what blocks maturity (≤3 bullets), plus the one-line health rating. Links: overall rating in [§11](#sec-11), top actions in [§12](#sec-12).

---

<a id="sec-2"></a>

## 🧭 2. FINDINGS SUMMARY

> ### Finding Resolution Status Vocabulary
> The **Status** column tracks whether **that specific finding/defect** has been remediated, independent of whether the broader audit or milestone is complete:
> - **`RESOLVED`**: The specific defect/risk has been completely remediated, validated by automated tests or physical inspection, and verified on disk.
> - **`PARTIALLY RESOLVED`**: An interim mitigation, partial patch, or workaround has been applied, but remaining work or pending verification is required for complete resolution.
> - **`NOT RESOLVED`**: The finding has been diagnosed and documented, but no corrective engineering action has yet been taken.

| ID | Area | Severity | Status | Title | Section |
|---|---|---|---|---|---|
| `<ID>-1` | Code quality | **High** | `NOT RESOLVED` | <short title> | [§3](#sec-3) |
| `<ID>-2` | Security | **Medium** | `PARTIALLY RESOLVED` | <short title> | [§4](#sec-4) |
| `<ID>-3` | Dependencies | **Low** | `RESOLVED` | <short title> | [§5](#sec-5) |
| ... | ... | ... | ... | ... | ... |

Cross-reference: severity totals by area → [risk analysis §10](#sec-10) and [compliance §9](#sec-9).

---

<a id="sec-3"></a>

## 🧭 3. CODE QUALITY

> **Scoring guidance:** per the AI-era perspective above, treat pure lint/style issues as **Info** (or omit them). Reserve Medium+ for duplication with real drift risk, dead code that breaks behavior, or maintainability that blocks correctness/reproducibility.

### `<ID>-1`: <Short title>
- **Severity:** [Critical | High | Medium | Low | Info]
- **Status:** [RESOLVED | PARTIALLY RESOLVED | NOT RESOLVED]
- **Description:** <what the issue is and why it matters>
- **Affected:** <file(s) / component(s)>
- **Remediation:** <concrete fix> — tracked in [Action P1.x](#sec-12)
- **Resolution Evidence:** <if RESOLVED/PARTIALLY RESOLVED: commit hash, test run, or verification diff>

> Repeat for each finding. Positive findings use severity `Info`.

---

<a id="sec-4"></a>

## 🧭 4. SECURITY VULNERABILITIES

### `<ID>-2`: <Short title>
- **Severity:** ...
- **Status:** [RESOLVED | PARTIALLY RESOLVED | NOT RESOLVED]
- **Description:** ...
- **Affected:** ...
- **Remediation:** ... — tracked in [Action P0.x](#sec-12)
- **Resolution Evidence:** ...

---

<a id="sec-5"></a>

## 🧭 5. DEPENDENCY HEALTH

### `<ID>-3`: <Short title>
- **Severity:** ...
- **Status:** [RESOLVED | PARTIALLY RESOLVED | NOT RESOLVED]
- **Description:** ...
- **Affected:** ...
- **Remediation:** ... — tracked in [Action P0.x](#sec-12)
- **Resolution Evidence:** ...

---

<a id="sec-6"></a>

## 🧭 6. ARCHITECTURE CONSISTENCY

### `<ID>-4`: <Short title>
- **Severity:** ...
- **Status:** [RESOLVED | PARTIALLY RESOLVED | NOT RESOLVED]
- **Description:** ...
- **Affected:** ...
- **Remediation:** ... — tracked in [Action P1.x](#sec-12)
- **Resolution Evidence:** ...

---

<a id="sec-7"></a>

## 🧭 7. TEST COVERAGE

### `<ID>-5`: <Short title>
- **Severity:** ...
- **Status:** [RESOLVED | PARTIALLY RESOLVED | NOT RESOLVED]
- **Description:** ...
- **Affected:** ...
- **Remediation:** ... — tracked in [Action P0.x](#sec-12)
- **Resolution Evidence:** ...

---

<a id="sec-8"></a>

## 🧭 8. PERFORMANCE BOTTLENECKS

### `<ID>-6`: <Short title>
- **Severity:** ...
- **Status:** [RESOLVED | PARTIALLY RESOLVED | NOT RESOLVED]
- **Description:** ...
- **Affected:** ...
- **Remediation:** ... — tracked in [Action P1.x](#sec-12)
- **Resolution Evidence:** ...

---

<a id="sec-9"></a>

## 🧭 9. COMPLIANCE WITH POLICIES AND PROCEDURES

Assessed against the project rulebase (`.agents/rules/*`, `Docs/Rulebase.md`).

| Policy / procedure | Compliance | Evidence / gap | Related finding |
|---|---|---|---|
| <Rulebase §N — name> | [Compliant \| Partial \| Non-compliant] | <evidence> | [<ID>-x](#sec-2) |

Cross-reference: non-compliance items map to [risk §10](#sec-10) and [action §12](#sec-12).

---

<a id="sec-10"></a>

## 🧭 10. DETAILED RISK ANALYSIS

| Risk | Likelihood | Impact | Overall | Description & mitigation | Related finding |
|---|---|---|---|---|---|
| <risk> | [Low \| Med \| High] | [Low \| Med \| High] | **Moderate** | <narrative> | [<ID>-x](#sec-2) |

Cross-reference: severity ratings originate in [§2](#sec-2); mitigations are scheduled in [§12](#sec-12).

---

<a id="sec-11"></a>

## 🧭 11. OVERALL PROJECT HEALTH

| Dimension | Rating | Notes |
|---|---|---|
| <Dimension> | [Strong \| Good \| Fair \| Weak \| None] | <1-line note> |

Cross-reference: per-dimension evidence in [§3](#sec-3)–[§8](#sec-8).

---

<a id="sec-12"></a>

## 🧭 12. PRIORITIZED ACTION PLAN

### P0 — Fix now (blocks trust / reproducibility / security)
- **P0.1** <action> — addresses [<ID>-x](#sec-2)
- **P0.2** ...

### P1 — Next iteration (raises confidence)
- **P1.1** <action> — addresses [<ID>-x](#sec-2)

### P2 — Polish (when time permits)
- **P2.1** <action> — addresses [<ID>-x](#sec-2)

> Lint/tooling actions (ruff, mypy, CI niceties) belong here at most — per the AI-era perspective, they are hygiene for humans, never blocking criteria.

Cross-reference: each item links back to its finding; the summary table is in [§2](#sec-2).

### Self-review checklist (before finalizing)

- [ ] All 5 header fields present
- [ ] TOC anchors resolve (lowercase, strip punctuation, spaces → hyphens)
- [ ] Cross-reference links between related sections resolve (summary ↔ detail ↔ action plan)
- [ ] Metrics match source; file/notebook paths relative to project root
- [ ] Dates in `YYYY-MM-DD`; `---` separators between major sections

---

<a id="sec-13"></a>

## 🧭 13. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/templates/CODEBASE_AUDIT_TEMPLATE.md](CODEBASE_AUDIT_TEMPLATE.md); SHA-256 trước ký: `1997113870a94fd9583e0ff71bbdbdb9534c8ed2e23193f15f39a7ec27987e74`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#codebase_audit_template--codebase-audit-report-template)
