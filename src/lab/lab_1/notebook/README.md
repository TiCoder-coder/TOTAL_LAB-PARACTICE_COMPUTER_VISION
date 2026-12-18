<h1 align="center">📓 lab_1 / notebook</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white" alt="Jupyter" />
  <img src="https://img.shields.io/badge/kernel-cv--lab1-16324F?style=flat-square" alt="kernel" />
  <img src="https://img.shields.io/badge/cells-10%20MD%20%2B%2018%20code-4B8BBE?style=flat-square" alt="cells" />
  <img src="https://img.shields.io/badge/executed-0%20errors-2EA44F?style=flat-square" alt="executed" />
</p>

<hr />

<h2>🎯 Tầng này làm gì?</h2>
<p>Chứa <strong>notebook chính thức</strong> của Lab 1: kịch bản P00–P08 chạy từ đầu đến cuối, trình bày bằng chứng trực quan (ảnh, lưới so sánh, bảng HTML) và nhận xét dựa trên số đo thật.</p>

<h2>📦 Chứa gì?</h2>
<table>
  <thead><tr><th>Tệp</th><th>Nội dung</th></tr></thead>
  <tbody>
    <tr><td><code>notebook_lab1.ipynb</code></td><td>28 cell (10 Markdown + 18 code), đã lưu execution outputs. Thứ tự: giới thiệu → môi trường → đọc ảnh → xuất định dạng → chuyển màu → crop → resize → vẽ → xuất thành phẩm → tổng kết → kết luận.</td></tr>
    <tr><td><code>__tests__/</code></td><td><code>test_notebook.py</code> (9 test cấu trúc) và <code>test_run_notebook.py</code> (1 test chạy kernel sạch).</td></tr>
  </tbody>
</table>

<h2>▶️ Cách chạy</h2>
<pre><code class="language-bash">cd "/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&amp;PRACTICE_COMPUTER_VISION"
source venv/bin/activate
jupyter lab</code></pre>
<p>Mở <code>notebook_lab1.ipynb</code>, chọn kernel <strong>Python 3 (CV Lab 1)</strong>, rồi <em>Restart Kernel and Run All Cells</em>. Mỗi lượt chạy tạo một thư mục mới trong <code>src/lab/lab_1/output/&lt;run_id&gt;/</code>.</p>

<h2>🔍 Cách đọc kết quả</h2>
<ul>
  <li><strong>PASS</strong> — ghi được, đọc lại được và đạt kiểm tra.</li>
  <li><strong>SKIP</strong> — thiếu bộ ghi hoặc ngoài phạm vi hỗ trợ (có lý do).</li>
  <li><strong>FAIL</strong> — có bộ ghi nhưng ghi lỗi hoặc kết quả sai.</li>
  <li><strong>UNVERIFIED</strong> — có tệp nhưng chưa xác minh được đầy đủ.</li>
</ul>

<hr />
<p align="center"><em>Lab 1 · notebook</em></p>
