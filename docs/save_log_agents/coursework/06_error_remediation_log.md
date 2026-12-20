<h1 align="center">06 · 🛠️ Error &amp; Remediation Log</h1>

<p align="center">
  <img src="https://img.shields.io/badge/discovered-7-8A5A00?style=flat-square" alt="discovered" />
  <img src="https://img.shields.io/badge/resolved-7-2EA44F?style=flat-square" alt="resolved" />
  <img src="https://img.shields.io/badge/remaining%20limitations-environment-B91C1C?style=flat-square" alt="limitations" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Ghi trung thực các lỗi gặp phải trong phiên, phân biệt <strong>nguyên nhân đã xác nhận</strong> với giả thuyết, và cách sửa tối thiểu.</p>

<h2>📦 Nhật ký lỗi</h2>
<table>
  <thead><tr><th>#</th><th>Loại</th><th>Triệu chứng</th><th>Nguyên nhân xác nhận</th><th>Cách sửa</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Môi trường</td><td><code>ModuleNotFoundError: torch</code> khi chạy test trong venv coursework</td><td>venv chỉ có numpy/yaml/jsonschema/opencv, không có PyTorch</td><td>Chạy bằng system <code>python3</code> (có torch 2.14.1); ghi yêu cầu vào README và audit</td></tr>
    <tr><td>2</td><td>Implementation</td><td><code>CheckpointRef</code> từ chối đường dẫn tuyệt đối</td><td>Checkpoint store trả absolute path, vi phạm <code>_validate_relative_path</code></td><td>Dùng <code>relative_path=f"{run_id}/checkpoints/{target.name}"</code></td></tr>
    <tr><td>3</td><td>Môi trường</td><td><code>ModuleNotFoundError: coursework_cv.infrastructure.domain</code></td><td><code>__pycache__</code> cũ che source mới</td><td>Xoá toàn bộ <code>__pycache__</code> dưới <code>src/</code> rồi chạy lại</td></tr>
    <tr><td>4</td><td>Test</td><td><code>test_import_does_not_pull_ml_stack</code> fail</td><td>AST walk đi vào thân hàm, bắt được lazy import trong adapter</td><td>Chỉ kiểm tra import top-level <code>tree.body</code></td></tr>
    <tr><td>5</td><td>CLI</td><td><code>AttributeError: 'Namespace' object has no attribute 'resume'</code></td><td><code>main(["train"])</code> thiếu tham số trước khi parser exit</td><td>Thêm <code>--resume</code> với default <code>None</code>, đọc <code>getattr(args, "resume", None)</code></td></tr>
    <tr><td>6</td><td>Domain</td><td><code>ContractError</code>: thiếu <code>source_run_id</code> khi warm-start</td><td>Validate quá sớm trong <code>TrainingRequest.__post_init__</code>, pipeline chưa resolve parent run</td><td>Hoãn kiểm tra sang <code>TorchTrainingEngine.execute</code></td></tr>
    <tr><td>7</td><td>Kiến trúc</td><td>Application layer import <code>sha256_file</code> từ infrastructure</td><td>Vi phạm dependency rule</td><td><code>TorchCheckpointStore.load()</code> tự điền <code>_ref</code> và <code>_sha256</code> vào payload</td></tr>
  </tbody>
</table>

<h2>🚧 Hạn chế còn lại (không phải lỗi code)</h2>
<ul>
  <li>venv coursework chưa cài PyTorch → phải chạy training bằng interpreter khác.</li>
  <li>Chưa nối model/dataset thật; chỉ synthetic MLP.</li>
  <li>Chưa cam kết floating-point bitwise reproducibility giữa CPU và MPS/CUDA.</li>
</ul>

<h2>🔍 Bài học</h2>
<ul>
  <li>Bytecode cũ có thể gây lỗi import khó hiểu: xoá <code>__pycache__</code> trước khi kết luận.</li>
  <li>Test có thể sai trước khi code sai: đọc thông điệp lỗi thật trước khi sửa implementation.</li>
  <li>Khi chuyển logic qua ranh giới layer, kiểm tra lại dependency rule ngay lúc đó.</li>
</ul>

<hr />
<p align="center"><em>Log 06 · Error &amp; Remediation</em></p>
