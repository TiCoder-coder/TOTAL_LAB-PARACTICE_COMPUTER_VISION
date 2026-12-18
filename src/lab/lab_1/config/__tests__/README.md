<h1 align="center">🧪 lab_1 / config / __tests__</h1>

<p align="center">
  <img src="https://img.shields.io/badge/pytest-12%20passed-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/tmp__path-isolated-4B8BBE?style=flat-square" alt="tmp_path" />
</p>

<hr />

<h2>🎯 Nhóm test này kiểm tra gì?</h2>
<p>Toàn bộ hành vi của tầng <code>config</code>: đường dẫn có đúng không, tham số có nằm trong giới hạn hợp lệ không, và cấu hình có <strong>độc lập với thư mục khởi động</strong> không.</p>

<h2>📦 Chứa gì?</h2>
<table>
  <thead><tr><th>Tệp</th><th>Số test</th><th>Phạm vi</th></tr></thead>
  <tbody>
    <tr><td><code>test_config.py</code></td><td>12</td><td>Hậu tố đường dẫn ảnh/notebook, quan hệ <code>ROOT ↔ LAB_DIR</code>, <code>OUTPUT_ROOT</code> nằm ngoài vùng dữ liệu/mã, override <code>LAB1_OUTPUT_ROOT</code> qua subprocess, tỷ lệ dương &amp; duy nhất, neo trong <code>[0, 1]</code>, khung chính/dự phòng đúng tỷ lệ, chất lượng nén, mức giữ lại, hệ số resize, thứ tự ROI.</td></tr>
  </tbody>
</table>

<h2>▶️ Cách chạy</h2>
<pre><code class="language-bash">cd "/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&amp;PRACTICE_COMPUTER_VISION/src/lab"
python3 -m pytest -q --import-mode=importlib lab_1/config/__tests__</code></pre>

<h2>🔍 Nguyên tắc</h2>
<ul>
  <li>Không cần ảnh nguồn thật để chạy nhóm này.</li>
  <li>Test ghi tệp dùng thư mục tạm (không đụng repo).</li>
  <li>Test override môi trường chạy subprocess riêng để cô lập trạng thái import.</li>
</ul>

<hr />
<p align="center"><em>Lab 1 · config tests</em></p>
