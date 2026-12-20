<h1 align="center">04 · 🧠 Training Lifecycle Implementation Log</h1>

<p align="center">
  <img src="https://img.shields.io/badge/engine-shared-16324F?style=flat-square" alt="shared engine" />
  <img src="https://img.shields.io/badge/checkpoint-full--state-2EA44F?style=flat-square" alt="full checkpoint" />
  <img src="https://img.shields.io/badge/retraining-new%20run-4B8BBE?style=flat-square" alt="new run" />
  <img src="https://img.shields.io/badge/synthetic-verified-8A5A00?style=flat-square" alt="synthetic" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Triển khai hạ tầng toàn bộ vòng đời training trong Clean Architecture: một engine dùng chung cho mọi mode, checkpoint đầy đủ, resume, retraining có lineage, artifact store và CLI.</p>

<h2>🧱 Thứ tự triển khai</h2>
<table>
  <thead><tr><th>#</th><th>Hạng mục</th><th>Tệp</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Domain enums/contracts</td><td><code>domain/policies.py</code>, <code>domain/contracts.py</code>, <code>domain/errors.py</code></td></tr>
    <tr><td>2</td><td>Application ports</td><td><code>application/ports.py</code></td></tr>
    <tr><td>3</td><td>Use cases</td><td><code>application/experiment_pipeline.py</code> (prepare, train, resume, retrain, inspect, compare, lock)</td></tr>
    <tr><td>4</td><td>Bảo vệ test set</td><td><code>application/protection.py</code> (<code>ensure_gold_train_only</code>)</td></tr>
    <tr><td>5</td><td>Device manager</td><td><code>infrastructure/training/device.py</code></td></tr>
    <tr><td>6</td><td>Model registry</td><td><code>infrastructure/models/registry.py</code></td></tr>
    <tr><td>7</td><td>Losses/optimizer/scheduler/strategies</td><td><code>training/losses.py</code>, <code>optimizers.py</code>, <code>strategies.py</code></td></tr>
    <tr><td>8</td><td>Checkpoint + resume</td><td><code>training/checkpoints.py</code>, <code>training/resume.py</code></td></tr>
    <tr><td>9</td><td>Retraining semantics</td><td><code>training/retraining.py</code></td></tr>
    <tr><td>10</td><td>Metrics + callbacks</td><td><code>training/metrics_logger.py</code>, <code>training/callbacks.py</code></td></tr>
    <tr><td>11</td><td>Shared training engine</td><td><code>training/trainer.py</code></td></tr>
    <tr><td>12</td><td>Run store (layout, atomic metadata, lock)</td><td><code>infrastructure/storage/run_store.py</code></td></tr>
    <tr><td>13</td><td>Wiring</td><td><code>bootstrap.py</code>, <code>presentation/notebook_api.py</code>, <code>presentation/cli.py</code></td></tr>
    <tr><td>14</td><td>Config + schema</td><td><code>src/config/experiments.yaml</code>, <code>commons/schemas/run_manifest.schema.json</code>, <code>infrastructure/settings.py</code></td></tr>
    <tr><td>15</td><td>Synthetic harness + tests</td><td><code>training/synthetic.py</code>, <code>src/__tests__/test_training_*.py</code>, <code>test_run_store.py</code>, <code>test_protected_test_governance.py</code></td></tr>
  </tbody>
</table>

<h2>🔑 Quyết định thiết kế</h2>
<ul>
  <li><strong>Một vòng lặp duy nhất</strong> trong <code>TorchTrainingEngine</code>; mode chỉ chuẩn bị initial state trước khi vào vòng lặp.</li>
  <li><strong>Resume khác retraining</strong>: resume giữ Run ID, retraining luôn tạo Run ID mới.</li>
  <li><strong>Parent run bất biến</strong>: retraining không ghi vào parent run hay checkpoint của nó.</li>
  <li><strong>Checkpoint ghi atomic</strong>: temp → verify round-trip → rename; lỗi ghi không phá checkpoint cũ.</li>
  <li><strong>Test set không bao giờ là tín hiệu</strong>: bị từ chối trong train, resume, retrain.</li>
  <li><strong>Không fallback thiết bị</strong>: backend yêu cầu mà không có sẽ raise <code>DeviceError</code>.</li>
</ul>

<h2>🎯 Mode semantics</h2>
<table>
  <thead><tr><th>Mode</th><th>Load weights</th><th>Giữ optimizer</th><th>Giữ epoch</th></tr></thead>
  <tbody>
    <tr><td><code>INITIAL_TRAINING</code></td><td>Không</td><td>Không</td><td>Không</td></tr>
    <tr><td><code>RESUME_TRAINING</code></td><td>Có</td><td><strong>Có</strong></td><td><strong>Có</strong></td></tr>
    <tr><td><code>RETRAIN_FROM_SCRATCH</code></td><td>Không</td><td>Không</td><td>Không</td></tr>
    <tr><td><code>RETRAIN_FROM_PRETRAINED</code></td><td>Có</td><td>Không</td><td>Không</td></tr>
    <tr><td><code>WARM_START_RETRAINING</code></td><td>Có</td><td>Không</td><td>Không</td></tr>
    <tr><td><code>FINE_TUNING</code></td><td>Có</td><td>Không</td><td>Không</td></tr>
  </tbody>
</table>

<h2>📁 Cấu trúc run</h2>
<pre><code>artifacts/runs/&lt;task&gt;/&lt;model_id&gt;/&lt;experiment_id&gt;/&lt;run_id&gt;/
├── checkpoints/   last.pt  best.pt  epoch_N.pt  locked_model.pt
├── metrics/       step_metrics.csv  epoch_metrics.csv  metrics.jsonl  summary.json
├── logs/  tensorboard/  figures/
├── run_manifest.json
└── status.json</code></pre>

<h2>🚧 Giới hạn</h2>
<ul>
  <li>Chỉ có synthetic MLP; real model adapters chưa nối.</li>
  <li>Resume ở epoch boundary; chưa có mid-epoch resume.</li>
  <li>Chưa tuyên bố bitwise reproducibility trên MPS/CUDA.</li>
  <li>venv coursework chưa có PyTorch.</li>
</ul>

<hr />
<p align="center"><em>Log 04 · Training Lifecycle Implementation</em></p>
