# 🔍 Code Base Audit · Lab 1

![Lab 1](https://img.shields.io/badge/Computer%20Vision-Lab%201-16324F?style=for-the-badge)![code audit](https://img.shields.io/badge/type-code%20audit-B60205?style=for-the-badge)![cells](https://img.shields.io/badge/cells-18%20code%20%C2%B7%2010%20markdown-6E40C9?style=for-the-badge)![modules](https://img.shields.io/badge/modules-8%20%C2%B7%20786%20d%C3%B2ng-1F6FEB?style=for-the-badge)![pytest](https://img.shields.io/badge/tests-78%20passed-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

**Đối chiếu notebook ↔ mã nguồn: mỗi cell output của** [`notebook_lab1.ipynb`](../../../../../src/lab/lab_1/notebook/notebook_lab1.ipynb) **do file** `.py` **nào sinh ra và nó làm gì**

---

## 📌 Phạm vi & phương pháp

| Hạng mục            | Nội dung                                                                                          |
| ------------------- | ------------------------------------------------------------------------------------------------- |
| Đối tượng audit     | [`src/lab/lab_1`](../../../../../src/lab/lab_1) (config · src · notebook · \_\_tests\_\_)          |
| Notebook nguồn      | [`src/lab/lab_1/notebook/notebook_lab1.ipynb`](../../../../../src/lab/lab_1/notebook/notebook_lab1.ipynb) — 28 cell: 10 Markdown (M01–M10) + 18 Code (C01–C18) |
| Trạng thái thực thi | Chạy sạch kernel `cv-lab1`, `execution_count` 1 → 18 liên tục, **0 cell lỗi**                     |
| Cách quy chiếu      | Mỗi cell output được gắn neo `#cell-Cxx`; ánh xạ sang hàm trong file `.py` tương ứng              |
| Kết quả kiểm thử    | `78 tests collected` khi chạy `pytest lab_1` từ thư mục `src/lab`                                 |

---

## 1. Bản đồ cell code → output

Ký hiệu output: `image` = hình ảnh/plot, `html` = bảng HTML có style, `stream` = văn bản in ra, `exec` = thứ tự thực thi.

| Cell  | exec | Output                        | Dòng đầu của cell                                                             | Neo            |
| ----- | ---- | ----------------------------- | ----------------------------------------------------------------------------- | -------------- |
| `C01` | 1    | stream                        | `import sys` · khai báo đường dẫn import package                              | [↗](#cell-C01) |
| `C02` | 2    | html                          | `from datetime import datetime` · import paths/settings/figures/tables        | [↗](#cell-C02) |
| `C03` | 3    | stream                        | `if not paths.INPUT_FILE.is_file() ...` · đọc ảnh bằng Pillow + OpenCV        | [↗](#cell-C03) |
| `C04` | 4    | image · html                  | `rgb, rgba = pixels.normalize(...)`                                           | [↗](#cell-C04) |
| `C05` | 5    | stream                        | `destination = paths.OUTPUT_ROOT.resolve()` · tạo `run_dir`                   | [↗](#cell-C05) |
| `C06` | 6    | html · stream · image         | `result_columns = [...]` · xuất ảnh chuẩn hóa đa định dạng + đọc lại          | [↗](#cell-C06) |
| `C07` | 7    | stream                        | `gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)` · HSV, CIELAB                  | [↗](#cell-C07) |
| `C08` | 8    | image · image · stream · html | `figure = figures.grid([...])` · trực quan 3 không gian màu                   | [↗](#cell-C08) |
| `C09` | 9    | image · html                  | `box = geometry.fraction_box(size, cfg.ROI_FRACTIONS)`                        | [↗](#cell-C09) |
| `C10` | 10   | image · html                  | `ratio_items = []` · cắt theo `cfg.CROP_RATIOS`                               | [↗](#cell-C10) |
| `C11` | 11   | html · html · html · stream   | `keep_rows = []` · keep · anchor · scan toàn bộ tỷ lệ                         | [↗](#cell-C11) |
| `C12` | 12   | image · html                  | `scale_items = []` · resize theo `cfg.RESIZE_SCALES`                          | [↗](#cell-C12) |
| `C13` | 13   | image · html                  | `frame_items = []` · resize `fit` / `cover`                                   | [↗](#cell-C13) |
| `C14` | 14   | stream · image                | `method = cv2.INTER_AREA if ...` · so sánh nội suy thủ công                   | [↗](#cell-C14) |
| `C15` | 15   | image · stream                | `annotated = drawing.annotate(canvas, ...)`                                   | [↗](#cell-C15) |
| `C16` | 16   | html · stream                 | `final_rows = export.export_variants(annotated, run_dir, "annotated", specs)` | [↗](#cell-C16) |
| `C17` | 17   | image · stream                | `reloaded_items = [...]` · đọc lại từ đĩa để đối chiếu                        | [↗](#cell-C17) |
| `C18` | 18   | html                          | `summary_columns = [...]` · bảng tổng kết yêu cầu đề bài                      | [↗](#cell-C18) |

---

## 2. Audit chi tiết từng cell

### 🔧 C01 · Môi trường kernel

| Thuộc tính         | Giá trị                                                                        |
| ------------------ | ------------------------------------------------------------------------------ |
| File .py liên quan | không có (cell thuần môi trường)                                               |
| Hàm / API chính    | `sys`, `platform`, `cv2.__version__`, `PIL.__version__`, `numpy.__version__`   |
| Output             | stream: phiên bản Python, OpenCV, Pillow, NumPy của kernel `cv-lab1`           |
| Làm gì (ngắn)      | In môi trường chạy để chứng minh yêu cầu “cài OpenCV + Pillow” đúng phiên bản. |
| Ghi chú audit      | Không phụ thuộc package lab; nếu kernel sai thì mọi cell sau lệch phiên bản.   |

### 📦 C02 · Import & bảng thông tin phiên chạy

| Thuộc tính         | Giá trị                                                                                                 |
| ------------------ | ------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`config/paths.py`](../../../../../src/lab/lab_1/config/paths.py), [`config/settings.py`](../../../../../src/lab/lab_1/config/settings.py), [`src/figures.py`](../../../../../src/lab/lab_1/src/figures.py), [`src/html_visualize/tables.py`](../../../../../src/lab/lab_1/src/html_visualize/tables.py) |
| Hàm / API chính    | `paths.INPUT_FILE`, `paths.NOTEBOOK_FILE`, `paths.OUTPUT_ROOT`, `tables.render_table`, `datetime.now()` |
| Output             | html: bảng thông tin đường dẫn & thời điểm chạy                                                         |
| Làm gì (ngắn)      | Nạp cấu hình, kiểm tra đường dẫn tồn tại và hiển thị bảng “phiên chạy” có style `.lab1-table`.          |
| Ghi chú audit      | `OUTPUT_ROOT` đọc biến môi trường `LAB1_OUTPUT_ROOT`, mặc định `src/lab/lab_1/output`.                  |

### 🖼️ C03 · Đọc ảnh gốc (Pillow + OpenCV)

| Thuộc tính         | Giá trị                                                                                                          |
| ------------------ | ---------------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`config/paths.py`](../../../../../src/lab/lab_1/config/paths.py) (chỉ đường dẫn)                               |
| Hàm / API chính    | `Image.open`, `ImageOps.exif_transpose`, `source.getexif().get(274, 1)`, `cv2.imread(..., cv2.IMREAD_UNCHANGED)` |
| Output             | stream: format/mode/size + orientation của Pillow, shape/dtype của OpenCV                                        |
| Làm gì (ngắn)      | Đọc ảnh bằng 2 thư viện, ghi nhận metadata và hướng EXIF; raise `FileNotFoundError` nếu thiếu/rỗng.              |
| Ghi chú audit      | Đây là điểm bảo vệ đầu vào duy nhất; ảnh gốc nằm ở [`.data/lab/lab1/computer_vision_image.png`](../../../../../.data/lab/lab1/computer_vision_image.png). |

### 🎨 C04 · Chuẩn hóa pixel

| Thuộc tính         | Giá trị                                                                                                              |
| ------------------ | -------------------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/processing/pixels.py`](../../../../../src/lab/lab_1/src/processing/pixels.py)                                  |
| Hàm / API chính    | `pixels.normalize(raw, orientation, matte)` → `_to_8bit`, `_apply_orientation`, `cv2.cvtColor(BGR2RGB)`, blend alpha |
| Output             | image: ảnh RGB sau chuẩn hóa · html: bảng thống kê pixel                                                             |
| Làm gì (ngắn)      | Chuyển mọi kiểu đầu vào (8/16-bit, float, gray, BGR, RGBA) về RGB uint8, áp EXIF, blend alpha lên nền trắng.         |
| Ghi chú audit      | Kiểm chứng bởi [`test_pixels.py`](../../../../../src/lab/lab_1/src/__tests__/test_pixels.py) (12 test): thứ tự kênh, 16→8 bit, orientation 1–8, RGBA matte, MAE. |

### 📁 C05 · Tạo thư mục kết quả

| Thuộc tính         | Giá trị                                                                                                  |
| ------------------ | -------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`config/paths.py`](../../../../../src/lab/lab_1/config/paths.py)                                        |
| Hàm / API chính    | `paths.OUTPUT_ROOT.resolve()`, `datetime(...).strftime(...)`, `Path.mkdir(parents=True, exist_ok=False)` |
| Output             | stream: đường dẫn `run_dir` dạng `output/YYYYMMDD_HHMMSS_micro`                                          |
| Làm gì (ngắn)      | Tạo một thư mục chạy riêng cho mỗi lần execute notebook để không ghi đè kết quả cũ.                      |
| Ghi chú audit      | Hiện chỉ giữ 1 lần chạy trong [`src/lab/lab_1/output/`](../../../../../src/lab/lab_1/output); thư mục đó chứa 67 tệp. |

### 💾 C06 · Xuất ảnh chuẩn hóa đa định dạng

| Thuộc tính         | Giá trị                                                                                                                                                                                                             |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/export.py`](../../../../../src/lab/lab_1/src/export.py), [`src/html_visualize/tables.py`](../../../../../src/lab/lab_1/src/html_visualize/tables.py), [`src/figures.py`](../../../../../src/lab/lab_1/src/figures.py), [`config/settings.py`](../../../../../src/lab/lab_1/config/settings.py) |
| Hàm / API chính    | `export.export_variants(rgb, run_dir, "normalized", specs)`; bên trong: `discover_formats`, `_prepare`, `_write_pillow`, `_write_opencv`, `verify_image`; `tables.render_table`, `tables.summarize`, `figures.grid` |
| Output             | html: bảng tệp/định dạng/biến thể/writer/size/bytes/MAE/status · stream: tổng kết lượt 1 · image: crop 160×160 so sánh PNG/JPG/WebP                                                                                 |
| Làm gì (ngắn)      | Ghi ảnh ra mọi định dạng khả dụng (lossless + JPEG/WebP), đọc lại và tính MAE, rồi trực quan vùng chi tiết.                                                                                                         |
| Ghi chú audit      | `FORMAT_EXTENSIONS` ở [`settings.py`](../../../../../src/lab/lab_1/config/settings.py) quyết định danh sách; định dạng không ghi được sẽ báo SKIP/UNVERIFIED chứ không FAIL. |

### 🌈 C07 · Chuyển không gian màu

| Thuộc tính         | Giá trị                                                                                                 |
| ------------------ | ------------------------------------------------------------------------------------------------------- |
| File .py liên quan | không (phép toán dạy học hiện trực tiếp trong notebook)                                                 |
| Hàm / API chính    | `cv2.cvtColor` với `RGB2GRAY`, `RGB2HSV`, `RGB2LAB`; chiều ngược `HSV2RGB`, `LAB2RGB`                   |
| Output             | stream: MAE tái tạo của HSV và LAB so với RGB gốc                                                       |
| Làm gì (ngắn)      | Tách 3 biểu diễn màu, chuyển ngược lại và đo sai số làm tròn.                                           |
| Ghi chú audit      | Đúng theo nguyên tắc “notebook điều phối, module xử lý”: phép biến đổi 1 dòng để nguyên trong notebook. |

### 📊 C08 · Trực quan 3 không gian màu

| Thuộc tính         | Giá trị                                                                               |
| ------------------ | ------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/figures.py`](../../../../../src/lab/lab_1/src/figures.py), [`src/html_visualize/tables.py`](../../../../../src/lab/lab_1/src/html_visualize/tables.py) |
| Hàm / API chính    | `figures.grid([...], ncols=..)`, `display`, `plt.close`, `tables.render_table`        |
| Output             | image ×2: lưới ảnh kênh gốc và lưới kênh HSV/LAB tách riêng · stream · html           |
| Làm gì (ngắn)      | Hiển thị từng kênh của Gray/HSV/LAB cạnh ảnh gốc để thấy ý nghĩa kênh.                |
| Ghi chú audit      | `figures.grid` trả về figure Matplotlib; cell luôn `plt.close` để tránh rò rỉ bộ nhớ. |

### ✂️ C09 · Cắt vùng ROI theo tỷ phần

| Thuộc tính         | Giá trị                                                                                                                |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/processing/geometry.py`](../../../../../src/lab/lab_1/src/processing/geometry.py), [`config/settings.py`](../../../../../src/lab/lab_1/config/settings.py) (`ROI_FRACTIONS`), [`src/figures.py`](../../../../../src/lab/lab_1/src/figures.py), [`src/html_visualize/tables.py`](../../../../../src/lab/lab_1/src/html_visualize/tables.py) |
| Hàm / API chính    | `geometry.fraction_box(size, fractions)`, `geometry.draw_box_preview`, `figures.grid`, `tables.render_table`           |
| Output             | image: ảnh gốc + khung ROI đỏ · html: bảng biên cắt & kích thước                                                       |
| Làm gì (ngắn)      | Đổi tỷ phần (0.10, 0.20, 0.70, 0.80) thành toạ độ pixel (floor/ceil + clamp) rồi cắt.                                  |
| Ghi chú audit      | Kiểm chứng bởi [`test_geometry.py`](../../../../../src/lab/lab_1/src/__tests__/test_geometry.py) (18 test): biên chính xác, 1×1 tối thiểu, từ chối tỷ phần sai. |

### 📐 C10 · Cắt theo danh sách tỷ lệ mẫu

| Thuộc tính         | Giá trị                                                                                                                            |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/processing/geometry.py`](../../../../../src/lab/lab_1/src/processing/geometry.py) (`ratio_box`), [`config/settings.py`](../../../../../src/lab/lab_1/config/settings.py) (`CROP_RATIOS`), [`src/figures.py`](../../../../../src/lab/lab_1/src/figures.py), [`src/html_visualize/tables.py`](../../../../../src/lab/lab_1/src/html_visualize/tables.py) |
| Hàm / API chính    | `geometry.ratio_box(size, (p, q))` → `_reduce` bằng `math.gcd`, `k_max = min(W//p, H//q)`                                          |
| Output             | image: lưới 3×3 tối đa 9 vùng cắt · html: bảng ratio/box/size/status                                                               |
| Làm gì (ngắn)      | Với mỗi tỷ lệ p:q, cắt vùng lớn nhất đúng tỷ lệ (tâm) và báo SKIP nếu tỷ lệ lớn hơn ảnh.                                           |
| Ghi chú audit      | Kích thước luôn thoả `w·q == h·p`; tỷ lệ mẫu được tối giản bằng gcd trước khi tính.                                                |

### 🧭 C11 · Keep · Anchor · Quét toàn tỷ lệ

| Thuộc tính         | Giá trị                                                                                                           |
| ------------------ | ----------------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/processing/geometry.py`](../../../../../src/lab/lab_1/src/processing/geometry.py), [`config/settings.py`](../../../../../src/lab/lab_1/config/settings.py) (`CROP_KEEPS`, `ANCHORS`, `MAIN_RATIO`, `SCAN_ALL_RATIOS`) |
| Hàm / API chính    | `ratio_box(size, MAIN_RATIO, keep=...)`, `ratio_box(..., anchor=(ax, ay))`, `scan_ratios(rgb)` → `iter_ratios`    |
| Output             | html ×3: mức giữ lại 16:9 · điểm neo 16:9 · độ phủ duyệt toàn bộ tỷ lệ · stream: số liệu quét                     |
| Làm gì (ngắn)      | Kiểm tra tính chất hình học của `ratio_box` trên nhiều tham số và brute-force mọi cặp (p, q) nguyên tố cùng nhau. |
| Ghi chú audit      | Quét toàn tỷ lệ là O(W·H) lần gcd → chậm nhất notebook; bật/tắt bằng `SCAN_ALL_RATIOS`.                           |

### 🔍 C12 · Resize theo hệ số

| Thuộc tính         | Giá trị                                                                                         |
| ------------------ | ----------------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/processing/geometry.py`](../../../../../src/lab/lab_1/src/processing/geometry.py) (`resize_scaled`), [`config/settings.py`](../../../../../src/lab/lab_1/config/settings.py) (`RESIZE_SCALES`) |
| Hàm / API chính    | `resize_scaled(rgb, scale)` → tự chọn `cv2.INTER_AREA` (thu nhỏ) hoặc `INTER_LINEAR` (phóng to) |
| Output             | image: lưới các mức 0.25 · 0.50 · 0.75 · 1.00 · 1.50 · 2.00 · html: bảng scale → W×H            |
| Làm gì (ngắn)      | Thu/phóng ảnh theo hệ số làm tròn, luôn giữ kích thước tối thiểu 1 pixel.                       |
| Ghi chú audit      | Hàm từ chối scale ≤ 0 hoặc NaN/inf (`math.isfinite`).                                           |

### 🖥️ C13 · Resize vào khung cố định (fit / cover)

| Thuộc tính         | Giá trị                                                                                             |
| ------------------ | --------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/processing/geometry.py`](../../../../../src/lab/lab_1/src/processing/geometry.py) (`resize_frame`), [`config/settings.py`](../../../../../src/lab/lab_1/config/settings.py) (`MAIN_SIZE`, `FALLBACK_SIZE`) |
| Hàm / API chính    | `resize_frame(rgb, size, "fit")` — pad nền trắng; `resize_frame(rgb, size, "cover")` — crop giữa    |
| Output             | image: lưới fit vs cover · html: bảng kích thước đích                                               |
| Làm gì (ngắn)      | Đưa ảnh về đúng khung 640×360 bằng hai chiến lược: giữ trọn nội dung hoặc lấp đầy khung.            |
| Ghi chú audit      | `fit` dùng `min` tỷ lệ + canvas màu `fill`; `cover` dùng `max` tỷ lệ + cắt giữa, trả bản `.copy()`. |

### 🧪 C14 · So sánh nội suy thủ công

| Thuộc tính         | Giá trị                                                                                       |
| ------------------ | --------------------------------------------------------------------------------------------- |
| File .py liên quan | không (minh hoạ trực tiếp `cv2.resize`)                                                       |
| Hàm / API chính    | `cv2.resize`, chọn `INTER_AREA` khi thu nhỏ, ngược lại `INTER_LINEAR`                         |
| Output             | stream: phương pháp được chọn & kích thước · image: so sánh cạnh nhau                         |
| Làm gì (ngắn)      | Cho thấy vì sao thu nhỏ nên dùng `INTER_AREA` (khử aliasing) và phóng to dùng `INTER_LINEAR`. |
| Ghi chú audit      | Cùng logic chọn nội suy mà `geometry.resize_scaled` / `resize_frame` dùng nội bộ.             |

### ✏️ C15 · Vẽ hình + văn bản

| Thuộc tính         | Giá trị                                                                                                                                 |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/processing/drawing.py`](../../../../../src/lab/lab_1/src/processing/drawing.py), [`config/settings.py`](../../../../../src/lab/lab_1/config/settings.py) (`DRAW_STYLE`, `TEXT`, `FONT_PATH`) |
| Hàm / API chính    | `drawing.annotate(canvas, text, style, font_path)` → `cv2.line`, `cv2.circle`, `cv2.rectangle`, `cv2.putText`, `_draw_unicode` (Pillow) |
| Output             | image: canvas đã chú thích · stream: kích thước & cấu hình dùng                                                                         |
| Làm gì (ngắn)      | Vẽ đường/thuần/tròn/chữ nhật và chữ “LAB 1 - COMPUTER VISION” có viền tương phản, mọi toạ độ scale theo kích thước canvas.              |
| Ghi chú audit      | Yêu cầu đầu vào RGB (H, W, 3); chuyển RGB↔BGR vì OpenCV dùng BGR; `FONT_PATH=None` nên nhánh Unicode không chạy.                        |

### 📤 C16 · Xuất thành phẩm & kiểm tra đọc lại

| Thuộc tính         | Giá trị                                                                                                                                      |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/export.py`](../../../../../src/lab/lab_1/src/export.py), [`src/html_visualize/tables.py`](../../../../../src/lab/lab_1/src/html_visualize/tables.py), [`config/settings.py`](../../../../../src/lab/lab_1/config/settings.py) (`JPEG_QUALITY`, `WEBP_QUALITY`) |
| Hàm / API chính    | `export.export_variants(annotated, run_dir, "annotated", specs)`, `verify_image(path, reference)`, `tables.render_table`, `tables.summarize` |
| Output             | html: bảng kết quả xuất thành phẩm · stream: tổng kết PASS/SKIP/FAIL                                                                         |
| Làm gì (ngắn)      | Ghi ảnh chú thích ra nhiều định dạng với chất lượng cấu hình, đọc lại và đối chiếu MAE với ảnh gốc trong bộ nhớ.                             |
| Ghi chú audit      | Đây là “lượt 2” của export; `final_rows` được C18 dùng lại để tổng kết yêu cầu 2.                                                            |

### 🔁 C17 · Đọc lại từ đĩa để đối chiếu

| Thuộc tính         | Giá trị                                                                                                   |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/figures.py`](../../../../../src/lab/lab_1/src/figures.py); helper `_read` cục bộ trong notebook     |
| Hàm / API chính    | `Image.open`, `np.asarray`, `figures.grid(reloaded_items, ncols=2)`                                       |
| Output             | image: annotated (bộ nhớ) cạnh annotated.png/jpg/webp đọc lại · stream: `run_dir`                         |
| Làm gì (ngắn)      | Chứng minh bằng mắt rằng tệp trên đĩa tái tạo đúng ảnh trong bộ nhớ (lossless giống hệt, lossy gần đúng). |
| Ghi chú audit      | Chỉ đọc các tệp tồn tại → không lỗi khi codec thiếu.                                                      |

### ✅ C18 · Tổng kết theo yêu cầu đề bài

| Thuộc tính         | Giá trị                                                                                                                         |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------- |
| File .py liên quan | [`src/html_visualize/tables.py`](../../../../../src/lab/lab_1/src/html_visualize/tables.py), [`src/processing/pixels.py`](../../../../../src/lab/lab_1/src/processing/pixels.py) (`mae`) |
| Hàm / API chính    | `tables.render_table`, `pixels.mae`, điều kiện `any(...)` trên `first_rows + final_rows`                                        |
| Output             | html: bảng yêu cầu / bằng chứng / kết quả (PASS–FAIL)                                                                           |
| Làm gì (ngắn)      | Đối chiếu 5 yêu cầu của đề với bằng chứng thực tế (phiên bản thư viện, PASS PNG/JPG/WebP, MAE HSV/Lab, ROI, canvas, annotated). |
| Ghi chú audit      | Kết quả dựa trên dữ liệu thật từ các cell trước, không hard-code PASS ngoài mục 1/3/4/5.                                        |

---

## 3. Audit module mã nguồn

| File                                                  | Dòng | Public API                                                                                                             | Trách nhiệm                                  | Cell dùng                   | Test                                                          |
| ----------------------------------------------------- | ---- | ---------------------------------------------------------------------------------------------------------------------- | -------------------------------------------- | --------------------------- | ------------------------------------------------------------- |
| [`config/paths.py`](../../../../../src/lab/lab_1/config/paths.py) | 8    | `LAB_DIR`, `ROOT`, `INPUT_FILE`, `NOTEBOOK_FILE`, `OUTPUT_ROOT`                                                        | Điểm duy nhất khai báo đường dẫn             | C02, C03, C05               | [`test_config.py`](../../../../../src/lab/lab_1/config/__tests__/test_config.py) |
| [`config/settings.py`](../../../../../src/lab/lab_1/config/settings.py) | 90   | `ROI_FRACTIONS`, `CROP_RATIOS`, `CROP_KEEPS`, `ANCHORS`, `MAIN_RATIO`, `MAIN_SIZE`, `FORMAT_EXTENSIONS`, `DRAW_STYLE`… | Hằng số canonical, không logic               | C04, C06, C09–C13, C15, C16 | [`test_config.py`](../../../../../src/lab/lab_1/config/__tests__/test_config.py) |
| [`src/processing/pixels.py`](../../../../../src/lab/lab_1/src/processing/pixels.py) | 69   | `normalize`, `mae`, `center_pixel`                                                                                     | Chuẩn hoá kiểu dữ liệu/kênh/hướng, đo sai số | C04, C18                    | [`test_pixels.py`](../../../../../src/lab/lab_1/src/__tests__/test_pixels.py) |
| [`src/processing/geometry.py`](../../../../../src/lab/lab_1/src/processing/geometry.py) | 130  | `fraction_box`, `ratio_box`, `iter_ratios`, `scan_ratios`, `resize_scaled`, `resize_frame`, `draw_box_preview`         | Cắt, tỷ lệ, thay đổi kích thước              | C09–C14                     | [`test_geometry.py`](../../../../../src/lab/lab_1/src/__tests__/test_geometry.py) |
| [`src/processing/drawing.py`](../../../../../src/lab/lab_1/src/processing/drawing.py) | 66   | `annotate`                                                                                                             | Vẽ hình & chữ có scale theo canvas           | C15                         | [`test_drawing.py`](../../../../../src/lab/lab_1/src/__tests__/test_drawing.py) |
| [`src/export.py`](../../../../../src/lab/lab_1/src/export.py) | 319  | `discover_formats`, `export_variants`, `verify_image`                                                                  | Ghi/đọc lại đa định dạng và xác minh         | C06, C16, C17               | [`test_export.py`](../../../../../src/lab/lab_1/src/__tests__/test_export.py) |
| [`src/figures.py`](../../../../../src/lab/lab_1/src/figures.py) | 27   | `grid`, `save_grid`                                                                                                    | Ghép lưới ảnh Matplotlib                     | C06, C08, C10, C12–C13, C17 | [`test_visuals.py`](../../../../../src/lab/lab_1/src/__tests__/test_visuals.py) |
| [`src/html_visualize/tables.py`](../../../../../src/lab/lab_1/src/html_visualize/tables.py) | 77   | `render_table`, `summarize`                                                                                            | Dựng bảng HTML có theme, tổng kết trạng thái | C02, C06, C08–C13, C16, C18 | [`test_visuals.py`](../../../../../src/lab/lab_1/src/__tests__/test_visuals.py) |

**Tổng:** 8 module Python · 786 dòng (chưa kể [`theme.css`](../../../../../src/lab/lab_1/src/html_visualize/theme.css) và các `__init__.py` rỗng). Mọi module đều “import không side effect”.

---

## 4. Audit kiểm thử

| Tệp test                                                                               | Số test function | Tầng được kiểm   | Phạm vi chính                                                         |
| -------------------------------------------------------------------------------------- | ---------------- | ---------------- | --------------------------------------------------------------------- |
| [`config/__tests__/test_config.py`](../../../../../src/lab/lab_1/config/__tests__/test_config.py) | 12               | config           | Đường dẫn tồn tại, hằng số hợp lệ, import sạch từ thư mục khác        |
| [`src/__tests__/test_pixels.py`](../../../../../src/lab/lab_1/src/__tests__/test_pixels.py) | 12               | processing       | Kênh, bit depth, orientation, RGBA, MAE, center pixel                 |
| [`src/__tests__/test_geometry.py`](../../../../../src/lab/lab_1/src/__tests__/test_geometry.py) | 18               | processing       | fraction/ratio box, keep/anchor, scan, resize, lỗi đầu vào            |
| [`src/__tests__/test_drawing.py`](../../../../../src/lab/lab_1/src/__tests__/test_drawing.py) | 4                | processing       | Bảo toàn đầu vào, scale, chữ viền, lỗi canvas                         |
| [`src/__tests__/test_export.py`](../../../../../src/lab/lab_1/src/__tests__/test_export.py) | 10               | export           | Discover, round-trip lossless/lossy, 1-bit, grayscale, PASS/SKIP/FAIL |
| [`src/__tests__/test_visuals.py`](../../../../../src/lab/lab_1/src/__tests__/test_visuals.py) | 9                | figures · tables | Lưới rỗng/đầy đủ, escape HTML, class theo trạng thái, summarize       |
| [`notebook/__tests__/test_notebook.py`](../../../../../src/lab/lab_1/notebook/__tests__/test_notebook.py) | 9                | notebook         | Cấu trúc cell, thứ tự code, output đã lưu, không lỗi                  |
| [`notebook/__tests__/test_run_notebook.py`](../../../../../src/lab/lab_1/notebook/__tests__/test_run_notebook.py) | 1                | notebook         | Chạy sạch kernel đầu–cuối bằng `nbclient`                             |
| [`__tests__/test_lab1_flow.py`](../../../../../src/lab/lab_1/__tests__/test_lab1_flow.py) | 2                | end-to-end       | Artifact đầy đủ, không ghi vào vùng dữ liệu gốc                       |

**Tổng:** 77 hàm `test_*` → `78 tests collected` (1 hàm được parametrize). Chạy: `cd src/lab && python -m pytest lab_1`.

---

## 5. Audit artifact sinh ra

| Nhóm tệp                | Gốc tên                        | Sinh bởi                | Ghi chú                            |
| ----------------------- | ------------------------------ | ----------------------- | ---------------------------------- |
| Ảnh chuẩn hóa           | `normalized.*`                 | C06 · `export_variants` | Mọi định dạng lossless + JPEG/WebP |
| Ảnh chuẩn hóa lossless  | `normalized_lossless.*`        | C06 · `export_variants` | Chỉ định dạng không mất dữ liệu    |
| Ảnh thành phẩm          | `annotated.*`                  | C16 · `export_variants` | Ảnh đã vẽ hình + chữ               |
| Ảnh thành phẩm lossless | `annotated_lossless.*`         | C16 · `export_variants` | Đối chứng MAE = 0                  |
| Kênh màu                | `gray.*`, `hsv_lab_channels.*` | C07–C08                 | Trực quan không gian màu           |
| Canvas                  | `canvas.*`                     | C12–C13                 | Khung 640×360 sau resize fit       |

**Đo thực tế:** [`src/lab/lab_1/output/`](../../../../../src/lab/lab_1/output) chỉ còn 1 thư mục chạy ([`20261219_011038_314445/`](../../../../../src/lab/lab_1/output/20261219_011038_314445)), gồm **67 tệp** ứng với **8 gốc tên** (đã .gitignore, không lẫn vào source).


![PASS](https://img.shields.io/badge/verdict-PASS-2EA44F?style=for-the-badge)![coverage](https://img.shields.io/badge/coverage-notebook%20%E2%86%94%20modules-brightgreen?style=for-the-badge)

*Audit sinh ngày 2026-12-19 · phạm vi* [`src/lab/lab_1`](../../../../../src/lab/lab_1) *· không sửa mã nguồn, chỉ đọc.*
