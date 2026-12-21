# Cityscapes leftImg8bit — Plan minh họa ba mức sáng

- **Motivation/Background**: Histogram độ sáng ở [EDA Cityscapes V2](plan_cityscapes_eda_v2_advanced_gtfine.md) chưa cho thấy ảnh thật tại hai đầu và giữa phân bố. Owner yêu cầu thêm ba mức sáng vào notebook ảnh.
- **Purpose**: Chốt quy tắc chọn mẫu, output và kiểm chứng cho đúng ba ảnh minh họa.
- **Overview Pipeline**: Chọn theo thống kê RGB official train → lưu ba thumbnail trong run mới → notebook hiển thị cùng hàng → test/integrity/log.
- **Detailed Plan**: Scope; quy tắc chọn; artifact/notebook; validation; approval.
- **References**: [Plan V2](plan_cityscapes_eda_v2_advanced_gtfine.md), [report V2](../../../../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v2-20261221/report.html), [notebook RGB](../../../../../../src/coursework/notebook/eda/cityscapes/eda_cityscapes_leftimg8bit_train.ipynb).
- **Created**: 2026-12-21T21:10:52+07:00
- **Last Updated**: 2026-12-21T22:35:00+07:00

[STATUS: COMPLETED]

## 1. Phạm vi và lựa chọn

Giữ nguyên 2.975 cặp `official_train` từ `data/bronze/cityscapes/raw/leftImg8bit/train` và `gtFine/train`, mapping và thống kê V2. Chỉ bổ sung minh họa ảnh RGB; không thay Bronze, manifest/split, dataset KITTI hoặc model. Không dùng brightness từ official train để fit/tuning coursework vì 893 mẫu trùng assignment coursework test.

`brightness_mean` đã được tính từ RGB bằng công thức Rec. 601 (`0.299R + 0.587G + 0.114B`) trên ảnh full resolution, thang 0–255. Sắp 2.975 ảnh theo `(brightness_mean, sample_id)` tăng dần; chọn phần tử đầu (**thấp nhất**), chỉ số `(N−1)//2` (**trung vị theo thứ hạng**), phần tử cuối (**cao nhất**). Ghi đúng giá trị, sample ID và city; không khẳng định ba ảnh đại diện cho mọi điều kiện thời tiết hoặc mùa vụ. Nếu fixture có hai ảnh và min/median trùng sample, vẫn xuất ba vai trò rõ ràng.

Theo CSV V2 hiện tại, ba ID dự kiến là `bochum_000000_016125` (25,5293), `hamburg_000000_086499` (80,3387) và `ulm_000022_000019` (125,5976). Run mới phải tính và xác nhận lại thay vì chép cứng ID.

## 2. Output và file tác động

- Tạo run ID mới, dự kiến `cityscapes-official-train-advanced-v3-20261221`; giữ run V1/V2 nguyên vẹn. Trong run mới có `leftimg8bit/brightness_examples.csv` (3 hàng), `brightness_examples/lowest.png`, `median.png`, `highest.png` và `leftimg8bit/brightness_examples.html` với ba ảnh cùng hàng/caption. Thumbnail được resize **chỉ để hiển thị**; phép đo độ sáng dùng ảnh gốc.
- `infrastructure/eda/cityscapes/adapter.py` chọn mẫu sau pass RGB; `reporting.py` lưu ảnh và HTML, report leftImg8bit liên kết tới gallery. `summary.json` ghi ID/luminance của ba mức; artifact hash và input checksum vẫn kiểm tra như V2.
- `notebook/eda/cityscapes/eda_cityscapes_leftimg8bit_train.ipynb` thêm section ngay sau histogram độ sáng: ba ảnh nằm cạnh nhau, tên mức sáng, city, sample ID, giá trị thang 0–255 và chú thích rằng đây là mean luminance, không phải nhãn ngày/đêm. Hai notebook mặc định đọc cùng run V3; notebook gtFine giữ nội dung thống kê.
- Cập nhật contract/fixture test, README, execution log tại `docs/save_log_agents/coursework/`. Không sửa run hiện hữu.

## 3. Validation và nghiệm thu

Test chọn min/median/max và tie theo sample ID; fixture nhỏ kiểm tra đúng 3 hàng, 3 thumbnail, giá trị caption và input bất biến. Run thực phải có 2.975 cặp như V2, ba ID/brightness đối chiếu từ `image_resolution.csv`, byte hash 14.878 input files trước/sau khớp, V1/V2 artifact không đổi. Chạy hai notebook độc lập bằng kernel `.venv`, source output rỗng, không lỗi cell; kiểm tra trực quan ba ảnh và HTML responsive/navy. Chạy regression EDA Cityscapes/KITTI liên quan và Ruff; ghi log với run ID, số liệu và giới hạn.

## 4. Approval

Owner yêu cầu trực tiếp “thêm 3 mức sáng cho leftImg8bit”, nên phạm vi nhỏ này đã được chấp thuận để triển khai. Tiếp tục tuần tự code → test → run mới → notebook → integrity → log; không cần hỏi duyệt lại plan này. Không commit/push trong bước chỉnh trực quan này.

## 5. Kết quả nghiệm thu

Run `cityscapes-official-train-advanced-v3-20261221` hoàn tất: 2.975 cặp, 18 thành phố; ba ảnh được chọn là `bochum_000000_016125` (25,5293), `hamburg_000000_086499` (80,3387), `ulm_000022_000019` (125,5976). Đã đối chiếu giá trị với `image_resolution.csv` và xem ba PNG. Hai notebook chạy 19/19 cell không lỗi, source không lưu output. Integrity pass trên 14.878 file input, SHA đầu/cuối giống nhau; các chỉ số, sample IDs và input SHA bằng V2; artifact V1/V2 không đổi. Kiểm thử liên quan: 174 passed, 1 skipped (smoke KITTI cần run ID riêng). Chi tiết ở [log thực thi](../../../../../save_log_agents/coursework/15_cityscapes_brightness_execution_20261221.md).
