# Architecture — UAV Data Pipeline

- **Motivation/Background**: Kiến trúc CAAD 5 tầng của `UAV_DATA_PIPELINE` đã được chốt qua các Owner Decision và các phase triển khai MIG-01..MIG-14, V2.1 AH-00..AH-13; cần một nơi tổng hợp trạng thái as-built hiện hành để reviewer và maintainer tra cứu độc lập, tách khỏi tài liệu thiết kế mang tính lịch sử.
- **Purpose**: Mô tả kiến trúc đang thực sự tồn tại trong source tại thời điểm hiện tại, kèm quy tắc phụ thuộc và sơ đồ trực quan.
- **Overview Pipeline**: Đọc source thực tế, đối chiếu Decision Register và `architecture_rule.md`, sau đó mô tả trạng thái as-built.
- **Detailed Plan**: §1 Phạm vi; §2 Tài liệu trong thư mục này; §3 Tổng quan ranh giới; §4 Quy tắc phụ thuộc; §5 Tài liệu liên quan.
- **References**: [ADR index](adr/README.md), [architecture_rule.md](../rule_for_human%26AI/architecture_rule/architecture_rule.md), [Decision Register](../plan/plan_before_process/ARCHITECTURE_REFACTOR_DECISION_REGISTER.md).
- **Created**: 2026-11-28T02:00:00+07:00
- **Last Updated**: 2026-11-28T02:00:00+07:00

---

[STATUS: ACTIVE]

## 1. PHẠM VI

Tài liệu trong thư mục này mô tả **kiến trúc đang được xây dựng** của workstream `UAV_DATA_PIPELINE`. Đây là tài liệu động: được cập nhật khi source thay đổi.

Tài liệu lịch sử và thiết kế không nằm ở đây:

| Tài liệu | Vị trí | Vai trò |
|---|---|---|
| Kế hoạch kiến trúc gốc | `docs/plan/plan_to_refactor&fix/plan_refactor_architecture.md` | Bản thiết kế, giữ nguyên lịch sử |
| Owner Decision Register | `docs/plan/plan_before_process/ARCHITECTURE_REFACTOR_DECISION_REGISTER.md` | Quyết định đã được Owner phê duyệt |
| MIG Checkpoint | `docs/plan/plan_before_process/ARCHITECTURE_REFACTOR_MIG_CHECKPOINT.md` | Trạng thái checkpoint từng phase |
| Quy tắc kiến trúc | `docs/rule_for_human&AI/architecture_rule/architecture_rule.md` | Governance bắt buộc |

## 2. TÀI LIỆU TRONG THƯ MỤC NÀY

| Tài liệu | Nội dung |
|---|---|
| [README.md](README.md) | Trang này — phạm vi, ranh giới, quy tắc phụ thuộc |
| [system_context.md](system_context.md) | System Context — phạm vi hệ thống và phụ thuộc ngoài |
| [component_architecture.md](component_architecture.md) | Component Architecture — quan hệ giữa các thành phần |
| [dependency_rules.md](dependency_rules.md) | Dependency Rules — hướng phụ thuộc, ALLOWED / FORBIDDEN |
| [execution_flows.md](execution_flows.md) | Execution Flows — luồng thực thi thực tế |
| [adr/](adr/README.md) | Architecture Decision Records |

## 3. TỔNG QUAN RANH GIỚI

Workstream gồm ba capability nghiệp vụ chính, một thư viện dùng chung và các tầng hỗ trợ:

```text
src/collecting/     Thu thập dữ liệu web (browser automation, scraping, media)
src/preprocessing/  Tiền xử lý dữ liệu (cleaning, normalization, encoding, quality)
src/processing/      Xử lý & gán nhãn (labeling: domain, ports, application, infrastructure)
src/commons/        Nghiệp vụ dùng chung giữa các capability
src/pipelines/      Orchestration — Composition Root cấp cao
libs/shared/        Component tái sử dụng độc lập nghiệp vụ
config/             Tài nguyên cấu hình + schema canonical
modeling/           Trách nhiệm phát triển mô hình
models/             Nguồn mô hình và schema inference
tool/               Công cụ phát triển (visualization)
scripts/            Script vận hành (download weights, generate manifest)
tests/              Bộ test tập trung — nguồn discovery duy nhất
```

Ranh giới giữa `src/commons/` và `libs/shared/` được quy định tại [ADR-003](adr/ADR-003-commons-and-shared-ownership.md).

## 4. QUY TẮC PHỤ THUỘC

Mô hình CAAD 5 tầng áp dụng cho mọi capability có mã nguồn thực tế:

```text
Domain <- Ports <- Application <- Infrastructure <- Composition -> Entrypoints
```

Quy tắc chi tiết, kèm danh sách hợp đồng Import Linter tương ứng, nằm tại [dependency_rules.md](dependency_rules.md).

## 5. TÀI LIỆU LIÊN QUAN

- [Owner Decision Register](../plan/plan_before_process/ARCHITECTURE_REFACTOR_DECISION_REGISTER.md)
- [Architecture Refactor Plan](../plan/plan_to_refactor%26fix/plan_refactor_architecture.md)
- [Engineering Toolchain](../description/ENGINEERING_TOOLCHAIN.md)
- [Root AGENTS.md](../../AGENTS.md)
