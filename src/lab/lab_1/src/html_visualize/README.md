<h1 align="center">🎨 lab_1 / src / html_visualize</h1>

<p align="center">
  <img src="https://img.shields.io/badge/HTML%20tables-themed-16324F?style=flat-square" alt="HTML tables" />
  <img src="https://img.shields.io/badge/CSS-scoped%20to%20.lab1--table-264DE4?style=flat-square&logo=css3&logoColor=white" alt="CSS" />
  <img src="https://img.shields.io/badge/pytest-test%20cases%20written-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
</p>

<hr />

<h2>🎯 Thư mục này làm gì?</h2>
<p>Dựng phần trình bày dạng HTML cho notebook: bảng kết quả có style, escape an toàn và màu theo trạng thái. Tách khỏi logic xử lý ảnh để notebook chỉ cần gọi <code>tables.render_table(...)</code>.</p>

<h2>📦 Chứa gì?</h2>
<table>
  <thead><tr><th>Tệp</th><th>Trách nhiệm</th></tr></thead>
  <tbody>
    <tr><td><code>tables.py</code></td><td><code>render_table(title, columns, rows)</code> dựng bảng (escape mọi giá trị, <code>&mdash;</code> cho rỗng, lớp <code>num</code>/<code>wrap</code>/<code>status-*</code>); <code>summarize(rows)</code> đếm PASS/SKIP/FAIL/UNVERIFIED.</td></tr>
    <tr><td><code>theme.css</code></td><td>Style giới hạn trong <code>.lab1-table</code> và <code>.lab1-table-scroll</code>; màu cho từng trạng thái.</td></tr>
    <tr><td><code>__tests__/</code></td><td>Test case cho <code>tables.py</code> (xem <a href="__tests__/README.md">__tests__/README.md</a>).</td></tr>
  </tbody>
</table>

<h2>🔍 Nguyên tắc</h2>
<ul>
  <li>Mọi giá trị đưa vào HTML đều qua <code>html.escape</code>.</li>
  <li>CSS chỉ áp trong bảng của lab, không rò ra phần còn lại của notebook.</li>
  <li>Trạng thái vừa có màu vừa có nhãn chữ (không phụ thuộc màu).</li>
</ul>

<hr />
<p align="center"><em>Lab 1 · html_visualize</em></p>
