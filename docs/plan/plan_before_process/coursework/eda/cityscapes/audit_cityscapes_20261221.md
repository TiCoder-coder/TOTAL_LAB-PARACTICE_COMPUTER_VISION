# Cityscapes — Audit dữ liệu train và environment

- **Motivation/Background**: Chuẩn bị EDA Cityscapes cho Viên, sau khi dữ liệu đã được đưa vào workspace.
- **Purpose**: Xác minh input, environment và các khác biệt về phạm vi trước khi duyệt plan.
- **Overview Pipeline**: Đọc rules và source → kiểm kê train → kiểm tra PNG/JSON → đối chiếu metadata manifest → kiểm tra environment.
- **Detailed Plan**: Phạm vi; bằng chứng dữ liệu; environment; phát hiện; giới hạn và điều kiện triển khai.
- **References**: [Plan](plan_cityscapes_eda_v1.md), [coursework README](../../../../../../src/coursework/README.md), [architecture](../../../../../rule_for_human&AI/architecture_rule/architecture_rule.md).
- **Created**: 2026-12-21T16:56:46+07:00
- **Last Updated**: 2026-12-21T17:41:21+07:00

---

[STATUS: COMPLETED] Audit hoàn tất; owner đã xác nhận EDA hai thư mục official train.

## 1. Phạm vi và phương pháp

Audit bởi Codex cho Viên ngày 2026-12-21, tại branch `coursework.EDA.v1.Vien21122026`, HEAD `4bf61ea`. Working tree sạch trước audit. Chỉ đọc nội dung ảnh và annotation từ [ảnh train](../../../../../../src/coursework/data/bronze/cityscapes/raw/leftImg8bit/train/) và [gtFine train](../../../../../../src/coursework/data/bronze/cityscapes/raw/gtFine/train/).

Kiểm kê bằng pathlib; ghép basename theo suffix chuẩn; kiểm tra tất cả PNG bằng `PIL.Image.open(...).verify()`; JSON được parse và kiểm tra kích thước cùng trường `objects`. SHA-256 được tính cho từng file đọc; size và mtime trước/sau được so sánh. Metadata hai manifest được dùng để làm rõ phạm vi, không mở ảnh từ raw test.

## 2. Bằng chứng dữ liệu thực tế

| Hạng mục | Kết quả |
|---|---:|
| PNG ảnh train, tính cả bản sao | 2.976 |
| Ảnh đúng suffix `_leftImg8bit.png` | 2.975 |
| Label `_gtFine_labelIds.png` | 2.975 |
| Color / instanceIds / polygons | 2.975 mỗi loại |
| Cặp ảnh–label hợp lệ theo tên | 2.975 |
| Ảnh chuẩn thiếu label / label thiếu ảnh | 0 / 0 |
| Thành phố | 18 |
| File dữ liệu đã kiểm tra, bỏ `.DS_Store` | 14.876 |
| Tổng byte đọc | 7.594.998.430 |
| Lỗi PNG verify / JSON schema tối thiểu | 0 |
| File đổi size hoặc mtime trong audit | 0 |

Tất cả PNG có kích thước 2048×1024. Mode: RGB cho ảnh, L cho labelIds, RGBA cho color, I;16 cho instanceIds. Đây là kiểm tra cấu trúc PNG và header, chưa phải xác nhận giải mã toàn bộ pixel hay phân bố label ID.

| Thành phố | Cặp hợp lệ | Thành phố | Cặp hợp lệ |
|---|---:|---|---:|
| aachen | 174 | bochum | 96 |
| bremen | 316 | cologne | 154 |
| darmstadt | 85 | dusseldorf | 221 |
| erfurt | 109 | hamburg | 248 |
| hanover | 196 | jena | 119 |
| krefeld | 99 | monchengladbach | 94 |
| strasbourg | 365 | stuttgart | 196 |
| tubingen | 144 | ulm | 95 |
| weimar | 142 | zurich | 122 |

Ảnh dư: [hamburg_000000_100300_leftImg8bit(1).png](../../../../../../src/coursework/data/bronze/cityscapes/raw/leftImg8bit/train/hamburg/hamburg_000000_100300_leftImg8bit%281%29.png). SHA-256 của bản dư trùng ảnh gốc. Đề xuất giữ nguyên file và ghi exclusion `duplicate_noncanonical_filename` trong report EDA.

Digest inventory audit: `2604bd19ab85d99e4faec22b23c90de2e00fe492ce0a8b316d7b72d6bee58045`. Công thức: SHA-256 của chuỗi các dòng `path<TAB>size<TAB>mtime_ns<TAB>sha256`, theo thứ tự sorted path của cây ảnh train rồi cây gtFine train; path tương đối repo, bỏ `.DS_Store`, nối bằng newline. Digest bao gồm mtime nên không dùng để so với máy khác. Snapshot từng file chưa lưu; lần chạy EDA phải tạo snapshot riêng để so sánh trước/sau.

## 3. Khác biệt giữa official train và coursework train

| Manifest | Tổng mẫu | Ảnh nằm trong raw train | Ảnh nằm trong raw test |
|---|---:|---:|---:|
| [Coursework train](../../../../../../src/coursework/data/bronze/cityscapes/splits/train/manifest.csv) | 3.607 | 2.082 | 1.525 |
| [Coursework test](../../../../../../src/coursework/data/bronze/cityscapes/splits/test/manifest.csv) | 893 | 893 | 0 |

Phân công trên [Google Doc](https://docs.google.com/document/d/1fMv_F6ye-q9hgTpoP5nZSlCoePLCnRsS_ET2RJz8pxc/edit?tab=t.pv6bswb2r8jt) yêu cầu EDA hai thư mục raw train. Tuy nhiên [protection.py](../../../../../../src/coursework/src/coursework_cv/application/protection.py) cấm EDA các mẫu thuộc coursework test. Vì vậy 2.975 cặp raw train không đồng nghĩa 2.975 mẫu được phép dùng cho thống kê huấn luyện theo split đóng băng.

Phát hiện `CS-SCOPE-01`: RESOLVED về contract EDA. Owner xác nhận EDA đủ hai thư mục official train, 2.975 cặp, theo phân công Drive. Scope guard tường minh cùng regression đã implement và passed; run ghi overlap 893 mẫu và `fit_for_coursework_training=false`. Chi tiết ở [execution log](../../../../../save_log_agents/coursework/09_cityscapes_eda_execution_20261221.md). Việc giải quyết contract không xóa ảnh hưởng quan sát holdout; giới hạn dùng kết quả cho training vẫn giữ nguyên.

## 4. Environment hiện tại

Interpreter: [coursework .venv](../../../../../../src/coursework/.venv/), Python 3.11.16, macOS 27.0 arm64. Không cần cài thêm dependency cho phạm vi EDA đề xuất.

| Package | Version |
|---|---|
| numpy / Pillow | 2.4.6 / 13.0.0 |
| opencv-python-headless / pandas | 5.1.0.95 / 3.1.2 |
| matplotlib | 3.11.2 |
| jupyterlab / ipykernel | 4.7.0 / 7.4.0 |
| pytest / nbformat / nbclient | 9.2.0 / 5.11.1 / 0.11.0 |
| ruff | 0.17.8 |
| PyYAML / jsonschema / Jinja2 | 6.0.5 / 4.26.0 / 3.1.6 |
| coursework-cv | 0.1.0 editable, import đúng source hiện tại |

Import numpy, Pillow, pandas, OpenCV, matplotlib và coursework_cv thành công. `load_settings` hợp lệ, digest `1d5679a5deffffabc8e795d4e9677f5aac387037ad553c8cfd9a9167c7ac928b`. Các decision processing/models/experiments/evaluation/demo còn pending; chúng không phải điều kiện chạy EDA.

Kernelspec `python3` có sẵn trong venv nhưng argv dùng `python` tương đối. Notebook hiện có 8 cell Markdown, 0 cell code. Plan cần bảo đảm kernel thực thi dùng đúng interpreter và xác minh `sys.executable`. Cache matplotlib/IPython mặc định không ghi được trong sandbox; dùng cache trong thư mục tạm cho lần chạy sau.

[Environment README](../../../../../../src/coursework/environment/README.md) vẫn mô tả máy và Python 3.10.11 cũ; số liệu environment trên đây là kết quả đo tại workspace này.

## 5. Source và kết luận audit

[EDA adapter](../../../../../../src/coursework/src/coursework_cv/infrastructure/eda/cityscapes/) đang là placeholder; [DataPipeline.eda](../../../../../../src/coursework/src/coursework_cv/application/data_pipeline.py) chưa implement. Scanner Cityscapes hiện hữu duyệt mọi official split nên không gọi nguyên trạng cho EDA train-only. Bootstrap là điểm nối layer; notebook phải gọi facade.

Kết luận tại thời điểm audit: đủ cặp dữ liệu trong hai thư mục raw train; đủ dependency EDA; có duplicate cần exclusion. Owner đã chốt official train là input EDA. Các mô tả placeholder và environment ở trên là snapshot trước implementation. Sau approval, pytest, hai notebook và EDA đã chạy thành công theo [nghiệm thu plan](plan_cityscapes_eda_v1.md#9-nghiệm-thu-implementation). KITTI ngoài phạm vi phiên này.
