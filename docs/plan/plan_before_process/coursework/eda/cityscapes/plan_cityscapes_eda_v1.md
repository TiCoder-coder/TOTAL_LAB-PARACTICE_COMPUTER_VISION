# Cityscapes — Plan EDA V1

- **Motivation/Background**: Viên triển khai Cityscapes trước, KITTI sau; cần chốt scope train và output có thể kiểm chứng.
- **Purpose**: Lưu plan EDA Cityscapes đã được duyệt và bằng chứng hoàn tất implementation.
- **Overview Pipeline**: Audit → quyết định phạm vi → duyệt plan → implement → notebook → contract/smoke → chạy EDA → kiểm tra integrity và report → log.
- **Detailed Plan**: Mục tiêu; input; kiến trúc; file tác động; bước xử lý; outputs; tests; acceptance; rủi ro; approval.
- **References**: [Audit](audit_cityscapes_20261221.md), [phase detail §5.2](../../../../plan_detail/coursework/plan_detail.html), [coursework README](../../../../../../src/coursework/README.md), [quy tắc](../../../../../rule_for_human&AI/rule_code/rule_code.md).
- **Created**: 2026-12-21T16:56:46+07:00
- **Last Updated**: 2026-12-21T17:41:21+07:00

---

[STATUS: COMPLETED] `IMPLEMENTED_EXECUTED_VERIFIED`

Approval: owner xác nhận “duyệt plan, bắt đầu triển khai” ngày 2026-12-21. Approval ID trong run metadata: `cityscapes-plan-v1-vien`.

## 1. Mục tiêu và baseline

Phase `CW-EDA-CITYSCAPES-V1`, implementation EDA tương ứng WP03 trong source hiện tại và §5.2 của phase detail. Upstream: dữ liệu Bronze, config hợp lệ, mapping Cityscapes chính thức. Downstream: report để owner xem xét trước preprocessing; không tự thay đổi split, class weights hoặc model.

Baseline trước implementation: audit xác nhận 2.975 cặp raw train ở 18 thành phố, một ảnh trùng có tên không chuẩn; environment sẵn sàng, source và notebook còn placeholder. Các mục 2–8 lưu thiết kế đã duyệt. Implementation, EDA thực tế và hai notebook đã hoàn tất; bằng chứng nghiệm thu ở mục 9.

## 2. Phạm vi owner đã xác nhận

Input gốc là [leftImg8bit/train](../../../../../../src/coursework/data/bronze/cityscapes/raw/leftImg8bit/train/) và [gtFine/train](../../../../../../src/coursework/data/bronze/cityscapes/raw/gtFine/train/).

Owner xác nhận ngày 2026-12-21: làm theo phân công Drive, EDA hai thư mục trên. Phạm vi là toàn bộ 2.975 cặp hợp lệ, gồm 2.976 ảnh phát hiện và một ảnh sao chép bị loại khỏi thống kê. Không lọc xuống 2.082 mẫu theo giao với coursework train; không dùng manifest coursework để chọn input.

Contract EDA dùng `scope=official_train`, xác định membership bằng đường dẫn đã resolve bên trong đúng hai root train. Metadata ghi rõ `official_split=train`; assignment coursework được bảo toàn nếu có, không đổi nhãn thành train để qua guard. Use case EDA này cần hỗ trợ scope official train tường minh, riêng với guard `coursework_train` hiện hữu; các luồng huấn luyện/tuning giữ policy hiện tại.

Report ghi rõ có 893 mẫu trong scope official train trùng assignment coursework test. Các mẫu này được owner cho phép đưa vào EDA mô tả theo phân công; kết quả này không được tự động dùng để fit normalization, class weights hoặc tuning trên coursework train. Holdout hiện hữu đã được quan sát qua EDA phải được ghi nhận trong lineage, không tiếp tục tuyên bố hoàn toàn chưa được xem. Việc đánh giá/training sau này nằm ở phase riêng.

## 3. Contract input, thống kê và output

Ghép theo sample ID với suffix chuẩn; so cả thành phố và official split, phát hiện ID trùng trước khi chuyển thành dictionary. Ảnh phải RGB uint8, shape `(1024, 2048, 3)`; labelIds là ảnh một kênh uint8, shape `(1024, 2048)`. Kích thước bất thường được ghi lỗi và ngăn run chính thức báo SUCCESS.

LabelIds gốc không đồng nghĩa trainIds. Dùng bảng mapping 19 class chính thức, có nguồn/revision/checksum được xác minh khi implement; ignore=255 trong biểu diễn phân tích. Unknown raw ID được ghi riêng, không âm thầm gộp vào void. Mapping chỉ diễn ra trong bộ nhớ để thống kê; Bronze giữ nguyên.

| Yêu cầu phase detail | Kết quả đề xuất |
|---|---|
| Size distribution | `image_resolution.csv` và biểu đồ kích thước |
| Pixel prevalence | `class_pixel_distribution.csv`: pixel count, tỷ lệ trên toàn bộ pixel, tỷ lệ trên valid pixel; ignore tách riêng |
| Image occurrence | `class_occurrence.csv`: số ảnh chứa class và mẫu số số ảnh hợp lệ |
| Coverage/ignore | `semantic_coverage.csv`: valid, ignored, unknown theo ảnh; label all-ignore là cảnh báo chất lượng riêng |
| Geographic distribution | `city_distribution.csv`: số ảnh theo thành phố, sequence; ghi rõ scope được duyệt |
| Visualization | `semantic_examples.html`: RGB, mask palette, overlay, ignore; sample ID cố định theo thứ tự sorted, seed 42 khi cần |
| Integrity/lineage | `inventory.csv`, `exclusions.csv`, `integrity_report.json`, `summary.json`, `report.html`, config snapshot và input checksum snapshot |

Mean/std RGB dùng tổng và bình phương tổng float64 theo pixel, xử lý streaming một cặp tại một thời điểm. Không resize trước khi đếm pixel. Figure có thể thu nhỏ để hiển thị, mask dùng nearest-neighbor. Biểu đồ class ghi số lượng và mẫu số; đủ 19 class kể cả class có count 0. Không báo mIoU/Dice/accuracy vì EDA không có dự đoán model.

Outputs thuộc [artifacts/data_reports/cityscapes](../../../../../../src/coursework/artifacts/data_reports/cityscapes/), trong thư mục run EDA riêng có ngày chạy. Contract trên đã được thực thi ở run liên kết trong mục 9.

### 3.1. Hai notebook theo yêu cầu owner

Cityscapes là một dataset có ảnh đầu vào và annotation tương ứng. Owner yêu cầu trình bày thành hai notebook trong [thư mục notebook Cityscapes](../../../../../../src/coursework/notebook/eda/cityscapes/); các tên dưới đây là file dự kiến tạo sau duyệt plan:

| Notebook dự kiến | Input chính | Nội dung |
|---|---|---|
| `eda_cityscapes_leftimg8bit_train.ipynb` | leftImg8bit/train | Inventory ảnh, kích thước, channels/dtype, phân bố thành phố/sequence, thống kê RGB/độ sáng, ảnh mẫu, duplicate và ảnh thiếu nhãn. |
| `eda_cityscapes_gtfine_train.ipynb` | gtFine/train | Inventory các loại annotation; labelIds và mapping 19 class, pixel prevalence, class occurrence, ignore/coverage, pairing và visualization mask/overlay. |

Hai notebook dùng cùng snapshot inventory, sample ID và run reference, cùng giữ 2.975 cặp hợp lệ. Notebook gtFine được đọc ảnh tương ứng từ leftImg8bit/train để kiểm tra kích thước và hiển thị overlay; đó là kiểm tra mối liên hệ ảnh–nhãn. Mỗi notebook chạy độc lập từ kernel sạch qua facade, không phụ thuộc biến của notebook kia. Logic tính toán dùng chung trong module Python.

Artifacts tổ chức trong cùng run: phần `leftimg8bit/`, phần `gtfine/` và inventory/integrity chung. Mỗi notebook trình bày report tương ứng; report chung liên kết hai phần và đối chiếu số mẫu. Notebook scaffold tổng hợp hiện tại sẽ được thay bằng hai notebook này ở bước implementation; cập nhật các link README và test tham chiếu scaffold để chỉ còn hai notebook EDA Cityscapes.

## 4. File và kiến trúc dự kiến tác động

| Nơi hiện hữu | Thay đổi đề xuất sau approval |
|---|---|
| [infrastructure/eda/cityscapes](../../../../../../src/coursework/src/coursework_cv/infrastructure/eda/cityscapes/) | Module inventory/pairing, mapping, image statistics, label statistics, figures, report writer và adapter điều phối; mỗi file một trách nhiệm. |
| [application/data_pipeline.py](../../../../../../src/coursework/src/coursework_cv/application/data_pipeline.py) và [ports.py](../../../../../../src/coursework/src/coursework_cv/application/ports.py) | Contract EDA typed và orchestration qua port, không import adapter. |
| [bootstrap.py](../../../../../../src/coursework/src/coursework_cv/bootstrap.py) | Inject EDA adapter tại composition root. |
| [presentation](../../../../../../src/coursework/src/coursework_cv/presentation/) | Nối facade notebook và CLI EDA với preview/execute có approval theo cơ chế hiện hữu. |
| [src/config](../../../../../../src/coursework/src/config/) | Đề xuất file config EDA mới, nạp riêng và validate để không làm đổi danh sách config bắt buộc của các phase khác. |
| [Notebook ảnh](../../../../../../src/coursework/notebook/eda/cityscapes/eda_cityscapes_leftimg8bit_train.ipynb) và [notebook nhãn](../../../../../../src/coursework/notebook/eda/cityscapes/eda_cityscapes_gtfine_train.ipynb) | Thay scaffold bằng hai notebook theo §3.1; mỗi notebook có header, scope, facade và kết luận riêng, chạy bằng kernel sạch. |
| [README notebook](../../../../../../src/coursework/notebook/eda/cityscapes/README.md), [EDA adapter](../../../../../../src/coursework/src/coursework_cv/infrastructure/eda/cityscapes/README.md), [coursework README](../../../../../../src/coursework/README.md) | Hướng dẫn đúng scope được duyệt, lệnh và trạng thái thực thi. |
| [Tests package](../../../../../../src/coursework/src/__tests__/) và [tests notebook](../../../../../../src/coursework/notebook/eda/cityscapes/__tests__/) | Contract/smoke có fixture nhỏ độc lập dữ liệu thật; integration kiểm tra scope/guard. |
| [Agent logs](../../../../../save_log_agents/coursework/) | Ghi lệnh chạy, lỗi, kết quả, input/output refs và trạng thái owner review. |

Đọc lại facade, CLI parser, domain contracts, storage và các test architecture liên quan trước khi thay đổi từng boundary. Đề xuất bổ sung contract kiểm tra đường dẫn cho EDA `official_train` trong use case/protection, đồng thời test scope không ảnh hưởng guard coursework train hiện hữu. Raw, manifest đóng băng, KITTI và model/training code nằm ngoài phạm vi sửa.

## 5. Thứ tự triển khai sau duyệt

1. Ghi scope `official_train` owner đã chọn, snapshot config và hash input; xác nhận đủ 2.975 cặp theo audit.
2. Implement inventory chỉ đi vào hai thư mục raw train; kiểm tra containment, symlink escape và official split trước decode. Giữ duplicate Hamburg trên đĩa, đưa vào exclusion.
3. Implement streaming statistics và mapping; báo rõ file lỗi, unknown ID, label all-ignore và duplicate nội dung.
4. Tạo bảng/figure/HTML qua adapter, nối use case và facade; dry-run không tạo file.
5. Viết hai notebook ảnh và annotation theo §3.1; thay scaffold tổng hợp, cập nhật references và giới hạn output hiển thị.
6. Viết và chạy contract, smoke, architecture/regression liên quan.
7. Chạy EDA trên scope đã duyệt, sau đó execute từng notebook bằng kernel sạch độc lập và kiểm tra artifacts của hai phần.
8. So sánh input hash trước/sau; ghi log và báo bằng chứng. KITTI triển khai ở plan riêng khi đủ dữ liệu.

Pseudocode:

```text
validate config, approved scope, input roots and output containment
discover only raw train images and labels; reject ambiguous sample IDs
reconcile pairs and record exclusions, including the noncanonical duplicate
assert every selected path belongs to the approved official train roots
freeze selected input hashes
for each selected pair in sorted order:
    decode RGB and raw label; check shape/dtype and mapping IDs
    accumulate image moments, class bins, occurrence and coverage
    retain only deterministic small visualization samples
reconcile all counts and denominators
write tables, figures, HTML and run metadata outside Bronze
recheck all input hashes; mark SUCCESS only if integrity and totals agree
```

## 6. Validation và acceptance

Contract fixtures kiểm chứng: raw ID 7/23/26 thành trainId 0/10/13; void/ignore; unknown ID; tổng class+ignore; mẫu số all/valid; all-ignore không chia 0; RGB không lẫn BGR; cặp thiếu, ID trùng và PNG lỗi. Test guard chứng minh raw test/val và đường dẫn ngoài hai root train không được mở để thống kê pixel, dry-run không ghi artifact, path escape bị từ chối. Fixture thuộc official train nhưng assignment coursework test vẫn nằm trong EDA được duyệt; guard coursework training tiếp tục từ chối assignment test.

Smoke dùng một số cặp ảnh/label fixture nhỏ sinh tạm để chạy trọn use case và report. Contract/smoke kiểm tra cả hai notebook đúng input chính, có section/report riêng, chạy độc lập và cùng tham chiếu inventory 2.975 cặp của run thật. Regression chạy test liên quan config, path, layer import, protection và notebook facade. Lệnh cụ thể sẽ chốt theo module thực tế ở bước implementation; không giả định test mới đã tồn tại.

Acceptance: đúng scope owner duyệt; tổng discovered = selected + exclusions theo contract; mọi sample có trạng thái; histogram/count khớp; không có lỗi decode không được xử lý; source hash trước/sau bằng nhau; report mở được và figure đúng palette/legend; notebook chạy sạch, không có cell error và dùng đúng interpreter. Các run không đạt gate phải ghi FAILED cùng nguyên nhân.

Lịch sử mục 1 chỉ audit và tài liệu. Sau approval, implementation và test/EDA được thực hiện theo plan; kết quả thật được ghi ở execution log.

## 7. Rủi ro, lựa chọn và điều kiện dừng

Rủi ro chính là nhầm official train với coursework train. Owner đã chốt dùng đúng hai thư mục official train; lựa chọn 2.082 mẫu giao nhau không còn được đề xuất cho nhiệm vụ này. Scope, ảnh hưởng holdout và giới hạn sử dụng thống kê được ghi theo §2.

Không quét toàn bộ raw bằng scanner hiện có vì scanner duyệt cả official test. Dùng danh sách đường dẫn đã validate cho scope được duyệt. Memory bounded theo một ảnh/cặp; CPU đủ cho EDA, không cần GPU hay ML dependency. Cache notebook/plot đặt tại thư mục tạm có quyền ghi.

Dừng khi input thay đổi, thiếu cặp, đường dẫn nằm ngoài scope official train, mapping chưa có nguồn tin cậy, guard từ chối, test contract fail hoặc integrity không khớp. Rollback chỉ bỏ các file code/tài liệu do phiên implementation tạo/sửa bằng patch có review; giữ raw và snapshot gốc; không ghi đè run cũ.

## 8. Approval gate

Phạm vi official train và plan kỹ thuật đã được owner duyệt. Thực thi tuần tự code, hai notebook, tests, EDA và verification theo approval này; không yêu cầu user duyệt lại từng bước. KITTI tiếp tục theo plan riêng.

## 9. Nghiệm thu implementation

Đã hoàn tất cả tám bước ở mục 5 trên branch `coursework.EDA.v1.Vien21122026`. Run `cityscapes-official-train-v1-20261221` có status SUCCESS; 2.975 cặp, 18 thành phố, 1.885 sequence. Một ảnh sao chép được ghi exclusion. Không thiếu cặp và không có unknown label.

Validation: 144 test cases trong scope đã passed; hai notebook chạy kernel sạch độc lập, tổng 15/15 code cells, không lỗi. Integrity đối chiếu 14.878 file có hash trước/sau bằng nhau. Kiểm tra cuối xác nhận checksum của 56 artifact, source snapshot, notebook source không output và executed copies hợp lệ. Figure class distribution và overlay đã được xem kiểm tra.

Bằng chứng: [execution log](../../../../../save_log_agents/coursework/09_cityscapes_eda_execution_20261221.md), [report tổng](../../../../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/report.html), [integrity](../../../../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/integrity_report.json), [notebook execution](../../../../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/notebook_execution.json).

Hoàn tất local implementation và verification; chưa commit/push. Artifacts là output local bị gitignore, cần giữ riêng khi bàn giao dữ liệu. KITTI và các phase preprocessing/training tiếp tục ở nhiệm vụ riêng.
