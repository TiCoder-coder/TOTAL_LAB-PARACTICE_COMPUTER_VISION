# Cityscapes — Log audit và lập plan

- **Motivation/Background**: User đồng ý triển khai mục 1 trong quy trình EDA Cityscapes trước KITTI.
- **Purpose**: Lưu bằng chứng audit, nội dung thay đổi và quyết định còn chờ owner.
- **Overview Pipeline**: Đọc context repo → audit dữ liệu/environment → ghi audit và plan → kiểm tra tài liệu.
- **Detailed Plan**: Request; bằng chứng; thay đổi; quyết định; giới hạn.
- **References**: [Audit](../../plan/plan_before_process/coursework/eda/cityscapes/audit_cityscapes_20261221.md), [Plan](../../plan/plan_before_process/coursework/eda/cityscapes/plan_cityscapes_eda_v1.md), [work log rule](../../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md#rule-36).
- **Created**: 2026-12-21T16:56:46+07:00
- **Last Updated**: 2026-12-21T17:13:55+07:00

---

[STATUS: COMPLETED] Phiên audit/plan; acceptance implementation chờ owner review.

## Request và specification

User: “được bắt đầu triển khai”, theo mục 1 vừa thảo luận: hoàn tất audit và plan Cityscapes. Input chỉ hai thư mục raw train, output phiên này là audit, plan và log. Bước duyệt plan vẫn tách khỏi implementation.

## Evidence và proposal

Branch `coursework.EDA.v1.Vien21122026`, HEAD `4bf61ea`; working tree ban đầu sạch. Đọc rules, README, phase detail §5.2, scanner Cityscapes, settings, path resolver, bootstrap và protection/use case hiện hữu.

Lệnh kiểm tra: `git status --short`, `git branch --show-current`, `git rev-parse --short HEAD`, `date -Iseconds`, `uname -m`, `sw_vers`; Python audit chạy qua interpreter của [coursework .venv](../../../src/coursework/.venv/). Inline audit dùng pathlib, Counter, hashlib, PIL verify và JSON parser, chỉ đọc train. Chi tiết phương pháp và số liệu trong audit.

Kết quả: 2.975 cặp, 18 thành phố, 14.876 file kiểm tra, 0 lỗi cấu trúc PNG/JSON; duplicate Hamburg trùng SHA-256 ảnh gốc. Import dependencies và `load_settings` thành công. Notebook hiện là scaffold, EDA chưa implement.

Đối chiếu metadata manifest: coursework train có 2.082 mẫu raw train + 1.525 raw test; coursework test có 893 mẫu raw train. Nhận định trước đó “đủ raw train tức sẵn sàng chạy toàn bộ 2.975 mẫu” cần thêm điều kiện chọn scope vì policy bảo vệ test. Đề xuất A: phân tích 2.082 mẫu giao nhau; B: 2.975 mẫu theo phân công Drive, cần owner xác nhận policy và cập nhật contract.

## Changes và validation

Tạo ba tài liệu: audit, plan và log này. Dữ liệu Bronze và source EDA giữ nguyên. Không chạy pytest hay notebook; không có kết quả pixel EDA. Kiểm tra diff whitespace và liên kết local của ba tài liệu trước handoff.

## Decision và residual risk

Decision: PENDING OWNER REVIEW; agent không tự ACCEPT. Owner cần chọn scope và duyệt plan trước code. Các kiểm tra sâu pixel/decode, unknown IDs và mapping thực hiện ở phase EDA sau approval. KITTI vẫn ở luồng bổ sung dữ liệu riêng.

## Cập nhật scope — 2026-12-21T17:09:49+07:00

Owner chỉ đạo: “làm theo yêu cầu của drive là eda 2 thư mục ... gtFine/train ... leftImg8bit/train này thôi”. Decision phạm vi: OWNER CONFIRMED `official_train`, đủ 2.975 cặp. Không lọc theo manifest coursework và không hỏi lại A/B.

Cập nhật plan bỏ lựa chọn 2.082 mẫu; contract EDA kiểm tra hai root official train và bảo toàn assignment coursework, không relabel test. Report ghi rõ overlap 893 mẫu và không tự dùng thống kê EDA này để fit/tuning coursework. Audit đổi finding phạm vi sang PARTIALLY RESOLVED vì scope được chốt, implementation guard chưa làm. Plan kỹ thuật vẫn chờ duyệt theo quy trình đã thống nhất.

## Cập nhật notebook — 2026-12-21T17:13:55+07:00

Owner yêu cầu tách thành hai notebook theo hai thư mục. Plan ghi hai file dự kiến: `eda_cityscapes_leftimg8bit_train.ipynb` và `eda_cityscapes_gtfine_train.ipynb` tại [notebook Cityscapes](../../../src/coursework/notebook/eda/cityscapes/). Notebook ảnh phân tích RGB; notebook annotation phân tích nhãn và được đọc ảnh tương ứng khi hiển thị overlay. Cùng inventory/sample ID, chạy độc lập, không nhân đôi logic Python. Thay scaffold tổng hợp và cập nhật references ở bước implementation sau duyệt plan. Phiên này chỉ sửa plan và log.
