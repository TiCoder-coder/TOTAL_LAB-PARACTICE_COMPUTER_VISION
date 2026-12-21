# KITTI Depth — EDA §5.3 V2 execution log

- **Motivation/Background**: Owner duyệt triển khai [plan §5.3 V2](../../plan/plan_before_process/coursework/eda/kitti/plan_kitti_eda_v2_full_5_3.md).
- **Purpose**: Ghi phạm vi, thay đổi, lệnh, kết quả và kiểm chứng của run train-only.
- **Overview Pipeline**: Implement → fixture/contract → EDA train → notebook → integrity/report.
- **References**: [report](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-full53-v1-20261221/report.html), [summary](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-full53-v1-20261221/summary.json), [integrity](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-full53-v1-20261221/integrity_report.json).
- **Date**: 2026-12-21 (Asia/Ho_Chi_Minh).
- **Status**: `COMPLETED — VERIFIED`.

## Approval và phạm vi

Owner đã xác nhận “được bắt đầu triển khai” sau plan V2. Branch `coursework.EDA.v1.Vien21122026`. Run ID mới: `kitti-coursework-train-full53-v1-20261221`; approval ID `kitti-full53-plan-v2-vien`. Dùng `.venv/bin/python` của `src/coursework`. Chỉ giải mã RGB `image_02`, depth `image_02` và calibration mà 7.976 hàng của `data/bronze/kitti/splits/train/manifest.csv` trỏ tới. Test manifest 1.994 hàng chỉ dùng metadata split; không đọc pixel test. Không sửa Bronze, manifest hay các run V1–V3.

## Thực hiện

- Thêm `infrastructure/eda/kitti/extended.py` để tính percentile depth theo ảnh, cửa sổ chẩn đoán 0–80 m, coverage grid chuẩn hóa 32×16 theo cả hai kích thước, camera intrinsics và annotation frame gaps.
- Thêm exact SHA-256 và pHash 64 bit/Hamming ≤4 trong train để gắn cờ near duplicate; không tự loại ảnh. Xuất bảng riêng cho các cặp và nhóm.
- Mở rộng adapter, config, bảng CSV/JSON, heatmap, `depth_examples.html` và valid mask riêng. Notebook navy trình bày cả sáu nhóm §5.3, source không lưu output. Cập nhật README và fixture contract.

Chạy từ `src/coursework`:

```bash
MPLCONFIGDIR=/private/tmp/mpl-kitti .venv/bin/python -m coursework_cv --root . eda --dataset kitti --scope coursework_train --run-id kitti-coursework-train-full53-v1-20261221 --execute --approval kitti-full53-plan-v2-vien
MPLCONFIGDIR=/private/tmp/mpl-kitti .venv/bin/python scripts/execute_kitti_eda_notebook.py --root . --run-id kitti-coursework-train-full53-v1-20261221
MPLCONFIGDIR=/private/tmp/mpl-kitti .venv/bin/python -m pytest src/__tests__/test_kitti_eda.py src/__tests__/test_cityscapes_eda.py src/__tests__/test_architecture.py src/__tests__/test_bootstrap.py src/__tests__/test_cli.py src/__tests__/test_protected_test_governance.py src/config/__tests__ notebook/eda/kitti/__tests__/test_notebook_contract.py notebook/eda/cityscapes/__tests__/test_notebook_contract.py -q --tb=short --import-mode=importlib
MPLCONFIGDIR=/private/tmp/mpl-kitti EDA_RUN_ID=kitti-coursework-train-full53-v1-20261221 .venv/bin/python -m pytest notebook/eda/kitti/__tests__/test_notebook_smoke.py -q --tb=short
```

## Kết quả và kiểm chứng

| Hạng mục | Kết quả |
|---|---:|
| Cặp train / drive train | 7.976 / 28 |
| Kích thước `1242×375` / `1224×370` | 7.891 / 85 |
| Tổng depth pixel | 3.713.728.050 |
| Native valid (`raw > 0`) / zero | 581.382.096 (15,6549%) / 3.132.345.954 |
| Native valid `<=80 m` / `>80 m` | 581.161.453 / 220.643 |
| Depth min / p50 / p95 / max | 2,02344 / 12,09375 / 44,48047 / 88,41406 m |
| Exact duplicate groups / near duplicate pairs / groups | 0 / 29.166 / 923 |
| Cross-drive near duplicate candidates | 1 (Hamming 4; cần xem thủ công) |
| Mẫu bị loại tự động | 0 |
| File input checksum trước/sau | 15.957 khớp |
| Artifact / source file hash xác minh | 51 / 10 |
| Notebook / scoped tests / smoke | 11/11 cell, 0 lỗi / 162 passed / 1 passed |

Kiểm tra độc lập: `depth_coverage.csv` và `depth_stats.csv` đều có đúng 7.976 hàng; tổng per-image `total`, `valid`, `zero`, `<=80 m` và `>80 m` đối chiếu đúng `summary.json`. Tổng count trên 512 ô `all` của `spatial_valid_coverage.csv` bằng tổng pixel và valid pixel; bảng riêng của hai kích thước có 512 ô mỗi loại. `valid_depth_distribution.csv` cộng đủ 7.976 ảnh; `sequence_distribution.csv` có 28 drive và cộng đủ 7.976 annotated frames. Một drive có annotated step >1, không suy diễn thành file raw bị thiếu. Split sanity: train/test giao 0 sample và 0 drive. 51 checksum artifact, 10 hash source và SHA của notebook source khớp bản đã thực thi. Đã xem trực tiếp heatmap và valid mask mẫu; HTML gallery có RGB/depth/mask.

Run EDA hoàn tất trong khoảng 98,873 giây. Notebook phải dùng quyền cho local Jupyter socket trong môi trường sandbox; sau đó 11/11 cell và smoke test đều passed. Lệnh gom toàn bộ `src/__tests__` có 246 passed, 1 skipped, 15 failed do môi trường hiện không có `torch` và sandbox chặn local HTTP socket của các test dữ liệu; các scoped regression liên quan EDA/architecture ở trên đạt 162 passed. Thư mục `notebook/eda/__tests__` cấp chung vẫn được giữ nguyên theo yêu cầu owner; các test cấp chung hiện trỏ tới notebook cũ không tồn tại và cần sửa trong đợt riêng.

## Giới hạn và bàn giao

80 m chỉ là cửa sổ mô tả; native valid vẫn là `raw > 0`. pHash có thể gắn cờ ảnh khác cảnh và chỉ chạy trong train; một cặp cross-drive cần review trực quan trước bất kỳ quyết định lọc nào. Report không chứng minh test không chứa ảnh tương tự. Đây là EDA mô tả, không phải model metric. Artifact và executed notebook nằm trong `artifacts/` bị gitignore, cần chia sẻ riêng khi bàn giao. Code/docs còn trong working tree, chưa commit/push.
