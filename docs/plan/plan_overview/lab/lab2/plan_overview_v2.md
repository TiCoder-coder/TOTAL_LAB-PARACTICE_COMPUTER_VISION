# Lab 2 · Toán tử điểm ảnh, lọc tuyến tính và lọc phi tuyến tính

**COMPUTER_VISION · Plan Overview · V2.0 · 25/12/2026**

**Kết quả cần đạt** là một notebook chạy lại được từ đầu trên Windows và macOS. Người xem thấy ảnh gốc, các phiên bản thay đổi độ sáng, độ tương phản, âm bản, cắt ngưỡng, lọc trung bình, lọc Gaussian, làm sắc nét, phát hiện cạnh (Sobel, Prewitt), kernel tùy chỉnh, lọc phi tuyến tính (Median, Bilateral) và bảng so sánh các bộ lọc trên cùng một hình ảnh.

Đề yêu cầu đọc một ảnh cục bộ và thực hiện 11 nội dung. Notebook dùng một ảnh chính xuyên suốt. Các khảo sát tham số, nhiễu mô phỏng, kiểm thử và đo thời gian là phương án thực nghiệm của nhóm. Plan Detail phụ trách tổ chức module, hàm và từng cell.

**Cách đọc kết quả.** Với mỗi nhóm, trình bày câu hỏi, ảnh đầu vào, công thức hoặc kernel, tham số, ảnh đầu ra, bằng chứng và nhận xét. Phân biệt dự đoán trước khi chạy với kết luận sau khi đo.

[5W1H](#scope) · [Môi trường & dữ liệu](#setup) · [Đọc ảnh](#read) · [Điểm ảnh](#point-ops) · [Lọc tuyến tính](#linear) · [Cạnh & kernel](#edges) · [Phi tuyến & so sánh](#nonlinear) · [Nghiệm thu](#verify) · [Tra lỗi](#trouble) · [Tài liệu](#sources)

<a id="scope"></a>

## 01. Tổng quan theo 5W1H

| Câu hỏi | Trả lời cho Lab 2 |
|---|---|
| **What · Làm gì?** | Đọc ảnh từ máy tính, thực hiện toán tử điểm ảnh (độ sáng, độ tương phản, âm bản, cắt ngưỡng), lọc tuyến tính (trung bình, Gaussian, làm sắc nét), phát hiện cạnh (Sobel, Prewitt), thiết kế kernel tùy chỉnh, lọc phi tuyến tính (Median, Bilateral) và so sánh hiệu quả giữa các bộ lọc. |
| **Why · Vì sao?** | Hiểu cách thay đổi trực tiếp từng pixel và cách lọc không gian bằng kernel hoạt động. Biết so sánh sự khác nhau giữa làm mờ, giữ cạnh, làm sắc nét và khử nhiễu. |
| **Who · Ai làm?** | Sinh viên thực hiện kế hoạch, chạy lệnh, kiểm chứng và giải thích kết quả. Giảng viên hoặc thành viên khác có thể chạy lại notebook, quan sát ảnh và đối chiếu bảng số liệu. |
| **Where · Ở đâu?** | Terminal (Windows PowerShell hoặc macOS/Linux) để tạo môi trường và chạy kiểm thử. Notebook chạy trong JupyterLab hoặc VS Code; ảnh nguồn đọc từ thư mục dữ liệu chung của Lab 2 trong dự án. |
| **When · Thứ tự nào?** | P00–P01 chuẩn bị môi trường và kiểm tra dữ liệu, P02 đọc ảnh, P03 toán tử điểm ảnh, P04 lọc tuyến tính, P05 phát hiện cạnh và kernel tùy chỉnh, P06 lọc phi tuyến tính và so sánh, P07 xuất kết quả và chạy lại toàn bộ. |
| **How · Bằng cách nào?** | Dùng OpenCV để lọc ảnh và phát hiện cạnh, NumPy để tính toán mảng và tạo kernel, Pillow để đọc/ghi và kiểm tra ảnh, Matplotlib để hiển thị lưới so sánh, pytest để kiểm thử tự động. |

### Đối chiếu với đề bài

| Yêu cầu | Giai đoạn | Bằng chứng cần có |
|---|---|---|
| Chuẩn bị của nhóm | P00–P01 | Python, thư viện, `pip check`, danh mục dữ liệu thực tế và SHA-256 trước khi chạy. |
| 0. Đọc một hình ảnh từ máy tính | P02 | Ảnh RGB gốc cạnh ảnh xám, thông số kích thước và mã SHA-256 ban đầu. |
| I.1. Thay đổi độ sáng | P03 | Ảnh tăng/giảm độ sáng cạnh ảnh gốc và bảng giá trị min, max, mean. |
| I.2. Thay đổi độ tương phản | P03 | Ảnh tăng/giảm độ tương phản cạnh ảnh gốc và bảng thống kê pixel. |
| I.3. Biến đổi âm bản | P03 | Ảnh âm bản đối chiếu trực tiếp với ảnh gốc. |
| I.4. Cắt ngưỡng (ảnh nhị phân) | P03 | Ảnh nhị phân ở nhiều mức ngưỡng khác nhau từ cùng một ảnh xám. |
| II.1. Lọc trung bình | P04 | Ảnh làm mờ với các kích thước kernel 3×3, 5×5, 7×7. |
| II.2. Lọc Gaussian | P04 | Ảnh làm mờ bằng kernel Gaussian với kích thước và sigma khác nhau. |
| II.3. Làm sắc nét | P04 | So sánh ảnh gốc và ảnh đã lọc trên cùng vùng có cạnh, kiểm tra viền sáng tối. |
| III.1. Phát hiện cạnh Sobel, Prewitt | P05 | Ảnh biên ngang, biên dọc và biên độ tổng hợp cho cả Sobel và Prewitt. |
| III.2. Tự thiết kế kernel | P05 | Bảng ma trận các kernel tùy chỉnh, kết quả lọc và nhận xét hiệu ứng. |
| III.3. So sánh các loại lọc | P06 | Lưới ảnh zoom cùng một vùng chi tiết và bảng MAE, MSE, PSNR, thời gian chạy. |
| III.4. Lọc phi tuyến tính | P06 | Kết quả Median và Bilateral trên ảnh gốc và trên ảnh có nhiễu thử nghiệm. |

### Theo dõi một ảnh từ đầu đến cuối

Ưu tiên `kodim23.png` nếu có. P02 tạo hai đầu vào bất biến là `rgb` và `gray`. P03–P06 lấy đúng bản tương ứng, không truyền kết quả làm mờ sang bước phát hiện cạnh. P06 tạo hai nhánh nhiễu riêng từ `rgb`. Chạy III.4 trước III.3 để đưa đủ bốn bộ lọc vào bảng so sánh. P07 thu kết quả và kiểm tra lại dữ liệu nguồn.

| Phạm vi | Mục đích | Kết quả dùng để kết luận |
|---|---|---|
| Ảnh chính chưa thêm nhiễu | Đáp ứng cả 11 mục trên cùng nội dung | Ảnh toàn cảnh, vùng phóng to, thống kê |
| Hai bản nhiễu của ảnh chính | Đo khả năng khôi phục ảnh tham chiếu | Sai số trước và sau lọc theo từng loại nhiễu |
| Tối đa ba ảnh khác nếu có | Kiểm tra khả năng chạy lại với kích thước và hướng khác | Ghi tên, kích thước, bước đã chạy và lỗi nếu có |

Ảnh tham chiếu là ảnh gốc trước khi thêm nhiễu tổng hợp. Ảnh này vẫn có thể chứa nhiễu tự nhiên.

<a id="setup"></a>

## 02. P00–P01 · Từ Terminal đến notebook

### P00 · Chọn đúng thư mục và tạo môi trường

| 5W1H | Quyết định |
|---|---|
| What / Why | Kiểm tra Python 3, đường dẫn dữ liệu và quyền đọc. Tạo môi trường riêng để tránh cài nhầm thư viện vào Python hệ thống. |
| Who / Where | Sinh viên thực hiện trong Terminal (Windows PowerShell hoặc macOS/Linux) tại thư mục gốc của repository. |
| When / How | Thực hiện trước khi cài gói. Chạy từng khối theo thứ tự và dừng tại lệnh báo lỗi. |

**Bước 1.** Mở Terminal tại thư mục cha của dự án. Nếu đã ở thư mục gốc, bỏ qua lệnh chuyển thư mục. Tên thư mục chứa ký tự `&` nên cần đặt trong dấu nháy.

Windows PowerShell

```powershell
Set-Location -LiteralPath "TOTAL_LAB&PRACTICE_COMPUTER_VISION"
Get-Location
py -3 --version
Get-ChildItem -LiteralPath ".data/lab/lab2" -File -Recurse
```

macOS hoặc Linux

```bash
cd "TOTAL_LAB&PRACTICE_COMPUTER_VISION"
pwd
python3 --version
find .data/lab/lab2 -type f
```

**Thư mục nguồn** là `TOTAL_LAB&PRACTICE_COMPUTER_VISION/.data/lab/lab2`. Tìm ảnh trực tiếp và trong các thư mục con. Cấu hình Kodak dự kiến đặt tại `kodakimagecollection-master/`. Đối chiếu danh sách sau với kết quả đọc thực tế.

| Nhóm dự kiến | Tên rút gọn theo mẫu kodimNN.png |
|---|---|
| Ngang, W × H = 768 × 512 | 01, 02, 03, 05, 11, 15, 16, 20, 21, 22, 23, 24 |
| Dọc, W × H = 512 × 768 | 04, 09, 10, 17, 18, 19 |
| Tổng dự kiến | 18 PNG RGB 8-bit |

Ghi riêng tệp thiếu, dư, trùng tên hoặc khác kích thước. Đề chỉ cần một ảnh đọc được. Giữ nguyên thư mục nguồn, không tự bổ sung ảnh, đổi tên, commit hoặc phân phối dữ liệu.

**Bước 2.** Tạo môi trường ảo `.venv` tại thư mục dự án. Nếu môi trường đã tồn tại và dùng được, bỏ qua bước tạo mới và chỉ kích hoạt lại.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -c "import sys; print(sys.executable); assert sys.prefix != sys.base_prefix"
python -m pip --version
```

Trên macOS/Linux, dùng các lệnh tương ứng sau.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -c "import sys; print(sys.executable); assert sys.prefix != sys.base_prefix"
python -m pip --version
```

**Đạt P00** khi Python thuộc môi trường dự án, thư mục dữ liệu đọc được và có ảnh ứng viên. Nếu dự án đã có môi trường hoặc tệp khóa phiên bản, ưu tiên dùng cấu hình đó.

### P01 · Cài thư viện và công cụ notebook

| 5W1H | Quyết định |
|---|---|
| What / Why | Cài đủ thư viện xử lý ảnh, kiểm thử và gắn notebook với đúng Python vừa tạo. |
| Who / Where | Sinh viên cài trong Terminal đã kích hoạt môi trường ảo, sau đó kiểm tra lại trong notebook. |
| When / How | Sau P00, trước mọi thao tác trên ảnh. Dùng `python -m pip` để chắc chắn cài vào đúng môi trường. |

**Bước 3.** Cài các thư viện bắt buộc và công cụ chạy notebook, kiểm thử.

```powershell
python -m pip install --upgrade pip
python -m pip install opencv-python numpy Pillow matplotlib
python -m pip install jupyterlab ipykernel pytest nbformat nbclient
python -m pip check
python -c "import cv2, PIL, numpy, matplotlib; print('OpenCV', cv2.__version__); print('Pillow', PIL.__version__); print('NumPy', numpy.__version__); print('Matplotlib', matplotlib.__version__)"
```

| Tên gói khi cài | Tên dùng trong Python | Công dụng |
|---|---|---|
| `opencv-python` | `cv2` | Đọc ảnh, lọc không gian, phát hiện cạnh và xử lý màu. |
| `numpy` | `numpy` | Tính toán mảng pixel, tránh tràn số và tạo kernel tùy chỉnh. |
| `Pillow` | `PIL` | Đọc/ghi ảnh và kiểm tra thông tin tệp. |
| `matplotlib` | `matplotlib.pyplot` | Hiển thị ảnh gốc và lưới so sánh trong notebook. |
| `jupyterlab`, `ipykernel`, `pytest`, `nbformat`, `nbclient` | Công cụ chạy & kiểm thử | Mở notebook, thực thi kiểm thử và xác nhận notebook chạy sạch. |

Chỉ cài một biến thể OpenCV trong cùng môi trường (Lab 2 chọn `opencv-python`). Không cần cài gói tên `cv2` hay `PIL`.

**Bước 4.** Đăng ký kernel cho môi trường ảo rồi khởi động JupyterLab từ thư mục dự án.

```powershell
python -m ipykernel install --user --name cv-lab2 --display-name "Python 3 (CV Lab 2)"
jupyter kernelspec list
jupyter lab
```

Khi mở `src/lab/lab_2/notebook/notebook_lab2.ipynb` trong JupyterLab hoặc VS Code, chọn kernel **Python 3 (CV Lab 2)**.

**Bước 5.** Dùng một cell kiểm tra ở đầu notebook để phát hiện sớm nếu chọn nhầm kernel hoặc sai đường dẫn dữ liệu.

```python
from pathlib import Path
import sys
import cv2
import PIL
import numpy as np
import matplotlib.pyplot as plt

import hashlib
import platform

cwd = Path.cwd().resolve()
rel = Path(".data/lab/lab2")
root = next((p for p in (cwd, *cwd.parents) if (p / rel).is_dir()), None)
if root is None:
    raise FileNotFoundError(f"Không tìm thấy {rel} từ {cwd}")
data_dir = root / rel

def inventory():
    return {
        p.relative_to(data_dir).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(data_dir.rglob("*")) if p.is_file()
    }

before = inventory()
images = [p for p in before if Path(p).suffix.lower() in {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}]
if not images:
    raise FileNotFoundError(f"Không có ảnh phù hợp trong {data_dir}")
print(platform.platform(), sys.executable, sys.version)
print(cv2.__version__, PIL.__version__, np.__version__)
print(data_dir, len(images), images)
```

Lưu `before` vào manifest của lần chạy trước khi lọc. Lập bảng từng ảnh gồm đường dẫn tương đối, kích thước, định dạng, mode, trạng thái giải mã và SHA-256. Phân biệt số tệp có đuôi ảnh và số ảnh giải mã thành công.

**Đạt P01** khi import thành công, `pip check` sạch, kernel đúng và đã xác định thư mục nguồn từ thư mục gốc hoặc thư mục notebook.

<a id="read"></a>

## 03. P02 · Đọc và hiển thị đúng ảnh

| 5W1H | Quyết định |
|---|---|
| What / Why | Đọc ảnh đại diện và tạo một bản RGB chuẩn cùng một bản ảnh xám cho toàn bộ bài, tránh đảo đỏ và xanh lam. |
| Who / Where | Sinh viên thực hiện trong notebook, đọc ảnh từ `.data/lab/lab2/kodakimagecollection-master/`. |
| When / How | Sau khi chọn đúng kernel. Kiểm tra tệp tồn tại, giải mã, chuyển hệ màu, hiển thị rồi ghi lại thông số. |

**Chọn đầu vào.** Khai báo `IMAGE_REL` tương đối với `data_dir`, mặc định `kodakimagecollection-master/kodim23.png`. Nếu thiếu, tìm đúng tên trong danh mục. Khi có nhiều bản trùng tên hoặc không tìm thấy, chọn rõ đường dẫn hợp lệ từ danh mục và ghi lại lựa chọn. Không thay ảnh giữa các phép. Dùng ảnh RGB 8-bit cho thí nghiệm chuẩn. Nếu dùng ảnh xám, chuyển thành ba kênh giống nhau. Với ảnh có alpha hoặc độ sâu khác 8-bit, chọn ảnh phù hợp khác hoặc mô tả phép chuyển đổi trước khi dùng.

1. **Kiểm tra bằng Pillow.** Mở ảnh bằng `Image.open` trong khối `with`, gọi `load()` để buộc giải mã và ghi nhận `format`, `mode`, `size`.
2. **Đọc bằng OpenCV.** Gọi `cv2.imread(..., cv2.IMREAD_COLOR)`. Kiểm tra kết quả khác `None` và không rỗng trước khi truy cập `shape` hoặc gọi `cv2.cvtColor`.
3. **Chuẩn hóa hệ màu.** Đổi `BGR` sang `RGB` bằng `cv2.COLOR_BGR2RGB` để dùng chung cho NumPy và Matplotlib. Tạo thêm bản ảnh xám `gray` bằng `cv2.COLOR_RGB2GRAY` với hình dạng `(H, W)` để dùng cho cắt ngưỡng và phát hiện cạnh.
4. **Ghi nhận thông số và dấu vết ảnh gốc.** Lưu `H, W = rgb.shape[:2]`, kiểu dữ liệu, số kênh và mã băm SHA-256 của tệp gốc để cuối bài xác nhận ảnh không bị chỉnh sửa.
5. **Hiển thị ngay trong notebook.** Đặt ảnh RGB và ảnh xám cạnh nhau bằng Matplotlib, ẩn trục tọa độ và ghi tiêu đề kèm kích thước. Không cần mở cửa sổ `cv2.imshow` hay gọi `waitKey`.

**Quy ước dữ liệu**

| Đối tượng | Quy ước |
|---|---|
| Ảnh màu và xám | RGB `(H,W,3)` và gray `(H,W)`, uint8. Pillow trả kích thước theo `(W,H)`. Kiểm tra RGB PNG bằng đối chiếu với Pillow trên cùng tệp. |
| Tính toán | Chuyển sang float32 trước số học và lọc có trọng số âm. Với ảnh cường độ, quy ước `Q(z) = np.rint(np.clip(z, 0, 255)).astype(np.uint8)`. Giữ nguyên đáp ứng có dấu cho đến bước hiển thị. |
| Hiển thị | RGB dùng trực tiếp, xám dùng `cmap="gray", vmin=0, vmax=255`. Lưu PNG RGB bằng Pillow hoặc chuyển RGB sang BGR trước `cv2.imwrite`. |
| Vùng quan sát (ROI) | Chọn một vùng có cạnh và một vùng tương đối phẳng trên ảnh gốc. Lưu `(x0,y0,x1,y1)` với `0 ≤ x0 < x1 ≤ W`, `0 ≤ y0 < y1 ≤ H`. Lọc toàn ảnh rồi cắt `img[y0:y1, x0:x1]` và phóng cùng tỷ lệ bằng nearest-neighbor. |
| Bảo toàn | Lưu bản sao RGB và gray để đối chiếu cuối bài. Chỉ vẽ khung ROI trên bản sao hiển thị. |

**Đạt P02** khi thấy đúng ảnh, đúng chiều, không bị đảo đỏ và xanh lam, đồng thời ghi nhận đủ `W × H`, số kênh, kiểu dữ liệu và mã SHA-256 ban đầu.

<a id="point-ops"></a>

## 04. P03 · Toán tử điểm ảnh

| 5W1H | Quyết định |
|---|---|
| What / Why | Thay đổi trực tiếp từng giá trị pixel để điều chỉnh độ sáng, độ tương phản, tạo ảnh âm bản và ảnh nhị phân. |
| Who / Where | Sinh viên chạy trong notebook, luôn bắt đầu từ bản sao của `rgb` hoặc `gray` ở P02. |
| When / How | Sau P02. Chạy độc lập từng phép biến đổi từ ảnh gốc, không chồng kết quả phép trước lên phép sau. |

Mỗi giá trị đầu ra chỉ phụ thuộc pixel cùng vị trí. Ba phép đầu áp dụng độc lập trên từng kênh RGB. Cắt ngưỡng áp dụng trên gray. Mỗi biến thể dùng ảnh P02, kể cả khi tham số thay đổi.

| Yêu cầu | Công thức | Tham số gợi ý | Điều cần quan sát |
|---|---|---|---|
| I.1. Độ sáng | `Q(I + β)` | β ∈ {−60, −30, 30, 60} | Dịch mức sáng, theo dõi mất chi tiết khi bão hòa. |
| I.2. Tương phản | `Q(αI)` | α ∈ {0.5, 0.8, 1.3, 1.8} | Nhân quanh 0 làm thay đổi cả trung bình. Trước clipping, chênh lệch giữa hai mức tăng theo α. Sau clipping, hai mức khác nhau có thể trùng nhau. |
| I.3. Âm bản | `255 − I` | Một lần đảo | Kiểm tra tổng từng cặp gốc và âm bản bằng 255. |
| I.4. Ngưỡng | `np.where(gray > T, 255, 0).astype(np.uint8)` | T ∈ {64, 128, 192} | Dùng cùng quy ước với THRESH_BINARY. Pixel bằng T về đen. |

1. Thực hiện từng phép bằng mảng `float32` trước khi cắt vào `[0, 255]` và đổi về `uint8`. Kiểm tra ví dụ biên: `240 + 30` phải cho `255`, không quay vòng về `14`.
2. Hiển thị lưới ảnh so sánh cạnh ảnh gốc cho từng nhóm I.1, I.2, I.3 và I.4.
3. Với ảnh màu, ghi min, max, mean, std từng kênh và tỷ lệ giá trị nằm ngoài [0,255] trước khi cắt. So sánh histogram cùng 256 mức trên cùng thang trục. Với ảnh nhị phân, ghi tỷ lệ pixel trắng. Tập giá trị được phép là {0,255}, một mức có thể vắng mặt.
4. Kiểm tra β = 0 và α = 1 cho ảnh gốc, âm bản hai lần khôi phục đầu vào, `[127,128,129]` tại T = 128 cho `[0,0,255]`. Tỷ lệ trắng không tăng khi tăng T.

**Đạt P03** khi đủ cả bốn phép biến đổi, không có lỗi tràn số `uint8` và notebook giải thích được tác động của từng tham số.

<a id="linear"></a>

## 05. P04 · Lọc tuyến tính

| 5W1H | Quyết định |
|---|---|
| What / Why | Áp dụng kernel (ma trận trọng số) trượt trên ảnh để làm mờ, giảm nhiễu nhẹ và làm sắc nét các đường biên. |
| Who / Where | Sinh viên chạy trong notebook, dùng lại `rgb` chuẩn của P02. |
| When / How | Sau P03. So sánh nhiều kích thước kernel để nhìn rõ sự đánh đổi giữa độ mịn và độ mất chi tiết. |

Với kernel lẻ có tâm ở giữa, tính từng kênh theo `R[y,x] = ΣᵢΣⱼ K[i,j] I[y+i,x+j]`, trong đó i,j là độ lệch quanh tâm. Đây là phép tương quan của `filter2D`. Tích chập toán học lật kernel 180° trước khi áp dụng. Hai kết quả trùng với kernel đối xứng qua tâm. Dùng `BORDER_REPLICATE` cho các phép lọc hỗ trợ chọn biên để thống nhất với Median. Giữ kích thước ảnh.

| Yêu cầu | Cách tạo kernel / Hàm OpenCV | Tham số gợi ý | Điều cần quan sát |
|---|---|---|---|
| **II.1. Lọc trung bình** | `np.ones((k, k), np.float32) / (k * k)` qua `cv2.filter2D` | `k = 3, 5, 7` | Kernel càng lớn ảnh càng mờ, cạnh bị nhòe đều theo mọi hướng. |
| II.2. Gaussian | `GaussianBlur`, đặt sigmaX = sigmaY = σ | k = 5 với σ = 0.8, 1.2, 2.0. Thêm k = 3, 7 với σ = 1.2 | So sánh từng biến khi giữ cố định biến kia. |
| II.3. Làm sắc nét | `[[0,-s,0],[-s,1+4s,-s],[0,-s,0]]` | s = 1.0, 1.5 | Kiểm tra cạnh, quầng sáng tối, nhiễu và bão hòa. |

1. Mean cho mỗi vị trí trọng số `1/k²`. Đối chiếu với `cv2.blur` cùng biên trên float32. Gaussian dùng trọng số tỷ lệ với `exp(−(i²+j²)/(2σ²))`, chia cho tổng trọng số. In ma trận đại diện và kiểm tra tổng gần 1.
2. Sharpen cộng vào pixel tâm lượng `s × (4I_tâm − tổng bốn láng giềng trực tiếp)`. Với tâm 100 và bốn láng giềng đều 90, s = 1 cho 140. Vùng hằng được giữ nguyên vì tổng kernel bằng 1.
3. Dùng float32 và Q cho đầu ra cường độ. Trình bày ảnh gốc, lưới biến thể và hai ROI. Nếu báo cáo MAE hoặc PSNR so với ảnh chưa thêm nhiễu, chỉ diễn giải mức thay đổi so với gốc. PSNR cao không chứng minh ảnh sắc nét hơn.

> [!WARNING]
> **Lưu ý dễ nhầm:** **Lọc trung bình** (II.1) là lọc tuyến tính dùng kernel trung bình (`cv2.filter2D` hoặc `cv2.blur`). Hàm `cv2.medianBlur` là **lọc trung vị** (phi tuyến tính), chỉ sử dụng ở mục III.4.

**Đạt P04** khi có đủ ba loại lọc, phân biệt được độ mờ của lọc trung bình với Gaussian và thấy rõ hiệu ứng tăng cường cạnh của làm sắc nét.

<a id="edges"></a>

## 06. P05 · Phát hiện cạnh và kernel tùy chỉnh

| 5W1H | Quyết định |
|---|---|
| What / Why | Tìm ranh giới các vùng có độ sáng thay đổi mạnh bằng gradient và tự thiết kế kernel để tạo nhiều hiệu ứng khác nhau. |
| Who / Where | Sinh viên chạy trên `gray` (cho phát hiện cạnh) và `rgb` (cho kernel tùy chỉnh). |
| When / How | Sau P04. Tính đạo hàm trên `float32` để không làm mất các giá trị âm. |

### 6.1. Phát hiện cạnh bằng Sobel và Prewitt (III.1)

Chọn x tăng sang phải, y tăng xuống dưới. Dùng các ma trận theo quy ước tương quan.

| Toán tử | Kx | Ky | Hệ số chia khi so sánh |
|---|---|---|---|
| Sobel | `[[-1,0,1],[-2,0,2],[-1,0,1]]` | `[[-1,-2,-1],[0,0,0],[1,2,1]]` | 8 |
| Prewitt | `[[-1,0,1],[-1,0,1],[-1,0,1]]` | `[[-1,-1,-1],[0,0,0],[1,1,1]]` | 6 |

1. Tính Gx, Gy trên gray bằng `cv2.Sobel` với ksize = 3, scale = 1 và cặp bậc (1,0), (0,1). Prewitt dùng `filter2D`. Cả hai dùng CV_32F, cùng biên. Lưu đáp ứng thô có dấu. Gx đo biến thiên theo x nên nhấn mạnh cạnh dọc. Gy nhấn mạnh cạnh ngang.
2. Chia hai thành phần cho hệ số tương ứng để cùng trả về 1 trên dốc tăng một mức mỗi pixel theo trục xét ở vùng trong ảnh. Tính `M = np.hypot(Gx, Gy)` từ hai thành phần đã chia. Chỉ lấy trị tuyệt đối nếu hiển thị riêng độ lớn từng thành phần.
3. Lưới 2 hàng × 3 cột gồm Gx, Gy, M. Dùng chung thang đối xứng [−A,A] cho bốn ảnh có dấu, A là trị tuyệt đối lớn nhất. Dùng chung [0,B] cho hai ảnh M, B là cực đại chung. Nếu A hoặc B bằng 0, dùng 1 làm cận hiển thị. Tránh kéo giãn riêng từng ảnh.
4. Đối chiếu trên cạnh mạnh, chi tiết mảnh và vùng phẳng. Kiểm tra ảnh hằng cho gradient 0 và đảo chiều bậc sáng làm đổi dấu đạo hàm. Giải thích ảnh hưởng của trọng số giữa, không xếp hạng bằng độ sáng bản đồ cạnh.

### 6.2. Tự thiết kế kernel (III.2)

Thiết kế từ hiệu ứng mong muốn. Tổng hệ số S quyết định đáp ứng trên vùng hằng c theo `R = cS`. Lọc RGB từng kênh bằng `filter2D` với CV_32F. Lưu R trước bước hiển thị.

| Kernel | Ma trận hoặc quy tắc dựng | S | Hiển thị và mục đích |
|---|---|---:|---|
| identity | `[[0,0,0],[0,1,0],[0,0,0]]` | 1 | Q(R), đối chứng giữ nguyên |
| emboss | `[[-2,-1,0],[-1,0,1],[0,1,2]]` | 0 | Q(128 + R), vùng phẳng xám, hai hướng sáng tối tạo cảm giác nổi |
| edge_outline | `[[-1,-1,-1],[-1,8,-1],[-1,-1,-1]]` | 0 | Q(abs(R)), hiện cả hai cực tính trên nền tối |
| horizontal_motion | Ma trận 7×7 toàn 0 trừ hàng thứ tư gồm bảy số 1/7 | 1 | Q(R), nhòe theo chiều ngang |

Để thể hiện quá trình tự thiết kế, chọn thêm `K_mix(λ) = (1−λ)I₇ + λK_motion`, với I₇ là kernel 7×7 chỉ có tâm bằng 1. Thử λ = 0.25 và 0.75. Dự đoán khi tăng λ, chi tiết biến đổi theo x bị làm mượt mạnh hơn. Kiểm tra tổng bằng 1, so sánh trên cùng ROI và giải thích kết quả quan sát. Đây là biến thể mở rộng của nhóm.

In từng ma trận, kích thước, tổng, min/max hệ số, min/max đáp ứng thô và công thức hiển thị. Dùng ảnh gốc làm đối chứng cho lưới hiệu ứng.

**Đạt P05** khi hiển thị đủ biên ngang, biên dọc, biên độ cạnh cho cả Sobel lẫn Prewitt và có đủ lưới ảnh cùng bảng thông số cho các kernel tự thiết kế.

<a id="nonlinear"></a>

## 07. P06 · Lọc phi tuyến tính và so sánh các bộ lọc

| 5W1H | Quyết định |
|---|---|
| What / Why | Tìm hiểu hai bộ lọc phi tuyến tính phổ biến là Median và Bilateral, sau đó so sánh công bằng các bộ lọc trên cùng một ảnh. |
| Who / Where | Thực hiện trên ảnh gốc và hai bản ảnh có nhiễu tổng hợp tạo bằng seed cố định. |
| When / How | Sau P05. Đánh giá cả bằng mắt (vùng phóng to) lẫn bằng số (`MAE`, `MSE`, `PSNR`, thời gian chạy). |

### 7.1. Khảo sát hai bộ lọc phi tuyến (III.4)

- **Median** dùng `cv2.medianBlur(rgb, k)`, k = 3, 5, 7 trên uint8. Lấy trung vị từng kênh trong cửa sổ. Giá trị cực đoan đơn lẻ ít ảnh hưởng tới trung vị, nhưng chi tiết mỏng cũng có thể biến mất. Kiểm tra cửa sổ 3×3 có tám số 100 và một số 255 cho trung vị 100.
- **Bilateral** dùng `cv2.bilateralFilter(rgb, d, sigmaColor, sigmaSpace, borderType=cv2.BORDER_REPLICATE)` với (5,50,50) và (9,75,75). Trọng số phụ thuộc cả khoảng cách không gian và độ khác màu so với tâm. Tăng sigmaColor cho phép trộn các màu khác nhau nhiều hơn. SigmaSpace điều khiển mức suy giảm theo khoảng cách trong miền d. Giữ RGB xuyên suốt. Khi thay cả ba tham số chỉ kết luận về cấu hình tổng thể.
- Chạy trên ảnh gốc trước. Đặt Median và Bilateral cạnh Mean và Gaussian cùng ảnh gốc, phóng hai ROI. Nhận xét độ mịn, mức giữ cạnh, mất chi tiết và dấu hiệu bất thường.

### 7.2. Tạo đầu vào dùng chung

Dùng `np.random.SeedSequence(42).spawn(2)` tạo hai seed con theo thứ tự Gaussian rồi muối tiêu. Tạo một `np.random.default_rng` cho mỗi seed. Tạo mỗi ảnh nhiễu đúng một lần và lưu PNG cùng mã băm.

| Kịch bản | Cách tạo từ RGB gốc | Kiểm tra |
|---|---|---|
| Gốc | Không thêm nhiễu | Ảnh tham chiếu chung |
| Gaussian | Cộng nhiễu chuẩn độc lập theo phần tử, trung bình 0, σ = 20 trên thang 0–255, sau đó Q | Đo thống kê nhiễu trước clipping. Sau clipping phân phối có thể thay đổi. |
| Muối tiêu | Lấy ngẫu nhiên n = round(0.03HW) vị trí khác nhau, không hoàn lại. Gán n//2 vị trí về 0 và phần còn lại về 255 trên cả ba kênh. | Ghi số vị trí đã chọn. Số pixel thực sự đổi có thể thấp hơn nếu đã đen hoặc trắng. |

### 7.3. So sánh trên cùng một hình ảnh (III.3)

Cố định cấu hình trước khi đo. Mỗi kịch bản có năm dòng, tổng cộng 15 dòng. Bộ lọc đều nhận cùng mảng RGB uint8 của kịch bản. Các phép lọc không nối tiếp nhau.

| Phương án | Cấu hình chuẩn | Vai trò |
|---|---|---|
| Không lọc | Giữ nguyên đầu vào | Mốc sai số trước lọc |
| Mean | 5×5 | Trung bình đều |
| Gaussian | 5×5, σ = 1.2 | Trung bình có trọng số |
| Median | 5×5 | Trung vị |
| Bilateral | d = 5, sigmaColor = 50, sigmaSpace = 50 | Làm mịn theo khoảng cách và màu |

Kích thước danh nghĩa tương tự không bảo đảm miền hỗ trợ hay độ mờ tương đương. Báo cáo theo cấu hình cụ thể. Sharpen và kernel hiệu ứng được so sánh riêng ở P04–P05 vì mục tiêu khác khử nhiễu.

**Cách đo.** Đặt X là RGB tham chiếu, Y là kết quả uint8 sau lọc hoặc đầu vào chưa lọc. Ép cả hai sang float64 trước khi trừ. Tính trên toàn ảnh, N = H × W × 3 và e = Y − X.

- MAE = Σ abs(e) / N, sai lệch tuyệt đối trung bình theo phần tử.
- MSE = Σ e² / N, nhạy hơn với sai số lớn.
- PSNR = 10 log₁₀(255² / MSE) dB. Khi MSE = 0, ghi +∞. MSE và PSNR cho cùng thứ tự chất lượng khi cùng miền giá trị.
- Trong từng kịch bản nhiễu, tính ΔMAE = MAE trước lọc − MAE sau lọc. Giá trị dương cho thấy sai số tuyệt đối giảm. Không lấy hiệu hai PSNR vô hạn.
- Dùng `time.perf_counter_ns()` đo trên cùng máy, khởi động thử 3 lần rồi đo 20 lần mỗi cấu hình. Báo trung vị theo ms, chia ns cho 10⁶. Tính cả ép kiểu và Q cần thiết để trả RGB uint8. Loại thời gian đọc, sinh nhiễu, đo sai số, vẽ và ghi tệp. Mốc không lọc ghi N/A cho thời gian.

**Cách đọc bảng.** Với từng ảnh nhiễu, so kết quả với đầu vào chưa lọc và chỉ ra bộ lọc giảm MAE nhiều nhất, bộ lọc có PSNR cao nhất và bộ lọc nhanh nhất. Đối chiếu lại trên ROI có cạnh và vùng phẳng. Nếu sai số giảm nhưng chi tiết mất, mô tả cả hai. Giới hạn kết luận trong ảnh, seed, tham số và máy đã đo.

**Đạt P06** khi có đủ kết quả Median và Bilateral, lưới phóng to cùng một vùng chi tiết và bảng so sánh số liệu đo từ lần chạy thật.

<a id="verify"></a>

## 08. P07 · Xuất kết quả và nghiệm thu

| 5W1H | Quyết định |
|---|---|
| What / Why | Lưu các ảnh kết quả vào thư mục riêng, chạy kiểm thử và chứng minh notebook chạy lại được từ đầu. |
| Who / Where | Kết quả lưu tại `src/lab/lab_2/output/<run_id>/` (không commit). Kiểm thử chạy bằng `pytest`. |
| When / How | Sau P06. Tuyệt đối không ghi đè dữ liệu trong `.data/lab/lab2/`. |

### 8.1. Những gì phải nhìn thấy sau một lần chạy

| Phần | Kết quả cần giữ | Kiểm tra chính |
|---|---|---|
| P00–P02 | Phiên bản, danh mục thực, SHA-256, ảnh RGB và xám, tọa độ ROI | Đúng kernel, màu, kích thước và ảnh chính. |
| P03 | Ảnh độ sáng, độ tương phản, âm bản, cắt ngưỡng và bảng thống kê | Không tràn số `uint8`, đủ 4 phép biến đổi. |
| P04 | Lưới Mean, Gaussian, Sharpen và ROI | Kiểm tra tổng hệ số và phản ứng trên vùng hằng. |
| P05 | Ảnh `Gx`, `Gy`, biên độ Sobel/Prewitt và lưới kernel tùy chỉnh | Không mất đạo hàm âm, đủ bảng ma trận kernel. |
| P06 | Ảnh Median, Bilateral, zoom crop vùng chi tiết và bảng so sánh nhiễu | Có đủ `MAE`, `MSE`, `PSNR` và thời gian chạy. |
| P07 | Manifest trước/sau và danh sách kết quả | Không thay đổi nguồn, đọc lại được PNG. |

Mỗi lần chạy tạo thư mục riêng với run_id duy nhất. Dùng `manifest.json` ghi môi trường, đường dẫn tương đối, hash, ROI, seed và tham số. Lưu `point_stats.csv`, `kernels.csv`, `comparison.csv` cùng các thư mục ảnh P02–P06. Dùng tên gồm mã yêu cầu, kịch bản và tham số để tránh ghi đè. Lưu gradient thô dưới dạng NPY nếu cần tính lại. Đọc lại PNG để so kích thước, kiểu và giá trị với mảng đã xuất.

Mẫu bảng dưới đây minh họa cách ghi một phần của 15 dòng. Mỗi tổ hợp kịch bản và phương án chỉ xuất hiện một lần.

| Kịch bản | Phương án | Tham số | MAE | MSE | PSNR (dB) | ΔMAE | Trung vị (ms) |
|---|---|---|---:|---:|---:|---:|---:|
| Gốc | Không lọc | — | 0 | 0 | +∞ | N/A | N/A |
| Gaussian | Không lọc | — | — | — | — | 0 | N/A |
| Gaussian | Mean | 5×5 | — | — | — | — | — |
| Muối tiêu | Median | 5×5 | — | — | — | — | — |

Các giá trị cố định là hệ quả của định nghĩa. Dấu gạch ngang dành cho thông tin chờ đo hoặc tham số không có.

**Kiểm thử của nhóm.** Từ gốc dự án chạy `python -m pytest src/lab/lab_2 -q` khi đã triển khai test. Kiểm tra số test thực sự được thu thập. Dùng bốn nhóm sau theo quy ước dự án.

| Nhóm | Ca kiểm tra |
|---|---|
| config/__tests__ | Tìm root, đường dẫn có &, tệp thiếu, tham số không hợp lệ |
| src/__tests__ | Biên số học P03, kernel P04–P05, Median, cùng seed, MAE và MSE bằng 1 khi mọi phần tử lệch 1 |
| notebook/__tests__ | Thực thi từ kernel mới qua nbclient với allow_errors=False, đúng thư mục làm việc và đủ đầu ra |
| __tests__ | Chạy tích hợp, kiểm tra 15 tổ hợp, ảnh xuất và manifest nguồn trước/sau |

### 8.2. Danh sách kiểm tra trước khi hoàn thành

- [ ] Khởi động lại kernel và chạy **Restart Kernel and Run All Cells** không lỗi (`allow_errors=False`).
- [ ] Bao phủ đủ **11/11 yêu cầu** (I.1–I.4, II.1–II.3, III.1–III.4) kèm bước chuẩn bị môi trường và đọc ảnh.
- [ ] Toàn bộ file code, test, CSS và code cell notebook **không có chú thích (comment) hay icon/emoji**.
- [ ] Bốn tầng kiểm thử (`config/__tests__`, `src/__tests__`, `notebook/__tests__`, `__tests__`) đều đạt.
- [ ] `inventory() == before` cho toàn bộ thư mục nguồn. RGB và gray vẫn bằng bản sao ban đầu. Chạy thêm trên các ảnh khác nếu có và ghi lại phạm vi đã kiểm tra.
- [ ] Phần kết luận chỉ nêu số liệu đo thực tế từ lần chạy thật, không ước lượng hay viết tay.

**Kết thúc phiên.** Lưu notebook kèm đầu ra, dừng JupyterLab bằng `Ctrl+C` trong Terminal rồi chạy `deactivate` để thoát môi trường ảo.

Mở lại từ gốc dự án bằng cách kích hoạt môi trường như P00, chạy `jupyter lab` và chọn kernel đã đăng ký. Chỉ ghi hệ điều hành đã chạy thành công khi có log thực tế.

<a id="trouble"></a>

## 09. Tra lỗi theo hiện tượng

| Hiện tượng | Thao tác xử lý |
|---|---|
| Terminal ngắt lệnh ở dấu `&` hoặc khoảng trắng | Luôn đặt đường dẫn trong dấu nháy kép. |
| `No module named cv2` hoặc `PIL` | Kiểm tra lại `sys.executable` trong notebook, chọn đúng kernel của `.venv` rồi khởi động lại kernel. |
| Ảnh bị đảo đỏ và xanh lam | Kiểm tra bước `cv2.COLOR_BGR2RGB` ngay sau khi đọc bằng OpenCV. |
| Ảnh tăng/giảm độ sáng xuất hiện mảng màu lạ | Chưa ép `float32` và gọi `np.clip(..., 0, 255)` trước khi ép về `uint8`. |
| Cạnh Sobel hoặc Prewitt bị mất một nửa | Đang lọc trực tiếp trên `uint8` làm mất giá trị âm; chuyển sang `cv2.CV_32F` trước khi tính biên độ. |
| Lỗi `GaussianBlur` hoặc `medianBlur` | Kiểm tra kích thước kernel phải là số nguyên dương lẻ (`3, 5, 7, ...`). |
| Nhiễu khác giữa các bộ lọc | So hash đầu vào, thứ tự seed con và việc sinh nhiễu trong vòng lặp. |
| Ảnh emboss hoặc outline mất chi tiết | Kiểm tra đáp ứng âm trước Q và quy tắc hiển thị riêng. |
| Hai bản đồ cạnh sáng tương tự bất thường | Kiểm tra hệ số chia và thang hiển thị chung. |
| PSNR vô hạn | Xác nhận hai mảng giống nhau, kiểm tra có dùng nhầm ảnh tham chiếu làm kết quả hay không. |

<a id="sources"></a>

## 10. Tài liệu chính thức để tra cứu

| Nội dung | Nguồn |
|---|---|
| Môi trường và notebook | [Python · venv](https://docs.python.org/3/library/venv.html) · [JupyterLab](https://jupyter.org/install) · [IPython · Cài kernel](https://ipython.readthedocs.io/en/stable/install/kernel_install.html) |
| Cài đặt thư viện | [OpenCV Python](https://pypi.org/project/opencv-python/) · [Pillow](https://pillow.readthedocs.io/en/stable/installation/basic-installation.html) · [NumPy](https://numpy.org/install/) |
| Đọc và hiển thị ảnh | [OpenCV · Image codecs](https://docs.opencv.org/4.x/d4/da8/group__imgcodecs.html) · [OpenCV · Color conversions](https://docs.opencv.org/4.x/d8/d01/group__imgproc__color__conversions.html) · [Pillow · Image](https://pillow.readthedocs.io/en/stable/reference/Image.html) · [Matplotlib · imshow](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.imshow.html) |
| Toán tử điểm ảnh và cắt ngưỡng | [NumPy · clip](https://numpy.org/doc/stable/reference/generated/numpy.clip.html) · [NumPy · where](https://numpy.org/doc/stable/reference/generated/numpy.where.html) · [OpenCV · Thresholding](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) |
| Lọc tuyến tính và phi tuyến tính | [OpenCV · Image Filtering](https://docs.opencv.org/4.x/d4/d86/group__imgproc__filter.html) · [OpenCV · Smoothing Images](https://docs.opencv.org/4.x/d4/d13/tutorial_py_filtering.html) |
| Phát hiện cạnh và gradient | [OpenCV · Image Gradients](https://docs.opencv.org/4.x/d5/d0f/tutorial_py_gradients.html) · [OpenCV · Sobel](https://docs.opencv.org/4.x/d4/d86/group__imgproc__filter.html#gacea54f142e81b6758cb6f375ce782c8d) · [OpenCV · Laplacian](https://docs.opencv.org/4.x/d4/d86/group__imgproc__filter.html#gad78703e4c8fe703d479c1860d76429e6) |
| Kiểm thử | [pytest](https://docs.pytest.org/) · [nbclient](https://nbclient.readthedocs.io/en/latest/client.html) |

