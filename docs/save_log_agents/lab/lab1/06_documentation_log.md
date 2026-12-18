<h1 align="center">06 · 📖 Documentation Log</h1>

<p align="center">
  <img src="https://img.shields.io/badge/style-HTML%20%2B%20icons-16324F?style=flat-square" alt="style" />
  <img src="https://img.shields.io/badge/language-Vietnamese-4B8BBE?style=flat-square" alt="language" />
  <img src="https://img.shields.io/badge/evidence-from%20real%20runs-2EA44F?style=flat-square" alt="evidence" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Ghi lại các tài liệu đã viết trong phiên sau khi hoàn thành code, cùng phong cách HTML + icon + badge và số liệu lấy từ lần chạy thật.</p>

<h2>📦 Tài liệu đã tạo</h2>
<table>
  <thead><tr><th>Tệp</th><th>Mô tả</th></tr></thead>
  <tbody>
    <tr><td><code>README.md</code> (root)</td><td>Tổng quan toàn repo: kiến trúc đa nhánh, cây thư mục đầy đủ, cài đặt/chạy/test, kết quả, hạn chế, hướng phát triển.</td></tr>
    <tr><td><code>src/lab/lab_1/README.md</code></td><td>Tổng quan Lab 1: vấn đề, chức năng, kiến trúc, cây tệp, ví dụ in-out, kết quả, hạn chế.</td></tr>
    <tr><td><code>src/lab/lab_1/config/README.md</code></td><td>Tầng cấu hình: đường dẫn, tham số, 12 test.</td></tr>
    <tr><td><code>src/lab/lab_1/src/README.md</code></td><td>Tầng xử lý: trách nhiệm từng module, quy ước dữ liệu, 54 test.</td></tr>
    <tr><td><code>src/lab/lab_1/notebook/README.md</code></td><td>Tầng notebook: cấu trúc 28 cell, cách chạy, cách đọc trạng thái.</td></tr>
    <tr><td><code>src/lab/lab_1/__tests__/README.md</code></td><td>Integration test đầu-cuối + toàn vẹn ảnh nguồn.</td></tr>
    <tr><td><code>src/lab/lab_1/config/__tests__/README.md</code></td><td>Phạm vi 12 test cấu hình.</td></tr>
    <tr><td><code>src/lab/lab_1/src/__tests__/README.md</code></td><td>Bảng 5 tệp test (54 test) kèm phạm vi.</td></tr>
    <tr><td><code>src/lab/lab_1/notebook/__tests__/README.md</code></td><td>Phân biệt test cấu trúc (9) và chạy thật (1).</td></tr>
    <tr><td><code>docs/description/architecture/adr/lab/lab1/architecture_lab1.md</code></td><td>Kiến trúc as-built: nguyên tắc, ranh giới package, trách nhiệm module, luồng dữ liệu, quy ước dữ liệu, kiểm thử, quyết định, hạn chế.</td></tr>
    <tr><td><code>docs/save_log_agents/lab/lab1/*.md</code></td><td>Bộ log phiên này (README + 01–06).</td></tr>
  </tbody>
</table>

<h2>🔍 Nguyên tắc viết tài liệu</h2>
<ul>
  <li>Không bịa số liệu: mọi con số (78 test, 18/18 cell, 27/4/5/0, SHA-256) lấy từ lần chạy thật.</li>
  <li>Phân biệt rõ trạng thái thật: đã triển khai, đã kiểm thử, chưa xác minh, bị chặn.</li>
  <li>Không đụng vào các tệp plan (<code>plan_overview_lab1.md</code>, <code>plan_detail_lab1.md</code>).</li>
  <li>Giữ phần README cũ còn đúng; chỉ thay thế các README rỗng.</li>
</ul>

<hr />
<p align="center"><em>Log 06 · Documentation</em></p>
