# FLOW TO CODE ARCHITECTURE — COMPUTER VISION LAB & COURSEWORK REPOSITORY

> **Traceability map từ luồng nghiệp vụ (learning / experiment flow) đến điểm code cụ thể (track, thư mục, module).**
>
> Tài liệu này là companion của `architecture_rule.md`. Mục tiêu là để Human và Agent
> truy vết nhanh: một quy tắc nằm ở đâu trong cấu trúc repo, và một thư mục/code
> phục vụ quy tắc nào.

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `flow_to_code_architecture.md` |
| **Companion** | `architecture_rule.md` |
| **Repository** | Computer Vision Lab & Coursework |
| **Status** | Active |
| **Primary Language** | Vietnamese prose; English technical terminology |
| **Created** | 2026-12-18T22:45:00+07:00 |
| **Last Updated** | 2026-12-18T22:45:00+07:00 |

---

## 1. MASTER FLOW MAP

```mermaid
flowchart TD
    A["Human chọn track / lab"] --> B["Đọc .agents/rules + docs/rule_for_human&AI"]
    B --> C["Xác định phạm vi: lab_N / coursework / presentation"]
    C --> D["Viết plan trong docs/plan/"]
    D --> E{"Human approve?"}
    E -->|"không"| D
    E -->|"có"| F["Implement trong src/<track>/src"]
    F --> G["Notebook phân tích: src/<track>/notebook"]
    G --> H["Viết test trong __tests__"]
    H --> I["Chạy pytest + verify metric"]
    I --> J["Báo cáo docs/report + cập nhật docs/description"]
```

---

## 2. FLOW 1 — TRACK SELECTION

**Business rule:** Mỗi task thuộc đúng một track; không trộn logic giữa các track.

| Step | Code location | Behaviour |
|---|---|---|
| 1.1 | `src/lab/lab_N/README.md` | Mô tả mục đích lab N |
| 1.2 | `src/coursework/README.md` | Mô tả coursework |
| 1.3 | `src/presentation/README.md` | Mô tả phần trình bày |
| 1.4 | `src/lab/commons/` | Tiện ích dùng chung giữa các lab |
| 1.5 | `libs/shared/` | Thư viện tái sử dụng độc lập nghiệp vụ |

---

## 3. FLOW 2 — CONFIGURATION LOADING

**Business rule:** Cấu hình là nguồn tham chiếu duy nhất; phải nạp trước mọi component.

| Step | Code location | Behaviour |
|---|---|---|
| 2.1 | `src/lab/lab_N/config/` | Nguồn: paths, hyperparameters, thresholds của lab N |
| 2.2 | `src/lab/lab_N/src/` | Code đọc config; không hardcode giá trị nghiệp vụ |
| 2.3 | `.env` / `.env.example` | Secret (gitignored) và mẫu biến môi trường |

---

## 4. FLOW 3 — DATA PREPARATION

**Business rule:** Raw data bất biến; split theo nguồn; preprocessing fit trên train.

| Step | Code location | Behaviour |
|---|---|---|
| 3.1 | `data/raw/` | Input bất biến, không ghi |
| 3.2 | `src/<track>/src/` (data module) | Đọc, split theo nguồn, lưu manifest |
| 3.3 | `data/processed/` | Output dẫn xuất + script sinh ra nó |
| 3.4 | `.agents/rules/COMPUTER_VISION_RULES.md` §1–§2 | Governing rule cho split và preprocessing |

---

## 5. FLOW 4 — MODEL, TRAINING & CHECKPOINT

**Business rule:** Training là script; checkpoint đủ state; seed cố định.

| Step | Code location | Behaviour |
|---|---|---|
| 4.1 | `src/<track>/src/` (model/train module) | Định nghĩa `nn.Module` và training loop |
| 4.2 | `.agents/rules/PYTORCH_FRAMEWORK_RULES.md` | Device động, `set_seed()`, `weights_only=True` |
| 4.3 | `.agents/rules/LOGGING_CHECKPOINT_RULES.md` | Lưu checkpoint đủ state |
| 4.4 | `experiments/runs/<ts>_<run>/` | Run state: checkpoint, log, config |

---

## 6. FLOW 5 — EVALUATION & VISUAL EVIDENCE

**Business rule:** Metric phải khớp task và kèm bằng chứng trực quan.

| Step | Code location | Behaviour |
|---|---|---|
| 5.1 | `src/<track>/src/` (eval module) | Tính metric trên test split |
| 5.2 | `experiments/results/<experiment>/` | Lưu confusion matrix, prediction grid, metric |
| 5.3 | `.agents/rules/RESULTS_REPORTING.md` | Metric kèm 5W1H |
| 5.4 | `.agents/rules/COMPUTER_VISION_RULES.md` §4–§5 | Metric theo task và error analysis |

---

## 7. FLOW 6 — NOTEBOOK ANALYSIS

**Business rule:** Notebook chỉ để phân tích / demo; không train, không ghi raw.

| Step | Code location | Behaviour |
|---|---|---|
| 6.1 | `src/lab/lab_N/notebook/` | Notebook phân tích của lab N |
| 6.2 | `src/coursework/notebook/` | Notebook phân tích coursework |
| 6.3 | `.agents/rules/NOTEBOOK_HEADER_CONVENTION.md` | Header cell đầu tiên bắt buộc |
| 6.4 | `.agents/rules/AGENT_AI.md` §4 | Cấm training loop trong notebook |

---

## 8. FLOW 7 — TESTS

**Business rule:** Test độc lập; unit test cạnh đơn vị; integration ở `tests/`.

| Step | Code location | Behaviour |
|---|---|---|
| 7.1 | `src/<track>/<module>/__tests__/` | Unit test của module đó |
| 7.2 | `src/<track>/__tests__/` | Test cấp track |
| 7.3 | `tests/` | Integration & smoke test toàn repo |
| 7.4 | `libs/shared/__tests__/` | Test của shared library |

---

## 9. FLOW 8 — DOCUMENTATION & REPORTING

| Step | Code location | Behaviour |
|---|---|---|
| 8.1 | `docs/plan/` | Plan overview / detail trước khi làm |
| 8.2 | `docs/description/` | Mô tả kiến trúc, hướng dẫn |
| 8.3 | `docs/bugs/` | Bug report |
| 8.4 | `docs/report/` | Báo cáo kết quả, audit |
| 8.5 | `.agents/rules/MD_CONVENTION.md` | Chuẩn markdown cho mọi file `.md` |

---

## 10. CROSS-CUTTING CONCERN MAP

| Concern | Owner location | Rule |
|---|---|---|
| Rule bắt buộc | `.agents/rules/` | Immutable constitution |
| Template tài liệu | `.agents/templates/` | Skeleton tái sử dụng |
| Tool config | `.cursor/`, `.gemini/`, `.claude/`, `.codex/` | Riêng từng tool |
| Project docs | `docs/` | Evolving memory |
| Shared code | `libs/shared/` | Không phụ thuộc track |
| Secrets | `.env` | Gitignored |
| Determinism | `set_seed()` + split manifest | Tái lập được |

---

## 11. RELATED DOCUMENTS

- [architecture_rule.md](architecture_rule.md)
- [working_rule.md](../working_rule_between_human&Agent/working_rule.md)
- [rule_code.md](../rule_code/rule_code.md)
- [.agents/rules/COMPUTER_VISION_RULES.md](../../../.agents/rules/COMPUTER_VISION_RULES.md)
