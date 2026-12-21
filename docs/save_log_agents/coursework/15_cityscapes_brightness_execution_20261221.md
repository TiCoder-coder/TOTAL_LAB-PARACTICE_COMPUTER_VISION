# Cityscapes leftImg8bit — log ba mức sáng

- **Task**: Owner yêu cầu thêm ba mức sáng minh họa vào EDA ảnh Cityscapes.
- **Plan**: [plan V3](../../plan/plan_before_process/coursework/eda/cityscapes/plan_cityscapes_leftimg8bit_brightness_v3.md), đã được owner cho phép triển khai trực tiếp.
- **Run ID**: `cityscapes-official-train-advanced-v3-20261221`
- **Approval ID**: `cityscapes-brightness-plan-v3-vien`
- **Branch**: `coursework.EDA.v1.Vien21122026`
- **Date**: 2026-12-21 (Asia/Ho_Chi_Minh)

## Thay đổi

- Chọn ảnh theo mean luminance Rec. 601 trên RGB gốc của 2.975 cặp official train, tie-break bằng sample ID; lấy thấp nhất, trung vị theo thứ hạng và cao nhất.
- Ghi `leftimg8bit/brightness_examples.csv`, ba PNG thumbnail, `leftimg8bit/brightness_examples.html` kiểu navy hỗ trợ sáng/tối; liên kết từ report leftImg8bit.
- Notebook RGB hiển thị ba ảnh kề nhau cùng city, sample ID và độ sáng; notebook gtFine đồng bộ run mặc định V3. Source notebook giữ output rỗng.
- Cập nhật fixture/contract test và README.

## Kết quả và kiểm tra

| Mức | Sample ID | Thành phố | Mean luminance / 255 |
|---|---|---|---:|
| Thấp nhất | `bochum_000000_016125` | bochum | 25,5293 |
| Trung vị | `hamburg_000000_086499` | hamburg | 80,3387 |
| Cao nhất | `ulm_000022_000019` | ulm | 125,5976 |

- [Gallery](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v3-20261221/leftimg8bit/brightness_examples.html), [report](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v3-20261221/report.html), [CSV](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v3-20261221/leftimg8bit/brightness_examples.csv).
- Run `SUCCESS`: 2.975 cặp/18 thành phố. Ba giá trị đối chiếu khớp `image_resolution.csv`; ba PNG đã được xem trực tiếp. Ảnh cao nhất bị lóa ở lối ra hầm, vì vậy chỉ là cực trị mean luminance, không phải đại diện thời tiết hoặc thời điểm ngày.
- [Integrity](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v3-20261221/integrity_report.json): 14.878 input files, SHA trước/sau bằng `3f73302255e75e66513539c90ab9c4c7a6bc4c96d2c8a4a5d8a015068a7629e4`; 0 missing pairs, 0 unknown pixels.
- V2 và V3 cùng số cặp, thành phố, pixel hợp lệ/ignore, sample IDs SHA và input SHA. `artifacts.json` V1/V2 giữ nguyên SHA256 trước/sau V3.
- [Notebook execution](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-advanced-v3-20261221/notebook_execution.json): RGB 8/8, gtFine 11/11 code cells, 0 lỗi; source output rỗng.
- Regression liên quan Cityscapes/KITTI, architecture, bootstrap, CLI, contracts, notebook: `174 passed, 1 skipped`. KITTI smoke bỏ qua vì cần `EDA_RUN_ID` riêng.

Artifacts và notebook đã thực thi nằm trong thư mục gitignored của run; cần chia sẻ riêng nếu người xem không có dữ liệu local. Chưa commit/push trong bước chỉnh trực quan này.
