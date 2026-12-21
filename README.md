<h1 align="center">👁️ COMPUTER VISION · TOTAL LAB &amp; PRACTICE</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Computer%20Vision-Multi--Track%20Labs-16324F?style=for-the-badge" alt="Computer Vision" />
  <img src="https://img.shields.io/badge/Python-3.10.11-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/OpenCV-5.1.0-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
  <img src="https://img.shields.io/badge/Pillow-12.3.0-8A2BE2?style=for-the-badge" alt="Pillow" />
  <img src="https://img.shields.io/badge/NumPy-2.2.6-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/Matplotlib-3.10.9-11557C?style=for-the-badge" alt="Matplotlib" />
  <img src="https://img.shields.io/badge/PyTorch-Governed-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" />
  <img src="https://img.shields.io/badge/Jupyter-Notebook%20First-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" />
  <img src="https://img.shields.io/badge/pytest-Lab%201%20%C2%B7%2078%20passed-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/Git-main-181717?style=for-the-badge&logo=git&logoColor=white" alt="Git" />
</p>

<p align="center"><strong>Lab 1–4 · Coursework · Presentation · Shared Libraries · Agent Governance</strong></p>

<hr />

<h2>📋 Project overview</h2>

<p>Đây là kho bài tập và thực hành môn <strong>Computer Vision</strong>, tổ chức theo mô hình <strong>đa nhánh (multi-track)</strong>: mỗi khóa học/lab là một thư mục độc lập dưới <code>src/</code>, dùng chung thư viện trong <code>libs/</code>, tài liệu trong <code>docs/</code> và bộ quy tắc cho AI agent trong <code>.agents/</code>.</p>

<p>Thiết kế cốt lõi: <strong>mỗi lab là một package Python tự chứa</strong> với cùng một khung thư mục (<code>config/</code>, <code>src/</code>, <code>notebook/</code>, <code>__tests__/</code>), nhờ vậy một quy trình <em>triển khai – kiểm thử – chạy notebook – nghiệm thu</em> có thể áp dụng lặp lại cho mọi lab.</p>

<p>Trạng thái hiện tại: <strong>Lab 1 đã triển khai đầy đủ và được xác minh</strong>; Lab 2–4 đã có khung thư mục chờ triển khai; <code>coursework</code> đang triển khai bài toán hiểu ngữ cảnh giao thông (semantic segmentation + monocular depth estimation) trên Cityscapes và KITTI.</p>

<hr />

<h2>🎯 Problem statement</h2>

<p>Một khóa Computer Vision trải qua nhiều bài lab và bài tập lớn với stack thay đổi dần (xử lý ảnh cơ bản → hình học → dựng hình annotation → PyTorch). Nếu mỗi lab tự do bố cục, sẽ nảy sinh các vấn đề sau:</p>

<ul>
  <li>🧩 <strong>Không nhất quán.</strong> Mỗi lab một kiểu, khó chạy lại, khó chấm.</li>
  <li>🔁 <strong>Trùng lặp.</strong> Cùng một hàm đọc ảnh xuất hiện nhiều nơi với hành vi khác nhau.</li>
  <li>🧪 <strong>Thiếu bằng chứng.</strong> "Đã chạy được" nhưng không có test hay output thực tế.</li>
  <li>🗃️ <strong>Dữ liệu lẫn mã nguồn.</strong> Ảnh gốc bị ghi đè, output rơi vào cây code.</li>
  <li>🤖 <strong>AI agent viết mã tùy tiện.</strong> Không có quy tắc chung cho naming, commit, báo cáo, logging.</li>
  <li>📓 <strong>Notebook lệch kết quả.</strong> Notebook chạy một lần rồi không tái tạo được.</li>
</ul>

<p><strong>Giải pháp:</strong> một kiến trúc chuẩn hóa (layout đồng nhất), tách bạch dữ liệu/mã/kết quả, quy ước tài liệu và quy tắc cho agent, cùng pipeline kiểm thử bắt buộc chạy notebook thật bằng kernel sạch.</p>

<hr />

<h2>✨ Main features</h2>

<table>
  <thead>
    <tr><th>#</th><th>Thành phần</th><th>Mô tả</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>🧪 <strong>Lab 1 · Xử lý ảnh cơ bản</strong></td><td>Đọc/hiển thị ảnh, xuất đa định dạng, Gray/HSV/CIELAB, crop theo tỷ lệ, resize, vẽ hình &amp; chữ, xuất thành phẩm. <strong>Đã hoàn thành</strong> (78 test, notebook 18/18 cells).</td></tr>
    <tr><td>2</td><td>📚 Lab 2–4</td><td>Khung package sẵn sàng (<code>config/</code>, <code>src/</code>, <code>notebook/</code>, <code>__tests__/</code>) chờ triển khai từng chủ đề.</td></tr>
    <tr><td>3</td><td>🎓 <code>coursework</code></td><td>Bài tập lớn: hiểu ngữ cảnh giao thông qua phân đoạn ngữ nghĩa và ước lượng độ sâu đơn mắt (Cityscapes + KITTI, kiến trúc Medallion &amp; Clean Architecture).</td></tr>
    <tr><td>4</td><td>🎤 <code>presentation</code></td><td>Tài liệu và phần trình bày của khóa học.</td></tr>
    <tr><td>5</td><td>📦 <code>libs/shared</code></td><td>Thư viện dùng chung giữa các lab.</td></tr>
    <tr><td>6</td><td>🤖 <code>.agents</code> governance</td><td>Rules cho AI agent: CV data integrity, PyTorch, logging/checkpoint, naming, commit, MD convention, results reporting + templates.</td></tr>
    <tr><td>7</td><td>📖 <code>docs</code></td><td>Plan overview/detail, architecture rules, working rules, test-writing rules, bug log, agent signatures.</td></tr>
    <tr><td>8</td><td>⚙️ <code>venv</code></td><td>Môi trường ảo Python 3.10.11 chứa toàn bộ dependency, kernel <code>cv-lab1</code>.</td></tr>
  </tbody>
</table>

<hr />

<h2>🏗️ System architecture</h2>

<p>Ba tầng độc lập: <strong>tài liệu/quy tắc</strong> (con người + AI), <strong>mã nguồn theo khóa/lab</strong>, <strong>hạ tầng chạy</strong> (môi trường, dữ liệu, kết quả).</p>

<pre><code>COMPUTER_VISION/TOTAL_LAB&amp;PRACTICE_COMPUTER_VISION
│
├── governance ── .agents · docs/rule_for_human&amp;AI ── quy tắc cho người + AI
│
├── src/
│   ├── lab/lab_1 ── package tự chứa ── IMPLEMENTED
│   │     config ──► src ──► notebook ──► __tests__
│   │     output/ ── kết quả sinh ra (không commit)
│   ├── lab/lab_2 … lab_4 ── cùng khung ── SCAFFOLDED
│   ├── coursework ── bài tập lớn
│   └── presentation ── trình bày
│
├── libs/shared ── thư viện dùng chung
├── tests/ ── kiểm thử cấp repo
│
├── .data/ ── dữ liệu gốc (chỉ đọc) ── lab1/computer_vision_image.png
└── venv/ ── Python 3.10.11 · OpenCV · Pillow · NumPy · Matplotlib · Jupyter · pytest</code></pre>

<p><strong>Nguyên tắc kiến trúc:</strong></p>
<ul>
  <li>🔒 <strong>Ba vùng tách biệt:</strong> dữ liệu gốc (<code>.data</code>) chỉ đọc · mã nguồn (<code>src</code>) · kết quả (<code>src/lab/lab_1/output</code>).</li>
  <li>📦 <strong>Package tự chứa:</strong> mỗi lab có <code>__init__.py</code> riêng, import qua tiền tố <code>lab_N</code>, không import chéo giữa lab.</li>
  <li>🧠 <strong>Notebook điều phối:</strong> phép toán cốt lõi hiện trực tiếp trong notebook, logic phức tạp gom vào module nhỏ.</li>
  <li>✅ <strong>Bằng chứng thực thi:</strong> kết luận chỉ dựa trên test/output chạy thật, không viết tay kết quả.</li>
</ul>

<hr />

<h2>📁 Folder structure</h2>

<pre><code>TOTAL_LAB&amp;PRACTICE_COMPUTER_VISION/
├── README.md                          📖 Tài liệu này
├── .gitignore
├── .env · .env.example
│
├── .agents/                           🤖 Quy tắc &amp; template cho AI agent
│   ├── README.md · SIGNATURE.md
│   ├── rules/
│   │   ├── AGENT_AI.md
│   │   ├── CODEBASE_AUDIT.md
│   │   ├── COMMIT_CONVENTION.md
│   │   ├── COMPUTER_VISION_RULES.md
│   │   ├── LOGGING_CHECKPOINT_RULES.md
│   │   ├── MD_CONVENTION.md
│   │   ├── NAMING_CONVENTION.md
│   │   ├── NOTEBOOK_HEADER_CONVENTION.md
│   │   ├── PYTORCH_FRAMEWORK_RULES.md
│   │   └── RESULTS_REPORTING.md
│   └── templates/
│       ├── BUG_TEMPLATE.md · CODEBASE_AUDIT_TEMPLATE.md
│       ├── CREATE_FOLDER_STRUCTURE_TEMPLATE.md
│       ├── EXPERIMENT_TEMPLATE.md · MULTI_MD_TO_HTML_REPORT_SKILL_TEMPLATE.md
│       ├── PHASE_DOC_TEMPLATE.md · PROGRESS_STATUS_TEMPLATE.md
│       ├── PROJECT_ROADMAP_TEMPLATE.md · REFERENCE_TEMPLATE.md
│       └── SMOKE_TEST_CHECKLIST.md
│
├── .claude/ · .codex/ · .cursor/ · .gemini/   🔌 Cấu hình &amp; skill cho từng AI CLI
│   ├── settings.json / config.toml
│   ├── commands/ (monitor-ci)
│   └── skills/ (nx-workspace, nx-generate, nx-plugins, nx-run-tasks, link-workspace-packages, monitor-ci)
│
├── docs/                              📚 Tài liệu dự án
│   ├── agent-signatures/CURSOR_AGENT_ACKNOWLEDGEMENT.md
│   ├── bugs/.gitkeep
│   ├── description/architecture/README.md · architecture/adr/README.md
│   ├── plan/
│   │   ├── plan_before_process/.gitkeep
│   │   ├── plan_detail/lab/lab1/plan_detail_lab1.md
│   │   └── plan_overview/lab/lab1/plan_overview_lab1.md
│   └── rule_for_human&amp;AI/
│       ├── architecture_rule/architecture_rule.md
│       ├── architecture_rule/flow_to_code_architecture.md
│       ├── rule_code/rule_code.md
│       ├── rule_for_agent_write_test_case/workflow&amp;rule_to_write&amp;run_test_case.md
│       └── working_rule_between_human&amp;Agent/working_rule.md
│
├── src/
│   ├── README.md
│   ├── lab/
│   │   ├── README.md · commons/ · __tests__/
│   │   ├── lab_1/                     ✅ ĐÃ TRIỂN KHAI
│   │   │   ├── README.md
│   │   │   ├── __init__.py
│   │   │   ├── config/
│   │   │   │   ├── paths.py · settings.py · __init__.py
│   │   │   │   └── __tests__/test_config.py
│   │   │   ├── src/
│   │   │   │   ├── export.py · figures.py
│   │   │   │   ├── processing/ (pixels.py · geometry.py · drawing.py)
│   │   │   │   ├── html_visualize/ (tables.py · theme.css)
│   │   │   │   └── __tests__/ (test_pixels · test_geometry · test_drawing · test_export · test_visuals)
│   │   │   ├── notebook/
│   │   │   │   ├── notebook_lab1.ipynb
│   │   │   │   └── __tests__/ (test_notebook.py · test_run_notebook.py)
│   │   │   └── __tests__/test_lab1_flow.py
│   │   ├── lab_2/ · lab_3/ · lab_4/   🧩 Khung chờ triển khai
│   │   └── commons/
│   ├── coursework/                   🎓 Bài tập lớn
│   │   ├── commons/ · notebook/ · __tests__/ · scripts/
│   │   ├── data/                     💾 Medallion dataset (không commit)
│   │   └── src/coursework_cv/
│   │       ├── domain/ · application/ · infrastructure/ · presentation/
│   └── presentation/                 🎤 Trình bày
│       ├── README.md · commons/
│       └── __tests__/
│
├── libs/                             📦 Thư viện dùng chung
│   ├── README.md
│   └── shared/ (README.md · __tests__/)
│
├── tests/                            🧪 Kiểm thử cấp repo
│   └── README.md
│
├── .data/                            🗃️ Dữ liệu gốc (chỉ đọc, không commit)
│   └── lab/lab1/computer_vision_image.png
│
├── src/lab/lab_1/output/             📤 Kết quả sinh ra (không commit)
│   └── &lt;run_id&gt;/ (normalized.* · annotated.* · canvas.png …)
│
└── venv/                             ⚙️ Python 3.10.11 + dependencies + kernel cv-lab1</code></pre>

<p><strong>Markdown file tree (các tài liệu chính):</strong></p>
<pre><code>docs/plan/plan_overview/lab/lab1/plan_overview_lab1.md
docs/plan/plan_detail/lab/lab1/plan_detail_lab1.md
docs/rule_for_human&amp;AI/architecture_rule/architecture_rule.md
docs/rule_for_human&amp;AI/architecture_rule/flow_to_code_architecture.md
docs/rule_for_human&amp;AI/rule_code/rule_code.md
docs/rule_for_human&amp;AI/rule_for_agent_write_test_case/workflow&amp;rule_to_write&amp;run_test_case.md
docs/rule_for_human&amp;AI/working_rule_between_human&amp;Agent/working_rule.md
.agents/rules/*.md
.agents/templates/*.md</code></pre>

<hr />

<h2>⚙️ Installation / Run / Test</h2>

<h3>1 · Kích hoạt môi trường</h3>
<pre><code class="language-bash">ROOT='/Users/voanhnhat-ticoder-coder/Documents/COMPUTER_VISION/TOTAL_LAB&amp;PRACTICE_COMPUTER_VISION'
cd "$ROOT"
source venv/bin/activate
python3 --version        # 3.10.11</code></pre>

<blockquote>⚠️ Dấu <code>&amp;</code> trong tên thư mục là ký tự đặc biệt của shell — luôn đặt đường dẫn trong dấu nháy.</blockquote>

<h3>2 · Cài dependency (nếu môi trường mới)</h3>
<pre><code class="language-bash">python3 -m pip install opencv-python Pillow numpy matplotlib jupyterlab ipykernel pytest nbformat nbclient
python3 -m ipykernel install --user --name cv-lab1 --display-name "Python 3 (CV Lab 1)"</code></pre>

<h3>3 · Chạy notebook Lab 1</h3>
<pre><code class="language-bash">cd "$ROOT"
jupyter lab
# mở src/lab/lab_1/notebook/notebook_lab1.ipynb
# chọn kernel "Python 3 (CV Lab 1)"
# Kernel ▸ Restart Kernel and Run All Cells</code></pre>

<h3>4 · Chạy test</h3>
<pre><code class="language-bash">cd "$ROOT/src/lab"
python3 -m pytest -q --import-mode=importlib lab_1/config/__tests__ lab_1/src/__tests__ lab_1/notebook/__tests__ lab_1/__tests__</code></pre>

<hr />

<h2>🔁 Example in-out</h2>

<table>
  <thead>
    <tr><th>Thành phần</th><th>Input</th><th>Output</th></tr>
  </thead>
  <tbody>
    <tr><td>Lab 1 · đọc ảnh</td><td><code>.data/lab/lab1/computer_vision_image.png</code></td><td>PNG · RGB · 739 × 415 · uint8 · 3 kênh</td></tr>
    <tr><td>Lab 1 · xuất ảnh</td><td>RGB chuẩn hóa</td><td><code>src/lab/lab_1/output/&lt;run_id&gt;/normalized.*</code> · 27 PASS · 0 FAIL</td></tr>
    <tr><td>Lab 1 · notebook</td><td><code>notebook_lab1.ipynb</code></td><td>18/18 code cells · 0 lỗi · 11 hình · 13 bảng HTML</td></tr>
    <tr><td>Lab 1 · test</td><td>pytest 4 thư mục <code>__tests__</code></td><td><strong>78 passed</strong></td></tr>
    <tr><td>Lab 2–4</td><td>Khung thư mục</td><td>README + <code>.gitkeep</code> chờ triển khai</td></tr>
    <tr><td>Coursework</td><td>Traffic scene understanding (segmentation + depth)</td><td>Bronze và protected split đã có; EDA train-only Cityscapes và KITTI đã chạy. Xem <a href="src/coursework/README.md">README coursework</a>.</td></tr>
  </tbody>
</table>

<hr />

<h2>📈 Results</h2>

<ul>
  <li>✅ <strong>Lab 1 hoàn thành và xác minh:</strong> 78/78 test pytest đạt; notebook chạy sạch từ kernel mới.</li>
  <li>✅ <strong>Kiến trúc đồng nhất:</strong> 4 lab dùng chung một khung package, dễ mở rộng.</li>
  <li>✅ <strong>Dữ liệu toàn vẹn:</strong> ảnh nguồn Lab 1 không đổi (SHA-256 giữ nguyên); output tách khỏi mã nguồn.</li>
  <li>✅ <strong>Coursework EDA:</strong> Cityscapes official train 2.975 cặp, hai notebook ảnh/nhãn; KITTI coursework train 7.976 cặp, một notebook depth. Xem <a href="src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v3-20261221/report.html">report Cityscapes</a> và <a href="src/coursework/artifacts/data_reports/kitti/kitti-coursework-train-full53-v1-20261221/report.html">report KITTI</a> trên máy có artifacts.</li>
  <li>✅ <strong>Governance đầy đủ:</strong> rules + templates cho agent trong <code>.agents</code>, tài liệu quy trình trong <code>docs/rule_for_human&amp;AI</code>.</li>
  <li>✅ <strong>Môi trường tái lập:</strong> <code>venv</code> Python 3.10.11, OpenCV 5.1.0, Pillow 12.3.0, NumPy 2.2.6, Matplotlib 3.10.9.</li>
</ul>

<hr />

<h2>🚧 Limitation</h2>

<ul>
  <li>🧩 Lab 2–4, <code>presentation</code>, <code>libs/shared</code> mới có khung thư mục (README + <code>.gitkeep</code>), chưa có mã triển khai.</li>
  <li>🎓 <code>coursework</code> đã hoàn tất EDA mô tả trên train của cả Cityscapes và KITTI; preprocessing, processing, huấn luyện mô hình thực và đánh giá test chưa chạy. EDA Cityscapes official train có 893 mẫu được gán coursework test, nên thống kê mô tả này không dùng để fit hoặc tuning mô hình coursework. Artifacts nằm ngoài Git và phải chia sẻ riêng.</li>
  <li>📦 <code>libs/shared</code> chưa có module dùng chung thực tế.</li>
  <li>🐍 Chỉ mới xác minh trên macOS (darwin) với Python 3.10.11; chưa kiểm trên Linux/Windows.</li>
  <li>💾 Một số codec ảnh thiếu bộ ghi trong môi trường (<code>.heic</code>, <code>.heif</code>, <code>.jxl</code>, <code>.exr</code>) → ghi nhận SKIP thay vì đạt.</li>
</ul>

<hr />

<h2>🚀 Feature improvements</h2>

<ul>
  <li>📚 Triển khai Lab 2–4 theo cùng khung của Lab 1 (config → src → notebook → tests).</li>
  <li>🧠 Hoàn thiện pipeline segmentation + depth estimation trong <code>coursework</code> (Cityscapes &amp; KITTI) theo các work package của Plan Detail.</li>
  <li>📦 Đưa các tiện ích lặp lại (đọc ảnh, bảng HTML, đo sai số) vào <code>libs/shared</code> để dùng chung.</li>
  <li>⚙️ Thêm CI (GitHub Actions) chạy pytest + kiểm tra notebook trên mọi lab.</li>
  <li>🧪 Bổ sung test cấp repo trong <code>tests/</code> cho toàn bộ source tree.</li>
  <li>📄 Chuẩn hóa <code>README.md</code> cho từng lab và từng thư mục con theo mẫu tài liệu này.</li>
</ul>

<hr />

<p align="center"><em>Computer Vision · TOTAL LAB &amp; PRACTICE · 2026</em></p>
