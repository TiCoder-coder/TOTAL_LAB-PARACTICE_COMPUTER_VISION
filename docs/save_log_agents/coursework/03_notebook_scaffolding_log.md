<h1 align="center">03 · 📓 Notebook Scaffolding Log</h1>

<p align="center">
  <img src="https://img.shields.io/badge/notebooks-6-4B8BBE?style=flat-square" alt="notebooks" />
  <img src="https://img.shields.io/badge/READMEs-9-2EA44F?style=flat-square" alt="READMEs" />
  <img src="https://img.shields.io/badge/convention-NOTEBOOK__HEADER-8A5A00?style=flat-square" alt="convention" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Dựng khung notebook và README cho EDA, Preprocessing (Silver) và Processing (Gold) của cả hai dataset, tuân thủ <code>NOTEBOOK_HEADER_CONVENTION.md</code>, để sau này chỉ việc thêm code vào cell có sẵn.</p>

<h2>📦 Đã tạo</h2>
<table>
  <thead><tr><th>Nhóm</th><th>Cityscapes</th><th>KITTI</th></tr></thead>
  <tbody>
    <tr><td>EDA</td><td><code>eda_cityscapes_dataset.ipynb</code> + README</td><td><code>eda_kitti_dataset.ipynb</code> + README</td></tr>
    <tr><td>Preprocessing (Silver)</td><td><code>preprocessing_cityscapes_dataset.ipynb</code> + README</td><td><code>preprocessing_kitti_dataset.ipynb</code> + README</td></tr>
    <tr><td>Processing (Gold)</td><td><code>processing_cityscapes_dataset.ipynb</code> + README</td><td><code>processing_kitti_dataset.ipynb</code> + README</td></tr>
  </tbody>
</table>

<h2>🧱 Nội dung mỗi notebook</h2>
<ul>
  <li>Header chuẩn (title, mục tiêu, input/output, references).</li>
  <li>Markdown giải thích từng bước.</li>
  <li>Cell code hướng dẫn theo từng bước (chưa chạy training).</li>
  <li>Cell id được gán tường minh (<code>cell-00</code>, …) để tránh <code>MissingIDFieldWarning</code>.</li>
</ul>

<h2>✅ Kiểm chứng</h2>
<ul>
  <li><code>nbformat.validate</code> pass cho cả 6 notebook.</li>
  <li>Notebook contract/smoke tests pass trong <code>notebook/__tests__</code>.</li>
</ul>

<h2>🚧 Giới hạn</h2>
<ul>
  <li>Notebook chỉ là khung; chưa có phân tích hay output thật cho dataset.</li>
  <li>Notebook không bao giờ chứa training loop.</li>
</ul>

<hr />
<p align="center"><em>Log 03 · Notebook Scaffolding</em></p>
