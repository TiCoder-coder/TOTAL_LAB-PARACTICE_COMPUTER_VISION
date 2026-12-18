<h1 align="center">02 · 🧠 Implementation Log</h1>

<p align="center">
  <img src="https://img.shields.io/badge/phases-IMP--00%20%E2%86%92%20IMP--10-4B8BBE?style=flat-square" alt="phases" />
  <img src="https://img.shields.io/badge/strategy-sequential-16324F?style=flat-square" alt="sequential" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Ghi lại thứ tự triển khai theo đúng roadmap tuần tự của nhiệm vụ: không chuyển phase khi prerequisite chưa đạt.</p>

<h2>📦 Tiến trình từng phase</h2>
<table>
  <thead><tr><th>Phase</th><th>Công việc</th><th>Kết quả</th></tr></thead>
  <tbody>
    <tr><td>IMP-00</td><td>Audit repo &amp; môi trường</td><td>Hoàn tất (xem log 01)</td></tr>
    <tr><td>IMP-01</td><td>Cài dependency vào <code>venv</code>, đăng ký kernel</td><td>OpenCV 5.1.0 · Pillow 12.3.0 · NumPy 2.2.6 · Matplotlib 3.10.9 · JupyterLab · ipykernel · pytest 9.2.0 · nbformat 5.11.1 · nbclient 0.11.0; <code>pip check</code> sạch</td></tr>
    <tr><td>IMP-02</td><td><code>__init__.py</code> các package, <code>config/paths.py</code>, <code>config/settings.py</code>, <code>test_config.py</code></td><td>12 test pass</td></tr>
    <tr><td>IMP-03</td><td><code>src/figures.py</code>, <code>html_visualize/tables.py</code>, <code>theme.css</code>, <code>test_visuals.py</code></td><td>9 test pass</td></tr>
    <tr><td>IMP-04</td><td><code>processing/pixels.py</code>, <code>test_pixels.py</code></td><td>12 test pass</td></tr>
    <tr><td>IMP-05</td><td><code>export.py</code>, <code>test_export.py</code></td><td>10 test pass</td></tr>
    <tr><td>IMP-06</td><td>Chuyển màu Gray/HSV/Lab trong notebook</td><td>Thực hiện cùng notebook</td></tr>
    <tr><td>IMP-07</td><td><code>processing/geometry.py</code>, <code>test_geometry.py</code></td><td>18 test pass</td></tr>
    <tr><td>IMP-08</td><td>Resize theo hệ số · stretch · fit · cover</td><td>Trong <code>geometry</code> + notebook</td></tr>
    <tr><td>IMP-09</td><td><code>processing/drawing.py</code>, <code>test_drawing.py</code></td><td>5 test pass</td></tr>
    <tr><td>IMP-10</td><td>Xuất ảnh thành phẩm lượt 2</td><td>Trong notebook · 0 FAIL</td></tr>
  </tbody>
</table>

<h2>📁 Tệp mã nguồn đã tạo</h2>
<pre><code>lab_1/__init__.py
lab_1/config/__init__.py · paths.py · settings.py
lab_1/src/__init__.py
lab_1/src/processing/__init__.py · pixels.py · geometry.py · drawing.py
lab_1/src/html_visualize/__init__.py · tables.py · theme.css
lab_1/src/export.py · figures.py</code></pre>

<h2>📁 Tệp kiểm thử đã tạo</h2>
<pre><code>lab_1/config/__tests__/test_config.py
lab_1/src/__tests__/test_pixels.py · test_geometry.py · test_drawing.py · test_export.py · test_visuals.py
lab_1/notebook/__tests__/test_notebook.py · test_run_notebook.py
lab_1/__tests__/test_lab1_flow.py</code></pre>

<h2>🔍 Nguyên tắc đã giữ</h2>
<ul>
  <li>Mỗi chức năng chỉ một canonical implementation.</li>
  <li>Không tạo class bọc hàm ảnh; không CLI, không database, không giao diện riêng.</li>
  <li>Import không mở ảnh, không tạo thư mục, không hiển thị.</li>
  <li>Không chú thích/docstring/emoji trong mã Python, test, cell code và CSS.</li>
  <li>Không sửa Lab 2–4, coursework hay dữ liệu nguồn.</li>
</ul>

<hr />
<p align="center"><em>Log 02 · Implementation</em></p>
