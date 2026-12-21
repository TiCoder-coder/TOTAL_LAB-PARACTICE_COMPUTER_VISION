# Cityscapes — Plan EDA nâng cao cho gtFine theo ảnh và thành phố

- **Motivation/Background**: [EDA Cityscapes V1](plan_cityscapes_eda_v1.md) đã đáp ứng sáu nhóm yêu cầu §5.2, nhưng chỉ xuất class count toàn tập và ignore theo ảnh. Owner muốn xem sâu hơn class theo từng ảnh/thành phố trước khi quyết định có triển khai.
- **Purpose**: Chốt phạm vi, phép tính, artifact và gate nghiệm thu cho phần bổ sung gtFine; đây là bản để owner đọc và duyệt trước implementation.
- **Overview Pipeline**: Audit artifact V1 → thống nhất scope V2 → owner duyệt → mở rộng code/test → run official train mới → chạy notebook → kiểm tra integrity/report → log.
- **Detailed Plan**: Baseline; phạm vi; bảng và ví dụ; thuật toán; file tác động; test; thứ tự; rủi ro; approval.
- **References**: [§5.2 plan detail](../../../../plan_detail/coursework/plan_detail.html), [plan V1](plan_cityscapes_eda_v1.md), [report V1](../../../../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/report.html), [quy tắc CV](../../../../../../.agents/rules/COMPUTER_VISION_RULES.md).
- **Created**: 2026-12-21T20:15:14+07:00
- **Last Updated**: 2026-12-21T20:52:00+07:00

[STATUS: APPROVED — IMPLEMENTED — VERIFIED]

## 1. Baseline và mục tiêu

Run V1 `cityscapes-official-train-v1-20261221` có 2.975 cặp RGB–gtFine hợp lệ từ 18 thành phố và 1.885 sequence; một ảnh RGB tên không chuẩn được ghi exclusion. Mapping 19 trainId, thống kê class toàn tập, occurrence toàn tập và `semantic_coverage.csv` theo ảnh đã có. V1 ghi 5.523.279.889 pixel valid, 715.747.311 pixel ignore, 0 unknown pixel; sáu nhóm §5.2 đã hoàn thành. Hai notebook V1 là `eda_cityscapes_leftimg8bit_train.ipynb` và `eda_cityscapes_gtfine_train.ipynb`, chạy độc lập.

Khoảng trống cụ thể: không có **19 class count cho từng ảnh**, không có class pixel/occurrence theo **từng thành phố**, không có profile số class và class chiếm ưu thế theo ảnh, và gallery chọn ảnh cho class hiếm/ignore cực trị theo quy tắc định trước. `semantic_coverage.csv` đã có ignore theo ảnh nên V2 sẽ tái sử dụng số này trong cùng pass, không tính một định nghĩa khác.

V2 là **mở rộng EDA mô tả**, không phải yêu cầu bắt buộc còn thiếu của §5.2. Ưu tiên gtFine theo từng ảnh/thành phố mà owner vừa đồng ý đưa vào plan. Phân tích chất lượng RGB nâng cao và near duplicate của Cityscapes nằm ngoài V2 này.

## 2. Phạm vi và ranh giới dữ liệu

- Giữ nguyên hai input đã được duyệt: `data/bronze/cityscapes/raw/gtFine/train` để lấy `labelIds`, và `data/bronze/cityscapes/raw/leftImg8bit/train` để ghép cặp, kiểm tra shape và hiển thị overlay. Scope CLI vẫn là `official_train`, dự kiến đúng 2.975 cặp hợp lệ; không dùng coursework manifest để chọn ảnh.
- Giữ mapping 19 class `RAW_IDS → trainId 0..18` và `ignore=255` từ V1. Unknown raw ID là lỗi integrity; không gộp lặng vào ignore. Không thay raw, manifest, split, config training, Silver/Gold hoặc model.
- `inventory.csv` của V1 cho biết 2.082 mẫu thuộc coursework train và **893 mẫu thuộc coursework test** dù tất cả đều nằm trong official raw train. V2 tiếp tục scope mô tả đã được owner duyệt ở V1 và ghi lại overlap. Không dùng thống kê V2 để fit normalization, class weights, sampling, threshold hoặc chọn hyperparameter cho coursework; không gọi test set là chưa từng được xem.
- Giữ run V1 bất biến. Nếu được duyệt triển khai, tạo thư mục run mới với run ID riêng, ví dụ `cityscapes-official-train-advanced-v1-20261221`; không ghi đè artifact cũ.

## 3. Output đề xuất và định nghĩa

| Artifact mới trong `gtfine/` | Hàng dự kiến | Nội dung và mẫu số |
|---|---:|---|
| `class_pixels_by_image.csv` | 2.975 × 19 = 56.525 | Mỗi `sample_id` × `train_id` kể cả count 0; `pixel_count`, `present`, `fraction_all_pixels = count / total_pixels`, `fraction_valid_pixels = count / valid_pixels` khi valid > 0, nếu không ghi null. Có city/sequence để truy vết. |
| `image_label_profile.csv` | 2.975 | Tổng valid/ignore, `ignore_ratio`, số class có pixel, class lớn nhất và tỷ lệ của nó trong valid pixel; trường dominant null nếu ảnh all-ignore. |
| `class_by_city.csv` | 18 × 19 = 342 | Với mỗi city × class: pixel count, tỷ lệ trên toàn bộ pixel của city, tỷ lệ trên valid pixel của city, số ảnh chứa class và tỷ lệ trên số ảnh của city. Có `city_image_count`, `city_valid_pixels`, `city_total_pixels`. |
| `ignore_by_city.csv` | 18 | Tổng ignored/valid/total, `ignore_fraction_weighted = sum(ignored)/sum(total)`, median và p95 của `ignore_ratio` **theo ảnh**; nêu rõ hai loại trung bình không hoán đổi. |
| `rare_class_summary.csv` | Tối đa 4 class có mặt | Xếp hạng bốn class có `image_count > 0` thấp nhất, hòa điểm theo `train_id`; lưu global image count, pixel count, số city có class và sample được chọn. Class không xuất hiện được báo riêng, không coi là class có ví dụ. Đây là thứ hạng mô tả, không phải ngưỡng quyết định class weights. |
| `targeted_examples.csv` và `targeted_examples.html` | Tối đa 7 sample khác nhau | Một sample có `pixel_count` lớn nhất cho từng class ở bảng rare (hòa theo sample ID), cộng sample có ignore ratio thấp nhất, gần median nhất, cao nhất. Gộp lý do nếu nhiều tiêu chí chọn cùng ảnh. HTML navy hiển thị RGB, mask palette, overlay và vùng ignore với sample ID/city/lý do. |

Figure mới: heatmap `class_by_city.png` (tỷ lệ class trên **valid pixel của city**, chú giải và nhãn đầy đủ) và `ignore_by_city.png` (weighted ignore theo city, kèm số ảnh). Giữ các bảng/figure V1 trong run mới để report và hai notebook vẫn có cùng nguồn. Bảng global V1 và bảng city/per-image V2 phải đối chiếu cùng một định nghĩa; không sinh hai phiên bản số liệu trái nhau.

## 4. Thuật toán và bất biến

1. Duyệt danh sách cặp canonical đã validate theo `official_train`; snapshot SHA-256 input trước khi giải mã. Mỗi cặp RGB/label mở theo đúng đường dẫn trong hai root train, kiểm tra mode, dtype, kích thước `2048×1024` và mapping như V1.
2. Dùng `np.bincount` trên mask trainId của **mỗi ảnh ở full resolution**; tích lũy 19 count vào bảng theo ảnh và accumulator theo city. Không resize/interpolate khi đếm. `sum(class_count_image) = valid_pixels_image`, `valid + ignored = 2.097.152` cho mỗi ảnh.
3. `class_present` là count > 0. `dominant_class` là class có pixel count lớn nhất, hòa theo trainId nhỏ hơn. Median/p95 ignore theo ảnh tính bằng `np.quantile(..., method="linear")`; weighted city ratio tính từ tổng pixel gốc. Mọi mẫu số lưu trong bảng hoặc chú giải.
4. Xếp rare class sau khi đã có global occurrence. Với mỗi rare class, chọn ảnh có pixel count của class lớn nhất; chọn min/median/max ignore bằng thứ tự `(ignore_ratio, sample_id)`, median là phần tử giữa theo chỉ số floor `(N-1)/2`. Chọn/gộp sample ID và lý do cố định, rồi mở lại **chỉ các cặp train đã chọn** để tạo ảnh minh họa. Không gọi ảnh này là đại diện thống kê cho toàn tập.
5. Đối chiếu `sum_city(class_pixels) = global_class_pixels`, `sum_city(image_count_with_class) = global_class_occurrence`, tổng ảnh theo city = 2.975, tổng valid/ignore/total theo city bằng summary. Báo `FAILED` nếu bất kỳ đối chiếu nào không khớp; không đánh dấu `SUCCESS` cho run lỗi.
6. Snapshot input/config sau chạy và so SHA với trước chạy. Giữ `artifacts.json`, `summary.json`, `integrity_report.json`, code/environment snapshot và source notebook hash như V1.

Mảng thống kê giữ 19 count/ảnh và 18×19 count tổng; không giữ mask của toàn bộ ảnh trong RAM. Gallery chỉ decode lại số ít sample train được chọn sau khi đã xếp hạng.

## 5. File dự kiến tác động sau approval

| Vị trí | Thay đổi |
|---|---|
| `src/coursework/src/coursework_cv/infrastructure/eda/cityscapes/` | Thêm module thống kê gtFine nâng cao hoặc hàm có trách nhiệm rõ; adapter tích lũy per-image/per-city trong pass hiện hữu; reporting tạo CSV, figure và HTML. Không thay định nghĩa label V1. |
| `src/coursework/src/config/eda.yaml` | Nếu cần cấu hình, thêm `rare_class_rank_count: 4` và validate 1..19; quy tắc chọn ví dụ/percentile được ghi trong config hoặc report metadata. |
| `src/coursework/notebook/eda/cityscapes/eda_cityscapes_gtfine_train.ipynb` | Thêm section profile ảnh, heatmap thành phố, rare class, targeted examples, nhận xét từ run thật; giữ HTML navy và thích ứng theme sáng/tối, không commit cell output. |
| `src/coursework/notebook/eda/cityscapes/eda_cityscapes_leftimg8bit_train.ipynb` | Chỉ cập nhật run reference nếu cần để cả hai notebook đọc cùng run V2; nội dung thống kê ảnh hiện hữu giữ nguyên. |
| `src/coursework/src/__tests__/test_cityscapes_eda.py`, notebook contract/smoke, `scripts/execute_cityscapes_eda_notebooks.py` | Bổ sung fixture và kiểm chứng output V2, hai notebook chạy độc lập trên run mới. |
| README Cityscapes/coursework, plan status, `docs/save_log_agents/coursework/` | Ghi cách đọc bảng, scope/overlap, lệnh và kết quả thật sau execution. |

## 6. Validation và acceptance gate

- Fixture nhỏ kiểm tra raw ID → trainId, count 0 vẫn có hàng, tổng 19 class = valid, all-ignore không chia 0, dominant class khi hòa, rare rank khi class vắng mặt và thứ tự/tie của sample ví dụ.
- Kiểm tra city pixel/occurrence/ignore tổng lại đúng bảng global và 2.975 ảnh; tỷ lệ dùng đúng mẫu số. Report/bảng/heatmap/gallery có nhãn, đơn vị và source run ID. So sánh sample IDs, class totals, global coverage với run V1; nếu data source thực sự thay đổi thì dừng điều tra thay vì chấp nhận số mới không giải thích.
- Test guard chỉ đi vào hai thư mục raw train; không decode raw val/test, không ghi Bronze; lineage 893 coursework-test assignments vẫn được báo và `fit_for_coursework_training=false`.
- Test contract/smoke notebook, architecture/regression Cityscapes/KITTI liên quan và Ruff; chạy hai notebook bằng kernel `.venv` sạch, 0 cell error. Source notebook không có output; artifact, source và input checksum kiểm chứng được.
- Run mới `SUCCESS` chỉ sau khi 2.975 cặp, 18 city, 19 class, per-image/per-city totals, config và input integrity đều đạt. Giữ nguyên V1 và KITTI §5.3.

## 7. Trình tự triển khai sau approval

1. Xác nhận hash manifest/input và schema report V1; chốt run ID mới.
2. Implement thống kê per-image và per-city trong pass EDA; viết test bất biến trước khi chạy toàn tập.
3. Implement rare ranking, targeted examples và figure/report; kiểm tra visual trên fixture.
4. Cập nhật hai notebook/README theo phạm vi ở §5; chạy contract và regression liên quan.
5. Chạy EDA trên official raw train, execute hai notebook bằng kernel sạch; đối chiếu artifact, checksum, report và giữ run V1 nguyên vẹn.
6. Ghi execution log, cập nhật plan bằng số liệu thật và báo owner. Không commit/push nếu chưa được yêu cầu.

## 8. Rủi ro và lựa chọn

- Scope official train chứa 893 assignment coursework test. Phân tích per-city/class là **mô tả**, không được dùng để chọn class weights hoặc preprocessing/training cho coursework. Nếu sau này cần thống kê để fit model, phải tạo run riêng chỉ trên `splits/train/manifest.csv` với plan khác.
- Rarity là **thứ hạng bốn class ít ảnh nhất**, không kết luận rằng class dưới một ngưỡng thống kê nào là hiếm theo nghĩa học máy. Count pixel lớn nhất để chọn hình minh họa giúp nhìn rõ class; gallery không thay thế phân bố toàn tập.
- Per-image CSV có 56.525 hàng và full-resolution pass tốn I/O/CPU. V1 không lưu class count theo ảnh nên không thể tạo bảng này chính xác chỉ từ artifact hiện có. Reuse code decode/validation hiện hữu và streaming; không tạo bản sao raw.
- Đổi cấu trúc output trong một run mới có thể ảnh hưởng notebook reader; test contract và việc chạy độc lập hai notebook là gate bắt buộc. Nếu có lỗi, run mới ghi FAILED; không sửa run V1.

## 9. Approval gate

Owner đã đồng ý **viết plan**, sau đó xác nhận “được bắt đầu triển khai”. Approval ID của run: `cityscapes-advanced-plan-v2-vien`. Các quyết định đã áp dụng: chỉ mở rộng gtFine theo từng ảnh/thành phố, rank bottom-4 class và min/median/max ignore để chọn gallery, tiếp tục scope official train có 893 assignment coursework test cho mục đích mô tả.

## 10. Kết quả implementation

Run đầu `cityscapes-official-train-advanced-v1-20261221` bị ngắt do mất phiên terminal sau khi đã bắt đầu; tiến trình không còn và run được ghi `FAILED`, không có report hoàn chỉnh. Run ID mới `cityscapes-official-train-advanced-v2-20261221` đã `SUCCESS` trên 2.975 cặp, 18 thành phố. Bảng có đúng 56.525 hàng class × ảnh, 342 hàng class × thành phố, 18 hàng ignore theo thành phố; bốn class ít ảnh nhất là train, bus, truck, motorcycle. Gallery có 7 sample theo quy tắc đã chốt.

Tổng class/occurrence theo city và per-image khớp report global. `valid_pixels=5.523.279.889`, `ignored_pixels=715.747.311`, `coursework_test_overlap=893`, `input_sha256` và `sample_ids_sha256` đều bằng V1. Checksum 14.878 input files trước/sau khớp. 93 artifact hash và 15 source hash được xác minh; 2 notebook chạy 18/18 code cell, 0 lỗi. Vòng regression cuối có 167/167 test đạt, gồm smoke test hai notebook. V1 giữ nguyên checksum. Xem [report V2](../../../../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v2-20261221/report.html) và [log thực thi](../../../../../save_log_agents/coursework/14_cityscapes_advanced_execution_20261221.md).
