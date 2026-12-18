<h1 align="center">04 · 🧪 Test Execution Log</h1>

<p align="center">
  <img src="https://img.shields.io/badge/pytest-78%20passed-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/failed-0-2EA44F?style=flat-square" alt="failed" />
  <img src="https://img.shields.io/badge/skipped-0-2EA44F?style=flat-square" alt="skipped" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Ghi lại các lần chạy kiểm thử thực tế: sau mỗi module, và toàn bộ khi nghiệm thu.</p>

<h2>📦 Lệnh chạy</h2>
<pre><code class="language-bash">cd "$ROOT/src/lab"
python3 -m pytest -q --import-mode=importlib \
  lab_1/config/__tests__ lab_1/src/__tests__ lab_1/notebook/__tests__ lab_1/__tests__</code></pre>

<h2>📊 Kết quả theo tệp</h2>
<table>
  <thead><tr><th>Tệp</th><th>Test</th><th>Kết quả</th></tr></thead>
  <tbody>
    <tr><td><code>config/__tests__/test_config.py</code></td><td>12</td><td>✅ pass</td></tr>
    <tr><td><code>src/__tests__/test_pixels.py</code></td><td>12</td><td>✅ pass</td></tr>
    <tr><td><code>src/__tests__/test_geometry.py</code></td><td>18</td><td>✅ pass</td></tr>
    <tr><td><code>src/__tests__/test_drawing.py</code></td><td>5</td><td>✅ pass</td></tr>
    <tr><td><code>src/__tests__/test_export.py</code></td><td>10</td><td>✅ pass</td></tr>
    <tr><td><code>src/__tests__/test_visuals.py</code></td><td>9</td><td>✅ pass</td></tr>
    <tr><td><code>notebook/__tests__/test_notebook.py</code></td><td>9</td><td>✅ pass</td></tr>
    <tr><td><code>notebook/__tests__/test_run_notebook.py</code></td><td>1</td><td>✅ pass (chạy kernel thật)</td></tr>
    <tr><td><code>__tests__/test_lab1_flow.py</code></td><td>2</td><td>✅ pass</td></tr>
  </tbody>
</table>

<h2>📈 Tổng kết</h2>
<ul>
  <li><strong>Tổng: 78 · Passed: 78 · Failed: 0 · Skipped: 0</strong></li>
  <li>Thời gian chạy toàn bộ: khoảng 12–14 giây (bao gồm một lần chạy notebook thật).</li>
  <li>Test có ghi tệp đều dùng <code>tmp_path</code>; không ghi vào source hay <code>.data</code>.</li>
</ul>

<h2>🔍 Các lần sửa test trong phiên</h2>
<table>
  <thead><tr><th>Lần</th><th>Lỗi</th><th>Xử lý</th></tr></thead>
  <tbody>
    <tr><td>1</td><td><code>test_config</code>: subprocess sai cwd → <code>ModuleNotFoundError: lab_1</code></td><td>Đổi <code>parents[1]</code> thành <code>parents[0]</code></td></tr>
    <tr><td>2</td><td><code>test_pixels</code>: kỳ vọng sai kênh đỏ</td><td>Sửa test dùng BGR <code>(0, 0, 255)</code></td></tr>
    <tr><td>3</td><td><code>test_export</code>: MAE cao trên nhiễu ngẫu nhiên</td><td>Dùng ảnh gradient mượt cho định dạng lossy</td></tr>
    <tr><td>4</td><td><code>test_lab1_flow</code>: so sánh list với <code>&gt;=</code></td><td>Đổi sang kiểm tra tập hợp con bằng set</td></tr>
  </tbody>
</table>

<hr />
<p align="center"><em>Log 04 · Test Execution</em></p>
