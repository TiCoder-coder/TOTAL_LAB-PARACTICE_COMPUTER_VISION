# Architecture Decision Records — UAV Data Pipeline

- **Motivation/Background**: Kiến trúc CAAD, ranh giới sở hữu package và chiến lược dependency của `UAV_DATA_PIPELINE` đã được chốt qua nhiều chu kỳ Owner Decision; cần một nơi lưu giữ các quyết định kiến trúc dạng dài để tránh rò rỉ quyết định chỉ tồn tại trong lịch sử chat hoặc báo cáo tạm.
- **Purpose**: Ghi lại các quyết định kiến trúc đã được Owner phê duyệt, kèm bối cảnh, lý do, hệ quả và bằng chứng nguồn, để implementer và reviewer có thể tra cứu độc lập.
- **Overview Pipeline**: Tổng hợp từ [Owner Decision Register](../../plan/plan_before_process/ARCHITECTURE_REFACTOR_DECISION_REGISTER.md), [architecture_rule.md](../../rule_for_human&AI/architecture_rule/architecture_rule.md) và trạng thái source thực tế tại thời điểm V2.1.
- **Detailed Plan**: §1 Phạm vi và quy ước; §2 Danh mục ADR; §3 Quy trình cập nhật; §4 Tài liệu tham khảo.
- **References**: [Decision Register](../../plan/plan_before_process/ARCHITECTURE_REFACTOR_DECISION_REGISTER.md), [architecture_rule.md](../../rule_for_human&AI/architecture_rule/architecture_rule.md), [flow_to_code_architecture.md](../../rule_for_human&AI/architecture_rule/flow_to_code_architecture.md), [ENGINEERING_TOOLCHAIN.md](../../description/ENGINEERING_TOOLCHAIN.md).
- **Created**: 2026-11-28T01:30:00+07:00
- **Last Updated**: 2026-11-28T01:50:00+07:00

---

[STATUS: ACTIVE]

## 1. PHẠM VI VÀ QUY ƯỚC

Mỗi ADR ghi nhận một quyết định kiến trúc có tác động lâu dài đến cấu trúc source, hướng phụ thuộc hoặc trách nhiệm sở hữu.

| Quy ước | Nội dung |
|---|---|
| **Bắt buộc** | Mỗi ADR có đủ các trường: Context, Decision, Rationale, Consequences, Trade-offs, Source Evidence, Implementation Status. |
| **Số hiệu** | `ADR-NNN` liên tục, không tái sử dụng số đã dùng. |
| **Trạng thái** | `APPROVED`, `EVIDENCE_RESOLVED_PENDING_OWNER_CONFIRMATION`, `SUPERSEDED`. Không tự ghi `APPROVED` cho quyết định chưa có Owner approval. |
| **Lịch sử** | ADR bị thay thế được giữ lại và chuyển sang trạng thái `SUPERSEDED`, không bị xoá. |

## 2. DANH MỤC ADR

| ADR | Tiêu đề | Trạng thái |
|---|---|---|
| [ADR-001](ADR-001-explicit-src-python-package.md) | Explicit SRC Python Package | APPROVED |
| [ADR-002](ADR-002-caad-dependency-boundaries.md) | CAAD Dependency Boundaries (5 tầng) | APPROVED |
| [ADR-003](ADR-003-commons-and-shared-ownership.md) | Commons và Shared Ownership Separation | APPROVED |
| [ADR-004](ADR-004-public-export-conventions.md) | Public Export Conventions (`index.py`) | APPROVED |
| [ADR-005](ADR-005-heavy-ai-runtime-isolation.md) | Heavy AI Runtime Isolation | APPROVED |
| [ADR-006](ADR-006-composition-root-and-dependency-injection.md) | Composition Root và Dependency Injection | APPROVED |
| [ADR-007](ADR-007-python-dependency-authority.md) | Python Dependency Authority | EVIDENCE_RESOLVED_PENDING_OWNER_CONFIRMATION |
| [ADR-008](ADR-008-node-tooling-authority.md) | Node Development Tooling Authority | EVIDENCE_RESOLVED_PENDING_OWNER_CONFIRMATION |
| [ADR-009](ADR-009-configuration-architecture.md) | Configuration Architecture | EVIDENCE_RESOLVED_PENDING_OWNER_CONFIRMATION |
| [ADR-010](ADR-010-model-source-and-artifact-separation.md) | Model Source và Artifact Separation | EVIDENCE_RESOLVED_PENDING_OWNER_CONFIRMATION |
| [ADR-011](ADR-011-test-ownership-governance.md) | Test Ownership Governance | EVIDENCE_RESOLVED_PENDING_OWNER_CONFIRMATION |
| [ADR-012](ADR-012-ai-agent-governance-alignment.md) | AI Agent Governance Alignment | EVIDENCE_RESOLVED_PENDING_OWNER_CONFIRMATION |

## 3. QUY TRÌNH CẬP NHẬT

1. Đọc ADR hiện hành liên quan trước khi đề xuất thay đổi kiến trúc.
2. Ghi quyết định mới dưới số kế tiếp; không sửa nội dung ADR đã ban hành để phản ánh trạng thái mới.
3. Khi một quyết định bị thay thế, tạo ADR mới và đánh dấu ADR cũ là `SUPERSEDED` với liên kết trỏ tới ADR mới.
4. Mọi ADR phải có `Source Evidence` trỏ tới tài liệu hoặc source thực tế trong repository.

## 4. TÀI LIỆU THAM KHẢO

- [Owner Decision Register](../../plan/plan_before_process/ARCHITECTURE_REFACTOR_DECISION_REGISTER.md)
- [Pre-process Plan](../../plan/plan_before_process/ARCHITECTURE_REFACTOR_PRE_PROCESS_PLAN.md)
- [MIG Checkpoint](../../plan/plan_before_process/ARCHITECTURE_REFACTOR_MIG_CHECKPOINT.md)
- [architecture_rule.md](../../rule_for_human&AI/architecture_rule/architecture_rule.md)
- [flow_to_code_architecture.md](../../rule_for_human&AI/architecture_rule/flow_to_code_architecture.md)
- [ENGINEERING_TOOLCHAIN.md](../../description/ENGINEERING_TOOLCHAIN.md)
