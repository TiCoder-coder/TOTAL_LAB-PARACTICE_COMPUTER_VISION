# Lab 3 · Kế hoạch tổng quan Canny Edge Detector

- **Motivation/Background**: Bài thực hành Canny cần một kế hoạch thống nhất để đối chiếu yêu cầu trên slide với dữ liệu, thí nghiệm và bằng chứng dự kiến.
- **Purpose**: Chốt phạm vi, thứ tự thực hiện và điều kiện nghiệm thu Lab 3 ở mức tổng quan.
- **Overview Pipeline**: Đọc đề bài → thiết kế E01–E09 → rà từng mục và nhận phê duyệt overview → bàn giao cùng plan detail để nhóm xác minh.
- **Detailed Plan**: §01 phạm vi; §02 mạch học; §03 thành phần; §04 dữ liệu; §05 môi trường; §06 lý thuyết; §07 thực nghiệm; §08 trực quan; §09 notebook; §10 đầu ra; §11 nghiệm thu; §12 quyết định còn xác minh.
- **References**: Slide Canny Edge Detector do người dùng cung cấp; [quy tắc Markdown](../../../../../.agents/rules/MD_CONVENTION.md); [OpenCV Canny](https://docs.opencv.org/4.x/da/d22/tutorial_py_canny.html); [scikit-image Canny](https://scikit-image.org/docs/stable/api/skimage.feature.html); [plan detail](../../../plan_detail/lab/lab3/plan_detail_lab3.md).
- **Created**: 2026-12-26T01:59:58+07:00
- **Last Updated**: 2026-12-26T13:28:23+07:00

---

[STATUS: ACTIVE] · Plan Overview V0.7 · 26/12/2026

**Phê duyệt:** Người dùng đã duyệt nội dung overview.

**Mục tiêu.** Xây dựng một notebook thực hành Canny có thể chạy lại, giải thích nguyên lý bằng thí nghiệm E01–E09, hình/bảng và nhận xét từ kết quả thực tế. Đầu ra triển khai gồm ảnh nguồn có manifest, module xử lý, test, notebook và artifact theo lượt chạy. Overview chốt phạm vi, thứ tự và điều kiện nghiệm thu; hợp đồng hàm và tham số đầy đủ nằm trong plan detail.

**Căn cứ.** Slide “Bài thực hành chương 2 (phần 2) — Canny Edge Detector” do người dùng cung cấp, gồm lý thuyết, bốn bài tập thực hành và bốn câu hỏi mở rộng. Cách trình bày của Lab 3 đi theo nhịp **câu hỏi → code → hình/bảng → nhận xét**, với nội dung và thứ tự bám sát bài Canny.

**Trạng thái thực tế.** Overview V0.7 cập nhật ba quyết định bổ sung đã được người dùng đồng ý. [Plan detail V0.3](../../../plan_detail/lab/lab3/plan_detail_lab3.md) gồm 10 mục, vẫn chờ duyệt toàn bộ trước khi bàn giao hai plan. Khung [`src/lab/lab_3/`](../../../../../src/lab/lab_3) mới có README và `.gitkeep`; chưa có ảnh, nhãn tham chiếu, code, notebook hoặc kết quả Lab 3.

[01. Phạm vi](#scope) · [02. Mạch học](#learning) · [03. Cấu trúc](#structure) · [04. Dữ liệu](#data) · [05. Môi trường](#setup) · [06. Lý thuyết](#theory) · [07. Thực nghiệm](#experiments) · [08. Trực quan](#visuals) · [09. Notebook](#notebook) · [10. Đầu ra](#outputs) · [11. Nghiệm thu](#verify) · [12. Quyết định mở](#open)

---

<a id="scope"></a>

## 01. Phạm vi theo 5W1H

| Câu hỏi | Quyết định ở mức overview |
|---|---|
| **What · Làm gì?** | Giải thích năm bước Canny; thực hiện bằng OpenCV và scikit-image; khảo sát sigma/ngưỡng và ba điều kiện ảnh; so sánh Sobel/Laplacian; minh họa phân đoạn vùng và nhận dạng hình dạng; trả lời bốn câu hỏi mở rộng. |
| **Why · Vì sao?** | Hiểu lý do một biên được giữ hoặc loại, tác động của nhiễu và sự khác biệt giữa các phương pháp. |
| **Who · Cho ai?** | Sinh viên có thể thay ảnh/tham số và giải thích; người chấm có thể chạy lại và đối chiếu từng kết luận với hình/bảng. |
| **Where · Ở đâu?** | Ảnh và manifest tại [`.data/lab/lab3/`](../../../../../.data/lab/lab3); module, test và notebook tại [`src/lab/lab_3/`](../../../../../src/lab/lab_3); kết quả tại `src/lab/lab_3/output/<run_id>/`. |
| **When · Theo thứ tự nào?** | Duyệt hai plan → bàn giao để nhóm xác minh → chuẩn bị ảnh/môi trường → viết module và test → notebook E01→E09 → smoke và kiểm toàn vẹn → bàn giao kết quả. |
| **How · Bằng cách nào?** | Notebook điều phối thí nghiệm và nhận xét; module xử lý giữ các phép lặp lại, không có I/O khi import; mỗi kết luận đặt cạnh hình/bảng hỗ trợ nó. |

### 1.1. Bắt buộc theo slide và phần đề xuất thêm

| Nhóm | Nội dung | Phân loại |
|---|---|---|
| Lý thuyết | Năm bước Canny; vai trò sigma và ngưỡng; so sánh Sobel/Laplacian; ưu, nhược điểm và ứng dụng | Bắt buộc |
| Thực hành cơ sở | OpenCV `cv2.Canny` và `skimage.feature.canny`; đổi sigma/ngưỡng; so với cấu hình mặc định của scikit-image và mốc tham chiếu được chọn tường minh cho OpenCV | Bắt buộc |
| Điều kiện ảnh | Ảnh nhiễu, tương phản thấp và nhiều chi tiết; đánh giá, rút kết luận | Bắt buộc |
| Kết hợp kỹ thuật | Minh họa phân đoạn vùng và nhận dạng hình dạng theo đề. Plan chọn đóng hình thái 3×3 cùng contour cho ví dụ phân đoạn, và contour/xấp xỉ đa giác cho hình dạng. | Hai đầu ra bắt buộc; kỹ thuật cụ thể do plan chọn |
| Câu hỏi mở rộng | Trả lời cách đánh giá biên, tăng hiệu suất, ảnh màu, video trong Markdown | Bắt buộc trả lời; không bắt buộc demo video |
| So sánh độ chính xác | Nhãn biên thủ công cho 2–3 ROI nhỏ từ ảnh thật, cố định trước khi chấm; precision/recall/F1 với dung sai vị trí được công bố | Bắt buộc cho phạm vi ROI đã gán nhãn; không suy rộng ra toàn bộ ảnh |
| Bổ sung chuyên sâu | Tự viết NMS/hysteresis; thử thêm phép hình thái ngoài ví dụ E09; demo video thật | Tùy chọn, không thay thế các đầu ra bắt buộc |

Slide không ấn định số ảnh. Chọn ảnh theo khả năng minh họa đầy đủ các tình huống và hai ứng dụng; dự kiến khởi đầu với 5–8 ảnh thực, bổ sung nếu một tình huống chưa có ảnh phù hợp. Số ảnh không là điều kiện nghiệm thu. Các phép nâng cao ngoài slide không là điều kiện bắt buộc; hai ví dụ ứng dụng E09 vẫn thuộc phạm vi bắt buộc.

### 1.2. Đối chiếu từng yêu cầu của đề bài

| Ý trên slide | Vị trí thực hiện | Bằng chứng tối thiểu |
|---|---|---|
| I.1a · Các bước Canny | Phần lý thuyết | Giải thích đủ năm bước; hình minh họa tự tạo không được gọi là output nội bộ của OpenCV. |
| I.1b · So với Sobel/Laplacian | Lý thuyết và E07 | Khác biệt nguyên lý; mask Canny đặt cạnh gradient Sobel và đáp ứng Laplacian. |
| I.2a · Sigma | Lý thuyết và E02 | Lưới sigma, tham số và nhận xét chi tiết/nhiễu. |
| I.2b · Hai ngưỡng | Lý thuyết và E03 | Các cặp ngưỡng, mask và nhận xét cạnh yếu/đứt. |
| I.3a · Độ chính xác, tốc độ, nhiễu | E07 và tổng kết | Đối chiếu Canny/Sobel/Laplacian trên đúng cặp sạch/nhiễu; timing và precision/recall/F1 trên 2–3 ROI có nhãn biên thủ công, công bố dung sai và giới hạn của nhãn. |
| I.3b–c · Lĩnh vực, ứng dụng | Lý thuyết và E09 | Ví dụ cụ thể; không khẳng định lĩnh vực phổ biến nhất khi thiếu nguồn định lượng. |
| II.1 · Hai thư viện | E01 và E08 | Kết quả OpenCV và scikit-image, ghi kiểu ảnh và tham số riêng. |
| II.2 · Đổi tham số, so mốc | E01–E03 | So với mốc đã chọn; không gọi 50/150 là mặc định OpenCV. |
| II.3 · Ba loại ảnh | E04–E06 | Ảnh nhiễu, tương phản thấp, nhiều chi tiết cùng kết quả và kết luận. |
| II.4 · Kết hợp kỹ thuật | E09 | Có một vùng được tô và một hình dạng được gán nhãn trên ảnh thật; hai nhánh có thể dùng hai ảnh khác nhau. Ca thất bại được ghi riêng, không thay thế hai kết quả đạt. |
| III.1 · Đánh giá chất lượng biên | Câu hỏi mở rộng 1 | Cách đánh giá có hoặc không có nhãn chuẩn. |
| III.2 · Cải thiện hiệu suất | Câu hỏi mở rộng 2 | Cách cải thiện và điều kiện áp dụng; không báo tốc độ chưa đo. |
| III.3 · Ảnh màu | Câu hỏi mở rộng 3 | Cách xử lý kênh màu và lựa chọn chuyển gray. |
| III.4 · Video | Câu hỏi mở rộng 4 | Quy trình theo khung hình và lưu ý tính ổn định theo thời gian. |

### 1.3. Đầu ra theo giai đoạn

| Giai đoạn | Đầu ra và trạng thái |
|---|---|
| Hiện tại | Overview V0.7 đã cập nhật theo quyết định của người dùng; detail V0.3 chờ duyệt toàn bộ. Chưa có ảnh, nhãn hay code Lab 3. |
| Bàn giao kế hoạch | Hai file `.md` đã duyệt trên nhánh Lab 3, gửi link để nhóm xác minh trước triển khai. |
| Triển khai sau khi nhóm xác minh plan | Ảnh nguồn và manifest, môi trường, module/test, notebook E01–E09. |
| Nghiệm thu sau khi chạy | `output/<run_id>/`, đối chiếu checksum ảnh nguồn, log và báo cáo kết quả thực tế. |

---

<a id="learning"></a>

## 02. Mạch học và quan hệ giữa các thí nghiệm

```mermaid
flowchart TB
    A["Ảnh + manifest + môi trường"] --> B["Năm bước Canny"]
    B --> C["E01–E03 · mốc, sigma, ngưỡng"]
    C --> D["E04–E06 · nhiễu, tương phản, chi tiết"]
    D --> E["E07–E09 · so sánh, hai thư viện, ứng dụng"]
    E --> F["Bằng chứng, bốn câu hỏi, kết luận"]
```

Notebook đi đúng thứ tự E01→E09. Một ảnh chính được dùng xuyên suốt E01–E03 và E08; E07 dùng ảnh sạch và bản nhiễu có kiểm soát của E04. Mỗi phép thử giữ các biến không nghiên cứu cố định, dùng ảnh phù hợp với câu hỏi thí nghiệm thay vì chạy mọi tổ hợp trên toàn bộ kho ảnh.

| Chặng | Ảnh hoặc kết quả dùng lại | Vì sao đặt ở đây |
|---|---|---|
| E01–E03 | Một ảnh chính và cùng bản gray | Thiết lập mốc rồi thay riêng sigma hoặc ngưỡng. |
| E04–E06 | Ảnh theo từng điều kiện; E04 tạo bản nhiễu có kiểm soát | Quan sát tác động của ảnh đầu vào. |
| E07 | Đúng cặp ảnh sạch/nhiễu E04 | So Canny, Sobel và Laplacian trên cùng dữ liệu. |
| E08 | Ảnh chính và gray E01 | So hai thư viện mà không đổi ảnh; E08 xuất hiện sau E07 để giữ thứ tự mã. |
| E09 | Một hoặc hai ảnh thật có đường bao phù hợp | Minh họa thành công cả hai ứng dụng từ bản đồ biên. |

---

<a id="structure"></a>

## 03. Thành phần và luồng xử lý

[`src/lab/lab_3/`](../../../../../src/lab/lab_3) có khung `config/`, `src/`, `notebook/` và `__tests__/`. Plan detail đã chia trách nhiệm để notebook tập trung vào nội dung thực hành:

| Thành phần dự kiến | Việc chịu trách nhiệm | Ranh giới |
|---|---|---|
| `config/experiments.json` | Nguồn duy nhất cho đường dẫn tương đối, mốc tham số và dãy khảo sát E01–E09 | Notebook hiển thị giá trị đã đọc; không nhân đôi dãy tham số ở code. |
| `config/settings.py` | Đọc, kiểm tra JSON và giải quyết đường dẫn từ gốc repo | Không hardcode ngưỡng hay tự đọc ảnh khi import. |
| `src/images.py` | Đọc manifest, tra `image_id` ra ảnh trong `images/`; đọc RGB và tạo gray chung | Kiểm ID/đường dẫn hợp lệ; ảnh nguồn chỉ đọc. |
| `src/variants.py` | Tạo bản nhiễu/giảm tương phản có seed | Dẫn xuất tách khỏi nguồn, cùng seed cho cùng kết quả. |
| `src/edges.py` | Canny hai thư viện, Sobel và Laplacian | Trả mask, gradient Sobel hoặc đáp ứng Laplacian với dtype/dải được nói rõ. |
| `src/analysis.py` | Mật độ cạnh, thành phần liên thông, timing và metric biên theo ROI | Ngưỡng hóa Sobel/Laplacian theo quy tắc đã chốt, ghép biên một-một trong dung sai; không gọi mật độ cạnh là accuracy. |
| `src/applications.py` | Ví dụ tô vùng kín và gán nhãn hình dạng | Trả trạng thái rõ khi không có contour phù hợp. |
| `src/visualize.py` | Tạo hình và bảng trong bộ nhớ | Không ghi file hoặc tạo output lúc import. |
| `src/artifacts.py` | Ghi PNG, `metrics.csv`, `run_metadata.json` theo `run_id` | Chỉ ghi khi notebook yêu cầu; không ghi vào ảnh nguồn. |
| `notebook/` | Điều phối E01–E09, lý thuyết, hình/bảng và nhận xét | Chạy từ kernel mới, không phụ thuộc output cũ. |
| `__tests__/` | Test JSON, manifest ảnh/nhãn, metric ROI, hợp đồng hàm, tệp xuất và smoke | Nêu đúng PASS/FAIL/BLOCKED theo kết quả. |

Luồng tổng thể là **JSON → `settings.py` → manifest/ảnh/nhãn ROI → `images.py` tra ID/đọc RGB và gray → `variants.py` nếu cần → `edges.py` → `analysis.py`/`applications.py` → `visualize.py` → notebook nhận xét**. Khi cần lưu, notebook gọi `artifacts.py` với hình, số liệu, metadata và `run_id`. Chỉ đọc cấu hình/dữ liệu khi được gọi và chỉ ghi khi có lệnh tường minh; không module nào tự chạy thí nghiệm khi import. Hợp đồng hàm và cây file đầy đủ nằm ở §3–4 của plan detail.

---

<a id="data"></a>

## 04. Dữ liệu và cách chọn ví dụ

Kho dữ liệu nằm ở [`.data/lab/lab3/`](../../../../../.data/lab/lab3): `images/` dự kiến bắt đầu với 5–8 ảnh thực được chọn theo tình huống, không đặt chỉ tiêu số lượng cứng; `manifest.csv` nối mỗi `image_id` với đường dẫn, nhóm chính, nguồn, quyền sử dụng, kích thước, SHA-256 và `selected_for` (mã thí nghiệm dùng ảnh); README giải thích cách chọn. Sau khi chọn ảnh E04, tạo 2–3 ROI nhỏ có nhãn biên thủ công, lưu mask và danh mục tham chiếu riêng dưới `reference_edges/`; khóa ROI và nhãn trước khi tính metric E07. Hiện thư mục mới có `.gitkeep`, nên chưa có ảnh hay nhãn thật để xác nhận ví dụ cuối cùng.

| Nhóm ảnh nguồn | Mục đích chính |
|---|---|
| Vật thể có đường bao rõ | Ứng viên cho ảnh chính E01 hoặc hai ứng dụng hình dạng/vùng kín ở E09. |
| Cảnh có cạnh thẳng | Ứng viên cho ảnh chính dùng ở E01–E03 và E08. |
| Cảnh nhiều chi tiết | Quan sát cạnh dư hoặc mất cấu trúc nhỏ ở E06. |
| Cảnh tương phản thấp | Quan sát cạnh yếu ở E05. |

Mỗi tình huống cần ít nhất một ảnh phù hợp để quan sát; không chia đều ảnh theo nhóm. Một ảnh chỉ có một nhóm chính nhưng có thể phục vụ nhiều thí nghiệm. E04 chọn một ảnh sạch phù hợp và tạo bản nhiễu bằng seed cố định; E07 dùng lại **đúng cặp sạch/nhiễu E04** với nhãn biên ROI của ảnh sạch vì phép thêm nhiễu không dịch chuyển hình học. E05 có thêm bản giảm tương phản có kiểm soát. E09 chọn ảnh thật để cả hai nhánh tạo được kết quả; ảnh hình học tự tạo chỉ là minh họa bổ sung. Ảnh và nhãn nguồn là đầu vào chỉ đọc; nguồn và quyền sử dụng phải được kiểm trước khi đưa vào Git. Manifest, ROI và checksum được đối chiếu trước/sau lần chạy nghiệm thu.

---

<a id="setup"></a>

## 05. Môi trường và khả năng chạy lại

Giai đoạn triển khai tạo `src/lab/lab_3/.venv` riêng bằng Python 3.11, cài NumPy, OpenCV, scikit-image, Pillow, Matplotlib, ipykernel, pytest, nbformat và nbclient; phiên bản chạy đạt được ghi trong `requirements.txt`. Kernel `cv-lab3` nằm trong prefix `.venv`. Chưa tạo môi trường hoặc chạy thử Lab 3.

`config/experiments.json` là nguồn tham số duy nhất cho các mốc, dãy khảo sát, quy tắc chấm biên và đường dẫn tương đối. Notebook đọc qua `settings.py`, in bảng cấu hình trước khi chạy từng nhóm thí nghiệm. Chưa có JSON này ở giai đoạn plan.

| Kiểm tra setup | Bằng chứng đạt |
|---|---|
| Interpreter | `sys.executable` trỏ vào `src/lab/lab_3/.venv/bin/python`; phiên bản là Python 3.11.x. |
| Thư viện | Import được OpenCV, scikit-image và các dependency notebook bằng chính interpreter đó; ghi phiên bản thực tế vào `requirements.txt` trước lần test/smoke cuối. |
| Kernel | VS Code chọn interpreter `.venv`; kernelspec `cv-lab3` nằm trong prefix `.venv` và chạy được cell kiểm tra môi trường trước smoke toàn notebook. |

Notebook tìm `ROOT`, thêm `ROOT/src/lab` vào đường dẫn import một lần, in `sys.executable` và phiên bản thư viện. Test và smoke dùng cùng interpreter/kernel đã ghi trong plan detail. Nếu thiếu thư viện hoặc chọn nhầm kernel, ghi `BLOCKED` cùng lý do; chưa xem setup là đạt.

---

<a id="theory"></a>

## 06. Lý thuyết Canny cần giải thích

| Bước | Ý cần giải thích trong notebook | Liên hệ bằng chứng |
|---|---|---|
| Gaussian | Làm trơn để giảm nhiễu; sigma lớn hơn có thể làm mất cấu trúc nhỏ. | E02, E04, E06 |
| Gradient | Độ lớn và hướng thay đổi độ sáng tạo ứng viên biên. | E01, E07 |
| Non-maximum suppression | Giữ cực đại cục bộ theo hướng gradient để làm mảnh ứng viên biên. | E01, E07 |
| Ngưỡng kép | Phân loại biên mạnh, yếu và phần bị loại; hai ngưỡng chi phối cạnh yếu/đứt. | E03, E05 |
| Hysteresis | Giữ biên yếu nối với biên mạnh, loại phần yếu cô lập. | E01, E03 |

**Ưu điểm và giới hạn.** Trình bày khả năng cho biên mảnh/liên thông khi cấu hình phù hợp, tác động của làm trơn lên nhiễu và chi tiết, độ nhạy với sigma/ngưỡng, ảnh tương phản thấp hoặc nhiều texture. Mỗi nhận xét thực nghiệm phải chỉ tới ảnh/bảng; không khẳng định Canny luôn tốt hơn ở mọi tình huống.

**So sánh nguyên lý.** Sobel cung cấp độ lớn gradient bậc nhất, Laplacian cung cấp đáp ứng đạo hàm bậc hai, còn Canny thêm làm mảnh, ngưỡng kép và theo dõi liên thông để tạo mask biên. E07 đặt các loại đầu ra cạnh nhau, đo thời gian ba pipeline và so chất lượng biên trên những ROI có nhãn thủ công; số đo chỉ có giá trị trong phạm vi các ROI đó.

**Ứng dụng và minh họa.** Nêu ví dụ biên làn đường trong giao thông, mép tài liệu khi quét ảnh, đường bao chi tiết trong kiểm tra công nghiệp; E09 minh họa hai cách dùng bản đồ biên. Không tuyên bố lĩnh vực nào phổ biến nhất nếu thiếu nguồn định lượng. `cv2.Canny` không công khai toàn bộ ảnh trung gian; sơ đồ tự tạo phải ghi rõ là minh họa, không gắn nhãn output nội bộ của OpenCV.

---

<a id="experiments"></a>

## 07. Ma trận thực nghiệm và bằng chứng

| Mã | Cần quan sát | Giữ cố định / thay đổi | Bằng chứng cần thấy |
|---|---|---|---|
| E01 | Mốc Canny | Một ảnh/gray chung; OpenCV blur sigma 1.0, ngưỡng 50/150; scikit-image sigma 1.0, hai ngưỡng `None`. | RGB, gray, hai mask và bảng dtype/tham số. |
| E02 | Tác động sigma | Cùng ảnh/ngưỡng của E01 trong từng thư viện; đổi sigma 0.5/1/2. | Lưới, mật độ cạnh; cột OpenCV sigma 1 phải khớp E01. |
| E03 | Tác động ngưỡng | Cùng ảnh/sigma 1.0; đổi ba cặp ngưỡng mỗi thư viện theo detail §5. | Lưới và nhận xét cạnh yếu/đứt. |
| E04 | Nhiễu | Cùng ảnh sạch; thêm nhiễu Gaussian seed 42, std 20 trên gray 0–255; sau đó đổi riêng sigma. | Ảnh, mask, ROI cố định và mật độ cạnh. |
| E05 | Tương phản thấp | Một ảnh thực và một cặp giảm tương phản hệ số 0.5; thử ngưỡng thấp hơn trên bản dẫn xuất. | Histogram gray, mask và nhận xét cạnh yếu. |
| E06 | Nhiều chi tiết | Cùng ảnh nhiều cấu trúc nhỏ/ngưỡng 50/150; đổi sigma 0.5/1/2. | Toàn ảnh, ROI và chi tiết còn/mất. |
| E07 | Ba thuật toán | Đúng cặp sạch/nhiễu E04; cùng kích thước và sigma 1.0; warm-up 3 lần, đo 10 lần; chấm trên cùng 2–3 ROI đã gán nhãn. | Mask Canny so với gradient Sobel và đáp ứng Laplacian; bảng median ms/ảnh và precision/recall/F1 có dung sai. |
| E08 | Hai thư viện Canny | Dùng lại ảnh/gray E01, giữ cấu hình riêng của từng thư viện. | Hai mask, bảng tiền xử lý, dtype/dải, tham số và mật độ cạnh. |
| E09 | Hai ứng dụng | Một hoặc hai ảnh thật phù hợp; đóng hình thái 3×3 + contour để tô vùng; contour + xấp xỉ đa giác `0.02 × chu vi` để gán nhãn hình. | Ít nhất một vùng tô và một nhãn hình trên ảnh thật, kèm bước trung gian; ghi riêng ca thất bại nếu có. |

E01–E09 đi theo thứ tự trong notebook. OpenCV dùng sigma qua Gaussian blur bên ngoài `cv2.Canny` với kernel lẻ theo sigma; scikit-image nhận sigma trực tiếp. Các ngưỡng của hai thư viện không cùng thang đo và không được gọi là cấu hình tương đương. ROI, ảnh chính và danh sách ảnh cụ thể được ghi khi audit dữ liệu; không thay ảnh hoặc ROI giữa các lượt của cùng phép so sánh.

**Đánh giá.** Tỷ lệ pixel biên, thành phần liên thông và thời gian là thống kê mô tả. Chỉ tại 2–3 ROI có nhãn thủ công, E07 chuyển đáp ứng Sobel/Laplacian thành mask theo quy tắc cố định, so từng pipeline với cùng nhãn bằng precision/recall/F1 và dung sai 2 pixel. Công bố nguồn nhãn, quy tắc ngưỡng hóa và giới hạn của nhãn thủ công; không suy rộng thứ hạng sang ảnh chưa gán nhãn. Các ảnh khác được nhận xét về biên liên tục/đứt, cạnh dư và chi tiết mất/giữ.

---

<a id="visuals"></a>

## 08. Hình và bảng trình bày

| Nhóm | Cách bố trí để đối chiếu được | Nhãn và giới hạn cần thấy |
|---|---|---|
| E01–E03, E08 | Ảnh gốc/gray/mask hoặc lưới mask theo từng thư viện; cùng kích thước và vùng nhìn trong một phép so sánh. | `image_id`, thư viện, sigma, ngưỡng và thang giá trị mask; không gọi hai bộ ngưỡng khác thang là tương đương. |
| E04–E06 | Ảnh gốc và bản dẫn xuất đặt cạnh; E04/E06 có ROI cố định cùng tọa độ, E05 có histogram gray ghi rõ ảnh nào là ảnh thực và ảnh nào được biến đổi. | Mức nhiễu/tương phản, sigma/ngưỡng, trục histogram và ROI; chỉ so số đo trên ảnh có cùng kích thước phân tích. |
| E07 | Hai hàng ảnh sạch/nhiễu cùng vùng nhìn; các cột Canny, Sobel, Laplacian; ROI và nhãn tham chiếu hiển thị riêng. | Mask Canny nhị phân, gradient Sobel và đáp ứng Laplacian có legend/thang riêng; bảng timing ms/ảnh và precision/recall/F1 theo ROI, ghi rõ dung sai. |
| E09 | Mỗi ứng dụng hiện ảnh nguồn → mask cạnh → bước trung gian → vùng/nhãn cuối. | ID, tham số contour, ít nhất một kết quả thành công trên ảnh thật cho từng nhánh; ca thất bại có trạng thái riêng. |

Bảng HTML dùng cho metadata, tham số, môi trường và tổng kết khi giúp đọc nhanh hơn Markdown; tiêu đề cột, đơn vị và ý nghĩa của số phải rõ. Nhận xét đặt ngay sau hình/bảng của từng thí nghiệm, dựa trên kết quả chạy thật. Màu navy là điểm nhấn; thông tin vẫn hiểu được qua chữ, số, nhãn và ký hiệu khi không phân biệt màu. HTML có thể đổi màu theo theme của trình xem **khi trình xem hỗ trợ CSS**, với màu dự phòng đủ tương phản. Hình Matplotlib đã render thành PNG không tự đổi theo theme; dùng nền sáng trung tính và chữ/navy đậm để đọc được trên cả giao diện sáng và tối.

---

<a id="notebook"></a>

## 09. Kịch bản notebook theo đề Lab 3

Một notebook tại `src/lab/lab_3/notebook/lab3_canny_edge_detector.ipynb` trình bày nội dung theo thứ tự dưới đây:

| Thứ tự | Phần | Nội dung và kết quả mong đợi |
|---:|---|---|
| 1 | Header, môi trường, dữ liệu | Mục tiêu, references tương đối, `sys.executable`/phiên bản, bảng ảnh theo manifest và cách chạy lại. |
| 2 | Lý thuyết Canny | Năm bước, tham số, ưu/nhược điểm, ứng dụng và nguyên lý so với Sobel/Laplacian. |
| 3 | E01–E03 | Một ảnh chính và gray chung; hai thư viện, mốc tham chiếu, lưới sigma/ngưỡng và nhận xét sát từng kết quả. |
| 4 | E04–E06 | Nhiễu, tương phản thấp, nhiều chi tiết; ảnh gốc/dẫn xuất, ROI hoặc histogram phù hợp. Giữ cặp sạch/nhiễu E04 để dùng lại ở E07. |
| 5 | E07–E09 | E07 dùng đúng cặp E04 và nhãn biên ROI để so Canny/Sobel/Laplacian; E08 dùng lại ảnh và gray E01; E09 trình bày hai kết quả ứng dụng trên ảnh thật. |
| 6 | Tổng hợp kết quả và giới hạn | Bảng ảnh/tham số/timing/metric trên ROI; chỉ rõ điều quan sát được và giới hạn suy rộng của nhãn thủ công. |
| 7 | Bốn câu hỏi mở rộng và kết luận | Lần lượt trả lời đánh giá chất lượng biên, cải thiện hiệu suất, Canny trên ảnh màu và áp dụng cho video. Liên hệ kết quả đã chạy hoặc nguồn kỹ thuật; ghi rõ trường hợp chỉ giải thích phương pháp, chưa chạy demo. |

Đây là các **nhóm nội dung**, chưa phải số cell bắt buộc. Mỗi E01–E09 theo nhịp **câu hỏi → `image_id` và biến giữ cố định/biến thay → code với tham số → hình/bảng → nhận xét và giới hạn từ kết quả chạy thật**. Nhận xét nằm ngay sau bằng chứng tương ứng, không điền trước theo dự kiến. Notebook chạy tuần tự từ kernel mới, không lấy kết luận từ output đã lưu.

---

<a id="outputs"></a>

## 10. Đầu ra và tính toàn vẹn

| Mốc bàn giao | Thành phần và cách kiểm |
|---|---|
| Kế hoạch trước triển khai | Hai file Markdown: [`docs/plan/plan_overview/lab/lab3/plan_overview_lab3.md`](plan_overview_lab3.md) và [`docs/plan/plan_detail/lab/lab3/plan_detail_lab3.md`](../../../plan_detail/lab/lab3/plan_detail_lab3.md). Kiểm nội dung với slide, link tương đối, tên thư mục và tính thống nhất; sau khi duyệt bản cuối, commit/push trên nhánh `lab_3.v1.Vien26112026`, gửi link nhánh và hai plan để nhóm xác minh trước khi viết code. Ghi rõ ảnh và kết quả chạy chưa có ở mốc này. |
| Dữ liệu sau khi nhóm xác minh plan | Ảnh thực, `.data/lab/lab3/manifest.csv`, 2–3 mask biên ROI cùng `reference_manifest.csv` và README dữ liệu; kiểm nguồn/quyền sử dụng, kích thước và SHA-256. Ảnh và nhãn đủ điều kiện có thể đưa vào Git; không đưa `.venv/` hoặc output vào Git. |
| Kết quả sau triển khai | Notebook, module `.py`, test và `src/lab/lab_3/output/<run_id>/` với `run_metadata.json`, `metrics.csv`, `figures/` được tạo từ lần chạy thật. Kèm metric E07 theo ROI, hai kết quả E09 trên ảnh thật, log test và đối chiếu checksum nguồn trước/sau. |

Mỗi lượt chạy tạo một `run_id` duy nhất, có thể đặt tường minh trong test. Tệp xuất phải đọc lại được; ảnh nguồn không bị ghi đè. [`.gitignore`](../../../../../.gitignore) bỏ qua `.venv/` và `output/`, còn ảnh nguồn có nguồn/quyền sử dụng rõ được quản lý trong Git.

---

<a id="verify"></a>

## 11. Nghiệm thu và thứ tự thực hiện

| Giai đoạn | Điều kiện chuyển bước |
|---|---|
| Duyệt và bàn giao hai plan | Phạm vi khớp slide, overview/detail thống nhất và được duyệt toàn bộ; chỉ sau đó commit/push hai plan lên nhánh Lab 3, gửi link để nhóm xác minh. Chưa gọi các thí nghiệm là đã hoàn thành. |
| Nhóm xác minh plan | Chốt các điểm cần sửa trong hai plan trước khi bắt đầu ảnh, môi trường, code hoặc notebook. |
| Audit ảnh và môi trường | Ảnh có nguồn/quyền sử dụng, manifest/checksum; ROI và nhãn tham chiếu đã khóa; `.venv` Python 3.11 và kernel được xác minh. |
| Module, test và notebook | Test dữ liệu/hàm đạt; notebook trình bày E01→E09, bốn câu hỏi, metric E07 theo ROI và hai kết quả E09 từ ảnh thật. |
| Smoke và nghiệm thu | Kernel sạch chạy hết; ảnh/nhãn nguồn không đổi; tệp xuất đọc lại được; kiểm hình/bảng trên theme sáng/tối và ghi giới hạn trung thực. |

Kiểm thử sau triển khai gồm hợp đồng dữ liệu, đầu vào/đầu ra của module, cấu trúc notebook và smoke chạy thật. Báo `PASS`, `FAIL` hoặc `BLOCKED` cho từng lớp; thiếu ảnh hay kernel không được báo là đã đạt. Giai đoạn hiện tại chỉ soạn và kiểm hai plan, chưa chạy test Lab 3.

---

<a id="open"></a>

## 12. Quyết định trong kế hoạch và việc còn xác minh

| Đã chốt trong overview; detail chờ duyệt toàn bộ | Còn xác nhận bằng dữ liệu/chạy thật |
|---|---|
| Bàn giao hai plan để nhóm xác minh trước khi triển khai; sau đó module và luồng xử lý, một notebook E01→E09, test bốn lớp, output theo `run_id`. | Danh sách ảnh thực đủ cho các tình huống, nguồn/quyền sử dụng, ảnh chính và ROI sau khi kiểm ảnh. |
| Mốc OpenCV 50/150, sigma 1.0; sigma/ngưỡng khảo sát riêng từng thư viện; ảnh nhiễu seed 42 và giảm tương phản 0.5. | Phiên bản dependency/kernel chạy đạt trong `.venv`; ngưỡng diện tích contour E09 theo ảnh chọn. |
| E09 phải có vùng tô và nhãn hình trên ảnh thật; E07 chấm nhãn ROI thủ công bằng dung sai đã định. | Kết quả quan sát, timing, metric ROI, hình/bảng và giới hạn sau khi chạy notebook thật. |

**Tài liệu:** slide Canny Edge Detector người dùng cung cấp; [OpenCV Canny](https://docs.opencv.org/4.x/da/d22/tutorial_py_canny.html); [scikit-image feature.canny](https://scikit-image.org/docs/stable/api/skimage.feature.html); [plan detail V0.3](../../../plan_detail/lab/lab3/plan_detail_lab3.md). Plan detail cần được duyệt toàn bộ trước khi bàn giao hai plan để nhóm xác minh.
