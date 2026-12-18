<h1 align="center">⚙️ lab_1 / config</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/pathlib-stdlib-4B8BBE?style=flat-square" alt="pathlib" />
  <img src="https://img.shields.io/badge/tests-12%20passed-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
</p>

<hr />

<h2>🎯 Tầng này làm gì?</h2>
<p>Đây là <strong>một nơi duy nhất</strong> để khai báo đường dẫn và tham số dùng chung cho toàn bộ Lab 1. Không module nào tự hardcode đường dẫn hay hằng số riêng lẻ.</p>

<h2>📦 Chứa gì?</h2>
<table>
  <thead><tr><th>Tệp</th><th>Nội dung</th></tr></thead>
  <tbody>
    <tr><td><code>paths.py</code></td><td><code>LAB_DIR</code>, <code>ROOT</code>, <code>INPUT_FILE</code> (<code>.data/lab/lab1/computer_vision_image.png</code>), <code>NOTEBOOK_FILE</code>, <code>OUTPUT_ROOT</code> (có override qua biến môi trường <code>LAB1_OUTPUT_ROOT</code>).</td></tr>
    <tr><td><code>settings.py</code></td><td>Tham số: <code>MATTE_RGB</code>, <code>ROI_FRACTIONS</code>, <code>CROP_RATIOS</code>, <code>CROP_KEEPS</code>, <code>ANCHORS</code>, <code>RESIZE_SCALES</code>, <code>MAIN_RATIO/SIZE</code>, <code>FALLBACK_RATIO/SIZE</code>, chất lượng nén, <code>FORMAT_EXTENSIONS</code>, <code>TEXT</code>, <code>DRAW_STYLE</code>.</td></tr>
    <tr><td><code>__init__.py</code></td><td>Đánh dấu package (rỗng).</td></tr>
    <tr><td><code>__tests__/</code></td><td><code>test_config.py</code> — 12 test kiểm tra đường dẫn, giới hạn tham số, tính độc lập với thư mục khởi động và override môi trường.</td></tr>
  </tbody>
</table>

<h2>🔍 Những điểm cần nhớ</h2>
<ul>
  <li>Đường dẫn được <strong>tính từ vị trí tệp</strong> (<code>Path(__file__).resolve()</code>), không phụ thuộc thư mục hiện tại.</li>
  <li>Phân biệt <code>lab1</code> (dữ liệu) và <code>lab_1</code> (mã nguồn) trong đường dẫn.</li>
  <li>Import <code>config</code> <strong>không</strong> tự tạo thư mục hay mở ảnh.</li>
  <li><code>OUTPUT_ROOT</code> có thể bị đổi bằng biến môi trường để test không ghi vào repo.</li>
</ul>

<hr />
<p align="center"><em>Lab 1 · config</em></p>
