# RESULTS_REPORTING — 5W1H RULES FOR EVERY REPORTED RESULT

> **Makes the 5W1H principle (What, Why, When, Where, Who, How) mandatory for every metric presented in docs, notebooks, or reports.**
>
> **Primary principle:** A Number Alone Is a Claim · Every Result Has 5W1H Context · No Bare Numbers

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/Reporting-5W1H%20Required-0B1220?style=for-the-badge&logo=checkmarx&logoColor=00C853" alt="5W1H Required" />
<img src="https://img.shields.io/badge/Context-Full%20Provenance-0B1220?style=for-the-badge&logo=files&logoColor=FFFFFF" alt="Full Provenance" />
<img src="https://img.shields.io/badge/Scope-Bug%20%2F%20Experiment-0B1220?style=for-the-badge&logo=markdown&logoColor=FFFFFF" alt="Bug / Experiment Scope" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>5</strong><br/>Rule Chapters</td>
<td align="center"><strong>6</strong><br/>5W1H Dimensions</td>
<td align="center"><strong>8</strong><br/>Common Metric Catalog</td>
<td align="center"><strong>0</strong><br/>Bare Numbers Allowed</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>100%</strong><br/>Result Tables Preceded by 5W1H Block</td>
<td align="center"><strong>100%</strong><br/>Reproducible Benchmark over Claim</td>
<td align="center"><strong>0</strong><br/>5W1H Block May Be Skipped</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `RESULTS_REPORTING.md` |
| **Purpose** | Behavior rule — 5W1H rules for every reported result |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `agents/rules/RESULTS_REPORTING.md`; cross-references `MD_CONVENTION.md`, `experiments/results/README.md` |
| **Source Integration Date** | 2026-10-08 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Một con số đơn lẻ KHÔNG phải kết quả — đó là một claim. Mọi metric presented phải kèm 5W1H explanation; benchmark reproducible mới đáng tin hơn một claim không ổn định.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | The Rule | [2](#sec-2) | Required 5W1H Block |
| [3](#sec-3) | Metric Description Pairs | [4](#sec-4) | Where It Applies |
| [5](#sec-5) | Checklist | [6](#sec-6) | Acknowledgement & Signatures |

---

<a id="sec-1"></a>

## 🧭 1. THE RULE

- **Motivation/Background**: Results shown to teammates or teachers were often bare numbers (e.g. `test_acc=97.21%`) with no context, making them unverifiable and hard to interpret.
- **Purpose**: Make the 5W1H principle (What, Why, When, Where, Who, How) mandatory for every metric presented in docs, notebooks, or reports.
- **Overview Pipeline**: Applies to every result in `agents/experiments/*.md`, `experiments/results/*`, and analysis notebooks.
- **Detailed Plan**: §1 the 5W1H rule; §2 the required block format; §3 metric-description pairs (project-definable); §4 where it applies; §5 checklist.
- **References**: `agents/experiments/README.md`, `experiments/results/README.md`, `agents/rules/MD_CONVENTION.md`.
- **Created**: 2026-07-25T00:00:00+07:00
- **Last Updated**: 2026-10-08T05:18:00+07:00

Every result value reported to teammates or teachers MUST be accompanied by a 5W1H explanation. A number alone is not a result — it is a claim.

| Dimension | Question |
|---|---|
| **What** | Which metric, computed on which data split, which model variant. |
| **Why** | The question this metric answers / why it matters. |
| **When** | When it was measured (date, checkpoint, epoch, seed). |
| **Where** | Where the artifact lives (file/notebook/plot path) and where it was run (device). |
| **Who** | Who produced it (author/team) and who it is for. |
| **How** | How it was computed (evaluation protocol, hyperparameters, leakage notes). |

[⬆ Back to top](#results_reporting--5w1h-rules-for-every-reported-result)

---

<a id="sec-2"></a>

## 🧭 2. REQUIRED 5W1H BLOCK

Insert this block (or the equivalent table) before any results table in a report:

```markdown
> **5W1H — <Result headline>**
> - **What**: ...
> - **Why**: ...
> - **When**: measured <date> on checkpoint <name> (epoch <n>, seed <s>).
> - **Where**: artifacts in `experiments/results/<file>.json`; run on <device>.
> - **Who**: <author> — for <audience>.
> - **How**: <evaluation protocol, hyperparameters, leakage guarantees>.
```

For per-metric explanations use the table form in §3.

[⬆ Back to top](#results_reporting--5w1h-rules-for-every-reported-result)

---

<a id="sec-3"></a>

## 🧭 3. METRIC DESCRIPTION PAIRS

Every metric in a table must have a companion "what it means / how it is computed" line. **Extend this table per project** — add every metric your project actually reports (e.g. per-class accuracy, confusion counts, latency, throughput, F1 per class). Common starting points:

| Metric | 5W1H description |
|---|---|
| `test_acc` | What: top-1 accuracy on the official test split. How: argmax over softmax, no TTA unless stated. Why: headline generalization. |
| `val_acc` / `val_loss` | What: metrics on the fixed validation split (seed 42). How: computed every epoch after the training step. Why: model selection. |
| `F1 (macro)` | What: mean per-class F1. Why: class-balance-aware summary. |
| `precision` / `recall` | What: per-class precision/recall. Why: reveals minority-class failure modes (report for imbalanced data, never just accuracy). |
| `dAcc` | What: delta vs a fixed reference baseline. How: `metric - baseline`. Why: isolates the added method's gain. |
| `params (M)` | What: total parameter count. Why: model size / memory cost. |
| `latency (ms)` | What: mean±std wall-clock per inference batch. How: `time.perf_counter`, warmup iterations, fixed batch size. Why: deployment cost. |
| `img/s` | What: throughput = batch/latency. Why: efficiency at serving time. |

> [!NOTE]
> **Note (from experience):** measured `GFLOPs` proved unstable (dataloader noise dominated the 1–2% spread) and did not reflect real cost — prefer params + latency + throughput as the meaningful, reproducible efficiency metrics.

[⬆ Back to top](#results_reporting--5w1h-rules-for-every-reported-result)

---

<a id="sec-4"></a>

## 🧭 4. WHERE IT APPLIES

- `agents/experiments/*.md` result tables (add the block above each table).
- `experiments/results/README.md` metric index (every file gets What/Why/How).
- Notebook analysis sections that present numbers to an audience.
- Any message to teammates/teachers quoting a metric.

[⬆ Back to top](#results_reporting--5w1h-rules-for-every-reported-result)

---

<a id="sec-5"></a>

## 🧭 5. CHECKLIST

- [ ] Every table has a 5W1H block (or header row with context).
- [ ] Every metric has a companion description (§3 table or inline).
- [ ] Split, seed, checkpoint, and evaluation protocol are stated.
- [ ] Artifact file paths are given.
- [ ] No bare numbers without context.

[⬆ Back to top](#results_reporting--5w1h-rules-for-every-reported-result)

---

<a id="sec-6"></a>

## 🧭 6. ACKNOWLEDGEMENT & SIGNATURES

> **Bản gốc được giữ nguyên — phần sau đây là historical content (KHÔNG chỉnh sửa nội dung).**

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [.agents/rules/RESULTS_REPORTING.md](RESULTS_REPORTING.md); SHA-256 trước ký: `4445d5d7e19a7a4cbbdbeb4305c8574299df5a2705b194972367b49675733e52`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

[⬆ Back to top](#results_reporting--5w1h-rules-for-every-reported-result)
