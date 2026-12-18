---
name: link-workspace-packages
description: 'Link workspace packages in monorepos (npm, yarn, pnpm, bun). USE WHEN: (1) you just created or generated new packages and need to wire up their dependencies, (2) user imports from a sibling package and needs to add it as a dependency, (3) you get resolution errors for workspace packages (@org/*) like "cannot find module", "failed to resolve import", "TS2307", or "cannot resolve". DO NOT patch around with tsconfig paths or manual package.json edits - use the package manager''s workspace commands to fix actual linking.'
---

# Link Workspace Packages — Skill Definition

> **Skill `link-workspace-packages` — hướng dẫn liên kết package trong monorepo qua package manager workspace commands (npm/yarn/pnpm/bun).**
>
> File này là SKILL definition cho Cursor — hỗ trợ agent nhận diện và xử lý các lỗi `cannot find module` / `failed to resolve import` xảy ra khi package trong monorepo chưa được khai báo workspace dependency đúng cách. Tài liệu gồm 3 phần: (1) detection theo lockfile, (2) command theo từng package manager, (3) examples + notes.

<div align="center">

<img src="https://img.shields.io/badge/Type-Skill-0B1220?style=for-the-badge&logo=cursor&logoColor=FFFFFF" alt="Type: Skill" />
<img src="https://img.shields.io/badge/Scope-link--workspace--packages-111827?style=for-the-badge&logo=npm&logoColor=FFFFFF" alt="Scope: link-workspace-packages" />
<img src="https://img.shields.io/badge/Package%20Managers-npm%20%7C%20yarn%20%7C%20pnpm%20%7C%20bun-EA4AAA?style=for-the-badge&logo=npm&logoColor=FFFFFF" alt="Package Managers" />
<img src="https://img.shields.io/badge/Initial_Signature-2026--10--07-0B1220?style=for-the-badge&logo=git&logoColor=FFFFFF" alt="Initial Signature: 2026-10-07" />
<img src="https://img.shields.io/badge/Last_Updated-2026--12--18-0B1220?style=for-the-badge&logo=clock&logoColor=FFFFFF" alt="Last Updated: 2026-12-18" />

</div>

<div align="center">

| Metric | Value |
|---|---|
| **Skill Name** | `link-workspace-packages` |
| **Detection Method** | `packageManager` field in root `package.json` **or** lockfile presence |
| **Workspace Protocols** | `workspace:*` (pnpm/bun), `workspace:^` (yarn), auto-symlink (npm) |
| **Primary Use Cases** | (1) Wire up deps cho package mới, (2) fix `cannot find module`, (3) add sibling as dependency |
| **Override Capability** | None — workspace protocol là cách duy nhất đúng |

</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `.cursor/skills/link-workspace-packages/SKILL.md` |
| **Purpose** | Skill definition hướng dẫn workspace linking (npm/yarn/pnpm/bun) |
| **Primary Language** | English (skill body) + Vietnamese (header / signature) |
| **Related Files** | `link-workspace-packages/SIGNATURE.md` |
| **Binding Entry Point** | `.cursor/SIGNATURE.md` → `.cursor/skills/link-workspace-packages/SKILL.md` |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; không có nhúng CSS/JS |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> File này là **SKILL definition**, không phải workflow tùy ý. Hãy làm theo đúng command trong bảng cho từng package manager — KHÔNG tự patch `tsconfig` paths hoặc sửa `package.json` thủ công.

> [!NOTE]
> Header phong cách này (badges + document control) được thêm ngày `2026-10-08` theo yêu cầu refactor. Toàn bộ nội dung skill và signature bên dưới được giữ nguyên vẹn.

---

## TABLE OF CONTENTS

| Section | Topic |
|---:|---|
| [🧭 Metadata — Quản trị quy tắc](#metadata--xin-yn-quan-trị-quy-tac) | Quản trị rule audit header |
| [🧭 Detect Package Manager](#detect-package-manager) | Phát hiện package manager đang dùng |
| [🧭 Workflow](#workflow) | Quy trình 4 bước chuẩn |
| [🧭 pnpm](#pnpm) | Lệnh pnpm + workspace protocol |
| [🧭 yarn (v2+/berry)](#yarn-v2-berry) | Lệnh yarn + workspace protocol |
| [🧭 npm](#npm) | Lệnh npm + auto-symlink |
| [🧭 bun](#bun) | Lệnh bun + workspace protocol |
| [🧭 Examples](#examples) | Ví dụ theo từng tình huống |
| [🧭 Notes](#notes) | Lưu ý quan trọng (hoisting, `private:true`) |
| [🧭 Xác nhận quy tắc — Codex](#xac-nhan-2026-10-07) | Codex binding signature |

---

<a id="metadata--xin-yn-quan-trị-quy-tac"></a>

## 🧭 Metadata — Xác nhận quản trị quy tắc

- **Motivation/Background**: Human yêu cầu đọc, phổ biến và ký xác nhận các quy tắc trước khi làm việc với app.
- **Purpose**: Ghi nhận người đại diện, phạm vi đọc và cam kết áp dụng; bảo toàn nội dung nguồn bên dưới.
- **Overview Pipeline**: Kiểm kê → đọc theo phạm vi → review → phổ biến → ký tuần tự → kiểm chứng.
- **Detailed Plan**: Nội dung nguồn (nếu có); xác nhận; manifest và cách áp dụng tại bản xác nhận dùng chung.
- **References**: [working_rule.md](../../../docs/rule_for_human&AI/working_rule_between_human&Agent/working_rule.md)
- **Created**: 2026-10-07T15:52:38+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

---

# Link Workspace Packages

Add dependencies between packages in a monorepo. All package managers support workspaces but with different syntax.

## Detect Package Manager

Check whether there's a `packageManager` field in the root-level `package.json`.

Alternatively check lockfile in repo root:

- `pnpm-lock.yaml` → pnpm
- `yarn.lock` → yarn
- `bun.lock` / `bun.lockb` → bun
- `package-lock.json` → npm

## Workflow

1. Identify consumer package (the one importing)
2. Identify provider package(s) (being imported)
3. Add dependency using package manager's workspace syntax
4. Verify symlinks created in consumer's `node_modules/`

---

## pnpm

Uses `workspace:` protocol - symlinks only created when explicitly declared.

```bash
# From consumer directory
pnpm add @org/ui --workspace

# Or with --filter from anywhere
pnpm add @org/ui --filter @org/app --workspace
```

Result in `package.json`:

```json
{ "dependencies": { "@org/ui": "workspace:*" } }
```

---

## yarn (v2+/berry)

Also uses `workspace:` protocol.

```bash
yarn workspace @org/app add @org/ui
```

Result in `package.json`:

```json
{ "dependencies": { "@org/ui": "workspace:^" } }
```

---

## npm

No `workspace:` protocol. npm auto-symlinks workspace packages.

```bash
npm install @org/ui --workspace @org/app
```

Result in `package.json`:

```json
{ "dependencies": { "@org/ui": "*" } }
```

npm resolves to local workspace automatically during install.

---

## bun

Supports `workspace:` protocol (pnpm-compatible).

```bash
cd packages/app && bun add @org/ui
```

Result in `package.json`:

```json
{ "dependencies": { "@org/ui": "workspace:*" } }
```

---

## Examples

**Example 1: pnpm - link ui lib to app**

```bash
pnpm add @org/ui --filter @org/app --workspace
```

**Example 2: npm - link multiple packages**

```bash
npm install @org/data-access @org/ui --workspace @org/dashboard
```

**Example 3: Debug "Cannot find module"**

1. Check if dependency is declared in consumer's `package.json`
2. If not, add it using appropriate command above
3. Run install (`pnpm install`, `npm install`, etc.)

## Notes

- Symlinks appear in `<consumer>/node_modules/@org/<package>`
- **Hoisting differs by manager:**
  - npm/bun: hoist shared deps to root `node_modules`
  - pnpm: no hoisting (strict isolation, prevents phantom deps)
  - yarn berry: uses Plug'n'Play by default (no `node_modules`)
- Root `package.json` should have `"private": true` to prevent accidental publish


---

## Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.cursor/skills/link-workspace-packages/SKILL.md](SKILL.md); SHA-256 trước ký: `f1f4a8dfc3e6392fe834807587f86de69109738b2b75ae4d2c21ddaec84fe454`.
- **Đọc nguồn**: /root/agent_configs (đọc toàn bộ nguồn được giao; bản mirror giống byte được đối chiếu); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../../../.agents/SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

---

<div align="center">

**[⬆ Back to Top](#table-of-contents)**

</div>
