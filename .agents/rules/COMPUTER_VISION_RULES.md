# COMPUTER_VISION_RULES — COMPUTER VISION EXPERIMENT & DATA GOVERNANCE

> **Defines the binding rules for Computer Vision work in this repository: dataset integrity, leakage prevention, deterministic preprocessing, augmentation policy, metric selection, visual evidence, and reproducibility of image pipelines.**
>
> **Primary principle:** No Leakage · Deterministic Preprocessing · Train-Only Augmentation · Metric Matches Task · Visual Evidence Required

<div align="center">

<img src="https://img.shields.io/badge/HUMAN-Decision%20Owner-111827?style=for-the-badge&logo=personio&logoColor=FFFFFF" alt="Human Decision Owner" />
<img src="https://img.shields.io/badge/DOMAIN-Computer%20Vision-0B1220?style=for-the-badge&logo=opencv&logoColor=5C3EE8" alt="Computer Vision" />
<img src="https://img.shields.io/badge/SPLIT-No%20Leakage-0B1220?style=for-the-badge&logo=shield&logoColor=00C853" alt="No Leakage" />
<img src="https://img.shields.io/badge/EVIDENCE-Visual%20Required-0B1220?style=for-the-badge&logo=image&logoColor=FFFFFF" alt="Visual Evidence" />

</div>

<div align="center">
<table>
<tr>
<td align="center"><strong>6</strong><br/>Rule Chapters</td>
<td align="center"><strong>3</strong><br/>Splits: train/val/test</td>
<td align="center"><strong>0</strong><br/>Augmentation on val/test</td>
<td align="center"><strong>100%</strong><br/>Runs Reproducible</td>
</tr>
<tr>
<td align="center"><strong>1</strong><br/>Decision Owner: Human</td>
<td align="center"><strong>0</strong><br/>Bare Accuracy Claims</td>
<td align="center"><strong>100%</strong><br/>Metric Matches Task</td>
<td align="center"><strong>100%</strong><br/>Predictions Visualized</td>
</tr>
</table>
</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `COMPUTER_VISION_RULES.md` |
| **Purpose** | Behavior rule — Computer Vision data, preprocessing, augmentation, metrics & reproducibility governance |
| **Primary Language** | Vietnamese; technical terminology remains in English where appropriate |
| **Integrated Source** | `.agents/rules/COMPUTER_VISION_RULES.md`; cross-references `PYTORCH_FRAMEWORK_RULES.md`, `LOGGING_CHECKPOINT_RULES.md`, `RESULTS_REPORTING.md`, `NOTEBOOK_HEADER_CONVENTION.md` |
| **Source Integration Date** | 2026-12-18 |
| **Visual Strategy** | Markdown-native + renderer-safe HTML; no embedded stylesheet blocks or JavaScript |
| **Decision Authority** | Human / Project Owner |

> [!IMPORTANT]
> Mọi experiment CV phải khoá được **split + preprocessing + seed**. Không được báo metric khi chưa nêu rõ đây là split nào, checkpoint nào, và tiền xử lý nào. Augmentation chỉ được áp dụng trên tập train.

---

## TABLE OF CONTENTS

| § | Topic | § | Topic |
|---:|---|---:|---|
| [1](#sec-1) | Dataset Integrity & Split Discipline | [2](#sec-2) | Preprocessing Determinism |
| [3](#sec-3) | Augmentation Policy | [4](#sec-4) | Metric Selection by Task |
| [5](#sec-5) | Visual Evidence & Error Analysis | [6](#sec-6) | Reproducibility & Compliance Checklist |

---

<a id="sec-1"></a>

## 🧭 1. DATASET INTEGRITY & SPLIT DISCIPLINE

- **Motivation/Background**: CV results are almost always inflated by leakage (duplicate frames from the same video, same identity in train and test, near-duplicate images, or preprocessing fitted on the full dataset). Once leaked, every later metric is unverifiable.
- **Purpose**: Guarantee that reported metrics come from a clean, documented, and reproducible split.
- **Overview Pipeline**: Inventory raw data → deduplicate → split at the source level → freeze manifest → train → evaluate on the frozen test set.
- **Detailed Plan**: §1 split rules; §2 preprocessing determinism; §3 augmentation; §4 metrics; §5 visual evidence; §6 checklist.
- **References**: `torch`, `torchvision`, `numpy`, `scikit-learn`, `.agents/rules/PYTORCH_FRAMEWORK_RULES.md`.
- **Created**: 2026-12-18T21:00:00+07:00
- **Last Updated**: 2026-12-18T21:00:00+07:00

| # | Rule | Detail |
|---:|---|---|
| 1 | **Split by source, not by file** | Frames of the same video / the same subject / the same capture session must live entirely in one split. Never split frames of one video across train and test. |
| 2 | **Three splits mandatory** | `train` / `val` / `test`. The `test` split is touched only for the final report, never for tuning. |
| 3 | **Deduplicate before splitting** | Detect exact and near-duplicate images (hash + perceptual hash / embedding similarity) and keep them in a single split. |
| 4 | **Frozen manifest** | Every experiment stores its split manifest (list of paths + labels + split) next to the run artifacts. Metrics without a manifest are not reportable. |
| 5 | **Class balance documented** | Report per-class counts for each split; state the imbalance strategy (weighted loss, sampler, focal loss) explicitly. |
| 6 | **Raw data is immutable** | Never modify, resize in place, or relabel files under `data/raw/`; derived data goes to `data/processed/` with a script that produced it. |

[⬆ Back to top](#computer_vision_rules--computer-vision-experiment--data-governance)

---

<a id="sec-2"></a>

## 🧭 2. PREPROCESSING DETERMINISM

| # | Rule | Detail |
|---:|---|---|
| 1 | **One canonical transform** | Resize / crop / normalization constants are defined once in a shared module and reused by train, eval, notebook, and demo. No copy-pasted transform pipelines. |
| 2 | **Fit on train only** | Any statistic learned from data (mean/std, class weights, threshold, PCA) is computed on `train` only and then applied to `val`/`test`. |
| 3 | **Color space explicit** | State BGR vs RGB at every boundary (`cv2` is BGR, `PIL`/`torchvision` is RGB). Conversion bug is a classic silent accuracy killer. |
| 4 | **Geometry is invertible** | If you resize/pad/crop, keep the inverse transform so boxes, masks, and keypoints can be mapped back to original coordinates before reporting. |
| 5 | **No resize leakage in notebooks** | Analysis notebooks must consume the same processed artifacts as the training pipeline, not a re-invented pipeline. |

> [!WARNING]
> Không được normalize bằng thống kê tính trên toàn bộ dataset trước khi split. Đây là leakage phổ biến nhất trong bài tập CV.

[⬆ Back to top](#computer_vision_rules--computer-vision-experiment--data-governance)

---

<a id="sec-3"></a>

## 🧭 3. AUGMENTATION POLICY

| # | Rule | Detail |
|---:|---|---|
| 1 | **Train only** | Random flip / rotate / color jitter / crop apply ONLY on the training split. `val` and `test` use deterministic preprocessing. |
| 2 | **Label-aware** | Geometric augmentation must transform boxes / masks / keypoints consistently with the image. |
| 3 | **Task-sensible** | Do not use horizontal flip for tasks where orientation is semantic (e.g. digit/text recognition, left/right medical labels) unless justified. |
| 4 | **Augmentation is an experiment variable** | Changing the augmentation policy is a separate experiment; record the exact config and do not mix it with architecture changes (single-variable principle). |

[⬆ Back to top](#computer_vision_rules--computer-vision-experiment--data-governance)

---

<a id="sec-4"></a>

## 🧭 4. METRIC SELECTION BY TASK

A single accuracy number is not a CV result. Report the metric family that matches the task:

| Task | Required metrics |
|---|---|
| Image classification (incl. deepfake / real-fake) | Accuracy, macro-F1, per-class precision/recall, confusion matrix, and AUC if scores are available. |
| Binary detection (face / liveness / spoof) | Precision, Recall, F1, ROC-AUC, and EER or the operating threshold with its FAR/FRR. |
| Object detection | mAP@0.5, mAP@0.5:0.95, per-class AP, and inference latency. |
| Segmentation | IoU (per class + mean), Dice, pixel accuracy, and boundary quality notes. |
| Face recognition / embedding | Rank-1 accuracy, ROC / TAR@FAR, and embedding distance distribution. |

| # | Rule | Detail |
|---:|---|---|
| 1 | **Imbalanced data** | Never lead with accuracy; lead with macro-F1 or balanced accuracy and state the class distribution. |
| 2 | **Threshold explicit** | For binary decisions, report the threshold and how it was chosen (on `val` only). |
| 3 | **Latency reported** | For any "real-time" claim, report device, batch size, and ms/image. |
| 4 | **5W1H attached** | Every metric follows `.agents/rules/RESULTS_REPORTING.md` (What/Why/When/Where/Who/How). |

[⬆ Back to top](#computer_vision_rules--computer-vision-experiment--data-governance)

---

<a id="sec-5"></a>

## 🧭 5. VISUAL EVIDENCE & ERROR ANALYSIS

| # | Rule | Detail |
|---:|---|---|
| 1 | **Predictions visualized** | Every reported experiment includes a grid of correct, confident-wrong, and low-confidence samples with true/pred labels. |
| 2 | **Failure taxonomy** | Errors are grouped into named categories (e.g. blur, occlusion, lighting, off-center face) instead of being summarized as "the model is bad". |
| 3 | **Confusion matrix saved** | Store the raw matrix as an artifact, not only a screenshot. |
| 4 | **No cherry-picked demos** | Demo notebooks must load the frozen checkpoint and the frozen test split; no manual sample selection presented as performance. |
| 5 | **Artifacts namespaced** | Plots and predictions go under `experiments/results/<experiment>/` (see `CREATE_FOLDER_STRUCTURE_TEMPLATE.md`), not in the repository root. |

[⬆ Back to top](#computer_vision_rules--computer-vision-experiment--data-governance)

---

<a id="sec-6"></a>

## 🧭 6. REPRODUCIBILITY & COMPLIANCE CHECKLIST

- [ ] Split manifest stored with the run; no source-level leakage.
- [ ] Preprocessing constants come from a single shared module and were fit on `train` only.
- [ ] `set_seed()` called per [.agents/rules/PYTORCH_FRAMEWORK_RULES.md](PYTORCH_FRAMEWORK_RULES.md).
- [ ] Augmentation applied only to `train`.
- [ ] Checkpoint saved with full state per [.agents/rules/LOGGING_CHECKPOINT_RULES.md](LOGGING_CHECKPOINT_RULES.md).
- [ ] Metrics match the task table in §4 and carry 5W1H context per [.agents/rules/RESULTS_REPORTING.md](RESULTS_REPORTING.md).
- [ ] Predictions grid + confusion matrix saved under `experiments/results/<experiment>/`.
- [ ] Notebook first cell follows [.agents/rules/NOTEBOOK_HEADER_CONVENTION.md](NOTEBOOK_HEADER_CONVENTION.md); no training loop in notebooks.
- [ ] Device selected dynamically (`torch.device(...)`), no hardcoded `cuda`.

[⬆ Back to top](#computer_vision_rules--computer-vision-experiment--data-governance)
