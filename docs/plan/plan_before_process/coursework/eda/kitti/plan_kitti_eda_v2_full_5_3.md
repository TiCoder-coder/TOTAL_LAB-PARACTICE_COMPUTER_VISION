# KITTI Depth — Plan bổ sung EDA đầy đủ §5.3

- **Motivation/Background**: Owner muốn hoàn thành toàn bộ sáu nhóm EDA KITTI trong plan detail §5.3; run V1 hiện mới đáp ứng một phần.
- **Purpose**: Chốt phạm vi, thuật toán, artifact và gate nghiệm thu trước khi mở rộng code.
- **Overview Pipeline**: Audit gap → duyệt plan → code/test → chạy train-only → notebook → integrity/report → log.
- **Detailed Plan**: Baseline; ánh xạ §5.3; quy tắc tính; file tác động; thứ tự; nghiệm thu; approval.
- **References**: [Plan detail §5.3](../../../../plan_detail/coursework/plan_detail.html), [plan KITTI V1](plan_kitti_eda_v1.md), [run V1 hiện tại](../../../../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/report.html), [quy tắc CV](../../../../../../.agents/rules/COMPUTER_VISION_RULES.md).
- **Created**: 2026-12-21 (Asia/Ho_Chi_Minh).
- **Status**: `APPROVED — IMPLEMENTED — VERIFIED`. Owner đã duyệt triển khai V2; run train-only `kitti-coursework-train-full53-v1-20261221` hoàn tất ngày 2026-12-21.

## 1. Baseline và phạm vi không đổi

V1 đã chạy thành công dưới run ID `kitti-coursework-train-v3-20261221`: 7.976 mẫu trong `data/bronze/kitti/splits/train/manifest.csv`, 28 drive, 15,6549% pixel depth hợp lệ, median toàn tập 12,09375 m. Input chỉ gồm RGB `image_02`, depth ground truth `image_02` và calibration trỏ bởi **manifest train**. Có 1.994 mẫu coursework test ở manifest khác; chỉ đọc metadata tối thiểu để kiểm tra split, không giải mã RGB/depth test. V1 có `depth_statistics.csv` với valid/zero, min/max theo ảnh, histogram/percentile toàn tập, `drive_distribution.csv` với số mẫu, sáu cặp hình RGB–depth và checksum input. Ba run V1–V3 phải giữ nguyên.

Train có hai kích thước ảnh: 7.891 mẫu `1242×375`, 85 mẫu `1224×370`. Hai ngày/calibration: `2011_09_26` (7.891 mẫu, `fx=fy=721,5377`) và `2011_09_28` (85 mẫu, `fx=fy=707,0493`). `calib_cam_to_cam.txt` của ngày thứ hai nằm dưới `raw/calibration_staging/2011_09_28/` và được tham chiếu trực tiếp trong manifest. V2 không chuyển file này hoặc thay đường dẫn.

`original_split=train/val` là metadata nguồn; membership cho EDA vẫn lấy cột `split=train` của coursework, đủ 7.976 hàng. Đơn vị depth là mét = `raw_uint16 / 256`, native valid khi `raw > 0`. Pixel zero là thiếu nhãn. Không sửa Bronze, manifest, split, Cityscapes, Silver/Gold, model hoặc test set.

## 2. Ánh xạ đủ sáu yêu cầu §5.3

| Mục §5.3 | V1 đã có | Bổ sung V2 và artifact dự kiến |
|---|---|---|
| Depth decoding/coverage | Depth 16 bit, valid count/ratio từng ảnh trong `depth_statistics.csv` | `depth_coverage.csv`: sample, date/drive, total/valid/zero, native coverage, count/fraction trong cửa sổ 80 m. Đối chiếu tổng với V1. |
| Range distribution | Histogram và percentile toàn tập; min/max theo ảnh | `depth_stats.csv`: min, max, median, p5/p25/p75/p95/p99 **theo ảnh**, trên native valid; `depth_range_summary.json` so sánh native valid với cửa sổ mô tả 0–80 m; histogram có biên/mẫu số rõ ràng. |
| Missing depth | Zero và valid ratio từng ảnh | `valid_depth_distribution.csv`: phân bố coverage theo ảnh và nhóm drive; `spatial_valid_coverage.csv` cùng heatmap: xác suất có depth theo vị trí ảnh, vùng không nhãn tách riêng. |
| Camera/sequence | Chỉ xác minh calibration và đếm sample/drive | `camera_metadata.csv`: date, calibration path/hash, số mẫu, kích thước, fx/fy/cx/cy của `P_rect_02`; `sequence_distribution.csv`: date/drive, số frame, frame min/max, khoảng cách giữa các frame được gán nhãn. |
| Scene/duplicate | Unique sample/path và drive isolation | `exact_duplicates.csv` cho RGB giống byte; `near_duplicate_pairs.csv` và `duplicate_group_summary.csv` cho cặp ảnh gần giống trong train; accepted/excluded counts. Chỉ đánh dấu để review, không tự loại. |
| Sample visualization | Sáu cặp RGB–depth có colorbar, missing tô riêng | `depth_examples.html`: RGB, depth mét, **valid mask riêng**, thang màu/đơn vị, sample ID và quy tắc chọn mẫu; notebook hiện có bổ sung trình bày các bảng mới. |

Artifact chính của V1 (`summary.json`, `inventory.csv`, `integrity_report.json`, `report.html`, `artifacts.json`) tiếp tục tồn tại trong **run V2 mới**, cộng các file trên. Nếu tên CSV cũ được giữ làm alias, hai tên phải có nội dung đối chiếu được; không tạo hai phiên bản số liệu khác nhau mà không giải thích.

## 3. Quy tắc tính và thiết kế thống kê

### 3.1. Depth native và cửa sổ 80 m

- Với mỗi ảnh, tính histogram raw uint16 trên pixel `> 0` để lấy percentile chính xác theo nearest-rank; `raw=0` không tham gia. Ảnh không có valid depth ghi `valid_pixels=0`, percentile `null`, không chia cho 0.
- Giữ **native valid** (`raw>0`) là định nghĩa nguồn. Tạo thêm cột mô tả `0 < depth_m <= 80` và `depth_m > 80`, nêu rõ count và mẫu số là toàn bộ pixel hay valid pixel. Cửa sổ 80 m ở đây là chẩn đoán theo §5.3, **không tự áp đặt** thành ngưỡng huấn luyện hoặc khẳng định đây là evaluation protocol cuối cùng.
- Báo min/max/percentile theo ảnh và toàn tập với nhãn đúng nguồn tính. Sum histogram/bins phải bằng valid count; các count native = trong 80 m + trên 80 m. Không resize trước khi tính depth.

### 3.2. Bản đồ vị trí valid depth

- Hai kích thước ảnh không thể cộng trực tiếp cùng tọa độ pixel. Tích lũy mặt nạ valid trên lưới tọa độ chuẩn hóa `32×16`; gán từng pixel gốc vào ô theo tọa độ, **không nội suy depth** để tính count. Mỗi ô lưu `valid_pixels`, `total_pixels`, `valid_fraction`.
- Xuất heatmap toàn train có mẫu số theo pixel và thêm breakdown theo hai kích thước; ghi cách quy đổi lưới trong metadata/legend. Tổng count của các ô phải bằng tổng native pixel và valid pixel trong `summary.json`. Heatmap dùng cùng thang 0–1, tránh nhìn nhầm độ phủ thành khoảng cách mét.
- `valid_depth_distribution.csv` thêm các bin coverage theo ảnh với biên không chồng lắp, số ảnh/tỷ lệ; bảng theo drive báo mean, median, min/max coverage và số frame. Không dùng unweighted mean per-image để thay thế tỷ lệ pixel gộp mà không ghi tên khác nhau.

### 3.3. Calibration và chuỗi frame

- Parse `P_rect_02` thành ma trận 3×4; `fx=P[0,0]`, `fy=P[1,1]`, `cx=P[0,2]`, `cy=P[1,2]`. Kiểm tra đủ 12 giá trị hữu hạn, tiêu cự dương, calibration theo đúng date trong manifest; lưu path/hash và số mẫu tham chiếu. Chỉ báo metadata camera, không suy diễn depth từ calibration.
- Mỗi drive có frame IDs được sắp số. Báo số frame, frame đầu/cuối và phân bố chênh lệch giữa **các frame có annotation**. Khoảng trống trong dãy này không được gọi là file raw bị thiếu. Báo rõ hai date có số mẫu chênh lệch lớn; không trộn hai calibration thành một giá trị trung bình vô nghĩa.

### 3.4. Duplicate và ví dụ

- Exact duplicate RGB: nhóm theo SHA-256 của file RGB train đã hash trong run; báo nhóm/cặp, không tự xóa. Near duplicate: pHash 64 bit từ RGB train, DCT grayscale; cặp ứng viên được tìm theo bucket hoặc chỉ mục có mô tả rõ để tránh so sánh ngây thơ mọi cặp. Chỉ gắn cờ khi Hamming `<=4` (ngưỡng chẩn đoán đề xuất, không phải chứng minh cùng cảnh); lưu distance, sample IDs, drive và frame delta. Nếu cần đổi ngưỡng sau khi review ví dụ, tạo run/config mới.
- Báo số near-duplicate group và liên hệ với drive; chọn một số cặp để xem thủ công theo quy tắc cố định. Không đọc pixel test để tìm perceptual duplicate xuyên split, nên report **không được tuyên bố** đã chứng minh không có near duplicate với test. Split sanity metadata vẫn kiểm tra group/sample overlap.
- Ví dụ bao phủ độ phủ thấp, trung vị, cao và hai ngày nếu có; chọn bằng thứ tự/quantile cố định từ train, lưu lý do chọn từng sample. HTML hiển thị RGB, depth, mask hợp lệ và colorbar; ảnh mẫu không được coi là phân bố đại diện cho toàn tập.

## 4. File dự kiến sửa sau approval

| Vị trí | Thay đổi |
|---|---|
| `src/coursework/src/coursework_cv/infrastructure/eda/kitti/` | Tách hoặc bổ sung module thống kê depth, spatial coverage, calibration/sequence, duplicate, HTML/report; adapter điều phối vẫn theo manifest train. |
| `src/coursework/src/config/eda_kitti.yaml` | Bổ sung cấu hình lưới `32×16`, cửa sổ 80 m, pHash/ngưỡng, số ví dụ; validate để không mâu thuẫn divisor/camera hiện hữu. |
| `src/coursework/notebook/eda/kitti/eda_kitti_dataset.ipynb` | Bổ sung section/bảng/heatmap/mask từ report mới; giữ giao diện navy, auto light/dark và public facade; source không commit outputs. |
| `src/coursework/src/__tests__/test_kitti_eda.py` và `notebook/eda/kitti/__tests__/` | Fixture nhỏ cho count/percentile, hai kích thước, grid, camera, frame gaps, hash/near duplicate, notebook contract/smoke. |
| `src/coursework/scripts/execute_kitti_eda_notebook.py`, README KITTI/coursework và log | Ghi environment/source snapshot, lệnh chạy và kết quả thật của run mới; giữ links V1–V3 làm lịch sử. |

`notebook/eda/__tests__` cấp chung được owner yêu cầu **giữ lại**. Plan V2 không xóa thư mục này. Lỗi test cấp chung trỏ tới notebook không tồn tại là việc cần sửa riêng hoặc trong đợt test regression nếu ảnh hưởng nghiệm thu; không tạo một notebook giả để làm test qua.

## 5. Thứ tự triển khai và kiểm chứng sau approval

1. Xác nhận manifest train/hash, config và nguồn file trước run. Đọc test manifest metadata để kiểm tra group/sample overlap, không mở RGB/depth test.
2. Implement depth coverage/range; test bất biến pixel, percentile, zero-only và cửa sổ 80 m.
3. Implement spatial map trên hai kích thước; test tổng lưới bằng tổng pixel, valid lưới bằng valid toàn tập.
4. Implement calibration/sequence và diagnostic duplicate; test date/drive/path, frame step, exact/pHash threshold và quy tắc không auto-exclude.
5. Tạo bảng, heatmap, `depth_examples.html`, cập nhật notebook/README; chạy contract/smoke và regression Cityscapes/architecture.
6. Chạy EDA **một run ID mới** trên 7.976 mẫu train, execute notebook bằng kernel sạch. Kiểm tra artifact hash, input checksum trước/sau, sample/drive counts, bản đồ, ảnh và HTML mở được. Run cũ không bị ghi đè.
7. Ghi log tại `docs/save_log_agents/coursework/`; cập nhật trạng thái plan bằng số liệu thật và báo owner. Không commit/push nếu chưa được yêu cầu.

## 6. Acceptance gate

- Có đủ sáu nhóm thông tin §5.3 và liên kết từ notebook/report tới CSV/figure gốc; artifact được định danh bằng run ID và có checksum.
- Đúng 7.976 sample ID train, 28 drive, hai calibration/date; `pairing_issues` rỗng hoặc mọi lỗi được giải thích bằng trạng thái run, không bỏ im lặng sample.
- Tổng per-image pixel, histogram và spatial grid cùng bằng `total_pixels`; tổng valid, zero, trong 80 m và trên 80 m đối chiếu được với định nghĩa và mẫu số đã ghi.
- Per-image percentile không có giá trị trên pixel zero; camera metadata hữu hạn/hợp lệ; sequence gap được gọi đúng là khoảng annotation; duplicate diagnostic có ngưỡng và không thay đổi membership.
- Không đọc ảnh/depth test; không sửa input Bronze/manifest, Cityscapes hoặc run KITTI V1–V3; input hashes trước/sau bằng nhau.
- Notebook source hợp lệ, không lưu output trong source, kernel sạch chạy không lỗi; test contract/smoke và regression liên quan passed. Run thất bại không được đánh dấu `SUCCESS`.

## 7. Rủi ro và giới hạn

- V2 phải đọc lại pixel train cho bản đồ/percentile; dùng streaming từng ảnh và mảng count cố định, không giữ tất cả pixel trong RAM. pHash dùng ảnh RGB train và có thể nhạy với ánh sáng/góc chụp; chỉ xem như chỉ báo, không tự loại dữ liệu.
- Grid chuẩn hóa làm mất chi tiết vị trí pixel; báo độ phân giải lưới và kết quả riêng cho hai kích thước. Figure có thể resize để hiển thị, CSV count được tích lũy từ pixel gốc.
- 80 m là cửa sổ phân tích tách khỏi native valid; không đổi target hay metric ở phase train/evaluation khi chưa có quyết định tương ứng.
- Test pixel không được đọc ở bước EDA. Vì vậy near-duplicate diagnostic chỉ kết luận cho tập train đã quan sát, không chứng minh test không chứa ảnh gần giống.
- Nếu input/hash, calibration, counts hoặc test regression thay đổi, dừng và ghi `FAILED`; không vá trực tiếp vào run V1–V3.

## 8. Approval và kết quả thực hiện

Owner đã duyệt plan V2 và nói “được bắt đầu triển khai”. Đã áp dụng lưới `32×16`, cửa sổ mô tả `0 < d <= 80 m`, pHash/Hamming `<=4` chỉ để review và run ID mới. Run SUCCESS trên 7.976 mẫu train thuộc 28 drive; 15.957 file đầu vào có checksum trước/sau khớp. Tổng 3.713.728.050 pixel gồm 581.382.096 native valid và 3.132.345.954 zero; trong valid có 581.161.453 pixel `<=80 m` và 220.643 pixel `>80 m`. Bảng spatial cộng đúng các tổng pixel. Hai camera/date được thống kê riêng; 29.166 cặp near duplicate trong train được gắn cờ, 0 mẫu bị loại. Notebook source chạy sạch 11/11 code cell. Xem [log thực thi](../../../../../save_log_agents/coursework/12_kitti_eda_full53_execution_20261221.md) và [report](../../../../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-full53-v1-20261221/report.html).
