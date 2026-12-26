# Lab 3 · Kế hoạch chi tiết Canny Edge Detector

- **Motivation/Background**: Lab 3 cần đặc tả triển khai Canny đủ rõ để nhóm xác minh thiết kế trước khi chuẩn bị ảnh và viết code.
- **Purpose**: Chốt cây file, hợp đồng xử lý, thí nghiệm, kiểm thử và cách bàn giao cho Lab 3.
- **Overview Pipeline**: Kế thừa phạm vi overview đã duyệt → thiết kế module và E01–E09 → rà liên kết và điều kiện nghiệm thu → chờ duyệt toàn bộ detail.
- **Detailed Plan**: §1 mục tiêu; §2 điều kiện triển khai; §3 cây file; §4 luồng và hợp đồng; §5 tham số; §6 E01–E09; §7 notebook; §8 dữ liệu; §9 kiểm thử; §10 đầu ra và thứ tự làm.
- **References**: Slide Canny Edge Detector do người dùng cung cấp; [quy tắc Markdown](../../../../../.agents/rules/MD_CONVENTION.md); [plan overview đã duyệt](../../../plan_overview/lab/lab3/plan_overview_lab3.md); [OpenCV Canny](https://docs.opencv.org/4.x/da/d22/tutorial_py_canny.html); [scikit-image Canny](https://scikit-image.org/docs/stable/api/skimage.feature.html).
- **Created**: 2026-12-26T02:10:18+07:00
- **Last Updated**: 2026-12-26T13:28:23+07:00

---

[STATUS: DRAFT] · Plan Detail V0.3 · 26/12/2026 — Chờ duyệt toàn bộ

**Phạm vi.** Thiết kế triển khai cho [overview Lab 3 V0.7 đã được duyệt](../../../plan_overview/lab/lab3/plan_overview_lab3.md). Tài liệu này chốt các file dự kiến, hợp đồng xử lý, thứ tự notebook, bằng chứng và cách nghiệm thu. Chưa tạo ảnh, nhãn biên, môi trường, code hay notebook.

[1. Mục tiêu](#goal) · [2. Phạm vi](#scope) · [3. Cây file](#structure) · [4. Luồng gọi](#contracts) · [5. Tham số](#parameters) · [6. E01–E09](#experiments) · [7. Notebook](#notebook) · [8. Dữ liệu](#data) · [9. Kiểm thử](#tests) · [10. Đầu ra](#outputs)

---

<a id="goal"></a>

## 1. Mục tiêu và đầu ra

- Giải thích năm bước Canny, sigma và ngưỡng kép; nêu ưu, nhược điểm, ứng dụng và so sánh nguyên lý với Sobel/Laplacian.
- Thực hiện Canny bằng OpenCV và scikit-image; khảo sát tham số và ba tình huống ảnh: nhiễu, tương phản thấp, nhiều chi tiết.
- Minh họa thành công hai ứng dụng trên ảnh thật: phân đoạn một vùng khép kín và nhận dạng hình dạng qua đường bao; ghi riêng ca thất bại nếu có.
- So sánh precision/recall/F1 của Canny, Sobel và Laplacian trong 2–3 ROI ảnh thật có nhãn biên thủ công, cùng dung sai đã định; không suy rộng ra ảnh chưa gán nhãn.
- Trả lời bốn câu hỏi mở rộng bằng Markdown có dẫn tới hình/bảng của chính notebook hoặc tài liệu kỹ thuật phù hợp.
- Đầu ra sau triển khai: một notebook chạy từ đầu, module xử lý có test, ảnh nguồn và nhãn ROI có provenance/checksum, hình/bảng kết quả và bản tổng kết giới hạn.

---

<a id="scope"></a>

## 2. Phạm vi và điều kiện triển khai

- [`src/lab/lab_3/`](../../../../../src/lab/lab_3) hiện chỉ là khung thư mục với README và `.gitkeep`; [`.data/lab/lab3/`](../../../../../.data/lab/lab3) chưa có ảnh.
- Khi triển khai, tạo `src/lab/lab_3/.venv` bằng Python 3.11, cài dependency riêng, kiểm tra phiên bản thực tế rồi chọn chính interpreter của `.venv` làm kernel. Chưa có `.venv` hoặc kernel Lab 3 được tạo.
- Direct dependencies dự kiến trong `requirements.txt`: NumPy, OpenCV, scikit-image, Pillow, Matplotlib, ipykernel, pytest, nbformat, nbclient. Cài vào `.venv`, ghi phiên bản thực tế của các dependency trực tiếp vào file này trước lần test/smoke cuối, rồi xác nhận import và chạy bằng đúng phiên bản đó. Notebook hiển thị `sys.executable` và phiên bản thư viện; smoke kiểm interpreter thuộc `.venv` Lab 3. Kernelspec `cv-lab3` đăng ký dưới prefix `.venv`, không phụ thuộc kernel toàn máy.
- Kế hoạch này không thay đổi ảnh nguồn hoặc code của phần khác trong repository. Thư mục `.venv/` và `output/` được [`.gitignore`](../../../../../.gitignore) ở gốc bỏ qua; kết quả mỗi lượt nằm tại `src/lab/lab_3/output/<run_id>/`.
- Đây là bài thực hành xử lý ảnh, không huấn luyện mô hình. Không tạo train/val/test hay checkpoint. Precision/recall/F1 chỉ tính trên ROI có nhãn tham chiếu thủ công, nêu rõ giới hạn của nhãn và không gọi mật độ cạnh là accuracy.

---

<a id="structure"></a>

## 3. Cây file và trách nhiệm module

```text
.data/lab/lab3/
├── README.md
├── manifest.csv
├── images/
│   └── img_001.jpg ...
└── reference_edges/
    ├── reference_manifest.csv
    └── roi_001.png ...
src/lab/lab_3/
├── README.md
├── requirements.txt
├── .venv/
├── __init__.py
├── config/
│   ├── __init__.py
│   ├── experiments.json
│   ├── settings.py
│   └── __tests__/test_settings.py
├── src/
│   ├── __init__.py
│   ├── images.py
│   ├── variants.py
│   ├── edges.py
│   ├── analysis.py
│   ├── applications.py
│   ├── visualize.py
│   ├── artifacts.py
│   └── __tests__/
│       ├── test_images.py
│       ├── test_variants.py
│       ├── test_edges.py
│       ├── test_analysis.py
│       ├── test_applications.py
│       └── test_artifacts.py
├── notebook/
│   ├── lab3_canny_edge_detector.ipynb
│   └── __tests__/test_notebook_contract.py
├── __tests__/test_data_contract.py
├── __tests__/test_lab3_smoke.py
└── output/<run_id>/
```

Các README khung hiện có được cập nhật khi code tương ứng tồn tại. Không tạo file rỗng chỉ để đủ cây. Notebook import qua `lab_3.config` và `lab_3.src`; thêm `ROOT/src/lab` vào import path một lần ở cell thiết lập. `ROOT` được xác định bằng cách tìm các mốc thư mục của repo, không ghi đường dẫn máy cá nhân. Các module không import notebook và không đọc/ghi file ở thời điểm import.

`config/experiments.json` là nguồn duy nhất cho đường dẫn tương đối, mốc tham chiếu, dãy sigma/ngưỡng và quy tắc chấm ROI. `settings.py` chỉ đọc, kiểm tra cấu trúc/giá trị và giải quyết đường dẫn từ gốc repo; không chứa bản sao ngưỡng. Notebook in cấu hình đã đọc ngay đầu mỗi nhóm thí nghiệm để người học nhìn thấy biến đang thay đổi, không định nghĩa lại dãy tham số trong cell. Các module không tự chọn ảnh hoặc tự chạy toàn bộ thí nghiệm khi import.

---

<a id="contracts"></a>

## 4. Luồng gọi và hợp đồng dữ liệu

```mermaid
flowchart LR
    A["experiments.json + manifest.csv + ảnh/nhãn ROI"] --> B["settings + images · config, ID, RGB, gray"]
    B --> C["edges · bản đồ biên / gradient"]
    B --> D["variants · bản dẫn xuất có seed"]
    D --> C
    C --> E["analysis · thống kê / timing / metric ROI"]
    C --> I["applications · vùng kín / hình dạng"]
    C --> F["visualize · hình / bảng"]
    E --> F
    I --> F
    F --> G["notebook · nhận xét theo bằng chứng"]
    G --> H["artifacts · ghi tường minh"]
    H --> O["output/<run_id>/"]
```

| Thành phần | Input | Output và lỗi cần xử lý |
|---|---|---|
| `experiments.json` | Đường dẫn tương đối và tham số E01–E09 được chốt trong plan | Nguồn cấu hình duy nhất; gồm mốc, dãy khảo sát, seed, timing, ngưỡng hóa Sobel/Laplacian, dung sai chấm ROI và lựa chọn ảnh sau audit. Không chứa đường dẫn máy cá nhân. |
| `settings.py` | `experiments.json`, vị trí module/gốc repo | Cấu hình đã kiểm kiểu, miền giá trị, khóa bắt buộc và các `Path` nguồn/output; báo rõ config/ảnh/kho dữ liệu thiếu khi chạy, không tự tải hoặc hardcode ngưỡng. |
| `images.py` | `manifest.csv`, `image_id`, `Path` ảnh hoặc RGB `uint8` H×W×3 | Đọc manifest thành danh mục theo ID, từ chối ID/đường dẫn trùng hoặc đường dẫn thoát khỏi `images/`; tra ID ra ảnh. Đọc RGB `uint8`; gray `uint8` 2D và gray float [0,1] từ cùng gray. Từ chối file thiếu/hỏng/rỗng; không sửa ảnh nguồn. |
| `variants.py` | Ảnh sạch, mức biến đổi, seed | Bản nhiễu/giảm tương phản và metadata phép biến đổi. Cùng input và seed cho cùng output; không ghi file, không sửa mảng nguồn. |
| `edges.py` | Gray 2D hợp lệ, sigma/ngưỡng | `cv2.Canny` trả mask `uint8` 0/255; `skimage.feature.canny` trả mask `bool`; Sobel trả độ lớn gradient, Laplacian trả độ lớn đáp ứng đạo hàm bậc hai, đều dạng float. Không trộn các loại output trong cùng phép đo tỷ lệ biên. |
| `analysis.py` | Mask, gradient, callable xử lý, ROI và nhãn biên tham chiếu | Tỷ lệ pixel biên, thành phần liên thông, timing, mask ngưỡng hóa từ đáp ứng Sobel/Laplacian và precision/recall/F1 với ghép biên một-một trong dung sai. Không tính metric khi ROI/nhãn không hợp lệ. |
| `applications.py` | Mask cạnh và ảnh nguồn | Vùng tô kín theo contour; đường bao và nhãn hình dạng theo số đỉnh, kèm trạng thái khi không tìm thấy contour phù hợp. Không tuyên bố nhận dạng đối tượng tổng quát. |
| `visualize.py` | Ảnh/biên/gradient và metadata | Figure hoặc bảng HTML có nhãn rõ trong bộ nhớ; không tạo thư mục hoặc ghi tệp. Caller đóng figure sau khi hiển thị/lưu để tránh giữ bộ nhớ. |
| `artifacts.py` | `output_root`, `run_id`, figure, metrics và metadata do notebook truyền | Ghi PNG, `metrics.csv`, `run_metadata.json` dưới đúng `output/<run_id>/`; kiểm `run_id` an toàn, tránh ghi đè lượt khác, không nhận đích là kho ảnh nguồn. Chỉ có I/O khi được gọi tường minh. |

**Hợp đồng hàm cho ảnh và phát hiện biên.** `images.py` tạo một gray `uint8` từ RGB, rồi chia giá trị gray đó cho 255 để tạo gray float [0,1]; không chuyển RGB sang gray độc lập lần hai. Như vậy hai thư viện nhận cùng cấu trúc độ sáng ở hai kiểu dữ liệu. `edges.py` gồm bốn phép xử lý với ranh giới sau:

| Hàm dự kiến | Đầu vào | Đầu ra |
|---|---|---|
| `canny_opencv` | Gray `uint8` H×W, sigma, ngưỡng thấp/cao | Mask `uint8` H×W, chỉ 0 hoặc 255. |
| `canny_skimage` | Gray float H×W trong [0,1], sigma, hai ngưỡng tường minh hoặc cả hai `None` | Mask `bool` H×W. |
| `sobel_magnitude` | Gray hợp lệ, cấu hình làm trơn được ghi rõ | Độ lớn gradient dạng float H×W. |
| `laplacian_magnitude` | Gray hợp lệ, cấu hình làm trơn được ghi rõ | Độ lớn đáp ứng Laplacian dạng float H×W. |

Các hàm từ chối ảnh rỗng, sai chiều, sai dtype hoặc chứa giá trị không hữu hạn; sigma phải dương, hai ngưỡng tường minh phải có thứ tự thấp < cao. Riêng scikit-image chỉ cho phép hai ngưỡng cùng `None` hoặc cùng tường minh. Các hàm không đọc/ghi file và không sửa mảng đầu vào. Mốc tham số và quy tắc kernel được chốt ở §5.

Quy tắc chuyển đổi: đọc ảnh màu dưới dạng RGB; OpenCV nhận gray `uint8`; scikit-image nhận gray `float` chuẩn hóa [0,1]. Ghi dtype và dải giá trị cạnh mọi cặp hình so sánh. Không thay đổi kích thước ảnh giữa các cấu hình trong cùng thí nghiệm. Nếu cần resize để hiển thị, chỉ thay đổi bản trình bày và giữ số đo trên ảnh gốc. Luồng thực nghiệm là notebook chọn `image_id` → `images` tra manifest/đọc ảnh → `variants` nếu cần → `edges` → `analysis`/`applications` → `visualize` → nhận xét notebook. Khi lưu, notebook gọi `artifacts` với hình, metrics và metadata. Chỉ đọc manifest/ảnh hoặc lệnh xuất được caller yêu cầu mới có I/O.

---

<a id="parameters"></a>

## 5. Cấu hình thuật toán và tham số

Khi triển khai, ghi các giá trị trong bảng dưới đây vào `config/experiments.json`. Các con số ở đây là đặc tả để rà plan; JSON là nguồn duy nhất được code và notebook đọc khi chạy. Dùng `json` của Python, không thêm dependency YAML. Cấu trúc dự kiến:

| Nhóm khóa JSON | Nội dung và ràng buộc |
|---|---|
| `paths` | Đường dẫn tương đối từ gốc repo đến manifest ảnh, `reference_manifest.csv`, thư mục nhãn ROI và output; `settings.py` từ chối đường dẫn thoát khỏi khu vực được phép. |
| `images` | `image_id` theo vai trò E01/E04/E05/E06/E09; cho phép ID vùng và ID hình dạng ở E09 khác nhau. Chốt sau audit ảnh và kiểm ID có trong manifest. |
| `baseline`, `sweeps` | Sigma/ngưỡng riêng cho OpenCV và scikit-image ở E01–E03/E06; tất cả dãy khảo sát nằm trong JSON, notebook chỉ hiển thị và duyệt qua dãy. |
| `variants` | Seed 42, nhiễu Gaussian std 20 trên gray 0–255 và hệ số giảm tương phản 0.5; không sửa ảnh nguồn. |
| `comparison` | Sigma E07, số warm-up/lượt đo, cách chuẩn hóa và ngưỡng hóa Sobel/Laplacian, dung sai ghép biên 2 pixel. |
| `applications` | Kernel đóng hình thái 3×3, tỷ lệ epsilon 0.02, tiêu chí diện tích contour được chốt từ ảnh audit trước lượt nghiệm thu. |

`settings.py` xác nhận sigma dương, ngưỡng thấp < cao trong đúng dải, số lượt timing dương, dung sai không âm, đường dẫn an toàn và ID có thể tra sau khi có manifest. Notebook hiện bảng giá trị từng E trước code thực nghiệm; mọi thay đổi phải sửa JSON và ghi lý do, không gõ đè ngầm trong cell.

| Thành phần | Mốc tham chiếu | Quy tắc diễn giải |
|---|---|---|
| OpenCV Canny | E01: `low=50`, `high=150`, `L2gradient=False`; Gaussian blur bên ngoài `cv2.Canny` với `sigma=1.0` | Đây là **mốc do bài chọn**, vì OpenCV cần truyền hai ngưỡng. E01 trùng cấu hình sigma 1.0 của E02. |
| scikit-image Canny | E01: `sigma=1.0`, `low_threshold=None`, `high_threshold=None` | Dùng gray float [0,1]. Đây là lượt theo mặc định ngưỡng của thư viện, không được gọi là tương đương với OpenCV 50/150. |
| Sigma | 0.5, 1.0, 2.0 trên cùng ảnh và cùng ngưỡng trong từng thư viện | OpenCV blur bên ngoài `cv2.Canny`; scikit-image nhận sigma trực tiếp. Không gọi hai pipeline là giống hệt. |
| Gaussian kernel OpenCV | `k = 2 × ceil(3 × sigma) + 1`, kernel vuông k×k | k luôn lẻ; với sigma 0.5/1.0/2.0 lần lượt là 5/7/13. Giữ quy tắc này ở E01, E02 và E03. |
| OpenCV thresholds | 30/90, 50/150, 80/200 | Thay một nhóm tham số mỗi lượt; mốc 50/150 là điểm so sánh. |
| scikit-image thresholds | E03 dùng cặp tường minh 0.05/0.15, 0.10/0.20, 0.15/0.30 trên ảnh float [0,1] | Cặp của scikit-image có thang riêng; ghi rõ phiên bản và xác nhận giá trị hợp lệ khi setup. E02 giữ `None` cho cả hai ngưỡng. |
| Ảnh dẫn xuất | Seed cố định 42; ghi phép thêm nhiễu và phép giảm tương phản | Lưu phiên bản dẫn xuất riêng hoặc tạo lại đúng seed; không ghi đè ảnh nguồn. |
| Timing | Một ảnh/kích thước cố định; warm-up 3 lần, đo 10 lần bằng `perf_counter` | Cùng thiết bị và tiền xử lý được công bố; báo median ms/ảnh và môi trường. Không suy diễn tốc độ toàn hệ thống từ một ảnh. |
| Đánh giá ROI E07 | 2–3 ROI nhỏ từ ảnh thật E04, nhãn biên thủ công, dung sai Euclid ≤2 pixel | Nhãn/ROI được khóa trước khi tính metric; cùng nhãn cho ảnh sạch và bản thêm nhiễu không đổi hình học. Chỉ kết luận trong phạm vi ROI. |

Khi triển khai, kiểm tra ảnh thực và phiên bản thư viện; nếu một giá trị trong bảng cần thay đổi vì không hợp lệ hoặc không chạy được, ghi rõ lý do và cập nhật plan trước khi chạy lại. Không ngầm đổi cấu hình sau khi nhìn kết quả để chọn hình đẹp.

---

<a id="experiments"></a>

## 6. Ma trận triển khai E01–E09

| Mã | Ảnh và thao tác | Kết quả ngay trong notebook |
|---|---|---|
| E01 | Ảnh chính theo `image_id`; RGB → một gray chung → Canny OpenCV và scikit-image với mốc riêng ở §5 | Hình RGB, gray, hai mask; bảng dtype/dải và tham số; nhận xét sau khi chạy. |
| E02 | Đúng ảnh E01; trong mỗi thư viện giữ ngưỡng, chỉ đổi sigma 0.5/1/2 | Hai lưới tách theo thư viện, cùng tỷ lệ; tỷ lệ pixel biên và nhận xét chi tiết/nhiễu. |
| E03 | Đúng ảnh E01; sigma 1.0 cố định, ba cặp ngưỡng riêng cho mỗi thư viện ở §5 | Lưới mask, bảng ngưỡng/tỷ lệ pixel biên, nhận xét biên yếu và liên tục. |
| E04 | Từ một ảnh sạch, tạo bản nhiễu Gaussian seed 42, độ lệch chuẩn 20 trên gray 0–255; so cùng cấu hình rồi tăng riêng sigma của ảnh nhiễu | Ảnh và mask đặt cạnh, tỷ lệ pixel biên, ROI cố định; nhận xét cạnh giả và chi tiết mất. |
| E05 | Một ảnh thực tương phản thấp và một cặp sạch/giảm tương phản 0.5 có kiểm soát; giữ sigma, đổi ngưỡng trên bản dẫn xuất | Ảnh, histogram gray và mask cùng vùng nhìn; nhận xét cạnh yếu/cạnh dư. |
| E06 | Ảnh thực nhiều chi tiết; giữ ngưỡng 50/150, so sigma 0.5/1/2 | Toàn ảnh và ROI cố định, tỷ lệ pixel biên; nhận xét chi tiết còn/mất. |
| E07 | Cùng ảnh sạch và đúng bản nhiễu của E04; Canny/Sobel/Laplacian với sigma 1.0; chấm trên 2–3 ROI có nhãn | Mask Canny, độ lớn gradient Sobel và đáp ứng Laplacian có chú thích riêng; timing gồm làm trơn và thuật toán; precision/recall/F1 theo ROI sạch/nhiễu. |
| E08 | Cùng ảnh chính và gray của E01 cho hai thư viện | Hai mask, bảng tiền xử lý/dtype/range/sigma/ngưỡng/mật độ cạnh; khác biệt chỉ được mô tả. |
| E09 | Một hoặc hai ảnh thật có vùng kín/hình dạng rõ; Canny kết hợp contour, morphology và xấp xỉ đa giác | Có ít nhất một vùng tô và một nhãn hình học quan sát được trên ảnh thật; ghi thêm ảnh trung gian và mọi ca thất bại. |

### 6.1. E01–E03

| Mã | Input và biến giữ cố định | Biến thay đổi | Bằng chứng và kiểm tra nhất quán |
|---|---|---|---|
| E01 | Một ảnh chính đọc bằng `image_id` từ manifest; RGB → gray `uint8` → gray float từ cùng mảng gray | Không khảo sát; chạy OpenCV `sigma=1.0`, `50/150`, `L2gradient=False` và scikit-image `sigma=1.0`, hai ngưỡng `None` | Hiện RGB, gray, hai mask; bảng ID, H×W, dtype/dải và tham số từng thư viện. Nhận xét chỉ viết sau khi thấy cạnh thực tế. |
| E02 | Cùng ID, H×W và gray của E01; OpenCV giữ `50/150`, scikit-image giữ hai ngưỡng `None` | Sigma 0.5, 1.0, 2.0 trong từng thư viện | Hai lưới tách theo thư viện, cùng vùng nhìn và tỷ lệ; bảng tỷ lệ pixel biên trên mask. Cột OpenCV sigma 1.0 phải trùng mask E01. Đánh dấu vùng mất chi tiết hoặc giảm cạnh nhiễu nếu ảnh thực chứng minh. |
| E03 | Cùng ID, H×W và gray của E01; sigma 1.0 trong từng thư viện | OpenCV: 30/90, 50/150, 80/200; scikit-image: 0.05/0.15, 0.10/0.20, 0.15/0.30 | Lưới mask với bảng ngưỡng và tỷ lệ pixel biên. OpenCV 50/150 phải trùng E01. Không coi cặp ngưỡng giữa hai thư viện có cùng thang đo; nhận xét vùng cạnh yếu sau khi chạy. |

`analysis.py` tính tỷ lệ pixel biên bằng số pixel khác 0 chia H×W cho mask OpenCV, hoặc số pixel `True` chia H×W cho mask scikit-image. Đây là số mô tả mật độ cạnh, không phải accuracy. Giữ cùng kích thước đầu vào và không chọn lại ảnh sau khi thấy kết quả của một cấu hình. Nếu một quan sát dự kiến không xuất hiện, ghi đúng điều đã thấy thay vì viết sẵn kết luận.

### 6.2. E04–E06

Trong ba thí nghiệm này, OpenCV Canny là mốc xử lý cố định để quan sát ảnh đầu vào và tham số đang thay đổi; E08 đối chiếu hai thư viện. Mọi bản dẫn xuất được tạo trong bộ nhớ từ ảnh nguồn, ghi rõ công thức, tham số và seed, không tính vào số ảnh nguồn thực. ROI là tọa độ `(x, y, width, height)` trên ảnh phân tích; chọn và ghi ROI một lần trước khi chạy các cấu hình của cùng thí nghiệm.

| Mã | Input và biến kiểm soát | Trình tự chạy | Hình, bảng và giới hạn kết luận |
|---|---|---|---|
| E04 · Nhiễu | Một ảnh sạch từ manifest. Tạo nhiễu Gaussian mean 0, độ lệch chuẩn 20 trên gray 0–255 bằng seed 42, clip về [0,255] rồi chuyển `uint8`. | Chạy ảnh sạch với sigma 1.0/ngưỡng 50/150; chạy ảnh nhiễu cùng cấu hình; chỉ trên ảnh nhiễu tăng sigma lên 2.0, giữ ngưỡng. | Hiện ảnh sạch, bản nhiễu và ba mask cùng tỷ lệ, thêm một ROI cố định; bảng mật độ cạnh. Pixel cạnh mới so với ảnh sạch chỉ là mô tả thay đổi, không tự động là biên giả theo ground truth. |
| E05 · Tương phản thấp | Một ảnh tương phản thấp thực từ manifest làm ví dụ; một ảnh sạch khác tạo cặp đối chứng bằng `mean + 0.5 × (gray − mean)`, clip/round về `uint8`. | Trên cặp đối chứng chạy ảnh sạch và bản giảm tương phản ở sigma 1.0/ngưỡng 50/150; chỉ với bản giảm tương phản đổi ngưỡng sang 30/90. Ảnh thực được chạy và nhận xét riêng, không ghép thành cặp trước/sau của ảnh khác. | Ảnh, histogram mức gray, mask cùng vùng nhìn và bảng mật độ cạnh. Nhận xét cạnh yếu có xuất hiện lại và cạnh dư có tăng hay không theo ảnh thực chạy được. |
| E06 · Nhiều chi tiết | Một ảnh thực có cấu trúc nhỏ được chọn theo manifest; giữ gray, H×W và ngưỡng 50/150. | Chạy sigma 0.5, 1.0, 2.0; dùng cùng ROI để xem cấu trúc nhỏ trong cả ba mask. | Toàn ảnh và ROI phóng to, tỷ lệ pixel biên toàn ảnh/ROI; gọi tên vùng chi tiết còn hoặc mất. Không đánh đồng mật độ cạnh lớn hơn với chất lượng tốt hơn. |

Không sửa ảnh nguồn hoặc thay ROI giữa các cấu hình để làm kết quả trông rõ hơn. Nếu mức biến đổi nêu trên không tạo ra hiệu ứng dự kiến trên ảnh đã chọn, ghi đúng kết quả và giới hạn thay vì điều chỉnh ngầm mức nhiễu, tương phản hoặc ngưỡng.

### 6.3. E07–E09

**E07 · Canny, Sobel, Laplacian.** Dùng ảnh sạch và đúng bản nhiễu của E04, cùng gray H×W. Mỗi pipeline làm trơn Gaussian sigma 1.0 đúng một lần rồi mới áp dụng thuật toán: Canny theo mốc OpenCV 50/150; Sobel tính độ lớn gradient từ hai hướng; Laplacian hiển thị độ lớn đáp ứng đạo hàm bậc hai. Pipeline Canny dùng bước blur trong `canny_opencv` hoặc blur bên ngoài rồi gọi Canny trực tiếp, không dùng cả hai. Hình đặt mask Canny nhị phân cạnh hai bản đồ đáp ứng liên tục với legend/thang riêng; chỉ chuẩn hóa bản sao để vẽ, không thay dữ liệu gốc dùng tính toán. Bảng mô tả ảnh, dạng đầu ra và phản ứng với nhiễu.

**Đo chất lượng biên E07.** Gán nhãn thủ công 2–3 ROI nhỏ trên ảnh nguồn sạch của E04 từ ảnh gốc, không dùng output của thuật toán làm nhãn. Lưu tọa độ, mask nhị phân và quy tắc gán nhãn trước khi tính điểm. Ảnh nhiễu chỉ thêm giá trị pixel nên dùng cùng mask tại cùng tọa độ. Canny dùng mask 0/255; Sobel/Laplacian giữ đáp ứng float để vẽ, đồng thời tạo bản mask đánh giá bằng chuẩn hóa min–max trên **toàn ảnh phân tích** sang uint8 0–255 và Otsu riêng cho từng phương pháp/ảnh, rồi mới cắt ROI. Trường hợp toàn ảnh có đáp ứng hằng trả mask rỗng; không chọn ngưỡng bằng cách xem nhãn. Các mask dự đoán trong ROI được ghép **một-một** với pixel biên nhãn ở khoảng cách Euclid ≤2 pixel; TP là cặp ghép, FP/FN là pixel dự đoán/nhãn chưa ghép. Báo precision, recall, F1 theo từng ROI và điều kiện sạch/nhiễu, kèm số pixel và quy tắc xử lý mẫu số 0 là `N/A`. Nhãn thủ công và ROI nhỏ có sai số chủ quan; không diễn giải kết quả thành thứ hạng chung cho mọi ảnh. Nếu nhãn thiếu/hỏng, E07 và nghiệm thu mục so sánh độ chính xác là `BLOCKED`, không tự báo PASS.

Timing E07 lấy cùng mảng gray và kích thước cho ba pipeline, không tính đọc file hay vẽ hình. Một lần đo gồm cả Gaussian blur và phép phát hiện cạnh; warm-up 3 lần, đo 10 lần bằng `perf_counter`, báo median ms/ảnh cùng interpreter, phiên bản thư viện và thiết bị. Canny có thêm non-maximum suppression và hysteresis, nên số đo là thời gian của **ba pipeline có đầu ra khác nhau**, không phải ba triển khai tương đương chức năng.

**E08 · Hai thư viện Canny.** Tái sử dụng ảnh chính và gray của E01, không chọn ảnh mới. Đặt hai mask cạnh nhau, bảng hóa dtype/dải gray, cách làm trơn, sigma, ngưỡng, dtype mask và tỷ lệ pixel biên. Có thể thêm overlay vùng khác nhau giữa hai mask nhưng nhãn chỉ là `khác biệt quan sát được`, không gọi đó là lỗi hay độ chính xác. OpenCV 50/150 và ngưỡng mặc định scikit-image không được diễn giải là cùng thang đo; nhận xét gồm cả khác biệt tiền xử lý và thư viện.

**E09 · Hai ứng dụng minh họa.** Dùng một hoặc hai ảnh thực từ manifest có vật thể rõ; ghi ID của từng nhánh và tham số cùng output. Cả hai nhánh bắt đầu từ mask Canny `uint8`:

| Nhánh | Các bước xử lý | Bằng chứng và trạng thái thất bại |
|---|---|---|
| Phân đoạn một vùng | Đóng hình thái với kernel 3×3 để nối khe nhỏ → tìm contour ngoài → lọc contour quá nhỏ/chạm biên ảnh → chọn vùng kín phù hợp → tô mask | Hiện ảnh gốc, cạnh, mask sau đóng, contour chọn, vùng tô và overlay. Nếu không có contour phù hợp, trả trạng thái không tìm thấy và hiển thị kết quả trung gian, không tạo mask giả. Ngưỡng diện tích tối thiểu được chọn trước khi chạy theo kích thước ảnh thực và ghi trong notebook. |
| Nhận dạng hình dạng cơ bản | Tìm contour → tính chu vi → xấp xỉ đa giác với `epsilon = 0.02 × chu vi` → dùng số đỉnh và độ tròn khi cần để gán nhãn hình học cơ bản | Hiện contour, các đỉnh, nhãn và lý do gán nhãn. Nếu contour không đủ rõ, trả `không xác định` thay vì ép vào một loại hình. |

Nếu một ảnh thật có đường bao hở hoặc hình dạng không rõ, notebook ghi nhận thất bại trên ảnh đó rồi dùng ảnh thật khác phù hợp từ manifest; hai nhánh được phép dùng hai ID khác nhau. Chỉ nghiệm thu E09 khi có ít nhất một vùng tô và một nhãn hình học quan sát được trên ảnh thật, với bước trung gian đủ để kiểm. Nếu chưa có ảnh thật đáp ứng, E09 là `BLOCKED`; ảnh hình học tự tạo chỉ là minh họa bổ sung. Không trình bày hai nhánh như hệ thống phân đoạn hoặc nhận dạng tổng quát.

---

<a id="notebook"></a>

## 7. Notebook và trực quan

**Một notebook duy nhất:** `src/lab/lab_3/notebook/lab3_canny_edge_detector.ipynb`. Cell đầu là Markdown theo quy tắc repo: tiêu đề, Created, Last Updated, Author, Objective và `References & Consumed Artifacts` với link tương đối hoạt động đến JSON config/module thực sự import và dữ liệu dùng. Cell thiết lập tìm `ROOT`, thêm `ROOT/src/lab` vào import path đúng một lần, in phiên bản interpreter/thư viện, đọc cấu hình qua `settings.py`, rồi gọi `images.py` để đọc manifest và kiểm ảnh/nhãn ROI cần dùng. Mọi ảnh được chọn theo `image_id` trong JSON, không phụ thuộc thứ tự liệt kê file.

| Thứ tự notebook | Nội dung | Bằng chứng cần hiện |
|---:|---|---|
| 1 | Header, mục tiêu, cách chạy và dữ liệu | Nguồn dữ liệu, `experiments.json`, đường dẫn được tìm tự động, bảng ID/kích thước/nhóm của các ảnh và ROI được chọn. |
| 2 | Lý thuyết Canny | Năm bước, sigma/ngưỡng kép, ưu/nhược điểm, ứng dụng, nguyên lý khác Sobel/Laplacian; hình minh họa có nguồn hoặc được tạo rõ ràng. |
| 3–11 | E01 → E09 theo đúng thứ tự mã | Mỗi mã hiện tham số từ JSON, câu hỏi, code, hình/bảng và nhận xét ngay sau kết quả. E07 dùng cặp sạch/nhiễu E04 và nhãn ROI; E08 tái sử dụng ảnh/gray E01; E09 có hai kết quả ảnh thật. |
| 12 | Tổng hợp và giới hạn | Bảng tham số/ảnh/timing/metric ROI; phân biệt mật độ cạnh với precision/recall/F1; nêu giới hạn nhãn thủ công và ca thất bại nếu có. |
| 13 | Bốn câu hỏi mở rộng và kết luận | Đánh giá chất lượng biên, cải thiện hiệu suất, Canny trên ảnh màu, áp dụng cho video; câu trả lời gắn với kết quả hoặc nguồn kỹ thuật, không báo demo chưa chạy là đã chạy. |

**Nhịp của mỗi E01–E09:** (1) Markdown nêu câu hỏi, `image_id`, biến giữ cố định và biến thay; (2) code gọi module với tham số hiển thị rõ; (3) output hình/bảng nằm sát code; (4) Markdown nhận xét dựa trên hình/số liệu vừa chạy, nêu cả giới hạn. Nội dung nhận xét được điền sau khi chạy dữ liệu thật, không viết sẵn kết luận theo kỳ vọng. Một code cell có thể hiển thị nhiều hình/bảng liên quan; không ép số cell cố định.

| Mã/nhóm | Bố cục hình chủ đạo |
|---|---|
| E01 | RGB, gray và hai mask cùng kích thước trình bày; bảng dtype/dải/tham số. |
| E02–E03 | Lưới riêng cho từng thư viện, ba cột theo sigma hoặc ngưỡng; bảng mật độ cạnh. |
| E04 | Ảnh sạch, ảnh nhiễu và ba mask; ROI phóng to với cùng tọa độ. |
| E05 | Ảnh và histogram gray trước/sau giảm tương phản, các mask; ảnh thực tương phản thấp ở phần riêng. |
| E06 | Toàn ảnh nhiều chi tiết và ROI cố định ở ba sigma. |
| E07 | Ảnh sạch/nhiễu theo hàng, Canny/Sobel/Laplacian theo cột; legend phân biệt mask, gradient Sobel và đáp ứng Laplacian; mask nhãn/ROI, bảng timing và precision/recall/F1. |
| E08 | Hai mask Canny và overlay vùng khác biệt mô tả; bảng tiền xử lý và kiểu dữ liệu. |
| E09 | Hai nhánh ứng dụng, mỗi nhánh có ảnh thật, cạnh, xử lý trung gian và đầu ra thành công; ca thất bại nếu có được trình bày riêng. |

**Quy tắc hiển thị.** Hình đặt cạnh dùng cùng tỷ lệ và vùng quan sát; title ghi `image_id`, thư viện/thao tác, sigma/ngưỡng và ROI khi có. E04/E06 dùng đúng một ROI cho mỗi phép so sánh; E05 ghi rõ trục histogram và nguồn của từng ảnh; E07 ghi đơn vị timing ms/ảnh và metric theo `roi_id`, có mask nhãn cùng dung sai. Gray/gradient dùng thang màu cùng legend thích hợp; mask nhị phân ghi rõ 0/1 hoặc 0/255. E09 hiện đủ ảnh thật, cạnh, bước trung gian và hai kết quả đạt; trạng thái không tìm thấy/không xác định chỉ đi kèm ca thất bại. Bảng HTML chỉ dùng cho metadata, tham số, môi trường và tổng kết khi dễ đọc hơn Markdown; tiêu đề cột và đơn vị phải rõ. Màu navy là điểm nhấn; HTML có thể theo biến theme khi trình xem hỗ trợ CSS, kèm màu dự phòng đủ tương phản. Figure Matplotlib xuất PNG dùng nền sáng trung tính và chữ/navy đậm cố định vì PNG không tự đổi theo theme. Tiêu đề, nhãn, số và ký hiệu vẫn truyền đạt được ý nghĩa khi không phân biệt màu. CSS nếu dùng chỉ thuộc output Lab 3, không phụ thuộc vào output của lần chạy trước.

**Chạy và xuất.** Từ kernel mới, notebook chạy tuần tự đến cuối sau khi môi trường và ảnh đã sẵn sàng. `src/visualize.py` tạo figure/bảng; notebook chỉ gọi `src/artifacts.py` khi cần lưu hình, metrics và metadata vào `output/<run_id>/`. Tệp xuất đọc lại được, tên phản ánh mã E01–E09; notebook không cần tệp xuất sẵn để chạy. Không tạo kết luận từ output cache hoặc dùng output cũ thay cho kết quả của lần chạy hiện tại.

---

<a id="data"></a>

## 8. Dữ liệu, nguồn và tính toàn vẹn

**Tập ảnh nguồn.** Dự kiến khởi đầu với 5–8 ảnh thực được sưu tầm hợp lệ hoặc tự chụp, đặt dưới `.data/lab/lab3/images/`. Đây là mốc chuẩn bị, không phải điều kiện nghiệm thu; bổ sung ảnh nếu một tình huống hoặc ứng dụng còn thiếu ví dụ phù hợp. Bốn nhóm sau là tiêu chí lựa chọn, không có quota theo nhóm. Một ảnh có thể phục vụ nhiều thí nghiệm nhưng chỉ có một nhóm chính trong manifest.

| Nhóm chính | Tiêu chí chọn | Vai trò dự kiến |
|---|---|---|
| Đường bao rõ | Vật thể tách khỏi nền, hình dạng có thể nhận ra | E01 và ví dụ phân đoạn/nhận dạng ở E09. |
| Cạnh thẳng | Cảnh đường phố, kiến trúc hoặc tài liệu có đường thẳng quan sát được | Có thể làm ảnh chính cho E01–E03 và E08. |
| Nhiều chi tiết | Lá cây, hàng rào hoặc bề mặt có cấu trúc nhỏ | E06; nhận xét cạnh dư/mất chi tiết. |
| Tương phản thấp | Chủ thể gần màu nền, cảnh mờ hoặc ánh sáng khó | E05; nhận xét cạnh yếu. |

**Manifest và lựa chọn ảnh.** `manifest.csv` có một dòng cho mỗi ảnh nguồn với các cột `image_id`, `relative_path`, `primary_group`, `source_type`, `source_ref`, `usage_rights`, `width`, `height`, `sha256`, `selected_for`. `image_id` ổn định (`img_001`, ...); `relative_path` tính từ [`.data/lab/lab3/`](../../../../../.data/lab/lab3). `source_ref` là URL trang nguồn hoặc ghi nhận ảnh do nhóm tự chụp; `usage_rights` ghi quyền sử dụng cụ thể. `selected_for` liệt kê mã E01–E09 dự kiến, có thể cập nhật sau khi xem ảnh thực và ghi lý do. README dữ liệu giải thích nhóm, điều kiện sử dụng và cách đọc manifest. Notebook chọn ảnh theo `image_id`, không chọn theo vị trí trong danh sách file.

**Ảnh đại diện.** Chọn một ảnh chính có cạnh nhìn rõ dùng xuyên suốt E01–E03 và E08. Chọn ảnh nhiều chi tiết cho E06, ảnh tương phản thấp cho E05 và một hoặc hai ảnh thật có vật thể/đường bao phù hợp cho E09; có thể dùng lại ảnh nếu đáp ứng nhiều vai trò. E04 chọn một ảnh sạch thích hợp để quan sát nhiễu và gán nhãn 2–3 ROI nhỏ; E07 dùng đúng ảnh sạch, bản nhiễu và nhãn ROI đó, không buộc trùng ảnh chính. Ảnh dẫn xuất không tính là ảnh nguồn thực. Nếu ứng viên E09 không tạo contour đủ kín hoặc hình dạng rõ, ghi ca thất bại rồi chọn ảnh thật khác; ảnh hình học tự tạo chỉ là minh họa bổ sung.

**Nhãn biên tham chiếu.** `reference_edges/reference_manifest.csv` có một dòng cho mỗi ROI với `roi_id`, `image_id`, `x`, `y`, `width`, `height`, `mask_path`, `annotator`, `annotation_rule`, `mask_sha256`. `mask_path` nằm dưới `reference_edges/`; mask PNG một kênh chỉ có giá trị 0/255 và đúng kích thước ROI, trỏ tới ảnh nguồn E04 qua `image_id`. Người gán nhãn vẽ biên từ ảnh gốc theo quy tắc ghi trong README dữ liệu, không chép output Canny/Sobel/Laplacian. Chọn vùng có đường bao đủ rõ, ghi tọa độ và khóa nhãn/checksum **trước** khi chạy chấm điểm; mọi sửa nhãn sau đó phải ghi lý do và chạy lại cả ba pipeline. Nhãn thuộc dữ liệu tham chiếu do nhóm tạo, không sửa ảnh nguồn; chỉ chấm pixel trong ROI. Nhãn của ảnh sạch dùng lại cho bản nhiễu vì không thay đổi tọa độ vật thể. Không đưa các mask ROI vào `images/` hoặc tính chúng là ảnh nguồn.

**Audit trước khi đưa vào Git.** Kiểm tra file đọc được, định dạng JPEG/PNG, kích thước, dung lượng, mode màu, ảnh trùng theo SHA-256 và quyền sử dụng. Ảnh không rõ nguồn/quyền sử dụng chưa đưa vào bộ ảnh. Không sửa ảnh nguồn để đạt kích thước mong muốn; nếu cần chuẩn hóa kích thước cho một phép đo, làm trên bản trong bộ nhớ và ghi kích thước phân tích. Cùng một thí nghiệm giữ cùng kích thước cho mọi cấu hình.

**Tính toàn vẹn.** Mọi file trong `images/` phải có đúng một dòng manifest và mỗi dòng phải trỏ tới file tồn tại. Mỗi mask trong `reference_edges/` có đúng một dòng danh mục, ROI nằm trong kích thước ảnh nguồn, kích thước mask khớp tọa độ và SHA-256 khớp. Đối chiếu checksum ảnh/nhãn/config trước và sau lần chạy nghiệm thu; số lượng, đường dẫn và checksum không đổi. Bản dẫn xuất và kết quả nằm dưới `src/lab/lab_3/output/<run_id>/` hoặc được tạo lại trong bộ nhớ, không ghi vào `images/` hay `reference_edges/`. Precision/recall/F1 chỉ báo trên ROI có nhãn, kèm dung sai và giới hạn gán nhãn thủ công.

---

<a id="tests"></a>

## 9. Kiểm thử và nghiệm thu

| Lớp | File kiểm tra và trường hợp chính | Điều kiện đạt |
|---|---|---|
| Dữ liệu | `__tests__/test_data_contract.py`: ID/đường dẫn không trùng; một dòng manifest cho mỗi ảnh/nhãn và ngược lại; ảnh/ROI/mask đọc được, cùng kích thước tọa độ và SHA-256 khớp; trường nguồn/quyền sử dụng/annotator không rỗng | Không thiếu/thừa file trong `images/` hoặc `reference_edges/`; test không thay thế rà quyền sử dụng và chất lượng nhãn bằng mắt. |
| Hàm xử lý | Test JSON config, images, variants, edges, analysis, applications và artifacts theo cây §3. Dùng ảnh nhỏ tự tạo có cạnh, vùng kín và vùng trống; đầu vào lỗi; cùng/khác seed; tệp xuất trong thư mục tạm | Shape/dtype/dải đúng, kết quả có cạnh/vùng hợp lý, cùng seed lặp lại được, không đột biến input; ghép biên một-một không đếm trùng, precision/recall/F1 đúng trên mask nhỏ; PNG/CSV/JSON đọc lại được. |
| Notebook contract | `notebook/__tests__/test_notebook_contract.py`: nbformat hợp lệ; cell đầu có header/references và link tồn tại; E01–E09 đúng thứ tự; đủ bốn câu hỏi mở rộng | Notebook đủ cấu trúc; không dựa vào output cache hoặc ghi kết luận dự kiến như kết quả đã chạy. |
| Smoke và nghiệm thu thật | `__tests__/test_lab3_smoke.py` chạy notebook bằng kernel sạch với ảnh/nhãn thật, kiểm tệp xuất đọc lại được; người thực hiện xem hình/bảng/nhận xét; so checksum ảnh/nhãn/config trước/sau | Không lỗi cell; metric E07 có ROI/dung sai rõ, E09 có hai kết quả thành công trên ảnh thật, bốn câu hỏi đủ, nguồn không đổi, hình và bảng đọc được trên nền sáng/tối. |

**Ca kiểm tra có giá trị.** `settings.py` từ chối JSON sai khóa, giá trị và đường dẫn thoát kho; notebook dùng đúng dãy từ JSON. `images.py` từ chối manifest có ID/đường dẫn trùng hoặc đường dẫn thoát kho, báo lỗi rõ khi thiếu/hỏng ảnh và mask ROI sai kích thước/giá trị. `edges.py` từ chối sigma/ngưỡng sai và trả mask/gradient đúng loại trên ảnh tự tạo có cạnh rõ. `variants.py` cùng input + seed 42 cho cùng ảnh nhiễu, seed khác cho kết quả khác, và input không đổi. `analysis.py` đếm mật độ cạnh đúng, kiểm Otsu chỉ dựa đáp ứng toàn ảnh, ghép biên trong/ngoài 2 pixel không đếm trùng và xử lý mẫu số 0; timing dùng callable giả để kiểm ba lượt warm-up và mười lượt đo. `applications.py` nhận ra một vùng/hình học đơn giản và trả trạng thái `không tìm thấy`/`không xác định` khi thiếu contour hợp lệ. `artifacts.py` ghi/đọc lại hình/CSV/JSON trong thư mục tạm, từ chối `run_id` không an toàn. Không viết test chỉ lặp lại từng dòng implementation.

**Nghiệm thu thực tế.** Chạy test hợp đồng trước smoke. Smoke bắt đầu từ kernel mới, ảnh/nhãn ROI và JSON đã có; lưu danh sách đường dẫn/SHA-256 trước khi chạy rồi đối chiếu sau chạy. Đọc lại tệp hình/bảng xuất, kiểm ID/tham số/ROI/metric khớp notebook. Rà bằng mắt lưới hình, nhãn ROI, hai kết quả E09, bảng navy sáng/tối và nhận xét. Báo `PASS`, `FAIL` hoặc `BLOCKED` theo từng lớp kèm lệnh chạy, số test, phiên bản, thời gian và lỗi cụ thể trong log. Thiếu ảnh, nhãn, hai kết quả E09 hoặc kernel thì phần tương ứng là `BLOCKED`, không gọi PASS. Tài liệu plan chưa tuyên bố đã test.

---

<a id="outputs"></a>

## 10. Output và thứ tự làm

**Bàn giao plan trước triển khai.** Hai file `.md` tại `docs/plan/plan_overview/lab/lab3/` và `docs/plan/plan_detail/lab/lab3/` là đầu ra của giai đoạn hiện tại. Sau khi hai bản được duyệt toàn bộ và kiểm link/phạm vi/tính thống nhất, commit/push trên nhánh `lab_3.v1.Vien26112026`, gửi link nhánh và hai file để nhóm xác minh. Ảnh, manifest, code, notebook, test và artifact runtime thuộc giai đoạn sau khi plan được xác minh; không báo các đầu ra đó đã tồn tại ở lần bàn giao plan.

**Mỗi lượt chạy:** `src/lab/lab_3/output/<run_id>/`, trong đó `run_id` mặc định là thời điểm UTC dạng `YYYYMMDDTHHMMSSZ` và có thể truyền tường minh cho test. Kiểm tra `run_id` chỉ gồm chữ, số, gạch dưới hoặc gạch ngang để không thể thoát khỏi thư mục output. Một `run_id` được tạo duy nhất ở đầu notebook và truyền vào hàm xuất, không lấy thời gian lại trong từng thí nghiệm.

```text
output/<run_id>/
├── run_metadata.json       # run_id, checksum ảnh/nhãn/config, tham số, seed, phiên bản, artifact
├── metrics.csv             # experiment_id, image_id, roi_id, method, tham số, timing/metric phù hợp
└── figures/
    ├── e01_baseline.png
    ├── e02_sigma.png
    └── ... e09_applications.png
```

`metrics.csv` ghi riêng các hàng E07 theo `roi_id`, điều kiện sạch/nhiễu, phương pháp, dung sai, TP/FP/FN và precision/recall/F1; để trống cột không áp dụng, ví dụ edge density cho đáp ứng liên tục của Sobel/Laplacian, không điền 0 gây hiểu sai. `run_metadata.json` ghi đường dẫn và SHA-256 của ảnh nguồn, nhãn ROI, manifest và JSON config để đối chiếu. Chỉ hàm xuất được gọi tường minh mới tạo file; ảnh/nhãn trong `.data/lab/lab3/` không đổi. Test có thể dùng thư mục tạm thay output mặc định và đọc lại mọi tệp đã xuất.

**Lệnh dự kiến từ gốc repo, chỉ chạy ở giai đoạn triển khai sau khi hai plan được duyệt và nhóm xác minh:**

```bash
python3.11 -m venv src/lab/lab_3/.venv
src/lab/lab_3/.venv/bin/python -m pip install numpy opencv-python scikit-image Pillow matplotlib ipykernel pytest nbformat nbclient
src/lab/lab_3/.venv/bin/python -m ipykernel install --prefix src/lab/lab_3/.venv --name cv-lab3 --display-name "Python 3.11 (CV Lab 3)"
```

Sau khi cài, ghi phiên bản direct dependencies vào `src/lab/lab_3/requirements.txt`, xác nhận import bằng `.venv/bin/python` và chạy một cell kiểm tra kernelspec. Sau đó mới chạy test/smoke cuối:

```bash
PYTHONPATH=src/lab JUPYTER_PATH=src/lab/lab_3/.venv/share/jupyter src/lab/lab_3/.venv/bin/python -m pytest -q --import-mode=importlib src/lab/lab_3/config/__tests__ src/lab/lab_3/src/__tests__ src/lab/lab_3/notebook/__tests__ src/lab/lab_3/__tests__
```

Các lần cài tiếp theo dùng `src/lab/lab_3/.venv/bin/python -m pip install -r src/lab/lab_3/requirements.txt`. VS Code chọn interpreter `src/lab/lab_3/.venv/bin/python`; smoke bằng nbclient dùng kernelspec `cv-lab3` tìm trong prefix `.venv`. Nếu thiếu dependency hoặc kernel sai interpreter, báo `BLOCKED` cùng lý do. Các lệnh trên là thiết kế, chưa được chạy hoặc xác nhận PASS.

1. **Giai đoạn hiện tại:** rà overview và detail, kiểm tra link/thuật ngữ/phạm vi, trình người dùng duyệt toàn bộ hai plan; sau đó commit/push và gửi link để nhóm xác minh. Hai plan là đầu ra của lần bàn giao này.
2. **Sau khi nhóm xác minh plan:** chọn ảnh thật đủ cho từng tình huống và hai kết quả E09 (dự kiến bắt đầu 5–8 ảnh) cùng manifest; gán nhãn 2–3 ROI E04 và khóa checksum; kiểm quyền sử dụng, trùng lặp và nguồn. Ghi đường dẫn/ID/tham số đã chọn vào `config/experiments.json`; tạo `.venv` Python 3.11, cài và ghi phiên bản dependency, chọn kernel.
3. Tạo `settings.py`, `images.py` và `variants.py`; chạy test JSON config, manifest ảnh/ROI, I/O và tính tái lập. Tiếp theo tạo `edges.py`, `analysis.py` (gồm metric ROI), `applications.py`, `visualize.py`, `artifacts.py` và test tương ứng.
4. Viết notebook theo §7 với E01→E09, bốn câu hỏi mở rộng và phần nhận xét điền sau khi chạy ảnh thật.
5. Chạy test hợp đồng rồi smoke bằng kernel sạch; kiểm output, metric ROI, hai kết quả E09, hình/bảng sáng/tối, SHA-256 ảnh/nhãn/config, lỗi và giới hạn. Cập nhật README và log Lab 3 tại [`docs/save_log_agents/lab/lab3/`](../../../../save_log_agents/lab/lab3), báo cáo nghiệm thu thực tế.

**Các quyết định còn phụ thuộc ảnh/môi trường thật:** danh sách nguồn và `image_id` chính/E09 sau khi sưu tầm; tọa độ và chất lượng 2–3 ROI gán nhãn; ngưỡng diện tích contour E09 theo ảnh chọn; phiên bản package và kernel được xác nhận sau khi setup. Nếu phải đổi hợp đồng hoặc mốc thí nghiệm trong plan, ghi lý do và cập nhật plan/JSON trước khi chạy. Không bắt đầu chuẩn bị dữ liệu/môi trường hoặc viết code/notebook trước khi hai plan được duyệt toàn bộ và nhóm xác minh.
