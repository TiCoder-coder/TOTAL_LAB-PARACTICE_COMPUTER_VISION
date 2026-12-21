# Cityscapes gtFine nâng cao — Execution log V2

- **Motivation/Background**: Owner duyệt [plan Cityscapes V2](../../plan/plan_before_process/coursework/eda/cityscapes/plan_cityscapes_eda_v2_advanced_gtfine.md) và yêu cầu triển khai EDA gtFine theo từng ảnh/thành phố.
- **Purpose**: Ghi code, lệnh, kết quả và kiểm chứng của run advanced official train.
- **Overview Pipeline**: Implement → fixture/regression → EDA official train → hai notebook → đối chiếu artifact/integrity.
- **Detailed Plan**: Approval/scope; thay đổi; lần chạy; kết quả; validation; giới hạn.
- **References**: [plan V2](../../plan/plan_before_process/coursework/eda/cityscapes/plan_cityscapes_eda_v2_advanced_gtfine.md), [report V2](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v2-20261221/report.html), [summary](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v2-20261221/summary.json), [integrity](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v2-20261221/integrity_report.json).
- **Created**: 2026-12-21T20:52:00+07:00
- **Last Updated**: 2026-12-21T20:55:00+07:00

[STATUS: COMPLETED — VERIFIED]

## 1. Approval, scope và code

Owner nói “được bắt đầu triển khai” sau plan V2. Branch `coursework.EDA.v1.Vien21122026`; approval ID `cityscapes-advanced-plan-v2-vien`. Chỉ quét hai root `data/bronze/cityscapes/raw/leftImg8bit/train` và `gtFine/train`, giữ 2.975 cặp hợp lệ; manifest coursework chỉ cho lineage. Không giải mã raw val/test. 893 sample official train được gán coursework test; kết quả chỉ mô tả, `fit_for_coursework_training=false`.

Thêm `infrastructure/eda/cityscapes/advanced.py` để tính 19 class theo ảnh, tổng class/occurrence theo city, ignore theo city, profile ảnh và rank bốn class ít xuất hiện. Tích lũy trong pass V1 hiện hữu; re-decode đúng 7 cặp train đã chọn để tạo RGB/mask/overlay/ignore. Mở rộng config với `rare_class_rank_count: 4`, adapter và report; thêm heatmap, biểu đồ ignore, `targeted_examples.html`. Notebook gtFine thêm section/bảng/hình theo V2; notebook RGB chỉ đổi run mặc định để hai file đọc cùng run. README, tests và plan được cập nhật. Bronze, split và run V1 không bị sửa.

## 2. Lệnh và lịch sử run

Tại `src/coursework` với `.venv/bin/python` và `MPLCONFIGDIR=/private/tmp/cityscapes-mpl`:

```bash
python -m coursework_cv --root . eda --dataset cityscapes --scope official_train --run-id cityscapes-official-train-advanced-v2-20261221 --execute --approval cityscapes-advanced-plan-v2-vien
python scripts/execute_cityscapes_eda_notebooks.py --root . --run-id cityscapes-official-train-advanced-v2-20261221
python -m pytest src/__tests__/test_cityscapes_eda.py src/__tests__/test_kitti_eda.py src/__tests__/test_architecture.py src/__tests__/test_bootstrap.py src/__tests__/test_cli.py src/__tests__/test_protected_test_governance.py src/config/__tests__ notebook/eda/cityscapes/__tests__/test_notebook_contract.py notebook/eda/kitti/__tests__/test_notebook_contract.py -q --tb=short --import-mode=importlib
python -m pytest notebook/eda/cityscapes/__tests__/test_notebook_smoke.py -q --tb=short
```

Run ID đầu `cityscapes-official-train-advanced-v1-20261221` bị ngắt khi phiên terminal mất kết nối; không còn process và status được ghi `FAILED` với nguyên nhân, không có `summary.json` hoàn chỉnh. Không tái sử dụng thư mục đó. Run ID `advanced-v2` mới hoàn tất `SUCCESS` trong 203,467 giây. Hai notebook chạy với kernel của `.venv`; môi trường sandbox cần cho phép local Jupyter socket. Source notebook không lưu output.

## 3. Kết quả thực tế

| Hạng mục | Kết quả |
|---|---:|
| Cặp valid / city / sequence | 2.975 / 18 / 1.885 |
| Ảnh phát hiện / exclusion | 2.976 / 1 |
| Tổng / valid / ignored pixel | 6.239.027.200 / 5.523.279.889 / 715.747.311 |
| Unknown pixel / all-ignore images | 0 / 0 |
| Hàng class × ảnh / class × city / ignore × city | 56.525 / 342 / 18 |
| Bốn class ít ảnh | train 142, bus 274, truck 359, motorcycle 513 |
| Sample gallery có chủ đích | 7 |
| Input files trước/sau khớp | 14.878 |
| Artifact / source hashes đã kiểm | 93 / 15 |
| Notebook RGB / gtFine | 7/7 / 11/11 cell, 0 lỗi |
| Scoped regression/contract / smoke | 166 passed / 1 passed |

Ignore fraction có trọng số theo city thấp nhất ở weimar (7,6086%, 142 ảnh) và cao nhất ở hamburg (16,2320%, 248 ảnh). Đây là khác biệt mô tả trong official train, không phải đề xuất thay đổi split hoặc fit model. Gallery chọn ảnh theo max pixel của từng class ít ảnh và min/median/max ignore; [catalog](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v2-20261221/gtfine/targeted_examples.csv) ghi sample ID, city, lý do. Đã xem trực tiếp heatmap, biểu đồ ignore theo city và overlay của sample train được chọn.

## 4. Kiểm chứng độc lập

- Mỗi sample có đủ 19 hàng trainId, kể cả zero. Tổng `class_pixels_by_image.csv` theo sample bằng `semantic_coverage.csv.valid_pixels`; tổng 19 class theo city bằng `class_pixel_distribution.csv`; tổng occurrence theo city bằng `class_occurrence.csv`.
- `ignore_by_city.csv` cộng đúng 2.975 ảnh, 5.523.279.889 valid và 715.747.311 ignored pixel. `rare_class_summary.csv` khớp ranking; mỗi sample trong gallery có đủ 4 ảnh RGB/mask/overlay/ignore.
- Summary V2 có cùng `input_sha256`, `sample_ids_sha256`, mapping hash, pixel totals và 893 overlap với V1. `inputs_before.json` và `inputs_after.json` bằng nhau. SHA-256 của `artifacts.json` và `summary.json` V1 được kiểm lại, không đổi.
- Toàn bộ 93 artifact hashes và 15 source hashes của V2 khớp file hiện tại; 2 notebook source SHA khớp execution record. Report gtFine liên kết tới CSV và targeted gallery.
- Test fixture kiểm tra mẫu số, all-ignore, class vắng, rank/tie và config không hợp lệ. Vòng regression cuối gồm 167 test passed (trong đó một smoke test chạy hai notebook độc lập). Ruff check/format và `git diff --check` passed.
- Vòng regression đầu phát hiện notebook source KITTI đã được người dùng chạy và lưu kèm 65 output, khiến contract "source không có output" thất bại. Đã lưu nguyên bản tại `src/coursework/artifacts/notebook_backups/eda_kitti_dataset_with_outputs_20261221.ipynb`, xác nhận nội dung code cell bằng bản executed cũ, rồi chỉ xóa output/execution count trong source. Chạy lại notebook KITTI 11/11 cell, 0 lỗi và cập nhật checksum artifact; 51 artifact hash KITTI khớp. Sau bước này, vòng regression cuối đạt 167/167.

## 5. Giới hạn và bàn giao

Statistics V2 trên official raw train **không dùng làm class weights, normalization, sampling hay tuning** cho coursework vì overlap 893 assignment test. Bốn class được gọi ít ảnh theo ranking V2, không phải nhãn chất lượng hay ngưỡng train. Report không có metric dự đoán model. Các artifact và executed notebook nằm dưới `artifacts/` bị gitignore, cần chia sẻ riêng khi bàn giao. Thay đổi ở working tree, chưa commit/push.
