<h1 align="center">01 · 🔍 Environment Audit</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10.11-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/venv-reused-2EA44F?style=flat-square" alt="venv" />
  <img src="https://img.shields.io/badge/kernel-cv--lab1-16324F?style=flat-square" alt="kernel" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Xác minh trạng thái thực tế trước khi sửa bất kỳ tệp nào (IMP-00): repo, cấu trúc Lab 1, notebook, ảnh nguồn, môi trường, dependency, kernel.</p>

<h2>📦 Kết quả audit</h2>
<table>
  <thead><tr><th>Thành phần</th><th>Phát hiện</th><th>Phân loại</th></tr></thead>
  <tbody>
    <tr><td>Ảnh nguồn</td><td><code>.data/lab/lab1/computer_vision_image.png</code> · PNG · 739 × 415 · 8-bit RGB · 346 KB · orientation 1 · SHA-256 <code>42de8a34…28eab</code></td><td>EXISTING_AND_VALID</td></tr>
    <tr><td>Notebook</td><td><code>notebook_lab1.ipynb</code> tồn tại nhưng <strong>rỗng 0 byte</strong></td><td>EXISTING_BUT_INCOMPLETE</td></tr>
    <tr><td>Source code Lab 1</td><td>Không có tệp Python nào; chỉ README rỗng + <code>.gitkeep</code></td><td>MISSING</td></tr>
    <tr><td>Môi trường ảo</td><td><strong><code>venv/</code></strong> tồn tại tại repo root; không có <code>.venv-lab1</code>. Chỉ có pip 23.0.1 + setuptools</td><td>EXISTING_BUT_INCOMPLETE</td></tr>
    <tr><td>Kernel</td><td>Chưa có <code>cv-lab1</code>; các kernel khác thuộc dự án khác</td><td>MISSING</td></tr>
    <tr><td>Lab 2–4</td><td>Chỉ khung thư mục</td><td>NOT_APPLICABLE</td></tr>
  </tbody>
</table>

<h2>🧭 Quyết định</h2>
<ul>
  <li>Dùng đúng <code>venv/</code> Owner đã tạo (không tạo môi trường trùng) dù plan gợi ý <code>.venv-lab1</code>.</li>
  <li>Đăng ký kernel <code>cv-lab1</code> trỏ đúng interpreter của <code>venv</code>.</li>
  <li>Giữ nguyên ảnh nguồn và mọi <code>.gitkeep</code>/README hiện có.</li>
</ul>

<hr />
<p align="center"><em>Log 01 · Environment Audit</em></p>
