# KITTI EDA §5.3 — Log thảo luận và plan V2

- **Motivation/Background**: Owner yêu cầu rà soát EDA hai dataset và chọn hoàn thành đầy đủ KITTI §5.3.
- **Purpose**: Ghi quyết định phạm vi, gap thực tế và trạng thái trước implementation.
- **Overview Pipeline**: Đối chiếu plan detail với run V1 → thảo luận → viết plan V2 → chờ owner duyệt.
- **Detailed Plan**: Bằng chứng, gap, file plan, việc chưa thực hiện.
- **References**: [Plan V2](../../plan/plan_before_process/coursework/eda/kitti/plan_kitti_eda_v2_full_5_3.md), [plan V1](../../plan/plan_before_process/coursework/eda/kitti/plan_kitti_eda_v1.md), [run hiện tại](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/report.html).
- **Created**: 2026-12-21 (Asia/Ho_Chi_Minh).
- **Status**: `PLANNING — WAITING_FOR_OWNER_APPROVAL`.

## Quyết định và bằng chứng

Owner xác nhận muốn hoàn thành toàn bộ §5.3, sau khi đã thảo luận các mục còn thiếu. Chưa có xác nhận duyệt giải pháp kỹ thuật V2 hay cho phép chạy EDA bổ sung.

Kiểm tra read-only trên run `kitti-coursework-train-v3-20261221` và manifest train: 7.976 mẫu, 28 drive; `depth_statistics.csv` có valid/zero/min/max theo ảnh, `drive_distribution.csv` chỉ có sample count, summary có percentile toàn tập. Chưa có spatial coverage map, percentile theo từng ảnh, bảng camera intrinsics, thống kê frame gap/near duplicate hay valid mask riêng trong HTML. Có hai kích thước ảnh (`1242×375`: 7.891; `1224×370`: 85) và hai calibration/date. Khoảng valid fraction từng ảnh từ khoảng 1,97% tới 26,71%, nên bổ sung bản đồ độ phủ và breakdown theo drive có giá trị thực tế.

Đã viết [plan V2](../../plan/plan_before_process/coursework/eda/kitti/plan_kitti_eda_v2_full_5_3.md) ánh xạ đủ sáu mục §5.3, định nghĩa output, test, guard train-only, run mới và gate approval. Giữ nguyên plan V1 và các run V1–V3. Thư mục `notebook/eda/__tests__` cấp chung được owner yêu cầu giữ.

## Trạng thái

Phiên này chỉ tạo plan V2 và log này. Chưa sửa source code, notebook, config, manifest hoặc raw; chưa chạy EDA mới. Chờ owner đọc và duyệt plan V2 rồi mới triển khai theo quy trình đã chốt. Các file mới đang ở working tree local, chưa commit/push.
