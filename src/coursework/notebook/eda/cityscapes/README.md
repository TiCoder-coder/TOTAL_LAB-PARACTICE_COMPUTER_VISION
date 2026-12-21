# Cityscapes — Hai notebook EDA official train

- **Motivation/Background**: Phân công yêu cầu phân tích ảnh và nhãn trong hai thư mục train gốc.
- **Purpose**: Hướng dẫn chạy và đọc hai notebook EDA Cityscapes.
- **Overview Pipeline**: CLI tạo artifacts → notebook đọc report qua facade → kiểm tra kết quả và integrity.
- **Detailed Plan**: Phạm vi, notebook, lệnh chạy, outputs và kiểm thử.
- **References**: [Config](../../../src/config/eda.yaml), [facade](../../../src/coursework_cv/presentation/notebook_api.py), [plan V2](../../../../../docs/plan/plan_before_process/coursework/eda/cityscapes/plan_cityscapes_eda_v2_advanced_gtfine.md), [plan ba mức sáng](../../../../../docs/plan/plan_before_process/coursework/eda/cityscapes/plan_cityscapes_leftimg8bit_brightness_v3.md).
- **Created**: 2026-12-21T17:23:34+07:00
- **Last Updated**: 2026-12-21T21:15:00+07:00

---

| Notebook | Nội dung |
|---|---|
| [Ảnh leftImg8bit](eda_cityscapes_leftimg8bit_train.ipynb) | Kích thước, RGB, độ sáng, ba ảnh minh họa mức thấp nhất/trung vị/cao nhất, thành phố/sequence, duplicate và ảnh mẫu. |
| [Annotation gtFine](eda_cityscapes_gtfine_train.ipynb) | Raw IDs, 19 class, pixel prevalence/occurrence, class theo ảnh và thành phố, ignore theo thành phố, class ít ảnh và gallery có chủ đích. |

Input là [ảnh train](../../../data/bronze/cityscapes/raw/leftImg8bit/train/) và [nhãn train](../../../data/bronze/cityscapes/raw/gtFine/train/). 2.975 cặp hợp lệ, một ảnh Hamburg sao chép được ghi exclusion và giữ trên đĩa. Không chọn input theo coursework manifest. 893 mẫu overlap với coursework test được ghi trong summary; thống kê này không tự dùng để fit/tuning coursework training.

Tại coursework root, dùng môi trường đã cài theo [README](../../../README.md):

```bash
source .venv/bin/activate
python -m coursework_cv --root . eda
python -m coursework_cv --root . eda --dataset cityscapes --scope official_train --run-id cityscapes-official-train-advanced-next --execute --approval cityscapes-brightness-plan-v3-vien
python scripts/execute_cityscapes_eda_notebooks.py --root . --run-id cityscapes-official-train-advanced-next
```

Lệnh đầu chỉ preview, không tạo artifacts. Khi chạy lại EDA, chọn run ID mới để giữ run cũ. Hai notebook mặc định mở run V3 `cityscapes-official-train-advanced-v3-20261221`. Khi mở notebook, chọn interpreter trong coursework/.venv; `EDA_RUN_ID` chọn report khác. Có thể chạy Jupyter từ coursework root hoặc thư mục notebook này.

Artifacts ở [data_reports](../../../artifacts/data_reports/), dưới Cityscapes/run ID, gồm report HTML chung, hai report riêng, CSV, figures, examples, checksum snapshot trước/sau. Bảng V2 gồm `gtfine/class_pixels_by_image.csv` (đủ 19 class/ảnh), `class_by_city.csv`, `ignore_by_city.csv`, `rare_class_summary.csv`; `targeted_examples.html` cho RGB/mask/overlay/ignore. V3 thêm `leftimg8bit/brightness_examples.csv`, `leftimg8bit/brightness_examples.html` và ba PNG trong `brightness_examples/`. Độ sáng được đo trên ảnh gốc theo Rec. 601; thumbnail chỉ để xem. Bản notebook có output nằm trong thư mục notebooks của run; hai notebook source giữ output rỗng để commit.

```bash
python -m pytest -q --import-mode=importlib src/__tests__/test_cityscapes_eda.py notebook/eda/cityscapes/__tests__
```

Smoke tạo dữ liệu nhỏ trong thư mục tạm, chạy hai notebook bằng hai kernel sạch. Không cần tải dữ liệu hay model; kernel cần được phép mở cổng localhost.
