<h1 align="center">01 · 🔍 Environment Audit</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10.11-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/PyTorch-2.14.1-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch" />
  <img src="https://img.shields.io/badge/backend-MPS%20available-2EA44F?style=flat-square" alt="MPS" />
  <img src="https://img.shields.io/badge/platform-macOS%2027.3%20arm64-000000?style=flat-square&logo=apple&logoColor=white" alt="macOS" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Ghi lại trạng thái môi trường thật trước khi thay đổi bất cứ thứ gì, để mọi kết luận sau đó có thể đối chiếu.</p>

<h2>🖥️ Nền tảng thực tế</h2>
<table>
  <thead><tr><th>Hạng mục</th><th>Giá trị đo được</th><th>Cách đo</th></tr></thead>
  <tbody>
    <tr><td>OS</td><td>macOS 27.3 (Darwin arm64)</td><td><code>platform.platform()</code></td></tr>
    <tr><td>CPU</td><td>Apple Silicon (arm64)</td><td><code>platform.machine()</code></td></tr>
    <tr><td>Python</td><td>3.10.11</td><td><code>python3 --version</code></td></tr>
    <tr><td>PyTorch (system)</td><td>2.14.1</td><td><code>import torch</code></td></tr>
    <tr><td>MPS available</td><td>True</td><td><code>torch.backends.mps.is_available()</code></td></tr>
    <tr><td>CUDA available</td><td>False</td><td><code>torch.cuda.is_available()</code></td></tr>
    <tr><td>pytest (system)</td><td>9.1.1</td><td><code>pytest --version</code></td></tr>
  </tbody>
</table>

<h2>📚 Thư viện trong <code>venv/</code> của repo</h2>
<ul>
  <li>numpy 2.2.6 · PyYAML 6.0.5 · jsonschema 4.26.0 · Jinja2 3.1.6</li>
  <li>matplotlib 3.10.9 · opencv-python 5.1.0.95 · pillow 12.3.0</li>
  <li>pytest 9.2.0 · nbformat 5.11.1 · nbclient 0.11.0</li>
  <li><strong>Không có torch</strong> → training phải chạy bằng interpreter có PyTorch (system Python hiện có).</li>
</ul>

<h2>📁 Trạng thái package</h2>
<table>
  <thead><tr><th>Hạng mục</th><th>Trạng thái</th></tr></thead>
  <tbody>
    <tr><td><code>infrastructure/training/</code></td><td>Chỉ có <code>__init__.py</code></td></tr>
    <tr><td><code>infrastructure/models/</code></td><td>Chỉ có <code>__init__.py</code></td></tr>
    <tr><td><code>artifacts/runs/</code></td><td>Chưa tồn tại</td></tr>
    <tr><td><code>ExperimentPipeline</code></td><td>Scaffold, raise <code>NotImplementedError_</code></td></tr>
    <tr><td>Git</td><td>Nhánh <code>main</code>, nhiều file modified/untracked</td></tr>
  </tbody>
</table>

<h2>🔍 Kết luận</h2>
<ul>
  <li>Hạ tầng dữ liệu (Bronze) đã có; hạ tầng training chưa có.</li>
  <li>Máy có GPU Apple Silicon (MPS) nên có thể verify GPU path bằng synthetic model.</li>
  <li>Không tạo venv mới; dùng interpreter hiện có.</li>
</ul>

<hr />
<p align="center"><em>Log 01 · Environment Audit</em></p>
