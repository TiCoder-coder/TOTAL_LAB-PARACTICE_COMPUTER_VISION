# Lab 1 · Kế hoạch triển khai chi tiết với OpenCV và Pillow

**COMPUTER_VISION · Plan Detail V1.0 · 18/12/2026**

**Mục tiêu.** Mở `notebook/notebook_lab1.ipynb`, chọn kernel Lab 1 và chạy từ đầu đến cuối. Người đọc nhìn thấy ảnh đầu vào, các phép biến đổi, bảng so sánh có màu và thành phẩm đã được đọc lại từ ổ đĩa. Các phép toán cơ bản vẫn hiện rõ trong bài làm để sinh viên có thể giải thích từng bước.

**Căn cứ.** Kế thừa P00–P08 của `plan_overview_lab1.md` V1.0 và cây thư mục do người dùng cung cấp lúc 21:47:42 ngày 18/12/2026. Tên notebook chính thức là `notebook_lab1.ipynb`. Các tệp ghi “Thêm” dưới đây là đề xuất cho lần triển khai tiếp theo. Nội dung notebook, README và thuộc tính ảnh trên máy Mac cần được kiểm tra trước khi sửa.

[01. Phạm vi](#scope) · [02. Kiến trúc](#architecture) · [03. Danh mục tệp](#files) · [04. Cấu hình](#config) · [05. Môi trường và import](#setup) · [06. Hàm xử lý](#functions) · [07. Bảng HTML](#html) · [08. Notebook](#notebook) · [09. Đầu ra](#outputs) · [10. Kiểm thử](#tests) · [11. Thứ tự triển khai](#delivery) · [12. Tra cứu](#refs)

**Đọc nhanh khi bắt tay vào làm.** Mở [danh mục tệp](#files) để biết cần tạo gì, [kịch bản notebook](#notebook) để biết gọi ở đâu và [thứ tự triển khai](#delivery) để biết nên làm bước nào trước. Nếu chỉ cần chạy kiểm thử, dùng các lệnh ở [mục 10.4](#testcommands).

<a id="scope"></a>

## 01. Phạm vi và quyết định theo 5W1H

| Câu hỏi | Quyết định triển khai |
|---|---|
| **What · Làm gì?** | Tổ chức Lab 1 quanh một ảnh PNG. Thực hiện đọc, hiển thị, xuất nhiều định dạng, chuyển màu, crop, resize, vẽ hình và ghi chữ. |
| **Why · Vì sao chia như vậy?** | Giữ các lệnh cốt lõi của bài học ngay trong notebook. Gom phần nhiều nhánh, lặp lại hoặc cần kiểm thử riêng vào các tệp Python nhỏ. |
| **Who · Ai sử dụng?** | Sinh viên chỉnh tham số, chọn vùng ảnh, chạy và viết nhận xét. Người chấm có thể đọc notebook theo thứ tự, chạy lại và đối chiếu tệp kết quả. |
| **Where · Ở đâu?** | Mã và notebook đặt dưới `src/lab/lab_1`. Dữ liệu gốc ở `.data/lab/lab1`. Mỗi lượt chạy có một thư mục kết quả riêng. |
| **When · Theo thứ tự nào?** | Xây dựng từ cấu hình và import đến đọc ảnh, các phép xử lý và bảng HTML. Khi chạy bài, giữ thứ tự P00–P08 của bản Overview. |
| **How · Gọi thế nào?** | Notebook import gói `lab_1`, đọc ảnh trực tiếp một lần bằng mỗi thư viện, truyền mảng vào hàm xử lý, nhận kết quả và trình bày bằng Matplotlib hoặc HTML. |

### 1.1. Đường dẫn cần phân biệt

**Thư mục dự án, ký hiệu `ROOT`**

```text
/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&PRACTICE_COMPUTER_VISION
```

**Thư mục kiến trúc chính, ký hiệu `LAB_DIR`**

```text
/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&PRACTICE_COMPUTER_VISION/src/lab/lab_1
```

| Thành phần | Vị trí tính từ `ROOT` | Quyền sử dụng trong Lab 1 |
|---|---|---|
| Ảnh duy nhất | `.data/lab/lab1/computer_vision_image.png` | Chỉ đọc. Giữ nguyên tên, dữ liệu, độ sâu và vị trí. |
| Notebook có sẵn | `src/lab/lab_1/notebook/notebook_lab1.ipynb` | Chỉnh đúng tệp sau khi kiểm tra nội dung. Không tạo thêm notebook song song. |
| Python và kernel | `.venv-lab1` | Dùng lại môi trường từ Overview nếu đã tạo. |
| Đầu ra đề xuất | `lab1_outputs/<run_id>/` | Tạo mới theo từng lần chạy. Tránh ghi vào cây mã hoặc thư mục ảnh gốc. |

Lưu ý hai tên khác nhau trong đường dẫn. Phần dữ liệu dùng `lab1`, phần mã dùng `lab_1`. Dấu `&` thuộc tên thư mục dự án. Đặt đường dẫn shell trong dấu nháy.

<a id="architecture"></a>

## 02. Kiến trúc và ranh giới công việc

### 2.1. Luồng dữ liệu

```mermaid
flowchart TD
    A["config · Đường dẫn và tham số"] --> B["Notebook · Đọc PNG"]
    B --> C["pixels · RGB chuẩn"]
    C --> D["Notebook · Gray, HSV, Lab"]
    C --> E["geometry · Crop và resize"]
    C --> F["export · Lượt đầu"]
    E --> G["drawing · Hình và chữ"]
    G --> H["export · Lượt cuối"]
    D --> I["figures · Lưới ảnh"]
    E --> I
    G --> I
    F --> J["html_visualize · Bảng đối chiếu"]
    H --> J
    I --> K["Notebook · Nhận xét"]
    J --> K
```

Sơ đồ thể hiện dữ liệu mà notebook chuyển giữa các bước. Notebook điều phối từng lời gọi. Ví dụ, `export.py` trả về các bản ghi và notebook đưa chúng vào `html_visualize`. Bộ ghi ảnh không cần biết HTML.

### 2.2. Đặt một thao tác ở đâu?

| Việc cần làm | Nơi thực hiện | Lý do |
|---|---|---|
| Kiểm tra kernel, tồn tại tệp, gọi `Image.open`, `load`, `cv2.imread`, lấy `shape`, xem pixel | Notebook | Ngắn, dễ quan sát và là nội dung người học cần trực tiếp thực hiện. |
| Hiển thị một ảnh, chuyển RGB sang Gray, HSV, Lab bằng ba lệnh `cvtColor` | Notebook | Người chấm nhìn thấy rõ đầu vào và mã chuyển đổi. |
| Cắt một ROI bằng lát cắt NumPy, đối chiếu với Pillow, resize trực tiếp về một kích thước | Notebook | Cho thấy thứ tự tọa độ và cách dùng thư viện. |
| Xử lý hướng, alpha, 16 bit, tỷ lệ chính xác, chèn viền, vẽ nhiều đối tượng | `src/processing/` | Có nhiều điều kiện và cần kiểm tra bằng dữ liệu nhỏ. |
| Dò bộ ghi, thích nghi mode, xuất ảnh và đọc lại | `src/export.py` | Dùng chung cho ảnh chuẩn hóa và thành phẩm. |
| Ghép nhiều ảnh thành lưới có nhãn | `src/figures.py` | Dùng lại ở chuyển màu, cắt, resize và đối chiếu xuất ảnh. |
| Dựng tất cả bảng kết quả có màu | `src/html_visualize/` | Cùng một kiểu hiển thị cho thông số ảnh, phép đo và trạng thái. |
| Đường dẫn, màu nền, tỷ lệ, kích thước, chất lượng nén, chữ mặc định | `config/` | Có một nơi duy nhất để thay đổi các giá trị dùng chung. |
| Mục tiêu, lý thuyết, giải thích và nhận xét | Markdown trong notebook | Giữ code gọn và giúp người đọc theo dõi mạch bài. |

**Quy tắc đơn giản hóa.** Không tạo hàm chỉ để bọc `cv2.imread`, `Image.open`, `display` hoặc một lệnh chuyển màu. Không cần lớp quản lý, trình chạy riêng, giao diện dòng lệnh hay cơ sở dữ liệu. Các module chỉ khai báo hằng số và hàm. Việc import không tự mở ảnh, tạo thư mục, chạy thử hay hiển thị kết quả.

**Quy ước trình bày.** Toàn bộ tệp Python, mã kiểm thử, cell code và CSS đều không có icon, emoji, chú thích dòng, chú thích khối hoặc docstring giải thích. Dùng tên biến và hàm có nghĩa. Đưa lời giải thích vào Markdown và README. Chuỗi hiển thị như tên cột, tên ảnh, nội dung cần vẽ và thông báo lỗi vẫn là dữ liệu cần thiết.

<a id="files"></a>

## 03. Cây thư mục đích và trách nhiệm từng tệp

Mọi đường dẫn trong mục này đều tính từ `LAB_DIR`. Giữ nguyên bốn thư mục `__tests__` hiện có. Cây mã sản phẩm gồm **hai thư mục con mới trong `src/`**, tám tệp Python có logic và một tệp CSS. Các tệp `__init__.py` để trống chỉ đánh dấu gói Python.

### 3.1. Mã sản phẩm và notebook

| Đường dẫn | Thay đổi | Nội dung duy nhất cần đặt ở đây |
|---|---|---|
| `__init__.py` | Thêm | Đánh dấu package `lab_1`. |
| `config/__init__.py` | Thêm | Đánh dấu package cấu hình. |
| `config/paths.py` | Thêm | Tính đường dẫn từ vị trí tệp. Xác định nguồn, notebook và thư mục gốc của kết quả. |
| `config/settings.py` | Thêm | Giá trị mặc định cho màu, crop, resize, xuất tệp, hình và chữ. |
| `notebook/notebook_lab1.ipynb` | Cập nhật | Lệnh đơn giản, điều phối, Markdown, ảnh và bảng HTML. |
| `src/__init__.py` | Thêm | Đánh dấu phần mã của riêng Lab 1. |
| `src/processing/__init__.py` | Thêm | Đánh dấu nhóm biến đổi ảnh. |
| `src/processing/pixels.py` | Thêm | Chuẩn hóa mảng và tính sai số pixel. |
| `src/processing/geometry.py` | Thêm | Tọa độ ROI, khung theo tỷ lệ, duyệt tỷ lệ và resize có điều kiện. |
| `src/processing/drawing.py` | Thêm | Vẽ hình, đặt chữ, kiểm tra biên và màu. |
| `src/export.py` | Thêm | Chọn bộ ghi, xuất từng biến thể, xác minh tệp và báo trạng thái. |
| `src/figures.py` | Thêm | Tạo lưới Matplotlib từ các ảnh và kênh màu. |
| `src/html_visualize/__init__.py` | Thêm | Đánh dấu nhóm trình bày bảng. |
| `src/html_visualize/tables.py` | Thêm | Dựng HTML từ danh sách bản ghi, tạo tiêu đề, hàng và ô trạng thái. |
| `src/html_visualize/theme.css` | Thêm | Kiểu chữ, màu, khoảng cách và cuộn ngang của riêng bảng Lab 1. |

### 3.2. Kiểm thử trong bốn thư mục sẵn có

| Đường dẫn tệp cần thêm | Trách nhiệm |
|---|---|
| `config/__tests__/test_config.py` | Đường dẫn, kiểu dữ liệu, giới hạn tham số và sự độc lập với thư mục khởi động. |
| `src/__tests__/test_pixels.py` | Xám, BGR, BGRA, hướng, độ sâu và sai số. |
| `src/__tests__/test_geometry.py` | Biên ROI, tỷ lệ, vị trí neo, số lượng tỷ lệ, chèn viền và phủ kín. |
| `src/__tests__/test_drawing.py` | Hình, chữ, màu, kích thước và bảo toàn ảnh đầu vào. |
| `src/__tests__/test_export.py` | Bộ ghi, đọc lại, nén, tên tệp và lỗi từng định dạng. |
| `src/__tests__/test_visuals.py` | Bảng HTML, CSS và hình Matplotlib. |
| `notebook/__tests__/test_notebook.py` | Đọc cấu trúc notebook, kiểm tra Markdown, cú pháp và quy ước code. |
| `notebook/__tests__/test_run_notebook.py` | Chạy notebook bằng kernel sạch với PNG thật, kiểm tra đầu ra trong vùng tạm. |
| `__tests__/test_lab1_flow.py` | Kiểm tra xuyên suốt các module bằng ảnh nhỏ tạo trong bộ nhớ. |

### 3.3. README và tệp hiện có

| Tệp | Nội dung cần rà soát hoặc bổ sung |
|---|---|
| `README.md` | Mục tiêu, vị trí ảnh, lệnh cài, mở notebook, chạy test và tìm đầu ra. |
| `config/README.md` | Bảng tham số, đơn vị, giá trị mặc định và phân biệt `lab1` với `lab_1`. |
| `src/README.md` | Các hàm dùng từ notebook, quy ước RGB, kích thước và ví dụ đầu vào. |
| `notebook/README.md` | Thứ tự cell, chọn kernel, chạy lại và cách đọc các trạng thái. |
| `__tests__/README.md`, `config/__tests__/README.md`, `src/__tests__/README.md` | Phạm vi từng nhóm test và lệnh chạy riêng. |
| `notebook/__tests__/README.md` | Đề xuất thêm hướng dẫn phân biệt kiểm tra cấu trúc với chạy thật. |

Giữ các tệp `.gitkeep` hiện có trong `__tests__/`, `config/__tests__/`, `src/__tests__/` và `notebook/__tests__/`. Trước khi cập nhật README hoặc notebook, đọc nội dung hiện tại và giữ phần còn đúng. Không thay thế hàng loạt, di chuyển dữ liệu hoặc đổi tên tệp trên cơ sở cây thư mục.


<a id="config"></a>

## 04. Cấu hình dùng chung

### 4.1. `config/paths.py`

Các đường dẫn sau được tính khi import. Đoạn mã minh họa cách suy ra thư mục dự án từ đúng độ sâu của `config/paths.py`.

```python
import os
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[1]
ROOT = LAB_DIR.parents[2]
INPUT_FILE = ROOT / ".data" / "lab" / "lab1" / "computer_vision_image.png"
NOTEBOOK_FILE = LAB_DIR / "notebook" / "notebook_lab1.ipynb"
OUTPUT_ROOT = Path(os.environ.get("LAB1_OUTPUT_ROOT", ROOT / "lab1_outputs")).expanduser().resolve()
```

- Từ tệp cấu hình đi lên một cấp là `config`, hai cấp là `lab_1`. Từ `lab_1` đi lên lần lượt qua `lab`, `src` và `ROOT`.
- Chỉ test chạy notebook cần đặt `LAB1_OUTPUT_ROOT` tới một đường dẫn tạm tuyệt đối trước khi kernel mới import cấu hình. Lần chạy bình thường dùng `ROOT / "lab1_outputs"`.
- Đường dẫn ảnh cố định trong cấu hình. Chỉ notebook mở ảnh thật. Kiểm tra tồn tại và quyền đọc ngay trước khi mở để các test đơn vị vẫn chạy được khi chưa có PNG.
- Thư mục kết quả được tạo sau khi xác nhận ảnh hợp lệ. Từ chối vị trí bên trong `.data` hoặc `LAB_DIR` sau khi giải quyết đường dẫn thực. Mỗi lượt tạo thư mục chưa tồn tại với `exist_ok=False`.

### 4.2. `config/settings.py`

| Hằng số đề xuất | Giá trị ban đầu | Nơi dùng |
|---|---|---|
| `MATTE_RGB` | `(255, 255, 255)` | Ghép nền cho ảnh trong suốt và chèn viền khi resize. |
| `ROI_FRACTIONS` | `(0.10, 0.20, 0.70, 0.80)` | Biên trái, trên, phải, dưới theo tỷ phần. Thay đổi nếu ảnh thật có chủ thể ở vùng khác. |
| `CROP_RATIOS` | `1:1`, `5:4`, `4:3`, `3:2`, `16:10`, `16:9`, `2:1`, `21:9`, các tỷ lệ đảo và hai mẫu `7:5`, `37:20` | Lưu bằng cặp số nguyên. Thêm tỷ lệ gốc `(W, H)` khi đã biết kích thước. Loại tỷ lệ trùng sau rút gọn. |
| `CROP_KEEPS` | `(0.25, 0.50, 0.75, 1.00)` | Phần giữ lại theo cạnh của khung lớn nhất cùng tỷ lệ. |
| `ANCHORS` | `((0.0, 0.0), (0.5, 0.5), (1.0, 1.0))` | Trên trái, tâm, dưới phải. Có thể chọn thêm một điểm neo cho chủ thể. |
| `SCAN_ALL_RATIOS` | `True` | Duyệt từng tỷ lệ khả thi với vùng nhìn NumPy. Chỉ lưu ảnh đại diện. Khi tập dượt có thể dùng `False` và ghi rõ đã chạy mẫu. |
| `RESIZE_SCALES` | `(0.25, 0.50, 0.75, 1.00, 1.50, 2.00)` | Thu và phóng độc lập từ RGB gốc. |
| `MAIN_RATIO`, `MAIN_SIZE` | `(16, 9)`, `(640, 360)` | Khung được chọn làm thành phẩm chính. |
| `FALLBACK_RATIO`, `FALLBACK_SIZE` | `(1, 1)`, `(512, 512)` | Phương án dự phòng khi không thể cắt đúng 16:9. Cả hai kích thước đều dùng để so sánh resize. |
| `JPEG_QUALITY`, `WEBP_QUALITY` | `95`, `90` | Hai bản nén mất dữ liệu. Thử thêm WebP lossless riêng. |
| `FORMAT_EXTENSIONS` | Các đuôi ứng viên ở mục 09 | Danh sách đầu để dò OpenCV, bổ sung từ Pillow tại thời điểm chạy. |
| `TEXT`, `FONT_PATH` | `"LAB 1 - COMPUTER VISION"`, `None` | Dòng chữ mặc định dùng OpenCV. Chỉ cần phông hỗ trợ Unicode khi đổi sang tiếng Việt. |
| `DRAW_STYLE` | Các tọa độ và màu RGB ở mục 6.4 | Căn theo khung mẫu 640 × 360, độ dày 2 px, cỡ chữ 0.8. |

Các giá trị học thuật như ngưỡng màu, tỷ lệ, kích thước là cấu hình. Những gì chỉ tác động đến giao diện bảng như màu tiêu đề và khoảng cách nằm trong `theme.css`. Các kết quả thực tế như `rgb`, `W`, `H`, `run_dir` và bảng trạng thái thuộc phiên chạy.

<a id="setup"></a>

## 05. Từ Terminal đến lần import đầu tiên

### 5.1. P00–P01 · Chuẩn bị trên macOS

Chạy các khối lần lượt trong cùng Terminal. Kiểm tra đúng thư mục và đúng notebook trước khi thêm bất kỳ tệp nào.

```bash
ROOT='/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&PRACTICE_COMPUTER_VISION'
LAB="$ROOT/src/lab/lab_1"
SRC="$ROOT/.data/lab/lab1/computer_vision_image.png"
cd "$ROOT" && pwd
command -v python3
python3 --version
ls -lh "$SRC" "$LAB/notebook/notebook_lab1.ipynb"
file "$SRC"
```

Nếu chưa có `.venv-lab1`, tạo bằng Python 3. Nếu thư mục đã có nhưng thiếu script kích hoạt, kiểm tra trước khi tiếp tục. Dừng tại bất kỳ lệnh nào báo lỗi.

```bash
if [ ! -d "$ROOT/.venv-lab1" ]; then
    python3 -m venv "$ROOT/.venv-lab1"
fi
source "$ROOT/.venv-lab1/bin/activate"
python3 -c 'import sys; print(sys.executable); assert sys.prefix != sys.base_prefix'
python3 -m pip install --upgrade pip
python3 -m pip install opencv-python Pillow numpy matplotlib jupyterlab ipykernel
python3 -m pip install pytest nbformat nbclient
python3 -m pip check
python3 -c 'import cv2, PIL; print(cv2.__version__, PIL.__version__)'
jupyter kernelspec list
```

Dùng một biến thể OpenCV trong venv. Nếu đã có `cv-lab1` trỏ đúng Python của dự án, bỏ qua bước đăng ký. Lần đầu cần tạo kernel, dùng lệnh dưới đây.

```bash
python3 -m ipykernel install --prefix "$VIRTUAL_ENV" --name cv-lab1 --display-name "Python 3 (CV Lab 1)"
jupyter kernelspec list
```

Sau khi thêm các tệp ở mục 03, mở JupyterLab từ `ROOT`. Trong trình duyệt chọn đúng notebook dưới `src/lab/lab_1/notebook`. Trên VS Code có thể mở trực tiếp tệp đó và chọn cùng kernel.

```bash
cd "$ROOT" && jupyter lab
```

### 5.2. C01 · Xác định vị trí import một lần

Có hai cấp `src` trong đường dẫn. Thư mục cần đặt vào đường tìm kiếm của Python là **`ROOT/src/lab`**, nơi chứa package `lab_1`. Đoạn này chỉ đặt ở đầu notebook. Mã kiểm thử dùng thư mục khởi chạy quy định tại mục 10.

```python
import sys
from pathlib import Path

cwd = Path.cwd().resolve()
marker = Path("src/lab/lab_1/notebook/notebook_lab1.ipynb")
root = next((p for p in (cwd, *cwd.parents) if (p / marker).is_file()), None)
if root is None:
    raise FileNotFoundError("Mở notebook từ bên trong thư mục dự án COMPUTER_VISION")
package_parent = str(root / "src" / "lab")
if package_parent not in sys.path:
    sys.path.insert(0, package_parent)

from lab_1.config import paths, settings as cfg

if paths.ROOT != root:
    raise RuntimeError("Đang import lab_1 từ một dự án khác")
if Path(sys.prefix).resolve() != (root / ".venv-lab1").resolve():
    raise RuntimeError("Chọn kernel Python 3 (CV Lab 1)")
```

Cách tìm theo tệp mốc hoạt động khi kernel bắt đầu từ thư mục dự án, `lab_1` hoặc `notebook`. Nếu kernel đang ở ngoài dự án, chọn lại thư mục mở. Tránh dựa vào `__file__` trong notebook, thay đổi thư mục làm việc giữa các cell hoặc chèn lại đường import ở nhiều nơi.

### 5.3. C02 · Import theo đúng tên gọi dùng trong các cell

```python
from datetime import datetime
import cv2
import numpy as np
import PIL
import matplotlib.pyplot as plt
from IPython.display import HTML, display
from PIL import Image, ImageOps
from lab_1.src import export, figures
from lab_1.src.processing import drawing, geometry, pixels
from lab_1.src.html_visualize import tables
```

| Khi cần | Cách gọi thống nhất |
|---|---|
| Lấy đường dẫn hoặc tham số | `paths.INPUT_FILE`, `cfg.MAIN_SIZE` |
| Tính ROI và vẽ | `geometry.ratio_box(...)`, `drawing.annotate(...)` |
| Xuất file và ghép ảnh | `export.export_variants(...)`, `figures.grid(...)` |
| Trình bày bảng | `display(HTML(tables.render_table(...)))` |

Dùng cùng tiền tố `lab_1` trong test. Trong các tệp `.py`, import tường minh hoặc import tương đối bên trong gói. Tránh `from src import ...`, `import config` và `import *`. Khi thay đổi mã nguồn, khởi động lại kernel trước khi nghiệm thu.


<a id="functions"></a>

## 06. Giao diện hàm và quy tắc xử lý

Các tên dưới đây là giao diện đề xuất để viết code và test cùng một cách. Các đoạn Python trong tài liệu minh họa điểm gọi, chưa phải một notebook chạy độc lập.

### 6.1. Quy ước dữ liệu đi qua các hàm

| Tên | Kiểu và thứ tự | Điều kiện |
|---|---|---|
| `raw_cv` | Mảng gốc từ `cv2.IMREAD_UNCHANGED` | Kiểm tra khác `None`, không rỗng. Giữ nguyên để đối chiếu độ sâu. |
| `rgb` | `ndarray`, `uint8`, `(H, W, 3)` | Kênh đỏ, xanh lá, xanh lam. Đây là đầu vào chung của xử lý và hiển thị. |
| `rgba` | `(H, W, 4)` hoặc `None` | Bản màu chưa ghép nền có alpha, cùng hướng với `rgb`. Chỉ dùng khi thử giữ trong suốt. |
| `size` | `(W, H)` | Thứ tự chiều rộng trước chiều cao khi gọi Pillow, resize và tính khung. |
| `box` | `(x0, y0, x1, y1)` | Cạnh trái và trên được lấy. Cạnh phải và dưới được loại. Cắt bằng `rgb[y0:y1, x0:x1]`. |
| `rows` | `list[dict]` | Lưu số và trạng thái ở dạng dữ liệu. Chỉ chuyển thành chuỗi có định dạng ở bước trình bày. |

Mỗi hàm nhận mảng làm tham số, bảo toàn đầu vào. Hàm cần vẽ phải tạo bản sao. Các mảng trung gian giữ được đúng thứ tự màu khi rời module. Nếu dữ liệu sai kiểu, sai số kênh hoặc kích thước không hợp lệ, báo lỗi kèm thông số nhận được.

### 6.2. `src/processing/pixels.py`

| Lời gọi | Kết quả | Cách xử lý |
|---|---|---|
| `pixels.normalize(raw_cv, orientation=orientation, matte=cfg.MATTE_RGB)` | `rgb, rgba` | Nhận dữ liệu xám, BGR hoặc BGRA. Áp dụng hướng EXIF một lần, đổi màu, chuẩn hóa độ sâu và ghép nền khi có alpha. |
| `pixels.mae(reference, decoded)` | Một số thực | Yêu cầu hai mảng cùng hình dạng và cùng thang đo. Đổi sang `float32` trước khi trừ, lấy trị tuyệt đối rồi tính trung bình. |

- Dùng `ImageOps.exif_transpose` cho ảnh tham chiếu Pillow. Với OpenCV nhận dữ liệu thô, chuyển theo mã hướng gốc 1–8 kể cả các trường hợp phản chiếu. Không xoay lại ảnh Pillow đã xử lý hướng.
- Nếu ảnh 16 bit, giữ `raw_cv` và tạo bản làm việc bằng `round(value × 255 / 65535)`. Ảnh xám được nhân thành ba kênh. Ảnh bảng màu phải được giải mã thành giá trị màu trước khi so sánh.
- Với alpha, tách bản RGBA và tính `RGB = round(a × màu + (1 − a) × nền)` với `a` trong [0, 1]. Dùng cùng nền khi đối chiếu với Pillow. Nếu hai thư viện xử lý khác nhau, kiểm tra hướng, độ sâu và alpha.
- Ba lệnh Gray, HSV, Lab vẫn đặt trực tiếp trong notebook ở mục 8.3.

### 6.3. `src/processing/geometry.py`

| Lời gọi | Kết quả và quy tắc |
|---|---|
| `geometry.fraction_box(size, fractions)` | Trả bốn biên nguyên. Kiểm tra tỷ phần trong [0, 1] và thứ tự trước khi làm tròn. Làm tròn xuống biên đầu và lên biên cuối. |
| `geometry.ratio_box(size, ratio, anchor=(0.5, 0.5), keep=1.0)` | Trả khung đúng tỷ lệ hoặc `None` nếu tỷ lệ hợp lệ nhưng ảnh quá nhỏ. Đầu vào âm, bằng 0, neo ngoài miền hoặc `keep` ngoài (0, 1] gây `ValueError`. |
| `geometry.iter_ratios(size)` | Sinh lần lượt các cặp nguyên dương `(p, q)` có `p ≤ W`, `q ≤ H`, `gcd(p, q) = 1`. Không giữ danh sách tất cả các cặp. |
| `geometry.scan_ratios(rgb)` | Duyệt từng tỷ lệ, kiểm tra vùng cắt thực tế rồi trả số ứng viên, số đạt, số lỗi và vài ví dụ lỗi. |
| `geometry.resize_scaled(rgb, scale)` | Trả ảnh mới có cạnh `max(1, round(cạnh × scale))`. Chặn hệ số không hữu hạn hoặc không dương. |
| `geometry.resize_frame(rgb, size, mode, fill)` | Trả ảnh đúng `size`. Chấp nhận `"fit"` để chèn viền hoặc `"cover"` để phủ kín rồi cắt. |

**Tính khung chính xác.** Rút gọn tỷ lệ `p:q` bằng ước chung lớn nhất. Đặt `k_max = min(W // p, H // q)`. Khi `k_max ≥ 1`, lấy `k = max(1, round(keep × k_max))`, `w = k × p`, `h = k × q`. Với vị trí neo `(ax, ay)`, biên trái và trên bằng `floor((W − w) × ax)` và `floor((H − h) × ay)`. Cộng `w, h` để có hai biên còn lại.

**Duyệt toàn bộ.** Mỗi cặp tối giản sinh đúng một khung lớn nhất ở tâm. Lấy lát cắt NumPy dạng view để kiểm tra `shape`, giới hạn và `w × q = h × p`, sau đó chuyển tiếp. Vòng lặp xét tối đa `W × H` cặp trước khi lọc. Tránh sao chép từng mảng, tạo hàng triệu dòng HTML hoặc ghi hàng triệu tệp. Tách riêng ba số lượng đã duyệt, đã cắt hợp lệ và đã lưu. Nếu bị ngắt hoặc chỉ dùng mẫu, ghi rõ độ phủ còn thiếu.

**Resize.** Dùng `INTER_AREA` khi thu nhỏ, `INTER_LINEAR` hoặc `INTER_CUBIC` khi phóng. Với fit, dùng hệ số nhỏ hơn giữa hai tỷ lệ cạnh đích trên nguồn, chặn sai số làm tròn trong khung và chia đều viền. Với cover, chọn hệ số lớn hơn, làm tròn lên rồi cắt giữa. Khi dư một pixel, đặt phần dư ở phải hoặc dưới. So với `cv2.resize` trực tiếp để quan sát biến dạng.

### 6.4. `src/processing/drawing.py`

Lời gọi chính là `drawing.annotate(canvas, text=cfg.TEXT, style=cfg.DRAW_STYLE, font_path=cfg.FONT_PATH)`. Trả một mảng RGB mới cùng kích thước. Mốc dưới đây giúp kiểm tra trên khung 640 × 360, có thể dịch để tránh che chủ thể thật.

| Thành phần | Lời gọi nội bộ | Tọa độ và tham số | Màu cấu hình RGB |
|---|---|---|---|
| Đường thẳng | `cv2.line` | `(32, 40)` đến `(608, 40)` | `(255, 0, 0)` |
| Hình tròn | `cv2.circle` | Tâm `(160, 170)`, bán kính 65 | `(0, 255, 0)` |
| Hình chữ nhật | `cv2.rectangle` | `(320, 95)` đến `(575, 245)` | `(0, 0, 255)` |
| Văn bản | `cv2.getTextSize`, `cv2.putText` | Mốc đường cơ sở `(32, 320)`, `FONT_HERSHEY_SIMPLEX` | Trắng trên viền tối |

1. Chuyển bản sao RGB sang BGR để vẽ bằng OpenCV. Đảo bộ ba màu RGB từ cấu hình sang BGR tại cùng bước. Sau khi vẽ, chuyển về RGB một lần.
2. Tỷ lệ hóa x theo chiều rộng, y theo chiều cao. Dùng hệ số nhỏ hơn cho bán kính và độ dày để hình tròn vẫn tròn. Kiểm tra điểm biên và đường cơ sở của chữ.
3. Với chữ tiếng Việt, vẽ ba hình trước, chuyển về RGB rồi dùng Pillow với `ImageFont.truetype`, `textbbox` và `text`. Nếu thiếu phông phù hợp, báo đường dẫn cần sửa. Giữ chữ mặc định ASCII cho lần chạy cơ bản.

### 6.5. `src/export.py` và `src/figures.py`

| Lời gọi | Dữ liệu trả về | Trách nhiệm |
|---|---|---|
| `export.discover_formats(cfg.FORMAT_EXTENSIONS)` | Danh sách cấu hình lần thử | Mỗi phần tử có định dạng, đuôi chính, biến thể, bộ ghi có thể dùng, tùy chọn và lý do nếu thiếu hỗ trợ. |
| `export.export_variants(rgb, folder, stem, specs, rgba=None)` | Một danh sách bản ghi kết quả | Thử từng cấu hình, ghi dữ liệu, đọc lại, kiểm tra và tiếp tục khi một codec riêng lẻ gặp lỗi. |
| `export.verify_image(path, reference=None)` | Một bản ghi kiểm tra | Đọc lại từ đĩa, xác định kích thước, mode, dung lượng và sai số nếu có ảnh đối chiếu. Dùng lại cho ảnh minh họa. |
| `figures.grid(items, ncols=3)` | Một `matplotlib.figure.Figure` | Mỗi phần tử có `label`, `image` và tùy chọn `cmap`, `vmin`, `vmax`. Ẩn trục thừa, giữ tỷ lệ ảnh và in kích thước thật. |

Các hàm tạo hình trả đối tượng cho notebook. Notebook quyết định hiển thị, lưu bằng `fig.savefig` trước khi đóng, gọi `display(fig)` rồi `plt.close(fig)` để tránh trùng hình. Với ảnh pixel gốc hoặc ROI, lưu mảng bằng Pillow để không gắn trục, lề hay tiêu đề vào dữ liệu.

<a id="html"></a>

## 07. Thiết kế bảng HTML trong `src/html_visualize/`

### 7.1. Luồng gọi

Mỗi cell tạo dữ liệu dạng danh sách bản ghi. `tables.render_table(title, columns, rows)` nhận tiêu đề, danh sách cặp `(khóa, nhãn)` theo thứ tự và dữ liệu. Hàm trả một chuỗi HTML hoàn chỉnh có CSS giới hạn trong lớp `.lab1-table`. Cell gọi `display(HTML(...))`. Không để một danh sách, bảng dữ liệu hoặc chuỗi HTML trần ở dòng cuối cell.

**Ví dụ bảng thông số sau khi đọc ảnh**

```python
columns = [("field", "Thuộc tính"), ("value", "Giá trị")]
rows = [
    {"field": "Tệp nguồn", "value": paths.INPUT_FILE.name},
    {"field": "Kích thước", "value": f"{W} × {H} px"},
    {"field": "Kiểu dữ liệu", "value": str(rgb.dtype)},
    {"field": "Số kênh", "value": rgb.shape[2]},
]
display(HTML(tables.render_table("Thông tin ảnh đầu vào", columns, rows)))
```

### 7.2. Trình bày và khả năng đọc

| Thành phần | Quyết định thiết kế |
|---|---|
| Tiêu đề | Dùng `caption` có nghĩa, ví dụ “So sánh định dạng sau khi vẽ”. Nêu rõ lượt xuất và đơn vị đo. |
| Đầu bảng | Nền xanh đậm `#16324F`, chữ trắng, đậm vừa. Dùng `thead` và `th scope="col"`. |
| Hàng dữ liệu | Chữ `#172B3A`, nền trắng xen `#F1F5F9`, cỡ chữ 14 px, khoảng đệm 10–12 px. Số căn phải, nhãn căn trái. |
| Trạng thái | PASS xanh lá, SKIP nâu vàng, FAIL đỏ, UNVERIFIED xanh xám. Hiển thị nguyên chữ để vẫn đọc được khi in đen trắng. |
| Bảng rộng | Khung bao có `overflow-x: auto`. Tên tệp và lý do dài được ngắt dòng. Không áp dụng CSS toàn trang. |
| Bảng trống | Giữ tên cột và một dòng “Chưa có dữ liệu”. Giá trị 0 phải nhìn thấy. Dữ liệu vắng mới dùng dấu gạch ngang. |

- Đọc `theme.css` bằng `Path(__file__).with_name("theme.css")`. Chỉ ghép CSS tĩnh do dự án quản lý. Tất cả selector bắt đầu bằng `.lab1-table`. Không tải font, biểu tượng hoặc JavaScript từ mạng.
- Dùng `html.escape(str(value), quote=True)` cho tiêu đề, nhãn và giá trị. Với trạng thái, ánh xạ từ danh sách cho phép sang tên lớp CSS. Không dùng trực tiếp dữ liệu làm mã HTML hoặc tên lớp.
- Dùng chung một hàm cho bảng phiên bản, thông tin nguồn, định dạng, pixel, ROI, resize và tổng kết. Mỗi bảng có danh sách cột riêng. Lưới ảnh dùng Matplotlib.
- Nếu giao diện hạn chế CSS sau khi mở tệp đã lưu, chạy lại các cell trong môi trường của mình và kiểm tra bảng còn đọc được bằng cấu trúc HTML cơ bản.

### 7.3. Những cột cần có trong notebook

| Bảng | Cột tối thiểu |
|---|---|
| Môi trường | Thành phần, phiên bản, vị trí Python |
| Nguồn | Tên, định dạng giải mã, mode, W × H, kiểu dữ liệu, kênh, alpha |
| Lượt xuất đầu và cuối | Tên tệp, định dạng, biến thể, bộ ghi, W × H, byte, MAE, trạng thái, lý do |
| Pixel | Vị trí (x, y), RGB, Gray, HSV, Lab 8 bit |
| ROI | Tỷ lệ yêu cầu, điểm neo, biên cắt, kích thước thực, tỷ lệ thực, trạng thái |
| Resize | Phương án, nguồn, đích, kích thước thực, nội suy, viền hoặc phần bị cắt |
| Tổng kết | Yêu cầu đề bài, bằng chứng, kết quả và phần chưa đạt |

<a id="notebook"></a>

## 08. Kịch bản từng cell của `notebook_lab1.ipynb`

### 8.1. Bố cục bài làm

Đề xuất **10 cell Markdown và 18 cell code**. Ký hiệu M và C dùng để tra cứu trong kế hoạch, không viết các mã này thành chú thích trong code. Có thể gộp cell ngắn nếu vẫn đọc được từ trên xuống. Mỗi phần Markdown mở đầu bằng câu hỏi cần trả lời, tiếp theo là cách thực hiện và điều người đọc nên quan sát.

| Thứ tự | Cell | Thao tác và lời gọi | Kết quả cần thấy |
|---:|---|---|---|
| 1 | M00 | Tên bài, thông tin sinh viên theo yêu cầu lớp, mục tiêu và năm nội dung. | Một tiêu đề cấp 1 và mục lục ngắn. |
| 2 | M01 | Nêu cách tạo môi trường, chọn kernel và nguồn PNG. | Lệnh Terminal trình bày trong Markdown. |
| 3 | C01 | Tìm thư mục dự án, import cấu hình, kiểm tra kernel theo mục 5.2. | Dừng sớm nếu sai môi trường. |
| 4 | C02 | Import như mục 5.3, tạo bảng phiên bản bằng `tables.render_table`. | Python, OpenCV, Pillow và NumPy. |
| 5 | M02 | Giải thích nguồn ảnh và khác biệt RGB, BGR, alpha. | Câu hỏi về kích thước và thứ tự kênh. |
| 6 | C03 | Kiểm tra tệp, dùng `Image.open`, `load`, `cv2.imread`. | Ảnh Pillow sau xử lý hướng và mảng thô. |
| 7 | C04 | Gọi `pixels.normalize`, lấy `H, W`, hiển thị hai bản và bảng thông số. | Hai ảnh cùng hướng, màu và thông số nguồn. |
| 8 | M03 | Nêu tiêu chí so sánh các định dạng và các kiểu nén. | Phân biệt dung lượng, sai số và trạng thái ghi. |
| 9 | C05 | Tạo thư mục lượt chạy, dò định dạng, xuất `normalized`. | Danh sách kết quả lượt một. |
| 10 | C06 | Hiện bảng HTML, mở lại JPG, WebP và so với nguồn qua `figures.grid`. | So cùng vùng chi tiết và đọc được lý do với tệp thiếu. |
| 11 | M04 | Trình bày Gray, HSV, Lab và ý nghĩa các kênh. | Phân biệt ảnh xám với sắc màu, độ bão hòa, độ sáng. |
| 12 | C07 | Ba lệnh chuyển màu độc lập, hai phép chuyển ngược, chọn pixel tâm. | Bảng giá trị pixel cùng tọa độ và sai số chuyển ngược. |
| 13 | C08 | Lập lưới các kênh, hiển thị và lưu hình minh họa. | Gray, H/S/V, L/a/b và RGB phục hồi. |
| 14 | M05 | Nêu quy ước tọa độ, tỷ lệ khung và tỷ lệ giữ lại. | Người đọc biết trước phần nào sẽ bị cắt. |
| 15 | C09 | Tính ROI tùy chọn, cắt NumPy, đối chiếu Pillow và vẽ khung trên bản sao. | Ảnh có khung, ảnh crop và bảng tọa độ. |
| 16 | C10 | Duyệt tỷ lệ mẫu, thử mức giữ lại và điểm neo trên một tỷ lệ. | Lưới mẫu, kích thước thật và tỷ lệ không khả thi. |
| 17 | C11 | Gọi `geometry.scan_ratios` theo cấu hình và chọn ROI cuối. | Số đã duyệt, đã cắt, đã lưu và khung dùng tiếp. |
| 18 | M06 | Phân biệt đổi kích thước theo hệ số, ép thẳng, fit và cover. | Tiêu chí đánh giá méo hình, mất nội dung và viền. |
| 19 | C12 | Chạy `resize_scaled` với sáu hệ số trên cùng `rgb` gốc. | Bảng kích thước và lưới có nhãn. |
| 20 | C13 | So sánh `cv2.resize` với `resize_frame` cho hai kích thước đích. | Ba kết quả ứng với mỗi đích. |
| 21 | C14 | Đưa ROI đã chọn về `target` đúng tỷ lệ. | `canvas` trước khi vẽ. |
| 22 | M07 | Giải thích hệ tọa độ sau resize, thứ tự màu và mốc chữ. | Nêu ba hình và dòng chữ cần có. |
| 23 | C15 | Gọi `drawing.annotate`, hiển thị trước và sau. | Cả ba hình và văn bản rõ nét. |
| 24 | M08 | Nêu cách xác minh ảnh đã xử lý khi xuất sang định dạng khác. | Tiêu chí đọc lại và kiểm tra nguồn. |
| 25 | C16 | Gọi lại `export_variants` với `annotated`. | PNG tham chiếu cùng các bản JPG, WebP và định dạng khác. |
| 26 | C17 | Mở lại ảnh cuối, đối chiếu màu, kích thước và bảng hai lượt xuất. | Người đọc nhận diện được ảnh đã vẽ trên tệp đọc lại. |
| 27 | C18 | Tổng hợp năm yêu cầu, số đạt và đường dẫn đầu ra bằng bảng HTML. | Bằng chứng cho từng yêu cầu, phần thiếu và lý do. |
| 28 | M09 | Viết kết luận dựa trên số đo sau khi chạy. | Một nhận xét về nén, một về màu và một về hình học. |

### 8.2. C03–C04 · Đọc ảnh ngay tại notebook

```python
if not paths.INPUT_FILE.is_file() or paths.INPUT_FILE.stat().st_size == 0:
    raise FileNotFoundError(f"Ảnh thiếu hoặc rỗng tại {paths.INPUT_FILE}")

with Image.open(paths.INPUT_FILE) as source:
    source.load()
    source_format, source_mode, source_size = source.format, source.mode, source.size
    orientation = source.getexif().get(274, 1)
    pil_reference = ImageOps.exif_transpose(source).copy()

raw_cv = cv2.imread(str(paths.INPUT_FILE), cv2.IMREAD_UNCHANGED)
if raw_cv is None or raw_cv.size == 0:
    raise ValueError(f"OpenCV không giải mã được {paths.INPUT_FILE}")
```

```python
rgb, rgba = pixels.normalize(raw_cv, orientation=orientation, matte=cfg.MATTE_RGB)
H, W = rgb.shape[:2]
size = (W, H)
display(pil_reference)
plt.imshow(rgb)
plt.axis("off")
plt.show()
```

Ở bản trình bày, đặt hai ảnh cạnh nhau bằng `figures.grid` nếu cần so sánh trực quan. Ảnh có alpha cần được ghép cùng nền trước phép so sánh số. Với PNG động, chỉ xét khung đầu và ghi rõ trong bảng. Không đóng tệp trước khi tạo bản sao Pillow.

### 8.3. C07–C08 · Giữ phép chuyển màu trong bài làm

```python
gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2Lab)
rgb_from_hsv = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
rgb_from_lab = cv2.cvtColor(lab, cv2.COLOR_Lab2RGB)
x, y = W // 2, H // 2
```

- Lấy giá trị ở `[y, x]` của từng mảng. Nếu tâm ít màu, chọn thêm một điểm có màu rõ. Kiểm tra Gray theo `0.299R + 0.587G + 0.114B` với dung sai làm tròn.
- Với bản 8 bit, H dùng 0–179, S và V dùng 0–255. Lab có `L* ≈ L8 × 100 / 255`, `a* ≈ a8 − 128`, `b* ≈ b8 − 128`. Ghi rõ khi hiển thị số mã hóa 8 bit.
- Xem từng kênh và RGB chuyển ngược. Tránh diễn giải mảng HSV hoặc Lab ba kênh như RGB. So bằng `pixels.mae` và ghi kết quả thực tế.

### 8.4. C09–C15 · Từ vùng cắt đến ảnh có hình và chữ

**C09. Vùng tự chọn.** Các tọa độ có thể thay trực tiếp trong notebook khi cần chọn đúng đối tượng. Dùng tỷ phần cấu hình làm ví dụ có thể chạy lại.

```python
box = geometry.fraction_box(size, cfg.ROI_FRACTIONS)
x0, y0, x1, y1 = box
crop_custom = rgb[y0:y1, x0:x1].copy()
crop_pil = np.asarray(Image.fromarray(rgb).crop(box))
assert np.array_equal(crop_custom, crop_pil)
```

Vẽ khung xem trước tới `(x1 - 1, y1 - 1)` trên bản sao. Nếu người học nhập tọa độ trực tiếp, kiểm tra `0 ≤ x0 < x1 ≤ W` và `0 ≤ y0 < y1 ≤ H` trước khi cắt.

**C11. Chọn khung sau khi đã so các tỷ lệ.**

```python
coverage = geometry.scan_ratios(rgb) if cfg.SCAN_ALL_RATIOS else None
target = cfg.MAIN_SIZE
selected_box = geometry.ratio_box(size, cfg.MAIN_RATIO)
if selected_box is None:
    selected_box = geometry.ratio_box(size, cfg.FALLBACK_RATIO)
    target = cfg.FALLBACK_SIZE
left, top, right, bottom = selected_box
selected_roi = rgb[top:bottom, left:right].copy()
```

**C14 và C15.** Sau các phép so sánh resize độc lập, lấy lại đúng `selected_roi`. Vì ROI và đích cùng tỷ lệ, chọn nội suy theo chiều rộng là đủ cho trường hợp này.

```python
method = cv2.INTER_AREA if target[0] < selected_roi.shape[1] else cv2.INTER_LINEAR
canvas = cv2.resize(selected_roi, target, interpolation=method)
annotated = drawing.annotate(canvas, text=cfg.TEXT, style=cfg.DRAW_STYLE, font_path=cfg.FONT_PATH)
```

### 8.5. Quy cách Markdown

- Dùng một tiêu đề cấp 1 cho tên bài, cấp 2 cho từng phần và cấp 3 khi cần tách phương án. Tên bảng và tiêu đề hình thống nhất tiếng Việt, kèm thuật ngữ Anh khi cần.
- Phần giải thích trước mỗi nhóm code dài khoảng 2–4 câu. Sau khi chạy, thêm nhận xét ngắn có căn cứ vào cell Markdown kế tiếp. Giữ lưới ảnh vừa chiều ngang và tránh hiển thị cùng một hình hai lần.
- Ví dụ cho phần hình học có thể viết “Cắt ảnh giữ nguyên giá trị pixel bên trong vùng chọn. Khi thay đổi kích thước, nội suy tạo lưới pixel mới. Phần này so sánh ba cách đưa cùng một ảnh về khung 640 × 360.”
- Phần kết luận ghi con số đo được của chính ảnh Lab 1. Không ghi sẵn định dạng nhỏ nhất, số lượng định dạng hỗ trợ hay tỷ lệ phù hợp nhất khi chưa chạy.

<a id="outputs"></a>

## 09. Xuất tệp, kiểm tra và quản lý kết quả

### 9.1. C05 và C16 dùng chung một quy trình

**Lượt đầu tại C05.** Sau khi đọc được ảnh, xác nhận thư mục đích an toàn, tạo một thư mục mới và dò các định dạng một lần.

```python
destination = paths.OUTPUT_ROOT.resolve()
protected = (paths.ROOT / ".data", paths.LAB_DIR)
if any(p.resolve() == destination or p.resolve() in destination.parents for p in protected):
    raise ValueError("Thư mục đầu ra trùng vùng dữ liệu hoặc mã nguồn")
run_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
run_dir = destination / run_id
run_dir.mkdir(parents=True, exist_ok=False)
specs = export.discover_formats(cfg.FORMAT_EXTENSIONS)
first_rows = export.export_variants(rgb, run_dir, "normalized", specs, rgba=rgba)
```

**Bảng ở C06.** Khai báo thứ tự cột một lần và dùng lại ở cuối bài.

```python
result_columns = [
    ("filename", "Tệp"),
    ("format", "Định dạng"),
    ("variant", "Biến thể"),
    ("writer", "Bộ ghi"),
    ("size", "W × H"),
    ("bytes", "Byte"),
    ("mae", "MAE"),
    ("status", "Trạng thái"),
    ("reason", "Lý do"),
]
display(HTML(tables.render_table("Kết quả xuất ảnh chuẩn hóa", result_columns, first_rows)))
```

**Lượt cuối tại C16.** Truyền ảnh đã vẽ trực tiếp từ bộ nhớ. Không gắn lại alpha của ảnh gốc sau khi đã cắt và resize.

```python
final_rows = export.export_variants(annotated, run_dir, "annotated", specs)
display(HTML(tables.render_table("Kết quả xuất ảnh đã vẽ", result_columns, final_rows)))
```

Mỗi bản ghi có thêm `path`, `mode` và thông số bộ ghi để truy xuất tệp và giải thích kết quả. Khi chạy lại riêng C16 và tên tệp đã tồn tại, tạo một lượt chạy mới từ C05 hoặc chạy lại toàn bộ notebook. Không xóa kết quả cũ.

### 9.2. Bao phủ định dạng theo môi trường thực tế

| Nhóm | Ứng viên để dò | Dữ liệu cần chuẩn bị |
|---|---|---|
| Mốc và ưu tiên | PNG, JPG/JPEG/JPE, WebP | RGB, JPEG chất lượng 95, WebP chất lượng 90 và WebP lossless riêng. |
| Raster thông dụng | BMP, DIB, TIF/TIFF, GIF | Kiểm tra hỗ trợ alpha và bảng màu. GIF dùng một khung. |
| Ảnh nén bổ sung | JP2, J2K, AVIF, HEIC, HEIF, JXL | Thử khi có bộ ghi. Ghi điều kiện hoặc plugin thiếu nếu không dùng được. |
| Ảnh đơn sắc và Netpbm | PBM, PGM, PPM, PNM, PAM, PFM, XBM | Chuẩn bị ảnh 1 bit, xám, màu hoặc số thực đúng yêu cầu. |
| Nhóm bổ sung | TGA, PCX, QOI, SGI, DDS, RAS, SR, ICO, ICNS, HDR, PIC, EXR | Xử lý kích thước biểu tượng, mode và độ sâu riêng. Ghi cách biến đổi khi cần. |

1. Gọi `Image.init()`, đối chiếu `Image.registered_extensions()` với bộ ghi đăng ký trong `Image.SAVE`. Bổ sung định dạng raster ngoài bảng. Dò từng đuôi ứng viên bằng `cv2.haveImageWriter`. Dò được bộ ghi mới chỉ là điều kiện để thử.
2. Hợp các ứng viên. Gộp đuôi tương đương khi đếm định dạng, giữ riêng các biến thể như WebP lossy và lossless. Với RGBA, đặt hậu tố `_alpha` cho lần thử bảo toàn alpha.
3. Mỗi lần xuất lấy dữ liệu từ cùng mảng chuẩn. Với OpenCV, đổi về BGR hoặc BGRA ở ranh giới ghi và kiểm tra giá trị trả về của `imwrite`. Với Pillow, truyền mode và tham số phù hợp. Nếu bộ ghi đầu gặp lỗi, thử bộ ghi khác khi hỗ trợ đúng yêu cầu.
4. Chỉ ghi vào thư mục của lượt chạy. Nếu một bộ ghi để lại tệp lỗi, dùng đường dẫn tạm riêng cho lần thử tiếp theo và chỉ nhận tệp đã xác minh. Mỗi tệp hoàn chỉnh phải có dung lượng dương và giải mã lại được.
5. Đối chiếu kích thước, mode, alpha, định dạng nhận diện và ảnh tham chiếu đã chuẩn bị. Với PNG và WebP lossless RGB cùng mode, so từng pixel. Với JPEG và WebP lossy, tính MAE và kiểm tra trực quan. Nếu chưa xác định được định dạng thực, ghi rõ hạn chế.
6. Đưa các kết quả vào bảng. Mở lại bản đã lưu để hiển thị, tránh dùng ảnh trước khi ghi làm bằng chứng đọc lại. Chỉ truy cập đường dẫn của hàng đã có tệp hợp lệ.

| Trạng thái | Cách ghi nhận |
|---|---|
| `PASS` | Đọc lại được và đạt các kiểm tra tương ứng. |
| `SKIP` | Thiếu bộ ghi hoặc dữ liệu nằm ngoài phạm vi định dạng. Có lý do cụ thể. |
| `FAIL` | Thử ghi hoặc kiểm tra thực tế thất bại. Ghi tên định dạng, thư viện và lý do. |
| `UNVERIFIED` | Có tệp nhưng bằng chứng xác minh còn thiếu. |

Đề bài tối thiểu cần một định dạng khác PNG. Mục tiêu mở rộng cần JPG và WebP ở cả hai lượt, các định dạng khả dụng khác có kết quả thử và mọi trường hợp chưa đạt đều được nêu. Không tính số đuôi tương đương thành số định dạng. Lỗi một codec bổ sung không được làm mất kết quả các phần sau.

### 9.3. Tệp dự kiến trong một lượt

| Nguồn | Tên tệp gợi ý | Điều kiện kiểm tra |
|---|---|---|
| C05 | `normalized.png`, `normalized.jpg`, `normalized.webp`, `normalized_lossless.webp` và các định dạng khả dụng | So với RGB chuẩn sau xử lý hướng và nền. |
| C08 | `gray.png`, `hsv_channels.png`, `lab_channels.png` | Gray chứa pixel xám. Hai hình kênh có nhãn và thang màu. |
| C09–C11 | `roi_preview.png`, `crop_custom.png`, `crop_16x9.png`, `crop_1x1.png` và mẫu khả thi | Khung xem trước có nét vẽ. Vùng đã cắt giữ nguyên pixel. |
| C12–C14 | `resize_050pct.png`, `stretch_640x360.png`, `fit_640x360.png`, `cover_640x360.png`, `canvas.png` | Tên chứa kích thước thật. Bản `canvas.png` chưa có nét vẽ. |
| C16–C18 | `annotated.png`, `annotated.jpg`, `annotated.webp`, `annotated_lossless.webp` và các định dạng khả dụng | Đối chiếu tệp đã ghi với ảnh sau khi vẽ. |

Gọi `export.verify_image` cả với tệp minh họa được lưu trực tiếp bằng Pillow hoặc Matplotlib. Phân biệt hình minh họa có nhãn với mảng gốc khi so kích thước. Kết quả thống kê và nhận xét lưu trong notebook. Không cần thêm một ứng dụng xem ảnh hay tệp báo cáo riêng.

<a id="tests"></a>

## 10. Kiểm thử theo từng thư mục `__tests__`

### 10.1. Nguyên tắc

- Dùng `pytest` và `tmp_path` cho mọi test có ghi tệp. Các test đơn vị dùng mảng NumPy nhỏ tạo trong bộ nhớ. Những mảng này là dữ liệu thử, không bổ sung ảnh đầu vào cho bài nộp.
- Trong các bài kiểm thử, chỉ phần chạy notebook cần PNG thật và kernel đã đăng ký. Chạy notebook trong bộ nhớ, giữ nguyên bản `.ipynb` gốc và đặt đầu ra vào thư mục tạm. Kiểm tra ảnh nguồn giữ nguyên trước và sau.
- Dữ liệu đúng phải có kết quả cụ thể. Dữ liệu sai phải có loại lỗi, trạng thái hoặc hành vi dự kiến. Với module đồ họa, so dữ liệu, hình dạng và vị trí quan trọng thay vì khớp từng pixel của font trên mọi máy.

### 10.2. Ma trận ca kiểm thử

| Tệp | Dữ liệu hoặc tình huống | Kết quả cần khẳng định |
|---|---|---|
| `test_config.py` | Đổi thư mục làm việc, đọc cấu hình, so hậu tố đường dẫn. | Nhận đúng `.data/lab/lab1/computer_vision_image.png` và `src/lab/lab_1/notebook/notebook_lab1.ipynb`. Import không tự tạo đầu ra. |
| `test_config.py` | Tham số đã khai báo. | Tỷ lệ dương, neo trong [0, 1], hai khung chính và dự phòng đúng tỷ lệ, chất lượng nén hợp lệ. |
| `test_pixels.py` | Pixel BGR `(0, 0, 255)`, ảnh xám, alpha 0 và 255 trên nền trắng. | RGB đỏ `(255, 0, 0)`, ba kênh xám giống nhau, pixel trong suốt ra trắng và pixel đục giữ màu. |
| `test_pixels.py` | Cạnh 16 bit từ 0 tới 65535, ảnh bất đối xứng có EXIF 6, mảng rỗng. | Đầu mút ra 0 và 255, hướng quay đúng một lần, sai đầu vào gây lỗi. MAE giữa 0 và 255 bằng 255. |
| `test_geometry.py` | Ảnh giả định 1200 × 800, neo tâm. | 16:9 cho `(0, 62, 1200, 737)`, 9:16 cho `(375, 0, 825, 800)`, 1:1 cho `(200, 0, 1000, 800)`. |
| `test_geometry.py` | Khung 7 × 3 yêu cầu 21:9, ảnh 1 × 1 yêu cầu 16:9, tỷ lệ âm, ROI đảo biên. | Rút gọn đúng thành 7:3, trả `None` khi không khả thi, ném `ValueError` khi tham số sai. |
| `test_geometry.py` | Ảnh 3 × 2, duyệt toàn bộ. | Đúng 5 tỷ lệ duy nhất gồm 1:1, 1:2, 2:1, 3:1, 3:2. Đối chiếu tập sinh với mọi phân số rộng trên cao của ảnh nhỏ. |
| `test_geometry.py` | 1200 × 800 thu 50% và fit vào 640 × 360. | 600 × 400 khi thu, vùng ảnh 540 × 360 và viền 50 px mỗi bên khi fit. Cover đủ 640 × 360. |
| `test_drawing.py` | Ảnh đen 640 × 360 và 512 × 512. | Vùng đường kẻ có đỏ, viền tròn có xanh lá, cạnh chữ nhật có xanh lam, vùng chữ có pixel thay đổi. Ảnh nguồn và kích thước không đổi. |
| `test_export.py` | Ảnh màu nhỏ trong `tmp_path`, PNG, JPEG, WebP và các đuôi tương đương. | PNG khớp chính xác. Kiểm tra lại đúng kích thước, kênh, tên, dung lượng và trạng thái. Thiếu định dạng ưu tiên phải hiện ở kết quả toàn bài. |
| `test_export.py` | Giả lập thiếu bộ ghi, `imwrite` trả `False`, đọc lại lỗi, tệp đã tồn tại. | Trạng thái và lý do phù hợp. Tệp sẵn có không đổi. Các định dạng tiếp theo vẫn được thử. |
| `test_visuals.py` | Tiêu đề chứa `<b>`, giá trị `A&B`, số 0, bảng rỗng, bốn trạng thái. | HTML có caption, tên cột đúng thứ tự, nội dung được escape, 0 còn hiển thị, màu có nhãn chữ, CSS giới hạn trong bảng. |
| `test_visuals.py` | Lưới ba ảnh với hai cột. | Ba ô có dữ liệu, ô dư ẩn, tiêu đề đúng. Đóng Figure sau kiểm tra. |
| `test_notebook.py` | Dùng `nbformat.read(..., as_version=4)`, `nbformat.validate` và phân tích cell code. | Notebook hợp lệ, có Markdown theo năm yêu cầu, import đúng gói, đọc trực tiếp, dùng bảng HTML và không có code phụ thuộc lượt chạy cũ. |
| `test_lab1_flow.py` | Mảng màu bất đối xứng 320 × 240. Chạy chuẩn hóa, xuất hai lượt, cắt 16:9, resize, vẽ và mở lại. | Ảnh cuối 640 × 360 có hình và chữ. Hai lượt có tên riêng, không đổi mảng gốc, không ghi ngoài thư mục tạm. |
| `test_run_notebook.py` | Notebook thật với nguồn PNG thật và kernel mới. | Không có output lỗi, có HTML và ảnh hiển thị, kết quả đúng năm phần, tệp cuối đọc lại được, nguồn giữ nguyên. |

**Kiểm tra quy ước code.** Dùng `tokenize` phát hiện token chú thích trong tệp Python và cell code. Dùng `ast` để kiểm tra cú pháp và docstring. Soát biểu tượng trong phần mã, kiểm tra CSS riêng. Dấu `#` trong mã màu hoặc tiêu đề Markdown có chức năng hợp lệ. Khi quét, giới hạn trong Lab 1 và bỏ qua dữ liệu đầu ra được nhúng trong notebook.

### 10.3. Test chạy notebook bằng kernel sạch

1. Kiểm tra `paths.INPUT_FILE`, `paths.NOTEBOOK_FILE` và kernel `cv-lab1`. Tính mã kiểm tra nội dung ảnh gốc, ví dụ SHA-256, trước và sau lần chạy.
2. Dùng `monkeypatch.setenv("LAB1_OUTPUT_ROOT", str(tmp_path / "outputs"))` trước khi khởi động kernel. Kernel con nhận biến môi trường này khi nạp cấu hình.
3. Nạp notebook bằng `nbformat`. Xóa các output cũ trên bản trong bộ nhớ. Dùng `NotebookClient` với `kernel_name="cv-lab1"`, `allow_errors=False`, thời hạn phù hợp và `resources={"metadata": {"path": str(paths.NOTEBOOK_FILE.parent)}}`. Chạy `execute()`.
4. Kiểm tra các cell cần kết quả có output mới. Tìm `text/html` chứa lớp bảng Lab 1 và hình ảnh trong dữ liệu hiển thị. Kiểm tra ảnh lưu trên đĩa, kích thước, nội dung và các tên bắt buộc. Không dùng output cũ để kết luận.
5. Chạy lại từ kernel sạch khi nghiệm thu để kiểm tra hai lượt không ghi đè nhau. Nếu thiếu nguồn hoặc kernel, báo rõ điều kiện còn thiếu. Không đánh dấu đã chạy thành công.

<a id="testcommands"></a>

### 10.4. Lệnh chạy từ Terminal

Mở Terminal khác nếu JupyterLab đang chạy. Dùng thư mục cha của package để notebook và test có cùng cách import.

```bash
ROOT='/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&PRACTICE_COMPUTER_VISION'
source "$ROOT/.venv-lab1/bin/activate"
cd "$ROOT/src/lab" && pwd
python3 -c 'from lab_1.config import paths; print(paths.INPUT_FILE); print(paths.NOTEBOOK_FILE)'
```

**Kiểm tra từng nhóm, chưa cần mở PNG thật**

```bash
python3 -m pytest -q --import-mode=importlib lab_1/config/__tests__
python3 -m pytest -q --import-mode=importlib lab_1/src/__tests__
python3 -m pytest -q --import-mode=importlib lab_1/notebook/__tests__/test_notebook.py
python3 -m pytest -q --import-mode=importlib lab_1/__tests__
```

**Chạy riêng notebook thật**

```bash
python3 -m pytest -q --import-mode=importlib lab_1/notebook/__tests__/test_run_notebook.py
```

**Kiểm tra toàn bộ khi nghiệm thu**

```bash
python3 -m pytest -q --import-mode=importlib lab_1/config/__tests__ lab_1/src/__tests__ lab_1/notebook/__tests__ lab_1/__tests__
```

Dùng `--collect-only -q` để kiểm tra các tệp được phát hiện nếu số test bất thường. Xử lý lỗi của từng nhóm rồi chạy lại. Tách kết quả pytest khỏi trạng thái ghi định dạng trong bài. Một test mô phỏng lỗi bộ ghi có thể đạt khi chương trình báo lỗi đúng quy định.

<a id="delivery"></a>

## 11. Thứ tự triển khai và nghiệm thu

### 11.1. Làm từng phần nhỏ, kiểm tra ngay

| Bước | Tệp hoặc nhóm công việc | Điều kiện chuyển bước |
|---:|---|---|
| 1 | Đọc README, notebook và kiểm tra đường dẫn thật. Ghi nhận phần có sẵn. | Xác định đúng thư mục, đầu vào và các cell cần giữ. |
| 2 | Tạo các gói Python với tệp `__init__.py` rỗng, `paths.py`, `settings.py`, viết `test_config.py`. | Chạy được import cấu hình từ Terminal và C01. |
| 3 | Viết `tables.py`, `theme.css`, `figures.py` và test hiển thị. | Một bảng mẫu có màu và một lưới ảnh hiển thị đúng. |
| 4 | Viết `pixels.py`, hoàn thiện M00–M02 và C01–C04. | Mở đúng ảnh thật, hai cách đọc cho kết quả nhất quán, bảng thông số đúng. |
| 5 | Viết `export.py`, kiểm thử và hoàn thiện M03, C05–C06. | Có kết quả lượt đầu, các tệp đọc lại được hoặc có lý do cụ thể. |
| 6 | Hoàn thành chuyển màu, `geometry.py`, M04–M06 và C07–C14. | Đạt test hình học, có bản so sánh màu, ROI, resize và ảnh trước vẽ. |
| 7 | Viết `drawing.py`, hoàn thiện M07–M09 và C15–C18. | Có ảnh hoàn chỉnh, bảng xuất cuối, đối chiếu tệp và nhận xét. |
| 8 | Chạy test tích hợp, test notebook, rà soát các README và lưu notebook sau khi chạy sạch. | Toàn bài dùng cùng một ảnh nguồn, chạy lại theo thứ tự và giữ được bằng chứng. |

Ở giai đoạn chưa đủ module, chỉ import các phần đã triển khai trong C02. Cập nhật về danh sách đầy đủ ở mục 5.3 sau bước 7.

### 11.2. Kiểm tra trước khi nộp

- [ ] Cả notebook và test đều import qua `lab_1`. Đường dẫn ảnh đúng, dấu `&` được xử lý và kernel thuộc `.venv-lab1`.
- [ ] Tên notebook chính xác. Lệnh đọc ảnh, thao tác cơ bản và các điểm gọi hàm đều nhìn thấy được. Code không có icon hoặc chú thích.
- [ ] Bảng kết quả dùng `src/html_visualize/`. Mỗi hình có tên, kích thước hoặc chú giải cần thiết. Các nhận xét Markdown dựa trên số liệu thực.
- [ ] Có hai lượt xuất. JPG, WebP, các định dạng khác và nguyên nhân chưa đạt được ghi nhận trung thực. Ảnh nguồn không thay đổi.
- [ ] Có Gray, HSV, Lab, vùng tự chọn, tỷ lệ mẫu, độ phủ thực của lượt duyệt đầy đủ, resize theo hệ số và kích thước cố định.
- [ ] Ảnh cuối có đường thẳng, hình tròn, chữ nhật và văn bản. Tệp đọc lại có kích thước, màu và nội dung đúng.
- [ ] Bốn thư mục test đều được kiểm tra. Ghi số test đạt, lỗi và bỏ qua từ lần chạy thực.
- [ ] Chọn **Restart Kernel and Run All Cells**, kiểm tra theo thứ tự, lưu notebook có đầu ra và rà soát Markdown lần cuối.

**Phạm vi bàn giao hiện tại.** Đây là kế hoạch chi tiết cho lần triển khai. Tên tệp mới, giao diện hàm, thứ tự cell và tiêu chí test là đề xuất bám theo cây thư mục đã cung cấp. Chỉ xác nhận kết quả thực thi sau khi triển khai và chạy trên môi trường có ảnh nguồn.

<a id="refs"></a>

## 12. Tài liệu kỹ thuật để đối chiếu

| Nội dung | Tham chiếu |
|---|---|
| Python, đường dẫn và kernel | [Đường tìm kiếm module](https://docs.python.org/3/library/sys_path_init.html) · [pathlib](https://docs.python.org/3/library/pathlib.html) · [Đăng ký kernel](https://ipython.readthedocs.io/en/stable/install/kernel_install.html) |
| Đọc, xuất, xử lý hướng | [OpenCV Image Codecs](https://docs.opencv.org/4.x/d4/da8/group__imgcodecs.html) · [Pillow Image](https://pillow.readthedocs.io/en/stable/reference/Image.html) · [Pillow ImageOps](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html) · [Định dạng Pillow](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html) |
| Màu và hình học | [Mã chuyển màu](https://docs.opencv.org/4.x/d8/d01/group__imgproc__color__conversions.html) · [Nội suy và resize](https://docs.opencv.org/4.x/da/d54/group__imgproc__transform.html) · [Vẽ hình](https://docs.opencv.org/4.x/d6/d6e/group__imgproc__draw.html) · [Lát cắt NumPy](https://numpy.org/doc/stable/user/basics.indexing.html) |
| Trình bày | [IPython.display](https://ipython.readthedocs.io/en/stable/api/generated/IPython.display.html) · [html.escape](https://docs.python.org/3/library/html.html) · [Matplotlib imshow](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.imshow.html) |
| Kiểm thử | [pytest import modes](https://docs.pytest.org/en/stable/explanation/pythonpath.html) · [tmp_path](https://docs.pytest.org/en/stable/how-to/tmp_path.html) · [nbformat](https://nbformat.readthedocs.io/en/latest/api.html) · [nbclient](https://nbclient.readthedocs.io/en/latest/client.html) · [tokenize](https://docs.python.org/3/library/tokenize.html) |
