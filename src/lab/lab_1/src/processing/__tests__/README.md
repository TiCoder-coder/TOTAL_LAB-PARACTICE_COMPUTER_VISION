<h1 align="center">🧪 lab_1 / src / processing / __tests__</h1>

<p align="center">
  <img src="https://img.shields.io/badge/pytest-test%20cases%20written-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/NumPy-synthetic%20arrays-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy" />
</p>

<hr />

<h2>🎯 Nhóm test này kiểm tra gì?</h2>
<p>Toàn bộ logic của <code>processing/</code>. Đa số tạo <strong>mảng NumPy nhỏ trong bộ nhớ</strong>; không đọc tệp, không cần kernel.</p>

<h2>📦 Chứa gì?</h2>
<table>
  <thead><tr><th>Tệp</th><th>Phạm vi</th></tr></thead>
  <tbody>
    <tr><td><code>test_pixels.py</code></td><td>BGR→RGB, xám nhân 3 kênh, alpha 255/0 với nền matte, 16 bit đầu mút, orientation 1–8 chỉ áp một lần, orientation/kênh/rỗng sai → lỗi, MAE 0 và 255, MAE khác shape → lỗi, bảo toàn mảng nguồn, pixel tâm.</td></tr>
    <tr><td><code>test_geometry.py</code></td><td>Biên ROI chính xác, kích thước tối thiểu 1 px, tỷ phần sai → lỗi, 16:9 trên 1200×800, rút gọn tỷ lệ, không khả thi → <code>None</code>, anchor/keep sai → lỗi, neo góc, keep chia đôi kích thước, <code>iter_ratios</code> nguyên tố cùng nhau, <code>scan_ratios</code> không lỗi, resize scale, scale sai → lỗi, fit có viền trắng, cover đúng khung, mode/size sai → lỗi, preview không sửa ảnh gốc.</td></tr>
    <tr><td><code>test_drawing.py</code></td><td>annotate đổi pixel, không sửa canvas, có đủ 3 màu hình, co giãn theo 2 kích thước canvas, canvas sai (2D / 4 kênh) → lỗi, font Unicode thiếu → <code>OSError</code>.</td></tr>
  </tbody>
</table>

<h2>▶️ Cách chạy</h2>
<pre><code class="language-bash">cd "/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&amp;PRACTICE_COMPUTER_VISION/src/lab"
python3 -m pytest -q --import-mode=importlib lab_1/src/processing/__tests__</code></pre>

<hr />
<p align="center"><em>Lab 1 · processing tests</em></p>
