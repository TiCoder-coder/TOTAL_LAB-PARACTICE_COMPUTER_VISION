---
name: nx-run-tasks
description: Helps with running tasks in an Nx workspace. USE WHEN the user wants to execute build, test, lint, serve, or run any other tasks defined in the workspace.
---

# Nx Run Tasks — Skill Definition

> **Skill `nx-run-tasks` — chạy tasks (build/test/lint/serve) trong Nx workspace với syntax chuẩn và cờ tiện ích.**
>
> File này là SKILL definition cho Cursor — hỗ trợ agent chạy: (1) single task, (2) multiple tasks (`run-many`), (3) affected projects (`affected`), kèm theo các flags `--skipNxCache`, `--verbose`, `--nxBail`, `--configuration`. Tài liệu gồm discovery (`nx show project`), filters (`-p`, `--exclude`, `--parallel`), patterns cho CI.

<div align="center">

<img src="https://img.shields.io/badge/Type-Skill-0B1220?style=for-the-badge&logo=cursor&logoColor=FFFFFF" alt="Type: Skill" />
<img src="https://img.shields.io/badge/Scope-nx--run--tasks-111827?style=for-the-badge&logo=nrwl&logoColor=FFFFFF" alt="Scope: nx-run-tasks" />
<img src="https://img.shields.io/badge/Engine-Nx%20CLI-0B1220?style=for-the-badge&logo=nrwl&logoColor=FFFFFF" alt="Engine: Nx CLI" />
<img src="https://img.shields.io/badge/Initial_Signature-2026--10--07-0B1220?style=for-the-badge&logo=git&logoColor=FFFFFF" alt="Initial Signature: 2026-10-07" />
<img src="https://img.shields.io/badge/Last_Updated-2026--12--18-0B1220?style=for-the-badge&logo=clock&logoColor=FFFFFF" alt="Last Updated: 2026-12-18" />

</div>

<div align="center">

| Metric | Value |
|---|---|
| **Skill Name** | `nx-run-tasks` |
| **Primary Commands** | `nx run`, `nx run-many -t <targets>`, `nx affected -t <targets>` |
| **Discovery** | `nx show project <name> --json` (lấy `targets`) |
| **Parallel Default** | 3 (override bằng `--parallel`) |
| **Override Capability** | Cờ CLI: `--skipNxCache`, `--verbose`, `--nxBail`, `--configuration` |

</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `.cursor/skills/nx-run-tasks/SKILL.md` |
| **Purpose** | Skill definition cho việc chạy Nx tasks |
| **Primary Language** | English (skill body) + Vietnamese (header / signature) |
| **Related Files** | `nx-run-tasks/SIGNATURE.md`, `nx-workspace/SKILL.md` |
| **Binding Entry Point** | `.cursor/SIGNATURE.md` → `.cursor/skills/nx-run-tasks/SKILL.md` |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; không có nhúng CSS/JS |
| **Decision Authority** | Human / Project Owner |

> [!NOTE]
> Header phong cách này (badges + document control) được thêm ngày `2026-10-08` theo yêu cầu refactor. Toàn bộ nội dung skill và signature bên dưới được giữ nguyên vẹn.

---

## TABLE OF CONTENTS

| Section | Topic |
|---:|---|
| [🧭 Metadata — Quản trị quy tắc](#metadata--xin-yn-quan-trị-quy-tac) | Quản trị rule audit header |
| [🧭 Understand which tasks can be run](#understand-which-tasks-can-be-run) | Discovery với `nx show project` |
| [🧭 Run a single task](#run-a-single-task) | `nx run <project>:<task>` |
| [🧭 Run multiple tasks](#run-multiple-tasks) | `nx run-many -t <targets>` |
| [🧭 Run tasks for affected projects](#run-tasks-for-affected-projects) | `nx affected -t <targets>` |
| [🧭 Useful flags](#useful-flags) | Common CLI flags |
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


You can run tasks with Nx in the following way.

Keep in mind that you might have to prefix things with npx/pnpx/yarn if the user doesn't have nx installed globally. Look at the package.json or lockfile to determine which package manager is in use.

For more details on any command, run it with `--help` (e.g. `nx run-many --help`, `nx affected --help`).

## Understand which tasks can be run

You can check those via `nx show project <projectname> --json`, for example `nx show project myapp --json`. It contains a `targets` section which has information about targets that can be run. You can also just look at the `package.json` scripts or `project.json` targets, but you might miss out on inferred tasks by Nx plugins.

## Run a single task

```
nx run <project>:<task>
```

where `project` is the project name defined in `package.json` or `project.json` (if present).

## Run multiple tasks

```
nx run-many -t build test lint typecheck
```

You can pass a `-p` flag to filter to specific projects, otherwise it runs on all projects. You can also use `--exclude` to exclude projects, and `--parallel` to control the number of parallel processes (default is 3).

Examples:

- `nx run-many -t test -p proj1 proj2` — test specific projects
- `nx run-many -t test --projects=*-app --exclude=excluded-app` — test projects matching a pattern
- `nx run-many -t test --projects=tag:api-*` — test projects by tag

## Run tasks for affected projects

Use `nx affected` to only run tasks on projects that have been changed and projects that depend on changed projects. This is especially useful in CI and for large workspaces.

```
nx affected -t build test lint
```

By default it compares against the base branch. You can customize this:

- `nx affected -t test --base=main --head=HEAD` — compare against a specific base and head
- `nx affected -t test --files=libs/mylib/src/index.ts` — specify changed files directly

## Useful flags

These flags work with `run`, `run-many`, and `affected`:

- `--skipNxCache` — rerun tasks even when results are cached
- `--verbose` — print additional information such as stack traces
- `--nxBail` — stop execution after the first failed task
- `--configuration=<name>` — use a specific configuration (e.g. `production`)


---

## Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.cursor/skills/nx-run-tasks/SKILL.md](SKILL.md); SHA-256 trước ký: `544e773afd7eb6d22b7768f8932a150f6767becb61b34608060d0f11bcb722f3`.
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
