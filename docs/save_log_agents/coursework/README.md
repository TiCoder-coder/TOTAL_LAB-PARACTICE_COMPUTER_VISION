<h1 align="center">📓 Agent Session Log · Coursework</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Computer%20Vision-Coursework-16324F?style=flat-square" alt="Coursework" />
  <img src="https://img.shields.io/badge/session-2026--12--19%2F21-4B8BBE?style=flat-square" alt="session date" />
  <img src="https://img.shields.io/badge/status-in--progress-8A5A00?style=flat-square" alt="status" />
  <img src="https://img.shields.io/badge/EDA-Cityscapes%20%2B%20KITTI-0A9EDC?style=flat-square" alt="EDA datasets" />
</p>

<hr />

<h2>🎯 Mục đích</h2>
<p>Lưu lại nhật ký phiên làm việc giữa Owner và AI agent cho <strong>Coursework · Traffic Scene Understanding</strong>: đã làm gì, theo thứ tự nào, bằng bằng chứng nào. Đây là log lịch sử, không phải tài liệu thiết kế (tài liệu thiết kế nằm ở <code>docs/plan/</code> và <code>docs/description/</code>).</p>

<h2>📦 Danh sách log</h2>
<table>
  <thead><tr><th>#</th><th>Tệp</th><th>Nội dung</th></tr></thead>
  <tbody>
    <tr><td>01</td><td><code>01_environment_audit.md</code></td><td>Audit repo, interpreter, thư viện, backend thiết bị.</td></tr>
    <tr><td>02</td><td><code>02_data_pipeline_log.md</code></td><td>KITTI/Cityscapes Bronze, tối ưu dung lượng, split.</td></tr>
    <tr><td>03</td><td><code>03_notebook_scaffolding_log.md</code></td><td>Dựng notebook EDA/Preprocessing/Processing và README.</td></tr>
    <tr><td>04</td><td><code>04_training_lifecycle_implementation_log.md</code></td><td>Shared engine, checkpoint, resume, retraining, lineage.</td></tr>
    <tr><td>05</td><td><code>05_test_execution_log.md</code></td><td>Các lần chạy pytest và kết quả thật.</td></tr>
    <tr><td>06</td><td><code>06_error_remediation_log.md</code></td><td>Lỗi gặp phải, nguyên nhân xác nhận, cách sửa.</td></tr>
    <tr><td>07</td><td><code>07_documentation_log.md</code></td><td>Tài liệu đã viết/cập nhật.</td></tr>
    <tr><td>08</td><td><a href="08_cityscapes_audit_plan_20261221.md">08_cityscapes_audit_plan_20261221.md</a></td><td>Audit và plan Cityscapes.</td></tr>
    <tr><td>09</td><td><a href="09_cityscapes_eda_execution_20261221.md">09_cityscapes_eda_execution_20261221.md</a></td><td>EDA Cityscapes V1.</td></tr>
    <tr><td>10</td><td><a href="10_kitti_eda_execution_20261221.md">10_kitti_eda_execution_20261221.md</a></td><td>EDA KITTI ban đầu.</td></tr>
    <tr><td>11</td><td><a href="11_kitti_eda_full53_plan_20261221.md">11_kitti_eda_full53_plan_20261221.md</a></td><td>Plan bổ sung KITTI §5.3.</td></tr>
    <tr><td>12</td><td><a href="12_kitti_eda_full53_execution_20261221.md">12_kitti_eda_full53_execution_20261221.md</a></td><td>Chạy và kiểm chứng KITTI §5.3.</td></tr>
    <tr><td>13</td><td><a href="13_cityscapes_advanced_plan_20261221.md">13_cityscapes_advanced_plan_20261221.md</a></td><td>Plan Cityscapes gtFine nâng cao.</td></tr>
    <tr><td>14</td><td><a href="14_cityscapes_advanced_execution_20261221.md">14_cityscapes_advanced_execution_20261221.md</a></td><td>Chạy và kiểm chứng gtFine nâng cao.</td></tr>
    <tr><td>15</td><td><a href="15_cityscapes_brightness_execution_20261221.md">15_cityscapes_brightness_execution_20261221.md</a></td><td>Ba mức sáng leftImg8bit.</td></tr>
    <tr><td>16</td><td><a href="16_eda_handoff_cleanup_20261221.md">16_eda_handoff_cleanup_20261221.md</a></td><td>Sửa test EDA cấp chung và cập nhật README bàn giao.</td></tr>
  </tbody>
</table>

<h2>🧾 Tóm tắt phiên 19–20/12</h2>
<ul>
  <li>🔍 Audit: package <code>coursework_cv</code> có đủ khung Clean Architecture; <code>infrastructure/training/</code> và <code>models/</code> chỉ có <code>__init__.py</code>; chưa có <code>artifacts/runs/</code>.</li>
  <li>🗃️ Dữ liệu: KITTI rút còn 41 drives (~9,970 samples), phần dư chuyển vào <code>.data_store</code>; Cityscapes giữ 4,500 samples (3,607 train / 893 test), <code>camera/</code> và <code>val/</code> chuyển vào <code>.data_store</code>.</li>
  <li>⚙️ Môi trường: venv coursework chỉ có numpy/yaml/jsonschema/...; <code>torch 2.14.1</code> có ở system Python, MPS khả dụng trên máy Apple Silicon.</li>
  <li>📓 Notebook: 7 notebook (EDA 3, preprocessing 2, processing 2) + README từng tầng.</li>
  <li>🧠 Training lifecycle: device, shared trainer, losses, optimizers, strategies, checkpoints, resume, retraining, metrics, callbacks, run store, model registry.</li>
  <li>🧪 Kiểm thử: <strong>213 passed</strong> ở <code>src/__tests__</code>, <strong>27 passed</strong> ở các scope còn lại.</li>
  <li>📖 Tài liệu: README coursework refactor, plan overview/detail HTML, ADR-CW-TRAIN-001, audit-training-lifecycle.</li>
</ul>

<h2>📊 EDA 21/12</h2>
<p>Cityscapes official train đã chạy 2.975 cặp trong hai notebook ảnh/nhãn; KITTI coursework train đã chạy 7.976 cặp trong một notebook depth. Kiểm tra notebook EDA cấp chung và riêng đạt 16/16 test, gồm smoke Cityscapes và KITTI. Chi tiết và giới hạn nằm trong các log 08–16; artifacts nằm ngoài Git.</p>

<hr />
<p align="center"><em>Log do AI agent ghi lại · Computer Vision · 2026</em></p>
