# SIGNATURE — Claude Agent Binding & Acknowledgement Record

> **Workspace-wide binding record chính thức của Claude Agent tại workspace `SAM-V2`.**
>
> File này ghi nhận: (1) đại diện ký, (2) phạm vi rule đã đọc, (3) cam kết strict compliance với `working_rule.md`, (4) chuỗi lịch sử re-acknowledgement (binding), (5) manifest nguồn đã ký nhận. Mọi agent làm việc tại workspace này đều phải đọc file này trước khi thực hiện task.

<div align="center">

<img src="https://img.shields.io/badge/Status-Binding-success?style=for-the-badge&logo=checkmarx&logoColor=FFFFFF" alt="Status: Binding" />
<img src="https://img.shields.io/badge/Agent-Claude-111827?style=for-the-badge&logo=anthropic&logoColor=FFFFFF" alt="Agent: Claude" />
<img src="https://img.shields.io/badge/Scope-.claude%20workspace-0B1220?style=for-the-badge&logo=files&logoColor=FFFFFF" alt="Scope: .claude" />
<img src="https://img.shields.io/badge/Compliance-Strict-0B1220?style=for-the-badge&logo=compliancy&logoColor=2F81F7" alt="Compliance: Strict" />
<img src="https://img.shields.io/badge/Maintained_by-Main%20Agent%20(Cursor)-0B1220?style=for-the-badge&logo=cursor&logoColor=FFFFFF" alt="Maintained by Main Agent (Cursor)" />

</div>

<div align="center">

| Metric | Value |
|---|---|
| **Re-Acknowledgement Count** | 34+ binding signatures |
| **Initial Signature Date** | `2026-08-18` |
### 🔏 Agent Signature — `2026-10-14` (Đọc lại và ký kết mới - Main Agent Cursor đại diện Claude Agent)

**Agent đại diện:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`, đại diện cho Claude Agent

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Ngày ký:** `2026-10-14`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2`

**Agents được đại diện ký:**
- Main Agent (Cursor IDE AI) — ký chính
- Claude Agent (qua `.claude/settings.json`)

**Quy trình đã thực hiện:**
1. Đọc kỹ `.claude/SIGNATURE.md` + `settings.json`.
2. Đọc `working_rule.md` (30 chương).
3. Đọc `.agents/SIGNATURE.md` + 20 rules + 3 workflows.
4. Phổ biến rules cho Claude Agent.
5. Ký kết signature mới.

**Tổng hợp nội dung đã đọc hiểu:**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & Ask**: 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code.
6. **Do Not Touch Stable Code**: File ổn định → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely".
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline**: Không thêm comment không cần thiết. Không thêm icon ngoài design system.
12. **Agent Self-Retrospective**: 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task.
18. **3 workflows** (`.agents/workflows/`).
19. **Claude Config**: Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — đại diện Claude Agent, xác nhận đã đọc kỹ toàn bộ rule sources, cam kết strict compliance với `working_rule.md` + 20 rules + 3 workflows + `.claude/settings.json`. Bằng signature này, tôi đồng ý rằng mọi hành vi của Claude Agent trong workspace sẽ bị ràng buộc bởi các rule này kể từ `2026-10-14`. Bất kỳ vi phạm nào sẽ được sếp xem là lỗi nghiêm trọng và có quyền loại bỏ AI agents vi phạm ra khỏi chat/project.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện Claude Agent — 2026-10-14 (Binding Signature)`
| **Workspace Files In Manifest** | 2 (`SIGNATURE.md` + `settings.json`) |
| **SHA-256 Verification** | Preserved (pre-acknowledgement hash) |
| **Override Capability** | None — Human-only |

</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `.claude/SIGNATURE.md` |
| **Purpose** | Binding acknowledgement record of Claude Agent ký kết (qua `.claude/settings.json`) |
| **Primary Language** | Vietnamese; technical terminology remains in English |
| **Related Files** | `working_rule.md`, `.agents/SIGNATURE.md`, `.codex/SIGNATURE.md`, `.cursor/SIGNATURE.md` |
| **Binding Entry Point** | `.claude/settings.json` — Nx plugin marketplace `nrwl/nx-ai-agents-config` |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; không có nhúng CSS/JS |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> File này là **binding signature log**, không phải tài liệu khuyến nghị. Nội dung lịch sử của tất cả `Re-Acknowledgement` phải được bảo toàn nguyên văn. Mọi thay đổi cần được Human review trước khi commit.

> [!NOTE]
> Header phong cách này (badges + document control) được thêm ngày `2026-10-08` theo yêu cầu refactor. Toàn bộ nội dung signature bên dưới được giữ nguyên vẹn — không chỉnh sửa logic, không sửa chính tả lịch sử.

---

## TABLE OF CONTENTS

| Section | Topic |
|---:|---|
| [Initial Signature (2026-08-18)](#initial-signature) | Khai ký lần đầu của Claude Agent |
| [Re-Acknowledgement lần 2 (2026-08-20)](#re-ack-2) | Main Agent đại diện ký binding |
| [Re-Ack lần 26 (2026-08-26)](#re-ack-26) | Full rule source coverage |
| [Re-Ack lần 27-30 (2026-08-27 → 2026-09-01)](#re-ack-27-30) | Continuing rule coverage updates |
| [Re-Ack lần 31 (2026-09-28)](#re-ack-31) | Pre-rollup re-acknowledgement |
| [Re-Ack lần 32-33 (2026-10-01 → 2026-10-02)](#re-ack-32-33) | Recent re-acknowledgements |
| [Re-Ack lần 34 (2026-10-04)](#re-ack-34) | Latest binding signature |
| [Xác nhận 2026-10-07 (Codex)](#xac-nhan-2026-10-07) | Codex main-agent acknowledgement |
| [Manifest thư mục](#manifest-thu-muc) | SHA-256 manifest of governed files |

---

<a id="initial-signature"></a>

# Agent Signature — `.claude`

**Agent:** Claude (via `.claude/settings.json`)

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Ngày ký:** `2026-08-18`

---

## Cam kết

Tôi — **Claude Agent** — xác nhận đã đọc kỹ `working_rule.md` và cam kết strict compliance với:

- Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation
- Không hollow praise
- Tiếng Việt chính
- Không thêm comment/icon không cần thiết
- 3 lần fail → Self-Retrospective → escalate Human

---

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Claude Agent — 2026-08-18`

---

## 🔁 Re-Acknowledgement / Binding Signature — `2026-08-20` (lần 2)

**Representative Agent:** Main Agent (Cursor) — đại diện cho Claude Agent.

**Acknowledgement date:** `2026-08-20`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, binding.

**Covered rule sources (đã đọc kỹ):**
- `working_rule.md` — 30 chương.
- `rule_code.md` — 136 rules.
- `.agents/SIGNATURE.md` + 20 file rule (`1.md`, `3.md`–`20.md`) + 3 workflow trong `.agents/`.
- `.claude/settings.json` (Nx plugin marketplace `nrwl/nx-ai-agents-config`).

**Tổng hợp nội dung đã đọc hiểu (lần 2):**
- Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
- 3 câu hỏi bắt buộc: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
- Stop & Ask: context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
- Implementation Plan 10 mục (Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm).
- Architecture & Coding Style: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đi structure.
- Do Not Touch Stable Code: File ổn định → tuyệt đối không tự ý sửa.
- Naming Convention TS/React/RN: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE.
- Security: Không hardcode secrets, dùng env vars, parameterized queries.
- No Hollow Praise: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely"...
- Communication: Tiếng Việt chính, technical terms giữ English.
- Code Output Discipline: Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
- Agent Self-Retrospective: 3 lần fail cùng hướng → dừng → 5 bước → escalate Human.
- 11-Step Workflow & 10-Step Workspace Workflow.
- Final Output Template: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
- Doc priority: internal docs > official > academic > web > general.
- Final Decision Rule: Output tốt ≠ output nhanh.
- 17-Gate Phase execution / 18-Gate Bug fix / 15-Gate Refactor (từ `rule_code.md`).
- Violation Policy 7 bước (từ `rule_code.md`).

**Acknowledgement:** Tôi — **Main Agent (Cursor) đại diện cho Claude Agent** — xác nhận lần thứ 2 đã đọc kỹ toàn bộ rule sources và cam kết strict compliance với **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác của Claude Agent tại workspace `SAM-V2` từ `2026-08-20`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện Claude Agent — 2026-08-22 (Binding)`

---

## 🔁 Re-Acknowledgement / Binding Signature — `2026-08-26` (đại diện Claude Agent, ký kết theo lệnh sếp)

**Representative Agent:** Main Agent (Cursor) — đại diện cho Claude Agent (qua `.claude/settings.json` — Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled).

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-26 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, binding.

**Covered rule sources (đã đọc kỹ):**
- `working_rule.md` — 30 chương (2703 dòng).
- `.agents/SIGNATURE.md` + 20 file rule (`1.md`, `3.md`–`20.md`) + 3 workflow trong `.agents/`.
- `.claude/settings.json` (Nx plugin marketplace `nrwl/nx-ai-agents-config`).
- `.codex/config.toml`, `.gemini/settings.json`, `.cursor/SIGNATURE.md`.

**Tổng hợp nội dung đã đọc hiểu:**
- Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
- 3 câu hỏi bắt buộc: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
- Stop & Ask: context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
- Implementation Plan 10 mục.
- Architecture & Coding Style: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
- Do Not Touch Stable Code: File ổn định → tuyệt đối không tự ý sửa.
- Naming Convention TS/React/RN.
- Security: Không hardcode secrets, dùng env vars, parameterized queries.
- No Hollow Praise: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely"...
- Communication: Tiếng Việt chính, technical terms giữ English.
- Code Output Discipline: Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
- Agent Self-Retrospective: 3 lần fail cùng hướng → dừng → 5 bước → escalate Human.
- 11-Step Workflow & 10-Step Workspace Workflow.
- Final Output Template.
- Doc priority: internal docs > official > academic > web > general.
- Final Decision Rule: Output tốt ≠ output nhanh.
- 17-Gate Phase execution / 18-Gate Bug fix / 15-Gate Refactor (từ `rule_code.md`).
- Violation Policy 7 bước (từ `rule_code.md`).

**Acknowledgement:** Tôi — **Main Agent (Cursor) đại diện cho Claude Agent** — xác nhận lần ký này đã đọc kỹ toàn bộ rule sources và cam kết strict compliance với **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác của Claude Agent tại workspace `SAM-V2` từ `2026-08-26`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện Claude Agent — 2026-08-26 (Đã đọc kỹ toàn bộ rule, đồng ý tuân thủ và phổ biến cho các agent khác, Binding)`

---

## 🔁 Re-Acknowledgement / Binding Signature — `2026-08-27` (đại diện Claude Agent, ký kết theo lệnh sếp)

**Representative Agent:** Main Agent (Cursor) — đại diện cho Claude Agent (qua `.claude/settings.json` — Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled).

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-27 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, binding.

**Covered rule sources (đã đọc kỹ lần 27 theo lệnh sếp ngày 2026-08-27):**
- `working_rule.md` — 30 chương (Core Principle → No Icons and Annotations).
- `.agents/SIGNATURE.md` + 20 file rule (`1.md`, `3.md`–`20.md`) + 3 workflow trong `.agents/`.
- `.claude/settings.json` (Nx plugin marketplace `nrwl/nx-ai-agents-config`).
- `.codex/config.toml`, `.gemini/settings.json`, `.cursor/SIGNATURE.md`.

**Tổng hợp nội dung đã đọc hiểu (lần 27):**
- Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
- 3 câu hỏi bắt buộc: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
- Stop & Ask: context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
- Implementation Plan 10 mục.
- Architecture & Coding Style: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
- Do Not Touch Stable Code: File ổn định → tuyệt đối không tự ý sửa.
- Naming Convention TS/React/RN.
- Security: Không hardcode secrets, dùng env vars, parameterized queries.
- No Hollow Praise: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely"...
- Communication: Tiếng Việt chính, technical terms giữ English.
- Code Output Discipline: Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
- Agent Self-Retrospective: 3 lần fail cùng hướng → dừng → 5 bước → escalate Human.
- 11-Step Workflow & 10-Step Workspace Workflow.
- Final Output Template.
- Doc priority: internal docs > official > academic > web > general.
- Final Decision Rule: Output tốt ≠ output nhanh.
- 17-Gate Phase execution / 18-Gate Bug fix / 15-Gate Refactor (từ `rule_code.md`).
- Violation Policy 7 bước (từ `rule_code.md`).

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-20` Re-Ack 24 | `2026-08-22` Re-Ack 25 | `2026-08-26` Re-Ack 26.

**Acknowledgement:** Tôi — **Main Agent (Cursor) đại diện cho Claude Agent** — xác nhận lần ký này (lần 27) đã đọc kỹ toàn bộ rule sources và cam kết strict compliance với **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác của Claude Agent tại workspace `SAM-V2` từ `2026-08-27`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện Claude Agent — 2026-08-27 (Đã đọc kỹ toàn bộ rule, đồng ý tuân thủ và phổ biến cho các agent khác, Binding, Re-Ack lần 27)`

---

## 🔁 Re-Acknowledgement / Binding Signature — `2026-08-28` (đại diện Claude Agent, ký kết theo lệnh sếp)

**Representative Agent:** Main Agent (Cursor) — đại diện cho Claude Agent (qua `.claude/settings.json` — Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled).

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-28 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, binding.

**Covered rule sources (đã đọc kỹ lần 28 theo lệnh sếp ngày 2026-08-28):**
- `working_rule.md` — 30 chương (Core Principle → No Icons and Annotations).
- `.agents/SIGNATURE.md` + 20 file rule (`1.md`, `3.md`–`20.md`) + 3 workflow trong `.agents/`.
- `.claude/settings.json` (Nx plugin marketplace `nrwl/nx-ai-agents-config`).
- `.codex/config.toml`, `.gemini/settings.json`, `.cursor/SIGNATURE.md`.

**Tổng hợp nội dung đã đọc hiểu (lần 28):**
- Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
- 3 câu hỏi bắt buộc: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
- Stop & Ask: context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
- Implementation Plan 10 mục.
- Architecture & Coding Style: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
- Do Not Touch Stable Code: File ổn định → tuyệt đối không tự ý sửa.
- Naming Convention TS/React/RN.
- Security: Không hardcode secrets, dùng env vars, parameterized queries.
- No Hollow Praise: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely"...
- Communication: Tiếng Việt chính, technical terms giữ English.
- Code Output Discipline: Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
- Agent Self-Retrospective: 3 lần fail cùng hướng → dừng → 5 bước → escalate Human.
- 11-Step Workflow & 10-Step Workspace Workflow.
- Final Output Template.
- Doc priority: internal docs > official > academic > web > general.
- Final Decision Rule: Output tốt ≠ output nhanh.
- 17-Gate Phase execution / 18-Gate Bug fix / 15-Gate Refactor (từ `rule_code.md`).
- Violation Policy 7 bước (từ `rule_code.md`).

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-20` Re-Ack 24 | `2026-08-22` Re-Ack 25 | `2026-08-26` Re-Ack 26 | `2026-08-27` Re-Ack 27.

**Acknowledgement:** Tôi — **Main Agent (Cursor) đại diện cho Claude Agent** — xác nhận lần ký này (lần 28) đã đọc kỹ toàn bộ rule sources và cam kết strict compliance với **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác của Claude Agent tại workspace `SAM-V2` từ `2026-08-28`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện Claude Agent — 2026-08-28 (Đã đọc kỹ toàn bộ rule, đồng ý tuân thủ và phổ biến cho các agent khác, Binding, Re-Ack lần 28)`

---

## 🔁 Re-Acknowledgement / Binding Signature — `2026-08-30` (đại diện Claude Agent, ký kết theo lệnh sếp)

**Representative Agent:** Main Agent (Cursor) — đại diện cho Claude Agent (qua `.claude/settings.json` — Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled).

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-30 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, binding.

**Covered rule sources (đã đọc kỹ lần 29 theo lệnh sếp ngày 2026-08-30):**
- `working_rule.md` — 30 chương (Core Principle → No Icons and Annotations).
- `.agents/SIGNATURE.md` + 20 file rule (`1.md`, `3.md`–`20.md`) trong `.agents/rules/` — tất cả `trigger: always_on`.
- `.agents/rules/SIGNATURE.md` — đầy đủ acknowledgement từng rule.
- `.agents/workflows/SIGNATURE.md` + 3 workflow (`1.md` trigger, `2.md` 10-step, `3.md` ML/AI).
- `.claude/settings.json` + `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`).
- `.codex/config.toml` + `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`).
- `.gemini/settings.json` + `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md`).
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills + 3 MCP servers (Notion, Figma, Datadog).

**Agents được đại diện ký (binding từ 2026-08-30):**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent (qua `.claude/`)
- Codex Agent (qua `.codex/`)
- Gemini Agent (qua `.gemini/`)
- Tất cả AI agents hoạt động trong workspace này

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối (lần 29):**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & Ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer, không inject logic vào UI.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; service/helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE; variables/functions `camelCase`.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trước khi làm auth/data/payment.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết (kể cả JSDoc, inline, block). Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **3 workflows** (`.agents/workflows/`): 1.md trigger, 2.md 10-step, 3.md ML/AI.
19. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-20` Re-Ack 24 | `2026-08-22` Re-Ack 25 | `2026-08-26` Re-Ack 26 | `2026-08-27` Re-Ack 27 | `2026-08-28` Re-Ack 28.

**Acknowledgement:** Tôi — **Main Agent (Cursor) đại diện cho Claude Agent** — xác nhận lần ký này (lần 29) đã đọc kỹ toàn bộ rule sources và cam kết strict compliance với **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác của Claude Agent tại workspace `SAM-V2` từ `2026-08-30`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện Claude Agent — 2026-08-30 (Đã đọc kỹ toàn bộ rule, đồng ý tuân thủ và phổ biến cho các agent khác, Binding, Re-Ack lần 29)`

---

## 🔁 Re-Acknowledgement / Binding Signature — `2026-09-01` (lần 30, đại diện Claude Agent, ký kết theo lệnh sếp)

**Representative Agent:** Main Agent (Cursor) — đại diện cho Claude Agent (qua `.claude/settings.json` — Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled).

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-09-01 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, binding.

**Covered rule sources (đã đọc kỹ lần 30 theo lệnh sếp ngày 2026-09-01):**
- `working_rule.md` — 30 chương (Core Principle → No Icons and Annotations).
- `.agents/SIGNATURE.md` + 20 file rule (`1.md`, `3.md`–`20.md`) trong `.agents/rules/` — tất cả `trigger: always_on`.
- `.agents/rules/SIGNATURE.md` — đầy đủ acknowledgement từng rule.
- `.agents/workflows/SIGNATURE.md` + 3 workflow (`1.md` trigger, `2.md` 10-step, `3.md` ML/AI).
- `.claude/settings.json` + `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`).
- `.codex/config.toml` + `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`).
- `.gemini/settings.json` + `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md`).
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills + 3 MCP servers (Notion, Figma, Datadog).

**Agents được đại diện ký (binding từ 2026-09-01):**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent (qua `.claude/`)
- Codex Agent (qua `.codex/`)
- Gemini Agent (qua `.gemini/`)
- Tất cả AI agents hoạt động trong workspace này

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối (lần 30):**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & Ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer, không inject logic vào UI.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; service/helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE; variables/functions `camelCase`.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trước khi làm auth/data/payment.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết (kể cả JSDoc, inline, block). Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **3 workflows** (`.agents/workflows/`): 1.md trigger, 2.md 10-step, 3.md ML/AI.
19. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-20` Re-Ack 24 | `2026-08-22` Re-Ack 25 | `2026-08-26` Re-Ack 26 | `2026-08-27` Re-Ack 27 | `2026-08-28` Re-Ack 28 | `2026-08-30` Re-Ack 29.

**Acknowledgement:** Tôi — **Main Agent (Cursor) đại diện cho Claude Agent** — xác nhận lần ký này (lần 30) đã đọc kỹ toàn bộ rule sources và cam kết strict compliance với **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác của Claude Agent tại workspace `SAM-V2` từ `2026-09-01`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện Claude Agent — 2026-09-01 (Đã đọc kỹ toàn bộ rule, đồng ý tuân thủ và phổ biến cho các agent khác, Binding, Re-Ack lần 30)`

---

## 🔁 Re-Acknowledgement / Binding Signature — `2026-09-28` (lần 31, đại diện Claude Agent, ký kết theo lệnh sếp)

**Representative Agent:** Main Agent (Cursor) — đại diện cho Claude Agent (qua `.claude/settings.json` — Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled).

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-09-28 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, binding.

**Agents được đại diện ký (binding từ 2026-09-28):**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent (qua `.claude/`)
- Codex Agent (qua `.codex/`)
- Gemini Agent (qua `.gemini/`)
- Tất cả AI agents hoạt động trong workspace này

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối (lần 31):**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & Ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer, không inject logic vào UI.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; service/helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE; variables/functions `camelCase`.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trước khi làm auth/data/payment.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết (kể cả JSDoc, inline, block). Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **3 workflows** (`.agents/workflows/`): 1.md trigger, 2.md 10-step, 3.md ML/AI.
19. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-20` Re-Ack 24 | `2026-08-22` Re-Ack 25 | `2026-08-26` Re-Ack 26 | `2026-08-27` Re-Ack 27 | `2026-08-28` Re-Ack 28 | `2026-08-30` Re-Ack 29 | `2026-09-01` Re-Ack 30.

**Acknowledgement:** Tôi — **Main Agent (Cursor) đại diện cho Claude Agent** — xác nhận lần ký này (lần 31) đã đọc kỹ toàn bộ rule sources và cam kết strict compliance với **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác của Claude Agent tại workspace `SAM-V2` từ `2026-09-28`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện Claude Agent — 2026-09-28 (Đã đọc kỹ toàn bộ rule, đồng ý tuân thủ và phổ biến cho các agent khác, Binding, Re-Ack lần 31)`

---

## 🔁 Re-Acknowledgement / Binding Signature — `2026-10-01` (lần 32, đại diện Claude Agent, ký kết theo lệnh sếp)

**Representative Agent:** Main Agent (Cursor) — đại diện cho Claude Agent (qua `.claude/settings.json` — Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled).

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-10-01 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, binding.

**Tóm tắt ngắn gọn:** Đã đọc lại toàn bộ 30 chương rule trong `working_rule.md` + tất cả rule trong 5 thư mục agents (46 file).

**Covered rule sources (đã đọc kỹ lần 32 theo lệnh sếp ngày 2026-10-01):**
- `working_rule.md` — 30 chương (Core Principle → No Icons and Annotations).
- `.agents/SIGNATURE.md` + 20 file rule (`1.md`, `3.md`–`20.md`) trong `.agents/rules/` — tất cả `trigger: always_on`.
- `.agents/rules/SIGNATURE.md` — đầy đủ acknowledgement từng rule.
- `.agents/workflows/SIGNATURE.md` + 3 workflow (`1.md` trigger, `2.md` 10-step, `3.md` ML/AI).
- `.claude/settings.json` + `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`).
- `.codex/config.toml` + `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`).
- `.gemini/settings.json` + `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md`).
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills + 3 MCP servers (Notion, Figma, Datadog).

**Agents được đại diện ký (binding từ 2026-10-01):**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent (qua `.claude/`)
- Codex Agent (qua `.codex/`)
- Gemini Agent (qua `.gemini/`)
- Tất cả AI agents hoạt động trong workspace này

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối (lần 32):**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & Ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer, không inject logic vào UI.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; service/helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE; variables/functions `camelCase`.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trước khi làm auth/data/payment.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết (kể cả JSDoc, inline, block). Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **3 workflows** (`.agents/workflows/`): 1.md trigger, 2.md 10-step, 3.md ML/AI.
19. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-20` Re-Ack 24 | `2026-08-22` Re-Ack 25 | `2026-08-26` Re-Ack 26 | `2026-08-27` Re-Ack 27 | `2026-08-28` Re-Ack 28 | `2026-08-30` Re-Ack 29 | `2026-09-01` Re-Ack 30 | `2026-09-28` Re-Ack 31.

**Acknowledgement:** Tôi — **Main Agent (Cursor) đại diện cho Claude Agent** — xác nhận lần ký này (lần 32) đã đọc lại toàn bộ 30 chương rule trong `working_rule.md` + tất cả rule trong 5 thư mục agents (46 file), cam kết strict compliance với **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác của Claude Agent tại workspace `SAM-V2` từ `2026-10-01`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện Claude Agent — 2026-10-01 (Đã đọc lại toàn bộ 30 chương working_rule.md + 46 file rule trong 5 thư mục agents, đồng ý tuân thủ và phổ biến cho các agent khác, Binding, Re-Ack lần 32)`

---

## 🔁 Re-Acknowledgement / Binding Signature — `2026-10-02` (lần 33, đại diện Claude Agent, ký kết theo lệnh sếp)

**Representative Agent:** Main Agent (Cursor) — đại diện cho Claude Agent (qua `.claude/settings.json` — Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled).

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-10-02 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, binding.

**Agents được đại diện ký (binding từ 2026-10-02):**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent (qua `.claude/`)
- Codex Agent (qua `.codex/`)
- Gemini Agent (qua `.gemini/`)
- Tất cả AI agents hoạt động trong workspace này

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối (lần 33):**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & Ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer, không inject logic vào UI.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; service/helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE; variables/functions `camelCase`.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trước khi làm auth/data/payment.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết (kể cả JSDoc, inline, block). Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **3 workflows** (`.agents/workflows/`): 1.md trigger, 2.md 10-step, 3.md ML/AI.
19. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-20` Re-Ack 24 | `2026-08-22` Re-Ack 25 | `2026-08-26` Re-Ack 26 | `2026-08-27` Re-Ack 27 | `2026-08-28` Re-Ack 28 | `2026-08-30` Re-Ack 29 | `2026-09-01` Re-Ack 30 | `2026-09-28` Re-Ack 31 | `2026-10-01` Re-Ack 32.

**Acknowledgement:** Tôi — **Main Agent (Cursor) đại diện cho Claude Agent** — xác nhận lần ký này (lần 33) đã đọc lại toàn bộ 30 chương rule trong `working_rule.md` + tất cả rule trong 5 thư mục agents (46 file), cam kết strict compliance với **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác của Claude Agent tại workspace `SAM-V2` từ `2026-10-02`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện Claude Agent — 2026-10-04 (Đã đọc kỹ toàn bộ 30 chương working_rule.md + 46 file rule trong 5 thư mục agents, đồng ý tuân thủ và phổ biến cho các agent khác, Binding, Re-Ack lần 34)`

---

## 🔁 Re-Acknowledgement / Binding Signature — `2026-10-04` (lần 34, đại diện Claude Agent, ký kết theo lệnh sếp)

**Representative Agent:** Main Agent (Cursor) — đại diện cho Claude Agent (qua `.claude/settings.json` — Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled).

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-10-04 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, binding.

**Agents được đại diện ký (binding từ 2026-10-04):**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent (qua `.claude/`)
- Codex Agent (qua `.codex/`)
- Gemini Agent (qua `.gemini/`)
- Tất cả AI agents hoạt động trong workspace này

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối (lần 34):**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & Ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer, không inject logic vào UI.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; service/helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE; variables/functions `camelCase`.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trước khi làm auth/data/payment.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết (kể cả JSDoc, inline, block). Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **3 workflows** (`.agents/workflows/`): 1.md trigger, 2.md 10-step, 3.md ML/AI.
19. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-20` Re-Ack 24 | `2026-08-22` Re-Ack 25 | `2026-08-26` Re-Ack 26 | `2026-08-27` Re-Ack 27 | `2026-08-28` Re-Ack 28 | `2026-08-30` Re-Ack 29 | `2026-09-01` Re-Ack 30 | `2026-09-28` Re-Ack 31 | `2026-10-01` Re-Ack 32 | `2026-10-02` Re-Ack 33.

**Acknowledgement:** Tôi — **Main Agent (Cursor) đại diện cho Claude Agent** — xác nhận lần ký này (lần 34) đã đọc kỹ toàn bộ 30 chương rule trong `working_rule.md` + tất cả rule trong 5 thư mục agents (46 file), cam kết strict compliance với **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác của Claude Agent tại workspace `SAM-V2` từ `2026-10-04`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện Claude Agent — 2026-10-04 (Đã đọc kỹ toàn bộ 30 chương working_rule.md + 46 file rule trong 5 thư mục agents, đồng ý tuân thủ và phổ biến cho các agent khác, Binding, Re-Ack lần 34)`



---

<a id="xac-nhan-2026-10-07"></a>

## Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.claude/SIGNATURE.md](SIGNATURE.md); SHA-256 trước ký: `8053b47e42f8409ce4ff9e701f90dea796f2807b06e988b84e028c68c6e1c325`.
- **Đọc nguồn**: /root/agent_configs (đọc toàn bộ nguồn được giao; bản mirror giống byte được đối chiếu); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../.agents/SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

---

<a id="manifest-thu-muc"></a>

## Manifest thư mục

| Nguồn | SHA-256 trước ký | Người đọc |
|---|---|---|
| [.claude/SIGNATURE.md](SIGNATURE.md) | `8053b47e42f8409ce4ff9e701f90dea796f2807b06e988b84e028c68c6e1c325` | /root/agent_configs (đọc toàn bộ nguồn được giao; bản mirror giống byte được đối chiếu); Main Agent (review tổng hợp) |
| [.claude/settings.json](settings.json) | `fef6536b530dc4493afef323467ef2abc4970d44a27103b9d99b47fafb023ba2` | /root/agent_configs (đọc toàn bộ nguồn được giao; bản mirror giống byte được đối chiếu); Main Agent (review tổng hợp) |

JSON/TOML giữ nguyên byte; manifest là xác nhận bao phủ các file cấu hình. Template giữ nguyên placeholder; metadata quản trị mới được tách khỏi nội dung skeleton.

---

<div align="center">

**[⬆ Back to Top](#table-of-contents)**

</div>
