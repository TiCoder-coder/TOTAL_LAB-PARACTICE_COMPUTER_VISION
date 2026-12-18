---
name: Fix Members Display Hex ID
overview: Sửa lỗi màn hình Members hiển thị ID hex thay vì tên user do `normalizeConversation` tạo placeholder members không có thông tin user (fullName, avatar...).
todos:
  - id: verify-api
    content: Xác nhận format response của GET /conversations/{id} từ backend
    status: pending
  - id: choose-approach
    content: "Chọn phương án fix (A: fetch từng user, B: API mới, C: hiển thị tạm)"
    status: pending
  - id: implement
    content: Implement fix theo phương án đã chọn
    status: pending
  - id: test
    content: Test lại flow Members screen
    status: pending
isProject: false
---

# Fix Members Display Hex ID — Plan

> **Plan `fix_members_display_hex_id_d38618d5` — sửa lỗi màn hình "Members" trong chat group hiển thị ID hex (`1f8f64...`) thay vì tên user.**
>
> File này là plan definition cho Cursor — record lại root cause (`normalizeConversation` tạo placeholder members với `fullName`/`avatarUrl` rỗng), 3 phương án giải quyết (A: fetch từng user, B: API mới, C: hiển thị tạm), và TODO list cần sếp quyết định. Tài liệu gồm: mục tiêu, flow register enterprise → Members screen, root cause analysis, 3 phương án, TODO checklist, câu hỏi cần sếp.

<div align="center">

<img src="https://img.shields.io/badge/Type-Plan-0B1220?style=for-the-badge&logo=plan&logoColor=FFFFFF" alt="Type: Plan" />
<img src="https://img.shields.io/badge/Scope-fix--members--display--hex--id-111827?style=for-the-badge&logo=files&logoColor=FFFFFF" alt="Scope: fix-members-display-hex-id" />
<img src="https://img.shields.io/badge/Status-Pending-yellow?style=for-the-badge&logo=clock&logoColor=FFFFFF" alt="Status: Pending" />
<img src="https://img.shields.io/badge/Initial_Signature-2026--10--07-0B1220?style=for-the-badge&logo=git&logoColor=FFFFFF" alt="Initial Signature: 2026-10-07" />
<img src="https://img.shields.io/badge/Last_Updated-2026--12--18-0B1220?style=for-the-badge&logo=clock&logoColor=FFFFFF" alt="Last Updated: 2026-12-18" />

</div>

<div align="center">

| Metric | Value |
|---|---|
| **Plan ID** | `d38618d5` |
| **Target File** | `apps/sgod-sam-v2/src/utils/helpers/conversation-normalize.helper.ts` (lines 66-96) |
| **Root Cause** | `buildMemberPlaceholder` returns empty `fullName`, `avatarUrl` |
| **Approach Options** | A (fetch per user) / B (new bulk API) / C (display temp) |
| **Decided Approach** | None (chờ sếp chọn) |

</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `.cursor/plans/fix_members_display_hex_id_d38618d5.plan.md` |
| **Purpose** | Plan cho việc fix Members screen hiển thị hex ID thay vì tên user |
| **Primary Language** | Vietnamese (plan body) + English (technical terms) |
| **Related Files** | `apps/sgod-sam-v2/src/utils/helpers/conversation-normalize.helper.ts` |
| **Binding Entry Point** | `.cursor/SIGNATURE.md` → `.cursor/plans/fix_members_display_hex_id_d38618d5.plan.md` |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; không có nhúng CSS/JS |
| **Decision Authority** | Human / Project Owner (cần chọn approach) |

> [!IMPORTANT]
> Plan này đang ở trạng thái **PENDING** — cần sếp quyết định approach (A/B/C) trước khi implement.

> [!NOTE]
> Header phong cách này (badges + document control) được thêm ngày `2026-10-08` theo yêu cầu refactor. Toàn bộ nội dung plan và signature bên dưới được giữ nguyên vẹn.

---

## TABLE OF CONTENTS

| Section | Topic |
|---:|---|
| [🧭 Metadata — Quản trị quy tắc](#metadata--xin-yn-quan-trị-quy-tac) | Quản trị rule audit header |
| [🧭 Mục tiêu](#mc-tieu) | Mục tiêu fix |
| [🧭 Phân tích luồng](#phn-tch-lung) | Flow Register Enterprise → Members Screen + Root cause |
| [🧭 Cách giải quyết đề xuất](#cách-giải-quyết-đề-xuất) | 3 phương án A/B/C |
| [🧭 TODO](#todo) | 4 mục TODO |
| [🧭 Câu hỏi cần sếp quyết định](#cu-hỏi-cần-sếp-quyết-định) | 2 câu hỏi |
| [🧭 Xác nhận quy tắc — Codex](#xac-nhan-2026-10-07) | Codex binding signature |

---

<a id="metadata--xin-yn-quan-trị-quy-tac"></a>

## 🧭 Metadata — Xác nhận quản trị quy tắc

- **Motivation/Background**: Human yêu cầu đọc, phổ biến và ký xác nhận các quy tắc trước khi làm việc với app.
- **Purpose**: Ghi nhận người đại diện, phạm vi đọc và cam kết áp dụng; bảo toàn nội dung nguồn bên dưới.
- **Overview Pipeline**: Kiểm kê → đọc theo phạm vi → review → phổ biến → ký tuần tự → kiểm chứng.
- **Detailed Plan**: Nội dung nguồn (nếu có); xác nhận; manifest và cách áp dụng tại bản xác nhận dùng chung.
- **References**: [working_rule.md](../../docs/rule_for_human&AI/working_rule_between_human&Agent/working_rule.md)
- **Created**: 2026-10-07T15:52:38+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

---


## Mục tiêu

Sửa lỗi màn hình "Members" trong chat group hiển thị ID hex (như `1f8f64...`) thay vì tên user. Nguyên nhân: `normalizeConversation` trong [conversation-normalize.helper.ts](apps/sgod-sam-v2/src/utils/helpers/conversation-normalize.helper.ts) tạo placeholder members với `_id` từ `userId` nhưng `fullName`, `avatarUrl` đều trống.

## Phân tích luồng

### Flow Register Enterprise → Members Screen

1. `RegisterEnterprise` → gọi `POST /sgod-auth/v1/enterprises/register` → nhận OTP → verify OTP → hiện alert → Login.
2. Login thành công → vào Home → tap vào group chat có sẵn → `ChatScreen`.
3. Tap menu → `View members` → navigate `MembersChat` với `conversationId`.
4. `ListMembersChatComponent` gọi `GET /sgod-chat/v1/conversations/{id}` → `normalizeConversation` → trả members chỉ có `_id`.

### Root cause

[apps/sgod-sam-v2/src/utils/helpers/conversation-normalize.helper.ts](apps/sgod-sam-v2/src/utils/helpers/conversation-normalize.helper.ts) dòng 66-96:

```typescript
function buildMemberPlaceholder(m: RawConversationMember, idx: number): StoreBaseUser {
  return {
    _id: m.userId || `member-${idx}`,
    fullName: { firstName: '', lastName: '' },  // TRỐNG
    avatarUrl: '',                                // TRỐNG
    // ...
  };
}
```

Vì API `GET /conversations/{id}` thực sự chỉ trả về `members` dạng `{ userId, tenantId, belongTo }` (không có thông tin chi tiết user), `normalizeConversation` đang "đoán" `_id` từ `userId` để tránh crash nhưng các field `fullName`, `avatarUrl` đều rỗng → UI render `_id` hex thay vì tên.

## Cách giải quyết đề xuất

### Phương án A: Fetch thông tin user từ auth-service (Recommended)

Sau khi lấy conversation, với mỗi `userId` trong `members`, gọi `GET /sgod-auth/v1/enterprise-users/{userId}` (đã có sẵn endpoint) để lấy fullName, avatarUrl.

**Ưu điểm**: Hiển thị đầy đủ tên + avatar
**Nhược điểm**: N+1 request, tốc độ chậm nếu group nhiều members

### Phương án B: Backend bổ sung API lấy danh sách user theo IDs

Thêm endpoint `GET /enterprise-users?ids=a,b,c` để lấy 1 lần nhiều users. Cần backend support.

### Phương án C: Hiển thị tạm thời dạng rút gọn

Hiển thị `_id.slice(0, 6)` thay vì toàn bộ hex. Không cần thay đổi logic lớn.

## TODO

- [ ] **[pending]** Xác nhận chính xác format response của `GET /sgod-chat/v1/conversations/{id}` từ backend
- [ ] **[pending]** Chọn phương án (A/B/C) theo ý sếp
- [ ] **[pending]** Implement fix theo phương án đã chọn
- [ ] **[pending]** Test lại flow Members screen

## Câu hỏi cần sếp quyết định

1. API `GET /conversations/{id}` thực sự trả về members format gì? Backend có support endpoint lấy nhiều users cùng lúc không?
2. Sếp muốn dùng phương án nào?

---

## Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.cursor/plans/fix_members_display_hex_id_d38618d5.plan.md](fix_members_display_hex_id_d38618d5.plan.md); SHA-256 trước ký: `0b3824f935007feb690e4c45ee0e4d237e2087f41700151e3d681ec9ea24cfb2`.
- **Đọc nguồn**: /root/agent_configs (đọc toàn bộ nguồn được giao; bản mirror giống byte được đối chiếu); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../../.agents/SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

---

<div align="center">

**[⬆ Back to Top](#table-of-contents)**

</div>
