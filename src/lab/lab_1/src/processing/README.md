<h1 align="center">⚙️ lab_1 / src / processing</h1>

<p align="center">
  <img src="https://img.shields.io/badge/OpenCV-5.1.0-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV" />
  <img src="https://img.shields.io/badge/NumPy-2.2.6-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/Pillow-12.3.0-8A2BE2?style=flat-square" alt="Pillow" />
  <img src="https://img.shields.io/badge/pytest-test%20cases%20written-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
</p>

<hr />

<h2>🎯 Thư mục này làm gì?</h2>
<p>Nhóm các phép xử lý ảnh <strong>thuần</strong> của Lab 1. Mỗi module nhận mảng NumPy (hoặc tham số hình học) và trả về mảng mới, <strong>không sửa dữ liệu đầu vào</strong>, không đọc/ghi tệp, không phụ thuộc notebook.</p>

<h2>📦 Chứa gì?</h2>
<table>
  <thead><tr><th>Tệp</th><th>Trách nhiệm</th></tr></thead>
  <tbody>
    <tr><td><code>pixels.py</code></td><td>Chuẩn hóa ảnh về RGB <code>uint8 (H, W, 3)</code>: xám, BGR, BGRA ghép nền, hướng EXIF, 8/16 bit; <code>mae()</code>; <code>center_pixel()</code>.</td></tr>
    <tr><td><code>geometry.py</code></td><td>Cắt theo tỷ phần (<code>fraction_box</code>), khung đúng tỷ lệ (<code>ratio_box</code>), duyệt tỷ lệ (<code>iter_ratios</code>, <code>scan_ratios</code>), resize (<code>resize_scaled</code>, <code>resize_frame</code>), vẽ khung xem trước.</td></tr>
    <tr><td><code>drawing.py</code></td><td>Vẽ đường, tròn, chữ nhật và chữ lên bản sao RGB, tự co giãn theo khung, chữ có viền tương phản, nhánh Unicode tùy chọn bằng Pillow.</td></tr>
    <tr><td><code>__tests__/</code></td><td>Test case cho ba module trên (xem <a href="__tests__/README.md">__tests__/README.md</a>).</td></tr>
  </tbody>
</table>

<h2>🔍 Quy ước dữ liệu</h2>
<ul>
  <li>Ảnh là <code>(H, W, C)</code>, truy cập <code>[y, x]</code>; kích thước truyền cho thư viện là <code>(W, H)</code>.</li>
  <li>Kênh màu trong module luôn là <strong>RGB</strong>; chỉ đổi BGR/BGRA ở ranh giới với OpenCV.</li>
  <li><code>box = (x0, y0, x1, y1)</code>: gồm cạnh trái/trên, loại cạnh phải/dưới.</li>
</ul>

<hr />
<p align="center"><em>Lab 1 · processing</em></p>
