# KITTI Depth — EDA implementation và execution log

- **Motivation/Background**: Owner duyệt [plan KITTI](../../plan/plan_before_process/coursework/eda/kitti/plan_kitti_eda_v1.md) và yêu cầu triển khai EDA theo manifest coursework train.
- **Purpose**: Lưu lệnh thực thi, phạm vi, kết quả và bằng chứng kiểm chứng.
- **Overview Pipeline**: Implement → test fixture/contract → EDA train → notebook → kiểm tra artifact/integrity.
- **Detailed Plan**: Approval; input; thay đổi; validation; kết quả; giới hạn.
- **References**: [Plan](../../plan/plan_before_process/coursework/eda/kitti/plan_kitti_eda_v1.md), [notebook guide](../../../src/coursework/notebook/eda/kitti/README.md), [run report](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/report.html).
- **Created**: 2026-12-21 (Asia/Ho_Chi_Minh).
- **Last Updated**: 2026-12-21 (Asia/Ho_Chi_Minh).

---

[STATUS: COMPLETED] KITTI EDA trên coursework train và notebook đều chạy thành công.

## 1. Approval và input

Owner: “được tôi duyệt plan bắt đầu triển khai”. Approval ID của run: `kitti-plan-v1-vien`. Branch: `coursework.EDA.v1.Vien21122026`. Interpreter: `src/coursework/.venv/bin/python`, Python 3.11.16. Dùng pandas/Pillow/NumPy/matplotlib/nbclient từ `.venv`; không tải dữ liệu hay model trong bước này.

Manifest train có 7.976 hàng (`split=train`, 28 drive), trong đó `original_split=train` 6.208 và `original_split=val` 1.768. Manifest test có 1.994 hàng (13 drive), chỉ đọc metadata kiểm tra split; không decode test pixel. Input RGB/depth/calibration được resolve từ `raw` theo manifest train. Raw có 10.385 PNG RGB `image_02`, 9.970 PNG depth `image_02`, 9.970 PNG depth `image_03`; 415 ảnh RGB không được hai manifest tham chiếu và không vào EDA. Manifest train SHA-256: `5c461cfa0b86e937e3b5ddb37f77a8bfb9109a740ed8fc93519bdd012d40e05c`.

## 2. Implementation

Thêm KITTI adapter manifest scoped, config riêng `src/config/eda_kitti.yaml`, router hai dataset và mở rộng request/use case/CLI. KITTI adapter kiểm tra schema, key, path containment, identity ảnh–depth, calibration, split ratio và drive isolation; tính thống kê depth chính xác bằng histogram 16 bit theo từng ảnh. Notebook `eda_kitti_dataset.ipynb` gọi public facade để đọc report và hiển thị HTML navy, tự thích ứng theme sáng/tối. Sửa test notebook trỏ đúng file, thêm fixture train/test nhỏ và notebook runner. Giữ nguyên dữ liệu Bronze và manifest.

## 3. Lệnh và validation

Tại `src/coursework`, với `.venv` và `MPLCONFIGDIR` trỏ tới thư mục tạm có quyền ghi:

```bash
python -m pytest src/__tests__/test_kitti_eda.py notebook/eda/kitti/__tests__ notebook/eda/cityscapes/__tests__ src/__tests__/test_cityscapes_eda.py --import-mode=importlib -q
python -m pytest src/__tests__/test_architecture.py src/__tests__/test_bootstrap.py src/__tests__/test_cli.py src/__tests__/test_protected_test_governance.py src/config/__tests__ --import-mode=importlib -q
python -m coursework_cv --root . eda --dataset kitti --scope coursework_train --run-id kitti-coursework-train-v3-20261221 --execute --approval kitti-plan-v1-vien
python scripts/execute_kitti_eda_notebook.py --root . --run-id kitti-coursework-train-v3-20261221
```

Kết quả cuối: 159 scoped test cases passed trong một lệnh, notebook source contract passed, notebook thực chạy 7/7 code cell và 0 lỗi. Fixture thêm test path escape, shape lệch và zero valid pixel. Ruff check trên file KITTI adapter/router/test/notebook runner passed. Lần chạy notebook đầu trong sandbox bị chặn socket nội bộ; chạy lại bước kernel với quyền phù hợp thì passed. Lần gom test đầu bị import mismatch do hai thư mục cùng có tên `test_notebook_contract.py`/`test_notebook_smoke.py`; `--import-mode=importlib` giải quyết được.

Run v1 và v2 thành công và được giữ lại. Khi xem ảnh depth mẫu của v1, thấy thiếu thang màu/đơn vị; bổ sung thang 0–80 m và chú giải missing ở v2. Sau khi thêm test biên và code snapshot, chạy v3 trên source cuối. Đã xem trực tiếp histogram và ảnh depth mẫu có thang màu.

## 4. Kết quả EDA của run v3

| Hạng mục | Kết quả |
|---|---:|
| Cặp train / drive train | 7.976 / 28 |
| RGB/depth `1242×375` | 7.891 cặp |
| RGB/depth `1224×370` | 85 cặp |
| Tổng pixel depth | 3.713.728.050 |
| Valid pixel (`raw > 0`) | 581.382.096 (15,6549%) |
| Pixel thiếu depth (`raw = 0`) | 3.132.345.954 |
| Min / p50 / p95 / max depth | 2,02344 / 12,09375 / 44,48047 / 88,41406 m |
| Trùng sample / drive giữa train và test | 0 / 0 |
| File input có hash trước/sau khớp | 15.957 |
| Artifact được xác nhận checksum | 30 |
| Notebook | 7/7 code cell, 0 lỗi |

Kiểm tra độc lập: inventory ID bằng toàn bộ ID manifest train và không giao test ID; tổng valid + zero bằng tổng pixel; tổng histogram bằng valid pixel; các bảng depth per image cộng lại đúng summary. `inputs_before.json` bằng `inputs_after.json`, report reader xác thực artifact checksums. Chín file trong code snapshot có hash khớp source hiện tại; environment và executed notebook được lưu riêng. Thời gian EDA v3 khoảng 42,042 giây (không kể notebook). Đây là EDA mô tả, không phải metric dự đoán của model.

Bằng chứng local: [report](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/report.html), [summary](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/summary.json), [integrity](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/integrity_report.json), [notebook executed](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/notebooks/eda_kitti_dataset.ipynb), [notebook execution](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/notebook_execution.json), [environment](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/environment.json), [source snapshot](../../../src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-v3-20261221/code_snapshot.json).

## 5. Giới hạn và bàn giao

Không sử dụng ảnh/depth test để tính EDA. Calibration được xác thực cấu trúc nhưng không tính metric camera. Không thực hiện preprocessing, training hoặc final test. Source/manifest không đổi; artifact nằm trong `artifacts/` bị gitignore nên phải chia sẻ riêng khi bàn giao. Thay đổi còn trong working tree trên branch nêu trên, chưa commit/push.
