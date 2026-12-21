# Cityscapes — Implementation và execution EDA

- **Motivation/Background**: Owner đã duyệt plan và yêu cầu triển khai EDA hai thư mục official train, trình bày bằng hai notebook.
- **Purpose**: Ghi thay đổi, lệnh chạy và bằng chứng nghiệm thu Cityscapes.
- **Overview Pipeline**: Implement module/facade/CLI → contract/regression → smoke notebook → EDA thật → notebook thật → kiểm tra artifact/integrity.
- **Detailed Plan**: Approval; code; validation; thực thi; findings; giới hạn và bàn giao.
- **References**: [Plan](../../plan/plan_before_process/coursework/eda/cityscapes/plan_cityscapes_eda_v1.md), [notebook guide](../../../src/coursework/notebook/eda/cityscapes/README.md), [EDA source](../../../src/coursework/src/coursework_cv/infrastructure/eda/cityscapes/).
- **Created**: 2026-12-21T17:27:18+07:00
- **Last Updated**: 2026-12-21T17:41:21+07:00

---

[STATUS: COMPLETED] Implementation, EDA thực tế, hai notebook và kiểm tra integrity hoàn tất.

## 1. Approval và phạm vi

Owner: “duyệt plan, bắt đầu triển khai”. Approval ID: `cityscapes-plan-v1-vien`. Branch hiện hữu `coursework.EDA.v1.Vien21122026`, base HEAD `4bf61ea`. Input chỉ official train của ảnh và gtFine, không dùng coursework manifest chọn input. Giữ 2.975 cặp; duplicate tên không chuẩn là exclusion, không xóa raw. Assignment coursework được giữ làm lineage.

## 2. Thay đổi

Thêm request EDA typed, config riêng, inventory, mapping, statistics, reports và adapter. Nối qua application port/use case, bootstrap, notebook facade và CLI. Giữ guard coursework train hiện hữu; scope official train validate riêng bằng root containment và reject symlink. Thêm reader report kiểm tra artifact checksum trước khi trả dữ liệu cho notebook.

Thay notebook scaffold bằng [leftImg8bit notebook](../../../src/coursework/notebook/eda/cityscapes/eda_cityscapes_leftimg8bit_train.ipynb) và [gtFine notebook](../../../src/coursework/notebook/eda/cityscapes/eda_cityscapes_gtfine_train.ipynb). Source notebook output rỗng. [Execution script](../../../src/coursework/scripts/execute_cityscapes_eda_notebooks.py) chạy hai kernel độc lập, lưu executed copies và environment/source hashes vào artifacts.

Mapping lấy từ revision chính thức `9f0aa8d3fa937c42bd5f21e0180a6546f077539f`; URL cố định trong config. Đọc metadata commit bằng GitHub API sau khi sandbox DNS chặn lần đầu. Không tải ảnh hoặc model.

## 3. Test và kiểm tra đã chạy

Interpreter là coursework/.venv. Lệnh dưới chạy tại coursework root. Khi cần cache writable dùng `MPLCONFIGDIR=/private/tmp/cityscapes-mpl` và `IPYTHONDIR=/private/tmp/cityscapes-ipython`.

```bash
python -m pytest -q --import-mode=importlib src/__tests__/test_cityscapes_eda.py
python -m pytest -q --import-mode=importlib src/__tests__/test_architecture.py src/__tests__/test_bootstrap.py src/__tests__/test_cli.py src/__tests__/test_protected_test_governance.py src/config/__tests__ notebook/eda/cityscapes/__tests__/test_notebook_contract.py
python -m pytest -q --import-mode=importlib notebook/eda/cityscapes/__tests__/test_notebook_smoke.py
```

Kết quả: 14 EDA tests passed; 129 regression/contract tests passed; 1 notebook smoke test passed (chạy cả hai notebook). Tổng 144 test cases trong scope này. Lần regression đầu có 140 passed trước khi thêm ba case về decode/input mutation; các lần chạy lặp không được cộng vào tổng distinct cases.

Smoke lần đầu bị `PermissionError` khi bind localhost trong sandbox. Rerun với quyền mở kernel cục bộ đã passed. Không sửa test để bỏ qua failure này. Ruff check trên file source/test/script thay đổi passed; 16 file mới hoặc format scope được ruff xác nhận đúng format.

## 4. Lệnh thực thi dữ liệu thật

```bash
python -m coursework_cv --root . eda --dataset cityscapes --scope official_train --run-id cityscapes-official-train-v1-20261221 --execute --approval cityscapes-plan-v1-vien
python scripts/execute_cityscapes_eda_notebooks.py --root . --run-id cityscapes-official-train-v1-20261221
```

Hai lệnh đều kết thúc exit code 0. EDA đạt SUCCESS, thời gian 262,846 giây; summary được ghi lúc `2026-12-21T10:27:44.450532+00:00`. Notebook execution sau đó dùng hai kernel sạch, cùng interpreter coursework/.venv.

## 5. Kết quả và bằng chứng nghiệm thu

Codex thực thi cho Viên tại workspace macOS ngày 2026-12-21; input official train và approval như mục 1. Các số liệu dưới là thống kê mô tả từ giải mã pixel full resolution, không phải metric model.

| Hạng mục | Kết quả |
|---|---:|
| Ảnh phát hiện / cặp hợp lệ / exclusion | 2.976 / 2.975 / 1 |
| Thành phố / sequence | 18 / 1.885 |
| Tổng pixel | 6.239.027.200 |
| Valid / ignored pixel | 5.523.279.889 / 715.747.311 |
| Ignore fraction | 11,4721% |
| Missing pair / unknown pixel / ảnh all-ignore | 0 / 0 / 0 |
| File input kiểm tra integrity | 14.878 |
| Artifact được xác nhận checksum ở lần kiểm tra cuối | 56 |
| Notebook ảnh / notebook gtFine | 7/7 / 8/8 code cells, 0 lỗi |

Các class chiếm nhiều pixel nhất: road 32,6400%, building 20,2057%, vegetation 14,1013% trên tổng pixel. Motorcycle chỉ 0,0873%, rider 0,1196%; đây là bằng chứng class imbalance, cần xem xét ở phase sau. RGB mean theo thang 0–255: `[73.15836, 82.90892, 72.39240]`; std `[47.67576, 48.49421, 47.73655]`. Không tự đưa thống kê này vào config huấn luyện do scope overlap 893 mẫu coursework test.

Input digest trước/sau cùng bằng `3f73302255e75e66513539c90ab9c4c7a6bc4c96d2c8a4a5d8a015068a7629e4`. Snapshot gồm 14.876 file trong hai root train và hai manifest metadata; manifest không chọn input và không dẫn tới decode ảnh raw test/val. Mẫu số pixel đối chiếu đúng `2975 × 2048 × 1024`; inventory có 2.975 ID duy nhất. Một ảnh Hamburg tên `(1)` được giữ trên đĩa và ghi exclusion. Không phát hiện exact content duplicate giữa các ảnh canonical.

Kiểm tra cuối qua facade xác nhận tất cả artifact hash hợp lệ sau khi bổ sung executed notebooks. Code snapshot và source notebook hash khớp file hiện tại; source notebook output rỗng; bản executed có đủ 15 cell và không có error output. Đã xem figure phân bố class và overlay Aachen để kiểm tra nhãn, palette, alignment và vùng ignore.

Bằng chứng local tại run `cityscapes-official-train-v1-20261221`:

- [Report tổng](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/report.html), [summary](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/summary.json), [integrity](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/integrity_report.json).
- [Notebook ảnh có output](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/notebooks/eda_cityscapes_leftimg8bit_train.ipynb), [notebook gtFine có output](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/notebooks/eda_cityscapes_gtfine_train.ipynb), [execution record](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/notebook_execution.json).
- [Artifact checksums](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/artifacts.json), [environment](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/environment.json), [code snapshot](../../../src/coursework/artifacts/data_reports/cityscapes/cityscapes-official-train-v1-20261221/code_snapshot.json).

## 6. Giới hạn và bàn giao

Đây là EDA mô tả official train, có overlap với coursework test theo phạm vi owner đã duyệt; không tự dùng kết quả để fit/tuning coursework. Không training model, không tính segmentation performance. KITTI ngoài scope implementation này. Không tuyên bố full test suite toàn repo đã passed; scope validation cụ thể nêu ở §3.

Plan đã chuyển COMPLETED; README được cập nhật theo trạng thái thực tế. Thay đổi còn ở working tree trên branch nêu mục 1, chưa commit/push. Artifacts nằm trong vùng gitignore; khi chia sẻ kết quả cần chuyển riêng thư mục run. Bước tiếp theo là audit/plan KITTI khi đủ input, theo cùng quy trình.

Kiểm tra tài liệu cuối: đủ bảy trường header; 65 link local trong bốn tài liệu bàn giao tồn tại; `git diff --check` passed. Đối chiếu CSV độc lập: đủ 19 class, tổng pixel class bằng valid pixel, tổng valid + ignored bằng tổng pixel. Phiên chốt chỉ chỉnh tài liệu, không chạy lại EDA hoặc thay source đã được kiểm thử.
