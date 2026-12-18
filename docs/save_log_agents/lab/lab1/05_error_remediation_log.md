<h1 align="center">05 · 🛠️ Error &amp; Remediation Log</h1>

<p align="center">
  <img src="https://img.shields.io/badge/discovered-6-8A5A00?style=flat-square" alt="discovered" />
  <img src="https://img.shields.io/badge/resolved-6-2EA44F?style=flat-square" alt="resolved" />
  <img src="https://img.shields.io/badge/remaining%20limitations-codec-B91C1C?style=flat-square" alt="limitations" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Ghi trung thực các lỗi gặp phải trong phiên, phân biệt <strong>nguyên nhân đã xác nhận</strong> với giả thuyết, và cách sửa tối thiểu.</p>

<h2>📦 Nhật ký lỗi</h2>
<table>
  <thead><tr><th>#</th><th>Loại</th><th>Triệu chứng</th><th>Nguyên nhân xác nhận</th><th>Cách sửa</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Test</td><td><code>test_output_root_env_override</code> fail: <code>ModuleNotFoundError: lab_1</code></td><td>Subprocess chạy với cwd = <code>src</code> (parents[1]) không chứa package</td><td>Dùng <code>parents[0]</code> = <code>src/lab</code></td></tr>
    <tr><td>2</td><td>Test</td><td><code>test_bgr_red_becomes_rgb_red</code> fail</td><td>Test kỳ vọng sai: BGR <code>(255, 0, 0)</code> là xanh lam, không phải đỏ</td><td>Sửa test dùng kênh 3 (<code>raw[:, :, 2] = 255</code>)</td></tr>
    <tr><td>3</td><td>Test</td><td>JPEG/WebP trên ảnh nhiễu ngẫu nhiên bị FAIL do MAE lớn</td><td>Nhiễu ngẫu nhiên cực khó nén; đây là hành vi đúng của codec</td><td>Dùng ảnh gradient mượt để kiểm tra lossy</td></tr>
    <tr><td>4</td><td>Implementation</td><td>Bảng trạng thái xuất ảnh có MAE sai cho PGM/PFM</td><td><code>verify_image</code> chuyển mode <code>L</code>/<code>F</code> sang RGB trước khi so</td><td>Giữ mode gốc, so sánh theo từng loại (xám ↔ xám)</td></tr>
    <tr><td>5</td><td>Implementation</td><td>PBM/XBM báo FAIL</td><td>Pillow dither khi chuyển sang 1-bit; so nhị phân với ảnh xám 8-bit là không công bằng</td><td>Tắt dither; so với ảnh xám đã ngưỡng hóa</td></tr>
    <tr><td>6</td><td>Test</td><td><code>test_end_to_end_flow</code> fail ở so sánh danh sách</td><td><code>list &gt;= list</code> so theo thứ tự chữ, không phải quan hệ tập con</td><td>Đổi sang kiểm tra set <code>{...} &lt;= names</code></td></tr>
  </tbody>
</table>

<h2>🚧 Hạn chế còn lại (không phải lỗi code)</h2>
<ul>
  <li>Codec thiếu bộ ghi trong môi trường: <code>.heic</code>, <code>.heif</code>, <code>.jxl</code>, <code>.exr</code> → SKIP.</li>
  <li>Ghi được nhưng Pillow không đọc lại: <code>.pam</code>, <code>.hdr</code>, <code>.pic</code> → UNVERIFIED.</li>
  <li>Bộ ghi icon buộc đổi kích thước/mode: <code>.ico</code>, <code>.icns</code> → UNVERIFIED.</li>
  <li>Chỉ xác minh trên macOS · Python 3.10.11.</li>
</ul>

<h2>🔍 Bài học</h2>
<ul>
  <li>Test có thể sai trước khi code sai: luôn đọc thông điệp lỗi thật trước khi sửa implementation.</li>
  <li>Một tệp ghi được không có nghĩa là xác minh được: tách rõ PASS / SKIP / FAIL / UNVERIFIED.</li>
</ul>

<hr />
<p align="center"><em>Log 05 · Error &amp; Remediation</em></p>
