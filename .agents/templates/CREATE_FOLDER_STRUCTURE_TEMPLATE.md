# CREATE_FOLDER_STRUCTURE_TEMPLATE — REPOSITORY DIRECTORY LAYOUT & ORGANIZATIONAL PRINCIPLES

> **Establish clear architectural principles, boundaries, and decision rules governing what must be global/shared versus what should be colocated within self-contained features, labs, or research units.**
>
> **Primary principle:** Constitutional `/agents` at Root · Dual-Paradigm (Single-Track vs Multi-Track) · Global vs Colocated · Sentinel `.gitkeep`

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/AGENTS-Constitutional%20Root-0B1220?style=for-the-badge&logo=openai&logoColor=FFFFFF" alt="Constitutional Root" />
<img src="https://img.shields.io/badge/Archetypes-2%20Paradigms-0B1220?style=for-the-badge&logo=layers&logoColor=FFFFFF" alt="2 Paradigms" />
<img src="https://img.shields.io/badge/Placement-3%20Decision%20Rules-0B1220?style=for-the-badge&logo=checklist&logoColor=00C853" alt="3 Decision Rules" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>6</strong><br/>Rule Chapters</td>
<td align="center"><strong>2</strong><br/>Archetypes</td>
<td align="center"><strong>3</strong><br/>Placement Principles</td>
<td align="center"><strong>11</strong><br/>Artifact Categories</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>0</strong><br/>Nested `/agents` Allowed</td>
<td align="center"><strong>100%</strong><br/>Runtime in `runs/&lt;ts&gt;`</td>
<td align="center"><strong>100%</strong><br/>Weights in `.gitignore`</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `CREATE_FOLDER_STRUCTURE_TEMPLATE.md` |
| **Purpose** | Standardized skeleton — Repository directory layout & organizational principles |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/rules/CODEBASE_AUDIT.md`, `.agents/rules/LOGGING_CHECKPOINT_RULES.md`, `docs/README.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> `/agents` PHẢI ở root và KHÔNG BAO GIỜ được duplicate vào feature. Tất cả runtime output (checkpoints, logs, weights) phải vào `experiments/runs/<ts>_<run_name>/` hoặc unit-local `runs/`. Weights KHÔNG BAO GIỜ ở root hay flat trong `src/`.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Constitutional Core & Governance Discoverability | [2](#sec-2) | Dual-Paradigm Archetypes |
| [3](#sec-3) | Global vs. Colocated Classification Matrix | [4](#sec-4) | Agent Decision Rules for Artifact Placement |
| [5](#sec-5) | Runtime Output Namespacing & Sentinel Rules | [6](#sec-6) | Audit & Enforcement Protocol |
| [7](#sec-7) | Acknowledgement & Signatures | | |

---

<a id="sec-1"></a>

## 🧭 1. CONSTITUTIONAL CORE & GOVERNANCE DISCOVERABILITY

- **Motivation/Background**: Deep learning projects vary widely in scale — from focused single-track investigations to large multi-lab coursework or multi-track research suites. Forcing every project into one rigid global folder layout causes either confusion for small projects or massive scattering and namespace collisions for modular projects.
- **Purpose**: Establish clear architectural principles, boundaries, and decision rules governing what must be global/shared versus what should be colocated within self-contained features, labs, or research units, while ensuring constitutional governance (`/agents`) remains permanently discoverable at the repository root.
- **Overview Pipeline**: Derived from lessons learned during the 3-lab coursework consolidation and codified as an immutable governance rule.
- **Detailed Plan**: §1 Constitutional Core & Governance Discoverability; §2 Dual-Paradigm Archetypes (Single-Track vs Multi-Track); §3 Global vs. Colocated Classification Matrix; §4 Agent Decision Rules for Artifact Placement; §5 Runtime Output Namespacing & Sentinel Rules; §6 Audit & Enforcement Protocol.
- **References**: `.agents/rules/CODEBASE_AUDIT.md`, `.agents/rules/LOGGING_CHECKPOINT_RULES.md`, `docs/README.md`.
- **Created**: 2026-07-25T00:00:00+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

Regardless of project scale or track topology, the root **`/agents`** directory is the immutable constitutional anchor of the entire repository:

| # | Rule | Detail |
|---:|---|---|
| 1 | **Always at Repository Root** | AI agents land at the workspace root. `/agents` MUST reside at the top level so that any agent, tool, or human engineer immediately discovers the binding rules and templates upon arrival. |
| 2 | **Never Duplicated Across Features** | Never create nested `feature_a/agents/` or `lab1/agents/`. Governance is unified and repository-wide. |
| 3 | **Strict Content Isolation** | `/agents` contains ONLY immutable rules (`.agents/rules/`), document templates (`.agents/templates/`), and the agent entry point (`.agents/README.md`). All evolving project notes, plans, and reports live outside `/agents`. |

[⬆ Back to top](#create_folder_structure_template--repository-directory-layout--organizational-principles)

---

<a id="sec-2"></a>

## 🧭 2. DUAL-PARADIGM ARCHETYPES

The template officially supports two organizational paradigms based on project complexity:

### 2.1 Archetype A — Single-Track / Monolithic Layout (Small / Focused Projects)

Best for: Single research papers, standalone model exploration, or a cohesive single-task pipeline.

```text
project_root/
├── agents/                                # Universal governance (immutable rules & templates)
│   ├── rules/
│   └── templates/
├── docs/                                  # Global project documentation
│   ├── README.md                          # Master index
│   ├── PURPOSE.md                         # Project brief & locked objective
│   ├── OVERVIEW.md                        # Living roadmap
│   ├── shared/                            # Universal SOPs & handoffs
│   ├── phases/                            # Phase specifications (01_DATA_PREP.md, etc.)
│   ├── progress/                          # Live session trackers (*_STATUS.md)
│   ├── experiments/                       # Experiment writeups & hypotheses
│   ├── bugs/                              # Bug diagnoses & regression tests
│   └── references/                        # Reusable guides (Git, Optuna, etc.)
├── src/                                   # Maintainable Python package (flat layers)
│   ├── data/
│   ├── models/
│   ├── training/
│   ├── eval/
│   ├── experiments/
│   └── utils/
├── configs/                               # Centralized YAML configurations
├── data/                                  # raw/ (immutable) & processed/
├── experiments/                           # Runtime artifacts: runs/ (checkpoints) & results/
├── notebooks/                             # Exploratory demos & analysis only (NO training)
├── requirements/                          # Multi-tier dependency specs (base.txt, dev.txt)
├── requirements.txt                       # Proxy referencing requirements/dev.txt
├── pyproject.toml                         # Packaging and tool configs
└── tests/                                 # Centralized unit and smoke test suite
```

### 2.2 Archetype B — Multi-Track / Feature-Modular Layout (Multi-Lab / Multi-Feature)

Best for: Multi-lab coursework (e.g. LAB1, LAB2, LAB3), research suites evaluating multiple independent domains (e.g. CV vs NLP vs RL), or systems with self-contained feature tracks.

In this archetype, work is naturally partitioned into self-contained units (e.g., `features/<name>/`, `tracks/<name>/`, `labs/<name>/`, or namespaced packages `src/<name>/`). Related code, tests, and documentation are **colocated within that unit** to prevent scattering across unrelated global directories:

```text
project_root/
├── agents/                                # GLOBAL: Single constitutional anchor (rules & templates)
├── docs/                                  # GLOBAL: Cross-cutting project overview & shared SOPs
│   ├── README.md                          # Master index linking all tracks
│   ├── PURPOSE.md                         # Overarching repository mission
│   ├── OVERVIEW.md                        # Central roadmap indexing all tracks/features
│   └── shared/                            # Universal SOPs (HOW_TO_SETUP, HANDOFF, ML_PIPELINE)
│
├── requirements/                          # GLOBAL: Shared dependency tiers
│   ├── base.txt                           # Universal core (numpy, torch, etc.)
│   ├── track1.txt                         # Track 1 specific packages (e.g. torchvision)
│   ├── track2.txt                         # Track 2 specific packages (e.g. transformers, peft)
│   └── dev.txt                            # Unified test/lint suite
│
├── tracks/ (or features/ or labs/ or src/)
│   ├── track_alpha/                       # Self-contained research or feature unit
│   │   ├── code/ (or src/)                # Track-specific models, datasets, & training scripts
│   │   ├── tests/                         # Track-specific test battery
│   │   ├── configs/                       # Track-specific hyperparameters & configs
│   │   ├── docs/                          # Track-specific specs (phases, hypotheses, bugs)
│   │   │   ├── phases/
│   │   │   ├── experiments/
│   │   │   └── bugs/
│   │   └── experiments/                   # Track runtime outputs: runs/ & results/
│   │
│   └── track_beta/                        # Independent second feature or lab track
│       ├── code/
│       ├── tests/
│       ├── configs/
│       ├── docs/
│       └── experiments/
│
├── pyproject.toml                         # Unified packaging discoverable across all tracks
└── tests/                                 # Global cross-cutting integration & smoke tests
```

> [!TIP]
> Both paradigms preserve the same core contract: **Constitutional `/agents` at root, script-driven training, full-state checkpoints, and verifiable tests.**

[⬆ Back to top](#create_folder_structure_template--repository-directory-layout--organizational-principles)

---

<a id="sec-3"></a>

## 🧭 3. GLOBAL VS. COLOCATED CLASSIFICATION MATRIX

| Artifact Type | Scope | Canonical Placement | Architectural Rationale |
|:---|:---|:---|:---|
| **Agent Constitution (`/agents`)** | **Global** | Root `agents/` (`rules/`, `templates/`, `README.md`) | Universal rules apply across all tracks. Agents land at root and require deterministic discovery. Never duplicate `/agents`. |
| **Strategic Goals & Roadmap** | **Global** | `docs/PURPOSE.md`, `docs/OVERVIEW.md`, `docs/README.md` | Single pane of glass indexing overall project objectives, active tracks, and roadmap milestones. |
| **Shared Engineering SOPs** | **Global** | `docs/shared/` (`HOW_TO_SETUP_AI_AGENT.md`, `HANDOFF_TEMPLATE.md`, etc.) | Cross-cutting operational protocols used identically by all tracks. |
| **Dependency & Build Config** | **Global** | `pyproject.toml`, `requirements/` (`base.txt`, `dev.txt`), `.github/workflows/ci.yml` | Unified packaging discovery, central linting, and CI pipeline execution. |
| **Cross-Track Integration Tests** | **Global** | Root `tests/` (`test_smoke.py`, cross-system workflows) | Validates that all tracks co-exist cleanly without package or dependency collisions. |
| **System Benchmark Reports** | **Global** | `docs/experiments/` & `experiments/results/` | Comparative analyses that benchmark multiple tracks against each other. |
| **Feature / Lab Source Code** | **Colocated** | `<unit>/code/` or `src/<unit>/` | Keeps implementation isolated within its logical domain. |
| **Feature / Lab Unit Tests** | **Colocated** | `<unit>/tests/` or `tests/<unit>/` | Keeps tests adjacent to code; enables targeted test execution without running unrelated tracks. |
| **Feature / Lab Experiment Specs** | **Colocated** | `<unit>/docs/experiments/` or `docs/experiments/<unit>/` | Prevents high-volume experiment writeups from cluttering global folders. |
| **Feature / Lab Bug Post-Mortems** | **Colocated** | `<unit>/docs/bugs/` or `docs/bugs/<unit>/` | Isolates defect history to the affected module or track. |
| **Feature / Lab Configurations** | **Colocated** | `<unit>/configs/` or `configs/<unit>/` | Hyperparameters and data paths remain packaged with the code that consumes them. |
| **Runtime Artifacts (Runs/Weights)** | **Isolated** | `experiments/runs/<ts>_<unit>_<run>/` or `<unit>/experiments/runs/` | Strictly gitignored (sentinel `.gitkeep` only). Never save weights in `src/` or repository root. |

[⬆ Back to top](#create_folder_structure_template--repository-directory-layout--organizational-principles)

---

<a id="sec-4"></a>

## 🧭 4. AGENT DECISION RULES FOR ARTIFACT PLACEMENT

When an AI agent or human engineer needs to create a new file or directory, follow this 3-step decision flow:

```mermaid
flowchart TD
    Q1{"Is it a binding rule or document template?"}
    Q1 -- Yes --> A1["Place in /.agents/rules/ or /.agents/templates/ (Root)"]
    Q1 -- No --> Q2{"Does it affect the entire repository / multiple tracks?"}
    Q2 -- Yes --> A2["Place in Global Root (docs/, requirements/, tests/)"]
    Q2 -- No --> Q3{"Which specific feature, lab, or research track owns it?"}
    Q3 --> A3["Colocate within that unit's folder (code, tests, docs, configs)"]
    A3 --> A4["Register / Cross-reference in docs/OVERVIEW.md"]
```

### 4.1 The 3 Placement Principles

| # | Principle | Detail |
|---:|---|---|
| 1 | **The Scope Test** | Ask: *"If this feature or lab were deleted or extracted into its own repository tomorrow, would this artifact become irrelevant?"* If **YES** → It is **Unit-Scoped** and must be **colocated** within that feature/track. If **NO** (e.g., repository roadmap, agent setup guide, base requirements) → It is **Global**. |
| 2 | **The Colocation Principle ("Keep Together What Changes Together")** | Do NOT scatter a feature's artifacts across 5 unrelated global folders if the project is organized into tracks. If creating an experiment for `lab2_cifar10`, place its experiment spec in `labs/lab2/docs/experiments/` (or `docs/experiments/lab2/`), its test in `tests/lab2/`, and its config in `configs/lab2/`. |
| 3 | **The Global Discoverability Rule** | Any colocated track, phase, or milestone MUST be indexed in the living roadmap (`docs/OVERVIEW.md`) and referenced in the master documentation index (`docs/README.md`). Colocated never means hidden: root documentation always links to modular documentation. |

[⬆ Back to top](#create_folder_structure_template--repository-directory-layout--organizational-principles)

---

<a id="sec-5"></a>

## 🧭 5. RUNTIME OUTPUT NAMESPACING & SENTINEL RULES

### 5.1 Clean Root Protection

- Generated model weights, training checkpoints, logs, and metrics must NEVER be saved to the repository root or flat inside `src/`.
- All runtime execution outputs MUST resolve to `experiments/runs/<ts>_<run_name>/` (or unit-local `runs/`).

### 5.2 Version Control Protection (`.gitignore`)

- All runtime runs (`**/runs/*`), checkpoints (`*.pt`, `*.bin`, `*.safetensors`), processed data, and caches must be ignored in `.gitignore`.
- Sentinel `.gitkeep` files must be committed to ensure runtime directory hierarchies exist on fresh checkouts.

[⬆ Back to top](#create_folder_structure_template--repository-directory-layout--organizational-principles)

---

<a id="sec-6"></a>

## 🧭 6. AUDIT & ENFORCEMENT PROTOCOL

- Before beginning non-trivial work, agents must execute the procedure in [.agents/rules/CODEBASE_AUDIT.md](../rules/CODEBASE_AUDIT.md) to ensure the current tree aligns with the declared project archetype.
- Any unauthorized scattering of unit-specific files into global folders, or any intrusion of mutable project files into `/agents`, represents an actionable finding with resolution tracked in the audit report.

---

<a id="sec-7"></a>

## 🧭 7. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md](CREATE_FOLDER_STRUCTURE_TEMPLATE.md); SHA-256 trước ký: `e069be326503578be000b5850715bbd2293382ba2acb259b0b60b6036c7f14fe`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#create_folder_structure_template--repository-directory-layout--organizational-principles)
