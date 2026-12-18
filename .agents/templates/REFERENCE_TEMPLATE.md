# REFERENCE_TEMPLATE — REFERENCE GUIDE TEMPLATE

> **Document reusable architectural guides, external API quirks, tool configurations, dataset formats, or operational recipes. Place at `docs/references/<NAME>.md`.**
>
> **Primary principle:** Reusable · Pitfall-Aware · Code-Snippet-Rich · Linked to Master Index

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Doc-Reference%20Guide-0B1220?style=for-the-badge&logo=book&logoColor=00C853" alt="Reference Guide" />
<img src="https://img.shields.io/badge/Sections-5%20Chapters-0B1220?style=for-the-badge&logo=layers&logoColor=FFFFFF" alt="5 Chapters" />
<img src="https://img.shields.io/badge/Status-Active%20Template-0B1220?style=for-the-badge&logo=checkmarx&logoColor=00C853" alt="Active Template" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>5</strong><br/>Template Sections</td>
<td align="center"><strong>7</strong><br/>Reference Metadata Fields</td>
<td align="center"><strong>3</strong><br/>Pitfall Columns</td>
<td align="center"><strong>0</strong><br/>Auto-Instantiation</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>100%</strong><br/>Code Snippets Production-Grade</td>
<td align="center"><strong>100%</strong><br/>Pitfalls Mapped to Fix</td>
<td align="center"><strong>100%</strong><br/>Master Index Linked</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `REFERENCE_TEMPLATE.md` |
| **Purpose** | Standardized skeleton — Reference guide (API quirks, tool configs, dataset formats, operational recipes) |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `docs/architecture/README.md`, `.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> KHÔNG tự instantiate khi chưa cần. Reference chỉ sinh ra khi có nhu cầu thực tế tránh clutter master index.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Context & Purpose | [2](#sec-2) | Core Concepts & Architectural Rules |
| [3](#sec-3) | Practical Implementation & Code Snippets | [4](#sec-4) | Known Pitfalls & Edge Cases |
| [5](#sec-5) | Related Documentation | [6](#sec-6) | Acknowledgement & Signatures |

---

<a id="header-skeleton"></a>

## 📋 TEMPLATE HEADER (COPY-PASTE INTO NEW REFERENCE FILE)

> **Bản skeleton phía dưới được giữ nguyên — đây là phần người dùng copy khi tạo reference mới.**

```markdown
# [Reference Title] — Reference Guide

| Field | Value |
| :--- | :--- |
| **Document Type** | Reference Guide |
| **Status** | Active |
| **Owner** | AI Agent & Engineering Team |
| **Scope** | Global Repository / Reusable Knowledge |
| **Created** | YYYY-MM-DDTHH:MM:SS±HH:MM |
| **Last Updated** | YYYY-MM-DDTHH:MM:SS±HH:MM |
| **Reference** | [docs/architecture/README.md](../../docs/architecture/README.md) |
```

[⬆ Back to top](#reference_template--reference-guide-template)

---

<a id="sec-1"></a>

## 🧭 1. CONTEXT & PURPOSE

Document reusable architectural guides, external API quirks, tool configurations, dataset formats, or operational recipes here. When instantiated, save as `docs/references/<NAME>.md`.

- **Primary Purpose:** [Why does this reference exist and what problem or misunderstanding does it prevent?]
- **Target Audience:** [AI agents, human practitioners, or both]
- **Relevant Project Scope:** [Specific phases, models, or global project lifecycle]

---

<a id="sec-2"></a>

## 🧭 2. CORE CONCEPTS & ARCHITECTURAL RULES

[Detail the core facts, architectural assumptions, invariants, and guidelines.]

---

<a id="sec-3"></a>

## 🧭 3. PRACTICAL IMPLEMENTATION & CODE SNIPPETS

```python
# Provide concrete, production-grade snippets or CLI commands
```

---

<a id="sec-4"></a>

## 🧭 4. KNOWN PITFALLS & EDGE CASES

| Anti-Pattern / Pitfall | Expected Failure | Correct Handling |
| :--- | :--- | :--- |
| [e.g., Unpinned dependency] | Silent build failure | Explicit pinning in requirements/base.txt |
| [e.g., Implicit CUDA assumptions] | Test crash on CPU CI | Conditional device detection (`get_device()`) |

---

<a id="sec-5"></a>

## 🧭 5. RELATED DOCUMENTATION

- Master References Index: [docs/architecture/README.md](../../docs/architecture/README.md)
- Constitutional Rules: [.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md](CREATE_FOLDER_STRUCTURE_TEMPLATE.md)

---

<a id="sec-6"></a>

## 🧭 6. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/templates/REFERENCE_TEMPLATE.md](REFERENCE_TEMPLATE.md); SHA-256 trước ký: `3152f7a196702214ec48a63f3b7021cd58ac8dcb2f2f442933c9234ed8dd42c9`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#reference_template--reference-guide-template)
