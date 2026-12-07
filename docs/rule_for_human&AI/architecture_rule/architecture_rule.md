# ARCHITECTURE RULE — UAV DATA PIPELINE

> **Mandatory architecture contract for the `UAV_DATA_PIPELINE` workstream of the `MEGAXIS_UAV_MONITORING` ecosystem.**
>
> This document is the authoritative source of truth for module boundaries, dependency
> direction, data flow, artifact locations, configuration ownership and execution order.
> Every implementation, refactor, bug fix and file change must conform to it.

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `architecture_rule.md` |
| **Repository** | `UAV_DATA_PIPELINE` |
| **Ecosystem** | `MEGAXIS_UAV_MONITORING` |
| **Status** | Active, mandatory |
| **Scope** | Bronze/Silver/Gold data lake, labeling pipeline, model inference, collection, modeling |
| **Primary Language** | Vietnamese prose; English technical terminology |
| **Decision Authority** | Human / Project Owner |
| **Derived From** | Actual source tree, `working_rule.md` Chapter 11, `rule_code.md` Rule 004 / Rule 005 |

> [!IMPORTANT]
> Agent không được tự suy đoán nội dung tài liệu này. Phải đọc bản hiện tại trên
> project trước khi thay đổi kiến trúc hoặc code có liên quan.
> Nếu phát hiện conflict giữa tài liệu này và bất kỳ nguồn mandatory nào khác:
> **STOP**, ghi rõ conflict, không thay đổi code, yêu cầu người dùng quyết định.

---

## 1. ARCHITECTURE PRINCIPLES

### 1.1 Clean Architecture layering

Mọi workstream trong repository tuân thủ 4 tầng với **dependency direction điểm xuống**:

```text
Domain  <-  Ports  <-  Use Cases  <-  Adapters  <-  Orchestration
```

Tầng trong không được import tầng ngoài. Tầng ngoài được phép phụ thuộc tầng trong.

| Layer | Responsibility | Allowed Dependencies |
|---|---|---|
| Domain | Value objects, business invariants | Standard library only |
| Ports | Abstract interfaces (`ABC`) | Domain |
| Use Cases | Application workflows, orchestration logic | Domain, Ports |
| Adapters | Concrete implementations of ports | Domain, Ports, third-party libraries |
| Orchestration | Composition root, CLI entry points | All layers |

### 1.2 Dependency Injection

Adapters được khởi tạo tại **composition root** và truyền vào Use Cases qua constructor.
Use Case không bao giờ `import` adapter cụ thể.

### 1.3 Configuration ownership

Cấu hình YAML là **nguồn tham chiếu duy nhất** cho đường dẫn artifact, ngưỡng nghiệp vụ và
tham số mô hình. Code chỉ đọc cấu hình, không hardcode giá trị nghiệp vụ.

### 1.4 Immutability of source data

Tầng Bronze và Silver là **bất biến**. Pipeline chỉ đọc từ Bronze/Silver và chỉ ghi vào Gold.

---

## 2. REPOSITORY TOPOLOGY

```mermaid
graph TD
    ROOT["UAV_DATA_PIPELINE"]

    ROOT --> PRE["preprocessing/"]
    ROOT --> COL["collection/"]
    ROOT --> PROC["processing/"]
    ROOT --> PIPE["pipelines/"]
    ROOT --> SCR["scripts/"]
    ROOT --> TOOL["tool/"]
    ROOT --> CFG["config/"]
    ROOT --> UTIL["utils/"]
    ROOT --> SCHEMA["models/schema/"]
    ROOT --> AI["ai-models/"]
    ROOT --> DATA[".data/"]

    SRC["src/"] --> SRCMOD["src/modeling/"]
    SRC --> SRCDEPL["src/deployment/"]
```

### 2.1 Directory responsibilities

| Directory | Responsibility | Boundary Rule |
|---|---|---|
| `config/` | YAML configuration + `config_loader.py` | Owns all runtime paths and thresholds |
| `processing/labeling/` | Labeling domain, ports, use cases, adapters | Core of the pipeline; no cross-workstream imports |
| `processing/{quality,storage,validation}/` | Reserved subpackages | Placeholders, no implementation |
| `collection/` | Data acquisition from external sources | Must not import `processing/` |
| `preprocessing/` | Reserved preprocessing subpackages | Placeholders, no implementation |
| `src/modeling/` | Reserved modeling subpackages | Placeholders, no implementation |
| `pipelines/` | Composition roots / orchestration entry points | Only place allowed to wire Domain -> Ports -> Adapters -> Use Cases |
| `models/schema/` | Shared inference schema dataclasses | Must not import `processing/` |
| `scripts/python/` | Operational scripts (weight download, manifest) | Standalone CLI, no pipeline state mutation |
| `tool/visualize/` | Review/visualization tooling | Read-only over Gold artifacts |
| `utils/` | Cross-cutting helpers (logger) | Must not import any workstream package |
| `src/deployment/` | Reserved deployment package | Placeholder |
| `ai-models/` | Model weight artifacts | Git-ignored, downloaded via script |
| `.data/` | Data lake runtime state | Git-ignored, generated output |

### 2.2 Forbidden dependencies

```text
Domain layer  ->  MUST NOT import any internal package
Domain layer  ->  MUST NOT import torch / ultralytics / numpy / yaml
utils/        ->  MUST NOT import any workstream package
models/       ->  MUST NOT import processing/ or modeling/
collection/   ->  MUST NOT import processing/
preprocessing/->  MUST NOT import processing/
Adapters      ->  MUST NOT import from pipelines/
Use Cases     ->  MUST NOT import concrete adapters
```

---

## 3. DATA LAKE HIERARCHY (MEDALLION)

```mermaid
graph LR
    EXT["External sources<br/>Kaggle / USC / Anti-UAV / mav_vid"]
    BRONZE["BRONZE<br/>.data/storage/bronze/<br/>source datasets, immutable"]
    SILVER["SILVER<br/>.data/storage/silver/<br/>curated + annotated"]
    GOLD["GOLD<br/>.data/storage/gold/<br/>production outputs"]
    META["METADATA<br/>.data/metadata/gold/"]
    CKPT["CHECKPOINT<br/>.data/storage/checkpoint/gold/"]

    EXT --> BRONZE
    BRONZE --> SILVER
    BRONZE --> GOLD
    SILVER --> GOLD
    GOLD --> META
    GOLD --> CKPT
```

### 3.1 Layer contracts

| Layer | Path | Mutability | Rule |
|---|---|---|---|
| Bronze | `.data/storage/bronze/{source}/{dataset}` | Read-only | Never written by pipeline |
| Silver | `.data/storage/silver/{dataset}` | Read-only | Never written by pipeline |
| Gold | `.data/storage/gold/**` | Write | Sole output target of labeling pipeline |
| Metadata | `.data/metadata/gold/` | Write | Aggregated pass records |
| Checkpoint | `.data/storage/checkpoint/gold/` | Write | Processed-hash ledger |

### 3.2 Source dataset registry

| Dataset key | Bronze / Silver path | Parser | `have_bbox` |
|---|---|---|---|
| `drone_dataset_kaggle` | `bronze/kaggle/drone_dataset` | `voc_xml` | true |
| `anti_uav_tracking` | `bronze/other/Anti-UAV-Tracking-V0` | `anti_uav_tracking` | true |
| `usc_drones_labeled` | `silver/USC-DRONES-LABELED` | `usc_json` | true |
| `usc_drone` | `bronze/other/USC-DRONES` | null | false |
| `mav_vid_dataset` | `bronze/other/mav_vid_dataset` | null | false |

Dataset không có ground truth phải giữ `have_bbox: false` và `parser: null`.
Không được sinh dữ liệu giả cho dataset vắng mặt.

---

## 4. LABELING PIPELINE ARCHITECTURE

### 4.1 Layer map

```mermaid
graph TD
    subgraph DOM["Domain Layer — models/schema/labeling_domain.py"]
        D1["BoundingBox"]
        D2["Detection"]
        D3["FileHashes"]
        D4["DatasetSample"]
        D5["MatchPair"]
        D6["MatchEvaluation"]
    end

    subgraph PORTS["Ports — interfaces.py"]
        P1["ILabelParser"]
        P2["IDetectorService"]
        P3["IDatasetRouter"]
        P4["IDatasetStorageService"]
    end

    subgraph UC["Use Cases — use_cases/"]
        U1["ValidateSampleUseCase"]
        U2["AutoLabelSampleUseCase"]
    end

    subgraph ADP["Adapters"]
        A1["PascalVOCParser"]
        A2["YOLOTxtParser"]
        A3["AntiUAVTrackingParser"]
        A4["USCJsonParser"]
        A5["YOLODetectorAdapter"]
        A6["FilesystemDatasetRouter"]
        A7["LocalDatasetStorageService"]
    end

    subgraph REG["Registry — parsers/registry.py"]
        R1["PARSER_REGISTRY"]
    end

    subgraph ORCH["Composition Root — pipelines/labeling_pipeline.py"]
        O1["LabelingPipeline"]
    end

    D1 --> U1
    D2 --> U1
    D4 --> U1
    D6 --> U1
    D1 --> U2
    D2 --> U2
    D4 --> U2
    P1 --> A1
    P1 --> A2
    P1 --> A3
    P1 --> A4
    P2 --> A5
    P3 --> A6
    P4 --> A7
    O1 --> U1
    O1 --> U2
    O1 --> A5
    O1 --> A6
    O1 --> A7
    R1 --> A1
    R1 --> A2
    R1 --> A3
    R1 --> A4
```

### 4.2 Domain layer contract

`processing/labeling/models/schema/labeling_domain.py` chứa **dataclass thuần**, chỉ import
`dataclasses`, `pathlib`, `typing`.

| Type | Purpose | Key Fields |
|---|---|---|
| `BoundingBox` | Pixel bounding box, top-left / bottom-right | `xmin`, `ymin`, `xmax`, `ymax` |
| `Detection` | One detected or parsed object | `label`, `bbox`, `confidence`, `occlusion`, `visibility`, `track_id` |
| `FileHashes` | Content identity of a source file | `md5`, `sha256` |
| `DatasetSample` | Pipeline input unit | `dataset_name`, `image_path`, `annotation_path`, `have_bbox`, `parser_id`, `annotation_index` |
| `MatchPair` | One matched GT/pred box pair | `gt_bbox`, `pred_bbox`, `iou`, `label` |
| `MatchEvaluation` | Cross-validation outcome | `is_pass`, `mean_iou`, `gt_count`, `pred_count`, `matched_pairs` |

Invariants enforced by the domain layer:

```text
BoundingBox.width  >= 0
BoundingBox.height >= 0
BoundingBox.area   = width * height
BoundingBox.scale_category follows MS COCO limits (32^2 small, 96^2 medium)
compute_iou returns 0.0 when union <= 0.0
```

### 4.3 Ports contract

```text
ILabelParser.parse(annotation_path, image_width, image_height) -> List[Detection]
IDetectorService.detect(image_path) -> Tuple[List[Detection], int, int]
IDatasetRouter.route(dataset_name, config) -> List[DatasetSample]
IDatasetStorageService.store_validated / store_mismatched / store_auto_labeled
                           / store_rebbox / store_no_detection / finalize_all
```

### 4.4 Parser registry

`processing/labeling/parsers/registry.py` là **nguồn tra cứu duy nhất** để chọn parser.

| Parser ID | Class | Layout | Annotation unit |
|---|---|---|---|
| `voc_xml` | `PascalVOCParser` | Paired or separated | One file per image |
| `yolo_txt` | `YOLOTxtParser` | Paired or separated | One file per image |
| `anti_uav_tracking` | `AntiUAVTrackingParser` | Sequence | One `*_gt.txt` per sequence |
| `usc_json` | `USCJsonParser` | Sequence | One `sequence_*.json` per sequence |

`SEQUENCE_PARSER_IDS` xác định các parser có chỉ số frame theo sequence.
Router, Use Case và config **không được** nhân bản logic dispatch parser ở nhiều nơi.

### 4.5 Annotation format contracts

```text
Anti-UAV-Tracking-V0
  file        : <sequence>_gt.txt, đặt cạnh frame trong cùng thư mục
  row format  : x_min, y_min, width, height   (pixel, top-left origin)
  row order   : theo thứ tự số thứ tự của frame, bắt đầu từ 1
  sentinel    : [-100, -100, -100, -100] nghĩa là frame không có mục tiêu
  rule        : sentinel KHÔNG được tạo thành nhãn background giả

USC-DRONES-LABELED
  file        : sequence_<id>.json
  frames[]    : { frame_id: int, image_path: str, bbox: {x, y, width, height} }
  bbox format : xyxy
  fields      : occlusion (int), visibility (str)
  rule        : category khác "drone" (non-drone, non-target) phải bị lọc bỏ
```

### 4.6 Router layout cases

```mermaid
flowchart TD
    START["route(dataset_name, config)"] --> H0{"have_bbox?"}
    H0 -->|"false"| RAW["Quét ảnh thô<br/>annotation_path = None"]
    H0 -->|"true"| H1{"parser in SEQUENCE_PARSER_IDS?"}
    H1 -->|"true"| SEQ["_route_sequence_layout"]
    H1 -->|"false"| H2{"Images/ + Annotations/ tồn tại?"}
    H2 -->|"yes"| SEP["_route_separated_layout"]
    H2 -->|"no"| SAME["_route_same_dir_layout"]
    SEQ --> A1["anti_uav_tracking<br/>annotation_index = thứ tự frame"]
    SEQ --> A2["usc_json<br/>annotation_index = frame_id"]
```

Rule bắt buộc: tên file chứa `(1)` được xem là bản sao trùng lặp từ cơ chế copy của
Finder và phải bị loại khỏi quét, vì làm lệch chỉ số frame so với ground truth.

### 4.7 Use case contracts

`ValidateSampleUseCase` — dataset **có** ground truth:

```text
1. Resolve parser theo sample.parser_id qua parser_registry
2. Parse ground truth (dùng sample.annotation_index cho parser theo sequence)
3. Detector.detect(image_path)
4. Greedy matching theo IoU, chỉ giữ box có label == target_label
5. match_all = (matched == gt_count) AND (pred_count == gt_count)
6. Trả về MatchEvaluation(is_pass, mean_iou, counts, matched_pairs)
```

`AutoLabelSampleUseCase` — dataset **không** có ground truth:

```text
1. Detector.detect(image_path)
2. Lọc box có label == target_label
3. max_conf >= gold_conf_threshold (0.8)              -> "gold"
4. rebbox_conf_min <= max_conf < gold_conf (0.6)      -> "rebbox"
5. max_conf < rebbox_conf_min hoặc không có box        -> "no_detection"
```

`max_conf` là confidence **cao nhất** trong số các box `drone` được phát hiện.
Ngưỡng **không** được hardcode trong use case; chúng đến từ `inference_config.yaml`.

### 4.8 Storage contracts

| Method | Writes image | Target file | Content |
|---|---|---|---|
| `store_validated` | Yes | `gold_metadata_file` | Pass record + annotations |
| `store_auto_labeled` | Yes | `gold_metadata_file` | Auto-label record + annotations |
| `store_rebbox` | **No** | `review_rebbox_file` | `suggested_annotations` |
| `store_no_detection` | **No** | `review_no_detection_file` | reason, empty corrections |
| `store_mismatched` | **No** | `review_mismatching_file` | GT + predicted + mean_iou |

Ràng buộc bắt buộc:

```text
Ảnh GOLD được đặt tên theo MD5 của file gốc: {gold_images_dir}/{md5}.jpg
Ảnh SVG phải được chuyển sang JPEG (không copy trực tiếp file .svg)
Review files KHÔNG BAO GIỜ copy ảnh, chỉ giữ original_image_path
Metadata record phải giữ occlusion / visibility / track_id khi parser cung cấp
Checkpoint là tập hash SHA-256 đã xử lý; nạp lại để resume, không ghi đè dữ liệu cũ
```

### 4.9 Artifact locations

```text
.data/storage/gold/images/drone/{md5}.jpg
.data/metadata/gold/drone_metadata.json
.data/storage/gold/review/drone_review.json
.data/storage/gold/review/images/drone/drone_rebbox.json
.data/storage/gold/review/images/drone/drone_no_detection.json
.data/storage/gold/review/images/drone/drone_mismatching.json
.data/storage/checkpoint/gold/processed_hashes.json
.data/storage/gold/manifest/yolo_object_detection.json
```

Tất cả đường dẫn trên lấy từ `config/inference_config.yaml` -> `output`.
`storage_adapter.py` được phép có giá trị default **trùng** với config, nhưng config là
nguồn tham chiếu; lệch nhau là defect.

### 4.10 Execution order

```mermaid
sequenceDiagram
    participant CLI as CLI
    participant PIPE as LabelingPipeline
    participant CFG as ConfigLoader
    participant ADP as Adapters
    participant UC as Use Cases
    participant ST as Storage

    CLI->>PIPE: LabelingPipeline(config paths)
    PIPE->>CFG: nạp source_config.yaml + inference_config.yaml
    PIPE->>ADP: khởi tạo detector, router, parsers, storage
    PIPE->>UC: truyền adapter qua constructor
    loop mỗi dataset trong source_config
        PIPE->>ADP: router.route(dataset, config)
        ADP-->>PIPE: List[DatasetSample]
        PIPE->>PIPE: split train/test 90/10 (seed 42)
        PIPE->>ST: is_processed(sample) — lọc theo SHA-256
        alt have_bbox == true
            PIPE->>UC: validate_uc.execute(sample)
            UC-->>PIPE: MatchEvaluation
            PIPE->>ST: store_validated / store_mismatched
        else have_bbox == false
            PIPE->>UC: autolabel_uc.execute(sample)
            UC-->>PIPE: status tier
            PIPE->>ST: store_auto_labeled / store_rebbox / store_no_detection
        end
    end
    PIPE->>ST: finalize_all()
```

Quy tắc thứ tự bất biến:

```text
1. Load config TRƯỚC khi khởi tạo bất kỳ component nào
2. Route dataset TRƯỚC khi split
3. Split xong TRƯỚC khi lọc checkpoint
4. Lọc checkpoint TRƯỚC khi xử lý từng sample
5. finalize_all() chỉ chạy MỘT LẦN ở cuối phiên
6. finalize_all() ghi file, KHÔNG xóa dữ liệu cũ đã có
```

---

## 5. CONFIGURATION OWNERSHIP

| File | Owns | Consumers |
|---|---|---|
| `config/source_config.yaml` | Dataset registry, storage paths, parser designation, `have_bbox` | Router, LabelingPipeline |
| `config/inference_config.yaml` | Model selection, weights, thresholds, output paths, confidence tiers | LabelingPipeline, `scripts/python/download_weights.py`, `processing/labeling/run_inference.py` |
| `config/schema/metadata.yaml` | Output metadata schema, sequence annotation schemas | Storage adapter, visualization tooling |
| `config/visualize_config.yaml` | Visualization paths and dataset filters | `tool/visualize/` |
| `config/collection/ecommerce_config.yaml` | Collection scraper settings | `collection/` |
| `config/config_loader.py` | Generic YAML loading helper | Any workstream |

### 5.1 Model artifact contract

`inference_config.yaml` là **nguồn tham chiếu duy nhất** cho model artifact.
Mỗi model phải khai báo `source` gồm `provider`, `repo_id`, `revision`, `remote_filename`,
`sha256`, `size_bytes`, `license`.

```text
Yêu cầu bắt buộc:
  revision phải là commit bất biến, không phải branch name
  sha256 phải là checksum của đúng artifact được tải
  download_weights.py phải tải qua .part rồi rename (atomic replace)
  checksum không khớp phải abort, không ghi file đích
  license phải được ghi nhận vì ảnh hưởng quyền sử dụng thương mại
```

### 5.2 TLS/SSL contract

Trên macOS, Python build từ python.org không có CA bundle mặc định.
`requirements.txt` phải khai báo `certifi`, và mọi tác vụ tải qua mạng phải dựng
`ssl.SSLContext` từ `certifi.where()`.

```text
Không bao giờ tắt xác minh chứng thư: không được dùng verify=False
Không bao giờ tắt xác minh hostname
```

---

## 6. EXECUTION ENTRY POINTS

| Entry point | Purpose | Mutates Gold |
|---|---|---|
| `pipelines/labeling_pipeline.py` | Main labeling + validation pipeline | Yes |
| `processing/labeling/run_inference.py` | Standalone single/batch inference | No |
| `scripts/python/download_weights.py` | Fetch and verify model weights | No |
| `scripts/python/generate_manifest.py` | Regenerate dataset manifest | Manifest only |
| `tool/visualize/visualize_annotations.py` | Review annotated samples | No |

---

## 7. NON-NEGOTIABLE INVARIANTS

```text
I-01  Không được ghi vào Bronze hoặc Silver.
I-02  Không được sinh dữ liệu giả cho dataset thiếu.
I-03  Dataset không có ground truth phải giữ have_bbox=false.
I-04  Không được hardcode path, threshold hoặc model name trong code.
I-05  Domain layer không được import package nội bộ hoặc framework.
I-06  Use Case không được import adapter cụ thể.
I-07  Mọi tầng ngoài được import qua interface đã định nghĩa.
I-08  Ảnh Gold chỉ được đặt tên theo MD5 của file gốc.
I-09  Review file không được copy ảnh.
I-10  occlusion / visibility / track_id phải được giữ khi parser cung cấp.
I-11  Sentinel [-100,-100,-100,-100] không được chuyển thành nhãn giả.
I-12  Category khác "drone" phải bị lọc khỏi kết quả parse.
I-13  File trùng lặp "(1)" phải bị loại khỏi quét dataset.
I-14  finalize_all() không được xóa bản ghi đã tồn tại.
I-15  Không được tạo hoặc chạy test tự động nếu Human chưa cho phép.
I-16  Không được thêm comment hoặc icon vào source code.
I-17  Không được commit, push, stash hoặc reset Git khi chưa có Human cho phép.
I-18  Không được phá vỡ xác minh chứng thư TLS.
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

```text
docs/rule_for_human&AI/working_rule_between_human&Agent/working_rule.md
docs/rule_for_human&AI/rule_code/rule_code.md
docs/rule_for_human&AI/architecture_rule/flow_to_code_architecture.md
config/README.md
HOW_TO_USE_LABELING_TOOL.md
```

---

**Signature:** `Main Agent (Cursor) — UAV_DATA_PIPELINE — 2026-11-27`
