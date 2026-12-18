<h1 align="center">🧪 lab_1 / __tests__</h1>

<p align="center">
  <img src="https://img.shields.io/badge/pytest-2%20passed-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/integration-cross--module-4B8BBE?style=flat-square" alt="integration" />
  <img src="https://img.shields.io/badge/sha256-source%20integrity-2EA44F?style=flat-square" alt="sha256" />
</p>

<hr />

<h2>🎯 Nhóm test này kiểm tra gì?</h2>
<p>Kiểm thử <strong>xuyên suốt</strong> toàn bộ pipeline của Lab 1 với một ảnh nhỏ tạo trong bộ nhớ (320 × 240), xác nhận các module phối hợp đúng và ảnh nguồn không bị thay đổi.</p>

<h2>📦 Chứa gì?</h2>
<table>
  <thead><tr><th>Tệp</th><th>Số test</th><th>Phạm vi</th></tr></thead>
  <tbody>
    <tr><td><code>test_lab1_flow.py</code></td><td>2</td><td>Chuẩn hóa → xuất lượt 1 → cắt 16:9 → resize 640 × 360 → vẽ → xuất lượt 2 → đọc lại khớp tuyệt đối; tên tệp hai lượt tách biệt; mảng gốc không đổi; không ghi ngoài thư mục tạm. Test thứ hai xác minh SHA-256 ảnh nguồn không đổi sau khi xử lý.</td></tr>
  </tbody>
</table>

<h2>▶️ Cách chạy</h2>
<pre><code class="language-bash">cd "/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&amp;PRACTICE_COMPUTER_VISION/src/lab"
python3 -m pytest -q --import-mode=importlib lab_1/__tests__</code></pre>

<h2>🔍 Nguyên tắc</h2>
<ul>
  <li>Kiểm tra tích hợp, không lặp lại chi tiết unit test.</li>
  <li>Dùng ảnh tổng hợp trong bộ nhớ; chỉ test toàn vẹn mới chạm ảnh nguồn thật (và chỉ đọc).</li>
  <li>Khẳng định cả hành vi lẫn giới hạn ghi tệp.</li>
</ul>

<hr />
<p align="center"><em>Lab 1 · integration tests</em></p>
