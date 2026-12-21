# Cityscapes nâng cao — Log audit và plan V2

- **Motivation/Background**: Sau khi KITTI §5.3 hoàn tất, owner yêu cầu thảo luận EDA Cityscapes nâng cao và đồng ý viết plan cho gtFine theo từng ảnh/thành phố.
- **Purpose**: Lưu bằng chứng audit, quyết định phạm vi và trạng thái trước implementation.
- **Overview Pipeline**: Đối chiếu §5.2 → kiểm tra artifact/code V1 → soạn plan V2 → owner review.
- **Detailed Plan**: Nguồn đã đọc; baseline; phần còn thiếu; file plan; trạng thái.
- **References**: [§5.2 plan detail](../../plan/plan_detail/coursework/plan_detail.html), [plan V1](../../plan/plan_before_process/coursework/eda/cityscapes/plan_cityscapes_eda_v1.md), [plan V2](../../plan/plan_before_process/coursework/eda/cityscapes/plan_cityscapes_eda_v2_advanced_gtfine.md), [report V1](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/report.html).
- **Created**: 2026-12-21T20:15:14+07:00
- **Last Updated**: 2026-12-21T20:15:14+07:00

[STATUS: PLANNING — WAITING_FOR_OWNER_APPROVAL]

## Bằng chứng và quyết định

§5.2 có sáu nhóm EDA Cityscapes; run V1 đã có artifact cho cả sáu. Baseline V1: 2.975 cặp official raw train, 18 thành phố, 1.885 sequence, 19 class; 5.523.279.889 pixel valid, 715.747.311 ignore, không có unknown. `inventory.csv` ghi 2.082 assignment coursework train và 893 assignment coursework test. Đây là scope mô tả đã được owner duyệt ở V1, không phải nguồn thống kê để fit training.

`gtfine/class_pixel_distribution.csv` và `class_occurrence.csv` chỉ có tổng toàn tập; `semantic_coverage.csv` đã có ignore theo từng ảnh. Chưa có bảng 19 class theo từng ảnh hoặc city. Các class xuất hiện trong ít ảnh nhất theo V1: train 142, bus 274, truck 359, motorcycle 513 ảnh. Ignore ratio theo ảnh có min khoảng 5,396%, median 10,555%, p95 22,646%, max 69,572%; đây là lý do cần gallery chọn cực trị theo quy tắc cố định. Các con số trên đọc từ artifact V1, chưa chạy thêm EDA.

Đã viết [plan V2](../../plan/plan_before_process/coursework/eda/cityscapes/plan_cityscapes_eda_v2_advanced_gtfine.md): per-image/per-city class, ignore theo city, rare ranking và targeted examples; định nghĩa mẫu số, test reconciliation, guard official train và giới hạn holdout. RGB quality nâng cao và near duplicate Cityscapes ngoài phạm vi plan này.

## Trạng thái

Owner mới duyệt **việc viết plan**. Phiên này chỉ tạo plan V2 và log; chưa sửa source, notebook, config, raw, manifest hoặc chạy run mới. Chờ owner đọc và duyệt plan V2 rồi mới triển khai theo trình tự trong plan. Working tree hiện có các thay đổi V1/KITTI từ trước; không commit/push trong bước này.
