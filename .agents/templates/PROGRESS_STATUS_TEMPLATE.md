# PROGRESS_STATUS_TEMPLATE — PHASE PROGRESS STATUS TRACKING TEMPLATE

> **Record live implementation status, blockers, session work logs, and the immediate next action for a specific phase. Place at `docs/progress/<PHASE_NAME>_STATUS.md`.**
>
> **Primary principle:** Instant Status · Chronological Log · Active Blockers Visible · One Concrete Next Step

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Doc-Progress%20Status-0B1220?style=for-the-badge&logo=progress&logoColor=00C853" alt="Progress Status" />
<img src="https://img.shields.io/badge/Sections-3%20Chapters-0B1220?style=for-the-badge&logo=layers&logoColor=FFFFFF" alt="3 Chapters" />
<img src="https://img.shields.io/badge/Update-After%20Each%20Change-0B1220?style=for-the-badge&logo=clock&logoColor=FFFFFF" alt="Update After Each Change" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>3</strong><br/>Template Sections</td>
<td align="center"><strong>5</strong><br/>Lifecycle States</td>
<td align="center"><strong>1</strong><br/>Concrete Next Step</td>
<td align="center"><strong>0</strong><br/>Backlog Items Allowed Here</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>100%</strong><br/>Timestamp Log Maintained</td>
<td align="center"><strong>100%</strong><br/>Blockers Captured</td>
<td align="center"><strong>1</strong><br/>Single Next Action</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `PROGRESS_STATUS_TEMPLATE.md` |
| **Purpose** | Standardized skeleton — Phase progress status tracking |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/rules/MD_CONVENTION.md`, `.agents/rules/AGENT_AI.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Status file PHẢI được update sau mỗi meaningful code/test change. KHÔNG tích lũy backlog — chỉ MỘT next action cụ thể tại một thời điểm.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Status Overview | [2](#sec-2) | Chronological Activity Log |
| [3](#sec-3) | Active Blockers & Decisions Needed | [4](#sec-4) | Immediate Next Step |
| [5](#sec-5) | Acknowledgement & Signatures | | |

---

<a id="header-skeleton"></a>

## 📋 TEMPLATE HEADER (COPY-PASTE INTO NEW STATUS FILE)

> **Bản skeleton phía dưới được giữ nguyên — đây là phần người dùng copy khi tạo status file mới.**

```markdown
# <PHASE_NAME>_STATUS.md — Phase Progress Status

- **Motivation/Background**: Engineers and agents require an instantaneous, high-level status check on active work without needing to parse multi-page technical documentation.
- **Purpose**: Record live implementation status, blockers, session work logs, and the immediate next action for a specific phase.
- **Overview Pipeline**: Maintained in `docs/progress/<PHASE_NAME>_STATUS.md` and updated after every meaningful code or test change.
- **Detailed Plan**: §1 Status Badge & Phase Link; §2 Chronological Activity Log; §3 Active Blockers; §4 Immediate Next Step.
- **References**: `.agents/rules/MD_CONVENTION.md`, `.agents/rules/AGENT_AI.md`.
- **Created**: YYYY-MM-DDTHH:MM:SS±HH:MM
- **Last Updated**: YYYY-MM-DDTHH:MM:SS±HH:MM
```

[⬆ Back to top](#progress_status_template--phase-progress-status-tracking-template)

---

<a id="sec-1"></a>

## 🧭 1. STATUS OVERVIEW

- **Governing Phase**: [`docs/phases/<PHASE_NAME>.md`](../phases/<PHASE_NAME>.md)
- **Current Lifecycle State**: `[STATUS: IN_PROGRESS]`  *(Options: DRAFT | IN_PROGRESS | COMPLETED | BLOCKED | CANCELED)*
- **Primary Assignee**: <Agent / Engineer>

---

<a id="sec-2"></a>

## 🧭 2. CHRONOLOGICAL ACTIVITY LOG

- **YYYY-MM-DDTHH:MM:SS±HH:MM**: Initialized module scaffolding and unit tests.
- **YYYY-MM-DDTHH:MM:SS±HH:MM**: Fixed data normalization edge case; all smoke tests passed.

---

<a id="sec-3"></a>

## 🧭 3. ACTIVE BLOCKERS & DECISIONS NEEDED

- None currently blocking execution.

*(Or describe blocker, impact, and unblocking requirements).*

---

<a id="sec-4"></a>

## 🧭 4. IMMEDIATE NEXT STEP

- [ ] Execute `pytest tests/test_<module>.py -v` and record output.

*(State a single concrete action, not a broad backlog).*

---

<a id="sec-5"></a>

## 🧭 5. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/templates/PROGRESS_STATUS_TEMPLATE.md](PROGRESS_STATUS_TEMPLATE.md); SHA-256 trước ký: `ccaac2eb9b875d6b25368c6aa38e2777048de4363ff4ae6005c6359e28c81205`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#progress_status_template--phase-progress-status-tracking-template)
