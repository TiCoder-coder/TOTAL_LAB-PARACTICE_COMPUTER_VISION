# BUG_TEMPLATE — BUG REPORT TEMPLATE

> **Structured template for capturing bug symptoms, root causes, remediations, and verification tests. Place at `docs/bugs/BUG_<NN>_<SHORT_NAME>.md`.**
>
> **Primary principle:** Symptom First · Root Cause Evidence · Remediation Linked · Verified by Test

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Doc-Bug%20Report-0B1220?style=for-the-badge&logo=bugsnag&logoColor=FA521D" alt="Bug Report" />
<img src="https://img.shields.io/badge/Workflow-Investigate%20→%20Fix-0B1220?style=for-the-badge&logo=checkmarx&logoColor=00C853" alt="Investigate → Fix" />
<img src="https://img.shields.io/badge/Standard-7--Field%20Header-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="7-Field Header" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>5</strong><br/>Template Sections</td>
<td align="center"><strong>6</strong><br/>Metadata Fields</td>
<td align="center"><strong>2</strong><br/>Verification Steps</td>
<td align="center"><strong>0</strong><br/>Bare Bug Reports Allowed</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>100%</strong><br/>Symptom & Traceback Recorded</td>
<td align="center"><strong>100%</strong><br/>Remediation Evidence Cited</td>
<td align="center"><strong>100%</strong><br/>Test Verification Captured</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `BUG_TEMPLATE.md` |
| **Purpose** | Standardized skeleton for documenting runtime failures, root causes, remediations, and verification |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `agents/rules/MD_CONVENTION.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Bug report PHẢI chứa: full traceback, root cause analysis (cite file/line), remediation diff/links, và verification test output. Không patch không có evidence.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Symptom & Error Traceback | [2](#sec-2) | Root Cause Analysis |
| [3](#sec-3) | Solution & Remediation | [4](#sec-4) | Verification Evidence |
| [5](#sec-5) | Related Links | [6](#sec-6) | Acknowledgement & Signatures |

---

<a id="header-skeleton"></a>

## 📋 TEMPLATE HEADER (COPY-PASTE INTO NEW BUG FILE)

> **Bản skeleton phía dưới được giữ nguyên — đây là phần người dùng copy vào `docs/bugs/BUG_<NN>_<SHORT_NAME>.md`.**

```markdown
# <TITLE> — Bug Report

- **Motivation/Background**: Runtime failures, environment incompatibilities, and logic bugs must be documented with actionable root-cause analysis and verification evidence.
- **Purpose**: Provide a structured template for capturing bug symptoms, root causes, remediations, and verification tests.
- **Overview Pipeline**: Copy this skeleton into `docs/bugs/BUG_<NN>_<SHORT_NAME>.md` when diagnosing any non-trivial issue.
- **Detailed Plan**: §1 Symptom & Traceback; §2 Root Cause Analysis; §3 Solution & Code Changes; §4 Verification Evidence; §5 Related Links.
- **References**: `agents/rules/MD_CONVENTION.md`.
- **Created**: YYYY-MM-DDTHH:MM:SS±HH:MM
- **Last Updated**: YYYY-MM-DDTHH:MM:SS±HH:MM

---

## Metadata

- **Bug ID**: `BUG-<NN>`
- **Title**: <Short bug title, e.g. "DataLoader BrokenPipeError on Windows">
- **Status**: [Open | In Progress | Resolved | Won't Fix]
- **Severity**: [Low | Medium | High | Critical]
- **Category**: [Environment | Data | Architecture | Training | Evaluation | CI/CD]
- **Target Component**: [`src/...`](...)
```

[⬆ Back to top](#bug_template--bug-report-template)

---

<a id="sec-1"></a>

## 🧭 1. SYMPTOM & ERROR TRACEBACK

<Describe what happened, the command run, and paste the exact traceback or error output.>

```text
<paste full traceback here>
```

---

<a id="sec-2"></a>

## 🧭 2. ROOT CAUSE ANALYSIS

<Detailed explanation of why the failure occurred. Cite specific file lines and environmental conditions.>

1. Cause item 1
2. Cause item 2

---

<a id="sec-3"></a>

## 🧭 3. SOLUTION & REMEDIATION

<Explain the architectural or code changes made to fix the issue. Include code diffs or links to modified files.>

- Modified [`src/...`](...) to handle ...

---

<a id="sec-4"></a>

## 🧭 4. VERIFICATION EVIDENCE

<Command executed to verify the fix and its output.>

```bash
pytest tests/test_<module>.py -v
```

**Output:**
```text
<paste passing test log here>
```

---

<a id="sec-5"></a>

## 🧭 5. RELATED LINKS

- Bug Directory Index: [`docs/bugs/README.md`](README.md)
- Related Modules: [`src/...`](...)

---

<a id="sec-6"></a>

## 🧭 6. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/templates/BUG_TEMPLATE.md](BUG_TEMPLATE.md); SHA-256 trước ký: `c2de65075c96365befcd527a6f7107173ce0a21760449e78691eb957a316b77a`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#bug_template--bug-report-template)
