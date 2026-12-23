<h1 align="center">🧪 lab_1 / src / html_visualize / __tests__</h1>

<p align="center">
  <img src="https://img.shields.io/badge/pytest-test%20cases%20written-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/HTML-escaped%20output-16324F?style=flat-square" alt="HTML" />
</p>

<hr />

<h2>🎯 Nhóm test này kiểm tra gì?</h2>
<p>Hành vi của <code>tables.py</code>: dựng bảng đúng cấu trúc, escape an toàn và ánh xạ trạng thái. Không cần dữ liệu ảnh.</p>

<h2>📦 Chứa gì?</h2>
<table>
  <thead><tr><th>Tệp</th><th>Phạm vi</th></tr></thead>
  <tbody>
    <tr><td><code>test_tables.py</code></td><td>Caption + thứ tự cột + wrapper scroll, escape <code>&lt;script&gt;</code> và <code>&amp;</code>, <code>None</code>/chuỗi rỗng → <code>&mdash;</code>, số thực 4 chữ số thập phân, bảng rỗng giữ cột và <code>colspan</code>, span + class trạng thái (chữ thường chuẩn hóa), lớp <code>num</code>/<code>wrap</code>, <code>summarize</code> đếm và bỏ trạng thái lạ.</td></tr>
  </tbody>
</table>

<h2>▶️ Cách chạy</h2>
<pre><code class="language-bash">cd "/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&amp;PRACTICE_COMPUTER_VISION/src/lab"
python3 -m pytest -q --import-mode=importlib lab_1/src/html_visualize/__tests__</code></pre>

<hr />
<p align="center"><em>Lab 1 · html_visualize tests</em></p>
