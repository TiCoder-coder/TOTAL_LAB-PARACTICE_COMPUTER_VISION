<h1 align="center">02 · 🗃️ Data Pipeline Log</h1>

<p align="center">
  <img src="https://img.shields.io/badge/KITTI-9%2C970%20samples-16324F?style=flat-square" alt="KITTI" />
  <img src="https://img.shields.io/badge/Cityscapes-4%2C500%20samples-2EA44F?style=flat-square" alt="Cityscapes" />
  <img src="https://img.shields.io/badge/split-80%3A20-4B8BBE?style=flat-square" alt="split" />
</p>

<hr />

<h2>🎯 Mục tiêu</h2>
<p>Ghi lại các thao tác dữ liệu đã thực thi: kiểm tra Bronze, tối ưu dung lượng, chuyển phần dư vào <code>.data_store</code>, dựng lại manifest và verify split.</p>

<h2>📦 KITTI</h2>
<table>
  <thead><tr><th>#</th><th>Thao tác</th><th>Kết quả</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Kiểm tra cấu trúc <code>raw/</code></td><td>151 drives, 47,889 RGB <code>image_02</code>, 46,375 depth frames</td></tr>
    <tr><td>2</td><td>Giải thích depth ground truth</td><td><code>uint16</code> sparse projection, mét = pixel / 256, ~19.5% pixel khác 0 → ảnh hiển thị đen là bình thường</td></tr>
    <tr><td>3</td><td>Dọn các thư mục không cần (oxts, velodyne_points, …)</td><td>Chỉ giữ <code>image_02</code>, depth, calibration cần thiết</td></tr>
    <tr><td>4</td><td>Tối ưu dung lượng theo yêu cầu owner</td><td>Giữ 29 train drives (7,976) + 12 test drives (1,994) = <strong>9,970 samples</strong>, 41 drives, ~11 GB</td></tr>
    <tr><td>5</td><td>Chuyển 110 drives dư vào <code>.data_store/coursework/kitti/</code></td><td>Không xoá vĩnh viễn; có thể khôi phục</td></tr>
    <tr><td>6</td><td>Dựng lại inventory/audit/split (seed 42)</td><td><code>verify-split</code> pass 8/8</td></tr>
  </tbody>
</table>

<h2>📦 Cityscapes</h2>
<table>
  <thead><tr><th>#</th><th>Thao tác</th><th>Kết quả</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Giải nén <code>camera_trainvaltest.zip</code>, <code>gtFine_trainvaltest.zip</code>, <code>leftImg8bit_trainvaltest.zip</code></td><td>Bronze <code>raw/</code> có camera, gtFine, leftImg8bit</td></tr>
    <tr><td>2</td><td>Giải thích label</td><td><code>gtFine_labelIds.png</code>: uint8 class index 0..33; <code>test/</code> chỉ có dummy label</td></tr>
    <tr><td>3</td><td>Chuyển <code>camera/</code> vào <code>.data_store</code></td><td>Chưa cần cho segmentation</td></tr>
    <tr><td>4</td><td>Chuyển <code>val/</code> vào <code>.data_store</code></td><td>Chỉ dùng train + test theo split 80:20</td></tr>
    <tr><td>5</td><td>Chạy acquire/inventory/audit/split/verify-split</td><td><strong>4,500 samples</strong>: 3,607 train / 893 test, verify pass</td></tr>
  </tbody>
</table>

<h2>📐 Chính sách split</h2>
<ul>
  <li>Group-aware: Cityscapes theo <code>city</code>, KITTI theo <code>drive</code>; cụm trùng lặp giữ nguyên.</li>
  <li>Deterministic: seed 42, sắp xếp theo SHA-256 digest.</li>
  <li>Test cô lập tại Bronze; không vào Silver/Gold/EDA/training/tuning.</li>
  <li>Không có validation top-level: validation nằm trong 80% train pool.</li>
</ul>

<hr />
<p align="center"><em>Log 02 · Data Pipeline</em></p>
