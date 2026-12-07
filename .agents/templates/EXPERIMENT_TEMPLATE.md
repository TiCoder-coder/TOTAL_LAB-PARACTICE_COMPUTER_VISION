# EXPERIMENT_TEMPLATE — EXPERIMENT SPECIFICATION & REPORT TEMPLATE

> **Document the objective, single variable changed, baseline comparison, 5W1H results, and findings for an individual experiment. Place at `docs/experiments/<EXP_ID>_<NAME>.md`.**
>
> **Primary principle:** Hypothesis First · Single-Variable Change · 5W1H Results · Reproducible Protocol

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Doc-Experiment%20Report-0B1220?style=for-the-badge&logo=checklist&logoColor=00C853" alt="Experiment Report" />
<img src="https://img.shields.io/badge/Sections-7%20Chapters-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="7 Chapters" />
<img src="https://img.shields.io/badge/Single-Variable-Principle-0B1220?style=for-the-badge&logo=atom&logoColor=FFFFFF" alt="Single-Variable" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>7</strong><br/>Template Sections</td>
<td align="center"><strong>4</strong><br/>Metadata Fields</td>
<td align="center"><strong>5</strong><br/>Hyperparameter Keys</td>
<td align="center"><strong>5</strong><br/>Decision Outcomes</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>1</strong><br/>Changed Variable Per Experiment</td>
<td align="center"><strong>100%</strong><br/>5W1H Block Required</td>
<td align="center"><strong>100%</strong><br/>Reproduction Command Listed</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `EXPERIMENT_TEMPLATE.md` |
| **Purpose** | Standardized skeleton — Experiment specification & report |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `agents/rules/MD_CONVENTION.md`, `agents/rules/RESULTS_REPORTING.md`, `agents/rules/LOGGING_CHECKPOINT_RULES.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Mỗi experiment chỉ thay đỔI MỘT biến; mọi metric báo cáo phải kèm 5W1H; decision phải là một trong: ADOPTED / REJECTED / NEEDS_FURTHER_STUDY.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Objective & Hypothesis | [2](#sec-2) | Controlled Variables |
| [3](#sec-3) | Setup & Hyperparameters | [4](#sec-4) | Empirical Results (5W1H) |
| [5](#sec-5) | Key Findings & Regressions | [6](#sec-6) | Reproduction Protocol |
| [7](#sec-7) | Associated Links | [8](#sec-8) | Acknowledgement & Signatures |

---

<a id="header-skeleton"></a>

## 📋 TEMPLATE HEADER (COPY-PASTE INTO NEW EXPERIMENT FILE)

> **Bản skeleton phía dưới được giữ nguyên — đây là phần người dùng copy vào `docs/experiments/<EXP_ID>_<NAME>.md`.**

```markdown
# <EXPERIMENT_ID>: <TITLE> — Experiment Specification & Report

- **Motivation/Background**: Systematic deep learning experimentation requires formal hypotheses, isolated variables, and reproducible artifacts to prevent confounding results.
- **Purpose**: Document the objective, single variable changed, baseline comparison, 5W1H results, and findings for an individual experiment.
- **Overview Pipeline**: Copy into `docs/experiments/<EXP_ID>_<NAME>.md` prior to executing the experiment, then populate results upon completion.
- **Detailed Plan**: §1 Objective & Hypothesis; §2 Controlled Variables; §3 Setup & Hyperparameters; §4 Empirical Results (5W1H); §5 Key Findings & Regressions; §6 Reproduction Protocol.
- **References**: `agents/rules/MD_CONVENTION.md`, `agents/rules/RESULTS_REPORTING.md`, `agents/rules/LOGGING_CHECKPOINT_RULES.md`.
- **Created**: YYYY-MM-DDTHH:MM:SS±HH:MM
- **Last Updated**: YYYY-MM-DDTHH:MM:SS±HH:MM
```

### Metadata

- **Experiment ID**: `<e.g. EXP-01>`
- **Title**: `<e.g. RandAugment + Cutout on ConvNeXt-Tiny>`
- **Status**: [To Do | In Progress | Completed | Superseded | Canceled]
- **Target Script**: [`src/experiments/...`](...)
- **Output Directory**: [`experiments/runs/...`](...)

[⬆ Back to top](#experiment_template--experiment-specification--report-template)

---

<a id="sec-1"></a>

## 🧭 1. OBJECTIVE & HYPOTHESIS

- **Hypothesis**: <Clear statement of expected performance shift, e.g. "Introducing RandAugment (N=2, M=9) will reduce validation overfitting and improve top-1 accuracy by ≥0.5%">
- **Success Criteria**: <Quantifiable metric threshold, e.g. "Val accuracy ≥ 95.0% without training divergence">

---

<a id="sec-2"></a>

## 🧭 2. CONTROLLED VARIABLES (SINGLE-VARIABLE PRINCIPLE)

- **Variable Changed**: `<the single experimental modification, e.g. data augmentation transform>`
- **Held Constant**: `<model backbone, learning rate schedule, seed, optimizer, batch size>`

---

<a id="sec-3"></a>

## 🧭 3. SETUP & HYPERPARAMETERS

- **Dataset Split**: <Train / Val / Test sizes, seed>
- **Model Architecture**: [`src/models/...`](...)
- **Hyperparameters**:
  - `epochs`: <int>
  - `batch_size`: <int>
  - `lr`: <float>
  - `optimizer`: <name, weight_decay>
  - `seed`: 42

---

<a id="sec-4"></a>

## 🧭 4. EMPIRICAL RESULTS (5W1H)

> **5W1H — <Headline Result>**
> - **What**: Top-1 Accuracy on test split
> - **Why**: Measure generalization gain over baseline
> - **When**: Measured YYYY-MM-DD on checkpoint `<run_name>_best.pt`
> - **Where**: Artifacts in `experiments/runs/<run_dir>/`; run on `<device>`
> - **Who**: `<author/team>`
> - **How**: Evaluated with deterministic evaluation protocol, no TTA

### 4.1 Comparison Table

| Model / Configuration | Val Loss | Val Acc (%) | Test Acc (%) | Δ Acc (%) | Checkpoint |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Baseline** | 0.245 | 94.20 | 94.10 | — | `baseline_best.pt` |
| **Experiment (<EXP_ID>)** | **0.210** | **94.85** | **94.70** | **+0.60** | `<exp_best>.pt` |

---

<a id="sec-5"></a>

## 🧭 5. KEY FINDINGS & REGRESSIONS

- **Primary Finding**: <Plain-language summary of what occurred>
- **Regressions / Caveats**: <Any unexpected training slowdown, VRAM spikes, or per-class drops>
- **Decision**: [ADOPTED | REJECTED | NEEDS_FURTHER_STUDY]

---

<a id="sec-6"></a>

## 🧭 6. REPRODUCTION PROTOCOL

```bash
# Execute training script
python -m src.experiments.<script_name> --epochs 30 --seed 42

# Evaluate checkpoint
python -m src.eval.evaluate_model --checkpoint experiments/runs/<run_dir>/checkpoints/<run>_best.pt
```

---

<a id="sec-7"></a>

## 🧭 7. ASSOCIATED LINKS

- Interactive Notebook Analysis: [`notebooks/...`](...)
- Task Status: [`docs/progress/<PHASE>_STATUS.md`](...)
- Master Experiment Index: [`docs/experiments/README.md`](README.md)

---

<a id="sec-8"></a>

## 🧭 8. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/templates/EXPERIMENT_TEMPLATE.md](EXPERIMENT_TEMPLATE.md); SHA-256 trước ký: `5e990dab64e45bc055e5afb34983d4ce1b113e7774d69a3c5b4b18d06e48d452`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#experiment_template--experiment-specification--report-template)
