# SMOKE_TEST_CHECKLIST — PRE-EXECUTION VERIFICATION CHECKLIST

> **Defines strict smoke test criteria that every data, model, and training script must satisfy prior to full-budget execution.**
>
> **Primary principle:** Smoke Before Heavy · Synthetic Slice · Finite Loss · Headless Plots

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Checklist-Pre--Execution-0B1220?style=for-the-badge&logo=checklist&logoColor=00C853" alt="Pre-Execution" />
<img src="https://img.shields.io/badge/Sections-3%20Chapters-0B1220?style=for-the-badge&logo=layers&logoColor=FFFFFF" alt="3 Chapters" />
<img src="https://img.shields.io/badge/Threshold-60%20Second%20Budget-0B1220?style=for-the-badge&logo=clock&logoColor=FFFFFF" alt="60s Budget" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>3</strong><br/>Rule Chapters</td>
<td align="center"><strong>4</strong><br/>Script Categories</td>
<td align="center"><strong>2</strong><br/>Exemption Types</td>
<td align="center"><strong>0</strong><br/>Heavy Runs w/o Smoke</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>100%</strong><br/>Smoke Before Heavy</td>
<td align="center"><strong>60s</strong><br/>Smoke Time Budget</td>
<td align="center"><strong>100%</strong><br/>Loss Must Be Finite</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `SMOKE_TEST_CHECKLIST.md` |
| **Purpose** | Behavior rule — Pre-execution verification checklist |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/rules/AGENT_AI.md`, `.agents/rules/LOGGING_CHECKPOINT_RULES.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Trước khi trigger full training hoặc launch long experiment: PHẢI smoke test với synthetic slice/tiny data. Loss phải finite, finish trong ~60 giây, không GUI/Tkinter errors.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | What Counts as a Smoke Test | [2](#sec-2) | Hard Agent Enforcement Rule |
| [3](#sec-3) | Exemptions | [4](#sec-4) | Acknowledgement & Signatures |

---

<a id="sec-1"></a>

## 🧭 1. WHAT COUNTS AS A SMOKE TEST

- **Motivation/Background**: Running full dataset training or long-running experiment pipelines without prior validation risks wasting hours of compute and agent context on elementary syntax or tensor shape errors.
- **Purpose**: Define strict smoke test criteria that every data, model, and training script must satisfy prior to full-budget execution.
- **Overview Pipeline**: Executed locally on CPU or dev GPU before triggering heavy jobs.
- **Detailed Plan**: §1 Definition of Smoke Tests; §2 Minimum Acceptance Criteria; §3 Hard Agent Enforcement Rule; §4 Exemptions.
- **References**: `.agents/rules/AGENT_AI.md`, `.agents/rules/LOGGING_CHECKPOINT_RULES.md`.
- **Created**: 2026-07-25T00:00:00+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

### 1.1 Smoke Test by Script Category

| Category | Method | Pass Criteria |
|---|---|---|
| **Data Pipelines** | Run on a synthetic slice or micro-subset (e.g. 50–100 rows). | Assert output shape, channel dimensions, tensor dtypes, and non-NaN values. |
| **Model Builders** | Forward pass a single batch of dummy inputs (`x = torch.randn(2, C, H, W)`). | Assert logits shape matches `(2, num_classes)`. |
| **Training Scripts** | Execute CLI with `--smoke` or `--epochs 1` on tiny batch size. | Checkpoint files (`<run>_best.pt`, `<run>_last.pt`) are created on disk. Run log and JSONL metrics are generated in `experiments/runs/<ts>_<run_name>/`. Loss is finite (not NaN or Inf). Finishes in under ~60 seconds. |
| **Evaluation Scripts** | Run inference on small held-out batch. | Verify confusion matrix, metric dict, and plots write properly without Tkinter or GUI dependency errors. |

[⬆ Back to top](#smoke_test_checklist--pre-execution-verification-checklist)

---

<a id="sec-2"></a>

## 🧭 2. HARD AGENT ENFORCEMENT RULE

Before triggering full training or launching long experiments:

| # | Step | Description |
|---:|---|---|
| 1 | The agent MUST either verify that a smoke test has already succeeded for the current script revision, OR | — |
| 2 | Execute the smoke test explicitly and verify clean output in the session. | — |

[⬆ Back to top](#smoke_test_checklist--pre-execution-verification-checklist)

---

<a id="sec-3"></a>

## 🧭 3. EXEMPTIONS

- Pure read-only inspection commands (`df.info()`, `df.describe()`).
- Trivial helper functions with dedicated unit tests.

[⬆ Back to top](#smoke_test_checklist--pre-execution-verification-checklist)

---

<a id="sec-4"></a>

## 🧭 4. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/templates/SMOKE_TEST_CHECKLIST.md](SMOKE_TEST_CHECKLIST.md); SHA-256 trước ký: `2ffc8ac7c40ad861d3a94fef55ed29465668ea55eafdc42ad51b60cfdbf431a0`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#smoke_test_checklist--pre-execution-verification-checklist)
