# EDA — log chuẩn bị tài liệu và test bàn giao

- **Date**: 2026-12-21 (Asia/Ho_Chi_Minh)
- **Branch**: `coursework.EDA.v1.Vien21122026`
- **Approval**: Owner duyệt phương án sửa test EDA cấp chung và README trước khi bàn giao Nhật.

## Phạm vi và thay đổi

- Thay contract test `notebook/eda/__tests__/test_notebook_contract.py` vốn trỏ tới notebook không tồn tại bằng contract cho ba notebook hiện có: Cityscapes RGB, Cityscapes gtFine và KITTI depth. Kiểm tra cấu trúc, header, kernel, facade đọc report, không gọi tác vụ nặng và source không có output.
- Bỏ smoke test cấp chung trỏ tới notebook không tồn tại. Giữ thư mục test cấp chung; smoke thực thi tiếp tục dùng test riêng của Cityscapes và KITTI.
- Cập nhật README gốc về trạng thái EDA, README test EDA, danh mục log và số notebook hiện tại. Giữ phần tóm tắt ngày 19–20/12 dưới nhãn lịch sử, bổ sung EDA ngày 21/12.
- Không sửa dữ liệu, thuật toán EDA hay artifact đã chạy.

## Kiểm chứng

Tại `src/coursework`:

```bash
MPLCONFIGDIR=/private/tmp/cityscapes-mpl EDA_RUN_ID=kitti-coursework-train-full53-v1-20261221 .venv/bin/python -m pytest notebook/eda/__tests__ notebook/eda/cityscapes/__tests__ notebook/eda/kitti/__tests__ -q --tb=short --import-mode=importlib
```

Kết quả: **16 passed**, gồm smoke cho cả Cityscapes và KITTI. Ruff check/format, `git diff --check` và link local trong ba README đã kiểm đều đạt. Artifact nằm trong thư mục gitignored; commit/push và chia sẻ artifact Drive là các bước bàn giao riêng.
