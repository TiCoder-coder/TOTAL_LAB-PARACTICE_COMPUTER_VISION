# COMMIT_CONVENTION — GIT COMMIT MESSAGE & COMPANION DOCUMENT STANDARD

> **Defines the mandatory commit message conventions, the Companion Markdown Document rule, the tiered triggering policy, and the `Companion-Doc:` Git trailer standard for human and AI contributors.**
>
> **Primary principle:** One Atomic Change · Documented Commit · ≤72 Char Imperative Subject · Trailer-Cited Documentation

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Commits-Conventional-0B1220?style=for-the-badge&logo=git&logoColor=F05032" alt="Conventional Commits" />
<img src="https://img.shields.io/badge/Trailer-Companion--Doc-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="Companion-Doc Trailer" />
<img src="https://img.shields.io/badge/Tiers-2%20Levels-0B1220?style=for-the-badge&logo=layers&logoColor=FFFFFF" alt="2 Tiers" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>7</strong><br/>Rule Chapters</td>
<td align="center"><strong>7</strong><br/>Commit Types</td>
<td align="center"><strong>3</strong><br/>Canonical Trailer Keys</td>
<td align="center"><strong>2</strong><br/>Documentation Tiers</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>≤72</strong><br/>Subject Char Limit</td>
<td align="center"><strong>0</strong><br/>Untracked Secrets</td>
<td align="center"><strong>100%</strong><br/>Major Commits Have Companion-Doc</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `COMMIT_CONVENTION.md` |
| **Purpose** | Behavior rule — Git commit message & companion document standard |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/rules/COMMIT_CONVENTION.md`; cross-references `CREATE_FOLDER_STRUCTURE_TEMPLATE.md`, `MD_CONVENTION.md`, `AGENT_AI.md`, `docs/references/GIT_AND_RELEASE_BEST_PRACTICES.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Mỗi commit Tier 1 (major & structural) PHẢI có companion Markdown document trong `docs/` được commit cùng; commit message PHẢI có `Companion-Doc:` trailer.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Conventional Commit Message Anatomy | [2](#sec-2) | The Companion Markdown Document Rule |
| [3](#sec-3) | Tiered Documentation Scope Matrix | [4](#sec-4) | Standard Git Trailer Specification (`Companion-Doc:`) |
| [5](#sec-5) | Machine Parseability & Audit Automation | [6](#sec-6) | Concrete Good vs. Bad Examples |
| [7](#sec-7) | Pre-Commit Quality Checklist | [8](#sec-8) | Acknowledgement & Signatures |

---

<a id="sec-1"></a>

## 🧭 1. CONVENTIONAL COMMIT MESSAGE ANATOMY

- **Motivation/Background**: In AI-assisted and machine learning codebases, Git history easily degrades into fragmented diffs where the technical rationale, experimental context, or audit trail is lost. Conventional commit messages provide structural consistency, but non-trivial engineering changes require deep context that exceeds the brevity limits of a commit body.
- **Purpose**: Define the mandatory commit message conventions, the Companion Markdown Document rule (the "Documented-Commit" mandate), the tiered triggering policy, and the `Companion-Doc:` Git trailer standard for human and AI contributors.
- **Overview Pipeline**: Formulated during project consolidation and audit hardening to ensure every commit in repository history provides an immediate, machine-parseable pointer to its authoritative documentation summary.
- **Detailed Plan**: §1 Conventional Commit Message Anatomy; §2 The Companion Markdown Document Rule; §3 Tiered Documentation Scope Matrix; §4 Standard Git Trailer Specification (`Companion-Doc:`); §5 Machine Parseability & Audit Automation; §6 Concrete Good vs. Bad Examples; §7 Pre-Commit Quality Checklist.
- **References**: `.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md`, `.agents/rules/MD_CONVENTION.md`, `.agents/rules/AGENT_AI.md`, `docs/references/GIT_AND_RELEASE_BEST_PRACTICES.md`.
- **Created**: 2026-09-08T11:05:00+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

Every commit message in the repository MUST adhere to the Conventional Commits specification:

```text
<type>(<scope>): <imperative subject line ≤ 72 chars>

<optional body explaining the motivation, context, and key decisions>

Companion-Doc: docs/<path_to_companion_document>.md
```

### 1.1 Commit Types

| Type | Use For |
|---|---|
| `feat` | New feature, pipeline stage, or user-facing capability. |
| `fix` | Bug fix, error resolution, or data-patching remediation. |
| `refactor` | Code reorganization or cleanup without altering functional behavior. |
| `docs` | Documentation addition, specification update, or report generation. |
| `chore` | Governance synchronization, template alignment, dependency lockfile refresh. |
| `test` | Addition or modification of unit, integration, or smoke tests. |
| `perf` | Performance optimization, memory reduction, or throughput acceleration. |
| `ci` | Continuous integration workflow or runner configuration changes. |

### 1.2 Subject Line Rules

- **Imperative Mood**: Use "fix", "add", "update", "refactor" (not "fixed", "added", "updating").
- **Length Constraint**: Strictly **≤ 72 characters**. If the subject line cannot fit within 72 characters, the commit is likely attempting multiple unrelated changes.
- **Punctuation**: No trailing period.
- **Scope Discipline**: A commit must represent **one logical atomic change**. Never bundle unrelated changes (e.g. model bug fix + documentation cleanup) into a single commit.

[⬆ Back to top](#commit_convention--git-commit-message--companion-document-standard)

---

<a id="sec-2"></a>

## 🧭 2. THE COMPANION MARKDOWN DOCUMENT RULE

> ### The "Documented-Commit" Mandate
>
> **For every non-trivial commit, code modifications MUST be accompanied by a companion Markdown document (or an update to an existing authoritative document in `docs/`) staged and committed together with the code.**
>
> The commit message MUST explicitly cite the companion Markdown document using the standard Git trailer:
>
> ```text
> Companion-Doc: docs/<path>.md
> ```

### 2.1 Why This Rule Exists

| # | Reason |
|---:|---|
| 1 | **Traceability for Future Agents & Humans**: When scanning `git log` months later, developers and autonomous agents can immediately inspect the companion report to understand *why* architectural decisions were made, *how* data was filtered, and *what* empirical validation was executed. |
| 2 | **Preventing Code-Documentation Drift**: Committing code and documentation in separate commits leads to stranded documentation branches and uncommitted reports. Committing them atomically guarantees that repository documentation accurately mirrors the codebase state at every commit. |
| 3 | **Dual-Paradigm Architectural Discipline**: Reinforces the separation between immutable agent governance (`/agents`) and project knowledge memory (`docs/`). Companion documents reside in `docs/`, never in `/agents`. |

[⬆ Back to top](#commit_convention--git-commit-message--companion-document-standard)

---

<a id="sec-3"></a>

## 🧭 3. TIERED DOCUMENTATION SCOPE MATRIX

To prevent documentation bloat on trivial tasks while ensuring comprehensive records for substantial engineering milestones, commits are categorized into two tiers:

| Tier | Commit Classification | Examples | Documentation Requirement | Git Trailer Requirement |
|:---|:---|:---|:---|:---|
| **Tier 1: Major & Structural Commits** | Mandatory Dedicated or Updated Document | Architectural refactors · PR integration & merges · Multi-file features & training pipelines · Bug incident diagnoses & fixes · Codebase audit re-baselines · Completed experimental iterations | **Must create or update a dedicated document in `docs/`**: e.g., `docs/PR_<NN>_AUDIT_AND_MERGE_REPORT.md`, `docs/CODEBASE_AUDIT_REPORT.md`, `docs/bugs/BUG_<NN>_<DESC>.md`, `docs/experiments/EXP_<NN>_<DESC>.md`, `docs/phases/<PHASE>.md` | **Mandatory**: `Companion-Doc: docs/...` *(Optional secondary: `Report: docs/...`)* |
| **Tier 2: Routine Maintenance & Minor Edits** | Existing Progress Doc / In-line Citing | Single-line typo or lint fixes · Minor configuration parameter adjustments · Test fixture updates · Routine documentation touchups | **May update an existing status tracker in `docs/progress/` or cite the parent phase document.** No new dedicated Markdown file required. | **Optional / Recommended**: Cite parent tracker (e.g. `Companion-Doc: docs/progress/<PHASE>_STATUS.md`) or omit if purely self-describing. |

[⬆ Back to top](#commit_convention--git-commit-message--companion-document-standard)

---

<a id="sec-4"></a>

## 🧭 4. STANDARD GIT TRAILER SPECIFICATION (`Companion-Doc:`)

Git trailers are standard key-value metadata pairs placed at the very end of the commit message body (following an empty line), recognized natively by Git tools and automation scripts.

### 4.1 Canonical Trailer Keys

| Key | Purpose |
|---|---|
| `Companion-Doc:` | Primary pointer to the authoritative Markdown document documenting the commit. |
| `Report:` | Secondary pointer for formal reports (e.g. audit, merge, or benchmark evaluations). |
| `Fixes:` | Links to GitHub issue or bug incident tracker (e.g. `Fixes: docs/bugs/BUG_01_CELEBDF_TEST_LABEL_FIX.md`). |

### 4.2 Formatting Rules

1. Preceded by an empty line following the commit body.
2. Follows format: `Key: <relative_path_from_repo_root>`.
3. Target file must be committed within the same commit or exist on `main`.

```text
refactor(docs): migrate project documentation from agents/ to docs/ hierarchy

Reorganize repository layout to comply with Archetype A Dual-Paradigm rules.
Move all evolving project specifications, research guides, and experiment reports
into docs/, reserving /agents strictly for immutable rules and templates.

Companion-Doc: docs/CREATE_FOLDER_STRUCTURE_TEMPLATE.md
Report: docs/PR_05_AUDIT_AND_MERGE_REPORT.md
```

[⬆ Back to top](#commit_convention--git-commit-message--companion-document-standard)

---

<a id="sec-5"></a>

## 🧭 5. MACHINE PARSEABILITY & AUDIT AUTOMATION

By adhering to standard Git trailers, agents and CI/CD pipelines can programmatically extract documentation links:

```bash
# Extract all companion documents from recent commits
git log -n 10 --format="%(trailers:key=Companion-Doc,valueonly)"

# Verify every non-trivial commit has a companion document
git log --grep="feat" --format="%h %s %(trailers:key=Companion-Doc)"
```

This guarantees that automated codebase audit agents can inspect Git history and verify that every feature, refactor, and bug fix has verifiable documentation evidence.

[⬆ Back to top](#commit_convention--git-commit-message--companion-document-standard)

---

<a id="sec-6"></a>

## 🧭 6. CONCRETE GOOD VS. BAD EXAMPLES

### 6.1 Example 1 — Bug Fix with Incident Report

- **Good**:
  ```text
  fix(data): resolve Celeb-DF test set labeling inversion

  Correct substring matching in prepare_df40_splits.py to properly identify
  'celeb_test_fake_' prefixes, preventing 1,700 fakes from mislabeling as real.
  Regenerate all balanced test split manifests.

  Companion-Doc: docs/bugs/BUG_01_CELEBDF_TEST_LABEL_FIX.md
  ```
- **Bad**:
  ```text
  fix bug in test split
  ```

  *(Missing type scope, missing rationale, no companion incident report)*

### 6.2 Example 2 — PR Merge & Conflict Stabilization

- **Good**:
  ```text
  merge: resolve conflicts between main and PR #5 (bush-le:main)

  Resolve 32 conflicting files across data scripts, models, and notebooks.
  Adopt FlashAttention in dinov3_vit.py and preserve portable path resolution.

  Companion-Doc: docs/PR_05_AUDIT_AND_MERGE_REPORT.md
  ```
- **Bad**:
  ```text
  merged pr5 and fixed stuff
  ```

  *(Untraceable conflict resolution decisions; no audit report)*

### 6.3 Example 3 — Experimental Benchmark Evaluation

- **Good**:
  ```text
  feat(eval): add 44-methods zero-leakage balanced coursework evaluation

  Integrate DINOv3 ViT-S/16 and ConvNeXt-Tiny comparative evaluation harness
  across 21.4k balanced and 50k full test sets.

  Companion-Doc: docs/experiments/EXP_04_COURSEWORK_44METHODS_BENCHMARK.md
  Report: docs/CODEBASE_AUDIT_REPORT.md
  ```

[⬆ Back to top](#commit_convention--git-commit-message--companion-document-standard)

---

<a id="sec-7"></a>

## 🧭 7. PRE-COMMIT QUALITY CHECKLIST

Before running `git commit`, verify:

- [ ] Subject line uses imperative mood, lowercase (except proper nouns), and is **≤ 72 characters**.
- [ ] The commit represents **one logical atomic change**.
- [ ] Tier 1 changes include a companion Markdown document created or updated in `docs/`.
- [ ] The commit message contains the `Companion-Doc: docs/<path>.md` Git trailer.
- [ ] The companion document adheres to the 7-field header standard defined in `.agents/rules/MD_CONVENTION.md`.
- [ ] No temporary files, credentials, or large binary weights are staged.

[⬆ Back to top](#commit_convention--git-commit-message--companion-document-standard)

---

<a id="sec-8"></a>

## 🧭 8. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/rules/COMMIT_CONVENTION.md](COMMIT_CONVENTION.md); SHA-256 trước ký: `01e08614640957daff7ca16f3d1de00a6c2482a68ba93e35a4744cc8689e1e5d`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#commit_convention--git-commit-message--companion-document-standard)
