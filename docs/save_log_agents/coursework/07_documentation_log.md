<h1 align="center">07 · 📖 Documentation Log</h1>

<p align="center">
  <img src="https://img.shields.io/badge/README-coursework-16324F?style=flat-square" alt="README" />
  <img src="https://img.shields.io/badge/ADR-1-2EA44F?style=flat-square" alt="ADR" />
  <img src="https://img.shields.io/badge/plan%20pages-2-4B8BBE?style=flat-square" alt="plan" />
  <img src="https://img.shields.io/badge/audit-1-8A5A00?style=flat-square" alt="audit" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Ghi lại các tài liệu đã viết hoặc cập nhật sau khi code xong, để người đọc biết tài liệu nào là nguồn sự thật cho hạng mục nào.</p>

<h2>📚 Tài liệu đã cập nhật</h2>
<table>
  <thead><tr><th>#</th><th>Tệp</th><th>Nội dung</th></tr></thead>
  <tbody>
    <tr><td>1</td><td><code>src/coursework/README.md</code></td><td>Refactor theo 10 mục: overview, problem statement, features, system architecture, folder structure, installation/run/test (macOS · Linux · Windows PowerShell/cmd), example in/out, results, limitation, feature improvements. Có link dataset chính thức và hướng dẫn tải Bronze/Silver/Gold từ Google Drive; không nhắc <code>.data_store</code>.</td></tr>
    <tr><td>2</td><td><code>docs/plan/plan_overview/coursework/plan_overview.html</code></td><td>Thêm §8.6 tóm tắt training lifecycle, resume và retraining.</td></tr>
    <tr><td>3</td><td><code>docs/plan/plan_detail/coursework/plan_detail.html</code></td><td>Thêm §10.9 đặc tả chi tiết vòng đời training, artifact layout và acceptance criteria.</td></tr>
    <tr><td>4</td><td><code>docs/description/architecture/adr/coursework/ADR-CW-TRAIN-001-training-lifecycle.md</code></td><td>Lý do chọn một engine dùng chung, checkpoint full-state, retraining tạo run mới, lineage bất biến.</td></tr>
    <tr><td>5</td><td><code>docs/description/audit/coursework/audit-training-lifecycle.md</code></td><td>So sánh AS-IS với TO-BE, bằng chứng test và hạn chế còn lại.</td></tr>
    <tr><td>6</td><td>README của <code>infrastructure/eda|preprocessing|processing</code> (và thư mục con cityscapes/kitti)</td><td>Mô tả trách nhiệm từng tầng dữ liệu.</td></tr>
    <tr><td>7</td><td><code>docs/save_log_agents/coursework/*.md</code></td><td>Bộ log phiên này (01 → 07).</td></tr>
  </tbody>
</table>

<h2>🗺️ Tài liệu nào là nguồn sự thật?</h2>
<ul>
  <li>Thiết kế/roadmap: <code>docs/plan/</code>.</li>
  <li>Kiến trúc và quyết định kỹ thuật: <code>docs/description/architecture/</code> (gồm ADR).</li>
  <li>Hiện trạng và khoảng trống: <code>docs/description/audit/</code>.</li>
  <li>Cách dùng code: <code>src/coursework/README.md</code>.</li>
  <li>Lịch sử phiên làm việc: <code>docs/save_log_agents/</code> (không phải thiết kế).</li>
</ul>

<hr />
<p align="center"><em>Log 07 · Documentation</em></p>
