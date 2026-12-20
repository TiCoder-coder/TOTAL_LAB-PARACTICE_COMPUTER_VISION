# ARCHITECTURE RULE — COMPUTER VISION LAB & COURSEWORK REPOSITORY

> **Mandatory architecture contract for this repository: a multi-track Computer Vision practice workspace (labs + coursework + presentation) built with Python and PyTorch.**
>
> This document is the authoritative source of truth for track boundaries, layer
> direction, data flow, artifact locations, configuration ownership and execution order.
> Every implementation, refactor, bug fix and file change must conform to it.

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `architecture_rule.md` |
| **Repository** | Computer Vision Lab & Coursework (`TOTAL_LAB&PRACTICE_COMPUTER_VISION`) |
| **Status** | Active, mandatory |
| **Scope** | Multi-track CV workspace: `src/lab/`, `src/coursework/`, `src/presentation/`, shared `libs/`, central `tests/`, `docs/` |
| **Primary Language** | Vietnamese prose; English technical terminology |
| **Decision Authority** | Human / Project Owner |
| **Derived From** | Actual source tree, `.agents/rules/AGENT_AI.md`, `.agents/rules/CREATE_FOLDER_STRUCTURE_TEMPLATE.md`, `.agents/rules/COMPUTER_VISION_RULES.md`, `working_rule.md` Chapter 11, `rule_code.md` Rule 004 / Rule 005 |
| **Created** | 2026-12-18T22:45:00+07:00 |
| **Last Updated** | 2026-12-18T22:45:00+07:00 |

> [!IMPORTANT]
> Agent không được tự suy đoán nội dung tài liệu này. Phải đọc bản hiện tại trên
> project trước khi thay đổi kiến trúc hoặc code có liên quan.
> Nếu phát hiện conflict giữa tài liệu này và bất kỳ nguồn mandatory nào khác:
> **STOP**, ghi rõ conflict, không thay đổi code, yêu cầu người dùng quyết định.

---

## 1. ARCHITECTURE PRINCIPLES

### 1.1 Layered track architecture

Mỗi track (`lab_N`, `coursework`, `presentation`) là một đơn vị tự chứa, tuân theo cùng một
cấu trúc tầng với **dependency direction hướng vào trong**:

```text
src/<module>  <-  commons  <-  notebook (analysis only)
     ^
     |
  config (đọc bởi src, không bị src ghi ngược)
```

- `src/` trong mỗi track chứa code pipeline: dataset, transform, model, train, eval, inference.
- `commons/` chứa tiện ích dùng chung giữa các module trong cùng track.
- `config/` chứa cấu hình; code đọc config, không hardcode giá trị nghiệp vụ.
- `notebook/` chỉ để thử nghiệm, trực quan hoá và phân tích; **không** chứa training loop.
- `__tests__/` trong mỗi thư mục là nơi test của đơn vị đó; `tests/` ở root cho integration/smoke test toàn repo.

### 1.2 Cross-track isolation

Track không được import trực tiếp từ track khác. Nhu cầu dùng chung phải đưa xuống
`libs/shared/` (hoặc `src/lab/commons/` cho phạm vi riêng nhóm lab) và import qua đó.

### 1.3 Configuration ownership

Cấu hình (YAML/JSON trong thư mục `config/` của từng track) là **nguồn tham chiếu duy nhất**
cho đường dẫn artifact, ngưỡng và tham số model. Code chỉ đọc cấu hình, không hardcode giá trị
nghiệp vụ.

### 1.4 Immutability of raw data

Dữ liệu gốc (`data/raw/`, hoặc dataset tải về) là **bất biến**. Mọi biến đổi phải là script
sinh ra dữ liệu mới trong thư mục processed, giữ nguyên bản gốc.

---

## 2. REPOSITORY TOPOLOGY

```mermaid
graph TD
    ROOT["TOTAL_LAB&PRACTICE_COMPUTER_VISION"]

    ROOT --> AG[".agents/  immutable rules + templates"]
    ROOT --> TOOLS[".claude/ .codex/ .cursor/ .gemini/  tool-specific config"]
    ROOT --> DOCS["docs/  evolving project documentation"]
    ROOT --> SRC["src/  implementation tracks"]
    ROOT --> LIBS["libs/  shared libraries"]
    ROOT --> TESTS["tests/  central integration & smoke tests"]

    SRC --> LAB["lab/"]
    SRC --> CW["coursework/"]
    SRC --> PRE["presentation/"]
    SRC --> TSRC["tests/"]

    LAB --> LABCOM["commons/  shared across labs"]
    LAB --> L1["lab_1/   config · notebook · src"]
    LAB --> L2["lab_2/   config · notebook · src"]
    LAB --> L3["lab_3/   config · notebook · src"]
    LAB --> L4["lab_4/   config · notebook · src"]

    CW --> CWCOM["commons/"]
    CW --> CWNOTE["notebook/"]
    CW --> CWSRC["src/coursework_cv/  domain · application · infrastructure · presentation"]

    PRE --> PRECOM["commons/"]

    LIBS --> SHARED["shared/"]
```

### 2.1 Directory responsibilities

| Directory | Responsibility | Boundary Rule |
|---|---|---|
| `.agents/` | Immutable constitution: rules + templates | Không chứa tài liệu động hay output dự án |
| `docs/` | Tài liệu dự án đang tiến hoá: plan, description, bugs, report, rule_for_human&AI | Không chứa code |
| `src/lab/lab_N/` | Track thực hành số N: `config/`, `notebook/`, `src/`, `__tests__/` | Tự chứa; không import chéo track khác |
| `src/lab/commons/` | Tiện ích dùng chung giữa các lab | Không import `lab_N` cụ thể |
| `src/coursework/` | Bài coursework: anti-deep-fake, make-fake-data, notebook | Tự chứa |
| `src/presentation/` | Tài liệu trình bày và code minh hoạ | Không import lab cụ thể |
| `src/tests/` | Test dùng chung cấp `src` | Không chứa logic nghiệp vụ |
| `libs/shared/` | Thư viện tái sử dụng độc lập nghiệp vụ | Không phụ thuộc vào track cụ thể |
| `tests/` | Integration & smoke test toàn repo | Chỉ import public API của `src` / `libs` |

### 2.2 Forbidden dependencies

```text
lab_N            ->  MUST NOT import lab_M (M != N)
coursework       ->  MUST NOT import lab/
presentation     ->  MUST NOT import lab_N hoặc coursework
libs/shared      ->  MUST NOT import src/
notebook         ->  MUST NOT chứa training loop hoặc mutate data/raw
src/             ->  MUST NOT import notebook/
__tests__        ->  MUST NOT được import bởi production code
```

---

## 3. TRACK STRUCTURE (LAB / COURSEWORK / PRESENTATION)

Mỗi track (ví dụ `src/lab/lab_1/`) có cấu trúc chuẩn:

```text
src/lab/lab_N/
├── README.md              # Mục đích track
├── config/                # Cấu hình (YAML/JSON) + __tests__/
├── notebook/              # Jupyter notebook (analysis/demo) + __tests__/
├── src/                   # Code pipeline (Python package) + __tests__/
└── __tests__/             # Test cấp track
```

### 3.1 Layer contracts

| Layer | Path | Rule |
|---|---|---|
| Config | `lab_N/config/` | Read-only từ code; là nguồn tham số duy nhất |
| Notebook | `lab_N/notebook/` | Analysis only; header theo NOTEBOOK_HEADER_CONVENTION |
| Source | `lab_N/src/` | Code pipeline; phải import được khi chạy từ repo root |
| Tests | `lab_N/__tests__/`, `lab_N/*/__tests__/` | pytest; không copy dữ liệu lớn vào repo |

### 3.2 Coursework structure

`src/coursework/` là bài tập lớn Computer Vision (hiểu ngữ cảnh giao thông) và hiện đã có
implementation riêng theo kiến trúc Clean Architecture + Medallion:

| Nhánh | Mục đích |
|---|---|
| `src/coursework/src/coursework_cv/` | Package Python của coursework (domain / application / infrastructure / presentation) |
| `src/coursework/data/` | Dữ liệu Medallion (bronze / silver / gold) — không commit vào Git |
| `src/coursework/notebook/` | Notebook trình bày của coursework |

Subproject `coursework` được thiết kế độc lập với các lab; mọi thay đổi của nó nằm trong
`src/coursework/`.

---

## 4. COMPUTER VISION PIPELINE ARCHITECTURE

### 4.1 Canonical pipeline

Mọi experiment CV trong repo tuân theo pipeline chuẩn:

```mermaid
graph LR
    A["Raw data<br/>immutable"] --> B["Split<br/>manifest frozen"]
    B --> C["Preprocess<br/>fit on train"]
    C --> D["Augment<br/>train only"]
    D --> E["Model<br/>PyTorch"]
    E --> F["Train<br/>script + checkpoint"]
    F --> G["Evaluate<br/>task-matched metrics"]
    G --> H["Visual evidence<br/>predictions + confusion"]
    H --> I["Report<br/>5W1H"]
```

### 4.2 Stage contracts

| Stage | Contract | Governing rule |
|---|---|---|
| Split | Theo nguồn (video/subject/session); không leakage; manifest lưu cùng run | `.agents/rules/COMPUTER_VISION_RULES.md` §1 |
| Preprocess | Một transform canonical; statistic fit trên `train`; RGB/BGR rõ ràng | `COMPUTER_VISION_RULES.md` §2 |
| Augment | Chỉ `train`; label-aware; là biến số experiment riêng | `COMPUTER_VISION_RULES.md` §3 |
| Model | `torch.nn.Module`; device động; seed cố định | `.agents/rules/PYTORCH_FRAMEWORK_RULES.md` |
| Train | Script trong `src/`, checkpoint đủ state | `.agents/rules/LOGGING_CHECKPOINT_RULES.md` |
| Evaluate | Metric theo task; threshold từ `val` | `COMPUTER_VISION_RULES.md` §4 |
| Visual evidence | Prediction grid + confusion matrix + failure taxonomy | `COMPUTER_VISION_RULES.md` §5 |
| Report | Metric kèm What/Why/When/Where/Who/How | `.agents/rules/RESULTS_REPORTING.md` |

### 4.3 Artifact locations

```text
experiments/runs/<YYYYMMDD_HHMMSS>_<run_name>/   # run state, checkpoints, logs
experiments/results/<experiment>/                # consolidated metrics, plots, predictions
data/raw/                                       # immutable input
data/processed/                                 # derived data + script sinh ra
```

Mỗi run giữ tối thiểu: split manifest, config đã dùng, checkpoint `_best` / `_last`, log, và
báo cáo metric. Không ghi artifact vào root repo.

### 4.4 Execution order

```mermaid
sequenceDiagram
    participant CLI as Script
    participant CFG as Config
    participant DATA as Data
    participant MDL as Model
    participant ST as Storage

    CLI->>CFG: nạp config
    CLI->>DATA: split + preprocess (train-only fit)
    CLI->>MDL: build + set_seed
    loop epoch
        MDL->>MDL: train step
        MDL->>ST: checkpoint (full state)
    end
    MDL->>ST: evaluate -> metrics + plots
```

Quy tắc thứ tự bất biến:

```text
1. Load config TRƯỚC khi khởi tạo component
2. Split TRƯỚC khi fit bất kỳ statistic nào
3. set_seed TRƯỚC khi build dataloader / model
4. Evaluate trên test set SAU khi đã chốt checkpoint
```

---

## 5. CONFIGURATION OWNERSHIP

| File | Owns | Consumers |
|---|---|---|
| `src/lab/lab_N/config/*.yaml` | Tham số lab N: paths, hyperparameters, thresholds | `lab_N/src/`, `lab_N/notebook/` |
| `src/coursework/src/**/config*` | Tham số coursework | Coursework modules |
| `.agents/rules/*` | Rule bắt buộc cho agent | Mọi agent |
| `.cursor/`, `.gemini/`, `.claude/`, `.codex/` | Cấu hình riêng từng tool | Tool tương ứng |

### 5.1 Model artifact contract

Checkpoint và weight tải về phải được ghi rõ nguồn (URL/repo, revision bất biến, checksum
nếu có) và không commit vào git. Load phải dùng `weights_only=True`.

### 5.2 Secrets contract

Không hardcode API key, token hay credential trong code, notebook hay config được commit.
Dùng `.env` (đã gitignore) như `.env` / `.env.example` đang có ở root.

---

## 6. EXECUTION ENTRY POINTS

| Entry point | Purpose | Mutates data |
|---|---|---|
| `src/lab/lab_N/src/*.py` | Pipeline / training / eval của lab N | Theo run |
| `src/coursework/src/**` | Pipeline coursework | Theo run |
| `src/lab/lab_N/notebook/*.ipynb` | Analysis / demo | Không được ghi `data/raw` |
| `pytest tests/ -q` | Integration & smoke test | Không |
| `pytest <path>/__tests__ -q` | Unit test của đơn vị | Không |

---

## 7. NON-NEGOTIABLE INVARIANTS

```text
I-01  Không được ghi vào data/raw.
I-02  Không được split ảnh cùng nguồn (video/subject) sang nhiều tập.
I-03  Không được fit thống kê preprocessing trên val/test.
I-04  Không được hardcode path, threshold hoặc model name trong code.
I-05  Không được import chéo giữa các track.
I-06  Notebook không được chứa training loop.
I-07  Mọi torch.load phải dùng weights_only=True.
I-08  Không được hardcode cuda / cuda:0; device phải động.
I-09  Không được báo metric khi thiếu split, checkpoint và tiền xử lý rõ ràng.
I-10  Không được commit checkpoint, dataset lớn hoặc secret.
I-11  Mọi augmentation chỉ áp dụng trên train.
I-12  Không được tạo hoặc chạy test tự động nếu Human chưa cho phép.
I-13  Không được commit, push, stash hoặc reset Git khi chưa có Human cho phép.
```

---

## 8. CHANGE PROTOCOL

Mọi thay đổi kiến trúc phải đi theo thứ tự:

```text
1. Đọc tài liệu này và toàn bộ file liên quan
2. Phân tích bằng chứng, xác định root cause
3. Viết issue report
4. Viết fix plan, nêu impact và risk
5. Chờ Human approve
6. Thực thi tuần tự, verify sau từng bước
7. Regression check: current phase, upstream, downstream
8. Viết execution report
```

Mọi thay đổi kiến trúc phải cập nhật tài liệu này ở cùng commit.

---

## 9. RELATED DOCUMENTS

- [working_rule.md](../working_rule_between_human&Agent/working_rule.md)
- [rule_code.md](../rule_code/rule_code.md)
- [flow_to_code_architecture.md](flow_to_code_architecture.md)
- [.agents/rules/AGENT_AI.md](../../../.agents/rules/AGENT_AI.md)
- [.agents/rules/CREATE_FOLDER_STRUCTURE_TEMPLATE.md](../../../.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md)
- [.agents/rules/COMPUTER_VISION_RULES.md](../../../.agents/rules/COMPUTER_VISION_RULES.md)
