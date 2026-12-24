# Lab 2 · Toán tử điểm ảnh, lọc tuyến tính và lọc phi tuyến tính

**COMPUTER_VISION  ·  Plan Overview  ·  V1.0  ·  23/12/2026**

**Kết quả cần đạt** là một notebook chạy lại được từ đầu trên Windows và macOS. Người xem thấy ảnh gốc, các phiên bản thay đổi độ sáng, độ tương phản, âm bản, cắt ngưỡng, lọc trung bình, lọc Gaussian, làm sắc nét, phát hiện cạnh (Sobel, Prewitt), kernel tùy chỉnh, lọc phi tuyến tính (Median, Bilateral) và bảng so sánh các bộ lọc trên cùng một hình ảnh.

Tài liệu này mô tả quy trình, tham số thử nghiệm, cách quan sát kết quả và điều kiện hoàn thành. Việc chia module, tổ chức mã nguồn, thiết kế hàm và triển khai từng cell được quyết định ở **[Plan Detail](../../../plan_detail/lab/lab2/plan_detail_lab2.md)**. Các tên đầu ra bên dưới là gợi ý để dễ đối chiếu khi chạy.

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
| 0. Chuẩn bị môi trường & dữ liệu | P00–P01 | Đường dẫn Python, phiên bản thư viện, kết quả `pip check` và danh sách 18 ảnh Kodak. |
| 0. Đọc một hình ảnh từ máy tính | P02 | Ảnh RGB gốc cạnh ảnh xám, thông số kích thước và mã SHA-256 ban đầu. |
| I.1. Thay đổi độ sáng | P03 | Ảnh tăng/giảm độ sáng cạnh ảnh gốc và bảng giá trị min, max, mean. |
| I.2. Thay đổi độ tương phản | P03 | Ảnh tăng/giảm độ tương phản cạnh ảnh gốc và bảng thống kê pixel. |
| I.3. Biến đổi âm bản | P03 | Ảnh âm bản đối chiếu trực tiếp với ảnh gốc. |
| I.4. Cắt ngưỡng (ảnh nhị phân) | P03 | Ảnh nhị phân ở nhiều mức ngưỡng khác nhau từ cùng một ảnh xám. |
| II.1. Lọc trung bình | P04 | Ảnh làm mờ với các kích thước kernel 3×3, 5×5, 7×7. |
| II.2. Lọc Gaussian | P04 | Ảnh làm mờ bằng kernel Gaussian với kích thước và sigma khác nhau. |
| II.3. Làm sắc nét | P04 | Ảnh sau khi tăng cường cạnh cạnh ảnh gốc và vùng phóng to chi tiết. |
| III.1. Phát hiện cạnh Sobel, Prewitt | P05 | Ảnh biên ngang, biên dọc và biên độ tổng hợp cho cả Sobel và Prewitt. |
| III.2. Tự thiết kế kernel | P05 | Bảng ma trận các kernel tùy chỉnh, kết quả lọc và nhận xét hiệu ứng. |
| III.3. So sánh các loại lọc | P06 | Lưới ảnh zoom cùng một vùng chi tiết và bảng MAE, MSE, PSNR, thời gian chạy. |
| III.4. Lọc phi tuyến tính | P06 | Kết quả Median và Bilateral trên ảnh gốc và trên ảnh có nhiễu thử nghiệm. |

### Theo dõi một ảnh từ đầu đến cuối

**Ví dụ chính** dùng ảnh `kodim23.png` trong bộ Kodak của Lab 2. Từ ảnh RGB chuẩn (và bản ảnh xám tương ứng), mỗi phép ở mục I (độ sáng, tương phản, âm bản, cắt ngưỡng), mục II (lọc trung bình, Gaussian, làm sắc nét) và mục III (Sobel, Prewitt, kernel tùy chỉnh, Median, Bilateral) đều chạy độc lập trên cùng ảnh gốc để dễ đối chiếu.

**Hai kịch bản kiểm tra phục vụ hai mục đích.** Trên ảnh gốc sạch, ta quan sát trực quan mức độ làm mờ, giữ cạnh và hiệu ứng của từng kernel. Trên hai bản ảnh có nhiễu tổng hợp (Gaussian và muối tiêu, tạo bằng seed cố định), ta đo định lượng khả năng khử nhiễu của từng bộ lọc qua MAE, MSE, PSNR và thời gian chạy. Ba ảnh đại diện khác (gồm cả ảnh ngang và ảnh dọc) được kiểm tra thêm ở cuối để xác nhận quy trình không phụ thuộc cứng vào kích thước ảnh.

<a id="setup"></a>

## 02. P00–P01 · Từ Terminal đến notebook

### P00 · Chọn đúng thư mục và tạo môi trường

| 5W1H | Quyết định |
|---|---|
| What / Why | Kiểm tra Python 3, đường dẫn dữ liệu và quyền đọc. Tạo môi trường riêng để tránh cài nhầm thư viện vào Python hệ thống. |
| Who / Where | Sinh viên thực hiện trong Terminal (Windows PowerShell hoặc macOS/Linux) tại thư mục gốc của repository. |
| When / How | Thực hiện trước khi cài gói. Chạy từng khối theo thứ tự và dừng tại lệnh báo lỗi. |

**Bước 1.** Mở Terminal và xác nhận đúng thư mục dự án cùng thư mục ảnh Lab 2. Nếu đường dẫn có khoảng trắng hoặc ký tự đặc biệt như `&`, luôn đặt trong dấu nháy kép.

```powershell
cd "<đường_dẫn_tới_TOTAL_LAB-PARACTICE_COMPUTER_VISION>"
Get-Location
py -3 --version
Get-ChildItem ".\.data\lab\lab2\kodakimagecollection-master\*.png" | Measure-Object
```

*(Trên macOS/Linux dùng `cd "<đường_dẫn>"`, `pwd`, `python3 --version` và `ls -lh .data/lab/lab2/kodakimagecollection-master/*.png`.)*

Bộ dữ liệu hiện lưu tại `.data/lab/lab2/kodakimagecollection-master/` (chỉ đọc, không đưa vào `.gitignore` để thành viên nào clone repository về cũng chạy được):

| Thuộc tính | Thông tin đã kiểm tra |
|---|---|
| Bộ dữ liệu | Kodak Image Collection (royalty-free) |
| Tổng số ảnh | **18 ảnh PNG** (`kodim01`–`kodim05`, `kodim09`–`kodim11`, `kodim15`–`kodim24`) |
| Ảnh ngang (`768 × 512`) | **12 ảnh**: `kodim01`, `02`, `03`, `05`, `11`, `15`, `16`, `20`, `21`, `22`, `23`, `24` |
| Ảnh dọc (`512 × 768`) | **6 ảnh**: `kodim04`, `09`, `10`, `17`, `18`, `19` |
| Định dạng màu | PNG 8-bit, RGB 3 kênh, không có kênh alpha |

Nếu cần đủ đúng 20 ảnh, nhóm có thể bổ sung thêm 2 ảnh PNG vào cùng thư mục này trước khi đóng gói.

**Bước 2.** Tạo môi trường ảo `.venv` tại thư mục dự án. Nếu môi trường đã tồn tại và dùng được, bỏ qua bước tạo mới và chỉ kích hoạt lại.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -c "import sys; print(sys.executable); assert sys.prefix != sys.base_prefix"
python -m pip --version
```

**Đạt P00** khi `sys.executable` trỏ vào `.venv` của dự án và đếm đúng danh sách ảnh PNG trong thư mục dữ liệu. Khi mở Terminal mới, cần chuyển lại vào thư mục dự án và kích hoạt lại môi trường ảo.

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

data_dir = Path("../../../.data/lab/lab2/kodakimagecollection-master").resolve()
print("Python", sys.executable)
print("OpenCV", cv2.__version__, "Pillow", PIL.__version__)
print("So anh PNG:", len(list(data_dir.glob("*.png"))))
```

**Đạt P01** khi `pip check` không báo xung đột, các thư viện import được và cell kiểm tra đếm đúng số ảnh PNG trong thư mục dữ liệu.

<a id="read"></a>

## 03. P02 · Đọc và hiển thị đúng ảnh

| 5W1H | Quyết định |
|---|---|
| What / Why | Đọc ảnh đại diện và tạo một bản RGB chuẩn cùng một bản ảnh xám cho toàn bộ bài, tránh đảo đỏ và xanh lam. |
| Who / Where | Sinh viên thực hiện trong notebook, đọc ảnh từ `.data/lab/lab2/kodakimagecollection-master/`. |
| When / How | Sau khi chọn đúng kernel. Kiểm tra tệp tồn tại, giải mã, chuyển hệ màu, hiển thị rồi ghi lại thông số. |

**Ảnh đại diện mặc định**

```text
.data/lab/lab2/kodakimagecollection-master/kodim23.png
```

1. **Kiểm tra bằng Pillow.** Mở ảnh bằng `Image.open` trong khối `with`, gọi `load()` để buộc giải mã và ghi nhận `format`, `mode`, `size`.
2. **Đọc bằng OpenCV.** Gọi `cv2.imread(..., cv2.IMREAD_COLOR)`. Kiểm tra kết quả khác `None` và không rỗng trước khi truy cập `shape` hoặc gọi `cv2.cvtColor`.
3. **Chuẩn hóa hệ màu.** Đổi `BGR` sang `RGB` bằng `cv2.COLOR_BGR2RGB` để dùng chung cho NumPy và Matplotlib. Tạo thêm bản ảnh xám `gray` bằng `cv2.COLOR_RGB2GRAY` với hình dạng `(H, W)` để dùng cho cắt ngưỡng và phát hiện cạnh.
4. **Ghi nhận thông số và dấu vết ảnh gốc.** Lưu `H, W = rgb.shape[:2]`, kiểu dữ liệu, số kênh và mã băm SHA-256 của tệp gốc để cuối bài xác nhận ảnh không bị chỉnh sửa.
5. **Hiển thị ngay trong notebook.** Đặt ảnh RGB và ảnh xám cạnh nhau bằng Matplotlib, ẩn trục tọa độ và ghi tiêu đề kèm kích thước. Không cần mở cửa sổ `cv2.imshow` hay gọi `waitKey`.

**Quy ước xuyên suốt.** Ảnh đi qua các hàm xử lý luôn ở hệ **RGB**, kiểu `uint8`, hình dạng `(H, W, 3)` cho ảnh màu và `(H, W)` cho ảnh xám. Mọi phép cộng, trừ, nhân đều chuyển sang `float32`, cắt vào khoảng `[0, 255]` bằng `np.clip` rồi mới chuyển lại `uint8` để tránh tràn số.

**Đạt P02** khi thấy đúng ảnh, đúng chiều, không bị đảo đỏ và xanh lam, đồng thời ghi nhận đủ `W × H`, số kênh, kiểu dữ liệu và mã SHA-256 ban đầu.

<a id="point-ops"></a>

## 04. P03 · Toán tử điểm ảnh

| 5W1H | Quyết định |
|---|---|
| What / Why | Thay đổi trực tiếp từng giá trị pixel để điều chỉnh độ sáng, độ tương phản, tạo ảnh âm bản và ảnh nhị phân. |
| Who / Where | Sinh viên chạy trong notebook, luôn bắt đầu từ bản sao của `rgb` hoặc `gray` ở P02. |
| When / How | Sau P02. Chạy độc lập từng phép biến đổi từ ảnh gốc, không chồng kết quả phép trước lên phép sau. |

**Phân biệt bốn phép toán tử điểm ảnh.** Độ sáng dịch toàn bộ giá trị pixel lên hoặc xuống theo hằng số `beta`. Độ tương phản co giãn khoảng giá trị quanh mốc 0 theo hệ số `alpha`. Ảnh âm bản đảo ngược sáng thành tối. Cắt ngưỡng gom toàn bộ ảnh xám về đúng hai mức đen và trắng.

| Yêu cầu | Công thức | Tham số gợi ý | Điều cần quan sát |
|---|---|---|---|
| **I.1. Thay đổi độ sáng** | `clip(pixel + beta, 0, 255)` | `beta = -60, -30, +30, +60` | Vùng sáng có bị cháy trắng (255) hay vùng tối bị bết đen (0) không. |
| **I.2. Thay đổi độ tương phản** | `clip(alpha × pixel, 0, 255)` | `alpha = 0.5, 0.8, 1.3, 1.8` | Khoảng chênh giữa vùng sáng và tối giãn ra hay co lại. |
| **I.3. Biến đổi âm bản** | `255 - pixel` | Không cần tham số | Màu sáng chuyển sang tối và ngược lại, chi tiết đối lập rõ. |
| **I.4. Cắt ngưỡng** | `255` nếu `gray >= T`, ngược lại `0` | `T = 64, 128, 192` | Ngưỡng thấp giữ nhiều vùng trắng, ngưỡng cao làm mất chi tiết tối. |

1. Thực hiện từng phép bằng mảng `float32` trước khi cắt vào `[0, 255]` và đổi về `uint8`. Kiểm tra ví dụ biên: `240 + 30` phải cho `255`, không quay vòng về `14`.
2. Hiển thị lưới ảnh so sánh cạnh ảnh gốc cho từng nhóm I.1, I.2, I.3 và I.4.
3. Lập bảng thống kê `min`, `max`, `mean`, `std` của từng biến thể để giải thích bằng số liệu thay vì chỉ nhìn bằng mắt.

**Đạt P03** khi đủ cả bốn phép biến đổi, không có lỗi tràn số `uint8` và notebook giải thích được tác động của từng tham số.

<a id="linear"></a>

## 05. P04 · Lọc tuyến tính

| 5W1H | Quyết định |
|---|---|
| What / Why | Áp dụng kernel (ma trận trọng số) trượt trên ảnh để làm mờ, giảm nhiễu nhẹ và làm sắc nét các đường biên. |
| Who / Where | Sinh viên chạy trong notebook, dùng lại `rgb` chuẩn của P02. |
| When / How | Sau P03. So sánh nhiều kích thước kernel để nhìn rõ sự đánh đổi giữa độ mịn và độ mất chi tiết. |

| Yêu cầu | Cách tạo kernel / Hàm OpenCV | Tham số gợi ý | Điều cần quan sát |
|---|---|---|---|
| **II.1. Lọc trung bình** | `np.ones((k, k), np.float32) / (k * k)` qua `cv2.filter2D` | `k = 3, 5, 7` | Kernel càng lớn ảnh càng mờ, cạnh bị nhòe đều theo mọi hướng. |
| **II.2. Lọc Gaussian** | `cv2.GaussianBlur(img, (k, k), sigma)` | `(3, 0.8), (5, 1.2), (7, 2.0)` | Mịn tự nhiên hơn lọc trung bình vì pixel gần tâm có trọng số lớn hơn. |
| **II.3. Làm sắc nét** | Kernel 3×3: tâm `1 + 4s`, bốn lân cận `-s` (tổng = 1) | `s = 1.0, 1.5` | Cạnh và chi tiết nổi rõ hơn nhưng dễ làm lộ nhiễu ở vùng phẳng. |

1. Với lọc trung bình, có thể đối chiếu thêm `cv2.blur` để xác nhận kết quả tương đương với `cv2.filter2D` dùng kernel đồng đều.
2. Với lọc Gaussian, giữ `k` lẻ và tăng dần `(k, sigma)` để thấy mức độ làm mờ tăng mượt hơn lọc trung bình.
3. Với làm sắc nét, cắt phóng to cùng một vùng chi tiết để so cạnh trước và sau khi lọc. Lập bảng `MAE` và `PSNR` so với ảnh gốc.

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

1. **Sobel:** tính đạo hàm ngang `Gx` và dọc `Gy` bằng `cv2.Sobel(gray, cv2.CV_32F, ...)`. Ghép biên độ bằng `sqrt(Gx^2 + Gy^2)` rồi chuẩn hóa về `[0, 255]` kiểu `uint8` để hiển thị.
2. **Prewitt:** khai báo cặp kernel 3×3 theo phương ngang và phương dọc bằng NumPy, áp dụng qua `cv2.filter2D(gray, cv2.CV_32F, ...)` rồi ghép biên độ tương tự Sobel.
3. **So sánh nhanh:** đặt `Gx`, `Gy` và biên độ của hai toán tử cạnh nhau. Quan sát xem Sobel có nhấn mạnh cạnh rõ hơn Prewitt hay không (do hàng/cột giữa của Sobel có trọng số 2). Có thể thêm `cv2.Laplacian` làm hình tham chiếu đạo hàm bậc hai.

### 6.2. Tự thiết kế kernel (III.2)

Khai báo tối thiểu bốn kernel tùy chỉnh và áp dụng bằng `cv2.filter2D` trên kiểu `CV_32F`, sau đó cắt vào `[0, 255]` và đổi về `uint8`:

| Tên hiệu ứng | Ý tưởng ma trận kernel | Hiệu ứng cần thấy |
|---|---|---|
| `identity` | Tâm bằng 1, các ô còn lại bằng 0 | Giữ nguyên ảnh gốc, dùng để kiểm tra phép tích chập. |
| `emboss` | Hệ số âm một phía, dương phía đối diện | Tạo cảm giác chạm nổi 3D trên bề mặt ảnh. |
| `edge_outline` | Tâm dương `8`, tám ô lân cận đều bằng `-1` | Làm nổi rõ đường viền trên nền tối. |
| `horizontal_motion` | Các ô trên hàng giữa bằng nhau (tổng = 1) | Tạo hiệu ứng nhòe chuyển động theo phương ngang. |

Trình bày bảng gồm tên hiệu ứng, kích thước kernel, tổng trọng số, giá trị nhỏ nhất/lớn nhất và lưới ảnh kết quả.

**Đạt P05** khi hiển thị đủ biên ngang, biên dọc, biên độ cạnh cho cả Sobel lẫn Prewitt và có đủ lưới ảnh cùng bảng thông số cho các kernel tự thiết kế.

<a id="nonlinear"></a>

## 07. P06 · Lọc phi tuyến tính và so sánh các bộ lọc

| 5W1H | Quyết định |
|---|---|
| What / Why | Tìm hiểu hai bộ lọc phi tuyến tính phổ biến là Median và Bilateral, sau đó so sánh công bằng các bộ lọc trên cùng một ảnh. |
| Who / Where | Thực hiện trên ảnh gốc và hai bản ảnh có nhiễu tổng hợp tạo bằng seed cố định. |
| When / How | Sau P05. Đánh giá cả bằng mắt (vùng phóng to) lẫn bằng số (`MAE`, `MSE`, `PSNR`, thời gian chạy). |

1. **Lọc trung vị (Median filter).** Gọi `cv2.medianBlur(img, k)` với `k = 3, 5, 7`. Mỗi pixel được thay bằng giá trị trung vị của vùng lân cận nên loại bỏ rất tốt các điểm nhiễu đơn lẻ như nhiễu muối tiêu.
2. **Lọc song phương (Bilateral filter).** Gọi `cv2.bilateralFilter(img, d, sigma_color, sigma_space)` với `(5, 50, 50)` và `(9, 75, 75)`. Nhớ đổi RGB sang BGR trước khi gọi OpenCV và đổi lại RGB sau khi lọc. Bộ lọc này làm mịn vùng đồng nhất nhưng vẫn giữ được cạnh.
3. **Tạo kịch bản nhiễu thử nghiệm (seed = 42).** Từ ảnh gốc `kodim23.png`, tạo riêng hai bản: **nhiễu Gaussian** (`std = 20.0`) và **nhiễu muối tiêu** (tỷ lệ `3%`). Dùng seed cố định để mọi lần chạy đều cho cùng một đầu vào.
4. **So sánh trên cùng một ảnh.** Chạy lần lượt lọc trung bình, Gaussian, Median và Bilateral trên từng kịch bản nhiễu. Cắt phóng to **cùng một vùng chi tiết** để người xem dễ nhận biết bộ lọc nào khử nhiễu sạch và bộ lọc nào giữ cạnh tốt hơn.
5. **Lập bảng tổng hợp.** Với mỗi bộ lọc, ghi rõ kịch bản đầu vào, tham số, `MAE`, `MSE`, `PSNR (dB)` so với ảnh gốc chưa nhiễu và thời gian chạy (`ms`).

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
| P00–P02 | Phiên bản thư viện, bảng kiểm kê 18 ảnh Kodak, ảnh gốc RGB và xám | Đúng kernel, đúng màu, đúng kích thước. |
| P03 | Ảnh độ sáng, độ tương phản, âm bản, cắt ngưỡng và bảng thống kê | Không tràn số `uint8`, đủ 4 phép biến đổi. |
| P04 | Ảnh lọc trung bình, Gaussian, làm sắc nét và bảng `MAE`/`PSNR` | Thấy rõ khác biệt độ mờ và độ nét. |
| P05 | Ảnh `Gx`, `Gy`, biên độ Sobel/Prewitt và lưới kernel tùy chỉnh | Không mất đạo hàm âm, đủ bảng ma trận kernel. |
| P06 | Ảnh Median, Bilateral, zoom crop vùng chi tiết và bảng so sánh nhiễu | Có đủ `MAE`, `MSE`, `PSNR` và thời gian chạy. |
| P07 | Ảnh xuất trong `output/<run_id>/` và kiểm tra SHA-256 ảnh gốc | Đọc lại được, 18 ảnh gốc nguyên vẹn. |

**Mẫu bảng ghi kết quả so sánh trong notebook** (chỉ điền số khi thực thi trên máy):

| Kịch bản | Bộ lọc | Tham số | MAE | MSE | PSNR (dB) | Thời gian (ms) |
|---|---|---|---:|---:|---:|---:|
| Nhiễu Gaussian | Mean / Gaussian / Median / Bilateral | — | — | — | — | — |
| Nhiễu muối tiêu | Mean / Gaussian / Median / Bilateral | — | — | — | — | — |

### 8.2. Danh sách kiểm tra trước khi hoàn thành

- [ ] Khởi động lại kernel và chạy **Restart Kernel and Run All Cells** không lỗi (`allow_errors=False`).
- [ ] Bao phủ đủ **11/11 yêu cầu** (I.1–I.4, II.1–II.3, III.1–III.4) kèm bước chuẩn bị môi trường và đọc ảnh.
- [ ] Toàn bộ file code, test, CSS và code cell notebook **không có chú thích (comment) hay icon/emoji**.
- [ ] Bốn tầng kiểm thử (`config/__tests__`, `src/__tests__`, `notebook/__tests__`, `__tests__`) đều đạt.
- [ ] Mã băm SHA-256 của cả 18 ảnh nguồn trong `.data/lab/lab2/kodakimagecollection-master/` không đổi.
- [ ] Phần kết luận chỉ nêu số liệu đo thực tế từ lần chạy thật, không ước lượng hay viết tay.

**Kết thúc phiên.** Lưu notebook kèm đầu ra, dừng JupyterLab bằng `Ctrl+C` trong Terminal rồi chạy `deactivate` để thoát môi trường ảo.

**Mở lại lần sau** bằng hai lệnh dưới đây và chọn lại kernel **Python 3 (CV Lab 2)**:

```powershell
cd "<đường_dẫn_tới_TOTAL_LAB-PARACTICE_COMPUTER_VISION>"
.\.venv\Scripts\Activate.ps1
jupyter lab
```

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
| Kết quả so sánh nhiễu khác nhau giữa các lần chạy | Đảm bảo dùng cùng `seed = 42` khi sinh nhiễu Gaussian và muối tiêu. |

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
| Kiểm thử và quy chuẩn nội bộ | [pytest Docs](https://docs.pytest.org/) · [Plan Detail Lab 2](../../../plan_detail/lab/lab2/plan_detail_lab2.md) · [Plan Overview Lab 1](../lab1/plan_overview_lab1.md) · [README.md](../../../../../README.md) |
