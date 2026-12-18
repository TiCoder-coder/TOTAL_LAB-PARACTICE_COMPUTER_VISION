<h1 align="center">🧠 lab_1 / src</h1>

<p align="center">
  <img src="https://img.shields.io/badge/OpenCV-5.1.0-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV" />
  <img src="https://img.shields.io/badge/Pillow-12.3.0-8A2BE2?style=flat-square" alt="Pillow" />
  <img src="https://img.shields.io/badge/NumPy-2.2.6-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/Matplotlib-3.10.9-11557C?style=flat-square" alt="Matplotlib" />
  <img src="https://img.shields.io/badge/tests-54%20passed-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
</p>

<hr />

<h2>🎯 Tầng này làm gì?</h2>
<p>Chứa <strong>logic xử lý ảnh</strong> của Lab 1. Notebook chỉ điều phối; các phép nhiều nhánh, cần kiểm thử riêng hoặc dùng lại nhiều lần được gom vào đây. Mọi module nhận mảng làm tham số, <strong>bảo toàn đầu vào</strong> và không chạy gì khi import.</p>

<h2>📦 Chứa gì?</h2>
<table>
  <thead><tr><th>Tệp / thư mục</th><th>Trách nhiệm</th></tr></thead>
  <tbody>
    <tr><td><code>processing/pixels.py</code></td><td>Chuẩn hóa ảnh (xám/BGR/BGRA, hướng EXIF, 8/16 bit, ghép nền alpha) về RGB <code>uint8 (H, W, 3)</code>; tính <code>mae()</code>; lấy pixel tâm.</td></tr>
    <tr><td><code>processing/geometry.py</code></td><td>ROI theo tỷ phần, khung đúng tỷ lệ <code>ratio_box</code>, duyệt toàn bộ tỷ lệ <code>iter_ratios</code>/<code>scan_ratios</code>, resize <code>resize_scaled</code> và <code>resize_frame</code> (fit/cover), vẽ khung xem trước.</td></tr>
    <tr><td><code>processing/drawing.py</code></td><td>Vẽ đường thẳng, hình tròn, chữ nhật và văn bản lên bản sao RGB; tự co giãn theo khung; kiểm tra biên; tùy chọn phông Unicode.</td></tr>
    <tr><td><code>export.py</code></td><td>Dò codec (<code>discover_formats</code>), xuất từng biến thể (<code>export_variants</code>), đọc lại và xác minh (<code>verify_image</code>) với trạng thái PASS/SKIP/FAIL/UNVERIFIED.</td></tr>
    <tr><td><code>figures.py</code></td><td><code>grid()</code> ghép nhiều ảnh thành lưới Matplotlib có nhãn và kích thước thật; <code>save_grid()</code>.</td></tr>
    <tr><td><code>html_visualize/</code></td><td><code>tables.py</code> dựng bảng HTML (escape, trạng thái có màu), <code>theme.css</code> CSS giới hạn trong <code>.lab1-table</code>.</td></tr>
    <tr><td><code>__tests__/</code></td><td>54 test cho pixels, geometry, drawing, export và visuals.</td></tr>
  </tbody>
</table>

<h2>🔍 Quy ước dữ liệu</h2>
<ul>
  <li>Mảng ảnh dùng <code>(H, W, C)</code>, truy cập <code>[y, x]</code>; kích thước truyền cho thư viện dùng <code>(W, H)</code>.</li>
  <li>Kênh màu đi qua module luôn là <strong>RGB</strong>; đổi BGR/BGRA chỉ ở ranh giới với OpenCV.</li>
  <li><code>box = (x0, y0, x1, y1)</code>: lấy cạnh trái/trên, loại cạnh phải/dưới.</li>
</ul>

<hr />
<p align="center"><em>Lab 1 · src</em></p>
