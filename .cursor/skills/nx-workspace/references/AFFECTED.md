# AFFECTED.md — Affected Projects Reference

> **Reference document cho `nx-workspace` skill — hướng dẫn tìm projects bị ảnh hưởng bởi changes trong current branch.**
>
> File này là reference companion cho `nx-workspace/SKILL.md`. Cung cấp cú pháp `nx show projects --affected` với các biến thể: base branch tự động/explicit, two commits, type filter, exclude, uncommitted, untracked. Tài liệu ngắn gọn, single-purpose.

<div align="center">

<img src="https://img.shields.io/badge/Type-Reference-0B1220?style=for-the-badge&logo=book&logoColor=FFFFFF" alt="Type: Reference" />
<img src="https://img.shields.io/badge/Scope-nx--workspace%2Freferences-111827?style=for-the-badge&logo=files&logoColor=FFFFFF" alt="Scope: nx-workspace/references/" />
<img src="https://img.shields.io/badge/Topic-Affected%20Projects-0B1220?style=for-the-badge&logo=git&logoColor=FFFFFF" alt="Topic: Affected Projects" />
<img src="https://img.shields.io/badge/Initial_Signature-2026--10--07-0B1220?style=for-the-badge&logo=git&logoColor=FFFFFF" alt="Initial Signature: 2026-10-07" />
<img src="https://img.shields.io/badge/Last_Updated-2026--12--18-0B1220?style=for-the-badge&logo=clock&logoColor=FFFFFF" alt="Last Updated: 2026-12-18" />

</div>

<div align="center">

| Metric | Value |
|---|---|
| **Document Type** | Reference (companion cho `nx-workspace/SKILL.md`) |
| **Primary Command** | `nx show projects --affected` |
| **Variants** | base auto/explicit, two commits, type filter, exclude, uncommitted, untracked |
| **Override Capability** | None — tuân theo flags chuẩn Nx CLI |

</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `.cursor/skills/nx-workspace/references/AFFECTED.md` |
| **Purpose** | Reference guide cho affected projects queries |
| **Primary Language** | English (skill body) + Vietnamese (header / signature) |
| **Related Files** | `nx-workspace/SKILL.md`, `nx-workspace/SIGNATURE.md` |
| **Binding Entry Point** | `.cursor/SIGNATURE.md` → `.cursor/skills/nx-workspace/references/AFFECTED.md` |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; không có nhúng CSS/JS |
| **Decision Authority** | Human / Project Owner |

> [!NOTE]
> Header phong cách này (badges + document control) được thêm ngày `2026-10-08` theo yêu cầu refactor. Toàn bộ nội dung reference và signature bên dưới được giữ nguyên vẹn.

---

## TABLE OF CONTENTS

| Section | Topic |
|---:|---|
| [🧭 Metadata — Quản trị quy tắc](#metadata--xin-yn-quan-trị-quy-tac) | Quản trị rule audit header |
| [🧭 Affected Projects](#affected-projects) | Cú pháp và biến thể |
| [🧭 Xác nhận quy tắc — Codex](#xac-nhan-2026-10-07) | Codex binding signature |

---

<a id="metadata--xin-yn-quan-trị-quy-tac"></a>

## 🧭 Metadata — Xác nhận quản trị quy tắc

- **Motivation/Background**: Human yêu cầu đọc, phổ biến và ký xác nhận các quy tắc trước khi làm việc với app.
- **Purpose**: Ghi nhận người đại diện, phạm vi đọc và cam kết áp dụng; bảo toàn nội dung nguồn bên dưới.
- **Overview Pipeline**: Kiểm kê → đọc theo phạm vi → review → phổ biến → ký tuần tự → kiểm chứng.
- **Detailed Plan**: Nội dung nguồn (nếu có); xác nhận; manifest và cách áp dụng tại bản xác nhận dùng chung.
- **References**: [working_rule.md](../../../../docs/rule_for_human&AI/working_rule_between_human&Agent/working_rule.md)
- **Created**: 2026-10-07T15:52:38+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

---

## Affected Projects

Find projects affected by changes in the current branch.

```bash
# Affected since base branch (auto-detected)
nx show projects --affected

# Affected with explicit base
nx show projects --affected --base=main
nx show projects --affected --base=origin/main

# Affected between two commits
nx show projects --affected --base=abc123 --head=def456

# Affected apps only
nx show projects --affected --type app

# Affected excluding e2e projects
nx show projects --affected --exclude="*-e2e"

# Affected by uncommitted changes
nx show projects --affected --uncommitted

# Affected by untracked files
nx show projects --affected --untracked
```


---

## Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.cursor/skills/nx-workspace/references/AFFECTED.md](AFFECTED.md); SHA-256 trước ký: `5c3243ced18c3cd7b3f330accbfd87df55e076c689f12ea0e4191a9604d6a8b9`.
- **Đọc nguồn**: /root/agent_configs (đọc toàn bộ nguồn được giao; bản mirror giống byte được đối chiếu); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../../../../.agents/SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

---

<div align="center">

**[⬆ Back to Top](#table-of-contents)**

</div>
