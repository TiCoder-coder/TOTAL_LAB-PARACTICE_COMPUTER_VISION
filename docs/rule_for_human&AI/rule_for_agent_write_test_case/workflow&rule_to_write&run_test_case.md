<a id="top"></a>

<div align="center">

<h1>TESTING WORKFLOW, TEST CASE DESIGN &amp; EXECUTION RULES</h1>

<p><strong>Production-Grade Quality Engineering Baseline for Python · PyTorch · Computer Vision · Notebook · CI/CD</strong></p>

<p>
  <img src="https://img.shields.io/badge/Python-Quality%20Gate-0b0f19?style=for-the-badge&logo=python&logoColor=3776AB" alt="Python Quality Gate" />
  <img src="https://img.shields.io/badge/PyTorch-Model%20Testing-0b0f19?style=for-the-badge&logo=pytorch&logoColor=EE4C2C" alt="PyTorch Model Testing" />
  <img src="https://img.shields.io/badge/Computer%20Vision-Pipeline%20Verification-0b0f19?style=for-the-badge&logo=opencv&logoColor=5C3EE8" alt="Computer Vision Verification" />
  <img src="https://img.shields.io/badge/pytest-Test%20Runner-0b0f19?style=for-the-badge&logo=pytest&logoColor=0A9EDC" alt="pytest" />
  <img src="https://img.shields.io/badge/Notebook-Analysis%20Only-0b0f19?style=for-the-badge&logo=jupyter&logoColor=F37626" alt="Notebook Analysis Only" />
  <img src="https://img.shields.io/badge/CI%2FCD-Quality%20Gates-0b0f19?style=for-the-badge&logo=githubactions&logoColor=FFFFFF" alt="CI/CD Quality Gates" />
</p>

<table>
  <tr>
    <td align="center"><b>16</b><br/>Testing Layers</td>
    <td align="center"><b>10</b><br/>Test Design Steps</td>
    <td align="center"><b>9</b><br/>Execution Phases</td>
    <td align="center"><b>5</b><br/>CI/CD Gates</td>
    <td align="center"><b>20</b><br/>Master Rules</td>
  </tr>
</table>

</div>

> [!NOTE]
> **Phạm vi:** Python · PyTorch · Computer Vision pipeline (data → transform → model → train → eval → inference), notebook phân tích và CI/CD.
> **Mục tiêu:** xây dựng một quy trình kiểm thử có thể truy vết từ **file → function → module → data contract → model output → metric → integration → end-to-end → production**, đồng thời tạo đủ bằng chứng để quyết định **chấp nhận / sửa / từ chối** một thay đổi trước khi merge hoặc deploy.

> [!IMPORTANT]
> **Core Principle:** `Specification → Test Oracle → Layered Verification → Evidence → Accept / Modify / Reject`.  
> Không có test oracle rõ ràng thì chưa đủ điều kiện viết expected result; không có bằng chứng kiểm chứng thì chưa đủ điều kiện kết luận thay đổi an toàn để merge hoặc deploy.

---

## TABLE OF CONTENTS

| Nhóm | # | Section | Mục đích |
|---|---:|---|---|
| FOUNDATIONS | 01 | [MỤC TIÊU KIỂM THỬ FRONTEND (FRONTEND TESTING OBJECTIVES)](#section-01) | Mục tiêu chất lượng và tiêu chuẩn chấp nhận thay đổi Frontend. |
| FOUNDATIONS | 02 | [NGUYÊN TẮC KIỂM THỬ CÔNG NGHIỆP (INDUSTRY TESTING PRINCIPLES)](#section-02) | Shift-left, risk-based testing, user-visible behavior và test isolation. |
| FOUNDATIONS | 03 | [MÔ HÌNH PHÂN LỚP KIỂM THỬ (FRONTEND TEST PYRAMID & LAYERS)](#section-03) | 16 lớp kiểm thử từ Static Verification đến A/B Testing. |
| TEST DESIGN & STRUCTURE | 04 | [QUY TRÌNH THIẾT KẾ TEST CASE (TEST CASE DESIGN WORKFLOW)](#section-04) | Quy trình 10 bước để thiết kế, review và tự động hóa test case. |
| TEST DESIGN & STRUCTURE | 05 | [MẪU TEST CASE CHUẨN (STANDARD TEST CASE TEMPLATE)](#section-05) | Template chuẩn cho một test case có thể review và truy vết. |
| TEST DESIGN & STRUCTURE | 06 | [QUY ƯỚC ID & ĐẶT TÊN (ID & NAMING CONVENTIONS)](#section-06) | Quy ước Test Case ID và file naming. |
| TEST DESIGN & STRUCTURE | 07 | [KIẾN TRÚC TEST ĐỀ XUẤT (RECOMMENDED TEST ARCHITECTURE)](#section-07) | Cấu trúc thư mục test và nguyên tắc tổ chức. |
| VERIFICATION RULES | 08 | [QUY TẮC KIỂM TRA FILE & CODE (FILE & CODE VERIFICATION RULES)](#section-08) | Checklist về architecture, code quality và Python/PyTorch module. |
| VERIFICATION RULES | 09 | [QUY TẮC KIỂM TRA PYTHON (PYTHON VERIFICATION RULES)](#section-09) | Type hint gate, `Any`, narrowing, optional data và runtime edge cases. |
| VERIFICATION RULES | 10 | [QUY TẮC COMPONENT TESTING (MODULE / COMPONENT TESTING RULES)](#section-10) | Coverage tối thiểu cho module CV business-critical. |
| VERIFICATION RULES | 11 | [QUY TẮC API & SERVICE TESTING (API & SERVICE TESTING RULES)](#section-11) | Contract, error mapping và mutation behavior cho API/service. |
| VERIFICATION RULES | 12 | [QUY TẮC NAVIGATION TESTING (NAVIGATION TESTING RULES)](#section-12) | Route, params, guard, deep link và navigation edge cases. |
| VERIFICATION RULES | 13 | [QUY TẮC NETWORK & ASYNC TESTING (NETWORK & ASYNC TESTING RULES)](#section-13) | Network states, retry, race condition và async lifecycle. |
| VERIFICATION RULES | 14 | [QUY TẮC FORM TESTING (FORM TESTING RULES)](#section-14) | Input, validation và submit behavior của form. |
| VERIFICATION RULES | 15 | [QUY TẮC DATE, TIME & NUMBER (DATE, TIME & NUMBER RULES)](#section-15) | Timezone, locale, floating-point, rounding và numeric edge cases. |
| VERIFICATION RULES | 16 | [QUY TẮC MOCKING (MOCKING RULES)](#section-16) | Mock boundaries, anti-over-mocking và cleanup. |
| VERIFICATION RULES | 17 | [CẤU TRÚC UNIT TEST THEO AAA (ARRANGE · ACT · ASSERT)](#section-17) | Cấu trúc Unit Test theo Arrange → Act → Assert. |
| VERIFICATION RULES | 18 | [MA TRẬN TEST BẮT BUỘC (MANDATORY TEST MATRIX)](#section-18) | Ma trận tối thiểu bắt buộc cho mọi feature. |
| VERIFICATION RULES | 19 | [CHIẾN LƯỢC TEST DATA (TEST DATA STRATEGY)](#section-19) | Factory, fixture, boundary data và privacy rules. |
| VERIFICATION RULES | 20 | [QUẢN TRỊ TEST ENVIRONMENT (TEST ENVIRONMENT GOVERNANCE)](#section-20) | Phân tách local, CI, staging và production smoke. |
| EXECUTION & GOVERNANCE | 21 | [QUY TRÌNH THỰC THI TEST TUẦN TỰ (SEQUENTIAL TEST EXECUTION)](#section-21) | 9 phase thực thi từ trước khi code đến production experiment. |
| EXECUTION & GOVERNANCE | 22 | [CI/CD QUALITY GATES](#section-22) | 5 quality gates từ commit đến production. |
| EXECUTION & GOVERNANCE | 23 | [DEFINITION OF DONE CHO FRONTEND FEATURE](#section-23) | Điều kiện hoàn thành một Frontend feature. |
| EXECUTION & GOVERNANCE | 24 | [PHÂN LOẠI MỨC ĐỘ NGHIÊM TRỌNG CỦA BUG (BUG SEVERITY)](#section-24) | Phân loại S0–S4 để ưu tiên xử lý defect. |
| EXECUTION & GOVERNANCE | 25 | [QUY TRÌNH XỬ LÝ TEST FAILURE (TEST FAILURE HANDLING)](#section-25) | Quy trình reproduce → root cause → fix → regression. |
| EXECUTION & GOVERNANCE | 26 | [CHÍNH SÁCH FLAKY TEST (FLAKY TEST POLICY)](#section-26) | Quản trị nondeterminism và quarantine có kiểm soát. |
| EXECUTION & GOVERNANCE | 27 | [CHÍNH SÁCH COVERAGE (COVERAGE POLICY)](#section-27) | Risk coverage quan trọng hơn line coverage. |
| EXECUTION & GOVERNANCE | 28 | [FRONTEND REGRESSION SUITE](#section-28) | Blast radius và regression flow theo feature. |
| EXECUTION & GOVERNANCE | 29 | [COMPUTER VISION VERIFICATION CHECKLIST](#section-29) | Data, model, evaluation và inference verification cho CV. |
| EXECUTION & GOVERNANCE | 30 | [MẪU TEST MATRIX CHO SCREEN (SCREEN TEST MATRIX)](#section-30) | Ví dụ test matrix thực tế cho một screen. |
| AI, MASTER CONTROLS & REFERENCES | 31 | [QUY TRÌNH DÙNG AI HỖ TRỢ TESTING (AI-ASSISTED TESTING WORKFLOW)](#section-31) | Phạm vi sử dụng AI, prompt contract và verification loop. |
| AI, MASTER CONTROLS & REFERENCES | 32 | [STOP-AND-ASK RULE KHI THIẾU THÔNG TIN](#section-32) | Dừng, không giả định và chỉ test khi có oracle. |
| AI, MASTER CONTROLS & REFERENCES | 33 | [MASTER TEST EXECUTION ORDER](#section-33) | Thứ tự kiểm thử chuẩn từ requirement đến monitoring. |
| AI, MASTER CONTROLS & REFERENCES | 34 | [MASTER TESTING RULES — BẮT BUỘC TUÂN THỦ](#section-34) | 20 quy tắc kiểm thử mang tính bắt buộc. |
| AI, MASTER CONTROLS & REFERENCES | 35 | [PRE-MERGE CHECKLIST](#section-35) | Checklist cuối trước khi merge. |
| AI, MASTER CONTROLS & REFERENCES | 36 | [NGUYÊN TẮC KẾT LUẬN (FINAL PRINCIPLE)](#section-36) | Mô hình kiểm chứng nhiều lớp và tiêu chuẩn chấp nhận cuối. |
| AI, MASTER CONTROLS & REFERENCES | 37 | [TÀI LIỆU THAM KHẢO KỸ THUẬT (TECHNICAL REFERENCES)](#section-37) | Nguồn tài liệu kỹ thuật chính thức để đối chiếu. |

---

## EXECUTIVE TESTING FLOW

```text
Requirement
    ↓
Acceptance Criteria
    ↓
Test Oracle + Test Design
    ↓
Static Verification + Type Safety
    ↓
Unit + Component + Hook/State
    ↓
API Contract + Integration
    ↓
Functional + Build Verification
    ↓
Smoke + Visual + Accessibility
    ↓
E2E + Regression + Compatibility + Performance
    ↓
Release
    ↓
Post-Deploy Smoke + Monitoring
    ↓
A/B Experiment (only after correctness gates pass)
```

> [!TIP]
> Chạy kiểm thử từ lớp rẻ và gần source nhất đến lớp tích hợp cao hơn. Không dùng E2E để thay thế TypeScript, Unit, Component hoặc Integration checks.

---

<a id="section-01"></a>

## 01. MỤC TIÊU KIỂM THỬ FRONTEND (FRONTEND TESTING OBJECTIVES)

Frontend testing không chỉ trả lời câu hỏi **“UI có hiển thị đúng không?”**. Một hệ thống kiểm thử production-grade phải chứng minh đồng thời các nhóm chất lượng sau:

1. **Đúng cú pháp và cấu trúc mã**: file hợp lệ, import/export đúng, không lỗi build, không dead code nghiêm trọng.
2. **Đúng kiểu dữ liệu**: input/output đúng TypeScript contract; kiểm soát `null`, `undefined`, `unknown`, enum/union, optional field và dữ liệu từ API.
3. **Đúng logic**: hàm, hook, state transition và điều kiện nghiệp vụ tạo ra kết quả đúng.
4. **Đúng hành vi UI**: loading, success, empty, error, disabled, validation, keyboard, focus, navigation và tương tác người dùng.
5. **Đúng khi tích hợp**: component ↔ hook ↔ store ↔ API client ↔ backend contract hoạt động đúng.
6. **Đúng trên luồng thật**: người dùng có thể hoàn thành luồng nghiệp vụ từ đầu đến cuối.
7. **Ổn định trên môi trường thật**: iOS/Android, kích thước màn hình, network chậm, offline, permission, background/foreground.
8. **Đủ an toàn để release**: smoke, regression, accessibility, performance và các CI/CD quality gate liên quan đều đạt yêu cầu.

> [!IMPORTANT]
> **Nguyên tắc gốc:** Test nên quan sát hành vi mà người dùng thực sự nhìn thấy và sử dụng, tránh phụ thuộc quá mức vào implementation detail. Mỗi test phải độc lập, có thể chạy lặp lại và cho kết quả nhất quán.

---

<a id="section-02"></a>

## 02. NGUYÊN TẮC KIỂM THỬ CÔNG NGHIỆP (INDUSTRY TESTING PRINCIPLES)

### 2.1. Shift-left testing

Không đợi đến cuối sprint mới test. Mỗi lớp phải được kiểm chứng ngay khi nó vừa hình thành:

```text
Yêu cầu
  ↓
Đặc tả / Acceptance Criteria
  ↓
Type contract + test cases
  ↓
Code nhỏ nhất
  ↓
Static check + Unit
  ↓
Component / Hook
  ↓
Integration / Functional
  ↓
E2E / Smoke / Regression
  ↓
Deploy
  ↓
Post-deploy Smoke + Monitoring
```

### 2.2. Risk-based testing

Không phải test nào cũng có mức quan trọng như nhau. Ưu tiên theo rủi ro:

| Priority | Ý nghĩa | Ví dụ Frontend |
|---|---|---|
| **P0** | Không được phép hỏng | Login, token refresh, thanh toán, tạo/xóa dữ liệu quan trọng |
| **P1** | Chức năng chính | CRUD, navigation chính, form nghiệp vụ |
| **P2** | Chức năng phụ | filter, sort, personalization |
| **P3** | Cosmetic / low risk | spacing nhỏ, animation không ảnh hưởng nghiệp vụ |

### 2.3. Test user-visible behavior

Ưu tiên kiểm tra:

```text
Người dùng nhìn thấy gì?
Người dùng bấm được gì?
Kết quả cuối cùng là gì?
Hệ thống xử lý lỗi như thế nào?
```

Không nên ràng buộc test vào implementation detail như internal state, private function name hoặc cấu trúc component nếu các chi tiết đó không phải là contract mà người dùng phụ thuộc vào.

### 2.4. Test isolation

Mỗi test phải:

- chạy độc lập.
- tự chuẩn bị dữ liệu.
- tự dọn state/mock sau khi chạy.
- không phụ thuộc thứ tự test.
- không phụ thuộc test trước đã chạy thành công.

---

<a id="section-03"></a>

## 03. MÔ HÌNH PHÂN LỚP KIỂM THỬ (FRONTEND TEST PYRAMID & LAYERS)

Một Frontend production-grade cần được kiểm chứng theo nhiều lớp. Mỗi lớp có phạm vi, chi phí và mục tiêu khác nhau; lớp thấp phải PASS trước khi mở rộng sang lớp có chi phí cao hơn.

### 3.1. QUICK REFERENCE — TEST LAYER MATRIX

| Layer | Loại kiểm thử | Mục tiêu chính |
|---:|---|---|
| 0 | **Static Verification** | Type, lint, format, import/export, build và secret checks |
| 1 | **Unit Testing** | Pure logic, mapper, validator, reducer, selector và business rule độc lập |
| 2 | **Component Testing** | Render, props, interaction, state và accessibility |
| 3 | **Hook / State Testing** | State transition, cache, retry, optimistic update và rollback |
| 4 | **API Client / Contract Testing** | Request contract, response mapping, runtime schema và error mapping |
| 5 | **Integration Testing** | Tương tác giữa nhiều layer/component |
| 6 | **Functional Testing** | Một feature hoàn chỉnh theo acceptance criteria |
| 7 | **Smoke Testing** | Xác nhận build/runtime và critical flow ở trạng thái khả dụng |
| 8 | **End-to-End Testing** | Critical user journey xuyên nhiều layer |
| 9 | **Visual Regression** | Layout, typography, spacing, theme và pixel-level UI |
| 10 | **Accessibility Testing** | Semantic role, label, focus, screen reader và touch target |
| 11 | **Performance / Load Testing** | Startup, render, memory, FPS, bundle và request concurrency |
| 12 | **Security / Privacy Verification** | Secret, session, authorization-related UI và sensitive data |
| 13 | **Compatibility / Device Testing** | Platform, screen size, permission, lifecycle và network |
| 14 | **i18n / Localization Testing** | Translation key, locale, plural, formatting và layout |
| 15 | **A/B Testing** | Production experimentation sau khi correctness gates đã PASS |

> [!NOTE]
> A/B Testing là lớp **experimentation**, không phải correctness gate và không thay thế các lớp kiểm thử trước đó.

Một frontend production-grade nên có các lớp kiểm thử sau.

### 3.2. Layer 0 — Static Verification

Đây là lớp rẻ nhất và phải chạy đầu tiên.

Kiểm tra:

- TypeScript type-check.
- lint.
- formatter.
- import/export.
- unused variables/imports.
- circular dependency nếu project có rule.
- build/compile.
- file naming.
- duplicate code theo tooling của dự án.
- secret scanning nếu CI hỗ trợ.

Ví dụ gate tối thiểu:

```bash
tsc --noEmit
eslint .
prettier --check .
```

> [!WARNING]
> **Quality Gate:** Nếu Static Verification **FAIL**, không chạy tiếp các lớp test có chi phí cao hơn và không được merge.

---

### 3.3. Layer 1 — Unit Testing

**Thời điểm:** ngay khi hoàn thành một hàm/module nhỏ.

Test:

- pure function.
- mapper.
- formatter.
- parser.
- validator.
- reducer.
- selector.
- utility.
- business rule độc lập.

Ví dụ:

```text
formatPrice()
normalizeUser()
isValidEmail()
mapApiUserToStoreUser()
calculatePollPercentage()
```

Bắt buộc có:

- happy path.
- boundary.
- invalid input.
- `null` / `undefined` khi contract cho phép.
- empty string / empty array.
- số âm / 0 / min / max nếu liên quan.
- floating-point edge case nếu liên quan.
- error/exception nếu function có thể throw.

> [!WARNING]
> **Quality Gate:** Unit Test **FAIL** → không merge.

---

### 3.4. Layer 2 — Component Testing

**Thời điểm:** khi module Python / model đã chạy được với input mẫu.

Kiểm tra:

- render đúng nội dung.
- props ảnh hưởng UI đúng.
- trạng thái disabled/enabled.
- loading.
- empty.
- error.
- press/click.
- input typing.
- validation message.
- accessibility label/role.
- callback được gọi với dữ liệu đúng.

Ví dụ:

```text
LoginForm
PollOptionRow
CreateLocationForm
ForwardMessageCard
ConfirmBlockModal
```

**Ưu tiên query theo cách người dùng nhận biết component:** role, label, text, placeholder; `testID` chỉ nên là phương án khi không có selector ngữ nghĩa phù hợp.

---

### 3.5. Layer 3 — Hook / State Testing

Kiểm tra:

- custom hooks.
- reducer.
- store action.
- derived state.
- loading transition.
- cache invalidation.
- retry.
- optimistic update.
- rollback khi API fail.
- race condition.

State flow phải test tối thiểu:

```text
idle → loading → success
idle → loading → error
success → refresh → success
success → mutation → rollback nếu fail
```

---

### 3.6. Layer 4 — API Client / Contract Testing

Frontend không được xem dữ liệu runtime là đáng tin chỉ vì TypeScript compilation đã PASS.

Phải test:

- URL.
- HTTP method.
- header.
- auth token.
- request body.
- query/path params.
- response mapping.
- error mapping.
- timeout.
- 400 / 401 / 403 / 404 / 409 / 422 / 429 / 500.
- malformed response.
- missing field.
- field sai kiểu.
- backward-compatible response nếu backend đang migration.

Ví dụ contract:

```ts
type UserDto = {
  id: string;
  email: string;
  status: 'active' | 'blocked';
};
```

Các case cần nghĩ tới:

```text
id missing
email = null
status = giá trị ngoài union
response.data không tồn tại
response success nhưng body sai schema
```

> [!IMPORTANT]
> **Runtime Contract Rule:** TypeScript bảo vệ compile-time; dữ liệu API vẫn phải được xem là runtime input chưa đáng tin cho đến khi được validate hoặc parse đúng theo contract của project.

---

### 3.7. Layer 5 — Integration Testing

**Thời điểm:** khi từ hai component/layer trở lên bắt đầu giao tiếp.

Ví dụ:

```text
Form → Hook → API Service
Screen → Store → API
Button → Navigation → Destination Screen
Poll UI → Vote API → Result Refresh
```

Integration test phải chứng minh:

- layer giao tiếp đúng.
- dữ liệu truyền qua đúng type/shape.
- loading/error propagation đúng.
- state cập nhật đúng.
- UI phản ánh response đúng.

---

### 3.8. Layer 6 — Functional Testing

Test một **feature hoàn chỉnh** theo acceptance criteria, nhưng chưa nhất thiết xuyên toàn hệ thống.

Ví dụ Feature `Create Location`:

```text
Nhập tên
→ nhập detail
→ chọn parent
→ chọn location map
→ chọn icon/color
→ add alias
→ submit
→ hiển thị success
```

Functional test phải bao phủ:

- happy path.
- validation.
- user cancellation.
- API error.
- retry.
- duplicate submit.
- back navigation.
- disabled state.

---

### 3.9. Layer 7 — Smoke Testing

**Thời điểm:**

- sau build.
- sau deploy.
- sau cài app mới.
- sau nâng dependency lớn.
- sau thay navigation/auth infrastructure.

Frontend smoke suite chỉ chứa các luồng sống còn, chạy nhanh.

Ví dụ:

```text
App mở được
Login screen render được
Có thể login
Home render được
Navigation chính hoạt động
API cơ bản trả dữ liệu
Logout hoạt động
```

**Mục tiêu:** xác nhận nhanh build/runtime đang ở trạng thái khả dụng; Smoke Test không thay thế Regression Suite.

---

### 3.10. Layer 8 — End-to-End Testing

Test từ góc nhìn người dùng thật xuyên qua nhiều layer.

Ví dụ:

```text
Open App
→ Login
→ Open Chat
→ Create Poll
→ Poll xuất hiện trong message
→ User vote
→ Result cập nhật
→ Logout
```

E2E cần:

- môi trường test ổn định.
- seed data rõ.
- cleanup data.
- test account riêng.
- API/backend state kiểm soát được.
- evidence khi fail.

Không nên biến mọi case thành E2E vì chi phí chạy và bảo trì cao.

---

### 3.11. Layer 9 — Visual Regression Testing

Dùng khi UI consistency quan trọng.

Kiểm tra:

- layout shift.
- màu.
- typography.
- card.
- icon.
- modal.
- spacing.
- dark/light theme.
- responsive size.

Các màn hình quan trọng nên snapshot theo **hình ảnh thực tế**, không chỉ snapshot tree JSX.

---

### 3.12. Layer 10 — Accessibility Testing

Bắt buộc đối với component tương tác.

Kiểm tra:

- role.
- label.
- focus order.
- keyboard access trên web.
- screen reader semantics.
- font scaling.
- touch target.
- contrast nếu tooling hỗ trợ.

React Native cần đặc biệt để ý:

```text
accessibilityLabel
accessibilityRole
accessible
font scaling
TalkBack / VoiceOver
```

---

### 3.13. Layer 11 — Performance / Load Testing

Frontend performance không chỉ là backend chịu bao nhiêu request.

Phải quan sát:

- startup time.
- time to interactive.
- screen transition.
- render time.
- JS thread blocking.
- dropped frames.
- memory.
- image size.
- bundle size.
- request concurrency.
- pagination.
- list performance.
- repeated re-render.

React Native cần chú ý:

```text
FlashList/FlatList rendering
large list
image loading
animation FPS
memory leak
background/foreground resume
```

---

### 3.14. Layer 12 — Security / Privacy Verification

Frontend không phải security boundary duy nhất nhưng phải tránh tạo lỗ hổng từ client.

Kiểm tra:

- token không log ra console.
- secret không hard-code.
- password không persist sai nơi.
- sensitive data không hiển thị trong error log.
- logout xóa session local đúng.
- role/permission UI không lộ action không được phép.
- deep link không bypass flow.
- clipboard/screenshot behavior nếu nghiệp vụ nhạy cảm.
- network error không expose stack/internal data.

> [!WARNING]
> **Security Rule:** Ẩn button/action trên UI không phải là authorization. Backend vẫn phải thực thi access control độc lập.

---

### 3.15. Layer 13 — Compatibility / Device Testing

Với React Native, tối thiểu phải có matrix:

```text
iOS
Android
Small screen
Large screen
Light mode
Dark mode
Normal font size
Large accessibility font
Wi-Fi tốt
Network chậm
Offline
```

Case platform-specific:

- Android hardware back.
- iOS safe area.
- keyboard behavior.
- permission dialog.
- camera/photo permission.
- file picker.
- notification.
- app background/foreground.
- orientation nếu app hỗ trợ.
- deep link.

---

### 3.16. Layer 14 — i18n / Localization Testing

Nếu app dùng i18n phải test:

- key tồn tại.
- không hiển thị raw key.
- interpolation đúng.
- plural đúng.
- text dài không vỡ layout.
- switch language cập nhật screen.
- date/time/number format đúng locale.

Case cần test:

```text
vi
EN
text rất dài
placeholder dài
button dài
validation message dài
```

---

### 3.17. Layer 15 — A/B Testing

A/B Testing nên được xem là **production experimentation**, không thay thế correctness test.

Chỉ A/B khi:

```text
Unit PASS
Integration PASS
Functional PASS
Smoke PASS
E2E critical PASS
```

Dùng để so sánh:

- conversion.
- completion rate.
- retention.
- UX variant.
- model/AI output variant.
- routing strategy.

Không dùng A/B để hỏi “code có đúng không”.

---

<a id="section-04"></a>

## 04. QUY TRÌNH THIẾT KẾ TEST CASE (TEST CASE DESIGN WORKFLOW)

### 4.1. Bước 1 — Đọc yêu cầu trước khi đọc code

Phải xác định:

```text
Feature giải quyết vấn đề gì?
Ai dùng?
Input là gì?
Output là gì?
Điều kiện thành công?
Điều kiện lỗi?
Permission?
Platform?
```

Nếu requirement chưa rõ → **dừng và hỏi**, không tự giả định test oracle.

---

### 4.2. Bước 2 — Viết Acceptance Criteria

Khuyến nghị Given / When / Then:

```text
Given: user đang ở Create Location
And: name hợp lệ
When: user bấm Create
Then: request được gửi đúng payload
And: hiển thị success
And: quay về màn hình danh sách
```

---

### 4.3. Bước 3 — Xác định Test Oracle

Mỗi case phải biết **đúng là gì**.

Nguồn oracle ưu tiên:

1. requirement.
2. API contract/OpenAPI.
3. design spec.
4. business rule.
5. accepted behavior hiện tại.
6. stakeholder confirmation.

Không có oracle → test case chưa đủ điều kiện để viết expected result.

---

### 4.4. Bước 4 — Phân tích input theo lớp tương đương và boundary

Ví dụ field `quantity`:

```text
< min
= min
min + 1
normal
max - 1
= max
> max
null
undefined
string
NaN
Infinity
```

Ví dụ string:

```text
""
" "
valid text
min length
max length
max + 1
Unicode
Vietnamese accents
emoji
special characters
very long string
```

---

### 4.5. Bước 5 — Lập State Matrix

Mỗi component/screen phải nghĩ theo trạng thái:

| State | UI mong đợi |
|---|---|
| idle | màn hình bình thường |
| loading | indicator/skeleton, action phù hợp bị khóa |
| success | dữ liệu hiển thị |
| empty | empty state rõ ràng |
| validation error | lỗi tại field / message phù hợp |
| server error | error state + retry nếu có |
| offline | thông báo network |
| unauthorized | logout/redirect theo rule |
| forbidden | không cho thao tác |

---

### 4.6. Bước 6 — Lập Event Matrix

Kiểm tra sự kiện:

```text
press 1 lần
press nhanh nhiều lần
double tap
long press
submit khi loading
back khi đang loading
rotate/background app khi đang request
retry sau fail
```

---

### 4.7. Bước 7 — Chọn đúng loại test

Quy tắc:

```text
Pure logic                  → Unit
UI behavior                 → Component
Hook + API/store            → Integration
Feature complete            → Functional
Critical user journey       → E2E
Build sống/chết             → Smoke
UI pixel/layout             → Visual
A11y behavior               → Accessibility
Release readiness           → Performance/Compatibility
Production experiment       → A/B
```

---

### 4.8. Bước 8 — Viết test case

Test case không được viết kiểu:

```text
Bấm nút và kiểm tra đúng.
```

Phải có dữ liệu, điều kiện, bước, oracle và expected rõ ràng.

---

### 4.9. Bước 9 — Review test case trước khi code test

Reviewer kiểm:

- có duplicate không.
- thiếu boundary không.
- expected có đo được không.
- có phụ thuộc test khác không.
- có case negative không.
- có error recovery không.
- có permission/security không.
- có platform-specific không.

---

### 4.10. Bước 10 — Automation

Chỉ automation case khi:

- chạy lặp lại.
- logic ổn định.
- business critical.
- regression value cao.
- setup có thể kiểm soát.
- expected deterministic.

Manual exploratory vẫn cần cho UX, animation, gesture phức tạp và tình huống mới.

---

<a id="section-05"></a>

## 05. MẪU TEST CASE CHUẨN (STANDARD TEST CASE TEMPLATE)

```md
### TC-FE-CHAT-POLL-001 — Hiển thị poll sau khi tạo thành công

- Module: Chat
- Feature: Poll
- Test type: Functional / Integration
- Priority: P0
- Automation: Yes
- Platform: iOS / Android
- Requirement: POLL-CREATE-01

#### Preconditions
- User đã đăng nhập.
- User là participant của conversation.
- Conversation tồn tại.

#### Test data
- title: "Chọn framework"
- options: ["React", "Vue"]
- multiSelect: false

#### Steps
1. Mở conversation.
2. Mở Create Poll.
3. Nhập title và options.
4. Bấm Create.
5. Chờ create request hoàn tất.
6. Refresh/get poolings theo conversationId.

#### Expected result
- Create API trả success.
- Poll ID hợp lệ.
- conversationId khớp conversation hiện tại.
- Poll card render trong message list.
- Title và options đúng.
- Không tạo duplicate poll.
- Không còn loading indicator.

#### Evidence
- Screenshot / video / trace / log request.

#### Result
- PASS / FAIL / BLOCKED
```

---

<a id="section-06"></a>

## 06. QUY ƯỚC ID & ĐẶT TÊN (ID & NAMING CONVENTIONS)

### 6.1. Test Case ID

```text
TC-FE-<MODULE>-<FEATURE>-<NNN>
```

Ví dụ:

```text
TC-FE-AUTH-LOGIN-001
TC-FE-CHAT-POLL-014
TC-FE-ASSET-LOCATION-007
```

### 6.2. File naming đề xuất

```text
foo.ts
foo.test.ts

component.tsx
component.test.tsx

feature.integration.test.tsx

smoke.spec.ts
e2e.spec.ts
```

Nếu repo đã có convention khác, **không tự tạo convention song song**; phải bám convention hiện hữu.

---

<a id="section-07"></a>

## 07. KIẾN TRÚC TEST ĐỀ XUẤT (RECOMMENDED TEST ARCHITECTURE)

```text
src/
├── components/
│   ├── poll-option-row.component.tsx
│   └── poll-option-row.component.test.tsx
├── hooks/
│   ├── use-pooling-results.ts
│   └── use-pooling-results.test.ts
├── helpers/
│   ├── polling.helper.ts
│   └── polling.helper.test.ts
└── services/
    ├── polling.service.ts
    └── polling.service.test.ts

tests/
├── integration/
│   ├── chat/
│   └── auth/
├── functional/
├── smoke/
├── e2e/
├── visual/
├── performance/
├── fixtures/
├── factories/
├── mocks/
├── contracts/
└── test-utils/
```

### 7.1. Nguyên tắc

- Unit/component test có thể đặt gần source để dễ maintain.
- Integration/E2E đặt tập trung để thể hiện flow xuyên module.
- Fixture/factory dùng chung nhưng phải nhỏ, rõ, có type.
- Không tạo mock monolithic chứa toàn bộ dữ liệu của ứng dụng.

---

<a id="section-08"></a>

## 08. QUY TẮC KIỂM TRA FILE & CODE (FILE & CODE VERIFICATION RULES)

Mỗi file thay đổi phải qua checklist:

### 8.1. File structure

- [ ] đúng folder architecture;
- [ ] đúng naming convention;
- [ ] import alias đúng;
- [ ] không import vòng;
- [ ] không duplicate component/helper;
- [ ] export đúng default/named theo convention;
- [ ] không tạo file không được sử dụng.

### 8.2. Code quality

- [ ] không có unreachable code;
- [ ] không có debug code vô tình giữ lại;
- [ ] không log token/password;
- [ ] function có trách nhiệm rõ;
- [ ] side effect được kiểm soát;
- [ ] async/await xử lý error;
- [ ] cleanup listener/subscription;
- [ ] timer được cleanup;
- [ ] event không đăng ký lặp.

### 8.3. React / React Native

- [ ] `key` ổn định;
- [ ] dependency array của hook đúng;
- [ ] không mutate state trực tiếp;
- [ ] tránh unnecessary re-render ở hot path;
- [ ] loading/error/empty đầy đủ;
- [ ] press nhiều lần không gây duplicate request;
- [ ] navigation params đúng type;
- [ ] safe area/keyboard không che action chính;
- [ ] list lớn dùng strategy phù hợp.

---

<a id="section-09"></a>

## 09. QUY TẮC KIỂM TRA PYTHON (PYTHON VERIFICATION RULES)

### 9.1. Gate bắt buộc

```bash
python -m compileall -q src
ruff check
pytest tests/ -q
```

### 9.2. Không lạm dụng dynamic typing

Ưu tiên:

```text
type hint đầy đủ
dataclass / TypedDict
Optional[...] + kiểm tra None
Union + isinstance narrowing
Protocol / ABC cho interface
```

Chỉ dùng `Any` khi bắt buộc (ví dụ output của framework bên thứ ba) và phải có lý do rõ ràng.

### 9.3. Test các loại dữ liệu nguy hiểm

```text
None
NaN / Inf
empty tensor
empty list / dict
tensor sai shape
tensor sai dtype
ảnh hư / file không tồn tại
annotation thiếu field
giá trị ngoài range (box âm, box tràn ảnh)
```

### 9.4. Narrowing phải có test

Ví dụ:

```python
def get_name(payload: dict | None) -> str:
    if not payload:
        return ""
    value = payload.get("name")
    return value.strip() if isinstance(value, str) else ""
```

Test:

```text
None
{}
{"name": None}
{"name": 123}
{"name": "   "}
{"name": "ok"}
```

### 9.5. Optional data

Không chỉ test:

```python
sample.annotation_path
```

Phải test:

```text
sample là None
annotation_path là None
annotation file rỗng
annotation có 0 box
annotation có box trùng
```

---

<a id="section-10"></a>

## 10. QUY TẮC COMPONENT TESTING (MODULE / COMPONENT TESTING RULES)

Mỗi module CV business-critical (dataset loader, transform, model, loss, metric, inference adapter) phải có ít nhất:

```text
happy path với input hợp lệ
shape / dtype / range đúng
batch size = 1 và > 1
edge case: ảnh rỗng, ảnh 1 pixel, ảnh grayscale vs RGB
empty input (0 sample / 0 box)
error path (file hỏng, annotation sai format)
determinism: cùng seed -> cùng output
device: CPU bắt buộc pass, CUDA nếu có
```

Form component thêm:

```text
required
format
min/max
trim
invalid value
submit disabled
submit success
submit error
multiple submit
```

Modal thêm:

```text
open
close
confirm
cancel
backdrop
hardware back nếu Android
loading khi confirm
```

---

<a id="section-11"></a>

## 11. QUY TẮC API & SERVICE TESTING (API & SERVICE TESTING RULES)

Mỗi endpoint FE sử dụng phải có test tối thiểu:

```text
request đúng URL
method đúng
params đúng
body đúng
header/auth đúng
success mapping đúng
4xx mapping đúng
5xx mapping đúng
timeout/network fail
response malformed
```

Với mutation:

```text
create
update
delete
retry
duplicate submit
optimistic update
rollback
cache refresh
```

---

<a id="section-12"></a>

## 12. QUY TẮC NAVIGATION TESTING (NAVIGATION TESTING RULES)

Phải test:

- route đúng.
- params đúng.
- back đúng.
- deep link nếu có.
- auth guard.
- permission guard.
- modal route.
- nested stack.
- tab state.
- excluded bottom bar route nếu app có toolbar/bottom navigation.

Case đặc biệt:

```text
navigate nhanh nhiều lần
back trong loading
route param missing
route param invalid
refresh screen
app resume
```

---

<a id="section-13"></a>

## 13. QUY TẮC NETWORK & ASYNC TESTING (NETWORK & ASYNC TESTING RULES)

Frontend production phải test network như một dependency không ổn định.

Matrix tối thiểu:

| Network | Expected |
|---|---|
| Fast | success bình thường |
| Slow | loading hợp lý, không duplicate |
| Timeout | error + retry |
| Offline | offline state |
| Reconnect | recover đúng |
| 401 | refresh/logout theo flow |
| 403 | forbidden |
| 429 | rate-limit handling |
| 500 | generic error an toàn |

Async race cases:

```text
request A chậm, request B nhanh
screen unmount trước response
user thay filter khi request cũ chưa xong
retry liên tục
```

---

<a id="section-14"></a>

## 14. QUY TẮC FORM TESTING (FORM TESTING RULES)

Một form chuẩn phải test:

### 14.1. Input

- valid.
- empty.
- whitespace.
- min/max length.
- Unicode.
- emoji nếu field cho phép.
- paste.
- special characters.

### 14.2. Validation

- client-side.
- server-side.
- error message.
- clear error sau khi sửa.
- field focus.

### 14.3. Submit

- button disabled khi invalid.
- loading khi submit.
- không double-submit.
- success behavior.
- error behavior.
- retry.
- navigate sau success.

---

<a id="section-15"></a>

## 15. QUY TẮC DATE, TIME & NUMBER (DATE, TIME & NUMBER RULES)

Phải test:

```text
timezone
locale
epoch ms ↔ Date
invalid date
boundary date
leap year nếu liên quan
currency formatting
floating-point precision
rounding
NaN
Infinity
```

Không được giả định backend và frontend dùng cùng representation nếu contract chưa xác nhận.

---

<a id="section-16"></a>

## 16. QUY TẮC MOCKING (MOCKING RULES)

Mock được dùng để cô lập dependency, không được dùng để che giấu lỗi hoặc tạo false-positive.

### 16.1. Mock hợp lý

- network.
- date/time.
- random.
- native permission.
- device API.
- analytics.
- external SDK.

### 16.2. Không nên mock quá sâu

Nếu mock:

```text
component
hook
service
mapper
store
```

cùng lúc, test có thể không còn kiểm chứng feature thật.

### 16.3. Cleanup

Sau mỗi test:

```text
restore mocks
reset fake timers
reset store
cleanup rendered tree
reset network handlers
```

---

<a id="section-17"></a>

## 17. CẤU TRÚC UNIT TEST THEO AAA (ARRANGE · ACT · ASSERT)

```text
Arrange
→ chuẩn bị input, state, mock

Act
→ gọi function / render / user action

Assert
→ kiểm tra output / UI / side effect
```

Ví dụ logic:

```ts
it('returns 0 when totalVotes is 0', () => {
  const totalVotes = 0;
  const submissionCount = 3;

  const percentage = calculatePercentage(submissionCount, totalVotes);

  expect(percentage).toBe(0);
});
```

---

<a id="section-18"></a>

## 18. MA TRẬN TEST BẮT BUỘC (MANDATORY TEST MATRIX)

| Nhóm | Bắt buộc |
|---|---|
| Happy path | Có |
| Boundary | Có |
| Invalid input | Có |
| Empty state | Có nếu feature có data |
| Loading | Có nếu async |
| API error | Có nếu gọi API |
| Unauthorized/Forbidden | Có nếu auth/permission |
| Retry | Có nếu UX hỗ trợ |
| Duplicate action | Có với mutation |
| Navigation | Có nếu đổi screen |
| Accessibility | Có với control tương tác |
| i18n | Có nếu text dịch |
| iOS/Android | Có nếu behavior platform-specific |
| Offline/network | Có nếu feature phụ thuộc network |

---

<a id="section-19"></a>

## 19. CHIẾN LƯỢC TEST DATA (TEST DATA STRATEGY)

### 19.1. Factory thay cho hard-code lặp lại

```ts
const createUser = (overrides = {}) => ({
  id: 'user-001',
  email: 'user@example.com',
  status: 'active',
  ...overrides,
});
```

### 19.2. Nhóm data cần có

```text
valid
invalid
boundary
empty
large
special characters
permission variants
role variants
network variants
```

### 19.3. Không dùng production data

- không copy dữ liệu cá nhân thật.
- không commit token.
- không commit API key.
- không commit password thật.

---

<a id="section-20"></a>

## 20. QUẢN TRỊ TEST ENVIRONMENT (TEST ENVIRONMENT GOVERNANCE)

Tách rõ:

```text
local
CI
staging
production smoke
```

Mỗi môi trường phải biết:

- base URL.
- account test.
- feature flags.
- data seed.
- cleanup mechanism.
- platform/device matrix.

---

<a id="section-21"></a>

## 21. QUY TRÌNH THỰC THI TEST TUẦN TỰ (SEQUENTIAL TEST EXECUTION)

### 21.1. PHASE A — Trước khi code

```text
A1. Đọc requirement
A2. Chốt acceptance criteria
A3. Xác định input/output/error
A4. Xác định test matrix
A5. Chọn layer test
```

Nếu thiếu thông tin → **STOP**.

---

### 21.2. PHASE B — Khi code từng unit

```text
B1. Typecheck file
B2. Lint
B3. Unit test
B4. Verify boundary
B5. Verify error
```

Lớp nào **FAIL** → xử lý tại chính lớp đó trước khi tiếp tục.

---

### 21.3. PHASE C — Khi component render được

```text
C1. Component render test
C2. Interaction
C3. Loading/error/empty
C4. Accessibility
C5. i18n
```

---

### 21.4. PHASE D — Khi nối API/store/navigation

```text
D1. Contract/API test
D2. Integration test
D3. Functional test
D4. Failure recovery
D5. Race/duplicate action
```

---

### 21.5. PHASE E — Trước Pull Request

Chạy theo thứ tự:

```text
1. format check
2. lint
3. TypeScript typecheck
4. unit
5. component
6. integration
7. functional critical
8. build
```

Nếu chưa **PASS** → không chuyển PR sang trạng thái ready-for-review.

---

### 21.6. PHASE F — CI Pull Request Gate

CI bắt buộc:

```text
install clean
static check
typecheck
unit
component/integration
build
critical smoke
```

Có thể bổ sung:

```text
coverage
bundle-size budget
visual regression
security scan
```

---

### 21.7. PHASE G — Pre-release

```text
Regression
E2E critical journeys
Accessibility
Compatibility
Performance
Visual
```

---

### 21.8. PHASE H — Sau deploy

```text
Post-deploy smoke
health/API sanity
critical login/navigation
monitoring/error tracking
```

Nếu fail P0 → rollback/hotfix theo release rule.

---

### 21.9. PHASE I — Production Experiment

Sau khi correctness đã được chứng minh mới chạy:

```text
A/B
feature flag experiment
analytics comparison
```

---

<a id="section-22"></a>

## 22. CI/CD QUALITY GATES

### 22.1. Gate 1 — Commit

```text
format + lint + targeted tests
```

### 22.2. Gate 2 — Pull Request

```text
typecheck
unit
component
integration
build
```

### 22.3. Gate 3 — Merge/Main

```text
functional
smoke
contract
```

### 22.4. Gate 4 — Release Candidate

```text
E2E
regression
visual
a11y
performance
compatibility
```

### 22.5. Gate 5 — Production

```text
post-deploy smoke
monitoring
A/B nếu có
```

---

<a id="section-23"></a>

## 23. DEFINITION OF DONE CHO FRONTEND FEATURE

Một feature **chưa được xem là Done** chỉ vì UI hoạt động trên môi trường phát triển.

Definition of Done:

- [ ] requirement rõ;
- [ ] acceptance criteria rõ;
- [ ] code đúng architecture;
- [ ] typecheck pass;
- [ ] lint pass;
- [ ] unit PASS;
- [ ] component pass;
- [ ] integration pass nếu có dependency;
- [ ] functional happy + negative pass;
- [ ] loading/empty/error state hoàn chỉnh;
- [ ] i18n hoàn chỉnh;
- [ ] accessibility cơ bản pass;
- [ ] iOS/Android được verify khi liên quan;
- [ ] không có secret/log nhạy cảm;
- [ ] regression liên quan pass;
- [ ] build pass;
- [ ] evidence lưu đầy đủ;
- [ ] reviewer chấp nhận.

---

<a id="section-24"></a>

## 24. PHÂN LOẠI MỨC ĐỘ NGHIÊM TRỌNG CỦA BUG (BUG SEVERITY)

| Severity | Mô tả |
|---|---|
| **S0 Blocker** | App không mở, login không được, crash toàn hệ thống |
| **S1 Critical** | mất dữ liệu, bypass security, chức năng lõi không dùng được |
| **S2 Major** | feature chính lỗi nhưng có workaround |
| **S3 Minor** | lỗi phụ, validation/UI một phần |
| **S4 Cosmetic** | màu/spacing/animation nhỏ |

---

<a id="section-25"></a>

## 25. QUY TRÌNH XỬ LÝ TEST FAILURE (TEST FAILURE HANDLING)

Khi test **FAIL**, **không được sửa expected chỉ để biến kết quả thành PASS** trước khi xác minh nguyên nhân gốc.

Flow:

```text
FAIL
 ↓
Reproduce
 ↓
Test sai hay Code sai?
 ├─ Test sai → sửa test dựa trên requirement
 └─ Code sai → sửa code
 ↓
Run targeted test
 ↓
Run related regression
 ↓
Run parent layer
```

Ví dụ:

```text
Unit fail
→ fix
→ unit pass
→ chạy component/integration liên quan
```

Không nhảy thẳng sang bước kế tiếp.

---

<a id="section-26"></a>

## 26. CHÍNH SÁCH FLAKY TEST (FLAKY TEST POLICY)

Flaky test làm giảm niềm tin vào CI.

Khi một test flaky:

1. đánh dấu defect.
2. tìm nguồn nondeterminism.
3. kiểm tra timer/network/state.
4. loại manual sleep.
5. dùng deterministic fixture.
6. đảm bảo cleanup.
7. chỉ quarantine tạm thời khi có owner và deadline.

Không được mặc định “rerun đến khi xanh”.

---

<a id="section-27"></a>

## 27. CHÍNH SÁCH COVERAGE (COVERAGE POLICY)

Coverage là tín hiệu, **không phải mục tiêu duy nhất**.

Không viết test có giá trị kiểm chứng thấp chỉ để tăng phần trăm coverage.

Ưu tiên coverage ở:

```text
business logic
permission logic
money/date
transform/mapping
critical hooks
critical screens
error handling
```

Decision tốt hơn:

```text
Risk coverage > Line coverage
```

---

<a id="section-28"></a>

## 28. FRONTEND REGRESSION SUITE

Mỗi feature mới phải xác định “blast radius”.

Ví dụ sửa Auth Service FE:

```text
Login
Refresh token
Session restore
Logout
Protected navigation
Profile
Permission UI
```

Ví dụ sửa Poll:

```text
Create Poll
List Poll
Poll detail
Vote
Change vote
Revoke vote
Edit option
Close poll
Render Poll in Chat
Realtime update
```

Không chỉ test file vừa sửa; phải test các flow phụ thuộc.

---

<a id="section-29"></a>

## 29. COMPUTER VISION VERIFICATION CHECKLIST

### 29.1. Data & Preprocessing

- [ ] Split theo nguồn (video/subject/session), không leakage; manifest được lưu.
- [ ] Transform canonical dùng chung, không copy-paste pipeline.
- [ ] Statistic (mean/std, threshold) chỉ fit trên `train`.
- [ ] RGB/BGR đúng ở mọi boundary.
- [ ] Resize/pad/crop có inverse transform để map box/mask/keypoint về ảnh gốc.

### 29.2. Model & Training

- [ ] Forward pass đúng shape với batch 1 và batch > 1.
- [ ] Loss giảm trên một batch nhỏ (overfit sanity check).
- [ ] `set_seed()` được gọi; kết quả tái lập với cùng seed.
- [ ] Device động (`cuda` nếu có, ngược lại `cpu`); test pass trên CPU.
- [ ] Checkpoint lưu đủ state và load lại được với `weights_only=True`.

### 29.3. Evaluation

- [ ] Metric đúng loại task (accuracy/macro-F1/AUC, mAP, IoU, EER...).
- [ ] Threshold chọn trên `val`, báo rõ giá trị.
- [ ] Confusion matrix + prediction grid được lưu.
- [ ] Metric kèm 5W1H context.

### 29.4. Inference & Demo

- [ ] Notebook load checkpoint đã freeze và test split đã freeze; không chọn mẫu thủ công.
- [ ] Latency (ms/image, device, batch size) được báo nếu claim real-time.
- [ ] Không training loop trong notebook.

---

<a id="section-30"></a>

## 30. MẪU TEST MATRIX CHO SCREEN (SCREEN TEST MATRIX)

Ví dụ `Create Location`:

| ID | Case | Type | Priority |
|---|---|---|---|
| 001 | Render form | Component | P1 |
| 002 | Name required | Component | P1 |
| 003 | Add alias | Functional | P1 |
| 004 | Remove alias | Functional | P1 |
| 005 | Select parent | Integration | P1 |
| 006 | Pick map | Integration | P1 |
| 007 | Current location permission allowed | Integration | P1 |
| 008 | Permission denied | Integration | P1 |
| 009 | Submit valid payload | Functional | P0 |
| 010 | API 400 | Functional | P1 |
| 011 | API 401 | Integration | P0 |
| 012 | API 500 | Functional | P1 |
| 013 | Double submit | Functional | P0 |
| 014 | Bottom bar không che Create button | Visual | P1 |
| 015 | iOS safe area | Compatibility | P1 |
| 016 | Android keyboard/back | Compatibility | P1 |

---

<a id="section-31"></a>

## 31. QUY TRÌNH DÙNG AI HỖ TRỢ TESTING (AI-ASSISTED TESTING WORKFLOW)

AI được dùng để:

- gợi ý missing case.
- lập boundary matrix.
- phản biện test case.
- tạo test skeleton.
- phân tích failure.
- đề xuất mock strategy.

Nhưng AI **không được tự quyết định expected behavior** nếu requirement không nói rõ.

Prompt nên có:

```text
Context
Requirement
Input/Output
Constraints
Known exceptions
Existing test convention
Expected output format
```

AI trả test xong vẫn phải:

```text
Read
Trace
Verify type
Verify assertion
Run
Review failure
Accept / Modify / Reject
```

---

<a id="section-32"></a>

## 32. STOP-AND-ASK RULE KHI THIẾU THÔNG TIN

Nếu một trong các yếu tố sau chưa rõ:

```text
expected behavior
API contract
permission
navigation target
business rule
error handling
platform behavior
```

thì:

> [!CAUTION]
> **STOP → KHÔNG TỰ GIẢ ĐỊNH → HỎI LẠI → CHỈ TEST SAU KHI CÓ TEST ORACLE.**

Đây là rule đặc biệt quan trọng khi dùng AI sinh test case.

---

<a id="section-33"></a>

## 33. MASTER TEST EXECUTION ORDER

Thứ tự chuẩn đề xuất cho Frontend:

```text
01 Requirement Review
02 Acceptance Criteria
03 Test Design
04 Static File Check
05 TypeScript Type Check
06 Unit Tests
07 Component Tests
08 Hook/State Tests
09 API Contract Tests
10 Integration Tests
11 Functional Tests
12 Build Verification
13 Smoke Tests
14 Visual + Accessibility
15 E2E Critical Journeys
16 Regression
17 Performance / Compatibility
18 Release
19 Post-deploy Smoke
20 Monitoring
21 A/B Experiment nếu có
```

**Không đảo thứ tự bằng cách chạy E2E trước khi Type Check và Unit Test PASS**, vì lỗi ở lớp thấp sẽ làm tăng đáng kể chi phí debug ở lớp cao.

---

<a id="section-34"></a>

## 34. MASTER TESTING RULES — BẮT BUỘC TUÂN THỦ

1. **Không merge khi typecheck fail.**
2. **Không merge khi test liên quan fail.**
3. **Không sửa expected chỉ để làm test PASS.**
4. **Test phải độc lập.**
5. **Test behavior, không khóa vào implementation detail.**
6. **Mọi async feature phải có loading + error + retry strategy nếu nghiệp vụ cần.**
7. **Mọi mutation quan trọng phải chống duplicate action.**
8. **Mọi API data phải được xem là runtime input cần kiểm soát.**
9. **Mọi feature có auth phải test 401/403.**
10. **Mọi form phải có boundary + invalid input.**
11. **Mọi screen React Native quan trọng phải verify iOS và Android.**
12. **Không dùng dữ liệu production thật trong test.**
13. **Không log secret/token/password.**
14. **Flaky test phải được xử lý, không được coi là bình thường.**
15. **A/B Testing chỉ thực hiện sau correctness gates.**
16. **Nếu requirement mơ hồ, dừng và hỏi; không tự giả định.**
17. **Sau khi fix test FAIL phải chạy lại test cha và regression liên quan.**
18. **Test case phải có expected result đo được.**
19. **Feature chỉ được xem là Done khi đáp ứng Definition of Done, không chỉ vì hoạt động trên máy phát triển.**
20. **Người merge code chịu trách nhiệm với cả code và test của thay đổi đó.**

---

<a id="section-35"></a>

## 35. PRE-MERGE CHECKLIST

```text
[ ] Requirement không mơ hồ
[ ] Acceptance Criteria đủ
[ ] File đúng architecture
[ ] Naming đúng convention
[ ] No secret
[ ] No debug log nhạy cảm
[ ] Format pass
[ ] Lint pass
[ ] Typecheck pass
[ ] Unit pass
[ ] Component pass
[ ] API/Contract pass
[ ] Integration pass
[ ] Functional pass
[ ] Build pass
[ ] Critical Smoke pass
[ ] Loading / Empty / Error đầy đủ
[ ] Boundary cases đã test
[ ] 401 / 403 / 5xx đã xem xét
[ ] Duplicate action đã test
[ ] i18n đã verify
[ ] Accessibility đã verify
[ ] iOS / Android impact đã verify
[ ] Regression liên quan pass
[ ] Evidence đầy đủ
[ ] Reviewer approve
```

---

<a id="section-36"></a>

## 36. NGUYÊN TẮC KẾT LUẬN (FINAL PRINCIPLE)

```text
SPECIFICATION
    ↓
TYPE SAFETY
    ↓
UNIT CORRECTNESS
    ↓
COMPONENT BEHAVIOR
    ↓
INTEGRATION
    ↓
FUNCTIONAL FLOW
    ↓
E2E
    ↓
RELEASE CONFIDENCE
```

Frontend testing đúng chuẩn không phải là “viết vài file `.test.tsx`”. Đó là một **hệ thống kiểm chứng nhiều lớp**, bắt đầu từ đặc tả và type contract, đi qua code/component/API/feature, rồi kết thúc ở E2E, release và production verification.

> [!IMPORTANT]
> **Quy tắc cuối:** Chỉ chấp nhận thay đổi khi người lập trình có thể giải thích **vì sao thay đổi là đúng, đã kiểm thử những gì, chưa kiểm thử những gì, và bằng chứng nào chứng minh thay đổi đủ an toàn để merge hoặc deploy**.

---

<a id="section-37"></a>

## 37. TÀI LIỆU THAM KHẢO KỸ THUẬT (TECHNICAL REFERENCES)

Các nguyên tắc trong workflow này được đối chiếu với tài liệu chính thức của hệ sinh thái Frontend/TypeScript:

| Nguồn | Tài liệu |
|---|---|
| **PyTorch** | [Testing](https://pytorch.org/docs/stable/testing.html) · [torch.utils.data](https://pytorch.org/docs/stable/data.html) |
| **pytest** | [Documentation](https://docs.pytest.org/en/stable/) · [Fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html) |
| **torchvision** | [Transforms](https://pytorch.org/vision/stable/transforms.html) · [Datasets](https://pytorch.org/vision/stable/datasets.html) |
| **scikit-learn** | [Metrics](https://scikit-learn.org/stable/modules/model_evaluation.html) |
| **OpenCV** | [Documentation](https://docs.opencv.org/4.x/) |

---

<div align="center">

<strong>TESTING WORKFLOW · TEST CASE DESIGN · EXECUTION · CI/CD QUALITY GATES</strong>

<br/>

<sub>Python · PyTorch · Computer Vision · Notebook · CI/CD</sub>

<br/><br/>

<code>workflow&amp;rule_to_write&amp;run_test_case.md</code>

<br/><br/>

<a href="#top">⬆ Back to top</a>

</div>
