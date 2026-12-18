# NAMING_CONVENTION — NAMING STANDARDS FOR FILES, CODE & EXPERIMENTS

> **Defines strict naming rules for Python files, modules, classes, functions, notebooks, configs, and experiment runs.**
>
> **Primary principle:** Consistent Naming · Discoverable by Tests · Timestamped Runs · No Ad-Hoc Renames

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Python-snake__case-0B1220?style=for-the-badge&logo=python&logoColor=3776AB" alt="Python snake_case" />
<img src="https://img.shields.io/badge/Classes-PascalCase-0B1220?style=for-the-badge&logo=java&logoColor=FFFFFF" alt="PascalCase" />
<img src="https://img.shields.io/badge/Docs-UPPER__SNAKE__CASE-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="UPPER_SNAKE_CASE" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>4</strong><br/>Rule Chapters</td>
<td align="center"><strong>7</strong><br/>Naming Categories</td>
<td align="center"><strong>3</strong><br/>Prohibited Practices</td>
<td align="center"><strong>0</strong><br/>Ad-Hoc Renames Allowed</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>100%</strong><br/>Tests Prefixed `test_`</td>
<td align="center"><strong>100%</strong><br/>Timestamped Run Dirs</td>
<td align="center"><strong>0</strong><br/>Public Interface Renames w/o Approval</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `NAMING_CONVENTION.md` |
| **Purpose** | Behavior rule — Naming standards for files, code & experiments |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/rules/NAMING_CONVENTION.md`; cross-references `CREATE_FOLDER_STRUCTURE_TEMPLATE.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Không tự ý đặt tên mới giữa dự án; không rename public interface hoặc module mà không có approval; không overwrite thư mục run — luôn tạo thư mục timestamped mới.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Files & Directories | [2](#sec-2) | Code Identifiers |
| [3](#sec-3) | Experiments & Runs | [4](#sec-4) | Prohibited Practices |
| [5](#sec-5) | Acknowledgement & Signatures | | |

---

<a id="sec-1"></a>

## 🧭 1. FILES & DIRECTORIES

- **Motivation/Background**: Arbitrary or inconsistent naming schemes break automated test discovery, module imports, and experiment artifact tracking across sessions.
- **Purpose**: Define strict naming rules for Python files, modules, classes, functions, notebooks, configs, and experiment runs.
- **Overview Pipeline**: Applied whenever creating or refactoring files in the repository.
- **Detailed Plan**: §1 File & Directory Naming; §2 Code Identifiers; §3 Experiment & Run Identifiers; §4 Prohibited Practices.
- **References**: `.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md`.
- **Created**: 2026-07-25T00:00:00+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

| Object | Naming Rule | Example |
|---|---|---|
| Python Scripts & Modules | `snake_case.py` | `train_model.py`, `dataloader.py` |
| Tests | `test_<module_name>.py` | `test_transforms.py`, `test_loaders.py` |
| Notebooks | `NN_<short_purpose>.ipynb` | `01_data_exploration.ipynb`, `02_baseline_evaluation.ipynb` |
| Documentation | `UPPER_SNAKE_CASE.md` | `CREATE_FOLDER_STRUCTURE_TEMPLATE.md`, `DATA_PREPARATION.md` |
| Configs | `config.yaml` or `config_<feature_name>.yaml` | — |

[⬆ Back to top](#naming_convention--naming-standards-for-files-code--experiments)

---

<a id="sec-2"></a>

## 🧭 2. CODE IDENTIFIERS

| Object | Naming Rule | Example |
|---|---|---|
| Functions & Methods | `snake_case`, verb-first | `load_dataset()`, `compute_metrics()` |
| Classes | `PascalCase` | `ResNetFeatureExtractor`, `IMDBCleanlabAuditor` |
| Constants | `UPPER_SNAKE_CASE` | `IMAGENET_MEAN`, `DEFAULT_SEED` |
| Private/Internal Helpers | Leading underscore `_` | `_extract_features()` |

[⬆ Back to top](#naming_convention--naming-standards-for-files-code--experiments)

---

<a id="sec-3"></a>

## 🧭 3. EXPERIMENTS & RUNS

| Object | Naming Rule | Example |
|---|---|---|
| Experiment Scripts | `exp_<nn>_<description>.py` or `<task>_train.py` | — |
| Run Directories | `<YYYYMMDD_HHMMSS>_<run_name>` | `20260906_172000_resnet18_baseline` |
| Checkpoint Files | `<run_name>_best.pt` and `<run_name>_last.pt` | — |
| Registry | `registry.json` tracks `run_name -> latest_run_dir` | — |

[⬆ Back to top](#naming_convention--naming-standards-for-files-code--experiments)

---

<a id="sec-4"></a>

## 🧭 4. PROHIBITED PRACTICES

- Never invent ad-hoc naming conventions mid-project.
- Never rename existing public interfaces or modules without human approval.
- Never overwrite previous run directories; always mint a new timestamped directory.

[⬆ Back to top](#naming_convention--naming-standards-for-files-code--experiments)

---

<a id="sec-5"></a>

## 🧭 5. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/rules/NAMING_CONVENTION.md](NAMING_CONVENTION.md); SHA-256 trước ký: `f3f3473be80cea517241467737aa7e57a00b5c6e67d194f3a24b1d85c8cb3bdd`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#naming_convention--naming-standards-for-files-code--experiments)
