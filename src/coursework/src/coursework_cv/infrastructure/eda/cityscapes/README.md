# Cityscapes — EDA adapter

- **Motivation/Background**: EDA mô tả hai thư mục official train theo owner approval.
- **Purpose**: Ghi trách nhiệm module và contract dữ liệu.
- **Overview Pipeline**: Config → inventory → decode/statistics → reports → integrity verification.
- **Detailed Plan**: Module ownership, input, outputs, execution và limitations.
- **References**: [Notebook guide](../../../../../notebook/eda/cityscapes/README.md), [mapping source](https://github.com/mcordts/cityscapesScripts/blob/9f0aa8d3fa937c42bd5f21e0180a6546f077539f/cityscapesscripts/helpers/labels.py).
- **Created**: 2026-12-21T17:23:34+07:00
- **Last Updated**: 2026-12-21T21:15:00+07:00

---

| Module | Trách nhiệm |
|---|---|
| [config.py](config.py) | Validate cố định hai root official train, output containment và config digest. |
| [inventory.py](inventory.py) | Ghép sample ID, reject symlink/ambiguous IDs, exclusion duplicate, snapshot toàn bộ train và metadata manifest. |
| [labels.py](labels.py) | Mapping raw ID thành 19 trainId/ignore trong bộ nhớ, reject unknown ID, count/coverage. |
| [image_statistics.py](image_statistics.py) | Decode RGB/label, kiểm tra shape/dtype, RGB histogram và luminance moments; chọn ba ảnh theo mean luminance và sample ID. |
| [advanced.py](advanced.py) | Class theo từng ảnh/thành phố, ignore theo thành phố, rank class ít ảnh, gallery có chủ đích và figure V2. |
| [reporting.py](reporting.py) | CSV-backed figures, HTML, mask/overlay/examples với palette chuẩn; thumbnail và gallery navy ba mức sáng. |
| [adapter.py](adapter.py) | Streaming orchestration, status, lineage, artifact hashes và đọc report có kiểm tra checksum. |

Input RGB uint8 H×W×3, labelIds uint8 H×W. Production config yêu cầu 2048×1024; fixture tests dùng config 2×2. Class proportions có hai mẫu số all/valid, occurrence theo số ảnh, ignored tách riêng. 255 và các ID ignore chính thức không tính là unknown.

CLI/facade gọi qua application port; adapter không import presentation. `execute=False` không ghi file. Chạy thật yêu cầu approval ID; run không ghi đè và failure có status FAILED. Các luồng coursework training vẫn dùng guard bảo vệ test hiện hữu. Thống kê official train được đánh dấu không dùng làm fit statistics cho coursework training.

Kiểm tra trước/sau bao gồm mọi file dữ liệu trong hai root train, bỏ `.DS_Store`, cùng hai CSV manifest nếu tồn tại. JSON/auxiliary annotations được inventory và hash; kiểm tra nội dung semantic tập trung vào labelIds. Không thực hiện near-duplicate/perceptual search hoặc preprocessing Silver/Gold.

Ba ảnh leftImg8bit được chọn sau khi đo mean luminance Rec. 601 trên toàn bộ RGB train: phần tử đầu, trung vị theo thứ hạng `(N−1)//2` và cuối khi sắp theo `(brightness_mean, sample_id)`. Adapter lưu bảng, ba thumbnail và gallery trong run mới; việc resize không ảnh hưởng thống kê trên ảnh gốc.
