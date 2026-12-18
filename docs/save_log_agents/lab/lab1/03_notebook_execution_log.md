<h1 align="center">03 · 📓 Notebook Execution Log</h1>

<p align="center">
  <img src="https://img.shields.io/badge/kernel-cv--lab1-16324F?style=flat-square" alt="kernel" />
  <img src="https://img.shields.io/badge/code%20cells-18%2F18-2EA44F?style=flat-square" alt="cells" />
  <img src="https://img.shields.io/badge/errors-0-2EA44F?style=flat-square" alt="errors" />
  <img src="https://img.shields.io/badge/outputs-saved-4B8BBE?style=flat-square" alt="outputs saved" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Dựng notebook chính thức và <strong>thực sự chạy</strong> nó bằng kernel sạch của môi trường, rồi lưu outputs vào chính tệp <code>notebook_lab1.ipynb</code>.</p>

<h2>📦 Cấu trúc notebook</h2>
<table>
  <thead><tr><th>Loại</th><th>Số lượng</th><th>Nội dung</th></tr></thead>
  <tbody>
    <tr><td>Markdown</td><td>10</td><td>Giới thiệu · môi trường · đọc ảnh · xuất định dạng · chuyển màu · crop · resize · vẽ · xuất thành phẩm · kết luận</td></tr>
    <tr><td>Code</td><td>18</td><td>C01–C18: import/config, môi trường, đọc ảnh, chuẩn hóa, xuất lượt 1, bảng + lưới so sánh, chuyển màu, lưới kênh, ROI, tỷ lệ mẫu, mức giữ + neo + duyệt toàn bộ, resize hệ số, ép/fit/cover, canvas, vẽ, xuất lượt 2, đọc lại, tổng hợp</td></tr>
  </tbody>
</table>

<h2>⚙️ Cách chạy</h2>
<ul>
  <li>Công cụ: <code>nbclient.NotebookClient</code> với <code>kernel_name="cv-lab1"</code>, <code>allow_errors=False</code>, <code>timeout=600</code>.</li>
  <li>Resources: thư mục làm việc là <code>src/lab/lab_1/notebook</code>.</li>
  <li>Sau khi chạy: <code>nbformat.validate</code> rồi ghi đè chính notebook chính thức.</li>
</ul>

<h2>📈 Kết quả thực thi</h2>
<ul>
  <li>✅ <strong>18/18</strong> code cell có <code>execution_count</code>.</li>
  <li>✅ <strong>0 error output</strong>.</li>
  <li>🖼️ <strong>11</strong> output ảnh (PNG).</li>
  <li>📊 <strong>13</strong> output bảng HTML.</li>
  <li>💾 Outputs đã lưu trực tiếp vào notebook · mở lại hợp lệ.</li>
</ul>

<h2>🧾 Số liệu trong lượt chạy</h2>
<table>
  <thead><tr><th>Chỉ số</th><th>Giá trị</th></tr></thead>
  <tbody>
    <tr><td>Ảnh nguồn</td><td>PNG · 739 × 415 · RGB</td></tr>
    <tr><td>Khung chọn 16:9</td><td><code>(1, 0, 737, 414)</code> → đích <code>(640, 360)</code></td></tr>
    <tr><td>Tổng kết xuất lượt 1</td><td>27 PASS · 4 SKIP · 5 UNVERIFIED · 0 FAIL</td></tr>
    <tr><td>Tổng kết xuất lượt 2</td><td>26 PASS · 5 SKIP · 5 UNVERIFIED · 0 FAIL</td></tr>
    <tr><td>Thư mục đầu ra</td><td><code>src/lab/lab_1/output/&lt;run_id&gt;/</code> (mỗi lượt một thư mục mới)</td></tr>
  </tbody>
</table>

<h2>🔍 Ghi chú</h2>
<ul>
  <li>Lượt 2 có thêm một SKIP vì ảnh annotated không có alpha, nên biến thể RGBA không áp dụng.</li>
  <li>SKIP/UNVERIFIED là hạn chế thật của codec/môi trường, được ghi lý do thay vì đánh dấu đạt.</li>
</ul>

<hr />
<p align="center"><em>Log 03 · Notebook Execution</em></p>
