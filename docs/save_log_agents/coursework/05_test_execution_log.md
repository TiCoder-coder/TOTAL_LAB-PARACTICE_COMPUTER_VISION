<h1 align="center">05 · 🧪 Test Execution Log</h1>

<p align="center">
  <img src="https://img.shields.io/badge/pytest-213%20passed-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/other%20scopes-27%20passed-2EA44F?style=flat-square" alt="other scopes" />
  <img src="https://img.shields.io/badge/failed-0-B91C1C?style=flat-square" alt="failed" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Ghi lại các lần chạy test thật và kết quả, không tóm tắt quá mức.</p>

<h2>▶️ Lệnh chạy</h2>
<pre><code>cd src/coursework
PYTHONPATH=src python3 -m pytest src/__tests__ -q
PYTHONPATH=src python3 -m pytest __tests__ commons/__tests__ notebook/__tests__ -q</code></pre>
<p>Lưu ý: phải xoá <code>__pycache__</code> khi đổi source và interpreter khác nhau, nếu không sẽ nạp bytecode cũ.</p>

<h2>📊 Kết quả cuối</h2>
<table>
  <thead><tr><th>Scope</th><th>Passed</th><th>Failed</th><th>Skipped</th></tr></thead>
  <tbody>
    <tr><td><code>src/__tests__</code></td><td><strong>213</strong></td><td>0</td><td>0</td></tr>
    <tr><td><code>__tests__ commons/__tests__ notebook/__tests__</code></td><td><strong>27</strong></td><td>0</td><td>0</td></tr>
  </tbody>
</table>

<h2>📌 Test mới bổ sung</h2>
<table>
  <thead><tr><th>Tệp</th><th>Phạm vi</th></tr></thead>
  <tbody>
    <tr><td><code>test_training_lifecycle.py</code></td><td>Device, checkpoint round-trip, resume equivalence, identity/reconciliation, corrupted checkpoint, warm-start/scratch semantics, run transitions</td></tr>
    <tr><td><code>test_run_store.py</code></td><td>Layout phân cấp, không overwrite, status, lineage, lock độc quyền, stale lock</td></tr>
    <tr><td><code>test_training_integration.py</code></td><td>Scenario C, D, E, F, G; missing parent checkpoint; incompatible checkpoint</td></tr>
    <tr><td><code>test_protected_test_governance.py</code></td><td>Từ chối test/final_test/holdout cho train, resume, retrain</td></tr>
  </tbody>
</table>

<h2>📈 Scenario verification</h2>
<table>
  <thead><tr><th>Scenario</th><th>Nội dung</th><th>Kết quả</th></tr></thead>
  <tbody>
    <tr><td>A</td><td>Train liên tục 3 epoch</td><td>PASS</td></tr>
    <tr><td>B</td><td>Train 1 epoch → resume → hết 3 epoch</td><td>PASS, model khớp A trong <code>atol=1e-5</code></td></tr>
    <tr><td>C</td><td>Retrain from scratch: run mới, lineage, parent nguyên vẹn</td><td>PASS</td></tr>
    <tr><td>D</td><td>Warm-start từ parent checkpoint, optimizer/epoch mới</td><td>PASS, checkpoint parent byte-identical</td></tr>
    <tr><td>E</td><td>Retrain với Gold reference mới</td><td>PASS, parent giữ reference cũ</td></tr>
    <tr><td>F</td><td>Test reference bị từ chối ở train/resume/retrain</td><td>PASS</td></tr>
    <tr><td>G</td><td><code>last.pt</code> hỏng, <code>best.pt</code> còn nguyên</td><td>PASS</td></tr>
  </tbody>
</table>

<hr />
<p align="center"><em>Log 05 · Test Execution</em></p>
