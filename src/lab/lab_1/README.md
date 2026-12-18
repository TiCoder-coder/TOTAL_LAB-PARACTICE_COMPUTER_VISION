<h1 align="center">🧪 LAB 1 · Basic Image Processing with OpenCV &amp; Pillow</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Computer%20Vision-Lab%201-16324F?style=for-the-badge" alt="Lab 1" />
  <img src="https://img.shields.io/badge/Python-3.10.11-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/OpenCV-5.1.0-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
  <img src="https://img.shields.io/badge/Pillow-12.3.0-8A2BE2?style=for-the-badge" alt="Pillow" />
  <img src="https://img.shields.io/badge/NumPy-2.2.6-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/Matplotlib-3.10.9-11557C?style=for-the-badge" alt="Matplotlib" />
  <img src="https://img.shields.io/badge/Jupyter-Kernel%20cv--lab1-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" />
  <img src="https://img.shields.io/badge/pytest-78%20passed-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest" />
</p>

<p align="center"><strong>Đọc ảnh · Xuất đa định dạng · Chuyển màu · Crop · Resize · Vẽ hình &amp; ghi chữ</strong></p>

<hr />

<h2>📋 Project overview</h2>

<p><strong>Lab 1</strong> là bài thực hành nền tảng của môn Computer Vision: làm quen với cách một ảnh số được biểu diễn dưới dạng mảng pixel và cách thao tác trên ảnh bằng hai thư viện phổ biến nhất trong Python là <code>OpenCV</code> và <code>Pillow</code>.</p>

<p>Toàn bộ bài làm xoay quanh <strong>một ảnh PNG duy nhất</strong> tại <code>.data/lab/lab1/computer_vision_image.png</code> (739 × 415, 8-bit RGB). Từ ảnh gốc, ta thực hiện tuần tự các thao tác cơ bản rồi lưu lại kết quả ở nhiều định dạng để kiểm chứng bằng cách <strong>đọc lại từ ổ đĩa</strong>.</p>

<p>Kết quả bàn giao là một notebook chạy lại được từ đầu trên macOS: <code>src/lab/lab_1/notebook/notebook_lab1.ipynb</code>.</p>

<hr />

<h2>🎯 Problem statement</h2>

<p>Ảnh số là một mảng số. Nhưng cùng một ảnh có thể được biểu diễn theo nhiều cách khác nhau, và mỗi cách đều có cái bẫy riêng:</p>

<ul>
  <li>🔀 <strong>Thứ tự kênh màu.</strong> OpenCV đọc theo <strong>BGR</strong>, còn Matplotlib hiển thị theo <strong>RGB</strong>. Nếu không đổi kênh, ảnh sẽ bị đảo đỏ và xanh lam.</li>
  <li>🧭 <strong>Hướng ảnh.</strong> Ảnh có thể mang thông tin EXIF xoay. Nếu xoay hai lần, ảnh sẽ sai chiều.</li>
  <li>🫥 <strong>Alpha.</strong> Kênh trong suốt khi bị bỏ đi mà không ghép nền sẽ biến thành nền đen.</li>
  <li>🗜️ <strong>Nén.</strong> Cùng một ảnh khi lưu JPEG/WebP sẽ mất dữ liệu; cần đo sai số thay vì tin vào cảm giác.</li>
  <li>📐 <strong>Hình học.</strong> Cắt sai thứ tự <code>[y, x]</code> hay resize sai thứ tự <code>(W, H)</code> sẽ cho ảnh méo hoặc rỗng.</li>
  <li>✏️ <strong>Vẽ.</strong> Hình phải nằm trong biên ảnh, hình tròn không bị méo theo tỷ lệ khung, chữ phải đọc được.</li>
</ul>

<p><strong>Mục tiêu:</strong> thực hiện đúng tất cả các thao tác trên, hiển thị bằng chứng trực quan ngay trong notebook và kiểm tra bằng số đo thực nghiệm chứ không phải kết quả viết tay.</p>

<hr />

<h2>✨ Main features</h2>

<table>
  <thead>
    <tr><th>#</th><th>Chức năng</th><th>Mô tả</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>🖼️ Đọc &amp; hiển thị ảnh</td><td>Đọc song song bằng Pillow và OpenCV, chuẩn hóa hướng/alpha/độ sâu về RGB <code>uint8 (H, W, 3)</code>.</td></tr>
    <tr><td>2</td><td>💾 Xuất đa định dạng</td><td>Dò mọi codec thật sự ghi được, xuất ảnh, <strong>đọc lại</strong>, so khớp pixel hoặc tính MAE, ghi trạng thái PASS/SKIP/FAIL/UNVERIFIED.</td></tr>
    <tr><td>3</td><td>🎨 Chuyển không gian màu</td><td>RGB → Grayscale, HSV, CIELAB; chuyển ngược về RGB và đo sai khác lượng tử hóa.</td></tr>
    <tr><td>4</td><td>✂️ Crop</td><td>ROI tự chọn theo tọa độ/tỷ phần, khung đúng tỷ lệ <code>p:q</code> bất kỳ, mức giữ lại, điểm neo, và quét <em>toàn bộ</em> tỷ lệ nguyên tố khả thi.</td></tr>
    <tr><td>5</td><td>📏 Resize</td><td>Theo hệ số, ép thẳng (stretch), chèn viền (fit), phủ kín (cover), cắt đúng tỷ lệ rồi resize.</td></tr>
    <tr><td>6</td><td>🖍️ Vẽ &amp; văn bản</td><td>Đường thẳng, hình tròn, hình chữ nhật, dòng chữ <code>LAB 1 - COMPUTER VISION</code>, tự co giãn theo khung, có viền tăng tương phản.</td></tr>
    <tr><td>7</td><td>📊 Bảng HTML</td><td>Mọi kết quả hiển thị bằng bảng HTML có CSS riêng (chỉ trong <code>.lab1-table</code>), bốn trạng thái có màu + nhãn chữ.</td></tr>
    <tr><td>8</td><td>✅ Kiểm thử</td><td>78 test pytest: unit, integration, cấu trúc notebook và chạy notebook thật bằng kernel sạch.</td></tr>
  </tbody>
</table>

<hr />

<h2>🏗️ System architecture</h2>

<p>Luồng dữ liệu: notebook chỉ <em>điều phối</em>, các phép xử lý nặng nằm trong module. Các lệnh cốt lõi của bài học (<code>Image.open</code>, <code>cv2.imread</code>, <code>cv2.cvtColor</code>, lát cắt NumPy, <code>cv2.resize</code>) vẫn hiện trực tiếp trong notebook để người đọc thấy rõ.</p>

<pre><code>config ─ Đường dẫn &amp; tham số
   │
   ▼
Notebook ─ Đọc PNG ──► pixels ─ RGB chuẩn
   │                        │
   │                        ├──► Notebook · Gray / HSV / Lab
   │                        ├──► geometry ─ Crop &amp; Resize
   │                        └──► export ── Lượt xuất 1
   │                                 ▲
   │                                 │
   │            drawing ◄── geometry ┘
   │               │
   │               └──► export ── Lượt xuất 2
   │
   ├──► figures ── Lưới ảnh có nhãn
   └──► html_visualize ── Bảng đối chiếu</code></pre>

<p><strong>Trách nhiệm từng nhóm:</strong></p>
<ul>
  <li><code>config/</code> — một nơi duy nhất cho đường dẫn và tham số.</li>
  <li><code>src/processing/</code> — chuẩn hóa pixel, hình học, vẽ.</li>
  <li><code>src/export.py</code> — dò codec, xuất, xác minh đọc lại.</li>
  <li><code>src/figures.py</code> + <code>src/html_visualize/</code> — trình bày.</li>
  <li><code>notebook/</code> — kịch bản P00–P08.</li>
</ul>

<hr />

<h2>📁 Folder structure</h2>

<pre><code>src/lab/lab_1/
├── README.md                          📖 Tài liệu này
├── __init__.py                        📦 Đánh dấu package lab_1
├── __tests__/
│   ├── .gitkeep
│   ├── README.md
│   └── test_lab1_flow.py               🔗 Integration test xuyên suốt
├── config/
│   ├── __init__.py
│   ├── paths.py                       🧭 ROOT / LAB_DIR / INPUT_FILE / NOTEBOOK_FILE / OUTPUT_ROOT
│   ├── settings.py                    ⚙️ Mọi tham số dùng chung
│   ├── README.md
│   └── __tests__/
│       ├── .gitkeep
│       ├── README.md
│       └── test_config.py             ✅ 12 test
├── notebook/
│   ├── notebook_lab1.ipynb            📓 Notebook chính thức (28 cells, đã lưu outputs)
│   ├── README.md
│   └── __tests__/
│       ├── .gitkeep
│       ├── test_notebook.py           ✅ 8 test cấu trúc
│       └── test_run_notebook.py       ✅ 1 test chạy kernel sạch
└── src/
    ├── __init__.py
    ├── export.py                      💾 Dò codec · xuất · đọc lại · trạng thái
    ├── figures.py                     🖼️ Lưới Matplotlib có nhãn
    ├── README.md
    ├── html_visualize/
    │   ├── __init__.py
    │   ├── tables.py                  📊 Dựng bảng HTML + escape + trạng thái
    │   └── theme.css                  🎨 CSS giới hạn trong .lab1-table
    ├── processing/
    │   ├── __init__.py
    │   ├── pixels.py                  🔬 Chuẩn hóa RGB · MAE
    │   ├── geometry.py                📐 ROI · ratio box · quét tỷ lệ · resize
    │   └── drawing.py                 🖍️ Vẽ hình · chữ · kiểm tra biên
    └── __tests__/
        ├── .gitkeep
        ├── README.md
        ├── test_pixels.py             ✅ 12 test
        ├── test_geometry.py           ✅ 18 test
        ├── test_drawing.py            ✅ 5 test
        ├── test_export.py             ✅ 10 test
        └── test_visuals.py            ✅ 9 test</code></pre>

<hr />

<h2>⚙️ Installation / Run / Test</h2>

<h3>1 · Cài đặt môi trường</h3>

<pre><code class="language-bash">ROOT='/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&amp;PRACTICE_COMPUTER_VISION'
cd "$ROOT"
source venv/bin/activate
python3 -m pip install opencv-python Pillow numpy matplotlib jupyterlab ipykernel pytest nbformat nbclient
python3 -m ipykernel install --user --name cv-lab1 --display-name "Python 3 (CV Lab 1)"</code></pre>

<blockquote>⚠️ Dấu <code>&amp;</code> trong tên thư mục có ý nghĩa đặc biệt với shell — luôn đặt đường dẫn trong dấu nháy.</blockquote>

<h3>2 · Chạy notebook</h3>

<pre><code class="language-bash">cd "$ROOT"
jupyter lab
# mở src/lab/lab_1/notebook/notebook_lab1.ipynb
# chọn kernel: Python 3 (CV Lab 1)
# Kernel ▸ Restart Kernel and Run All Cells</code></pre>

<p>Hoặc chạy headless bằng nbclient:</p>
<pre><code class="language-python">import nbformat
from nbclient import NotebookClient
node = nbformat.read("src/lab/lab_1/notebook/notebook_lab1.ipynb", as_version=4)
NotebookClient(node, kernel_name="cv-lab1", timeout=600).execute()</code></pre>

<h3>3 · Chạy test</h3>

<pre><code class="language-bash">cd "$ROOT/src/lab"
python3 -m pytest -q --import-mode=importlib lab_1/config/__tests__ lab_1/src/__tests__ lab_1/notebook/__tests__ lab_1/__tests__</code></pre>

<p>Kết quả thực tế: <strong>78 passed</strong>.</p>

<h3>4 · Đầu ra</h3>
<p>Mỗi lượt chạy tạo một thư mục mới: <code>output/&lt;YYYYmmdd_HHMMSS_microseconds&gt;/</code> ngay trong <code>src/lab/lab_1</code>. Không ghi đè lượt trước, không ghi vào <code>.data</code> hay các thư mục mã nguồn con.</p>

<hr />

<h2>🔁 Example in-out</h2>

<table>
  <thead>
    <tr><th>Bước</th><th>Input</th><th>Output thực tế</th></tr>
  </thead>
  <tbody>
    <tr><td>Đọc ảnh</td><td><code>computer_vision_image.png</code></td><td>PNG · RGB · 739 × 415 · uint8 · 3 kênh · không alpha</td></tr>
    <tr><td>Xuất lượt 1</td><td>RGB chuẩn hóa</td><td>27 PASS · 4 SKIP · 5 UNVERIFIED · 0 FAIL</td></tr>
    <tr><td>Grayscale</td><td>RGB</td><td>(415, 739) · 0–255</td></tr>
    <tr><td>HSV</td><td>RGB</td><td>(415, 739, 3) · H 0–179, S/V 0–255</td></tr>
    <tr><td>CIELAB</td><td>RGB</td><td>(415, 739, 3) · L 0–255, a/b quanh 128</td></tr>
    <tr><td>ROI 10–70% × 20–80%</td><td>RGB</td><td>NumPy khớp Pillow từng pixel</td></tr>
    <tr><td>Khung 16:9</td><td>739 × 415</td><td>box <code>(1, 0, 737, 414)</code> → 736 × 414</td></tr>
    <tr><td>Canvas</td><td>ROI 16:9</td><td>640 × 360 đúng tỷ lệ</td></tr>
    <tr><td>Vẽ</td><td>Canvas 640 × 360</td><td>+ đường đỏ · tròn xanh lá · chữ nhật xanh lam · chữ trắng</td></tr>
    <tr><td>Xuất lượt 2</td><td><code>annotated</code></td><td>26 PASS · 5 SKIP · 5 UNVERIFIED · 0 FAIL · <code>annotated.png</code> đọc lại khớp tuyệt đối</td></tr>
  </tbody>
</table>

<hr />

<h2>📈 Results</h2>

<ul>
  <li>✅ <strong>78/78 test đạt</strong> (12 config · 12 pixels · 18 geometry · 5 drawing · 10 export · 9 visuals · 8 notebook · 1 clean-kernel run · 2 flow).</li>
  <li>✅ Notebook <strong>18/18 code cells</strong> thực thi, <strong>0 lỗi</strong>, 11 output ảnh, 13 output bảng HTML.</li>
  <li>✅ Hai lượt xuất ảnh: <strong>0 FAIL</strong>. PNG và WebP lossless khớp từng pixel (MAE = 0); JPEG/WebP lossy có MAE dưới ngưỡng 12.</li>
  <li>✅ Định dạng ghi &amp; đọc lại được: PNG, JPG/JPEG/JPE, WebP, BMP/DIB, TIFF, GIF, PBM/PGM/PPM/PNM/PFM/XBM, JP2/J2K, AVIF, TGA, PCX, QOI, SGI, DDS, RAS/SR, HDR…</li>
  <li>✅ Ảnh nguồn <strong>không đổi</strong>: SHA-256 <code>42de8a34…28eab</code> trước và sau.</li>
  <li>✅ Quét toàn bộ tỷ lệ <code>p:q</code> nguyên tố khả thi — mọi khung đều có kích thước đúng và <code>w·q = h·p</code>.</li>
</ul>

<hr />

<h2>🚧 Limitation</h2>

<ul>
  <li>Môi trường thực tế dùng <code>venv/</code> thay cho <code>.venv-lab1</code> như plan gợi ý (đã tái sử dụng môi trường sẵn có).</li>
  <li>Một số codec thiếu bộ ghi trong môi trường: <code>.heic</code>, <code>.heif</code>, <code>.jxl</code>, <code>.exr</code> → trạng thái <strong>SKIP</strong> kèm lý do.</li>
  <li>Một số codec ghi được nhưng không đọc lại được bằng Pillow (<code>.pam</code>, <code>.hdr</code>, <code>.pic</code>) hoặc buộc đổi kích thước/icon (<code>.ico</code>, <code>.icns</code>) → <strong>UNVERIFIED</strong>, ghi rõ lý do thay vì đánh dấu đạt.</li>
  <li>Định dạng 1-bit (PBM/XBM) và grayscale (PGM) mất thông tin màu — được so sánh với đúng bản dữ liệu đã chuẩn bị cho bộ ghi đó.</li>
  <li>MAE của JPEG/WebP phụ thuộc nội dung ảnh: vùng có chi tiết mạnh hoặc mép chữ sẽ sai khác lớn hơn vùng mượt.</li>
</ul>

<hr />

<h2>🚀 Feature improvements</h2>

<ul>
  <li>🧪 Thêm test so sánh trực quan (SSIM, PSNR) bên cạnh MAE cho ảnh nén mất dữ liệu.</li>
  <li>⚡ Duyệt tỷ lệ song song hoặc lưu cache để tăng tốc ảnh lớn, giữ bộ nhớ không tăng.</li>
  <li>🔤 Hỗ trợ phông Unicode đầy đủ để ghi tiêu đề tiếng Việt có dấu bằng Pillow.</li>
  <li>🧭 Phân biệt EXIF orientation theo hướng phản chiếu (mã 5, 7) bằng ảnh thử chuyên biệt.</li>
  <li>📦 Thêm tùy chọn xuất PDF/EXR khi môi trường có bộ ghi tương ứng.</li>
  <li>📊 Bảng HTML có thể sắp xếp/filter (chỉ khi cần, không thêm JavaScript từ mạng).</li>
</ul>

<hr />

<p align="center"><em>Computer Vision · Lab 1 · 2026</em></p>
