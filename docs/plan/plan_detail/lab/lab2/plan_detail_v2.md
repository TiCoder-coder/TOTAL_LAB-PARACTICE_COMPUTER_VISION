# Lab 2 · Kế hoạch triển khai chi tiết với OpenCV và NumPy

**COMPUTER_VISION · Plan Detail · V2.0 · 25/12/2026**

Mục tiêu là một notebook chạy từ kernel mới trên một ảnh cục bộ, có hình minh họa, phân tích và kiểm chứng cho 11 yêu cầu. Tài liệu triển khai P00–P07 của `plan_overview_v2.md`. Các tham số, 15 phép so sánh và bốn nhóm test là quy ước thực nghiệm của nhóm. Đề không ấn định số ảnh Kodak.

Đây là thiết kế đích. Trước khi lập trình, đối chiếu cấu trúc thật, quy chuẩn dự án và môi trường hiện có. Chỉ triển khai mã khi nhóm thống nhất kế hoạch. Mọi con số hiệu năng và trạng thái kiểm thử lấy từ lần chạy thực tế.

[01. Phạm vi](#scope) · [02. Kiến trúc](#architecture) · [03. Danh mục tệp](#files) · [04. Cấu hình](#config) · [05. Môi trường & import](#setup) · [06. Hàm xử lý](#functions) · [07. Bảng HTML](#html) · [08. Notebook](#notebook) · [09. Đầu ra](#outputs) · [10. Kiểm thử](#tests) · [11. Thứ tự triển khai](#delivery) · [12. Tra cứu](#refs)

**Đọc nhanh khi bắt tay vào làm.** Mở [danh mục tệp](#files) để biết cần tạo gì, [kịch bản notebook](#notebook) để biết gọi ở đâu và [thứ tự triển khai](#delivery) để biết nên làm bước nào trước. Khi cần chạy kiểm thử, dùng lệnh ở [mục 10](#tests).

<a id="scope"></a>

## 01. Phạm vi và quyết định theo 5W1H

| Câu hỏi | Quyết định triển khai |
|---|---|
| **What · Làm gì?** | Một ảnh chính xuyên suốt I–III, hai bản nhiễu tổng hợp và tối đa ba ảnh phụ nếu có. |
| **Why · Vì sao chia như vậy?** | Giữ phần điều phối và giải thích dễ đọc ngay trong notebook. Tách riêng từng nhóm xử lý vào các tệp Python nhỏ để dễ kiểm thử, dễ sửa và không gộp nhiều chức năng vào một tệp. |
| **Who · Ai sử dụng?** | Sinh viên chỉnh tham số, chạy notebook và viết nhận xét. Thành viên khác hoặc người chấm có thể mở notebook, chạy lại từ đầu và đối chiếu bảng số liệu. |
| **Where · Ở đâu?** | Dự án `TOTAL_LAB&PRACTICE_COMPUTER_VISION`, dùng các đường dẫn tương đối bên dưới. |
| **When · Theo thứ tự nào?** | Xây dựng từ `config`, `image_io`, các module xử lý ảnh, trình bày HTML/hình cho tới notebook và bộ test 4 tầng. Khi chạy bài, giữ đúng thứ tự P00–P07 của bản Overview. |
| **How · Gọi thế nào?** | Notebook import gói `lab_2`, gọi `image_io` để đọc ảnh gốc, truyền mảng NumPy qua các hàm xử lý và hiển thị bằng Matplotlib cùng bảng HTML. |

### Đường dẫn cần phân biệt

| Thành phần | Vị trí tính từ gốc repository | Quyền sử dụng trong Lab 2 |
|---|---|---|
| Nguồn | `.data/lab/lab2/` | Chỉ đọc, tìm đệ quy. Đối chiếu danh sách 18 ảnh dự kiến trong Overview với dữ liệu thực. |
| Mã nguồn Lab 2 | `src/lab/lab_2/` | Package Python tự chứa, import qua tiền tố `lab_2`. |
| Notebook chính thức | `src/lab/lab_2/notebook/notebook_lab2.ipynb` | Chỉ tạo một notebook chính thức duy nhất. |
| Môi trường Python | `.venv` tại gốc repository | Dùng chung môi trường Python 3 đã cài từ Overview. |
| Đầu ra chạy thử | `src/lab/lab_2/output/<run_id>/` | Tạo mới theo từng lần chạy, không commit lên Git. |

Lưu ý hai tên khác nhau trong đường dẫn: phần dữ liệu dùng `lab2`, phần mã nguồn dùng `lab_2`. Khi dùng đường dẫn trong Terminal có khoảng trắng hoặc ký tự `&`, luôn đặt trong dấu nháy kép.

<a id="architecture"></a>

## 02. Kiến trúc và ranh giới công việc

### 2.1. Luồng dữ liệu của một lần chạy

```mermaid
flowchart TD
    A["Kiểm kê và chọn ảnh"] --> B["RGB và gray bất biến"]
    B --> C["P03 · Toán tử điểm"]
    B --> D["P04 · Lọc tuyến tính"]
    B --> E["P05 · Cạnh và kernel"]
    B --> F["P06 · Phi tuyến và so sánh"]
    C --> G["Ảnh, bảng và số liệu"]
    D --> G
    E --> G
    F --> G
    G --> H["P07 · Xuất và đọc lại"]
    A --> I["Đối chiếu nguồn trước và sau"]
    H --> I
```

Mũi tên biểu diễn dữ liệu. Các nhánh xử lý cùng bắt đầu từ P02. Chỉ P06 tạo ảnh có nhiễu. Hàm trình bày và xuất tệp dùng chung một tập kết quả để tránh sai lệch giữa bảng HTML và CSV.

### 2.2. Quyền phụ thuộc giữa các module

| Thành phần | Được gọi | Giới hạn trách nhiệm |
|---|---|---|
| Notebook | Config, đọc ảnh, processing, experiments, trình bày, export | Chọn cấu hình, gọi từng pha, diễn giải. Không định nghĩa lại công thức, vòng đo hay kernel. |
| config | Thư viện chuẩn | Lưu giá trị mặc định và giải đường dẫn. Đọc biến môi trường lúc gọi hàm. |
| image_io | Pillow, OpenCV, NumPy, thư viện chuẩn | Đọc và kiểm kê, không ghi. |
| processing | common, NumPy, OpenCV | Hàm thuần nhận ảnh và tham số. Không đọc config toàn cục, file, đồng hồ hoặc notebook. |
| experiments | processing, noise, metrics, đồng hồ | Tạo đầu vào một lần, chạy bộ lọc, đo và ghép bản ghi. Không hiển thị hoặc ghi file. |
| figures, html_visualize | Matplotlib, NumPy, thư viện chuẩn | Trả Figure hoặc chuỗi HTML. Không tính lại metrics. |
| export | Thư viện chuẩn, NumPy, Pillow | Tạo thư mục, ghi và đọc lại. Không gọi thuật toán hoặc tự chọn cấu hình. |

Mọi đường dẫn và tham số được truyền tường minh từ nơi gọi. Không import notebook từ package. Các hàm dùng chung nằm trong common, tránh import vòng giữa các nhóm lọc. Không cần lớp cơ sở cho từng bộ lọc. Bảng ánh xạ tên sang hàm đã gắn tham số đủ cho bốn bộ lọc.

**Quy tắc trình bày bắt buộc.** Toàn bộ tệp Python, mã kiểm thử, cell code notebook và CSS đều **không có chú thích (comment), docstring giải thích hay icon/emoji**. Lời giải thích đặt ở Markdown trong notebook và các tệp README. **Không import chéo** giữa `lab_2` với `lab_1`, `lab_3`, `lab_4` hay `coursework`.

<a id="files"></a>

## 03. Cây thư mục đích và trách nhiệm từng tệp

Cây dưới đây là cấu trúc đề xuất. Giữ nguyên README, `.gitkeep` và nội dung liên quan đang có. `output/` chỉ sinh khi chạy.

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
    ├── experiments.py
    ├── noise.py
    ├── metrics.py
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
    │   └── common.py
    └── __tests__/
        ├── .gitkeep
        ├── README.md
        ├── test_image_io.py
        ├── test_point_ops.py
        ├── test_linear_filters.py
        ├── test_edge_detection.py
        ├── test_custom_kernels.py
        ├── test_nonlinear_filters.py
        ├── test_common.py
        ├── test_noise.py
        ├── test_metrics.py
        ├── test_experiments.py
        ├── test_export.py
        └── test_visuals.py
```

Giữ `__init__.py` tối giản. Import package không quét dữ liệu, ghi file hay chạy thí nghiệm. Mỗi module gom các hàm cùng trách nhiệm. README chính mô tả môi trường, chọn ảnh, chạy test, vị trí kết quả và giới hạn thực nghiệm.

<a id="config"></a>

## 04. Cấu hình dùng chung (`config/`)

### 4.1. `config/paths.py`

Đường dẫn được tính từ chính vị trí của tệp `config/paths.py` để chạy đúng bất kể Terminal đang mở ở thư mục nào:

```python
import os
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[1]
ROOT = LAB_DIR.parents[2]
DATA_DIR = ROOT / ".data" / "lab" / "lab2"
NOTEBOOK_FILE = LAB_DIR / "notebook" / "notebook_lab2.ipynb"
DEFAULT_OUTPUT = LAB_DIR / "output"

def output_root():
    value = os.environ.get("LAB2_OUTPUT_ROOT")
    if value is None:
        return DEFAULT_OUTPUT.resolve()
    candidate = Path(value).expanduser()
    if not candidate.is_absolute():
        raise ValueError("LAB2_OUTPUT_ROOT phải là đường dẫn tuyệt đối")
    return candidate.resolve()
```

Khi test, dùng `monkeypatch.setenv` trước khi khởi động kernel con để chuyển output vào `tmp_path`. Có thể truyền `LAB2_DATA_DIR` là thư mục tuyệt đối chứa fixture qua hàm `data_root()` với cùng quy tắc và mặc định `DATA_DIR`. Cả nguồn thực và nguồn fixture đều được bảo vệ theo mục 09.

### 4.2. `config/settings.py`

| Hằng số | Giá trị mặc định | Nơi dùng |
|---|---|---|
| `IMAGE_REL` | `"kodakimagecollection-master/kodim23.png"` | Đường dẫn tương đối từ data_root(), cho phép chọn lại |
| `EXTRA_NAMES` | `("kodim01.png","kodim04.png","kodim19.png")` | Phụ, loại trùng ảnh chính, ưu tiên có cả ngang và dọc |
| `BRIGHTNESS_DELTAS` | `(-60, -30, 30, 60)` | Mục I.1 (thay đổi độ sáng) |
| `CONTRAST_ALPHAS` | `(0.5, 0.8, 1.3, 1.8)` | Mục I.2 (thay đổi độ tương phản) |
| `THRESHOLDS` | `(64, 128, 192)` | Mục I.4 (cắt ngưỡng nhị phân) |
| `MEAN_KERNELS` | `(3, 5, 7)` | Mục II.1 (lọc trung bình) |
| `GAUSSIAN_CONFIGS` | `((5,0.8),(5,1.2),(5,2.0),(3,1.2),(7,1.2))` | Giữ k = 5 khi xét σ, giữ σ = 1.2 khi xét k |
| `SHARPEN_STRENGTHS` | `(1.0, 1.5)` | Mục II.3 (làm sắc nét) |
| `MEDIAN_KERNELS` | `(3, 5, 7)` | Mục III.4 (lọc trung vị) |
| `BILATERAL_CONFIGS` | `((5, 50, 50), (9, 75, 75))` | Mục III.4 (lọc song phương) |
| `NOISE_SEED` | `42` | Mục III.3 (seed cố định để tái lập kết quả) |
| `GAUSSIAN_NOISE_STD` | `20.0` | Độ lệch chuẩn nhiễu Gaussian thử nghiệm |
| `SALT_PEPPER_AMOUNT` | `0.03` | Tỷ lệ điểm ảnh nhiễu muối tiêu (3%) |
| `ROI_EDGE, ROI_FLAT` | Hai hộp theo ảnh chính, xem §7 | Vùng cạnh và vùng phẳng |
| `MIX_WEIGHTS` | `(0.25,0.75)` | Kernel tự thiết kế |
| `WARMUP, REPEATS` | `3,20` | Đo từng tổ hợp thực sự lọc |
| `BENCHMARK` | Mean 5, Gaussian (5,1.2), Median 5, Bilateral (5,50,50) | Dùng lại cấu hình khảo sát, thêm baseline trong experiments |

Cấu hình lưu bằng tuple hoặc dataclass bất biến. Trước P02, kiểm tra cấu hình benchmark thuộc tập khảo sát. Ghi giá trị đã dùng sau khi áp dụng mọi lựa chọn của người chạy, kể cả tên ảnh và ROI.

<a id="setup"></a>

## 05. Từ Terminal đến lần import đầu tiên

### 5.1. P00–P01 · Chuẩn bị tại thư mục gốc

Mở Terminal tại `TOTAL_LAB&PRACTICE_COMPUTER_VISION`. Đặt đường dẫn trong dấu nháy khi chuyển thư mục. Ưu tiên môi trường và tệp khóa sẵn có. Nếu cần tạo môi trường, chọn đúng khối theo hệ điều hành.

Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS hoặc Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Nếu chưa có danh sách phụ thuộc, dùng lệnh cài dưới đây. Dùng một biến thể OpenCV. Nếu PowerShell chặn kích hoạt, thay `python` bằng `.\.venv\Scripts\python.exe` trong các lệnh sau.

```bash
python -m pip install opencv-python numpy Pillow matplotlib jupyterlab ipykernel pytest nbformat nbclient
python -m pip check
python -c "import sys, cv2, PIL, numpy, matplotlib; print(sys.executable, sys.version, cv2.__version__, PIL.__version__, numpy.__version__, matplotlib.__version__)"
python -m ipykernel install --user --name cv-lab2 --display-name "Python 3 (CV Lab 2)"
python -m jupyterlab
```

Chọn kernel **Python 3 (CV Lab 2)**. Đối chiếu sys.executable trong C01 với Terminal. Khi đã đăng ký đúng kernel có thể bỏ qua bước đăng ký lại.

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
- `common.py` cung cấp `validate_rgb`, `validate_gray`, `validate_kernel` và `quantize_u8(z)`. Kiểm tra shape, dtype, kích thước dương, giá trị hữu hạn trước khi tính. Không tự broadcast ảnh sai shape. Số nguyên không nhận bool. Dùng ValueError cho giá trị sai và TypeError cho kiểu không hỗ trợ.
- Q(z) = `np.rint(np.clip(z,0,255)).astype(np.uint8)`. Tính bằng float32 trước Q. Rint làm tròn về số chẵn gần nhất khi đúng nửa. Không áp dụng Q cho gradient, đáp ứng thô hay sai số. Dùng float64 cho metrics.
- Kernel lọc có hai chiều lẻ ≥ 3, tâm ở giữa. k và d dùng các giá trị lẻ ≥ 3. σ dương, strength và α không âm, β hữu hạn, T nguyên trong [0,255]. Kiểm tra NaN và vô cực.
- Với kernel lẻ có tâm ở giữa, tính từng kênh theo `R[y,x] = ΣᵢΣⱼ K[i,j] I[y+i,x+j]`, trong đó i,j là độ lệch quanh tâm. Đây là phép tương quan của `filter2D`. Tích chập toán học lật kernel 180° trước khi áp dụng. Hai kết quả trùng với kernel đối xứng qua tâm. Dùng `BORDER_REPLICATE` cho các phép lọc hỗ trợ chọn biên để thống nhất với Median. Giữ kích thước ảnh.

### 6.1. `src/image_io.py`
| Hàm | Trách nhiệm |
|---|---|
| `inventory_dataset(data_dir)` | Quét đệ quy, thứ tự ổn định theo đường dẫn POSIX tương đối. Ghi bytes và SHA-256 mọi tệp thường trước xử lý. Với PNG, JPG, JPEG, BMP, TIF, TIFF không phân biệt hoa thường, mở bằng Pillow trong with, gọi load, ghi format, mode, W, H, kênh, dtype giải mã, status và lỗi. |
| `select_image(records, image_rel)` | Ưu tiên đường dẫn cấu hình. Nếu thiếu, tìm duy nhất một tên trùng hợp lệ. Nếu mơ hồ hoặc không có, báo danh sách ứng viên để chọn IMAGE_REL. Từ chối đường dẫn tuyệt đối, thoát thư mục và liên kết ra ngoài. |
| `read_image_rgb(path)` | Đọc bằng OpenCV, kiểm tra None và size. Với đường dẫn Unicode có thể dùng imdecode từ bytes. Kiểm tra độ sâu gốc bằng IMREAD_UNCHANGED, chỉ nhận RGB hoặc xám 8-bit ở cấu hình chuẩn. Đổi BGR sang RGB hoặc GRAY sang RGB. Với PNG RGB đối chiếu từng kênh với Pillow. |
| `to_grayscale(rgb)` | COLOR_RGB2GRAY. Ghi H, W từ shape, Pillow trả W, H. Không tự xoay ảnh giữa các bộ giải mã. |
| `sha256_file(path)` | Đọc tuần tự theo khối, trả chuỗi hex. Dùng cùng hàm lúc đối chiếu cuối phiên. |

Lỗi ảnh phụ được ghi riêng. Ảnh chính lỗi giải mã, có alpha, khác 8-bit hoặc không có quyền đọc thì dừng P02 và nêu đường dẫn, lý do. Nếu thiếu hash của tệp nguồn, không kết luận toàn vẹn. Giữ bản sao RGB và gray để đối chiếu cuối phiên.

### 6.2. `src/processing/point_ops.py` (Mục I.1–I.4)
| Hàm | Công thức / Xử lý |
|---|---|
| `pixel_transform(image, alpha=1.0, beta=0.0)` | Tính Z = α × float32(I) + β. Trả ảnh Q(Z) và tỷ lệ Z < 0, Z > 255 theo từng kênh trước Q. |
| `adjust_brightness(image,beta)` | Gọi pixel_transform với α = 1. Đối chiếu các vùng cháy sáng và bết đen. |
| `adjust_contrast(image,alpha)` | Gọi với β = 0. So std và mean vì nhân quanh 0 ảnh hưởng cả hai. |
| `invert_negative(image)` | 255 − I trên từng kênh, trả uint8. |
| `apply_threshold(gray,threshold)` | `np.where(gray > threshold,255,0).astype(np.uint8)`. Giá trị bằng T về đen. |

Tạo 4 ảnh độ sáng, 4 tương phản, 1 âm bản và 3 nhị phân độc lập. Bảng có thêm RGB và gray gốc. Tỷ lệ clipping khác tỷ lệ pixel bằng 0 hoặc 255. Với ngưỡng, tỷ lệ trắng là số pixel 255 chia HW.

### 6.3. `src/processing/linear_filters.py` (Mục II.1–II.3)
| Hàm | Xử lý |
|---|---|
| `mean_kernel(kernel_size)` | Trả `np.ones((k, k), np.float32) / (k * k)` với `k` lẻ ≥ 3. |
| `mean_filter(image,k)` | filter2D trên float32 với mean_kernel(k), CV_32F rồi Q. So với blur cùng biên trước Q. |
| `gaussian_kernel(k,sigma)` | Tạo g bằng getGaussianKernel(k,sigma,CV_32F), trả g @ g.T. Kiểm tra tổng gần 1 và đối xứng. |
| `gaussian_filter(image,k,sigma)` | GaussianBlur trên float32, sigmaX = sigmaY = sigma, sau đó Q. Đối chiếu kernel cùng k, σ. |
| `sharpen_kernel(s)` | `[[0,-s,0],[-s,1+4*s,-s],[0,-s,0]]`. Tổng bằng 1. |
| `sharpen_filter(image,s)` | filter2D với CV_32F rồi Q. Kiểm tra quầng sáng, nhiễu và bão hòa. |

Hiển thị 3 Mean, 5 Gaussian, 2 Sharpen và ảnh gốc theo nhóm. Minh họa bằng lát cắt qua cạnh hoặc hai ROI. Thay một tham số Gaussian mỗi lượt so sánh. Đánh giá độ sắc bằng chi tiết quan sát được, tránh dùng PSNR so với gốc làm thước đo độ nét.

### 6.4. `src/processing/edge_detection.py` (Mục III.1)
Chọn x tăng sang phải, y tăng xuống dưới. Dùng các ma trận theo quy ước tương quan.

| Toán tử | Kx | Ky | Hệ số chia khi so sánh |
|---|---|---|---|
| Sobel | `[[-1,0,1],[-2,0,2],[-1,0,1]]` | `[[-1,-2,-1],[0,0,0],[1,2,1]]` | 8 |
| Prewitt | `[[-1,0,1],[-1,0,1],[-1,0,1]]` | `[[-1,-1,-1],[0,0,0],[1,1,1]]` | 6 |

1. Tính Gx, Gy trên gray bằng `cv2.Sobel` với ksize = 3, scale = 1 và cặp bậc (1,0), (0,1). Prewitt dùng `filter2D`. Cả hai dùng CV_32F, cùng biên. Lưu đáp ứng thô có dấu. Gx đo biến thiên theo x nên nhấn mạnh cạnh dọc. Gy nhấn mạnh cạnh ngang.
2. Chia hai thành phần cho hệ số tương ứng để cùng trả về 1 trên dốc tăng một mức mỗi pixel theo trục xét ở vùng trong ảnh. Tính `M = np.hypot(Gx, Gy)` từ hai thành phần đã chia. Chỉ lấy trị tuyệt đối nếu hiển thị riêng độ lớn từng thành phần.
3. Lưới 2 hàng × 3 cột gồm Gx, Gy, M. Dùng chung thang đối xứng [−A,A] cho bốn ảnh có dấu, A là trị tuyệt đối lớn nhất. Dùng chung [0,B] cho hai ảnh M, B là cực đại chung. Nếu A hoặc B bằng 0, dùng 1 làm cận hiển thị. Tránh kéo giãn riêng từng ảnh.
4. Đối chiếu trên cạnh mạnh, chi tiết mảnh và vùng phẳng. Kiểm tra ảnh hằng cho gradient 0 và đảo chiều bậc sáng làm đổi dấu đạo hàm. Giải thích ảnh hưởng của trọng số giữa, không xếp hạng bằng độ sáng bản đồ cạnh.

`sobel_edges(gray)` và `prewitt_edges(gray)` trả cùng cấu trúc gồm raw_x, raw_y, divisor, gx, gy, magnitude. Các mảng đều float32 (H,W). `prewitt_kernels()` trả hai ma trận float32. Kiểm tra Gx, Gy trước mọi ánh xạ màu. Laplacian là tham chiếu tùy chọn ngoài 11 mục.

### 6.5. `src/processing/custom_kernels.py` (Mục III.2)
Thiết kế từ hiệu ứng mong muốn. Tổng hệ số S quyết định đáp ứng trên vùng hằng c theo `R = cS`. Lọc RGB từng kênh bằng `filter2D` với CV_32F. Lưu R trước bước hiển thị.

| Kernel | Ma trận hoặc quy tắc dựng | S | Hiển thị và mục đích |
|---|---|---:|---|
| identity | `[[0,0,0],[0,1,0],[0,0,0]]` | 1 | Q(R), đối chứng giữ nguyên |
| emboss | `[[-2,-1,0],[-1,0,1],[0,1,2]]` | 0 | Q(128 + R), vùng phẳng xám, hai hướng sáng tối tạo cảm giác nổi |
| edge_outline | `[[-1,-1,-1],[-1,8,-1],[-1,-1,-1]]` | 0 | Q(abs(R)), hiện cả hai cực tính trên nền tối |
| horizontal_motion | Ma trận 7×7 toàn 0 trừ hàng thứ tư gồm bảy số 1/7 | 1 | Q(R), nhòe theo chiều ngang |

Để thể hiện quá trình tự thiết kế, chọn thêm `K_mix(λ) = (1−λ)I₇ + λK_motion`, với I₇ là kernel 7×7 chỉ có tâm bằng 1. Thử λ = 0.25 và 0.75. Dự đoán khi tăng λ, chi tiết biến đổi theo x bị làm mượt mạnh hơn. Kiểm tra tổng bằng 1, so sánh trên cùng ROI và giải thích kết quả quan sát. Đây là biến thể mở rộng của nhóm.

In từng ma trận, kích thước, tổng, min/max hệ số, min/max đáp ứng thô và công thức hiển thị. Dùng ảnh gốc làm đối chứng cho lưới hiệu ứng.

`get_preset_kernels()` trả bốn ma trận mới. `mix_kernel(weight)` kiểm tra λ thuộc [0,1]. I₇ có đúng một số 1 ở tâm, tránh dùng np.eye(7). `apply_custom_kernel(rgb,K)` trả R float32. `render_response(name,R)` áp dụng đúng quy tắc trong bảng, hai kernel mix dùng Q(R). `describe_kernel(name,K,R)` tạo bản ghi theo mục 09.

### 6.6. `src/processing/nonlinear_filters.py` (Mục III.4)
| Hàm | Xử lý |
|---|---|
| `median_filter(image, kernel_size=3)` | Kiểm tra `kernel_size >= 3` và lẻ; trả `cv2.medianBlur(image, kernel_size)`. |
| `bilateral_filter(image,d,sigma_color,sigma_space)` | Nhận RGB uint8, gọi bilateralFilter với borderType=BORDER_REPLICATE. Trả RGB uint8. |

Median lấy trung vị từng kênh nên có thể loại điểm cực đoan và làm mất nét mảnh. Bilateral giảm trọng số khi xa tâm hoặc khác màu. So sánh ba kích thước Median và hai cấu hình Bilateral trên RGB gốc. Khi đổi đồng thời d và hai sigma, chỉ kết luận về cả cấu hình.

### 6.7. Tạo dữ liệu thử trong src/noise.py

`make_scenarios(rgb,seed,std,amount)` tạo từ điển theo thứ tự original, gaussian, salt_pepper, kèm thông tin nhiễu. Kiểm tra std ≥ 0 và amount thuộc [0,1].

Dùng `np.random.SeedSequence(42).spawn(2)` tạo hai seed con theo thứ tự Gaussian rồi muối tiêu. Tạo một `np.random.default_rng` cho mỗi seed. Tạo mỗi ảnh nhiễu đúng một lần và lưu PNG cùng mã băm.

| Kịch bản | Cách tạo từ RGB gốc | Kiểm tra |
|---|---|---|
| Gốc | Không thêm nhiễu | Ảnh tham chiếu chung |
| Gaussian | Cộng nhiễu chuẩn độc lập theo phần tử, trung bình 0, σ = 20 trên thang 0–255, sau đó Q | Đo thống kê nhiễu trước clipping. Sau clipping phân phối có thể thay đổi. |
| Muối tiêu | Lấy ngẫu nhiên n = round(0.03HW) vị trí khác nhau, không hoàn lại. Gán n//2 vị trí về 0 và phần còn lại về 255 trên cả ba kênh. | Ghi số vị trí đã chọn. Số pixel thực sự đổi có thể thấp hơn nếu đã đen hoặc trắng. |

Dùng `rng.choice(H*W,size=n,replace=False)`, đổi chỉ số thành tọa độ y,x. Không chọn riêng từng kênh. Lưu hash mảng theo bytes thứ tự C cùng shape và dtype để kiểm tra lại sau khi lọc. Phân biệt hash mảng với hash tệp PNG nén.

### 6.8. Định lượng trong src/metrics.py

`image_stats(image)` trả min, max, mean, std (ddof=0) theo kênh. `compare(reference,candidate)` kiểm tra cùng shape, uint8, trả mae, mse, psnr_db từ cùng một mảng sai số.

**Cách đo.** Đặt X là RGB tham chiếu, Y là kết quả uint8 sau lọc hoặc đầu vào chưa lọc. Ép cả hai sang float64 trước khi trừ. Tính trên toàn ảnh, N = H × W × 3 và e = Y − X.

- MAE = Σ abs(e) / N, sai lệch tuyệt đối trung bình theo phần tử.
- MSE = Σ e² / N, nhạy hơn với sai số lớn.
- PSNR = 10 log₁₀(255² / MSE) dB. Khi MSE = 0, ghi +∞. MSE và PSNR cho cùng thứ tự chất lượng khi cùng miền giá trị.
- Trong từng kịch bản nhiễu, tính ΔMAE = MAE trước lọc − MAE sau lọc. Giá trị dương cho thấy sai số tuyệt đối giảm. Không lấy hiệu hai PSNR vô hạn.

### 6.9. Điều phối III.3 trong src/experiments.py

Cố định cấu hình trước khi đo. Mỗi kịch bản có năm dòng, tổng cộng 15 dòng. Bộ lọc đều nhận cùng mảng RGB uint8 của kịch bản. Các phép lọc không nối tiếp nhau.

| Phương án | Cấu hình chuẩn | Vai trò |
|---|---|---|
| Không lọc | Giữ nguyên đầu vào | Mốc sai số trước lọc |
| Mean | 5×5 | Trung bình đều |
| Gaussian | 5×5, σ = 1.2 | Trung bình có trọng số |
| Median | 5×5 | Trung vị |
| Bilateral | d = 5, sigmaColor = 50, sigmaSpace = 50 | Làm mịn theo khoảng cách và màu |

Kích thước danh nghĩa tương tự không bảo đảm miền hỗ trợ hay độ mờ tương đương. Báo cáo theo cấu hình cụ thể. Sharpen và kernel hiệu ứng được so sánh riêng ở P04–P05 vì mục tiêu khác khử nhiễu.

1. `build_filters(config)` tạo bốn callable đã gắn tham số bằng functools.partial. Dùng cùng hàm ở P04 và III.4. Tách tên kịch bản nhiễu khỏi tên bộ lọc trong khóa.
2. `benchmark_filter(fn,image,warmup,repeats)` trả ảnh sau lần đo cuối và mảng thời gian. Dùng `time.perf_counter_ns()` đo trên cùng máy, khởi động thử 3 lần rồi đo 20 lần mỗi cấu hình. Báo trung vị theo ms, chia ns cho 10⁶. Tính cả ép kiểu và Q cần thiết để trả RGB uint8. Loại thời gian đọc, sinh nhiễu, đo sai số, vẽ và ghi tệp. Mốc không lọc ghi N/A cho thời gian.
3. `run_comparison(scenarios,config)` lấy original làm tham chiếu duy nhất. Với từng kịch bản, tính baseline trước rồi đo bốn bộ lọc. Dùng cùng input, xác nhận hash không đổi. Không tính thời gian baseline. Trả các hàng và mảng ảnh theo khóa (scenario,method).
4. Kiểm tra đúng tích Descartes 3 × 5, gồm 12 dòng đo và 3 baseline. Mỗi dòng đo có 20 mẫu, tổng 240 mẫu sau khởi động. Đối chiếu kết quả original với cùng cấu hình ở P04 và III.4. Không gộp các cấu hình khảo sát bổ sung vào bảng chuẩn.

**Cách đọc bảng.** Với từng ảnh nhiễu, so kết quả với đầu vào chưa lọc và chỉ ra bộ lọc giảm MAE nhiều nhất, bộ lọc có PSNR cao nhất và bộ lọc nhanh nhất. Đối chiếu lại trên ROI có cạnh và vùng phẳng. Nếu sai số giảm nhưng chi tiết mất, mô tả cả hai. Giới hạn kết luận trong ảnh, seed, tham số và máy đã đo.

<a id="html"></a>

## 07. Thiết kế bảng HTML và lưới hình

- **`src/figures.py`** cung cấp `grid(items,ncols)`, `crop_zoom(image,box)`, `gradient_grid(results)`. Trả Figure, ẩn trục thừa, ghi rõ mã mục và tham số. Gọi display rồi đóng Figure sau khi lưu. Ảnh xám dùng vmin=0, vmax=255. Histogram dùng cùng 256 bin và cùng trục trong mỗi nhóm.
- **Chọn ROI tại P02.** Dùng hai hộp (x0,y0,x1,y1) đã xác nhận cho ảnh chính, lưu theo đường dẫn và hash. Khi chưa cấu hình, chia gray thành lưới tối đa 4×4 ô không rỗng bằng các mốc nguyên cách đều. Lấy ô có trung bình độ lớn gradient cao nhất và thấp nhất làm gợi ý, phá hòa theo thứ tự hàng rồi cột. Dùng sai phân tuyệt đối trên float32, đặt sai phân cuối mỗi trục bằng 0. Nếu ảnh phẳng, quá nhỏ hoặc chọn trùng, ghi thiếu bằng chứng thay vì suy diễn. Cho phép đặt lại hai ô sau khi quan sát.
- **Kiểm tra ROI.** 0 ≤ x0 < x1 ≤ W, 0 ≤ y0 < y1 ≤ H. Chỉ vẽ khung lên bản sao. Lọc toàn ảnh rồi lấy `image[y0:y1,x0:x1]`, phóng cùng tỷ lệ nearest-neighbor. Mỗi kịch bản có lưới năm cột theo thứ tự bảng chuẩn và ba hàng toàn ảnh, cạnh, phẳng.
- **`src/html_visualize/tables.py` & `theme.css`:**
  - `render_table(title, columns, rows)` escape toàn bộ nội dung bằng `html.escape(str(value), quote=True)`.
  - Toàn bộ selector CSS nằm trong lớp `.lab2-table`, không ảnh hưởng giao diện chung của notebook.
  - Hỗ trợ 4 trạng thái chuẩn: `PASS`, `SKIP`, `FAIL`, `UNVERIFIED` (hiển thị cả màu lẫn nhãn chữ).
  - Bảng môi trường, danh mục thực, thống kê điểm ảnh, kernel, benchmark và tổng kết dùng bản ghi gốc. Chỉ làm tròn khi hiển thị. PASS cần bằng chứng, FAIL khi sai, SKIP cho phần tùy chọn có lý do, UNVERIFIED khi chưa đo.

<a id="notebook"></a>

## 08. Kịch bản từng cell của `notebook_lab2.ipynb`

M00 nêu đề và mục tiêu. M01–M07 mở đầu từng pha bằng câu hỏi và giả thuyết. Mỗi mã C là một code cell có tag tương ứng. Dùng Markdown sau mỗi nhóm để diễn giải bằng chứng. Khi đổi đầu vào hoặc cấu hình, khởi động lại kernel và chạy từ C01.

| Pha | Cell | Yêu cầu và thao tác | Bằng chứng cần hiện |
|---|---|---|---|
| P00 | C01 | Khởi tạo import, config và kiểm tra Python | Phiên bản, đường dẫn, kernel |
| P01 | C02 | Kiểm kê, chọn tệp, mở run và lưu manifest ban đầu | Số tệp thực, thiếu/dư, lỗi giải mã, run_id |
| P02 | C03 | Đọc ảnh, lưu bản sao, xác định ROI | RGB, gray, hai khung, kích thước và hash |
| P03 | C04 | I.1 cộng β | Gốc + 4 ảnh, histogram và clipping |
| P03 | C05 | I.2 nhân α | Gốc + 4 ảnh, mean và std |
| P03 | C06 | I.3 đảo mức | Cặp ảnh, kiểm tra đảo hai lần |
| P03 | C07 | I.4 ba ngưỡng | Gray + 3 mask, tỷ lệ trắng và bảng P03 |
| P04 | C08 | II.1 Mean | Kernel, đối chiếu blur và ROI |
| P04 | C09 | II.2 Gaussian | Hai nhóm cố định k hoặc σ |
| P04 | C10 | II.3 Sharpen | Hai mức s, cạnh và vùng phẳng |
| P05 | C11 | III.1 Sobel và Prewitt | Ma trận, lưới 2×3 cùng thang và nhận xét |
| P05 | C12 | III.2 bốn kernel và hai biến thể mix | Ma trận, đáp ứng, dự đoán và đối chiếu |
| P06 | C13 | III.4 Median và Bilateral | 5 ảnh lọc, gốc, nhận xét |
| P06 | C14 | III.3 tạo đầu vào | Ba ảnh, seed, số vị trí nhiễu, hash |
| P06 | C15 | III.3 chạy benchmark | 15 dòng, 3 lưới ROI, ΔMAE và thời gian |
| P07 | C16 | Ảnh phụ và xuất kết quả | Đọc lại PNG, danh sách tệp và trạng thái |
| P07 | C17 | Kiểm kê lại, kiểm tra mảng và chốt manifest | Bảng 11 mục, trạng thái từng kiểm tra nội bộ |

M08 tổng kết theo từng kịch bản. Nêu bằng chứng cụ thể khi độ mịn và giữ cạnh đánh đổi nhau. Không tự khẳng định pytest đạt trong notebook khi bộ test bên ngoài chưa kết thúc.

C16 dùng tối đa ba ảnh phụ khác ảnh chính. Mỗi ảnh chạy một cấu hình của từng nhóm xử lý, kiểm tra shape, dtype và bảo toàn ảnh. Thiếu ảnh phụ thì ghi SKIP với lý do, giữ nguyên bảng 15 dòng của ảnh chính.

<a id="outputs"></a>

## 09. Xuất tệp và quản lý đầu ra (`src/export.py`)

### 9.1. Vòng đời lần chạy

1. `create_run_dir(root,protected_dirs)` chuẩn hóa đường dẫn thực trước khi tạo thư mục. Trong repository chỉ cho phép gốc xuất mặc định `LAB_DIR/output` với đường dẫn thực đúng vị trí, không đi qua symlink sang nơi khác. Override dùng thư mục tạm riêng ngoài repository. Từ chối trùng, chứa hoặc nằm dưới nguồn thực hoặc fixture. Kiểm tra cả `ROOT/.data`.
2. Tạo run_id từ thời gian UTC có microsecond và hậu tố ngẫu nhiên, dùng mkdir với exist_ok=False. Mọi tên con là tương đối, không chứa .., kiểm tra đích sau resolve nằm trong đúng run. Từ chối tệp trùng. Chỉ manifest của run đang mở được cập nhật qua tệp tạm và thay thế nguyên tử.
3. C02 ghi RUNNING và snapshot trước lọc. C16 xuất dữ liệu, C17 đối chiếu snapshot sau với trước theo tập đường dẫn và SHA-256, so từng mảng gốc với bản sao. Chỉ chốt COMPLETED khi các kiểm tra bắt buộc của lần chạy đạt. Nếu bắt được lỗi, ghi FAILED, pha và lý do rồi phát sinh lại lỗi. Phiên bị ngắt giữ RUNNING là chưa hoàn tất. Chạy lại dùng run_id mới.
4. Kiểm tra quy tắc Git bằng `git check-ignore -v src/lab/lab_2/output/probe.png` từ gốc. Không đưa đầu ra chạy thử vào commit.

### 9.2. Hợp đồng tệp trong một run

| Đích | Nội dung và kiểm tra |
|---|---|
| manifest.json | run_id, trạng thái, hệ điều hành, Python, phiên bản gói, cấu hình, ảnh chính, ROI, seed, hash trước/sau, danh mục đầu ra, ảnh phụ, lỗi và kết quả kiểm tra |
| point_stats.csv | variant, parameter, channel, min, max, mean, std, clip_low, clip_high, white_ratio. Một dòng mỗi kênh, mask tính một kênh. |
| kernels.csv | name, rows, cols, matrix_json, sum, min, max, response_min, response_max, display_rule. Ghi đủ 6 kernel III.2. |
| comparison.csv | scenario, method, params_json, input_hash, mae, mse, psnr_db, delta_mae, median_ms. Khóa duy nhất (scenario,method). |
| timings.csv | scenario, method, repeat, elapsed_ns. 240 dòng đo. |
| P02/ đến P06/ | Ảnh gốc và gray, 12 biến thể điểm, 10 ảnh tuyến tính, lưới biên, 6 hiệu ứng, 5 ảnh phi tuyến, hai ảnh nhiễu và lưới so sánh. Tên tệp gồm mã mục, tham số và kịch bản. |
| P05/raw/ | Nếu lưu gradient để phân tích lại, dùng NPY float32 với allow_pickle=False khi đọc. |

CSV dùng UTF-8, tỷ lệ trong [0,1], trường không áp dụng để trống, PSNR vô hạn ghi inf. JSON dùng null cho giá trị không áp dụng, mã hóa vô hạn bằng chuỗi rõ nghĩa. Không ghi NaN. Với `save_image` dùng Pillow ghi PNG từ RGB hoặc gray. `verify_saved_image(path,expected)` mở lại, kiểm tra mode, shape, dtype, np.array_equal. Với hình ghép Matplotlib, kiểm tra đọc được và kích thước canvas, tách khỏi kiểm tra pixel ảnh xử lý.

<a id="tests"></a>

## 10. Kế hoạch kiểm thử 4 tầng

### 10.1. Ca kiểm thử và giá trị kỳ vọng

| Nhóm và tệp | Ca bắt buộc |
|---|---|
| Config · test_config.py | Đổi cwd, override sau import, đường dẫn chứa & và Unicode, chặn đường dẫn tương đối cho override, tham số sai và cấu hình benchmark không tồn tại. |
| Unit · test_common.py | Mảng rỗng, sai kênh, NaN, kernel chẵn. Q của [−1,0.5,1.5,255.6] cho [0,0,2,255]. |
| test_image_io.py | Fixture PNG đỏ thuần đọc lại [255,0,0], gray 76. Kiểm tra tệp hỏng, ảnh xám, trùng basename, ảnh dọc, thiếu file và hash thay đổi. |
| test_point_ops.py | 240 + 30 = 255, 10 − 30 = 0, β = 0 và α = 1 bảo toàn ảnh. Đảo hai lần, T = 128 cho [127,128,129] thành [0,0,255]. Tỷ lệ trắng không tăng theo T. |
| test_linear_filters.py | Ảnh hằng giữ nguyên. Xung 90 tại tâm cửa sổ Mean 3×3 cho 10. Kiểm tra góc ảnh với biên replicate. Gaussian đối chiếu kernel cùng σ. Sharpen tâm 100, bốn láng giềng 90, s = 1 cho 140. |
| test_edge_detection.py | Ảnh hằng cho 0. Dốc tăng 1 theo x cho Gx thô 8 và 6, sau chia đều 1 ở nội vùng, Gy = 0. Đổi trục, đảo chiều và kiểm tra M. |
| test_custom_kernels.py | Tổng hệ số, identity giữ nguyên. Vùng hằng cho emboss 128 và outline 0. Xung đơn kiểm tra đúng hướng nhòe. λ = 0 và 1 khớp hai kernel đầu mút. |
| test_nonlinear_filters.py | Median của tám số 100 và một 255 bằng 100. Bilateral bảo toàn vùng màu hằng trong sai số tối đa 1 mức. Kiểm tra sai k, d, σ. |
| test_noise.py | Cùng seed sinh cùng mảng. std = 0 hoặc amount = 0 giữ nguyên. Trên ảnh 10×10 toàn 100, amount 0.03 chọn đúng 3 vị trí, 1 đen và 2 trắng. |
| test_metrics.py | Hai ảnh giống cho 0, 0, +∞. Lệch đều 1 cho MAE = MSE = 1. Đen với trắng cho 255, 65025, 0 dB. Từ chối sai shape. |
| test_experiments.py | Kiểm tra tập 15 khóa, 3 hash đầu vào theo kịch bản có thể trùng trên fixture đặc biệt, 3 baseline không đo, 12 × 20 mẫu, trung vị tính lại được, không sửa input. Không đặt ngưỡng tốc độ tuyệt đối. |
| test_export.py | Dùng tmp_path, chặn thoát thư mục, symlink nếu hỗ trợ, đích nguồn, trùng run và ghi đè. Ảnh sai màu cùng kích thước phải bị phát hiện. |
| test_visuals.py | ROI x/y trên ảnh chữ nhật, biên ngoài, ảnh phẳng, thang gradient chung, escape HTML và trạng thái chữ. |
| Notebook · test_notebook.py | nbformat.validate v4, tag C01–C17 duy nhất và đúng thứ tự, AST hợp lệ, import nội bộ qua lab_2, không wildcard. Kiểm tra quy ước mã ở §2 bằng tokenize và AST cho Python, rà riêng CSS. |
| Notebook · test_run_notebook.py | Đọc notebook vào bộ nhớ, xóa output cũ trong bản thử. Dùng NotebookClient với kernel_name="cv-lab2", allow_errors=False, timeout hữu hạn mỗi cell và resources.metadata.path trỏ thư mục notebook. Truyền hai override trước khi mở kernel. Kiểm tra các cell thực sự chạy và manifest hoàn tất. |
| Integration · test_lab2_flow.py | Chạy xuyên suốt trên fixture tổng hợp có cạnh và vùng phẳng. Đối chiếu PNG, CSV, snapshot nguồn và chạy hai lần khác run_id. So kết quả xác định, loại thời gian và ID. |

Dùng np.array_equal cho uint8 khi kỳ vọng chính xác. So kernel float32 bằng allclose với rtol=1e-5, atol=1e-5. Tạo fixture trong thư mục riêng, đặt nguồn và output ngang cấp. Với test notebook, tạo đúng đường dẫn tương đối của IMAGE_REL dưới nguồn tạm. Test thực thi không tự gọi pytest từ notebook.

### 10.2. Chạy và báo cáo

Từ gốc repository, thêm src/lab vào đường dẫn import của pytest bằng tùy chọn cục bộ. Chỉ định tường minh bốn thư mục để kiểm tra discovery.

```bash
python -m pytest -o pythonpath=src/lab --import-mode=importlib --collect-only -q src/lab/lab_2/config/__tests__ src/lab/lab_2/src/__tests__ src/lab/lab_2/notebook/__tests__ src/lab/lab_2/__tests__
python -m pytest -o pythonpath=src/lab --import-mode=importlib -ra src/lab/lab_2/config/__tests__ src/lab/lab_2/src/__tests__ src/lab/lab_2/notebook/__tests__ src/lab/lab_2/__tests__
```

Kiểm tra đủ bốn nhóm được thu thập và không có test bắt buộc bị bỏ qua. Ghi số passed, failed, skipped và lỗi collection. Sau đó chạy Restart Kernel and Run All Cells với nguồn thật và không đặt override. Ghi nền tảng đã chạy. Kết quả fixture không xác nhận bộ Kodak hoặc hệ điều hành chưa thử.

<a id="delivery"></a>

## 11. Thứ tự triển khai tuần tự

Chỉ bắt đầu sau khi hai tài liệu kế hoạch đã được nhóm phê duyệt. Làm tuần tự từng bước, kiểm thử đạt mới sang bước kế tiếp:

1. **IMP-00** tạo package, config và test_config. Xác nhận import từ gốc và notebook.
2. **IMP-01:** Tạo `src/image_io.py` và `test_image_io.py`.
3. **IMP-02** triển khai common, point_ops và các test tương ứng.
4. **IMP-03:** Tạo `src/processing/linear_filters.py` và `test_linear_filters.py`.
5. **IMP-04:** Tạo `src/processing/edge_detection.py` và `test_edge_detection.py`.
6. **IMP-05:** Tạo `src/processing/custom_kernels.py` và `test_custom_kernels.py`.
7. **IMP-06:** Tạo `src/processing/nonlinear_filters.py` và `test_nonlinear_filters.py`.
8. **IMP-07** hoàn thành noise, metrics, experiments và ba module test tương ứng. Kiểm tra 15 khóa bằng fixture trước khi vẽ.
9. **IMP-08** triển khai figures, html_visualize, export và test_visuals, test_export. Xác minh đầu ra trong tmp_path.
10. **IMP-09** ghép notebook, chạy hai test notebook, test tích hợp, bộ test đầy đủ và notebook với nguồn thật. Hoàn thiện README và lưu notebook kèm kết quả.

**Điều kiện bàn giao**

- [ ] Đủ 11/11 mục ở C04–C15 và bằng chứng đọc ảnh ở C03.
- [ ] Mỗi nhóm có giải thích tham số, hình và kết luận bám số liệu, nêu trường hợp mất chi tiết.
- [ ] Đủ 15 tổ hợp, 240 mẫu thời gian, PNG đọc lại đúng, ROI cố định, nguồn nguyên vẹn.
- [ ] Bốn nhóm test đạt và notebook chạy sạch trên dữ liệu thật. Ghi riêng trạng thái Windows và macOS.
- [ ] Ghi rõ các phần tùy chọn chưa chạy và lý do. Không để số liệu mẫu trong kết luận.

<a id="refs"></a>

## 12. Tài liệu chính thức để tra cứu

| Nội dung | Nguồn |
|---|---|
| Phạm vi, dữ liệu, thực nghiệm | Đề Lab 2 và `plan_overview_v2.md` trong COMPUTER_VISION |
| Quy ước repository | Đối chiếu README, quy tắc trong .agents và mẫu Lab 1 tại checkout thực trước khi tạo tệp |
| Cơ chế import và notebook | [pytest import modes](https://docs.pytest.org/en/stable/explanation/pythonpath.html) · [nbclient](https://nbclient.readthedocs.io/en/latest/client.html) |
| Tài liệu thư viện | [OpenCV · Image Filtering](https://docs.opencv.org/4.x/d4/d86/group__imgproc__filter.html) · [OpenCV · Color Conversions](https://docs.opencv.org/4.x/d8/d01/group__imgproc__color__conversions.html) · [NumPy Docs](https://numpy.org/doc/stable/) · [Pillow Docs](https://pillow.readthedocs.io/en/stable/) · [pytest Docs](https://docs.pytest.org/) · [nbclient Docs](https://nbclient.readthedocs.io/) |
