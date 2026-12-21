# KITTI Depth — Plan EDA V1 (bản chờ duyệt)

- **Mục đích**: Định nghĩa phạm vi, cách triển khai và tiêu chí nghiệm thu EDA KITTI trước khi sửa code.
- **Trạng thái**: `IMPLEMENTED_EXECUTED_VERIFIED`. Owner xác nhận “được tôi duyệt plan bắt đầu triển khai” ngày 2026-12-21.
- **Ngày lập**: 2026-12-21 (Asia/Ho_Chi_Minh).
- **Nguồn**: [phân công COURSEWORK/EDA](https://docs.google.com/document/d/1fMv_F6ye-q9hgTpoP5nZSlCoePLCnRsS_ET2RJz8pxc/edit?tab=t.pv6bswb2r8jt), [coursework README](../../../../../../src/coursework/README.md), [quy tắc CV](../../../../../../.agents/rules/COMPUTER_VISION_RULES.md), [plan Cityscapes](../cityscapes/plan_cityscapes_eda_v1.md).

## 1. Kết quả audit làm baseline

Input chính là `src/coursework/data/bronze/kitti/splits/train/manifest.csv`. Các đường dẫn RGB, depth và calibration trong manifest được resolve từ `src/coursework/` vào `data/bronze/kitti/raw/`.

| Hạng mục đã kiểm tra | Kết quả |
|---|---:|
| Mẫu coursework train / test | 7.976 / 1.994 |
| Drive train / test | 28 / 13; giao nhau 0 |
| Sample ID và khóa `(date, drive_id, camera_id, frame_id)` trùng | 0 |
| Đường dẫn RGB/depth/calibration thiếu trong hai manifest | 0 |
| RGB/depth không qua kiểm tra `PIL.Image.verify()` | 0 |
| RGB `1242×375` / `1224×370` | 9.708 / 262, mode RGB |
| Depth cùng kích thước tương ứng | 9.708 / 262, mode `I;16` |

Đối chiếu trực tiếp cây `raw`: 10.385 PNG RGB `image_02/data`, 9.970 PNG depth ground truth `image_02` và 9.970 PNG depth ground truth `image_03`. Manifest train tham chiếu 7.976 cặp RGB/depth camera trái, manifest test tham chiếu 1.994 cặp còn lại; cả hai đều không thiếu file. Có 415 ảnh RGB không được hai manifest tham chiếu. Depth `image_03` và 415 ảnh RGB này không thuộc EDA train.

Manifest train có 6.208 mẫu với `original_split=train` và 1.768 mẫu với `original_split=val`. Đây là **coursework train** theo manifest đóng băng; EDA dùng cột `split=train` làm quy tắc chọn mẫu, không lọc tiếp theo `original_split`. Ghi rõ hai loại split trong lineage để không diễn giải nhầm số liệu. Manifest local từng được đối chiếu hash với bản trên Drive; trước run cần kiểm tra lại hash/snapshot đầu vào.

Environment `src/coursework/.venv` dùng Python 3.11.16 và đã có pandas, Pillow, NumPy, nbformat. Notebook KITTI hiện có tám cell Markdown, chưa có code. KITTI EDA adapter và report chưa có. Test notebook hiện trỏ sai tới `notebook_coursework.ipynb`; audit chạy test cho kết quả 7 error, 1 failure vì file đó không tồn tại. Đây là baseline cần sửa trong giai đoạn implementation, không phải kết quả test sau triển khai.

## 2. Phạm vi và các bất biến

1. Chỉ 7.976 hàng có `split=train` trong manifest train được đọc pixel và dùng để tính thống kê EDA. Không quét toàn bộ `raw` để tự chọn mẫu.
2. Manifest test chỉ được đọc metadata tối thiểu để kiểm tra trùng sample/group và tỷ lệ split; không decode ảnh/depth test, không đưa test vào histogram, bảng depth, ví dụ trực quan hoặc ngưỡng chọn trên dữ liệu.
3. RGB là ảnh `image_02`; depth ground truth là PNG 16 bit tương ứng. Kiểm tra frame key, kích thước RGB/depth và calibration theo date. File calibration chỉ kiểm tra sự hiện diện/khả năng parse và provenance; không dùng để tái tạo depth cho EDA này.
4. Depth hợp lệ khi giá trị raw `> 0`; depth theo mét = `raw / 256`. Pixel raw bằng 0 được tính là thiếu depth, không góp vào phân bố khoảng cách. Báo riêng tỉ lệ valid và zero, cả theo ảnh và toàn tập. Nếu có pixel bất thường/không hữu hạn sau chuyển đổi, ghi lỗi rõ ràng.
5. Không sửa Bronze, manifest, split hoặc file source. Output có run ID riêng tại `src/coursework/artifacts/data_reports/kitti/`; run cũ không bị ghi đè.
6. EDA mô tả dữ liệu, không tạo target Silver/Gold, không train/tune, không báo metric dự đoán như Abs Rel hoặc RMSE.

## 3. Thiết kế xử lý

### 3.1. Inventory, pairing, integrity

Đọc manifest với schema và cột bắt buộc; từ chối cột khóa rỗng, sample ID trùng, hàng gắn split khác train, path tuyệt đối/path traversal/symlink thoát khỏi root được phép. Resolve từng path trong `raw` theo manifest và đối chiếu key date/drive/camera/frame với đường dẫn thực tế. Đếm discovered, hợp lệ, thiếu, lỗi decode và loại trừ theo nguyên nhân; mọi mẫu phải có trạng thái. Đối chiếu metadata của test để xác nhận 0 sample/group overlap và độ lệch tỷ lệ 80:20 trong mức `0.02` của `split.yaml`.

Snapshot input gồm hash của manifest train, config và danh sách file được chọn với kích thước/hash trước–sau run. Không dùng mtime làm bằng chứng duy nhất. Chỉ đánh dấu run `SUCCESS` khi các đối chiếu số lượng và integrity thành công. Run lỗi giữ trạng thái `FAILED` kèm nguyên nhân, không xuất report thành công một phần.

### 3.2. Thống kê RGB và depth

Xử lý theo từng cặp để giới hạn bộ nhớ. Kiểm tra RGB mode/kích thước, depth mode 16 bit/kích thước và hai ảnh cùng shape. Báo phân bố độ phân giải, số ảnh theo date/drive, số frame theo drive, số cặp hợp lệ và số lỗi. Với depth, tính valid pixel, tổng pixel và coverage cho từng ảnh; histogram theo mét có bin/miền xác định trong config, có count và mẫu số rõ ràng. Báo min/max và các percentile (p5, p25, p50, p75, p95, p99) trên pixel hợp lệ. Nếu dùng phương pháp xấp xỉ/streaming cho percentile, report phải ghi thuật toán, bin hoặc sai số; không tuyên bố là quantile chính xác khi chỉ tính gần đúng. Không resize ảnh trước khi tính thống kê.

Ví dụ trực quan chọn bằng quy tắc cố định từ train: RGB, bản đồ depth có thang màu và đơn vị mét, vùng thiếu depth hiển thị riêng. Không chọn thủ công các ảnh để tạo ấn tượng về chất lượng toàn tập.

### 3.3. Kiến trúc và cấu hình

Logic tính toán nằm trong `src/coursework/src/coursework_cv/infrastructure/eda/kitti/` theo các trách nhiệm inventory, depth statistics, report writer và adapter. Mở rộng `EDARequest`, port/use case, `bootstrap` và notebook facade/CLI khi cần để nhận `dataset_id=kitti`, `scope=coursework_train`; guard scope được test để Cityscapes `official_train` vẫn hoạt động. Notebook chỉ gọi facade và trình bày output.

**Đề xuất cấu hình cần duyệt:** tạo `src/coursework/src/config/eda_kitti.yaml` với manifest, raw root, output root, divisor `256`, quy tắc valid, histogram bins, số ví dụ và display size. `src/config/eda.yaml` hiện được adapter Cityscapes đọc cố định và kiểm tra checksum, nên không chỉnh cấu trúc file đó trong bản V1. Đối chiếu divisor/camera với `datasets.yaml` và split policy với `split.yaml`; cấu hình KITTI không được định nghĩa khác các nguồn chuẩn này. Nếu owner muốn gộp cả hai vào `eda.yaml`, cần thêm bước migration loader và regression Cityscapes vào plan trước approval.

## 4. Notebook và artifacts dự kiến

Hoàn thiện đúng một notebook: `src/coursework/notebook/eda/kitti/eda_kitti_dataset.ipynb`. Các section: Setup và scope; Inventory & Pairing; Image & Depth Statistics; Depth Distribution; Per-drive Analysis; Split Sanity; Findings. Trình bày bảng và nhận xét theo giao diện HTML navy đã chốt ở Cityscapes; giữ bảng CSV/JSON làm nguồn số liệu. Findings chỉ trích số liệu từ report thực chạy. Notebook có thể chạy từ kernel sạch bằng `.venv`, không phụ thuộc biến hoặc output của notebook khác. Không commit output cell nặng.

Thư mục run dự kiến `artifacts/data_reports/kitti/<run_id>/` gồm `summary.json`, `inventory.csv`, `pairing_issues.csv`, `image_statistics.csv`, `depth_statistics.csv`, `drive_distribution.csv`, `depth_histogram.csv`, `split_sanity.json`, `integrity_report.json`, hình minh họa và `report.html`. Tên file có thể được tinh chỉnh lúc implement nhưng phải giữ đủ nội dung contract và được ghi trong report index. Report nêu rõ dataset version, manifest hash, số hàng train, công thức depth, định nghĩa valid pixel, số pixel/mẫu số, scope, config và thời điểm chạy.

## 5. Thứ tự triển khai sau approval

1. Chốt plan và ghi log approval; kiểm tra lại đầu vào, environment, branch và checksum.
2. Implement KITTI inventory, pairing, bảo vệ đường dẫn và depth statistics; nối vào application/facade qua port hiện có.
3. Thêm config KITTI và report artifacts; kiểm tra compatibility Cityscapes.
4. Viết notebook KITTI với HTML navy và findings dựa vào report; cập nhật README liên quan.
5. Sửa test notebook trỏ đúng `eda_kitti_dataset.ipynb`; viết test contract, fixture depth 16 bit, smoke, guard và regression.
6. Chạy test; chạy EDA trên train; execute notebook trong kernel sạch; kiểm tra report, hình và artifact.
7. So sánh checksum đầu vào trước/sau, đối chiếu các mẫu số, kiểm tra không có test pixel trong outputs; ghi log tại `docs/save_log_agents/coursework/`.
8. Tổng hợp kết quả và giới hạn cho owner. Tạo/sử dụng branch theo quy trình repo với tên `coursework.EDA.v1.Vien21122026`; không commit/push nếu chưa được yêu cầu.

## 6. Test và điều kiện nghiệm thu

- Unit/contract: depth raw `0, 1, 256, 512` cho mask và quy đổi mét; cặp thiếu, path escape, shape lệch, PNG lỗi, duplicate key, zero valid pixel; histogram/count/denominator và percentile có trường hợp biên.
- Guard: không mở test pixel; train/test sample và drive disjoint; từ chối hàng train manifest gắn split sai; không thay đổi guard Cityscapes hiện hữu.
- Notebook: đúng file, có code/Markdown và section, dùng public facade, chạy từ kernel sạch, không có error, source notebook không chứa output đã commit.
- Integration: report cho đúng 7.976 hàng hoặc ghi rõ các loại trừ có bằng chứng; tổng trạng thái bằng số hàng manifest; file artifact đọc được và các bảng/biểu đồ khớp `summary.json`.
- Integrity: hash Bronze/manifest/config đã chọn trước và sau bằng nhau; không thay đổi input. Lỗi ở bất kỳ gate bắt buộc nào khiến run không được đánh dấu `SUCCESS`.

## 7. Rủi ro và điểm cần owner xem trước khi duyệt

- **Original split**: 1.768 hàng trong coursework train có `original_split=val`; plan dùng đủ 7.976 hàng `split=train` theo phân công. Report sẽ công bố sự khác biệt này.
- **Depth thưa**: giá trị 0 không phải khoảng cách 0 m; nếu tính cả zero, histogram và percentile sẽ sai. Coverage phải đi kèm mọi bảng depth.
- **Dung lượng**: 7.976 cặp ảnh có thể tốn thời gian; xử lý streaming, không giữ toàn bộ pixel trong RAM. Chạy thử fixture nhỏ trước full run.
- **Cấu hình**: plan đề xuất file KITTI riêng do adapter Cityscapes đang gắn chặt với `eda.yaml`. Đây là điểm khác bản nháp thảo luận trước đó, cần owner xác nhận hoặc yêu cầu gộp config.
- **Test hiện có**: lỗi path là baseline; test chỉ có giá trị nghiệm thu sau khi sửa đúng notebook và chạy lại.

## 8. Approval gate

Owner đã duyệt plan ngày 2026-12-21. Kết quả chạy và bằng chứng nghiệm thu ở mục 9; các mục 2–7 là thiết kế được duyệt.

## 9. Nghiệm thu implementation

Run cuối `kitti-coursework-train-v3-20261221` đạt `SUCCESS` trên branch `coursework.EDA.v1.Vien21122026`: 7.976 cặp train, 28 drive, 581.382.096 valid pixel trên 3.713.728.050 pixel (15,6549%). Median depth 12,09375 m; percentile chính xác từ histogram 16 bit. Không có sample/drive overlap giữa coursework train/test. Snapshot 15.957 file đầu vào khớp checksum trước/sau; 30 artifact được xác thực checksum. Notebook chạy kernel sạch 7/7 code cell, 0 lỗi. Có 159 scoped test cases passed, gồm KITTI, Cityscapes regression và architecture/config/protection. Run v3 lưu thêm snapshot source code và environment; hash source được đối chiếu với file hiện tại.

Run v1 và v2 cũng đạt `SUCCESS`; sau khi xem ảnh mẫu, bổ sung thang màu 0–80 m và chú giải missing vào ảnh depth cho v2. V3 thêm kiểm tra biên, snapshot mã/môi trường và dùng source notebook cuối. Các run cũ được giữ nguyên. Bằng chứng: [execution log](../../../../../save_log_agents/coursework/10_kitti_eda_execution_20261221.md), [report v3](../../../../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/report.html), [integrity](../../../../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/integrity_report.json) và [notebook execution](../../../../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/notebook_execution.json). Artifacts ở local và bị gitignore; chưa commit/push.
