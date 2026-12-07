# SIGNATURE — `.cursor/agents/` Acknowledgement Record

> **Workspace-wide binding record của Main Agent cho subdirectory `.cursor/agents/`.**
>
> File này ghi nhận: (1) đại diện ký — Codex (Main Agent), (2) phạm vi nguồn đã ký nhận, (3) chuỗi lịch sử manifest, (4) SHA-256 verification. Mọi agent làm việc tại thư mục `.cursor/agents/` cần đọc file này trước khi thực hiện task.

<div align="center">

<img src="https://img.shields.io/badge/Status-Binding-success?style=for-the-badge&logo=checkmarx&logoColor=FFFFFF" alt="Status: Binding" />
<img src="https://img.shields.io/badge/Agent-Main%20Agent%20(Cursor)-111827?style=for-the-badge&logo=cursor&logoColor=FFFFFF" alt="Agent: Main Agent (Cursor)" />
<img src="https://img.shields.io/badge/Scope-.cursor%2Fagents-0B1220?style=for-the-badge&logo=files&logoColor=FFFFFF" alt="Scope: .cursor/agents/" />
<img src="https://img.shields.io/badge/Initial_Signature-2026--10--07-0B1220?style=for-the-badge&logo=git&logoColor=FFFFFF" alt="Initial Signature: 2026-10-07" />
<img src="https://img.shields.io/badge/Last_Updated-2026--10--08-0B1220?style=for-the-badge&logo=clock&logoColor=FFFFFF" alt="Last Updated: 2026-10-08" />

</div>

<div align="center">

| Metric | Value |
|---|---|
| **Represented Directory** | `.cursor/agents/` |
| **Initial Signature Date** | `2026-10-07T15:52:38+07:00` |
| **Last Updated** | `2026-10-08T05:18:00+07:00` |
| **Acknowledged Files** | 1 source file in manifest |
| **SHA-256 Verification** | Preserved (pre-acknowledgement hash) |
| **Override Capability** | None — Human-only |

</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `.cursor/agents/SIGNATURE.md` |
| **Purpose** | Binding acknowledgement record cho thư mục `.cursor/agents/` |
| **Primary Language** | Vietnamese; technical terminology remains in English |
| **Related Files** | `working_rule.md`, `.agents/SIGNATURE.md`, `.cursor/SIGNATURE.md`, `.cursor/commands/SIGNATURE.md`, `.cursor/plans/SIGNATURE.md`, `.cursor/skills/SIGNATURE.md` |
| **Binding Entry Point** | `.cursor/SIGNATURE.md` → `.cursor/agents/` |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; không có nhúng CSS/JS |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> File này là **binding signature log**, không phải tài liệu khuyến nghị. Nội dung signature bên dưới được giữ nguyên văn — chỉ thêm styled header phục vụ điều hướng.

> [!NOTE]
> Header phong cách này (badges + document control) được thêm ngày `2026-10-08` theo yêu cầu refactor. Toàn bộ nội dung signature bên dưới được giữ nguyên vẹn.

---

## TABLE OF CONTENTS

| Section | Topic |
|---:|---|
| [Xác nhận quy tắc — Codex](#xac-nhan-2026-10-07) | Codex main-agent acknowledgement |
| [Manifest thư mục](#manifest-thu-muc) | SHA-256 manifest of governed files |

---

<a id="xac-nhan-2026-10-07"></a>

## Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.cursor/agents/ci-monitor-subagent.md](ci-monitor-subagent.md); SHA-256 trước ký: `9cba3c3aa0723a6bada24e3d6f2c2a8617be7676887d26cf30432f5c11354205`.
- **Đọc nguồn**: /root/agent_configs (đọc toàn bộ nguồn được giao; bản mirror giống byte được đối chiếu); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../../.agents/SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

---

<a id="manifest-thu-muc"></a>

## Manifest thư mục

| Nguồn | SHA-256 trước ký | Người đọc |
|---|---|---|
| [.cursor/agents/ci-monitor-subagent.md](ci-monitor-subagent.md) | `9cba3c3aa0723a6bada24e3d6f2c2a8617be7676887d26cf30432f5c11354205` | /root/agent_configs (đọc toàn bộ nguồn được giao; bản mirror giống byte được đối chiếu); Main Agent (review tổng hợp) |

JSON/TOML giữ nguyên byte; manifest là xác nhận bao phủ các file cấu hình. Template giữ nguyên placeholder; metadata quản trị mới được tách khỏi nội dung skeleton.

---

<div align="center">

**[⬆ Back to Top](#table-of-contents)**

</div>
