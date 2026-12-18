<h1 align="center">🧪 lab_1 / notebook / __tests__</h1>

<p align="center">
  <img src="https://img.shields.io/badge/pytest-10%20passed-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/nbformat-structure-4B8BBE?style=flat-square" alt="nbformat" />
  <img src="https://img.shields.io/badge/nbclient-clean%20kernel-16324F?style=flat-square" alt="nbclient" />
</p>

<hr />

<h2>🎯 Nhóm test này kiểm tra gì?</h2>
<p>Hai việc hoàn toàn khác nhau: <strong>cấu trúc</strong> notebook (đọc JSON, không cần chạy) và <strong>chạy thật</strong> notebook bằng kernel sạch với ảnh nguồn thật.</p>

<h2>📦 Chứa gì?</h2>
<table>
  <thead><tr><th>Tệp</th><th>Số test</th><th>Phạm vi</th></tr></thead>
  <tbody>
    <tr><td><code>test_notebook.py</code></td><td>9</td><td>Notebook hợp lệ (nbformat v4 + validate), đủ cell Markdown/code, Markdown phủ đủ chủ đề, code cell cú pháp hợp lệ (<code>ast</code>), không có chú thích (<code>tokenize</code>), import qua <code>lab_1</code>, không wildcard, có đọc ảnh trực tiếp (<code>Image.open</code>, <code>cv2.imread</code>, <code>cv2.cvtColor</code>), dùng bảng HTML, không phụ thuộc trạng thái lượt chạy cũ.</td></tr>
    <tr><td><code>test_run_notebook.py</code></td><td>1</td><td>Chạy notebook thật trong bộ nhớ bằng <code>NotebookClient</code> (<code>kernel_name="cv-lab1"</code>, <code>allow_errors=False</code>), output vào thư mục tạm, kiểm tra 0 lỗi, có HTML/ảnh, các tệp bắt buộc tồn tại và ảnh nguồn không đổi.</td></tr>
  </tbody>
</table>

<h2>▶️ Cách chạy</h2>
<pre><code class="language-bash">cd "/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&amp;PRACTICE_COMPUTER_VISION/src/lab"
python3 -m pytest -q --import-mode=importlib lab_1/notebook/__tests__/test_notebook.py
python3 -m pytest -q --import-mode=importlib lab_1/notebook/__tests__/test_run_notebook.py</code></pre>

<h2>🔍 Nguyên tắc</h2>
<ul>
  <li><strong>Kiểm tra cấu trúc</strong> ≠ <strong>chạy thật</strong>. Test cấu trúc không chứng minh notebook chạy được.</li>
  <li>Test chạy thật cần ảnh nguồn và kernel <code>cv-lab1</code>; nếu thiếu sẽ báo rõ điều kiện còn thiếu chứ không đánh dấu đạt.</li>
  <li>Notebook gốc không bị sửa; đầu ra đặt trong thư mục tạm.</li>
</ul>

<hr />
<p align="center"><em>Lab 1 · notebook tests</em></p>
