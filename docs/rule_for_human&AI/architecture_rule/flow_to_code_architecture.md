# FLOW TO CODE ARCHITECTURE — UAV DATA PIPELINE

> **Traceability map từ luồng nghiệp vụ (business flow) đến điểm code cụ thể (file, class, function).**
>
> Tài liệu này là companion của `architecture_rule.md`. Mục tiêu là để Human và Agent
> truy vết nhanh: một quy tắc nghiệp vụ nằm ở đâu trong code, và một dòng code
> phục vụ quy tắc nghiệp vụ nào.

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `flow_to_code_architecture.md` |
| **Companion** | `architecture_rule.md` |
| **Repository** | `UAV_DATA_PIPELINE` |
| **Status** | Active |
| **Primary Language** | Vietnamese prose; English technical terminology |

---

## 1. MASTER FLOW MAP

```mermaid
flowchart TD
    A["User chạy:<br/>python pipelines/labeling_pipeline.py"] --> B["LabelingPipeline.__init__"]
    B --> B1["_load_configs<br/>source_config.yaml + inference_config.yaml"]
    B1 --> B2["_build_components<br/>DI composition root"]

    B2 --> C1["YOLODetectorAdapter<br/>detector_adapter.py"]
    B2 --> C2["FilesystemDatasetRouter<br/>router.py"]
    B2 --> C3["build_parser x4<br/>parsers/registry.py"]
    B2 --> C4["LocalDatasetStorageService<br/>storage_adapter.py"]
    B2 --> C5["ValidateSampleUseCase<br/>use_cases/validate_sample.py"]
    B2 --> C6["AutoLabelSampleUseCase<br/>use_cases/auto_label_sample.py"]

    C1 --> D["run(max_samples_per_dataset)"]
    C2 --> D
    C4 --> D
    D --> E["Vòng lặp trên từng dataset"]
    E --> F["router.route"]
    F --> G{"have_bbox?"}
    G -->|"true"| H["validate_uc.execute"]
    G -->|"false"| I["autolabel_uc.execute"]
    H --> J["storage.store_validated<br/>hoặc store_mismatched"]
    I --> K["storage.store_auto_labeled<br/>store_rebbox / store_no_detection"]
    J --> E
    K --> E
    E --> L["storage.finalize_all"]
```

---

## 2. FLOW 1 — CONFIGURATION LOADING

**Business rule:** Cấu hình là nguồn tham chiếu duy nhất; phải nạp trước mọi component.

| Step | Code location | Behaviour |
|---|---|---|
| 1.1 | `pipelines/labeling_pipeline.py` -> `LabelingPipeline.__init__` | Nhận đường dẫn config, có default trỏ `PROJECT_ROOT/config/` |
| 1.2 | `LabelingPipeline._load_configs` | Nạp YAML bằng `yaml.safe_load`; raise `FileNotFoundError` nếu thiếu file |
| 1.3 | `config/config_loader.py` -> `ConfigLoader.load` | Helper nạp YAML dùng chung, trả `{}` nếu payload không phải dict |
| 1.4 | `LabelingPipeline._build_components` | Đọc `active_model`, `models.<key>`, `output`, `confidence_thresholds` |
| 1.5 | `config/inference_config.yaml` | Nguồn: model, weights, thresholds, đường dẫn output |
| 1.6 | `config/source_config.yaml` | Nguồn: dataset registry, storage path, parser, `have_bbox` |
| 1.7 | `config/schema/metadata.yaml` | Schema metadata đầu ra và schema annotation theo sequence |
| 1.8 | `utils/logger.py` -> `get_logger` | Logger dùng chung cho các module không phải labeling |

**Config keys consumed by the pipeline**

```text
source_config.yaml
  <dataset_key>.source
  <dataset_key>.dataset
  <dataset_key>.storage_path
  <dataset_key>.bbox.have_bbox
  <dataset_key>.bbox.parser

inference_config.yaml
  active_model
  models.<key>.weights / imgsz / conf_threshold / iou_threshold / device
  models.<key>.source.provider / repo_id / revision / remote_filename / sha256 / size_bytes / license
  execution.batch_size / half_precision / verbose
  output.gold_images_dir / gold_metadata_file / gold_review_file
  output.review_rebbox_file / review_no_detection_file / review_mismatching_file
  output.gold_checkpoint_file / gold_manifest_file
  output.confidence_thresholds.gold / rebbox_min
  output.target_label
  output.annotation.label_name / bbox_format / include_confidence
```

---

## 3. FLOW 2 — DATASET ROUTING

**Business rule:** Ghép ảnh với annotation đúng; `have_bbox=false` thì bỏ qua hoàn toàn kiểm tra nhãn.

| Step | Code location | Behaviour |
|---|---|---|
| 2.1 | `processing/labeling/router.py` -> `FilesystemDatasetRouter.route` | Điểm vào; đọc `storage_path`, `source`, `dataset`, `bbox` |
| 2.2 | `router.resolve_project_path` | Đường dẫn tương đối phải resolve so với `PROJECT_ROOT` |
| 2.3 | `router.py` -> nhánh `have_bbox == False` | Quét đệ quy toàn bộ ảnh; `annotation_path = None` |
| 2.4 | `router.py` -> `_route_sequence_layout` | Dispatch theo `SEQUENCE_PARSER_IDS` từ `parsers/registry.py` |
| 2.5 | `router.py` -> `_route_anti_uav_sequences` | Một `*_gt.txt` cho nhiều frame; `annotation_index` bắt đầu từ 1 |
| 2.6 | `router.py` -> `_route_usc_sequences` | Một `sequence_*.json` cho nhiều frame; `annotation_index = frame_id` |
| 2.7 | `router.py` -> `_read_usc_frame_references` | Đọc `frames[].image_path` (tương đối) và `frames[].frame_id` |
| 2.8 | `router.py` -> `_route_separated_layout` | Trường hợp `Images/` + `Annotations/` tách rời |
| 2.9 | `router.py` -> `_route_same_dir_layout` | Trường hợp ảnh và nhãn chung thư mục |
| 2.10 | `router.py` -> `_is_duplicate_filename` | Loại file chứa `(1)` khỏi quét Anti-UAV |
| 2.11 | `processing/labeling/models/schema/labeling_domain.py` -> `DatasetSample` | Value object mang `have_bbox`, `parser_id`, `annotation_index` |

**Dataset routing decision table**

| Dataset key | `have_bbox` | Parser | Layout nhánh | `annotation_index` nguồn |
|---|---|---|---|---|
| `drone_dataset_kaggle` | true | `voc_xml` | same-dir hoặc separated | None |
| `anti_uav_tracking` | true | `anti_uav_tracking` | sequence | Thứ tự file ảnh (từ 1) |
| `usc_drones_labeled` | true | `usc_json` | sequence | `frames[].frame_id` |
| `usc_drone` | false | null | raw scan | None |
| `mav_vid_dataset` | false | null | raw scan | None |

---

## 4. FLOW 3 — ANNOTATION PARSING

**Business rule:** Mỗi định dạng có một parser riêng; dispatch tập trung tại registry.

| Step | Code location | Behaviour |
|---|---|---|
| 4.1 | `processing/labeling/parsers/registry.py` -> `PARSER_REGISTRY` | Map parser ID -> class |
| 4.2 | `registry.build_parser(parser_id, target_label)` | Khởi tạo parser; raise `KeyError` nếu ID chưa đăng ký |
| 4.3 | `registry.available_parser_ids()` | Danh sách ID hợp lệ |
| 4.4 | `processing/labeling/parsers/voc_parser.py` -> `PascalVOCParser.parse` | Pascal VOC XML, một file cho một ảnh |
| 4.5 | `processing/labeling/parsers/yolo_parser.py` -> `YOLOTxtParser.parse` | YOLO TXT chuẩn hóa, một file cho một ảnh |
| 4.6 | `processing/labeling/parsers/anti_uav_tracking_parser.py` -> `AntiUAVTrackingParser.parse_sequence` | Đọc `*_gt.txt`, trả list theo frame index |
| 4.7 | `anti_uav_tracking_parser.py` -> `parse_frame` | Đọc một dòng, trả None cho sentinel |
| 4.8 | `processing/labeling/parsers/usc_json_parser.py` -> `USCJsonParser` | Đọc `sequence_*.json`, lọc category khác `drone` |

**Coordinate and sentinel contracts**

```text
Anti-UAV-Tracking-V0
  parse_frame        : 4 số nguyên -> x_min, y_min, width, height (pixel, top-left)
  sentinel           : [-100, -100, -100, -100] -> khung rỗng, KHÔNG tạo nhãn background
  annotation_index   : 1-based, khớp với thứ tự dòng trong file gt

USC-DRONES-LABELED
  bbox               : xyxy, quy đổi về BoundingBox (xmin, ymin, xmax, ymax)
  occlusion          : int, giữ nguyên vào Detection.occlusion
  visibility         : str, giữ nguyên vào Detection.visibility
  category filter    : chỉ giữ "drone"; bỏ "non-drone", "non-target"
```

---

## 5. FLOW 4 — DETECTION

**Business rule:** Detector là adapter của `IDetectorService`; device phải tự thích ứng.

| Step | Code location | Behaviour |
|---|---|---|
| 5.1 | `processing/labeling/detector_adapter.py` -> `YOLODetectorAdapter.__init__` | Nạp `YOLO(weights_path)`; chọn device động |
| 5.2 | `detector_adapter.py` -> device resolution | `cuda:0` chỉ dùng khi `torch.cuda.is_available()`, nếu không thì `cpu` |
| 5.3 | `detector_adapter.py` -> `detect` | Trả `(List[Detection], image_width, image_height)` |
| 5.4 | `processing/labeling/detector.py` -> `DroneYOLODetector` | Bản hiện thực chạy được cho CLI inference độc lập |
| 5.5 | `processing/labeling/detector.py` -> device resolution | Cùng quy tắc: `cuda` yêu cầu CUDA khả dụng, `half` chỉ bật ngoài CPU |
| 5.6 | `processing/labeling/detector_adapter.py` -> `extract_image_from_svg` | Chuyển SVG sang PIL image để lưu JPEG ở tầng Gold |
| 5.7 | `processing/labeling/run_inference.py` -> `build_detector` | CLI entry point; đọc `output.annotation` cho label/bbox_format/confidence |

**Detection output contract**

```text
Detection.label      : chỉ "drone" được giữ lại
Detection.bbox       : BoundingBox pixel, top-left origin
Detection.confidence : float, None nếu parse từ ground truth
Detection.occlusion  : Optional[int]
Detection.visibility : Optional[str]
Detection.track_id   : Optional[str]
```

---

## 6. FLOW 5 — CROSS-VALIDATION

**Business rule:** Ground truth và prediction phải khớp hoàn toàn về số lượng và IoU.

| Step | Code location | Behaviour |
|---|---|---|
| 6.1 | `processing/labeling/use_cases/validate_sample.py` -> `ValidateSampleUseCase.execute` | Điểm vào |
| 6.2 | `validate_sample.py` -> `_resolve_parser` | Tra parser theo `sample.parser_id` qua `parser_registry` |
| 6.3 | `validate_sample.py` -> `_parse_ground_truth` | Gọi `parse` cho parser 1-ảnh, `parse_sequence` cho parser sequence |
| 6.4 | `validate_sample.py` -> matching logic | Greedy match theo IoU giữa GT và prediction đã lọc label |
| 6.5 | `labeling_domain.BoundingBox.compute_iou` | Hàm IoU thuần, trả 0.0 khi union <= 0 |
| 6.6 | `labeling_domain.MatchEvaluation` | Kết quả: `is_pass`, `mean_iou`, `gt_count`, `pred_count`, `matched_pairs`, `reason` |

**Pass condition**

```text
is_pass = (matched_pairs_count == gt_count) AND (pred_count == gt_count)
mean_iou = trung bình IoU của các cặp đã khớp
reason   : mô tả lý do fail, ghi vào review mismatching
```

---

## 7. FLOW 6 — AUTO-LABELING AND TIERING

**Business rule:** Phân tầng theo confidence, ngưỡng do config quyết định.

| Step | Code location | Behaviour |
|---|---|---|
| 7.1 | `processing/labeling/use_cases/auto_label_sample.py` -> `AutoLabelSampleUseCase.execute` | Điểm vào |
| 7.2 | `auto_label_sample.py` -> lọc label | Chỉ giữ box có label bằng `target_label` |
| 7.3 | `auto_label_sample.py` -> tiering | So `mean_conf` với `gold_conf_threshold` và `rebbox_conf_min` |
| 7.4 | `labeling_pipeline.py` -> `out_cfg["confidence_thresholds"]` | Nguồn ngưỡng: gold 0.8, rebbox_min 0.6 |

**Tier table**

| Condition | Status | Storage call | Copy ảnh |
|---|---|---|---|
| `max_conf >= 0.8` | `gold` | `store_auto_labeled` | Yes |
| `0.6 <= max_conf < 0.8` | `rebbox` | `store_rebbox` | No |
| `max_conf < 0.6` hoặc 0 box | `no_detection` | `store_no_detection` | No |

`max_conf` là confidence **cao nhất** trong số các box `drone` được phát hiện.

---

## 8. FLOW 7 — STORAGE AND GOLD MATERIALIZATION

**Business rule:** Ảnh GOLD đặt tên theo MD5; review không copy ảnh; không mất dữ liệu cũ.

| Step | Code location | Behaviour |
|---|---|---|
| 8.1 | `processing/labeling/storage_adapter.py` -> `LocalDatasetStorageService.__init__` | Resolve path so với `PROJECT_ROOT`, tạo thư mục |
| 8.2 | `storage_adapter.py` -> `_load_existing_state` | Nạp state cũ từ metadata, 3 review file và checkpoint |
| 8.3 | `storage_adapter.py` -> `is_processed` | Lọc mẫu đã xử lý theo SHA-256 của file gốc |
| 8.4 | `storage_adapter.py` -> `_save_image_by_hash` | Copy vào `{gold_images_dir}/{md5}.jpg`; SVG thì chuyển sang JPEG |
| 8.5 | `storage_adapter.py` -> `build_annotation_records` | Chuẩn hóa Detection thành record, giữ occlusion/visibility/track_id |
| 8.6 | `storage_adapter.py` -> `classify_density` | 0 -> no_object, 1 -> single, 2 -> dual, >=3 -> multi |
| 8.7 | `storage_adapter.py` -> `determine_sample_size` | Ưu tiên large > medium > small theo MS COCO |
| 8.8 | `storage_adapter.py` -> `store_validated` | Ghi record vào metadata Gold |
| 8.9 | `storage_adapter.py` -> `store_auto_labeled` | Ghi record vào metadata Gold, confidence mặc định 0.0 |
| 8.10 | `storage_adapter.py` -> `store_rebbox` | Ghi `suggested_annotations`, KHÔNG copy ảnh |
| 8.11 | `storage_adapter.py` -> `store_mismatched` | Ghi GT + predicted + `mean_iou` + `reason` |
| 8.12 | `storage_adapter.py` -> `store_no_detection` | Ghi reason + `corrected_annotations` rỗng |
| 8.13 | `storage_adapter.py` -> `finalize_all` | Ghi metadata, 3 review file, review tổng hợp, checkpoint, manifest |

**Artifact contract**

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

---

## 9. FLOW 8 — SPLIT, CHECKPOINT, RESUME

**Business rule:** Tái lập được (deterministic) và có thể dừng giữa chừng rồi chạy tiếp.

| Step | Code location | Behaviour |
|---|---|---|
| 9.1 | `pipelines/labeling_pipeline.py` -> `run` | `random.Random(42)` shuffle chỉ số |
| 9.2 | `run` -> split assignment | 90% train, 10% test; `DatasetSample.split` được gán |
| 9.3 | `run` -> checkpoint filter | `storage.is_processed(sample)` bỏ qua mẫu đã xử lý |
| 9.4 | `run` -> `max_samples_per_dataset` | Giới hạn số mẫu xử lý mỗi dataset |
| 9.5 | `storage_adapter.py` -> `_processed_hashes` | Tập SHA-256 đã xử lý, nạp lại từ checkpoint file |

---

## 10. FLOW 9 — MODEL ARTIFACT ACQUISITION

**Business rule:** `inference_config.yaml` là nguồn tham chiếu duy nhất; checksum phải khớp.

| Step | Code location | Behaviour |
|---|---|---|
| 10.1 | `scripts/python/download_weights.py` -> main | Đọc `active_model` và `models.<key>.source` từ config |
| 10.2 | `download_weights.py` -> `build_ssl_context` | Dựng `ssl.SSLContext` từ `certifi.where()` |
| 10.3 | `download_weights.py` -> download | Streaming về file `.part` |
| 10.4 | `download_weights.py` -> verify | Tính SHA-256 streaming; không khớp thì abort, xóa `.part` |
| 10.5 | `download_weights.py` -> atomic replace | `os.replace` sang file đích |
| 10.6 | `download_weights.py` -> env fallback | `SSL_CERT_FILE` / `REQUESTS_CA_BUNDLE` / `CURL_CA_BUNDLE` |
| 10.7 | `requirements.txt` | Khai báo `certifi` để CA bundle luôn tồn tại |

---

## 11. FLOW 10 — VISUALIZATION AND REVIEW

**Business rule:** Tool chỉ đọc, không ghi vào tầng dữ liệu.

| Step | Code location | Behaviour |
|---|---|---|
| 11.1 | `tool/visualize/visualize_annotations.py` | Nạp metadata Gold và render |
| 11.2 | `tool/visualize/template.html` | Bộ lọc theo dataset, hiện đủ 5 dataset |
| 11.3 | `config/visualize_config.yaml` | Đường dẫn và bộ lọc cho tool |
| 11.4 | `processing/labeling/visualizer.py` | Render bounding box cho ảnh đơn |

---

## 12. FLOW 11 — COLLECTION AND MODELING (RESERVED)

**Business rule:** Các workstream này chưa triển khai; không được import chéo sang `processing/`.

| Area | Code location | Status |
|---|---|---|
| Collection scraper | `collection/collector/web_scraper.py` | Implemented, standalone |
| Ecommerce collection | `collection/collector/ecommerce_website/` | Implemented, standalone |
| Browser automation | `collection/collector/utils/browser_automation/` | Implemented, standalone |
| Data chunking | `collection/collector/utils/chunking.py` -> `DataChunking` | Implemented |
| Media processing | `collection/collector/utils/media_processor/` | Placeholder package |
| Splitting | `collection/splitting/` | Placeholder package |
| Preprocessing | `preprocessing/` | Placeholder subpackages |
| Modeling | `modeling/` | Placeholder subpackages |
| Deployment | `deployment/` | Placeholder package |

---

## 13. CROSS-CUTTING CONCERN MAP

| Concern | Owner location | Rule |
|---|---|---|
| Logging | `utils/logger.py` -> `get_logger` | Dùng chung, không phụ thuộc workstream |
| Path resolution | `PROJECT_ROOT` + `resolve_project_path` | Đường dẫn tương đối luôn resolve so với project root |
| Content hashing | `DatasetSample.get_hashes` -> `FileHashes` | MD5 cho tên file, SHA-256 cho checkpoint |
| Determinism | `random.Random(42)` trong `labeling_pipeline.run` | Split tái lập được |
| TLS trust | `scripts/python/download_weights.py` -> `build_ssl_context` | `certifi`, không tắt verify |
| Dependency pinning | `requirements.txt` | `torch` / `torchvision` / `ultralytics` / `opencv-python` / `certifi` |

---

## 14. ISSUE TRACEABILITY

| Issue | Architecture section | Code location |
|---|---|---|
| ISS-09 | Section 5 | `processing/labeling/run_inference.py` |
| ISS-10 | Toàn bộ tài liệu | `architecture_rule.md`, file này |
| ISS-11 | Section 2 | `config/config_loader.py`, `config/README.md` |
| ISS-13 | Section 3, INVARIANT I-07 | `processing/labeling/detector_adapter.py` |
| ISS-14 | Section 5 | `config/config_loader.py` |
| ISS-15 | Section 2.1 | `collection/collector/utils/media_processor/` |
| ISS-16 | Section 5.1 | `config/inference_config.yaml`, `scripts/python/download_weights.py` |

---

## 15. RELATED DOCUMENTS

```text
docs/rule_for_human&AI/architecture_rule/architecture_rule.md
docs/rule_for_human&AI/working_rule_between_human&Agent/working_rule.md
docs/rule_for_human&AI/rule_code/rule_code.md
config/README.md
HOW_TO_USE_LABELING_TOOL.md
```

---

**Signature:** `Main Agent (Cursor) — UAV_DATA_PIPELINE — 2026-11-27`
