<h1 align="center">🏗️ Architecture · Lab 1</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Computer%20Vision-Lab%201-16324F?style=for-the-badge" alt="Lab 1" />
  <img src="https://img.shields.io/badge/type-as--built-2EA44F?style=for-the-badge" alt="as-built" />
  <img src="https://img.shields.io/badge/Python-3.10.11-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/OpenCV-5.1.0-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
  <img src="https://img.shields.io/badge/Pillow-12.3.0-8A2BE2?style=for-the-badge" alt="Pillow" />
  <img src="https://img.shields.io/badge/NumPy-2.2.6-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/tests-78%20passed-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest" />
</p>

<p align="center"><strong>Mô tả kiến trúc thực tế đang tồn tại của Lab 1 · Basic Image Processing</strong></p>

<hr />

<h2>📌 Bối cảnh &amp; mục đích</h2>

<p><strong>Bối cảnh.</strong> Lab 1 là lab đầu tiên được triển khai trong workstream Computer Vision, nên kiến trúc của nó trở thành khuôn mẫu cho Lab 2–4. Cần một bản ghi kiến trúc as-built tách khỏi plan thiết kế, để người đọc sau tra cứu độc lập mà không phải đọc lại toàn bộ plan.</p>

<p><strong>Mục đích.</strong> Mô tả chính xác những gì đang có trong source: ranh giới package, trách nhiệm từng module, luồng dữ liệu, quy ước dữ liệu, và cách kiểm thử chứng minh kiến trúc.</p>

<p><strong>Phạm vi.</strong> Chỉ <code>src/lab/lab_1</code>. Không mô tả các lab khác, coursework hay hạ tầng repo.</p>

<hr />

<h2>1. Nguyên tắc kiến trúc</h2>

<table>
  <thead><tr><th>#</th><th>Nguyên tắc</th><th>Biểu hiện trong Lab 1</th></tr></thead>
  <tbody>
    <tr><td>1</td><td><strong>Một trách nhiệm cho mỗi tệp</strong></td><td>Mỗi module chỉ làm một việc: chuẩn hóa pixel, hình học, vẽ, xuất, ghép hình, dựng bảng.</td></tr>
    <tr><td>2</td><td><strong>Một canonical implementation</strong></td><td>Chỉ có một hàm <code>normalize</code>, một <code>export_variants</code>, một <code>ratio_box</code>… không có bản trùng.</td></tr>
    <tr><td>3</td><td><strong>Notebook điều phối, module xử lý</strong></td><td>Phép toán cốt lõi của bài học hiện trực tiếp trong notebook; logic nhiều nhánh gom vào module.</td></tr>
    <tr><td>4</td><td><strong>Import không có side effect</strong></td><td>Import module không mở ảnh, không tạo thư mục, không hiển thị.</td></tr>
    <tr><td>5</td><td><strong>Bảo toàn đầu vào</strong></td><td>Mọi hàm nhận mảng không sửa mảng nguồn; hàm vẽ tạo bản sao.</td></tr>
    <tr><td>6</td><td><strong>Ba vùng tách biệt</strong></td><td>Dữ liệu gốc chỉ đọc · mã nguồn · kết quả sinh ra.</td></tr>
  </tbody>
</table>

<hr />

<h2>2. Ranh giới package</h2>

<pre><code>src/lab/lab_1/
├── __init__.py
├── config/              ├─ Cấu hình &amp; hằng số dùng chung
│   ├── paths.py
│   └── settings.py
├── src/                 ├─ Logic xử lý ảnh
│   ├── export.py
│   ├── figures.py
│   ├── processing/      │   ├─ pixels · geometry · drawing
│   └─ html_visualize/   │   └─ tables.py · theme.css
├── notebook/            ├─ Kịch bản trình diễn
│   └── notebook_lab1.ipynb
└── __tests__/           ├─ Kiểm thử theo tầng
    ├─ config/__tests__/
    ├─ src/__tests__/
    └─ notebook/__tests__/</code></pre>

<p><strong>Hướng phụ thuộc (một chiều, không vòng):</strong></p>
<pre><code>config  ◄──  src/processing  ◄──  src/export
                     ▲
                     │
                  figures · html_visualize
                     ▲
                     │
                notebook  ──►  chỉ điều phối, không bị import từ module nào</code></pre>

<ul>
  <li><code>config</code> không import bất kỳ module nào khác của Lab 1.</li>
  <li><code>src/processing</code> chỉ import <code>config</code> khi cần hằng số; <code>export.py</code> dùng <code>processing.pixels</code> để tính MAE.</li>
  <li><code>notebook</code> import tất cả nhưng không có module nào import ngược lại notebook.</li>
</ul>

<hr />

<h2>3. Trách nhiệm từng module</h2>

<table>
  <thead><tr><th>Module</th><th>API công khai</th><th>Trách nhiệm</th><th>Không làm gì</th></tr></thead>
  <tbody>
    <tr><td><code>config/paths.py</code></td><td><code>ROOT</code>, <code>LAB_DIR</code>, <code>INPUT_FILE</code>, <code>NOTEBOOK_FILE</code>, <code>OUTPUT_ROOT</code></td><td>Tính đường dẫn từ vị trí tệp; cho phép override output qua môi trường.</td><td>Không kiểm tra tồn tại, không tạo thư mục.</td></tr>
    <tr><td><code>config/settings.py</code></td><td>các hằng số cấu hình</td><td>Tập trung mọi tham số học thuật: tỷ lệ, kích thước, chất lượng nén, style vẽ.</td><td>Không chứa kết quả thực nghiệm.</td></tr>
    <tr><td><code>processing/pixels.py</code></td><td><code>normalize</code>, <code>mae</code>, <code>center_pixel</code></td><td>Chuẩn hóa xám/BGR/BGRA, hướng EXIF một lần, 8/16 bit, ghép nền alpha → RGB uint8.</td><td>Không đổi màu không cần thiết, không ghi tệp.</td></tr>
    <tr><td><code>processing/geometry.py</code></td><td><code>fraction_box</code>, <code>ratio_box</code>, <code>iter_ratios</code>, <code>scan_ratios</code>, <code>resize_scaled</code>, <code>resize_frame</code>, <code>draw_box_preview</code></td><td>Tọa độ ROI, khung đúng tỷ lệ, duyệt toàn bộ tỷ lệ bằng view, resize có điều kiện.</td><td>Không lưu toàn bộ crop; không tạo hàng triệu tệp.</td></tr>
    <tr><td><code>processing/drawing.py</code></td><td><code>annotate</code></td><td>Vẽ line, circle, rectangle, text lên bản sao; co giãn theo khung; kiểm tra biên.</td><td>Không sửa canvas gốc.</td></tr>
    <tr><td><code>export.py</code></td><td><code>discover_formats</code>, <code>export_variants</code>, <code>verify_image</code></td><td>Dò codec thật, xuất từng biến thể, đọc lại từ đĩa, chấm trạng thái.</td><td>Không tuyên bố đạt khi chưa đọc lại; lỗi một codec không dừng cả pipeline.</td></tr>
    <tr><td><code>figures.py</code></td><td><code>grid</code>, <code>save_grid</code></td><td>Ghép ảnh thành lưới Matplotlib có nhãn, kích thước thật, tỷ lệ ảnh.</td><td>Không hiển thị; notebook quyết định hiển thị.</td></tr>
    <tr><td><code>html_visualize/tables.py</code></td><td><code>render_table</code>, <code>summarize</code></td><td>Dựng bảng HTML an toàn (escape), trạng thái có lớp CSS, tiêu đề caption.</td><td>Không chứa CSS toàn trang, không tải tài nguyên mạng.</td></tr>
    <tr><td><code>html_visualize/theme.css</code></td><td>CSS tĩnh</td><td>Kiểu bảng Lab 1, mọi selector bắt đầu bằng <code>.lab1-table</code>.</td><td>Không ảnh hưởng phần còn lại của notebook.</td></tr>
  </tbody>
</table>

<hr />

<h2>4. Luồng dữ liệu</h2>

<pre><code class="language-text">INPUT_FILE (PNG)
     │
     ▼
 Image.open ──► orientation ──► cv2.imread(UNCHANGED)
     │                              │
     └──────────┬───────────────────┘
                ▼
       pixels.normalize(raw, orientation, matte)
                ▼
          rgb (H, W, 3) uint8 ── rgba (nếu có alpha)
                │
      ┌─────────┼───────────────┬─────────────────┐
      ▼         ▼               ▼                 ▼
  Gray/HSV   geometry       export           figures
  /Lab       crop/resize    (lượt 1)         + tables
                │               │
                ▼               ▼
           canvas 640×360   normalized.*
                │
                ▼
        drawing.annotate
                │
                ▼
          annotated ──► export (lượt 2) ──► annotated.*
                │
                ▼
          figures · tables · kết luận</code></pre>

<p><strong>Hai lượt xuất</strong> phục vụ hai mục đích: lượt 1 kiểm tra định dạng trên ảnh chuẩn hóa, lượt 2 kiểm tra trên thành phẩm đã cắt–resize–vẽ. Cả hai dùng chung một quy trình <code>export_variants</code>.</p>

<hr />

<h2>5. Quy ước dữ liệu</h2>

<table>
  <thead><tr><th>Tên</th><th>Kiểu / thứ tự</th><th>Điều kiện</th></tr></thead>
  <tbody>
    <tr><td><code>raw_cv</code></td><td>Mảng từ <code>IMREAD_UNCHANGED</code></td><td>Khác <code>None</code>, không rỗng; giữ nguyên để đối chiếu độ sâu.</td></tr>
    <tr><td><code>rgb</code></td><td><code>uint8 (H, W, 3)</code></td><td>Đúng thứ tự RGB; đầu vào chung của xử lý và hiển thị.</td></tr>
    <tr><td><code>rgba</code></td><td><code>(H, W, 4)</code> hoặc <code>None</code></td><td>Bản có alpha chưa ghép nền, cùng hướng với <code>rgb</code>.</td></tr>
    <tr><td><code>size</code></td><td><code>(W, H)</code></td><td>Khi gọi Pillow, resize, tính khung.</td></tr>
    <tr><td><code>box</code></td><td><code>(x0, y0, x1, y1)</code></td><td>Lấy cạnh trái/trên, loại cạnh phải/dưới; cắt bằng <code>rgb[y0:y1, x0:x1]</code>.</td></tr>
    <tr><td><code>rows</code></td><td><code>list[dict]</code></td><td>Dữ liệu dạng số/trạng thái; chỉ format khi trình bày.</td></tr>
  </tbody>
</table>

<p>Khi dữ liệu sai kiểu, sai số kênh hoặc kích thước không hợp lệ, module báo lỗi kèm thông số nhận được (<code>ValueError</code>, <code>TypeError</code>).</p>

<hr />

<h2>6. Kiến trúc trình bày</h2>

<ul>
  <li><strong>Bảng HTML</strong> qua <code>tables.render_table(title, columns, rows)</code>: cột khai báo theo thứ tự, mọi giá trị được <code>html.escape</code>, trạng thái ánh xạ sang lớp CSS cố định (PASS/SKIP/FAIL/UNVERIFIED vừa có màu vừa có nhãn chữ).</li>
  <li><strong>Lưới ảnh</strong> qua <code>figures.grid(items, ncols)</code>: mỗi ô có nhãn + kích thước thật, ẩn trục thừa, giữ tỷ lệ ảnh. Notebook gọi <code>display(fig)</code> rồi <code>plt.close(fig)</code>.</li>
  <li><strong>Lưu hình</strong> bằng <code>fig.savefig</code> trước khi đóng; ảnh pixel gốc lưu bằng Pillow để không gắn trục/lề.</li>
</ul>

<hr />

<h2>7. Ranh giới dữ liệu &amp; đầu ra</h2>

<pre><code>.data/lab/lab1/computer_vision_image.png   ← chỉ đọc, không đổi (SHA-256 verified)
src/lab/lab_1/output/&lt;run_id&gt;/              ← mỗi lượt chạy một thư mục mới
    normalized.*  annotated.*  canvas.png  gray.png  hsv_lab_channels.png …</code></pre>

<ul>
  <li>Thư mục kết quả tạo bằng <code>mkdir(exist_ok=False)</code> → không ghi đè lượt trước.</li>
  <li>Từ chối ghi nếu đường dẫn đích nằm trong <code>.data</code> hoặc các thư mục mã nguồn con (<code>config</code>, <code>src</code>, <code>notebook</code>, <code>__tests__</code>).</li>
  <li>Test đặt <code>LAB1_OUTPUT_ROOT</code> về thư mục tạm để không đụng repo.</li>
</ul>

<hr />

<h2>8. Kiến trúc kiểm thử</h2>

<table>
  <thead><tr><th>Tầng</th><th>Tệp</th><th>Test</th><th>Vai trò</th></tr></thead>
  <tbody>
    <tr><td>Unit</td><td><code>config/__tests__/test_config.py</code></td><td>12</td><td>Đường dẫn, tham số, độc lập cwd.</td></tr>
    <tr><td>Unit</td><td><code>src/__tests__/test_pixels.py</code></td><td>12</td><td>Chuẩn hóa, hướng, alpha, bit depth, MAE.</td></tr>
    <tr><td>Unit</td><td><code>src/__tests__/test_geometry.py</code></td><td>18</td><td>ROI, tỷ lệ, neo, resize.</td></tr>
    <tr><td>Unit</td><td><code>src/__tests__/test_drawing.py</code></td><td>5</td><td>Hình, màu, chữ, bảo toàn nguồn.</td></tr>
    <tr><td>Unit</td><td><code>src/__tests__/test_export.py</code></td><td>10</td><td>Codec, đọc lại, lỗi từng định dạng.</td></tr>
    <tr><td>Unit</td><td><code>src/__tests__/test_visuals.py</code></td><td>9</td><td>HTML, CSS, lưới ảnh.</td></tr>
    <tr><td>Structure</td><td><code>notebook/__tests__/test_notebook.py</code></td><td>9</td><td>Cấu trúc, cú pháp, quy ước notebook.</td></tr>
    <tr><td>Integration</td><td><code>__tests__/test_lab1_flow.py</code></td><td>2</td><td>Pipeline đầu-cuối, toàn vẹn ảnh nguồn.</td></tr>
    <tr><td>Execution</td><td><code>notebook/__tests__/test_run_notebook.py</code></td><td>1</td><td>Chạy notebook thật bằng kernel sạch.</td></tr>
  </tbody>
</table>

<p><strong>Tổng: 78 test.</strong> Lệnh:</p>
<pre><code class="language-bash">cd "$ROOT/src/lab"
python3 -m pytest -q --import-mode=importlib lab_1/config/__tests__ lab_1/src/__tests__ lab_1/notebook/__tests__ lab_1/__tests__</code></pre>

<p><strong>Phân biệt bằng chứng:</strong> tệp test được viết ≠ test đã chạy; notebook có code ≠ notebook đã thực thi. Chỉ <code>test_run_notebook.py</code> (chạy kernel thật) chứng minh notebook chạy được; bản thân nó ghi output vào thư mục tạm, không thay đổi notebook chính thức.</p>

<hr />

<h2>9. Quyết định kiến trúc</h2>

<table>
  <thead><tr><th>Quyết định</th><th>Lý do</th><th>Hệ quả</th></tr></thead>
  <tbody>
    <tr><td>Dùng <code>venv/</code> sẵn có thay vì tạo <code>.venv-lab1</code></td><td>Owner đã tạo sẵn môi trường; không tạo trùng.</td><td>Kernel <code>cv-lab1</code> trỏ đúng interpreter của <code>venv</code>.</td></tr>
    <tr><td>Tách <code>config/</code> khỏi <code>src/</code></td><td>Một nơi duy nhất cho tham số, tránh import chéo vòng.</td><td>Module xử lý có thể import hằng số mà không phụ thuộc notebook.</td></tr>
    <tr><td>Duyệt tỷ lệ bằng NumPy view</td><td>Ảnh lớn sinh hàng trăm nghìn khung; không đủ bộ nhớ nếu giữ bản sao.</td><td>Chỉ lưu ảnh đại diện; báo cáo tách số đã duyệt / đã cắt / đã lưu.</td></tr>
    <tr><td>Xuất ảnh theo từng codec độc lập</td><td>Bộ mã hóa tùy chọn có thể lỗi mà không nên chặn cả pipeline.</td><td>Trạng thái từng định dạng được ghi riêng (PASS/SKIP/FAIL/UNVERIFIED).</td></tr>
    <tr><td>Không dùng class bọc hàm ảnh</td><td>Tránh abstraction không cần thiết cho phép toán đơn giản.</td><td>Module là tập hàm thuần túy, dễ kiểm thử.</td></tr>
  </tbody>
</table>

<hr />

<h2>10. Hạn chế đã biết</h2>

<ul>
  <li>Một số codec thiếu bộ ghi trong môi trường (<code>.heic</code>, <code>.heif</code>, <code>.jxl</code>, <code>.exr</code>) → SKIP.</li>
  <li>Một số codec ghi được nhưng Pillow không đọc lại (<code>.pam</code>, <code>.hdr</code>, <code>.pic</code>) hoặc buộc đổi kích thước/icon (<code>.ico</code>, <code>.icns</code>) → UNVERIFIED.</li>
  <li>Chỉ xác minh trên macOS với Python 3.10.11.</li>
  <li>Chữ tiếng Việt có dấu cần phông Unicode qua <code>FONT_PATH</code>; mặc định dùng ASCII.</li>
</ul>

<hr />

<h2>11. Tài liệu tham chiếu</h2>

<ul>
  <li><a href="../../../../../README.md">README gốc của repo</a></li>
  <li><a href="../../../../../../src/lab/lab_1/README.md">README Lab 1</a></li>
  <li><a href="../../../../../../src/lab/lab_1/notebook/notebook_lab1.ipynb">Notebook Lab 1</a></li>
  <li><code>docs/plan/plan_overview/lab/lab1/plan_overview_lab1.md</code> · <code>docs/plan/plan_detail/lab/lab1/plan_detail_lab1.md</code></li>
  <li><code>docs/rule_for_human&amp;AI/architecture_rule/architecture_rule.md</code> · <code>flow_to_code_architecture.md</code></li>
</ul>

<hr />

<p align="center"><em>Computer Vision · Lab 1 Architecture · as-built · 2026</em></p>
