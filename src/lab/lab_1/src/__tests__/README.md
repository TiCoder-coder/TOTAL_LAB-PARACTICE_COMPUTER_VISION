<h1 align="center">🧪 lab_1 / src / __tests__</h1>

<p align="center">
  <img src="https://img.shields.io/badge/pytest-54%20passed-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/NumPy-synthetic%20arrays-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/tmp__path-isolated-4B8BBE?style=flat-square" alt="tmp_path" />
</p>

<hr />

<h2>🎯 Nhóm test này kiểm tra gì?</h2>
<p>Toàn bộ logic trong <code>src/</code>: chuẩn hóa pixel, hình học, vẽ, xuất ảnh và trình bày. Đa số dùng <strong>mảng NumPy nhỏ tạo trong bộ nhớ</strong>; test ghi tệp dùng <code>tmp_path</code>.</p>

<h2>📦 Chứa gì?</h2>
<table>
  <thead><tr><th>Tệp</th><th>Số test</th><th>Phạm vi</th></tr></thead>
  <tbody>
    <tr><td><code>test_pixels.py</code></td><td>12</td><td>BGR→RGB, xám 3 kênh, alpha 0/255, 16 bit đầu mút, hướng EXIF đúng một lần, lỗi đầu vào, MAE (0↔255 = 255), bảo toàn mảng nguồn, khớp tham chiếu Pillow.</td></tr>
    <tr><td><code>test_geometry.py</code></td><td>18</td><td>Khung 1200 × 800 (16:9, 9:16, 1:1), rút gọn tỷ lệ, không khả thi → <code>None</code>, tham số sai → <code>ValueError</code>, 5 tỷ lệ của ảnh 3 × 2, ROI tỷ phần, resize 50%, fit có viền 50 px, cover đúng khung, bảo toàn ảnh nguồn.</td></tr>
    <tr><td><code>test_drawing.py</code></td><td>5</td><td>Khung 640 × 360 và 512 × 512 có đủ 3 màu hình, vùng chữ thay đổi pixel, hình tròn không méo, ảnh nguồn không đổi, sai canvas → lỗi.</td></tr>
    <tr><td><code>test_export.py</code></td><td>10</td><td>Dò codec, PNG khớp tuyệt đối, JPG/WebP/lossless, tên tệp tương đương không trùng, thiếu bộ ghi → SKIP, không ghi đè tệp có sẵn, lỗi một codec không làm hỏng codec sau, đọc lại, loại bỏ định dạng phi-raster.</td></tr>
    <tr><td><code>test_visuals.py</code></td><td>9</td><td>HTML escape, giá trị 0 hiển thị, bảng rỗng giữ cột, 4 trạng thái có lớp CSS, CSS chỉ áp trong <code>.lab1-table</code>, tổng kết đếm, lưới 3 ảnh / 2 cột, lưới rỗng, lưu lưới.</td></tr>
  </tbody>
</table>

<h2>▶️ Cách chạy</h2>
<pre><code class="language-bash">cd "/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&amp;PRACTICE_COMPUTER_VISION/src/lab"
python3 -m pytest -q --import-mode=importlib lab_1/src/__tests__</code></pre>

<h2>🔍 Nguyên tắc</h2>
<ul>
  <li>Dữ liệu đúng phải cho kết quả cụ thể; dữ liệu sai phải cho lỗi/trạng thái dự kiến.</li>
  <li>Với module đồ họa, kiểm tra dữ liệu, hình dạng và vị trí quan trọng thay vì khớp từng pixel của font.</li>
  <li>Không ghi kết quả test vào source directory hay thư mục dữ liệu gốc.</li>
</ul>

<hr />
<p align="center"><em>Lab 1 · src tests</em></p>
