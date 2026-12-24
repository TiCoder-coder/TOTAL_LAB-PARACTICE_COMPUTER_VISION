# Lab 2 · Kế hoạch triển khai chi tiết với OpenCV và NumPy

**COMPUTER_VISION  ·  Plan Detail  ·  V1.0  ·  23/12/2026**

**Mục tiêu.** Mở `notebook/notebook_lab2.ipynb`, chọn kernel **Python 3 (CV Lab 2)** và chạy từ đầu đến cuối trên bộ ảnh Kodak của dự án. Người đọc nhìn thấy ảnh gốc, toàn bộ các phép toán tử điểm ảnh, lọc tuyến tính, phát hiện cạnh (Sobel, Prewitt), kernel tùy chỉnh, lọc phi tuyến tính (Median, Bilateral) và bảng so sánh số liệu đo thực tế.

**Căn cứ.** Kế thừa P00–P07 của [plan_overview_lab2.md](../../../plan_overview/lab/lab2/plan_overview_lab2.md) và khung package tự chứa của [src/lab/lab_1/](../../../../../src/lab/lab_1/README.md). Giai đoạn hiện tại chưa tạo hoặc chỉnh sửa mã nguồn trong [src/lab/lab_2/](../../../../../src/lab/lab_2/README.md); chỉ bắt đầu triển khai sau khi hai tài liệu kế hoạch được nhóm rà soát và thống nhất.

[01. Phạm vi](#scope) · [02. Kiến trúc](#architecture) · [03. Danh mục tệp](#files) · [04. Cấu hình](#config) · [05. Môi trường & import](#setup) · [06. Hàm xử lý](#functions) · [07. Bảng HTML](#html) · [08. Notebook](#notebook) · [09. Đầu ra](#outputs) · [10. Kiểm thử](#tests) · [11. Thứ tự triển khai](#delivery) · [12. Tra cứu](#refs)

**Đọc nhanh khi bắt tay vào làm.** Mở [danh mục tệp](#files) để biết cần tạo gì, [kịch bản notebook](#notebook) để biết gọi ở đâu và [thứ tự triển khai](#delivery) để biết nên làm bước nào trước. Khi cần chạy kiểm thử, dùng lệnh ở [mục 10](#tests).

<a id="scope"></a>

## 01. Phạm vi và quyết định theo 5W1H

| Câu hỏi | Quyết định triển khai |
|---|---|
| **What · Làm gì?** | Tổ chức Lab 2 quanh bộ 18 ảnh Kodak PNG (chọn `kodim23.png` làm ảnh chính). Thực hiện toán tử điểm ảnh, lọc tuyến tính, phát hiện cạnh, kernel tùy chỉnh, lọc phi tuyến tính và so sánh hiệu quả bộ lọc. |
| **Why · Vì sao chia như vậy?** | Giữ phần điều phối và giải thích dễ đọc ngay trong notebook. Tách riêng từng nhóm xử lý vào các tệp Python nhỏ để dễ kiểm thử, dễ sửa và không gộp nhiều chức năng vào một tệp. |
| **Who · Ai sử dụng?** | Sinh viên chỉnh tham số, chạy notebook và viết nhận xét. Thành viên khác hoặc người chấm có thể mở notebook, chạy lại từ đầu và đối chiếu bảng số liệu. |
| **Where · Ở đâu?** | Mã nguồn và notebook đặt tại `src/lab/lab_2`. Dữ liệu gốc (chỉ đọc) đặt tại `.data/lab/lab2/kodakimagecollection-master/`. Mỗi lượt chạy ghi kết quả vào `src/lab/lab_2/output/<run_id>/`. |
| **When · Theo thứ tự nào?** | Xây dựng từ `config`, `image_io`, các module xử lý ảnh, trình bày HTML/hình cho tới notebook và bộ test 4 tầng. Khi chạy bài, giữ đúng thứ tự P00–P07 của bản Overview. |
| **How · Gọi thế nào?** | Notebook import gói `lab_2`, gọi `image_io` để đọc ảnh gốc, truyền mảng NumPy qua các hàm xử lý và hiển thị bằng Matplotlib cùng bảng HTML. |

### Đường dẫn cần phân biệt

| Thành phần | Vị trí tính từ gốc repository | Quyền sử dụng trong Lab 2 |
|---|---|---|
| Bộ dữ liệu gốc | `.data/lab/lab2/kodakimagecollection-master/` | Chỉ đọc (18 ảnh PNG). Giữ nguyên tên, nội dung và vị trí. |
| Mã nguồn Lab 2 | `src/lab/lab_2/` | Package Python tự chứa, import qua tiền tố `lab_2`. |
| Notebook chính thức | `src/lab/lab_2/notebook/notebook_lab2.ipynb` | Chỉ tạo một notebook chính thức duy nhất. |
| Môi trường Python | `.venv` tại gốc repository | Dùng chung môi trường Python 3 đã cài từ Overview. |
| Đầu ra chạy thử | `src/lab/lab_2/output/<run_id>/` | Tạo mới theo từng lần chạy, không commit lên Git. |

Lưu ý hai tên khác nhau trong đường dẫn: phần dữ liệu dùng `lab2`, phần mã nguồn dùng `lab_2`. Khi dùng đường dẫn trong Terminal có khoảng trắng hoặc ký tự `&`, luôn đặt trong dấu nháy kép.

<a id="architecture"></a>

## 02. Kiến trúc và ranh giới công việc

### Luồng dữ liệu

```mermaid
flowchart TD
    CFG["config · Đường dẫn và tham số"] --> NB["Notebook · Điều phối P00–P07"]
    DATA[".data/lab/lab2 · 18 ảnh Kodak (chỉ đọc)"] --> IO["image_io · Đọc RGB/Gray & SHA-256"]
    IO --> NB
    NB --> PT["point_ops · Mục I.1–I.4"]
    NB --> LF["linear_filters · Mục II.1–II.3"]
    NB --> ED["edge_detection · Mục III.1"]
    NB --> CK["custom_kernels · Mục III.2"]
    NB --> NF["nonlinear_filters · Mục III.4"]
    NB --> MT["metrics · Mục III.3 (nhiễu, MAE, MSE, PSNR, ms)"]
    LF --> MT
    NF --> MT
    PT --> FIG["figures · Lưới ảnh & zoom crop"]
    LF --> FIG
    ED --> FIG
    CK --> FIG
    NF --> FIG
    MT --> TBL["html_visualize · Bảng số liệu"]
    IO --> EXP["export · Lưu kết quả vào output/run_id"]
    FIG --> NB
    TBL --> NB
    EXP --> NB
```

### Đặt một thao tác ở đâu?

| Việc cần làm | Nơi thực hiện | Lý do |
|---|---|---|
| Kiểm tra kernel, đường dẫn, điều phối từng bước và hiển thị kết quả | Notebook | Dễ đọc từ trên xuống dưới, người chấm theo dõi được mạch bài. |
| Đọc ảnh, đổi `BGR → RGB`, tạo ảnh xám và tính SHA-256 | `src/image_io.py` | Tập trung một nơi duy nhất xử lý đọc ảnh và kiểm tra tính toàn vẹn. |
| Độ sáng, tương phản, âm bản, cắt ngưỡng | `src/processing/point_ops.py` | Tách riêng toán tử điểm ảnh, dễ kiểm tra tràn số `uint8`. |
| Lọc trung bình, Gaussian, làm sắc nét | `src/processing/linear_filters.py` | Gom toàn bộ bộ lọc tuyến tính vào một tệp rõ ràng. |
| Sobel, Prewitt và Laplacian tham chiếu | `src/processing/edge_detection.py` | Tách riêng xử lý gradient `float32` và ghép biên độ cạnh. |
| Kernel tùy chỉnh và mô tả ma trận | `src/processing/custom_kernels.py` | Tách riêng cấu hình kernel hiệu ứng và hàm tích chập 2D. |
| Median filter và Bilateral filter | `src/processing/nonlinear_filters.py` | Tách riêng nhóm lọc phi tuyến tính khỏi lọc tuyến tính. |
| Sinh nhiễu tổng hợp, tính MAE, MSE, PSNR và đo thời gian | `src/processing/metrics.py` | Đảm bảo mọi bộ lọc được đo trên cùng một công thức và cùng seed. |
| Ghép lưới ảnh Matplotlib và cắt vùng phóng to | `src/figures.py` | Dùng lại nhất quán cho cả P03, P04, P05 và P06. |
| Dựng bảng HTML có màu và escape dữ liệu | `src/html_visualize/` | Trình bày đồng nhất thông số ảnh, kernel, sai số và trạng thái. |
| Lưu ảnh kết quả và đọc lại kiểm chứng | `src/export.py` | Chặn ghi đè dữ liệu gốc, cô lập mỗi lần chạy trong `output/<run_id>/`. |

**Quy tắc trình bày bắt buộc.** Toàn bộ tệp Python, mã kiểm thử, cell code notebook và CSS đều **không có chú thích (comment), docstring giải thích hay icon/emoji**. Lời giải thích đặt ở Markdown trong notebook và các tệp README. **Không import chéo** giữa `lab_2` với `lab_1`, `lab_3`, `lab_4` hay `coursework`.

<a id="files"></a>

## 03. Cây thư mục đích và trách nhiệm từng tệp

Mọi đường dẫn dưới đây tính từ `src/lab/lab_2/`. Giữ nguyên các thư mục `__tests__/` và tệp `.gitkeep` sẵn có.

```text
src/lab/lab_2/
├── README.md
├── __init__.py
├── __tests__/
│   ├── .gitkeep
│   ├── README.md
│   └── test_lab2_flow.py
├── config/
│   ├── __init__.py
│   ├── paths.py
│   ├── settings.py
│   ├── README.md
│   └── __tests__/
│       ├── .gitkeep
│       ├── README.md
│       └── test_config.py
├── notebook/
│   ├── notebook_lab2.ipynb
│   ├── README.md
│   └── __tests__/
│       ├── .gitkeep
│       ├── test_notebook.py
│       └── test_run_notebook.py
└── src/
    ├── __init__.py
    ├── image_io.py
    ├── export.py
    ├── figures.py
    ├── README.md
    ├── html_visualize/
    │   ├── __init__.py
    │   ├── tables.py
    │   └── theme.css
    ├── processing/
    │   ├── __init__.py
    │   ├── point_ops.py
    │   ├── linear_filters.py
    │   ├── edge_detection.py
    │   ├── custom_kernels.py
    │   ├── nonlinear_filters.py
    │   └── metrics.py
    └── __tests__/
        ├── .gitkeep
        ├── README.md
        ├── test_image_io.py
        ├── test_point_ops.py
        ├── test_linear_filters.py
        ├── test_edge_detection.py
        ├── test_custom_kernels.py
        ├── test_nonlinear_filters.py
        ├── test_metrics.py
        ├── test_export.py
        └── test_visuals.py
```

Các tệp `__init__.py` để trống chỉ dùng để đánh dấu package Python. Mỗi tệp `.py` chỉ đảm nhiệm đúng một chức năng duy nhất và không chạy side-effect khi import.

<a id="config"></a>

## 04. Cấu hình dùng chung (`config/`)

### 4.1. `config/paths.py`

Đường dẫn được tính từ chính vị trí của tệp `config/paths.py` để chạy đúng bất kể Terminal đang mở ở thư mục nào:

```python
import os
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[1]
ROOT = LAB_DIR.parents[2]
DATA_DIR = ROOT / ".data" / "lab" / "lab2" / "kodakimagecollection-master"
NOTEBOOK_FILE = LAB_DIR / "notebook" / "notebook_lab2.ipynb"
OUTPUT_ROOT = Path(os.environ.get("LAB2_OUTPUT_ROOT", LAB_DIR / "output")).expanduser().resolve()
```

Khi chạy test notebook, biến môi trường `LAB2_OUTPUT_ROOT` được trỏ sang thư mục tạm (`tmp_path`) để không ghi dữ liệu thử nghiệm vào repository.

### 4.2. `config/settings.py`

| Hằng số | Giá trị mặc định | Nơi dùng |
|---|---|---|
| `PRIMARY_IMAGE_NAME` | `"kodim23.png"` | Ảnh đại diện chạy xuyên suốt mục I, II, III |
| `SAMPLE_BATCH_NAMES` | `("kodim01.png", "kodim04.png", "kodim19.png", "kodim23.png")` | Kiểm chứng trên 2 ảnh ngang (`768×512`) và 2 ảnh dọc (`512×768`) |
| `BRIGHTNESS_DELTAS` | `(-60, -30, 30, 60)` | Mục I.1 (thay đổi độ sáng) |
| `CONTRAST_ALPHAS` | `(0.5, 0.8, 1.3, 1.8)` | Mục I.2 (thay đổi độ tương phản) |
| `THRESHOLDS` | `(64, 128, 192)` | Mục I.4 (cắt ngưỡng nhị phân) |
| `MEAN_KERNELS` | `(3, 5, 7)` | Mục II.1 (lọc trung bình) |
| `GAUSSIAN_CONFIGS` | `((3, 0.8), (5, 1.2), (7, 2.0))` | Mục II.2 (lọc Gaussian) |
| `SHARPEN_STRENGTHS` | `(1.0, 1.5)` | Mục II.3 (làm sắc nét) |
| `MEDIAN_KERNELS` | `(3, 5, 7)` | Mục III.4 (lọc trung vị) |
| `BILATERAL_CONFIGS` | `((5, 50, 50), (9, 75, 75))` | Mục III.4 (lọc song phương) |
| `NOISE_SEED` | `42` | Mục III.3 (seed cố định để tái lập kết quả) |
| `GAUSSIAN_NOISE_STD` | `20.0` | Độ lệch chuẩn nhiễu Gaussian thử nghiệm |
| `SALT_PEPPER_AMOUNT` | `0.03` | Tỷ lệ điểm ảnh nhiễu muối tiêu (3%) |
| `ZOOM_FRACTIONS` | `(0.35, 0.25, 0.65, 0.65)` | Vùng phóng to chi tiết khi so sánh các bộ lọc |

<a id="setup"></a>

## 05. Từ Terminal đến lần import đầu tiên

### 5.1. Chuẩn bị môi trường trên Windows PowerShell

```powershell
cd "<đường_dẫn_tới_TOTAL_LAB-PARACTICE_COMPUTER_VISION>"
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install opencv-python numpy Pillow matplotlib jupyterlab ipykernel pytest nbformat nbclient
python -m ipykernel install --user --name cv-lab2 --display-name "Python 3 (CV Lab 2)"
```

*(Nếu PowerShell báo chặn script kích hoạt lần đầu, chạy `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` rồi kích hoạt lại.)*

### 5.2. Xác định vị trí import một lần ở đầu notebook

Thư mục cần thêm vào `sys.path` là **`ROOT/src/lab`**, nơi chứa package `lab_2`. Tìm ngược lên từ `Path.cwd()` bằng tệp mốc giúp notebook chạy đúng dù được mở từ thư mục gốc, `src/lab/lab_2` hay `notebook`:

```python
import sys
from pathlib import Path

cwd = Path.cwd().resolve()
marker = Path("src/lab/lab_2/notebook/notebook_lab2.ipynb")
root = next((p for p in (cwd, *cwd.parents) if (p / marker).is_file()), None)
if root is None:
    raise FileNotFoundError("Mở notebook từ bên trong thư mục dự án")
package_parent = str(root / "src" / "lab")
if package_parent not in sys.path:
    sys.path.insert(0, package_parent)

from lab_2.config import paths, settings as cfg
```

Mọi import trong notebook và test đều dùng tiền tố `lab_2`. Không dùng `import *`.

<a id="functions"></a>

## 06. Giao diện hàm và quy tắc xử lý

### Quy ước dữ liệu chung
- Ảnh màu luôn ở hệ **RGB**, kiểu `uint8`, hình dạng `(H, W, 3)`.
- Ảnh xám luôn có kiểu `uint8`, hình dạng `(H, W)`.
- Mọi hàm nhận mảng làm tham số và trả mảng mới; **không sửa trực tiếp mảng đầu vào**.
- Phép tính số học luôn chuyển sang `np.float32`, cắt vào `[0, 255]` bằng `np.clip` rồi mới ép về `np.uint8`.
- Tham số không hợp lệ (kernel chẵn hoặc nhỏ hơn 3, sigma âm, ngưỡng ngoài `[0, 255]`, mảng rỗng) phải báo `ValueError`.

### 6.1. `src/image_io.py`
| Hàm | Trách nhiệm |
|---|---|
| `list_images(data_dir)` | Liệt kê ảnh `.png` theo thứ tự tên. |
| `read_image_rgb(path)` | Đọc bằng OpenCV, đổi `BGR → RGB` và kiểm tra dữ liệu hợp lệ. |
| `to_grayscale(rgb)` | Chuyển ảnh RGB sang ảnh xám `(H, W)`. |
| `sha256_file(path)` | Tính mã băm SHA-256 chỉ đọc để kiểm tra toàn vẹn ảnh gốc. |
| `inventory_dataset(data_dir)` | Trả danh sách thông số (`filename`, `width`, `height`, `channels`, `dtype`, `bytes`, `sha256`). |

### 6.2. `src/processing/point_ops.py` (Mục I.1–I.4)
| Hàm | Công thức / Xử lý |
|---|---|
| `adjust_brightness(image, beta)` | `np.clip(image.astype(np.float32) + beta, 0, 255).astype(np.uint8)` |
| `adjust_contrast(image, alpha)` | Kiểm tra `alpha >= 0`; `np.clip(image.astype(np.float32) * alpha, 0, 255).astype(np.uint8)` |
| `pixel_transform(image, alpha=1.0, beta=0.0)` | Hàm tổng quát `np.clip(alpha * image + beta, 0, 255)` |
| `invert_negative(image)` | `255 - image` |
| `apply_threshold(gray, threshold)` | `np.where(gray >= threshold, 255, 0).astype(np.uint8)` |

### 6.3. `src/processing/linear_filters.py` (Mục II.1–II.3)
| Hàm | Xử lý |
|---|---|
| `mean_kernel(kernel_size)` | Trả `np.ones((k, k), np.float32) / (k * k)` với `k` lẻ ≥ 3. |
| `mean_filter(image, kernel_size=3)` | Lọc bằng `cv2.filter2D(image, -1, mean_kernel(kernel_size))`. |
| `gaussian_kernel_3x3()` | Trả `[[1, 2, 1], [2, 4, 2], [1, 2, 1]] / 16`. |
| `gaussian_filter(image, kernel_size=5, sigma=0.0)` | Lọc bằng `cv2.GaussianBlur(image, (k, k), sigma)`. |
| `sharpen_kernel(strength=1.0)` | Kernel 3×3 tâm `1 + 4 * strength`, 4 lân cận `-strength` (tổng = 1). |
| `sharpen_filter(image, strength=1.0)` | Áp dụng `cv2.filter2D` với `sharpen_kernel(strength)` và clip `[0, 255]`. |

### 6.4. `src/processing/edge_detection.py` (Mục III.1)
| Hàm | Xử lý |
|---|---|
| `sobel_edges(gray, kernel_size=3)` | Tính `gx`, `gy` bằng `cv2.Sobel(..., cv2.CV_32F, ...)`, ghép biên độ `magnitude` chuẩn hóa về `uint8`. |
| `prewitt_kernels()` | Trả cặp kernel Prewitt 3×3 theo phương ngang và phương dọc (`float32`). |
| `prewitt_edges(gray)` | Lọc `cv2.filter2D(..., cv2.CV_32F, ...)` cho X và Y, ghép biên độ `magnitude`. |
| `laplacian_edges(gray)` | Tham chiếu đạo hàm bậc hai bằng `cv2.Laplacian(gray, cv2.CV_32F)`. |

### 6.5. `src/processing/custom_kernels.py` (Mục III.2)
| Hàm | Xử lý |
|---|---|
| `get_preset_kernels()` | Trả dict các kernel: `identity`, `emboss`, `edge_outline`, `weighted_smooth`, `horizontal_motion`. |
| `apply_custom_kernel(image, kernel)` | Kiểm tra kernel 2D hợp lệ; lọc bằng `cv2.CV_32F`, clip `[0, 255]` về `uint8`. |
| `describe_kernel(name, kernel)` | Trả dict thông tin (`name`, `shape`, `sum`, `min`, `max`) để đưa vào bảng HTML. |

### 6.6. `src/processing/nonlinear_filters.py` (Mục III.4)
| Hàm | Xử lý |
|---|---|
| `median_filter(image, kernel_size=3)` | Kiểm tra `kernel_size >= 3` và lẻ; trả `cv2.medianBlur(image, kernel_size)`. |
| `bilateral_filter(image, diameter=9, sigma_color=75.0, sigma_space=75.0)` | Đổi RGB→BGR, gọi `cv2.bilateralFilter`, rồi đổi lại RGB. |

### 6.7. `src/processing/metrics.py` (Mục III.3)
| Hàm | Xử lý |
|---|---|
| `add_gaussian_noise(image, std=20.0, seed=42)` | Sinh nhiễu Gaussian tái lập được bằng `np.random.default_rng(seed)`. |
| `add_salt_pepper_noise(image, amount=0.03, seed=42)` | Sinh nhiễu muối tiêu tỷ lệ `amount` bằng `np.random.default_rng(seed)`. |
| `mae(reference, candidate)` | Sai số tuyệt đối trung bình tính trên `float32`. |
| `mse(reference, candidate)` | Sai số bình phương trung bình tính trên `float32`. |
| `psnr(reference, candidate)` | PSNR (dB); trả `float("inf")` khi `mse == 0`. |
| `image_stats(image)` | Trả dict `min`, `max`, `mean`, `std`. |
| `benchmark_filter(name, func, image, reference=None)` | Đo thời gian chạy (ms) và tính `mae`, `mse`, `psnr` nếu có ảnh tham chiếu. |

<a id="html"></a>

## 07. Thiết kế bảng HTML và lưới hình

- **`src/figures.py`:** cung cấp `grid(items, ncols=3)` để ghép nhiều ảnh có nhãn, ẩn trục thừa; cung cấp `crop_zoom(image, fractions)` để phóng to cùng một vùng chi tiết khi so sánh các bộ lọc.
- **`src/html_visualize/tables.py` & `theme.css`:**
  - `render_table(title, columns, rows)` escape toàn bộ nội dung bằng `html.escape(str(value), quote=True)`.
  - Toàn bộ selector CSS nằm trong lớp `.lab2-table`, không ảnh hưởng giao diện chung của notebook.
  - Hỗ trợ 4 trạng thái chuẩn: `PASS`, `SKIP`, `FAIL`, `UNVERIFIED` (hiển thị cả màu lẫn nhãn chữ).
  - Các bảng cần có: phiên bản môi trường, kiểm kê 18 ảnh Kodak, thống kê toán tử điểm ảnh, thông số kernel tùy chỉnh, so sánh bộ lọc (`MAE`, `MSE`, `PSNR`, `ms`) và bảng tổng kết.

<a id="notebook"></a>

## 08. Kịch bản từng cell của `notebook_lab2.ipynb`

| Pha | Cell Markdown | Cell Code | Thao tác và kết quả cần thấy |
|---|---|---|---|
| **P00–P01** | M00, M01 | C01, C02 | Thiết lập đường dẫn import `lab_2`, kiểm tra phiên bản thư viện, kiểm kê 18 ảnh Kodak và lưu SHA-256 ban đầu. |
| **P02** | M02 | C03 | Đọc ảnh chính `kodim23.png`, chuyển ảnh xám, hiển thị đối chiếu và bảng thông số ảnh. |
| **P03** | M03 | C04, C05 | Chạy I.1–I.4 (độ sáng, độ tương phản, âm bản, cắt ngưỡng), hiển thị lưới ảnh và bảng thống kê pixel. |
| **P04** | M04 | C06, C07 | Chạy II.1–II.3 (lọc trung bình, Gaussian, làm sắc nét), hiển thị lưới ảnh và bảng `MAE`/`PSNR`. |
| **P05** | M05 | C08, C09 | Chạy III.1–III.2 (Sobel, Prewitt, Laplacian tham chiếu và kernel tùy chỉnh), hiển thị biên cạnh và bảng kernel. |
| **P06** | M06 | C10, C11, C12 | Chạy III.3–III.4 (Median, Bilateral trên ảnh gốc, nhiễu Gaussian và muối tiêu), zoom vùng chi tiết và bảng benchmark. |
| **P07** | M07 | C13, C14 | Kiểm chứng nhanh trên nhóm 4 ảnh đại diện, xuất ảnh vào `output/<run_id>/`, kiểm tra SHA-256 ảnh gốc và bảng tổng kết. |

Mỗi phần Markdown mở đầu ngắn gọn (2–4 câu) để người đọc hiểu sắp làm gì và nên quan sát điều gì trước khi xem code và hình kết quả.

<a id="outputs"></a>

## 09. Xuất tệp và quản lý đầu ra (`src/export.py`)

- `create_run_dir(output_root, protected_dirs)`: tạo thư mục `output/<YYYYMMDD_HHMMSS_ffffff>/`, báo lỗi nếu đường dẫn đích nằm trong `.data/` hoặc các thư mục mã nguồn của `lab_2`.
- `save_image(image, path)`: ghi ảnh RGB/Gray ra đĩa và kiểm tra tệp có dung lượng lớn hơn 0.
- `verify_saved_image(path, expected_shape)`: đọc lại tệp từ ổ đĩa để xác nhận đúng kích thước và không hỏng dữ liệu.
- Toàn bộ kết quả nằm trong `src/lab/lab_2/output/`, đã được `.gitignore` bỏ qua (`output/`).

<a id="tests"></a>

## 10. Kế hoạch kiểm thử 4 tầng

| Tầng test | Tệp kiểm thử | Phạm vi kiểm tra |
|---|---|---|
| **Config** | `config/__tests__/test_config.py` | Đường dẫn độc lập thư mục khởi động, override `LAB2_OUTPUT_ROOT`, kích thước kernel lẻ, seed và tỷ phần hợp lệ. |
| **Unit (`src`)** | `test_image_io.py`, `test_point_ops.py`, `test_linear_filters.py`, `test_edge_detection.py`, `test_custom_kernels.py`, `test_nonlinear_filters.py`, `test_metrics.py`, `test_export.py`, `test_visuals.py` | Dùng mảng NumPy tổng hợp trong bộ nhớ và `tmp_path`; kiểm tra không tràn `uint8`, bảo toàn đầu vào, lỗi khi tham số sai, công thức đúng và escape HTML. |
| **Notebook** | `notebook/__tests__/test_notebook.py`, `test_run_notebook.py` | Kiểm tra cấu trúc `nbformat` v4, cú pháp `ast`, **0 comment (`tokenize`)**, không wildcard import, import qua `lab_2`; chạy thật bằng `NotebookClient` (`allow_errors=False`) với đầu ra vào `tmp_path`. |
| **Integration** | `__tests__/test_lab2_flow.py` | Chạy xuyên suốt pipeline trên ảnh tổng hợp và xác nhận SHA-256 của 18 ảnh Kodak gốc không đổi. |

**Lệnh chạy test sau khi triển khai (đứng tại `src/lab`):**

```powershell
python -m pytest -q --import-mode=importlib lab_2/config/__tests__ lab_2/src/__tests__ lab_2/notebook/__tests__ lab_2/__tests__
```

<a id="delivery"></a>

## 11. Thứ tự triển khai tuần tự

Chỉ bắt đầu sau khi hai tài liệu kế hoạch đã được nhóm phê duyệt. Làm tuần tự từng bước, kiểm thử đạt mới sang bước kế tiếp:

1. **IMP-00:** Tạo các tệp `__init__.py`, `config/paths.py`, `config/settings.py` và `test_config.py`.
2. **IMP-01:** Tạo `src/image_io.py` và `test_image_io.py`.
3. **IMP-02:** Tạo `src/processing/point_ops.py` và `test_point_ops.py`.
4. **IMP-03:** Tạo `src/processing/linear_filters.py` và `test_linear_filters.py`.
5. **IMP-04:** Tạo `src/processing/edge_detection.py` và `test_edge_detection.py`.
6. **IMP-05:** Tạo `src/processing/custom_kernels.py` và `test_custom_kernels.py`.
7. **IMP-06:** Tạo `src/processing/nonlinear_filters.py` và `test_nonlinear_filters.py`.
8. **IMP-07:** Tạo `src/processing/metrics.py` và `test_metrics.py`.
9. **IMP-08:** Tạo `src/export.py`, `src/figures.py`, `src/html_visualize/` và các test tương ứng.
10. **IMP-09:** Xây dựng `notebook/notebook_lab2.ipynb`, `test_notebook.py`, `test_run_notebook.py`, `test_lab2_flow.py`, chạy toàn bộ kiểm thử và cập nhật các `README.md` của `lab_2`.

<a id="refs"></a>

## 12. Tài liệu chính thức để tra cứu

| Nội dung | Nguồn |
|---|---|
| Kế hoạch tổng quan Lab 2 | [plan_overview_lab2.md](../../../plan_overview/lab/lab2/plan_overview_lab2.md) |
| Mẫu kiến trúc Lab 1 | [plan_detail_lab1.md](../lab1/plan_detail_lab1.md) · [src/lab/lab_1/README.md](../../../../../src/lab/lab_1/README.md) |
| Quy chuẩn trong dự án | [README.md](../../../../../README.md) · [MD_CONVENTION.md](../../../../../.agents/rules/MD_CONVENTION.md) · [NAMING_CONVENTION.md](../../../../../.agents/rules/NAMING_CONVENTION.md) · [COMPUTER_VISION_RULES.md](../../../../../.agents/rules/COMPUTER_VISION_RULES.md) · [rule_code.md](../../../../rule_for_human&AI/rule_code/rule_code.md) |
| Tài liệu thư viện | [OpenCV · Image Filtering](https://docs.opencv.org/4.x/d4/d86/group__imgproc__filter.html) · [OpenCV · Color Conversions](https://docs.opencv.org/4.x/d8/d01/group__imgproc__color__conversions.html) · [NumPy Docs](https://numpy.org/doc/stable/) · [Pillow Docs](https://pillow.readthedocs.io/en/stable/) · [pytest Docs](https://docs.pytest.org/) · [nbclient Docs](https://nbclient.readthedocs.io/) |
