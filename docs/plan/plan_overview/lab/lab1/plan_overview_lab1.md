# Lab 1 · Xử lý ảnh cơ bản với OpenCV và Pillow

**COMPUTER_VISION  ·  Plan Overview  ·  V1.0  ·  18/12/2026**

**Kết quả cần đạt** là một notebook chạy lại được từ đầu trên macOS. Người xem thấy ảnh gốc, các phiên bản chuyển màu, cắt, đổi kích thước và ảnh có đủ ba hình cùng văn bản. Từng tệp xuất phải có kết quả kiểm tra đọc lại.

Tài liệu này mô tả quy trình, lệnh chuẩn bị môi trường, tham số thử nghiệm và điều kiện hoàn thành. Việc chia module, tổ chức mã nguồn, thiết kế hàm và triển khai từng cell sẽ được quyết định ở **Plan Detail**. Các tên đầu ra bên dưới là gợi ý để dễ đối chiếu khi chạy.

[5W1H](#scope) · [Môi trường](#setup) · [Đọc ảnh](#read) · [Xuất định dạng](#export) · [Chuyển màu](#color) · [Crop](#crop) · [Resize](#resize) · [Vẽ và ghi chữ](#draw) · [Nghiệm thu](#verify) · [Tra lỗi](#trouble) · [Tài liệu](#sources)

<a id="scope"></a>

## 01. Tổng quan theo 5W1H

| Câu hỏi | Trả lời cho Lab 1 |
|---|---|
| **What · Làm gì?** | Cài thư viện, đọc một PNG, hiển thị trong notebook, xuất đa định dạng, chuyển RGB sang Gray, HSV, CIELAB, cắt ảnh, đổi kích thước, vẽ hình và thêm chữ. |
| **Why · Vì sao?** | Hiểu ảnh được biểu diễn bằng mảng pixel như thế nào. Nhận biết sai thứ tự kênh màu, mất dữ liệu khi nén, sai tọa độ cắt và biến dạng khi resize. |
| **Who · Ai làm?** | Sinh viên chạy lệnh, chọn vùng ảnh và giải thích kết quả. Người chấm có thể chạy lại notebook, kiểm tra bằng mắt và đối chiếu bảng số liệu. |
| **Where · Ở đâu?** | Terminal macOS để tạo môi trường và khởi động JupyterLab. Notebook chạy bằng kernel của môi trường đó. Ảnh được đọc từ đường dẫn tuyệt đối đã cho. |
| **When · Thứ tự nào?** | P00–P01 chuẩn bị, P02 đọc và hiển thị, P03 xuất lần đầu, P04 chuyển màu, P05 cắt, P06 đổi kích thước, P07 vẽ và ghi chữ, P08 xuất ảnh hoàn chỉnh và chạy lại. |
| **How · Bằng cách nào?** | Dùng Pillow để kiểm tra ảnh và hỗ trợ mã hóa, OpenCV để xử lý pixel, NumPy để biểu diễn mảng, Matplotlib để hiển thị và đối chiếu ngay trong notebook. |

### Đối chiếu với đề bài

| Yêu cầu | Giai đoạn | Bằng chứng cần có |
|---|---|---|
| 1. Cài OpenCV và Pillow | P00–P01 | Đường dẫn Python, kernel, phiên bản thư viện và kết quả kiểm tra phụ thuộc. |
| 2. Đọc, hiển thị và lưu định dạng khác | P02–P03, P08 | Ảnh gốc hiển thị trong notebook, ảnh xuất có phần mở rộng khác PNG, bảng kiểm tra đọc lại và ảnh đã vẽ được xuất tiếp. |
| 3. Grayscale, HSV, LAB | P04 | Ảnh xám, các kênh thành phần, ảnh chuyển ngược về RGB và đối chiếu một pixel. |
| 4. Cắt và thay đổi kích thước | P05–P06 | Khung cắt trên bản sao, vùng đã cắt, kích thước trước và sau, ví dụ giữ tỷ lệ và ví dụ ép kích thước. |
| 5. Vẽ hình và thêm văn bản | P07–P08 | Ảnh có đường thẳng, hình tròn, hình chữ nhật và dòng chữ nhìn rõ sau khi lưu. |

### Theo dõi một ảnh từ đầu đến cuối

**Ví dụ chính** dùng ảnh PNG của Lab 1. Từ ảnh RGB chuẩn, cắt khung 16:9, đưa về 640 × 360 px, vẽ ba hình, thêm chữ rồi lưu thành `annotated.jpg` và `annotated.webp`. Các ảnh Gray, HSV, Lab và các tỷ lệ còn lại được tạo độc lập để so sánh.

**Hai lượt xuất phục vụ hai mục đích.** P03 dùng bản ảnh đã chuẩn hóa hướng và kênh màu để so các định dạng ngay sau khi đọc. P08 áp dụng lại cùng quy trình cho bản đã cắt, resize, vẽ và ghi chữ. Nhờ vậy có thể kiểm tra riêng ảnh hưởng của định dạng và vẫn có sản phẩm đã qua toàn bộ thao tác.

<a id="setup"></a>

## 02. P00–P01 · Từ Terminal đến notebook

### P00 · Chọn đúng thư mục và tạo môi trường

| 5W1H | Quyết định |
|---|---|
| What / Why | Kiểm tra Python 3, đường dẫn ảnh và quyền đọc. Tạo môi trường riêng để tránh cài nhầm thư viện vào Python hệ thống. |
| Who / Where | Sinh viên thực hiện trong Terminal macOS, dùng zsh hoặc bash. |
| When / How | Thực hiện trước khi cài gói. Chạy từng khối theo thứ tự và dừng tại lệnh báo lỗi. |

**Bước 1.** Mở Terminal và xác nhận thư mục dự án. Dấu `&` trong tên thư mục có ý nghĩa đặc biệt với shell, vì vậy luôn đặt đường dẫn trong dấu nháy.

```bash
ROOT='/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&PRACTICE_COMPUTER_VISION'
SRC="$ROOT/.data/lab/lab1/computer_vision_image.png"
cd "$ROOT" && pwd
command -v python3
python3 --version
python3 -m pip --version
ls -lh "$SRC"
file "$SRC"
```

Kiểm tra `pwd` trùng với `ROOT`, `python3` tồn tại và `file` nhận ra ảnh PNG. Thư mục `.data` có thể bị ẩn trong Finder hoặc JupyterLab. Đường dẫn tuyệt đối vẫn dùng được nếu tài khoản có quyền đọc. Chưa biết trước chiều rộng, chiều cao, số kênh hay độ sâu bit của ảnh này.

**Bước 2.** Tạo môi trường `.venv-lab1` tại thư mục dự án. Nếu đã có môi trường này và chạy được, bỏ qua lệnh tạo mới. Không xóa môi trường cũ.

```bash
python3 -m venv "$ROOT/.venv-lab1"
source "$ROOT/.venv-lab1/bin/activate"
python3 -c 'import sys; print(sys.executable); print(sys.prefix); assert sys.prefix != sys.base_prefix'
python3 -m pip --version
```

**Đạt P00** khi `sys.prefix` kết thúc bằng `.venv-lab1` và đường dẫn `pip` nằm trong môi trường này. Khi mở Terminal mới, cần đặt lại biến `ROOT`, chuyển thư mục và kích hoạt lại venv.

### P01 · Cài OpenCV, Pillow và công cụ notebook

| 5W1H | Quyết định |
|---|---|
| What / Why | Cài thư viện xử lý ảnh và gắn notebook với đúng Python vừa tạo. |
| Who / Where | Sinh viên cài ở Terminal đã kích hoạt venv, rồi kiểm tra thêm một lần trong notebook. |
| When / How | Sau P00, trước mọi thao tác trên ảnh. Dùng `python3 -m pip` để gắn lệnh cài với đúng trình thông dịch. |

**Bước 3.** Cài thư viện bắt buộc và các gói phục vụ notebook.

```bash
python3 -m pip install --upgrade pip
python3 -m pip install opencv-python Pillow
python3 -m pip install numpy matplotlib jupyterlab ipykernel
python3 -m pip check
python3 -m pip show opencv-python Pillow
python3 -c 'import cv2, PIL, numpy, matplotlib; print("OpenCV", cv2.__version__); print("Pillow", PIL.__version__); print("NumPy", numpy.__version__); print("Matplotlib", matplotlib.__version__)'
```

| Tên gói khi cài | Tên dùng trong Python | Công dụng |
|---|---|---|
| `opencv-python` | `cv2` | Đọc, chuyển màu, resize, vẽ và ghi ảnh. |
| `Pillow` | `PIL` | Xem định dạng, chế độ màu, hướng ảnh, hỗ trợ định dạng bổ sung và chữ Unicode. |
| `numpy` | `numpy` | Thao tác mảng, cắt vùng và kiểm tra sai khác. |
| `matplotlib` | `matplotlib.pyplot` | Hiển thị ảnh và lưới so sánh trong notebook. |
| `jupyterlab`, `ipykernel` | JupyterLab và kernel Python | Mở notebook và thực thi các cell. |

Chỉ chọn một biến thể OpenCV cho môi trường này. Các gói `opencv-python`, `opencv-contrib-python` và các bản `headless` cùng sử dụng tên import `cv2`. Với Lab 1, chọn `opencv-python`. Không cần cài gói tên `cv2` hay `PIL`.

**Bước 4.** Đăng ký kernel trong chính venv rồi khởi động JupyterLab từ thư mục dự án.

```bash
python3 -m ipykernel install --prefix "$VIRTUAL_ENV" --name cv-lab1 --display-name "Python 3 (CV Lab 1)"
jupyter kernelspec list
jupyter lab
```

Trong JupyterLab, mở notebook Lab 1 đang có hoặc tạo `lab1.ipynb` nếu chưa có. Chọn kernel **Python 3 (CV Lab 1)**. Nếu dùng VS Code, chọn cùng môi trường ở góc trên bên phải notebook. Không cần khởi động thêm một JupyterLab riêng cho VS Code.

**Bước 5.** Dùng một cell kiểm tra để phát hiện nhầm kernel hoặc đường dẫn trước khi xử lý. Đây là cell xác nhận môi trường duy nhất trong kế hoạch.

```python
from pathlib import Path
import sys
import cv2
import PIL
from PIL import Image, ImageOps, ImageDraw, ImageFont
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path("/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&PRACTICE_COMPUTER_VISION")
SRC = ROOT / ".data" / "lab" / "lab1" / "computer_vision_image.png"

print("Python", sys.executable)
print("OpenCV", cv2.__version__, "Pillow", PIL.__version__)
print("Input", SRC)
assert Path(sys.prefix).resolve() == (ROOT / ".venv-lab1").resolve(), "Chọn lại kernel Lab 1"
assert SRC.is_file() and SRC.stat().st_size > 0, "Kiểm tra đường dẫn hoặc dung lượng ảnh"
```

**Đạt P01** khi `pip check` không phát hiện xung đột, hai thư viện import được và cả hai kiểm tra trong notebook đều đạt.

<a id="read"></a>

## 03. P02 · Đọc và hiển thị đúng ảnh

| 5W1H | Quyết định |
|---|---|
| What / Why | Đọc ảnh và tạo một bản RGB chuẩn cho toàn bộ ví dụ, tránh đảo đỏ và xanh lam hoặc cắt sai hướng. |
| Who / Where | Sinh viên thực hiện trong notebook. Pillow và OpenCV cùng đọc một tệp để đối chiếu. |
| When / How | Sau khi chọn đúng kernel. Kiểm tra tệp, giải mã, chuẩn hóa hướng và màu, hiển thị rồi ghi lại thông số. |

**Ảnh đầu vào duy nhất**

```text
/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&PRACTICE_COMPUTER_VISION/.data/lab/lab1/computer_vision_image.png
```

1. **Kiểm tra bằng Pillow.** Dùng `Image.open(SRC)` trong ngữ cảnh quản lý tệp. Ghi `format`, `mode`, `size`, thông tin trong suốt và số khung nếu có. Gọi `load()` để buộc giải mã khi tệp còn mở. Nếu là PNG động, dùng khung đầu và ghi rõ phạm vi ảnh tĩnh.
2. **Đọc đối chiếu bằng OpenCV.** Dùng `cv2.imread(str(SRC), cv2.IMREAD_UNCHANGED)`. Kiểm tra kết quả khác `None` và có dữ liệu trước khi truy cập `shape` hoặc gọi `cvtColor`. Ghi kích thước, kiểu dữ liệu và số kênh.
3. **Thống nhất hướng.** Lấy bản đã xử lý hướng bằng `ImageOps.exif_transpose` làm mốc hiển thị. Nếu ảnh có thông tin xoay, đưa bản OpenCV về cùng hướng trước khi so sánh. Chỉ áp dụng phép xoay một lần.
4. **Chuẩn hóa nhánh làm việc.** Tạo `rgb` dạng `uint8`, kích thước `(H, W, 3)`. Giữ riêng ảnh gốc và bản có alpha nếu có. Quy tắc xử lý các trường hợp khác nhau nằm trong bảng dưới.
5. **Hiển thị ngay trong notebook.** Dùng `display` với ảnh Pillow và `plt.imshow(rgb)` với mảng đã đúng thứ tự kênh. Đặt tiêu đề có kích thước, ẩn trục cho ảnh minh họa và gọi `plt.show()`. Đặt hai ảnh cạnh nhau. Không cần cửa sổ `cv2.imshow` hoặc `waitKey`.
6. **Chốt thông số thực.** Lấy `H, W = rgb.shape[:2]` sau khi chuẩn hóa hướng. In bảng thuộc tính và giá trị pixel tại tâm `rgb[H // 2, W // 2]`. Các phép cắt và vẽ từ đây dùng đúng hệ tọa độ này.

| Dữ liệu phát hiện | Hướng xử lý |
|---|---|
| BGR ba kênh | Đổi bằng `cv2.COLOR_BGR2RGB` trước khi hiển thị với Matplotlib. |
| BGRA hoặc ảnh bảng màu có trong suốt | Chuẩn hóa thành RGBA. Lưu riêng kênh alpha. Với bản RGB dùng để so sánh, ghép lên một nền nhất quán, đề xuất nền trắng. |
| Ảnh xám hoặc bảng màu | Chuyển ảnh xám thành ba kênh bằng `COLOR_GRAY2RGB` hoặc chuyển bảng màu qua Pillow. Ghi rõ nguồn vốn là ảnh xám nếu có. |
| PNG 16 bit | Giữ bản gốc đủ độ sâu. Với bản thực hành 8 bit, dùng dữ liệu 16 bit đã giải mã, chuyển sang số thực rồi tính `round(value × 255 / 65535)`. Tránh ép thẳng về `uint8` hoặc giảm độ sâu hai lần. |

**Đạt P02** khi thấy đúng ảnh, đúng chiều, không đảo đỏ và xanh lam. Ghi nhận `W × H`, kiểu dữ liệu, trạng thái alpha và số kênh. Nếu hai kết quả lệch, kiểm tra hướng, độ sâu, bảng màu và cách ghép nền trước khi tiếp tục.

**Quy ước xuyên suốt.** Pillow dùng kích thước `(W, H)`. NumPy dùng `(H, W, C)` và truy cập `[y, x]`. Tọa độ hình học là `(x, y)`, gốc trên trái, x tăng sang phải và y tăng xuống dưới. Các thí nghiệm độc lập bắt đầu từ `rgb`. Riêng ảnh cuối dùng liên tiếp kết quả cắt ở P05, resize ở P06 và vẽ ở P07.

<a id="export"></a>

## 04. P03 · Lưu ảnh sang các định dạng khác

| 5W1H | Quyết định |
|---|---|
| What / Why | Lưu cùng một ảnh bằng các bộ mã hóa khác nhau để so dung lượng, độ chính xác màu và khả năng giữ độ trong suốt. |
| Who / Where | Sinh viên chạy trong notebook. Dùng một thư mục đầu ra mới cho mỗi lần chạy, gợi ý `ROOT / "lab1_outputs" / mã_lần_chạy`. |
| When / How | Ngay sau khi hiển thị ảnh gốc, trước phần chuyển màu. Kiểm tra khả năng ghi, xuất thử, mở lại và lập bảng. Lặp lại ở P08 với ảnh hoàn chỉnh. |

**Phạm vi “mọi định dạng”.** Xét toàn bộ định dạng ảnh tĩnh dạng raster có thể ghi bằng OpenCV và Pillow trong môi trường vừa tạo. Danh sách được xác định khi chạy, vì mỗi bản cài có thể hỗ trợ bộ mã hóa khác nhau. Ưu tiên kiểm tra **JPG và WebP** trước. PNG cùng nguồn được giữ làm mốc so sánh.

### 4.1. Xác định danh sách sẽ thử

1. Với Pillow, gọi `Image.init()`, lấy ánh xạ đuôi tệp sang định dạng từ `Image.registered_extensions()`, rồi đối chiếu bộ ghi đã đăng ký trong `Image.SAVE`. Kiểm tra thêm các bộ ghi trong `Image.SAVE` chưa có đuôi mặc định. Với những trường hợp này cần chỉ rõ `format` khi lưu. Mỗi định dạng vẫn cần thử ghi thực tế. Có thể dùng `python3 -m PIL` trong Terminal đã bật venv để xem khả năng của bản cài.
2. Với OpenCV, xem phần Media I/O của `cv2.getBuildInformation()`. Dùng `cv2.haveImageWriter(".jpg")`, `cv2.haveImageWriter(".webp")` và kiểm tra lần lượt các đuôi còn lại. Nếu phép dò gây `cv2.error`, ghi lý do, thử Pillow khi phù hợp và tiếp tục với định dạng kế tiếp.
3. Hợp hai danh sách. Chuẩn hóa đuôi về chữ thường. Ghi đủ các đuôi tương đương như `.jpg`, `.jpeg`, `.jpe` hoặc `.tif`, `.tiff`. Có thể xuất từng đuôi được hỗ trợ, khi thống kê định dạng chỉ tính một lần cho cùng kiểu mã hóa.
4. Bổ sung mọi định dạng ghi được mà môi trường phát hiện ngoài bảng gợi ý bên dưới. Loại riêng định dạng chỉ đọc, tài liệu nhiều trang, video và các kiểu cần dữ liệu khác ảnh tĩnh. Ghi rõ lý do với từng trường hợp.

### 4.2. Chọn dữ liệu đúng cho từng bộ ghi

| Nhóm thử | Đuôi tệp tiêu biểu | Cách chuẩn bị và điểm cần quan sát |
|---|---|---|
| JPEG | `.jpg`, `.jpeg`, `.jpe` | Dùng RGB đã ghép nền nếu ảnh có alpha. Đề xuất chất lượng 95, quan sát mép chữ và vùng tương phản. |
| WebP | `.webp` | Thử bản nén mất dữ liệu ở chất lượng 90 và bản `lossless=True` với Pillow. Đặt tên khác nhau cho hai bản. |
| Đối chứng và ảnh thông dụng | `.png`, `.bmp`, `.dib`, `.tif`, `.tiff` | Xuất bản RGB. Thử thêm RGBA khi bộ ghi hỗ trợ. Ghi thông số nén TIFF nếu có. |
| Bảng màu và ảnh đơn sắc | `.gif`, `.pbm`, `.xbm` | GIF dùng một khung và bảng màu tối đa 256 màu. PBM, XBM dùng bản 1 bit, ghi cách đặt ngưỡng. |
| Họ Netpbm | `.ppm`, `.pgm`, `.pnm`, `.pam`, `.pfm` | Chọn dữ liệu phù hợp, chẳng hạn RGB cho PPM, xám cho PGM, số thực cho PFM. |
| Định dạng nén khác | `.jp2`, `.j2k`, `.avif`, `.jxl`, `.heic`, `.heif` | Chỉ thử với bộ ghi hiện có. Ghi điều kiện về kích thước, mode và plugin nếu thiếu. |
| Các định dạng raster khác | `.tga`, `.pcx`, `.qoi`, `.sgi`, `.dds`, `.ras`, `.sr` | Kiểm tra từng bộ ghi và đọc lại bằng thư viện hỗ trợ. |
| Biểu tượng | `.ico`, `.icns` | Dùng ảnh vuông có kích thước hợp lệ, ghi kích thước đã chọn và kiểm tra các kích thước chứa trong tệp. |
| Ảnh số thực | `.hdr`, `.pic`, `.exr` | Nếu bộ ghi hoạt động, dùng bản số thực phù hợp, ghi thang giá trị. Chuyển từ 8 bit sang số thực không khôi phục dải sáng đã mất. |

Bản chuyển mode riêng cho bộ ghi chỉ phục vụ lần xuất đó. Luôn giữ `rgb` nguyên vẹn cho phần chuyển màu P04. Với ảnh có alpha, dùng bản RGB ghép cùng nền cho phép so sánh chung và giữ thêm bản RGBA để thử riêng độ trong suốt.

### 4.3. Xuất và kiểm tra ngay

1. Đặt tên theo nội dung, ví dụ `normalized.jpg`, `normalized.webp`, `normalized_lossless.webp`, `normalized.png`. Tạo thư mục mới có quyền ghi. Kiểm tra đường dẫn đích khác ảnh gốc và chưa tồn tại.
2. Với Pillow, dùng `Image.fromarray(rgb).save(...)` cùng định dạng và tham số tương ứng. Với OpenCV, chuyển RGB về BGR bằng `cv2.COLOR_RGB2BGR` trước `cv2.imwrite`. Ghi nhận cả ngoại lệ lẫn trường hợp trả về `False`. Luôn mã hóa lại ảnh vì thao tác đổi tên tệp giữ nguyên dữ liệu bên trong.
3. Xác nhận tệp có dung lượng dương. Mở lại từ ổ đĩa bằng Pillow và gọi `load()` hoặc dùng `cv2.imread(..., cv2.IMREAD_UNCHANGED)`. Kiểm tra định dạng nhận diện từ nội dung khi có thể, kích thước mong đợi, số kênh và alpha. Chuyển kết quả về cùng quy ước trước khi so sánh.
4. So trực tiếp từng pixel khi dùng nén không mất dữ liệu, cùng mode và cùng độ sâu. Với JPEG và bản WebP nén mất dữ liệu, tính sai số tuyệt đối trung bình `np.mean(np.abs(A.astype(np.float32) - B.astype(np.float32)))` trên hai mảng cùng kích thước, cùng thang đo. Việc đổi sang số thực trước phép trừ tránh tràn số `uint8`.
5. Hiển thị ảnh tham chiếu, JPG và hai bản WebP cạnh nhau. Phóng cùng một vùng nhỏ có chi tiết. Ghi dung lượng theo byte và nhận xét màu, đường biên, độ trong suốt. Các định dạng bắt buộc đổi mode hoặc thu ảnh được so với đúng bản đã chuẩn bị cho bộ ghi.

| Trạng thái | Cách kết luận |
|---|---|
| **PASS** | Ghi thành công, giải mã lại được và các kiểm tra phù hợp với loại tệp đều đạt. |
| **SKIP** | Thiếu bộ ghi hoặc dữ liệu nằm ngoài phạm vi hỗ trợ. Ghi cụ thể điều kiện còn thiếu. |
| **FAIL** | Có bộ ghi phù hợp nhưng ghi lỗi, tệp hỏng hoặc kết quả sai kích thước, màu hay điều kiện đã đặt. |
| **UNVERIFIED** | Có tệp nhưng chưa có cách xác minh đầy đủ. Tách riêng để kiểm tra bổ sung. |

**Đạt P03** khi có ít nhất một tệp khác PNG đọc lại đúng theo yêu cầu đề bài. Với mục tiêu mở rộng của Lab 1, cần cả JPG và WebP đạt, mọi ứng viên đều có trạng thái và nguyên nhân nếu chưa đạt. Nếu JPG hoặc WebP còn thiếu, ghi rõ phần chưa hoàn thành.

<a id="color"></a>

## 05. P04 · Chuyển RGB sang Grayscale, HSV và CIELAB

| 5W1H | Quyết định |
|---|---|
| What / Why | So cách một pixel được biểu diễn theo mức xám, sắc màu và độ sáng. Xác định thông tin mất đi sau chuyển đổi. |
| Who / Where | Sinh viên chạy trong notebook, dùng lại `rgb` chuẩn của P02. |
| When / How | Sau P03. Tạo ba kết quả độc lập từ RGB, tách kênh, xem ảnh, kiểm tra một pixel rồi chuyển ngược khi phù hợp. |

| Đích | Phép chuyển từ `rgb` 8 bit | Hình dạng và miền giá trị | Cách trình bày |
|---|---|---|---|
| Grayscale | `cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)` | `(H, W)`, 0–255. Mức xám xấp xỉ `0.299R + 0.587G + 0.114B`. | Dùng `plt.imshow(gray, cmap="gray", vmin=0, vmax=255)`. Lưu `gray.png`. |
| HSV | `cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)` | `(H, W, 3)`. Với biến thể chuẩn, H từ 0 đến 179, S và V từ 0 đến 255. | Tách H, S, V. Dùng bảng màu tuần hoàn cho H, mức xám cho S và V. Trình bày thêm ảnh từ `cv2.COLOR_HSV2RGB`. |
| CIELAB | `cv2.cvtColor(rgb, cv2.COLOR_RGB2Lab)` | `(H, W, 3)`. Với bộ mã hóa 8 bit, `L* ≈ L8 × 100 / 255`, `a* ≈ a8 − 128`, `b* ≈ b8 − 128`. | Tách L, a, b. L biểu diễn độ sáng, hai trục màu a và b có mốc trung tính 128 trong bản 8 bit. Chuyển lại với `cv2.COLOR_Lab2RGB`. |

1. So ảnh RGB và Gray cạnh nhau. Kiểm tra mức xám tại pixel tâm bằng công thức ở bảng, cho phép chênh lệch do làm tròn. Không thể suy ra duy nhất ba giá trị RGB ban đầu từ một mức xám.
2. Hiển thị riêng từng kênh HSV và Lab với nhãn, thang giá trị và ảnh RGB chuyển ngược. H xấp xỉ nửa số độ trên vòng màu và ít ý nghĩa khi độ bão hòa gần 0. Tránh đưa thẳng mảng HSV hoặc Lab vào `imshow` như ảnh RGB.
3. Lập một hàng đối chiếu tại cùng tọa độ tâm cho RGB, Gray, HSV và Lab. Nếu tâm nằm ở vùng trắng hoặc đen, chọn thêm một pixel có màu. So ảnh chuyển ngược với RGB gốc và ghi sai khác do lượng tử hóa.
4. Lưu hình minh họa `hsv_channels.png` và `lab_channels.png` có tiêu đề các kênh. Nếu muốn dùng lại chính xác giá trị mảng, lưu riêng `hsv.npy` và `lab.npy`. Hình minh họa có trục và tiêu đề chỉ dùng để xem.

**Đạt P04** khi cả ba phép chuyển giữ nguyên `H, W`, Gray có một kênh, HSV và Lab có ba kênh, đồng thời notebook giải thích được sự khác biệt ở cùng vị trí ảnh.


<a id="crop"></a>

## 06. P05 · Cắt vùng tùy chọn và mọi tỷ lệ khả thi

| 5W1H | Quyết định |
|---|---|
| What / Why | Chọn một vùng ảnh theo nội dung hoặc theo tỷ lệ rộng trên cao. Giữ nguyên pixel bên trong vùng cắt. |
| Who / Where | Sinh viên quan sát ảnh có trục tọa độ, chọn vùng quan tâm (ROI) và kiểm tra kết quả trong notebook. |
| When / How | Sau P04, quay lại `rgb` từ P02. Làm một lần theo tọa độ tự chọn, sau đó thử theo tỷ lệ và vị trí neo. |

**Phân biệt ba lựa chọn.** Tỷ lệ khung hình như `16:9` quyết định hình dáng khung. Mức giữ lại như 50% quyết định kích thước vùng lấy ra. Vị trí neo quyết định lấy phần nào của ảnh. Cả ba đều có thể thay đổi độc lập trong giới hạn số pixel thực tế.

### 6.1. Cắt vùng bất kỳ bằng tọa độ

1. Hiển thị bản RGB có trục. Chọn góc trên trái `(x0, y0)` và biên dưới phải `(x1, y1)`. Điều kiện là `0 ≤ x0 < x1 ≤ W` và `0 ≤ y0 < y1 ≤ H`. Nếu nhập ngoài biên, báo lại tọa độ cần sửa.
2. Có thể chọn theo phần trăm. Ví dụ, lấy vùng từ 10% đến 70% chiều rộng và 20% đến 80% chiều cao. Làm tròn xuống ở biên đầu, lên ở biên cuối rồi kiểm tra lại.
3. Vẽ khung xem trước trên **bản sao** của ảnh gốc. Khi dùng `cv2.rectangle`, điểm cuối hiển thị là `(x1 - 1, y1 - 1)` vì phép cắt loại biên phải và biên dưới.
4. Lấy vùng bằng `rgb[y0:y1, x0:x1].copy()`. Với Pillow dùng `crop((x0, y0, x1, y1))` trên cùng bản chuẩn. Đặt ảnh có khung và vùng cắt cạnh nhau. Đối chiếu kích thước `(x1 − x0) × (y1 − y0)` và giá trị pixel từ hai cách.

### 6.2. Tạo khung đúng tỷ lệ bất kỳ

Cho tỷ lệ **chiều rộng trên chiều cao** là `p:q`. Với số thập phân, đổi thành phân số rồi rút gọn. Ví dụ `1.85:1 = 37:20`. Cả hai số phải dương.

| Bước | Công thức | Ý nghĩa |
|---|---|---|
| 1. Rút gọn | `g = gcd(p, q)`, sau đó `p = p // g`, `q = q // g` | Tìm đơn vị nguyên nhỏ nhất. Ví dụ `21:9` rút gọn thành `7:3`. |
| 2. Tìm giới hạn | `k_max = min(W // p, H // q)` | Nếu bằng 0, không có khung pixel nguyên nào đúng tỷ lệ này. Báo rõ và cho chọn tỷ lệ khác hoặc chấp nhận gần đúng. |
| 3. Chọn kích thước | `1 ≤ k ≤ k_max`, `w = k × p`, `h = k × q` | Chọn `k_max` để lấy khung lớn nhất. Mọi giá trị nguyên dương nhỏ hơn tạo khung cùng tỷ lệ. |
| 4. Chọn vị trí | `x0 = floor((W − w) × ax)`, `y0 = floor((H − h) × ay)` | `ax, ay` trong [0, 1]. Chọn `(0, 0)` cho góc trên trái, `(0.5, 0.5)` cho tâm hoặc `(1, 1)` cho góc dưới phải. |
| 5. Chốt khung | `x1 = x0 + w`, `y1 = y0 + h` | Kiểm tra biên, `w × q = h × p` và hình dạng mảng sau cắt. |

Để đặt khung vào một vị trí cụ thể, có thể chọn trực tiếp bất kỳ `x0` nguyên từ 0 đến `W − w` và `y0` nguyên từ 0 đến `H − h`. Khi chủ thể lệch tâm, ưu tiên vị trí giữ đủ chủ thể rồi ghi tọa độ đã chọn.

### 6.3. Phạm vi thử nghiệm

| Nhóm | Giá trị sẽ thử | Mục đích |
|---|---|---|
| Tự chọn | Một ROI theo nội dung, một ROI theo phần trăm | Chứng minh cắt được vùng bất kỳ. |
| Nguyên gốc và vuông | `W:H`, `1:1` | Kiểm tra khung đầy đủ và khung vuông lớn nhất. |
| Ngang | `5:4`, `4:3`, `3:2`, `16:10`, `16:9`, `2:1`, `21:9` | Quan sát phần bị loại ở trên, dưới hoặc hai bên. |
| Dọc | `4:5`, `3:4`, `2:3`, `10:16`, `9:16`, `1:2`, `9:21` | So cùng nội dung khi đảo tỷ lệ khung. |
| Tùy biến | Mọi `p:q` hợp lệ, ví dụ `7:5`, `37:20` | Chứng minh quy trình nhận được tỷ lệ ngoài danh sách mẫu. |
| Mức giữ lại | 25%, 50%, 75%, 100% theo cạnh của khung lớn nhất | Với mỗi mức `s`, chọn `k = max(1, round(s × k_max))` khi `k_max ≥ 1`. Ghi kích thước thực và gộp kết quả trùng. |
| Vị trí neo | Trên trái, tâm, dưới phải và một điểm tự chọn | Dịch khung trên cùng ảnh. Nếu khung vừa khít một chiều, vị trí theo chiều đó sẽ trùng nhau. |

**Hiểu đúng “mọi tỷ lệ”.** Với ảnh `W × H`, tập tỷ lệ chính xác là tất cả các cặp nguyên dương `p ≤ W`, `q ≤ H` có `gcd(p, q) = 1`. Để cắt đủ mọi tỷ lệ, xét lần lượt từng cặp thỏa điều kiện. Với mỗi cặp, lấy một khung lớn nhất ở tâm theo mục 6.2, cắt từ mảng gốc, xác nhận kích thước và ghi nhận tỷ lệ đã xử lý trước khi chuyển sang cặp tiếp theo. Chỉ giữ một đợt kết quả trong bộ nhớ tại mỗi thời điểm. Trước khi ghi hàng loạt, đếm số tỷ lệ, ước tính dung lượng và phân biệt rõ số đã duyệt với số đã lưu. Một ảnh có `W(W+1)H(H+1)/4` hình chữ nhật khác nhau nếu tính cả vị trí, nên tách việc duyệt tỷ lệ khỏi việc lưu mọi vị trí.

**Kiểm tra độ phủ.** Chỉ ghi “đã cắt đủ mọi tỷ lệ” khi số tỷ lệ khác nhau đã cắt thành công bằng số cặp hợp lệ và không có cặp bị bỏ sót. Nếu chỉ chạy các mẫu trong bảng, ghi “đã thử nhóm tỷ lệ mẫu”.

**Cách trình bày trong notebook.** Hiển thị lưới các tỷ lệ mẫu khả thi, mỗi ô có nhãn tỷ lệ và kích thước thực. Dùng một tỷ lệ để so các mức giữ lại và vị trí neo. Nếu giữ 50% ở cả hai cạnh, diện tích xấp xỉ 25%. Nếu cần khung gần đúng, hiển thị cả tỷ lệ yêu cầu lẫn kích thước thực, tách riêng khỏi nhóm cắt chính xác.

### 6.4. Ví dụ kiểm tra bằng tay

Giả sử ảnh có kích thước **1200 × 800 px**. Đây là ví dụ tính toán. Khi chạy, thay bằng kích thước đo được từ P02.

| Tỷ lệ | `k_max` | Khung lớn nhất | Cắt giữa theo `(x0, y0, x1, y1)` |
|---|---:|---:|---|
| 1:1 | 800 | 800 × 800 | `(200, 0, 1000, 800)` |
| 16:9 | 75 | 1200 × 675 | `(0, 62, 1200, 737)` |
| 9:16 | 50 | 450 × 800 | `(375, 0, 825, 800)` |

**Đạt P05** khi ROI đúng vị trí, kích thước và tỷ lệ đã yêu cầu. Ảnh cắt phải trùng với nội dung bên trong khung gốc. Chọn một khung `16:9` giữ được chủ thể để làm ví dụ xuyên suốt P06–P08. Nếu không đủ pixel cho `16:9`, chọn `1:1` và ghi lý do.

<a id="resize"></a>

## 07. P06 · Thay đổi kích thước theo tỷ lệ và theo kích thước cố định

| 5W1H | Quyết định |
|---|---|
| What / Why | So thu nhỏ, phóng lớn, ép kích thước, chèn viền và cắt vừa khung. Nhận biết khi nào hình bị méo hoặc mất nội dung. |
| Who / Where | Sinh viên thực hiện trong notebook, ghi kích thước thực bên dưới từng ảnh. |
| When / How | Sau P05. Dùng ảnh RGB gốc để so các phương án độc lập. Dùng riêng khung đã chọn ở P05 cho ảnh cuối. |

### 7.1. Theo hệ số

- Thử lần lượt `s = 0.25, 0.50, 0.75, 1.00, 1.50, 2.00`. Mỗi lần bắt đầu từ ảnh gốc để tránh tích lũy lỗi nội suy.
- Tính `W2 = max(1, round(W × s))`, `H2 = max(1, round(H × s))`. Truyền `(W2, H2)` cho `cv2.resize`. Kiểm tra bộ nhớ trước khi phóng ảnh lớn.
- Chọn `cv2.INTER_AREA` khi thu nhỏ. Thử `cv2.INTER_LINEAR` và `cv2.INTER_CUBIC` khi phóng lớn. Dùng cùng một vùng chi tiết để nhận xét răng cưa, độ mờ và độ sắc nét. Có thể đối chiếu Pillow với `Image.Resampling.LANCZOS`.

### 7.2. Theo kích thước cố định

Dùng hai đích thử **640 × 360** và **512 × 512**. Gọi kích thước đích là `Tw × Th`.

| Phương án | Thao tác | Đánh đổi |
|---|---|---|
| Ép thẳng | Resize trực tiếp về `(Tw, Th)`. | Đúng kích thước, có thể làm méo chủ thể nếu tỷ lệ khác nguồn. |
| Giữ trọn ảnh và chèn viền | Lấy `s = min(Tw/W, Th/H)`. Resize theo `s`, làm tròn về kích thước dương trong khung. Chia phần thiếu thành viền hai bên hoặc trên dưới. | Giữ trọn nội dung. Có thể xuất hiện dải nền. |
| Phủ kín rồi cắt | Lấy `s = max(Tw/W, Th/H)`. Làm tròn lên kích thước sau resize rồi cắt phần dư theo vị trí neo. | Kín khung, có thể mất nội dung ở mép. |
| Cắt đúng tỷ lệ rồi resize | Lấy ROI cùng tỷ lệ với đích ở P05, sau đó resize một lần về đích. | Chọn được nội dung trước khi đổi kích thước. Dùng cho ảnh cuối. |

**Kiểm tra bằng ví dụ 1200 × 800.** Thu 50% cho ảnh 600 × 400. Để giữ trọn ảnh trong 640 × 360, phần ảnh còn 540 × 360 và mỗi bên có 50 px viền. Nếu chọn ROI 16:9 ở P05, thay đổi từ 1200 × 675 xuống 640 × 360 sẽ giữ đúng tỷ lệ.

**Đạt P06** khi có cả hai dạng resize, kích thước mảng bằng `(H2, W2, 3)` và người xem phân biệt được ba kết quả ép, chèn viền và cắt. Giữ bản RGB 640 × 360 cho P07. Nếu dùng phương án vuông dự phòng, lưu bản 512 × 512.


<a id="draw"></a>

## 08. P07 · Vẽ hình và thêm văn bản

| 5W1H | Quyết định |
|---|---|
| What / Why | Vẽ một đường thẳng, một hình tròn, một hình chữ nhật và một dòng chữ. Kiểm tra vị trí, màu và khả năng đọc. |
| Who / Where | Sinh viên quan sát chủ thể rồi đặt hình trong notebook, trên bản sao của ảnh đã resize ở P06. |
| When / How | Sau khi chốt kích thước cuối. Vẽ theo thứ tự trong bảng rồi kiểm tra từng lớp và ảnh tổng hợp. |

Dùng `cv2.cvtColor(..., cv2.COLOR_RGB2BGR)` trên bản sao để các màu nhập cho OpenCV theo thứ tự BGR. Ví dụ dưới đây dùng khung **640 × 360 px**, độ dày nét 2 px và `cv2.LINE_AA` để làm mịn đường biên. Điều chỉnh vị trí theo nội dung ảnh thực tế.

| Thứ tự | API | Vị trí gợi ý trên khung 640 × 360 | Màu BGR |
|---|---|---|---|
| 1. Đường thẳng | `cv2.line` | Từ `(32, 40)` đến `(608, 40)` | Đỏ `(0, 0, 255)` |
| 2. Hình tròn | `cv2.circle` | Tâm `(160, 170)`, bán kính 65 px | Xanh lá `(0, 255, 0)` |
| 3. Hình chữ nhật | `cv2.rectangle` | Góc trên trái `(320, 95)`, góc dưới phải `(575, 245)` | Xanh lam `(255, 0, 0)` |
| 4. Văn bản | `cv2.putText` | `LAB 1 - COMPUTER VISION`, mốc đường cơ sở `(32, 320)`, `FONT_HERSHEY_SIMPLEX`, cỡ 0.8 | Trắng `(255, 255, 255)` có viền tối |

1. Nếu dùng khung kích thước khác `Wd × Hd`, nhân tọa độ x với `Wd / 640`, y với `Hd / 360`, rồi làm tròn. Nhân bán kính với hệ số nhỏ hơn giữa hai chiều để giữ hình tròn. Kiểm tra cả bề dày nét nằm trong ảnh.
2. Đo dòng chữ bằng `cv2.getTextSize`. Điểm đặt chữ mặc định nằm trên đường cơ sở. Kiểm tra mép phải, chiều cao và phần đuôi chữ. Có thể vẽ chữ tối dày hơn trước rồi vẽ chữ sáng lên trên để tăng tương phản.
3. Nếu muốn ghi **“Bài thực hành 1 · Thị giác máy tính”**, chuyển bản đã vẽ hình về RGB rồi dùng Pillow với `ImageFont.truetype` và phông có đủ dấu tiếng Việt. Đo bằng `ImageDraw.textbbox` trước khi gọi `ImageDraw.text`. Kiểm tra dấu và ký tự bị thiếu.
4. Đưa kết quả về RGB để xem. Nếu đã đổi sang RGB ở bước viết chữ bằng Pillow, giữ nguyên thứ tự kênh. Đặt ảnh trước và sau cạnh nhau, lưu `annotated.png` làm bản tham chiếu cho P08.

**Đạt P07** khi cả ba hình và dòng chữ đều nhìn rõ, màu đúng, hình tròn không bị méo, nội dung nằm trong ảnh và bản trước khi vẽ vẫn nguyên vẹn.

<a id="verify"></a>

## 09. P08 · Xuất thành phẩm và nghiệm thu

| 5W1H | Quyết định |
|---|---|
| What / Why | Xuất ảnh đã qua đủ thao tác và chứng minh quy trình chạy lại được từ đầu. |
| Who / Where | Sinh viên chạy lại notebook, người chấm xem các ảnh và bảng kết quả ngay trong notebook hoặc tại đường dẫn đầu ra. |
| When / How | Sau P07. Dùng lại quy trình P03 cho bản RGB có hình và chữ. Kiểm tra tệp, lưu notebook, khởi động lại kernel và chạy toàn bộ. |

### 9.1. Những gì phải nhìn thấy sau một lần chạy

| Phần | Kết quả cần giữ | Kiểm tra chính |
|---|---|---|
| P00–P02 | Thông tin Python, phiên bản, đường dẫn ảnh, hai bản hiển thị và bảng thông số | Đúng kernel, đúng PNG và đúng hướng. |
| P03 | `normalized.jpg`, `normalized.webp`, `normalized_lossless.webp` và các định dạng còn lại | Đối chiếu ảnh mở lại với ảnh chuẩn hóa. |
| P04 | `gray.png`, `hsv_channels.png`, `lab_channels.png` và bảng pixel | Nhãn, thang đo, kích thước và ảnh chuyển ngược. |
| P05 | Ảnh minh họa có khung, `crop_custom.png`, các vùng theo tỷ lệ như `crop_16x9.png` | Tọa độ, kích thước, tỷ lệ và chủ thể. |
| P06 | Ví dụ `resize_050pct.png`, `fit_640x360.png`, `cover_640x360.png`, ảnh chọn để vẽ | Ghi rõ phương án và kích thước thật. |
| P07–P08 | `annotated.png`, `annotated.jpg`, `annotated.webp`, các định dạng hỗ trợ khác và bảng tổng kết | Đọc lại được, có đủ ba hình và văn bản, không ghi đè ảnh gốc. |

Dùng lại bản `annotated.png` đã lưu ở P07 làm mốc. Xuất từng định dạng từ cùng mảng RGB có hình và chữ để tránh nén lặp. Nếu định dạng đòi hỏi chuyển mode hoặc kích thước, ghi riêng phép biến đổi đó.

**Mẫu bảng ghi trong notebook** có một dòng cho mỗi lần thử. Để trống số đo cho tới khi thực thi trên máy.

| Lượt | Tệp đích | Bộ ghi và tham số | Kích thước, mode đọc lại | Byte | Kiểm tra | Trạng thái và lý do |
|---|---|---|---|---:|---|---|
| P03 | `normalized.jpg` | JPEG, chất lượng 95 | — | — | MAE và ảnh xem lại | Chưa chạy |
| P03 | `normalized_lossless.webp` | WebP, lossless | — | — | So từng pixel RGB | Chưa chạy |
| P08 | `annotated.webp` | WebP, chất lượng 90 | — | — | MAE, nét vẽ và chữ | Chưa chạy |

### 9.2. Danh sách kiểm tra trước khi nộp

- [ ] Khởi động lại kernel rồi chọn **Restart Kernel and Run All Cells** hoặc lệnh tương đương. Lần chạy mới có thư mục đích riêng, không phụ thuộc biến từ lần chạy trước.
- [ ] Notebook hiển thị ảnh gốc từ đường dẫn đã chỉ định, thông số thực và các ảnh so sánh. Các cell chạy hết theo thứ tự.
- [ ] JPG và WebP được kiểm tra ở cả hai lượt. Tổng hợp số định dạng đã thử, số đạt, số bỏ qua, số lỗi và số chưa xác minh. Nêu lý do cụ thể khi còn thiếu.
- [ ] Có Gray, HSV, Lab, khung cắt tùy chọn, các tỷ lệ mẫu khả thi, hai dạng resize và ảnh hoàn chỉnh có ba hình cùng chữ.
- [ ] Ghi rõ phạm vi các tỷ lệ đã chạy, số đã lưu và các tỷ lệ chỉ được mô tả bằng công thức. Các số liệu trong phần nhận xét lấy từ lần chạy thật.
- [ ] Ảnh nguồn giữ nguyên. Mở lại ảnh cuối từ ổ đĩa, kiểm tra màu, kích thước, độ rõ và tên tệp. In đường dẫn tuyệt đối tới nơi lưu kết quả.
- [ ] Lưu notebook kèm đầu ra. Kết luận ngắn về định dạng giữ chi tiết tốt, điểm khác nhau giữa các không gian màu và cách resize phù hợp với ảnh đã chọn.

**Kết thúc phiên.** Lưu notebook trước, dừng JupyterLab bằng `Ctrl+C` ở Terminal đã khởi động máy chủ và xác nhận nếu được hỏi. Chạy `deactivate` để thoát venv.

**Mở lại lần sau** bằng các lệnh dưới đây. Chọn đúng kernel khi mở notebook.

```bash
ROOT='/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&PRACTICE_COMPUTER_VISION'
cd "$ROOT" && source "$ROOT/.venv-lab1/bin/activate" && jupyter lab
```

<a id="trouble"></a>

## 10. Tra lỗi theo hiện tượng

| Hiện tượng | Thao tác xử lý |
|---|---|
| Terminal ngắt lệnh ở dấu `&` hoặc báo sai đường dẫn | Gán lại `ROOT` trong nháy đơn. Luôn đặt `"$ROOT"` và `"$SRC"` trong nháy kép khi dùng. |
| Không tìm thấy `python3` hoặc không tạo được venv | Kiểm tra lệnh `command -v python3`. Nếu thiếu, cài Python 3 cho macOS từ [python.org](https://www.python.org/downloads/macos/), mở lại Terminal rồi chạy P00. |
| `No module named cv2` hoặc `PIL` | So `sys.executable` trong notebook với Python ở P00. Chọn lại kernel, kiểm tra `python3 -m pip show opencv-python Pillow` trong venv rồi khởi động lại kernel. |
| Không thấy ảnh hoặc OpenCV trả về `None` | Kiểm tra lại `ls -lh "$SRC"`, `file "$SRC"`, quyền đọc trong Documents, tên tệp và phần mở rộng. Thử mở bằng Pillow để xem lỗi giải mã. |
| Ảnh đảo đỏ và xanh lam hoặc nền trong suốt chuyển đen | Kiểm tra thứ tự kênh tại ranh giới OpenCV và Matplotlib. Khi bỏ alpha, ghép lên nền đã chọn trước. |
| Không xuất được một định dạng | Xem bộ ghi, mode, độ sâu, kích thước và quyền ghi. Thử thư viện còn lại nếu có hỗ trợ. Ghi lỗi đúng định dạng và tiếp tục với các ứng viên khác. |
| ROI rỗng, tỷ lệ sai hoặc ảnh bị kéo méo | Kiểm tra `[y0:y1, x0:x1]`, `k_max`, thứ tự `(W, H)` của resize và lựa chọn chèn viền hoặc cắt vừa khung. |
| Chữ bị cắt hoặc mất dấu | Kiểm tra kích thước chữ, đường cơ sở, vị trí neo và phông Unicode bằng Pillow. |

<a id="sources"></a>

## 11. Tài liệu chính thức để tra cứu

| Nội dung | Nguồn |
|---|---|
| Môi trường và notebook | [Python · venv](https://docs.python.org/3/library/venv.html) · [JupyterLab](https://jupyter.org/install) · [IPython · Cài kernel](https://ipython.readthedocs.io/en/stable/install/kernel_install.html) |
| Cài đặt thư viện | [OpenCV Python](https://pypi.org/project/opencv-python/) · [Pillow](https://pillow.readthedocs.io/en/stable/installation/basic-installation.html) |
| Đọc, lưu và kiểm tra định dạng | [OpenCV · Image codecs](https://docs.opencv.org/4.x/d4/da8/group__imgcodecs.html) · [Pillow · Định dạng tệp](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html) · [Pillow · Image](https://pillow.readthedocs.io/en/stable/reference/Image.html) |
| Không gian màu và hiển thị | [OpenCV · Mã chuyển màu](https://docs.opencv.org/4.x/d8/d01/group__imgproc__color__conversions.html) · [OpenCV · Công thức](https://docs.opencv.org/4.x/de/d25/imgproc_color_conversions.html) · [Matplotlib · imshow](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.imshow.html) |
| Hướng ảnh, resize, vẽ và chữ | [Pillow · ImageOps](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html) · [OpenCV · Biến đổi hình học](https://docs.opencv.org/4.x/da/d54/group__imgproc__transform.html) · [OpenCV · Vẽ hình](https://docs.opencv.org/4.x/d6/d6e/group__imgproc__draw.html) · [Pillow · ImageDraw](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html) |
