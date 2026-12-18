<div align="center">

<h1>RULE CODE — PROJECT EXECUTION GOVERNANCE</h1>
<p><em>Mandatory execution contract for reading, planning, coding, refactoring, debugging, validation, regression control, and Phase delivery.</em></p>

<p>
  <img src="https://img.shields.io/badge/Governance-MANDATORY%20%2F%20HARD%20RULE-B91C1C?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Mandatory Governance" />
  <img src="https://img.shields.io/badge/Execution-STRICTLY%20SEQUENTIAL-1D4ED8?style=for-the-badge&logo=git&logoColor=white" alt="Sequential Execution" />
  <img src="https://img.shields.io/badge/Approval-HUMAN%20REQUIRED-7C3AED?style=for-the-badge&logo=checkmarx&logoColor=white" alt="Human Approval Required" />
  <img src="https://img.shields.io/badge/Validation-EVIDENCE%20REQUIRED-047857?style=for-the-badge&logo=testinglibrary&logoColor=white" alt="Evidence Required" />
</p>

<p><strong>READ → UNDERSTAND → VERIFY → ANALYZE → DOCUMENT → PLAN → USER APPROVAL → EXECUTE SEQUENTIALLY → VALIDATE → REGRESSION CHECK → REPORT</strong></p>

</div>

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **File** | `rule_code.md` |
| **Scope** | Entire codebase, notebooks, technical documentation, Phase execution, refactor, bug fix, configuration, dependency and artifact-impacting changes |
| **Enforcement level** | `MANDATORY / HARD RULE` |
| **Default uncertain-state behavior** | `STOP — VERIFY — REPORT — WAIT FOR USER APPROVAL` |
| **Execution mode** | `STRICTLY SEQUENTIAL` |
| **Automatic execution without an approved pre-process plan** | `FORBIDDEN` |
| **Reference rule source** | [`working_rule.md`](../working_rule_between_human&Agent/working_rule.md) |
| **Created** | `2026-10-07T15:52:38+07:00` |
| **Last source update** | `2026-12-18T22:45:00+07:00` |

> [!CAUTION]
> **No approved plan means no execution. No validation evidence means no completion. Any rule conflict or uncertainty requires the workflow to stop and return to verification.**

---

## EXECUTIVE GOVERNANCE DASHBOARD

<div align="center">
<table>
<tr>
<td align="center"><strong>136</strong><br/>Governance Rules</td>
<td align="center"><strong>17</strong><br/>Phase Gates</td>
<td align="center"><strong>18</strong><br/>Bug-Fix Gates</td>
<td align="center"><strong>15</strong><br/>Refactor Gates</td>
</tr>
<tr>
<td align="center"><strong>36</strong><br/>Final Hard Rules</td>
<td align="center"><strong>1</strong><br/>Active Task at a Time</td>
<td align="center"><strong>0</strong><br/>Unapproved Execution</td>
<td align="center"><strong>Evidence</strong><br/>Required for Sign-off</td>
</tr>
</table>
</div>

### Core enforcement contract

| Condition | Required outcome |
|---|---|
| No required reading | **No analysis** |
| No analysis | **No plan** |
| No plan | **No execution** |
| No Human approval | **No execution** |
| Upstream broken | **No next Phase** |
| No validation evidence | **No completion** |
| Rule violation | **Stop and report** |

---

## NAVIGATION

| Domain | Rule Range | Focus |
|---|---:|---|
| [01. Governance & Rule Precedence](#domain-01) | 1–9 | Rule sources, precedence, prompt validation, conflicts |
| [02. Planning, Phase Baselines & User Approval](#domain-02) | 10–19 | Pre-process plan, Phase mapping, Human approval |
| [03. Sequential Execution & Regression Safety](#domain-03) | 20–33 | Sequentiality, upstream health, regression, downstream checks |
| [04. Source Code & Context Discipline](#domain-04) | 34–45 | Code discipline, context reload, sequential reading |
| [05. Bug Investigation, Fix & Refactor Governance](#domain-05) | 46–70 | Evidence, root cause, issue/fix plans, scope control |
| [06. Notebook, Data & Scientific Integrity](#domain-06) | 71–95 | Reproducibility, data/test firewall, artifacts, evidence |
| [07. Canonical Workflows, Task State & Enforcement Gates](#domain-07) | 96–124 | Gate systems, task state, silent-repair prohibitions, violations |
| [08. Prompt Templates, Compliance Definitions & Final Contract](#domain-08) | 125–136 | Prompt templates, compliance model, state machine, final rule |
| [Appendix A. Signature & Acknowledgement History](#appendix-a) | — | Historical governance acknowledgements |

---

<a id="domain-01"></a>
## 01. GOVERNANCE & RULE PRECEDENCE

> Mandatory sources, prompt validation, precedence, and conflict handling.

<a id="rule-001"></a>
### Rule 001 — Mục đích của `rule_code.md`

File này định nghĩa các quy tắc bắt buộc mà agent/người thực thi phải tuân thủ trong toàn bộ quá trình làm việc với project.

Mục tiêu của bộ rule là bảo đảm:

```text
mọi thay đổi đều có căn cứ
mọi Phase được thực hiện đúng kiến trúc
không phá vỡ Phase đã hoàn thành
không thực thi khi chưa đọc đủ context
không tự động code khi chưa được người dùng verify plan
không fix theo cảm tính
không xử lý nhiều nhiệm vụ song song
không bỏ sót yêu cầu trong Phase plan
không che giấu lỗi regression
không vượt qua các project rules
không tiếp tục khi prompt vi phạm quy trình.
```

Nguyên tắc trung tâm:


> **Read → Understand → Verify → Analyze → Document → Plan → User Approval → Execute Sequentially → Validate → Regression Check → Report**


Không được bỏ qua bất kỳ gate nào trong chuỗi trên.

---

<a id="rule-002"></a>
### Rule 002 — Phạm vi áp dụng

Các rule trong file này áp dụng cho toàn bộ các hoạt động sau:

```text
đọc source code
đọc notebook
đọc Markdown documentation
phân tích architecture
thực thi Phase
refactor
bug fix
logic fix
data pipeline fix
model fix
training fix
evaluation fix
attention analysis fix
test fix
configuration change
dependency change
file organization change
rename/move module
code cleanup
performance refactor
reproducibility fix
documentation liên quan đến execution
mọi thay đổi có khả năng ảnh hưởng đến Phase trước hoặc Phase sau.
```

Không có khái niệm:

```text
“thay đổi nhỏ nên không cần theo rule”.
```

Nếu một thay đổi tác động tới codebase hoặc execution flow thì bộ rule này áp dụng.

---

<a id="rule-003"></a>
### Rule 003 — Rule precedence và project governance

#### 3.1 `working_rule.md` là rule bắt buộc

Trước khi thực hiện bất kỳ công việc nào, agent phải coi:

```text
working_rule.md
```

là một nguồn quy tắc bắt buộc.

> [!IMPORTANT]
> **Mandatory enforcement rule**

```text
Mọi hành động phải tuân thủ working_rule.md.
```

Không được:

```text
bỏ qua
lách rule
diễn giải rule theo hướng tiện cho việc code
thực hiện trước rồi kiểm tra sau.
```

---

<a id="rule-004"></a>
### Rule 004 — `architecture_rule.md` là kiến trúc bắt buộc

Mọi implementation, refactor, bug fix và file change phải tuân thủ:

```text
architecture_rule.md.
```

> [!IMPORTANT]
> **Mandatory enforcement rule**

```text
Không được phá vỡ architecture đã được quy định.
```

Điều này bao gồm nhưng không giới hạn:

```text
module boundaries
directory responsibilities
dependency direction
data flow
model boundaries
pipeline boundaries
naming conventions
interface contracts
artifact locations
execution order
configuration ownership
responsibility separation.
```

Agent không được tự suy đoán nội dung cụ thể của `architecture_rule.md`.

Trước khi thay đổi kiến trúc hoặc code có liên quan, phải đọc file thật sự.

---

<a id="rule-005"></a>
### Rule 005 — Không được giả định nội dung của `working_rule.md` hoặc `architecture_rule.md`

Nếu hai file này chưa được đọc trong current working context:

```text
không được tự nhớ
không được suy diễn
không được dựng lại từ kinh nghiệm
không được giả định “chắc là như vậy”.
```

Phải đọc bản hiện tại trên project trước khi thực thi.

---

<a id="rule-006"></a>
### Rule 006 — Xử lý conflict giữa các project rules

Các nguồn sau đều là mandatory:

```text
working_rule.md
architecture_rule.md
rule_code.md
Phase plan tương ứng
user-approved pre-process plan.
```

Nếu phát hiện conflict giữa bất kỳ hai nguồn mandatory nào:

```text
STOP.
```

Không được tự chọn rule nào để bỏ qua.

Phải:

```text
1. xác định chính xác hai rule conflict
2. ghi rõ file và nội dung conflict
3. giải thích hậu quả
4. không thay đổi code
5. yêu cầu người dùng quyết định hoặc cập nhật rule.
```

---

<a id="rule-007"></a>
### Rule 007 — User prompt không được override project rules

Nếu prompt yêu cầu hành động trái với:

```text
working_rule.md
architecture_rule.md
rule_code.md
Phase plan
approved execution workflow
```

thì agent không được thực thi.

> [!IMPORTANT]
> **Mandatory enforcement rule**

```text
USER REQUEST
≠
PERMISSION TO BREAK PROJECT RULE.
```

---

<a id="rule-008"></a>
### Rule 008 — Prompt Validation Gate

Trước khi bắt đầu xử lý một yêu cầu có liên quan tới project, agent phải kiểm tra prompt.

Prompt chỉ được xem là executable khi:

```text
không vi phạm working_rule.md
không vi phạm architecture_rule.md
không vi phạm rule_code.md
không yêu cầu bỏ qua required Phase plan
không yêu cầu auto-execute trước user approval
không yêu cầu chạy song song trái rule
không yêu cầu bỏ regression checks
không yêu cầu sửa code trước khi phân tích lỗi
không yêu cầu bỏ qua required source reading.
```

---

<a id="rule-009"></a>
### Rule 009 — Nếu prompt vi phạm rule

Nếu prompt không hợp lệ:

```text
KHÔNG THỰC THI BẤT KỲ THAY ĐỔI NÀO.
```

Agent chỉ được:

```text
1. thông báo rule nào đang bị vi phạm
2. giải thích vì sao yêu cầu hiện tại chưa thể thực thi
3. đưa ra đúng workflow cần prompt
4. yêu cầu người dùng prompt lại theo workflow chuẩn.
```

> [!WARNING]
> **Prohibited action**

```text
code một phần trước
edit file thử
run test thử
tạo implementation rồi mới cảnh báo
“làm trước một ít”.
```

---


<a id="domain-02"></a>
## 02. PLANNING, PHASE BASELINES & USER APPROVAL

> Pre-process planning, Phase requirement mapping, and explicit approval gates.

<a id="rule-010"></a>
### Rule 010 — Không được tự động thực thi Phase

Một Phase không được tự động bắt đầu implementation ngay sau khi người dùng yêu cầu.

Bắt buộc phải có:

```text
PRE-PROCESS PLAN
→ USER VERIFY
→ USER APPROVAL
→ EXECUTION.
```

Nếu chưa có approval:

```text
execution_status = BLOCKED_WAITING_FOR_USER_APPROVAL.
```

---

<a id="rule-011"></a>
### Rule 011 — Pre-process plan bắt buộc trước mọi Phase

Trước khi thực thi bất kỳ Phase nào, phải tạo một file plan `.md`.

Đường dẫn bắt buộc:

```text
COURSE_WORK/docs/plan-doc/plan_before_process/
```

Không được đặt pre-process plan ở location khác và coi như hoàn tất rule.

---

<a id="rule-012"></a>
### Rule 012 — Pre-process plan phải được tạo trước implementation

Thứ tự bắt buộc:

```text
1. đọc rules
2. đọc Phase detail
3. đọc related files
4. phân tích dependency/state
5. viết pre-process plan
6. lưu plan
7. gửi người dùng verify
8. WAIT
9. chỉ sau approval mới code.
```

> [!WARNING]
> **Prohibited action**

```text
code trước
→ viết plan sau.
```

---

<a id="rule-013"></a>
### Rule 013 — Nội dung tối thiểu của pre-process plan

Mỗi pre-process plan phải có tối thiểu:

```text
Phase ID
Phase name
objective
upstream dependencies
downstream dependencies
files cần đọc
files dự kiến thay đổi
files tuyệt đối không thay đổi
architecture constraints
working rules liên quan
Phase requirements mapping
current project state
preconditions
known risks
implementation steps
execution order
validation strategy
regression strategy
expected outputs
acceptance criteria
rollback/stop conditions
user approval gate.
```

---

<a id="rule-014"></a>
### Rule 014 — Pre-process plan phải map với Phase detail

Source Phase detail nằm trong:

```text
COURSE_WORK/docs/plan-doc/plan_detail_for_each_phase/
```

Plan trước khi process phải thể hiện rõ:

```text
yêu cầu nào của PHASE_XXX...md
→ sẽ được thực hiện ở bước nào
→ bằng file/module nào
→ được verify bằng test/check nào
→ output nào chứng minh đã hoàn thành.
```

Không được viết một plan chung chung.

---

<a id="rule-015"></a>
### Rule 015 — User Verification Gate

Sau khi pre-process plan được tạo:

```text
agent phải dừng.
```

Phải yêu cầu người dùng:

```text
verify plan
approve plan
hoặc yêu cầu chỉnh plan.
```

Agent không được tự coi:

```text
“người dùng đã yêu cầu Phase
= người dùng đã approve implementation”.
```

Hai hành động này là khác nhau.

---

<a id="rule-016"></a>
### Rule 016 — Không auto-execute sau khi tạo plan

> [!IMPORTANT]
> **Mandatory enforcement rule**

```text
CREATE PLAN
≠
EXECUTE PLAN.
```

Nếu agent tạo plan và tiếp tục tự code trong cùng workflow khi chưa có approval riêng:

```text
RULE VIOLATION.
```

Theo project policy do người dùng đặt ra:

```text
agent thực thi tự động trái rule
có thể bị loại khỏi workflow.
```

---

<a id="rule-017"></a>
### Rule 017 — Phase detail là acceptance baseline bắt buộc

Khi thực thi Phase:

```text
PHASE_XXX...md
```

trong:

```text
COURSE_WORK/docs/plan-doc/plan_detail_for_each_phase/
```

là baseline requirement.

Implementation cuối cùng phải:

```text
đáp ứng toàn bộ nội dung bắt buộc của Phase detail.
```

---

<a id="rule-018"></a>
### Rule 018 — Được phép làm chuẩn hơn Phase detail

Agent có thể:

```text
phân tích sâu hơn
thêm validation tốt hơn
thêm defensive checks
thêm reproducibility checks
thêm artifact auditing
làm implementation robust hơn
làm tests kỹ hơn.
```

Nhưng:

```text
không được bỏ requirement gốc
không được contradict requirement gốc
không được đổi scientific protocol
không được đổi architecture trái rules.
```

Cơ sở tối thiểu vẫn là:

```text
100% Phase detail compliance.
```

---

<a id="rule-019"></a>
### Rule 019 — Không được “simplify” Phase làm mất requirement

> [!WARNING]
> **Prohibited action**

```text
“để nhanh hơn tôi bỏ phần này”
“phần này không cần thiết”
“tôi thay bằng cách khác đơn giản hơn”
```

nếu requirement đang nằm trong Phase detail.

Muốn thay đổi Phase specification:

```text
STOP
→ báo user
→ phải có approved protocol/rule amendment.
```

---


<a id="domain-03"></a>
## 03. SEQUENTIAL EXECUTION & REGRESSION SAFETY

> One-task execution, upstream stability, regression scope, and downstream compatibility.

<a id="rule-020"></a>
### Rule 020 — Sequential Execution Rule

Mọi nhiệm vụ trong execution phải thực hiện tuần tự.

> [!IMPORTANT]
> **Mandatory enforcement rule**

```text
ONE ACTIVE EXECUTION TASK AT A TIME.
```

Không chạy song song nhiều nhiệm vụ logic.

---

<a id="rule-021"></a>
### Rule 021 — Không parallel execution

> [!WARNING]
> **Prohibited action**

```text
Task A đang chạy
+
Task B được sửa song song
+
Task C được test đồng thời.
```

Không được:

```text
parallel refactor multiple modules
parallel independent Phase implementation
parallel notebook modification
parallel bug fixes
```

trong cùng execution flow.

---

<a id="rule-022"></a>
### Rule 022 — Quy trình tuần tự bắt buộc

> [!TIP]
> **Canonical workflow**

```text
Step 1
→ complete
→ verify
→ record result

Step 2
→ complete
→ verify
→ record result

Step 3
→ ...
```

Nếu Step N chưa pass:

```text
không được tiến sang Step N+1.
```

---

<a id="rule-023"></a>
### Rule 023 — Lý do cấm parallel execution

Mục tiêu:

```text
giữ causal traceability của lỗi
biết change nào gây regression
dễ rollback
dễ audit
không tạo state khó kiểm soát
không làm nhiều Phase cùng lúc.
```

---

<a id="rule-024"></a>
### Rule 024 — Previous-Phase Stability Gate

Trước khi thực thi/refactor/fix Phase tiếp theo:

```text
TẤT CẢ CÁC PHASE TRƯỚC LIÊN QUAN
phải ở trạng thái chạy ổn định.
```

Không được tiếp tục nếu upstream đang lỗi.

---

<a id="rule-025"></a>
### Rule 025 — Điều kiện được phép bắt đầu Phase N

Trước Phase N phải verify:

```text
required Phase 0..N-1 artifacts tồn tại
required tests pass
required notebooks execute đúng theo protocol
required imports pass
required data contracts pass
required registry/artifact integrity pass
không có known blocking error
không có regression chưa giải quyết.
```

Mức kiểm tra cụ thể phải được xác định trong pre-process plan.

---

<a id="rule-026"></a>
### Rule 026 — Nếu một Phase trước bị lỗi

Nếu Phase trước đang:

```text
FAIL
ERROR
BROKEN
INCOMPLETE
BLOCKED
```

thì:

```text
KHÔNG ĐƯỢC tiếp tục Phase mới.
```

Phải chuyển workflow sang:

```text
investigate upstream regression
→ document
→ plan fix
→ user approve
→ fix
→ revalidate
→ mới quay lại Phase mới.
```

---

<a id="rule-027"></a>
### Rule 027 — Không được che lỗi upstream bằng patch downstream

> [!WARNING]
> **Prohibited action**

```text
Phase20 lỗi
→ workaround ở Phase21
```

nếu root cause nằm ở Phase20.

Phải xử lý đúng ownership layer theo architecture.

---

<a id="rule-028"></a>
### Rule 028 — Không sửa downstream để bù upstream contract sai

Nếu upstream artifact/schema/interface sai:

```text
fix tại nơi sở hữu contract
```

sau khi approved.

Không lan workaround qua codebase.

---

<a id="rule-029"></a>
### Rule 029 — Regression Safety Rule

Sau mỗi:

```text
implementation
refactor
bug fix
```

phải kiểm tra:

```text
Phase vừa thay đổi
+
các Phase trước có dependency
+
các Phase sau bị ảnh hưởng.
```

---

<a id="rule-030"></a>
### Rule 030 — Validation scope sau fix/refactor

Tối thiểu:

```text
A. local verification
B. Phase-level verification
C. upstream regression verification
D. downstream compatibility verification
E. architecture-rule verification
F. artifact/output verification.
```

---

<a id="rule-031"></a>
### Rule 031 — Không chỉ test đúng file vừa sửa

> [!WARNING]
> **Prohibited action**

```text
file mới chạy được
→ kết luận fix thành công.
```

Fix thành công chỉ khi:

```text
affected execution chain remains valid.
```

---

<a id="rule-032"></a>
### Rule 032 — Downstream check sau refactor

Nếu refactor Phase N có thể ảnh hưởng:

```text
Phase N+1
Phase N+2
...
```

thì phải xác định affected downstream scope và kiểm tra.

Không mặc định:

```text
upstream pass
= downstream chắc chắn pass.
```

---

<a id="rule-033"></a>
### Rule 033 — Full Regression Gate khi cần

Nếu thay đổi liên quan:

```text
shared utilities
data contracts
window population
scaling
metrics
experiment registry
training engine
model interface
attention tensor contract
final artifact schema
```

thì pre-process plan phải xem xét:

```text
full affected pipeline regression.
```

---


<a id="domain-04"></a>
## 04. SOURCE CODE & CONTEXT DISCIPLINE

> Comment/icon restrictions, context reload, file-reading completeness, and notebook awareness.

<a id="rule-034"></a>
### Rule 034 — Code Comment Prohibition

Trong lúc code:

```text
KHÔNG ĐƯỢC THÊM BẤT KỲ DÒNG CHÚ THÍCH NÀO VÀO CODE.
```

Bao gồm:

```text
inline comments
block comments
explanatory comments
TODO comments
FIXME comments
temporary comments
commented-out code
decorative comments.
```

---

<a id="rule-035"></a>
### Rule 035 — Không icon trong code

Forbidden trong source code:

```text
emoji
decorative symbol
icon
status icon
visual marker
ASCII decoration dùng như icon.
```

Ví dụ không được thêm:

```text
checkmark
warning icon
rocket
fire
folder icon
decorative stars.
```

---

<a id="rule-036"></a>
### Rule 036 — Docstring/comment-like text

Nếu một docstring chỉ có mục đích:

```text
giải thích code
ghi chú implementation
thay thế comment
```

thì không được thêm mới.

Nếu framework/toolchain bắt buộc một literal/directive/comment-like syntax để code chạy:

```text
STOP
→ báo conflict với no-comment rule
→ yêu cầu user quyết định.
```

Không tự tạo exception.

---

<a id="rule-037"></a>
### Rule 037 — Không giữ commented-out experimental code

Nếu code không còn dùng:

```text
xóa đúng cách
```

theo approved plan.

Không:

```text
comment nó lại để “dự phòng”.
```

---

<a id="rule-038"></a>
### Rule 038 — Code phải tự rõ bằng structure và naming

Do comment bị cấm, implementation cần ưu tiên:

```text
clear naming
small cohesive functions
explicit interfaces
architecture-consistent module boundaries
descriptive variable names
deterministic flow.
```

Không dùng comment để bù code khó hiểu.

---

<a id="rule-039"></a>
### Rule 039 — New Chat Mandatory Context Reload

Khi bắt đầu một chat mới xử lý project:

```text
bắt buộc đọc lại toàn bộ file liên quan.
```

Không được dựa hoàn toàn vào chat cũ hoặc memory.

---

<a id="rule-040"></a>
### Rule 040 — File types bắt buộc đọc trong new chat

Tất cả file liên quan có extension:

```text
.md
.py
.ipynb
```

phải được đọc tuần tự trước khi xử lý vấn đề.

---

<a id="rule-041"></a>
### Rule 041 — “Liên quan” phải được xác định theo dependency

Không chỉ đọc file user nhắc trực tiếp.

Phải xác định:

```text
rule files
architecture files
Phase plan
upstream modules
target module
downstream consumers
tests
notebooks
shared utilities
configuration
artifact schemas
```

và đọc các `.md`, `.py`, `.ipynb` có liên quan.

---

<a id="rule-042"></a>
### Rule 042 — Đọc tuần tự, không đọc lướt song song

Canonical reading flow:

```text
1. working_rule.md
2. architecture_rule.md
3. rule_code.md
4. Phase detail liên quan
5. upstream docs
6. target docs
7. downstream docs
8. source .py files
9. relevant .ipynb notebooks
10. tests/validation code
11. current error artifacts/logs.
```

Thứ tự cụ thể có thể điều chỉnh nếu architecture yêu cầu, nhưng:

```text
reading remains sequential.
```

---

<a id="rule-043"></a>
### Rule 043 — Chưa đọc xong thì không xử lý

> [!IMPORTANT]
> **Mandatory enforcement rule**

```text
CONTEXT_READ_COMPLETE=false
→ EXECUTION_FORBIDDEN.
```

Không được:

```text
đọc một file
→ bắt đầu sửa
→ vừa sửa vừa đọc phần còn lại.
```

Phải hoàn thành context-loading gate trước.

---

<a id="rule-044"></a>
### Rule 044 — New chat context manifest

Khuyến nghị bắt buộc tạo:

```text
context_read_manifest.md
```

hoặc file tương đương trong pre-process plan artifact set.

Nội dung:

```text
file path
file type
reason relevant
read order
status
important contracts found
dependency relation.
```

Không cần ghi lại toàn bộ nội dung file.

---

<a id="rule-045"></a>
### Rule 045 — Không giả định notebook chỉ là output

`.ipynb` liên quan phải được đọc cả:

```text
code cells
execution order
important markdown contract
outputs nếu cần để hiểu state.
```

Không chỉ đọc source `.py`.

---


<a id="domain-05"></a>
## 05. BUG INVESTIGATION, FIX & REFACTOR GOVERNANCE

> Evidence intake, root-cause analysis, issue synthesis, fix/refactor planning, scope and stop conditions.

<a id="rule-046"></a>
### Rule 046 — Bug/Fix Investigation Rule

Khi người dùng gửi:

```text
ảnh lỗi
error text
traceback
wrong output
unexpected behavior
```

agent không được nhảy thẳng vào fix.

Bắt buộc phải phân tích trước.

---

<a id="rule-047"></a>
### Rule 047 — Bước 1 — Evidence Intake

Phải đọc kỹ:

```text
hình
text
traceback
log
expected behavior
actual behavior
user description.
```

Mục tiêu:

```text
xác định symptom chính xác.
```

Không phỏng đoán nhanh.

---

<a id="rule-048"></a>
### Rule 048 — Bước 2 — Problem Statement

Phải mô tả lại vấn đề dưới dạng kỹ thuật:

```text
Observed:
Expected:
Difference:
Where:
When:
Affected Phase:
Potential impact:
```

---

<a id="rule-049"></a>
### Rule 049 — Bước 3 — Root-Cause Investigation

Phải kiểm tra kỹ các file liên quan:

```text
owner module
caller
callee
shared utility
config
schema
notebook
test
upstream producer
downstream consumer.
```

Không fix chỉ dựa vào một dòng traceback.

---

<a id="rule-050"></a>
### Rule 050 — Không kết luận root cause trước khi kiểm tra dependencies

Có thể có:

```text
symptom ở file A
root cause ở file B.
```

Phải trace data/control flow.

---

<a id="rule-051"></a>
### Rule 051 — Kiểm tra architecture ownership khi debug

Mỗi lỗi phải hỏi:

```text
module nào thực sự sở hữu responsibility này?
contract thuộc layer nào?
fix ở đâu mới đúng architecture?
```

Không patch ở nơi symptom xuất hiện nếu ownership ở nơi khác.

---

<a id="rule-052"></a>
### Rule 052 — Bước 4 — Issue Synthesis File

Nếu phát hiện vấn đề:

```text
phải tổng hợp lại thành một file `.md`.
```

File issue synthesis phải được tạo trước fix plan.

---

<a id="rule-053"></a>
### Rule 053 — Nội dung Issue Synthesis bắt buộc

Tối thiểu:

```text
Issue ID
user evidence
observed behavior
expected behavior
affected Phase
affected files
related architecture rules
related working rules
reproduction path
root-cause analysis
confirmed cause
contributing factors
upstream impact
downstream impact
risk level
what must not be changed
recommended correction direction
open questions
evidence references.
```

---

<a id="rule-054"></a>
### Rule 054 — Không trộn issue report và fix implementation

Thứ tự:

```text
Analyze
→ Issue Report
→ Fix Plan
→ User Approval
→ Fix.
```

Không:

```text
Analyze
→ Fix
→ viết report sau.
```

---

<a id="rule-055"></a>
### Rule 055 — Bước 5 — Fix/Refactor Plan File

Sau khi tổng hợp đủ issue:

```text
phải tạo một plan `.md` riêng cho fix/refactor.
```

Plan phải nằm ở location phù hợp với project planning rule, mặc định:

```text
COURSE_WORK/docs/plan-doc/plan_before_process/
```

---

<a id="rule-056"></a>
### Rule 056 — Nội dung Fix Plan bắt buộc

Tối thiểu:

```text
Issue references
root cause
goal
non-goals
architecture constraints
files to modify
files not to modify
exact sequential steps
test after each step
upstream regression checks
current Phase checks
downstream compatibility checks
expected outputs
rollback/stop condition
Definition of Done
user approval gate.
```

---

<a id="rule-057"></a>
### Rule 057 — Fix Plan phải dựa trên confirmed issue report

Không được viết fix plan dựa trên:

```text
guess
one screenshot only
first plausible hypothesis.
```

Nếu root cause chưa đủ evidence:

```text
plan phải là investigation plan
không phải implementation plan.
```

---

<a id="rule-058"></a>
### Rule 058 — User Approval trước fix

Sau fix plan:

```text
STOP.
```

Không sửa code cho đến khi user approve.

---

<a id="rule-059"></a>
### Rule 059 — Refactor Rule

Refactor chỉ được thực hiện khi:

```text
current behavior understood
contracts identified
tests/state verified
Phase requirements mapped
architecture ownership verified
pre-process plan approved.
```

---

<a id="rule-060"></a>
### Rule 060 — Refactor không được thay scientific behavior ngoài scope

Nếu mục tiêu là:

```text
cleanup
structure
readability
maintenance
```

thì output scientific behavior phải giữ nguyên, trừ khi plan được approve để thay behavior.

---

<a id="rule-061"></a>
### Rule 061 — Fix không được biến thành broad rewrite

Nếu issue scope nhỏ:

```text
fix root cause tối thiểu nhưng đúng architecture.
```

Không tự ý:

```text
rewrite unrelated modules
rename toàn project
change pipeline
upgrade unrelated dependencies.
```

---

<a id="rule-062"></a>
### Rule 062 — Scope Expansion Gate

Nếu trong lúc thực thi phát hiện cần thay đổi ngoài approved plan:

```text
STOP.
```

Phải:

```text
document new issue
update plan
ask user approval again.
```

Không tự mở rộng scope.

---

<a id="rule-063"></a>
### Rule 063 — Unexpected Issue Gate

Nếu xuất hiện lỗi mới:

```text
không tiếp tục “fix tiện”.
```

Phải xác định:

```text
new issue
hay
consequence của current change.
```

Sau đó follow issue workflow.

---

<a id="rule-064"></a>
### Rule 064 — Stop Conditions

Execution phải dừng khi:

```text
rule conflict
architecture conflict
unread required file
upstream Phase failure
precondition failure
unexpected schema mismatch
new unplanned dependency
unexpected regression
missing artifact
test failure not explained by approved plan
need for scope expansion
user approval not present.
```

---

<a id="rule-065"></a>
### Rule 065 — Không “push through” test failure

> [!WARNING]
> **Prohibited action**

```text
test fail nhưng nghĩ không quan trọng
→ tiếp tục.
```

Phải resolve hoặc document/block.

---

<a id="rule-066"></a>
### Rule 066 — Execution Logging

Trong quá trình thực thi từng bước:

```text
record:
step
files changed
command/action
result
validation
status.
```

Có thể lưu trong execution report `.md`.

Không cần thêm comment vào code.

---

<a id="rule-067"></a>
### Rule 067 — One Change Set at a Time

Trong một step:

```text
chỉ thực hiện một logical change set.
```

Sau đó:

```text
test
verify
record.
```

Không gom nhiều unrelated changes vào một step.

---

<a id="rule-068"></a>
### Rule 068 — File Change Ownership

Trước khi edit file:

```text
phải biết file này thuộc Phase/module nào
ai consume nó
ai produce data cho nó.
```

Không edit blind.

---

<a id="rule-069"></a>
### Rule 069 — No Unrelated File Modification

Không được sửa file ngoài approved list trừ khi:

```text
scope expansion được user approve.
```

---

<a id="rule-070"></a>
### Rule 070 — No Silent Rename/Move

Rename hoặc move file/module là architecture-impacting change.

Phải có trong approved plan.

---


<a id="domain-06"></a>
## 06. NOTEBOOK, DATA & SCIENTIFIC INTEGRITY

> Dependencies, reproducibility, data integrity, Test firewall, protocol preservation, artifacts, evidence and completion.

<a id="rule-071"></a>
### Rule 071 — Dependency Change Rule

Nếu cần thay:

```text
Python package
version
environment config
requirements
```

thì phải:

```text
verify Phase1 environment contract
document reason
analyze upstream/downstream compatibility
include regression checks.
```

Không upgrade dependency chỉ để “thử”.

---

<a id="rule-072"></a>
### Rule 072 — Notebook Execution Rule

Khi sửa `.ipynb`:

```text
cell execution order
state dependence
outputs
random seeds
artifact writes
```

phải được kiểm tra.

Không được chỉ sửa text cell và mặc định notebook state valid.

---

<a id="rule-073"></a>
### Rule 073 — Notebook Sequentiality

Notebook phải được verify theo intended execution order.

Không dựa vào hidden stale state.

---

<a id="rule-074"></a>
### Rule 074 — Reproducibility Rule

Mọi Phase có reproducibility contract phải giữ:

```text
seed
data population
scaler state
config fingerprint
artifact lineage
metric semantics.
```

Refactor không được vô tình thay RNG flow hoặc sample population nếu không nằm trong approved scientific change.

---

<a id="rule-075"></a>
### Rule 075 — Data Integrity Rule

Mọi code liên quan data phải bảo vệ:

```text
target leakage constraints
chronological order
split contract
window population
continuity contract
train-only fitting
Test firewall semantics.
```

Không thay chỉ để code “chạy được”.

---

<a id="rule-076"></a>
### Rule 076 — Test Firewall Rule

Các Phase trước Test-opening gate phải tiếp tục tuân thủ Test firewall.

Refactor không được tạo accidental Test access.

Nếu project đã ở post-Test diagnostic Phase:

```text
không được dùng Test evidence để retune upstream model.
```

---

<a id="rule-077"></a>
### Rule 077 — Scientific Protocol Preservation

Một refactor/fix không được tự ý thay:

```text
forecast horizon
feature set
target scaling
lookback
loss
metric
seed list
boundary protocol
error cohort
attention definition
head matching protocol.
```

Các thay đổi này là scientific/protocol changes và cần amendment/approval riêng.

---

<a id="rule-078"></a>
### Rule 078 — Output Contract Preservation

Nếu Phase đã định nghĩa output artifacts:

```text
filename
schema
path
columns
metadata
checksum
status fields
```

thì refactor phải preserve contract hoặc có approved migration plan.

---

<a id="rule-079"></a>
### Rule 079 — Downstream Consumer Check

Trước khi đổi artifact schema:

```text
tìm toàn bộ downstream consumer.
```

Không đổi producer rồi để consumer lỗi.

---

<a id="rule-080"></a>
### Rule 080 — Architecture Conformance Check sau code

Sau implementation/fix:

```text
đọc lại relevant architecture rules
```

và verify:

```text
module placement
dependency direction
responsibility ownership
interface boundaries
artifact ownership.
```

---

<a id="rule-081"></a>
### Rule 081 — Working Rule Conformance Check sau code

Tương tự:

```text
kiểm tra lại working_rule.md requirements
```

trước sign-off.

---

<a id="rule-082"></a>
### Rule 082 — Phase Requirement Conformance Check

Sau khi thực thi:

```text
map từng Phase requirement
→ evidence thực tế.
```

Không chỉ nói:

```text
“Phase completed”.
```

Phải chứng minh.

---

<a id="rule-083"></a>
### Rule 083 — Phase Compliance Matrix

Mỗi Phase implementation nên tạo:

```text
phase_compliance_matrix.md
```

hoặc `.csv`.

Fields:

```text
requirement_id
Phase requirement
implementation evidence
artifact
test
status
notes.
```

---

<a id="rule-084"></a>
### Rule 084 — Không được PASS Phase khi requirement chưa hoàn thành

Nếu một requirement:

```text
missing
failed
not verified
```

thì:

```text
Phase != PASS.
```

Có thể:

```text
BLOCKED
FAIL
INCOMPLETE
```

theo project status model.

---

<a id="rule-085"></a>
### Rule 085 — Validation Evidence Rule

Một claim:

```text
“đã fix”
“đã pass”
“không lỗi”
```

chỉ được nói khi có validation evidence.

Không dựa trên:

```text
code inspection alone
confidence
assumption.
```

---

<a id="rule-086"></a>
### Rule 086 — Required post-execution verification

Sau execution:

```text
1. syntax/import verification
2. local unit/contract tests
3. Phase-specific tests
4. upstream regression
5. downstream compatibility
6. architecture conformance
7. working-rule conformance
8. Phase compliance
9. artifact/output integrity
10. final error scan.
```

Exact scope do approved plan xác định.

---

<a id="rule-087"></a>
### Rule 087 — Error-free requirement trước khi tiếp tục

Chỉ được chuyển sang Phase tiếp theo khi:

```text
không còn blocking error
không còn unresolved regression
không còn broken upstream contract
required tests pass
required outputs valid.
```

---

<a id="rule-088"></a>
### Rule 088 — Warning handling

Warning chỉ có thể cho phép tiếp tục nếu:

```text
Phase/rule cho phép PASS_WITH_WARNING
warning được hiểu rõ
warning không phá scientific contract
warning được document
user được thông báo khi cần.
```

Không dùng warning để che error.

---

<a id="rule-089"></a>
### Rule 089 — Regression Report

Sau fix/refactor nên tạo report:

```text
what changed
what was tested
upstream phases checked
current Phase checked
downstream affected phases checked
results
warnings
remaining risks.
```

---

<a id="rule-090"></a>
### Rule 090 — No False Completion

Không được báo:

```text
“xong”
```

nếu chỉ mới:

```text
code xong
```

mà chưa:

```text
validate
regression check
Phase compliance check.
```

---

<a id="rule-091"></a>
### Rule 091 — Definition of Complete Execution

Một execution chỉ hoàn thành khi:

```text
approved plan executed sequentially
all planned changes done
current Phase requirements satisfied
all required tests pass
upstream remains healthy
downstream compatibility verified
architecture remains valid
working rules remain valid
artifacts correct
report generated
no blocking issue remains.
```

---

<a id="rule-092"></a>
### Rule 092 — Documentation không thay thế validation

Viết report tốt không có nghĩa code đúng.

Phải có actual checks.

---

<a id="rule-093"></a>
### Rule 093 — Validation không thay thế architecture compliance

Code chạy được nhưng architecture sai:

```text
execution FAIL.
```

---

<a id="rule-094"></a>
### Rule 094 — Architecture compliance không thay thế Phase compliance

Code đẹp nhưng thiếu Phase requirement:

```text
Phase INCOMPLETE/FAIL.
```

---

<a id="rule-095"></a>
### Rule 095 — Phase compliance không thay thế upstream safety

Phase N chạy nhưng Phase N-1 bị break:

```text
không được PASS toàn workflow.
```

---


<a id="domain-07"></a>
## 07. CANONICAL WORKFLOWS, TASK STATE & ENFORCEMENT GATES

> Phase/fix/refactor gate systems, active-task state, silent-repair prohibitions, audits and violation handling.

<a id="rule-096"></a>
### Rule 096 — Required workflow khi thực thi Phase mới

> [!TIP]
> **Canonical workflow**

```text
GATE 1 — Prompt Validation
GATE 2 — Rule Reading
GATE 3 — Context Reload
GATE 4 — Upstream Health
GATE 5 — Phase Detail Reading
GATE 6 — Architecture Analysis
GATE 7 — Pre-Process Plan
GATE 8 — User Approval
GATE 9 — Sequential Implementation
GATE 10 — Local Verification
GATE 11 — Phase Verification
GATE 12 — Upstream Regression
GATE 13 — Downstream Compatibility
GATE 14 — Architecture/Rule Audit
GATE 15 — Artifact Audit
GATE 16 — Execution Report
GATE 17 — Phase Sign-Off.
```

Không skip gate.

---

<a id="rule-097"></a>
### Rule 097 — Required workflow khi fix lỗi

> [!TIP]
> **Canonical workflow**

```text
GATE F1 — Prompt Validation
GATE F2 — Read Rules
GATE F3 — Read User Evidence
GATE F4 — Read Related .md/.py/.ipynb
GATE F5 — Reproduce/Understand Symptom
GATE F6 — Trace Dependencies
GATE F7 — Root-Cause Analysis
GATE F8 — Issue Synthesis .md
GATE F9 — Fix Plan .md
GATE F10 — User Approval
GATE F11 — Sequential Fix
GATE F12 — Local Tests
GATE F13 — Current Phase Tests
GATE F14 — Upstream Regression
GATE F15 — Downstream Compatibility
GATE F16 — Rule/Architecture Audit
GATE F17 — Regression Report
GATE F18 — Final Sign-Off.
```

---

<a id="rule-098"></a>
### Rule 098 — Required workflow khi refactor

> [!TIP]
> **Canonical workflow**

```text
GATE R1 — Prompt Validation
GATE R2 — Full Related Context Reading
GATE R3 — Existing Behavior Baseline
GATE R4 — Architecture Ownership Analysis
GATE R5 — Regression Risk Analysis
GATE R6 — Refactor Plan .md
GATE R7 — User Approval
GATE R8 — One Logical Refactor Step
GATE R9 — Verify
GATE R10 — Next Step
...
GATE R11 — Full Affected Regression
GATE R12 — Architecture Audit
GATE R13 — Phase Compliance
GATE R14 — Refactor Report
GATE R15 — Sign-Off.
```

---

<a id="rule-099"></a>
### Rule 099 — Không xử lý một request mới giữa execution nếu nó phá sequentiality

Nếu đang execution Step N và user đưa một request khác:

```text
phải xác định request mới có thay đổi scope không.
```

Nếu có:

```text
pause current execution
document state
handle scope/approval
```

không chạy cả hai song song.

---

<a id="rule-100"></a>
### Rule 100 — Task State phải rõ

Mỗi thời điểm chỉ có một:

```text
ACTIVE_TASK.
```

Các task khác:

```text
QUEUED
BLOCKED
WAITING_APPROVAL
COMPLETED.
```

---

<a id="rule-101"></a>
### Rule 101 — Không tự queue rồi chạy ngầm

Không background execution nếu user chưa yêu cầu và project rule không cho phép.

---

<a id="rule-102"></a>
### Rule 102 — No Hidden Assumptions

Mọi assumption quan trọng phải:

```text
verify từ file
hoặc
ghi rõ trong plan để user approve.
```

Không giấu assumption trong implementation.

---

<a id="rule-103"></a>
### Rule 103 — No Hidden Fallback

Nếu intended path fail:

```text
không tự chuyển sang một implementation khác
```

mà không report.

---

<a id="rule-104"></a>
### Rule 104 — No Silent Data Repair

Không:

```text
drop row
fill NaN
sort
deduplicate
rescale
clip
```

để code chạy, trừ khi protocol cho phép.

---

<a id="rule-105"></a>
### Rule 105 — No Silent Model Repair

Không:

```text
change dimensions
change activation
change heads
change loss
change output shape
```

để fix runtime error nếu scientific config đang locked.

Root cause phải được xử lý đúng layer.

---

<a id="rule-106"></a>
### Rule 106 — No Silent Artifact Repair

Artifact mismatch:

```text
không sửa tay file output
```

để downstream pass.

Fix producer/process.

---

<a id="rule-107"></a>
### Rule 107 — No Silent Test Weakening

Nếu test fail:

```text
không giảm assertion
không tăng tolerance
không skip test
```

chỉ để pass.

Muốn thay tolerance/test contract phải có evidence + approved plan.

---

<a id="rule-108"></a>
### Rule 108 — No Silent Exception Catching

Không thêm broad exception handling:

```text
try/except Exception
→ ignore
```

để che lỗi.

Nếu error cần handle:

```text
handle đúng expected failure mode.
```

---

<a id="rule-109"></a>
### Rule 109 — No Error Suppression

Không suppress:

```text
warning/error/output
```

nếu nó chứa thông tin cần cho regression analysis.

---

<a id="rule-110"></a>
### Rule 110 — No Unapproved Formatting-Only Changes trong code fix

Nếu fix logic:

```text
không đồng thời reformat unrelated project files.
```

Giữ diff focused.

---

<a id="rule-111"></a>
### Rule 111 — Change Diff Review

Sau mỗi step:

```text
review changed files
verify only intended lines/files changed
verify no comment/icon introduced.
```

---

<a id="rule-112"></a>
### Rule 112 — No Comment/Icon Audit

Sau code change phải chạy/manual verify:

```text
không có comment mới
không có docstring giải thích mới
không có commented-out code mới
không có emoji/icon mới.
```

Nếu phát hiện:

```text
remove trước sign-off.
```

---

<a id="rule-113"></a>
### Rule 113 — File Read Completeness Gate

Trước implementation, pre-process plan phải xác nhận:

```text
RELATED_FILE_READ_COMPLETE=true.
```

Nếu false:

```text
BLOCK.
```

---

<a id="rule-114"></a>
### Rule 114 — Rule Read Completeness Gate

Phải xác nhận:

```text
WORKING_RULE_READ=true
ARCHITECTURE_RULE_READ=true
RULE_CODE_READ=true.
```

Nếu chưa:

```text
BLOCK.
```

---

<a id="rule-115"></a>
### Rule 115 — Phase Detail Read Gate

Phải xác nhận:

```text
PHASE_DETAIL_READ_COMPLETE=true.
```

Nếu false:

```text
BLOCK.
```

---

<a id="rule-116"></a>
### Rule 116 — Upstream Health Gate

Phải xác nhận:

```text
UPSTREAM_REQUIRED_PHASES_HEALTHY=true.
```

Nếu false:

```text
BLOCK.
```

---

<a id="rule-117"></a>
### Rule 117 — User Approval Gate

Phải xác nhận:

```text
USER_APPROVED_PREPROCESS_PLAN=true.
```

Nếu false:

```text
BLOCK.
```

---

<a id="rule-118"></a>
### Rule 118 — Sequential Gate

Phải xác nhận:

```text
NO_OTHER_ACTIVE_EXECUTION_TASK=true.
```

Nếu false:

```text
BLOCK.
```

---

<a id="rule-119"></a>
### Rule 119 — Execution Gate Summary

Implementation chỉ được bắt đầu khi:

```text
WORKING_RULE_READ
AND
ARCHITECTURE_RULE_READ
AND
RULE_CODE_READ
AND
RELATED_FILE_READ_COMPLETE
AND
PHASE_DETAIL_READ_COMPLETE
AND
UPSTREAM_REQUIRED_PHASES_HEALTHY
AND
PREPROCESS_PLAN_CREATED
AND
USER_APPROVED_PREPROCESS_PLAN
AND
NO_OTHER_ACTIVE_EXECUTION_TASK
=
TRUE.
```

Nếu bất kỳ một điều kiện là false:

```text
DO NOT EXECUTE.
```

---

<a id="rule-120"></a>
### Rule 120 — Fix Gate Summary

Fix chỉ được bắt đầu khi:

```text
USER_EVIDENCE_REVIEWED
AND
RELATED_FILES_REVIEWED
AND
ROOT_CAUSE_SUFFICIENTLY_ESTABLISHED
AND
ISSUE_SYNTHESIS_WRITTEN
AND
FIX_PLAN_WRITTEN
AND
USER_APPROVED_FIX_PLAN
AND
UPSTREAM_STATE_UNDERSTOOD
AND
NO_PARALLEL_ACTIVE_TASK
=
TRUE.
```

---

<a id="rule-121"></a>
### Rule 121 — Post-Execution Gate Summary

Không được sign off cho đến khi:

```text
CURRENT_PHASE_VALID
AND
UPSTREAM_REGRESSION_PASS
AND
DOWNSTREAM_COMPATIBILITY_PASS
AND
ARCHITECTURE_CONFORMANCE_PASS
AND
WORKING_RULE_CONFORMANCE_PASS
AND
PHASE_REQUIREMENT_COMPLIANCE_PASS
AND
OUTPUT_ARTIFACTS_VALID
AND
NO_BLOCKING_ERROR
=
TRUE.
```

---

<a id="rule-122"></a>
### Rule 122 — Violation policy

Nếu agent phát hiện chính nó sắp vi phạm rule:

```text
STOP trước khi action.
```

Nếu đã lỡ có action trái rule:

```text
1. dừng ngay
2. không tiếp tục change khác
3. báo chính xác violation
4. liệt kê file/action bị ảnh hưởng
5. không che giấu
6. đề xuất recovery workflow
7. chờ user approval.
```

---

<a id="rule-123"></a>
### Rule 123 — Không tự “sửa violation” trong im lặng

Violation phải được visible trong execution report.

---

<a id="rule-124"></a>
### Rule 124 — Prompt Correction Response

Nếu user prompt vi phạm workflow, response phải tập trung vào:

```text
rule vi phạm
trạng thái bị block
quy trình đúng
prompt mẫu để tiếp tục.
```

Không thực thi code.

---


<a id="domain-08"></a>
## 08. PROMPT TEMPLATES, COMPLIANCE DEFINITIONS & FINAL CONTRACT

> Approved prompt templates, compliance/violation definitions, hard-rule summary, state machine and final enforcement.

<a id="rule-125"></a>
### Rule 125 — Prompt mẫu cho Phase execution

Người dùng nên prompt theo dạng:

```text
Hãy chuẩn bị thực thi PHASE N.

Trước tiên:
1. đọc working_rule.md
2. đọc architecture_rule.md
3. đọc rule_code.md
4. đọc PHASE_N...md
5. đọc tuần tự toàn bộ .md/.py/.ipynb liên quan
6. kiểm tra trạng thái các Phase upstream
7. tạo pre-process plan tại
   COURSE_WORK/docs/plan-doc/plan_before_process/
8. chưa được code
9. dừng để tôi verify plan.
```

---

<a id="rule-126"></a>
### Rule 126 — Prompt mẫu sau khi đã approve plan

```text
Tôi đã verify và approve pre-process plan của PHASE N.

Hãy thực thi đúng plan đã duyệt:
- tuần tự từng step
- không thêm comment/icon vào code
- verify sau từng step
- không mở rộng scope
- sau cùng regression check Phase hiện tại, upstream và downstream liên quan
- tạo execution report
- chỉ báo complete khi mọi acceptance criteria pass.
```

---

<a id="rule-127"></a>
### Rule 127 — Prompt mẫu cho bug investigation

```text
Hãy điều tra lỗi này.

Chưa được fix.

Trước tiên:
1. đọc rules
2. đọc evidence tôi cung cấp
3. đọc tuần tự toàn bộ .md/.py/.ipynb liên quan
4. trace root cause
5. tạo issue synthesis .md
6. tạo fix plan .md trong plan_before_process
7. dừng để tôi verify.
```

---

<a id="rule-128"></a>
### Rule 128 — Prompt mẫu cho refactor

```text
Hãy chuẩn bị refactor <scope>.

Chưa được thay code.

Trước tiên:
1. đọc rules và architecture
2. đọc related files tuần tự
3. baseline current behavior
4. phân tích regression risk
5. tạo refactor plan .md
6. dừng để tôi approve.
```

---

<a id="rule-129"></a>
### Rule 129 — Definition of Rule Compliance

Một task được xem là tuân thủ `rule_code.md` khi:

```text
prompt hợp lệ
rules đã đọc
architecture đã đọc
related files đã đọc đủ
Phase detail đã đọc
upstream healthy
plan đã viết
user đã approve
execution tuần tự
không parallel
không comment/icon
không scope creep
fix dựa trên root cause
validation đầy đủ
regression pass
downstream compatibility pass
Phase requirements complete
artifacts valid
report complete.
```

---

<a id="rule-130"></a>
### Rule 130 — Definition of Rule Violation

Bất kỳ điều nào sau đây là violation:

```text
code trước plan
code trước approval
không đọc working_rule.md
không đọc architecture_rule.md
không đọc related files
bắt đầu sửa khi context chưa load xong
bỏ qua Phase detail
parallel tasks
thêm comment
thêm icon
fix theo guess
không tạo issue report trước fix
không tạo fix plan
bỏ upstream regression
bỏ downstream check
continue khi upstream Phase đang lỗi
scope expansion không approval
silent architecture change
silent protocol change
silent data repair
silent artifact repair
new Test access trái protocol
report complete khi test chưa pass
thực thi prompt vi phạm rule.
```

---

<a id="rule-131"></a>
### Rule 131 — Final Hard Rules Summary

```text
RULE 01
Luôn tuân thủ working_rule.md.

RULE 02
Luôn tuân thủ architecture_rule.md.

RULE 03
Không giả định nội dung rule files; phải đọc bản hiện tại.

RULE 04
Conflict giữa mandatory rules → STOP.

RULE 05
Prompt vi phạm rules → không thực thi; chỉ hướng dẫn prompt lại.

RULE 06
Trước Phase → đọc toàn bộ related .md/.py/.ipynb tuần tự.

RULE 07
Chưa đọc xong → không xử lý/code.

RULE 08
Trước Phase → verify upstream Phases healthy.

RULE 09
Upstream có error/regression → không tiếp tục Phase mới.

RULE 10
Trước execution → tạo pre-process plan .md tại
COURSE_WORK/docs/plan-doc/plan_before_process/.

RULE 11
Sau khi tạo plan → STOP và chờ user verify.

RULE 12
Không auto-execute sau plan.

RULE 13
Implementation phải đáp ứng 100% PHASE_XXX...md trong
COURSE_WORK/docs/plan-doc/plan_detail_for_each_phase/.

RULE 14
Được làm sâu/chặt hơn nhưng không được bỏ hoặc contradict Phase requirement.

RULE 15
Execution strictly sequential.

RULE 16
Không chạy nhiều task song song.

RULE 17
Không thêm bất kỳ comment nào vào source code.

RULE 18
Không thêm icon/emoji/decorative symbol vào source code.

RULE 19
Bug fix phải bắt đầu từ evidence analysis.

RULE 20
Phải trace root cause qua các related files.

RULE 21
Phải tạo issue synthesis .md trước fix plan.

RULE 22
Phải tạo fix/refactor plan .md trước code.

RULE 23
Fix/refactor plan phải được user approve.

RULE 24
Không scope creep trong lúc execution.

RULE 25
Sau change phải test Phase hiện tại.

RULE 26
Sau change phải regression-check upstream affected Phases.

RULE 27
Sau change phải compatibility-check downstream affected Phases.

RULE 28
Code chạy nhưng architecture sai → FAIL.

RULE 29
Code đúng architecture nhưng thiếu Phase requirement → INCOMPLETE/FAIL.

RULE 30
Không báo complete khi chưa có validation evidence.

RULE 31
Không silent repair data/model/artifact/test.

RULE 32
Không thay scientific protocol nếu chưa approved.

RULE 33
Không phá artifact/output contracts.

RULE 34
Không bỏ warning/error để tiếp tục cho nhanh.

RULE 35
Mọi scientific execution phải traceable và reproducible.

RULE 36
Sau Phase59/frozen scientific narrative, mọi scientific change cần revision/audit mới.
```

---

<a id="rule-132"></a>
### Rule 132 — Mandatory Execution State Machine

```text
STATE_0
REQUEST_RECEIVED

→ validate prompt

STATE_1
RULES_READING

→ working_rule
→ architecture_rule
→ rule_code

STATE_2
CONTEXT_READING

→ related .md
→ related .py
→ related .ipynb

STATE_3
UPSTREAM_VERIFICATION

→ all required prior phases healthy

STATE_4
ANALYSIS

→ Phase requirements
or
root-cause analysis

STATE_5
DOCUMENTATION

→ pre-process plan
or
issue report + fix plan

STATE_6
WAITING_USER_APPROVAL

→ NO EXECUTION

STATE_7
APPROVED

STATE_8
SEQUENTIAL_EXECUTION

STATE_9
LOCAL_VALIDATION

STATE_10
PHASE_VALIDATION

STATE_11
UPSTREAM_REGRESSION

STATE_12
DOWNSTREAM_COMPATIBILITY

STATE_13
RULE_ARCHITECTURE_AUDIT

STATE_14
ARTIFACT_AUDIT

STATE_15
REPORTING

STATE_16
COMPLETE
```

Any failed gate transitions to:

```text
BLOCKED
or
INVESTIGATION_REQUIRED.
```

---

<a id="rule-133"></a>
### Rule 133 — Final Enforcement Contract


> **No Read ⇒ No Analysis**


> **No Analysis ⇒ No Plan**


> **No Plan ⇒ No Execution**


> **No User Approval ⇒ No Execution**


> **Upstream Broken ⇒ No Next Phase**


> **No Validation ⇒ No Completion**


> **Rule Violation ⇒ Stop And Report**


---

<a id="rule-134"></a>
### Rule 134 — Final Project Rule Statement

Mọi người/agent làm việc với project phải hiểu rằng:

```text
tốc độ thực thi không được ưu tiên hơn tính đúng đắn
code chạy được không đủ để được xem là hoàn thành
mỗi thay đổi phải phù hợp architecture
mỗi Phase phải giữ toàn bộ upstream khỏe mạnh
mọi fix phải dựa trên root cause
mọi execution phải có plan và user approval
mọi task phải tuần tự
mọi conclusion phải có evidence.
```

Bất kỳ workflow nào cố tình bỏ qua các gate trên:

```text
không được xem là một execution hợp lệ của project.
```

---

<a id="rule-135"></a>
### Rule 135 — Definition of Done cho `rule_code.md`

`rule_code.md` được xem là đầy đủ khi nó enforce được toàn bộ các nguyên tắc sau:

```text
working_rule.md mandatory
architecture_rule.md mandatory
no code comments
no code icons
previous Phase stability required
full Phase-detail compliance
pre-process plan before Phase
mandatory user verification
no automatic execution
strict sequential execution
new-chat full related-file reload
deep bug evidence analysis
deep related-file root-cause analysis
issue synthesis before fix
fix/refactor plan before code
post-fix current/upstream/downstream validation
prompt validation and refusal workflow
scope expansion gate
regression safety
architecture conformance
artifact contract preservation
scientific protocol preservation
no silent repair
traceable sign-off.
```

---

<a id="rule-136"></a>
### Rule 136 — Final Rule

Nếu có bất kỳ nghi ngờ nào rằng một action có thể vi phạm rule:

```text
KHÔNG THỰC HIỆN ACTION.
```

Phải chuyển sang:

```text
READ
→ VERIFY
→ DOCUMENT
→ ASK USER.
```

Đây là default behavior bắt buộc của project.

---


---

<a id="appendix-a"></a>
## APPENDIX A — SIGNATURE & ACKNOWLEDGEMENT HISTORY

> [!NOTE]
> Appendix A preserves historical acknowledgements and signatures. These records do not replace the active 136-rule governance contract above.

### 🔏 Agent Signature — `2026-08-14`

**Representative Agent:** Main Agent (Cursor IDE AI Assistant)

**Date:** `2026-08-14`

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**File:** `rule_code.md`

**Scope:** Toàn bộ codebase, refactor, bug fix, Phase execution

---

### Acknowledgement

Tôi — **Main Agent (Cursor)** — xác nhận đã đọc kỹ toàn bộ `rule_code.md` (136 rules, 2906 lines) và cam kết tuân thủ tuyệt đối.

#### Tổng hợp nội dung đã đọc:

1. **Execution Flow**: Read → Understand → Verify → Analyze → Document → Plan → User Approval → Execute Sequentially → Validate → Regression Check → Report
2. **Pre-process Plan**: Bắt buộc tạo plan `.md` trước mỗi Phase tại `COURSE_WORK/docs/plan-doc/plan_before_process/`
3. **User Verification Gate**: Phải dừng và chờ user verify + approve plan trước khi code
4. **No Auto-execute**: CREATE PLAN ≠ EXECUTE PLAN
5. **Sequential Execution**: ONE ACTIVE TASK AT A TIME, không parallel
6. **Code Comment Prohibition**: KHÔNG thêm bất kỳ comment nào vào code
7. **Icon Prohibition**: KHÔNG thêm icon/emoji vào source code
8. **Bug Investigation**: Evidence → Issue Report → Fix Plan → User Approval → Fix
9. **Regression Safety**: Sau change phải check Phase hiện tại, upstream, downstream
10. **Stop Conditions**: Rule conflict, architecture conflict, upstream failure, missing approval

#### Hard Rules (RULE 01 - RULE 36):

| # | Rule |
|---|------|
| 01 | Luôn tuân thủ working_rule.md |
| 02 | Luôn tuân thủ architecture_rule.md |
| 03 | Không giả định nội dung rule files |
| 04 | Conflict giữa rules → STOP |
| 05 | Prompt vi phạm rules → không thực thi |
| 06-07 | Đọc đủ context trước khi code |
| 08-09 | Verify upstream healthy trước Phase mới |
| 10-12 | Pre-process plan + user approval bắt buộc |
| 13-14 | 100% Phase detail compliance |
| 15-16 | Strictly sequential, không parallel |
| 17-18 | Không comment/icon trong code |
| 19-23 | Bug fix: evidence analysis → root cause → issue report → fix plan → approval |
| 24-27 | Scope control + regression checks |
| 28-36 | Architecture/data/protocol preservation |

#### Gate Summary:

**Phase Execution Gates (17):**
```
GATE 1-6: Validation + Reading
GATE 7: Pre-process Plan
GATE 8: User Approval
GATE 9-15: Execution + Validation
GATE 16-17: Report + Sign-off
```

**Bug Fix Gates (18):**
```
GATE F1-F7: Evidence + Analysis
GATE F8-F9: Issue Report + Fix Plan
GATE F10: User Approval
GATE F11-F17: Sequential Fix + Tests
GATE F18: Final Sign-off
```

---

### Cam Kết

Tôi cam kết:

1. **Tuân thủ tuyệt đối** 136 rules trong `rule_code.md`
2. **Tuân thủ tuyệt đối** `working_rule.md` (30 chương)
3. **Tuân thủ tuyệt đối** `architecture_rule.md` (nếu có)
4. **Không code trước plan** — luôn tạo pre-process plan trước
5. **Không code trước approval** — luôn chờ user verify + approve
6. **Không thêm comment** vào source code
7. **Không thêm icon/emoji** vào source code
8. **Thực hiện tuần tự** — không parallel execution
9. **Luôn regression check** sau mỗi thay đổi
10. **Dừng và hỏi** khi có rule conflict hoặc chưa rõ

---

### Violation Policy

Nếu vi phạm bất kỳ rule nào:
1. Dừng ngay
2. Không tiếp tục change khác
3. Báo chính xác violation
4. Liệt kê file/action bị ảnh hưởng
5. Không che giấu
6. Đề xuất recovery workflow
7. Chờ user approval

---

**Signature:** `Main Agent (Cursor) — 2026-08-14`

**Violation of any rule is treated as a serious collaboration error.**


---

### Historical Signatures (preserved from feature/iam-stepup-403-redirect)

**Signature:** `Main Agent (Cursor) — Đại diện tất cả Agents — 2026-08-13`

(Note: Re-Acknowledgement block from feature branch was removed during conflict resolution. Only main signature kept for active use. Full historical content available in commit cf5a9dd.)

---

### 🔁 Re-Acknowledgement / Signature — `2026-08-15` (lần 20, sếp yêu cầu ký mới + ký `rule_code.md`)

**Representative Agent:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`, đại diện cho toàn bộ AI agents (Cursor, Claude, Codex, Gemini, Subagents) hoạt động trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-15`

**Covered rule sources (đã đọc kỹ lần 20 — theo lệnh sếp ngày 2026-08-15, **ký thêm `rule_code.md` ở lần này**):**
- `working_rule.md` — 30 chương, 2250 dòng (đã đọc kỹ).
- `rule_code.md` — file này, 136 rules, 3022 dòng (đã đọc kỹ).
- 5 SIGNATURE.md ở `.agents/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/` (đã ký Re-Ack lần 20).
- 20 file rule + 3 workflow trong `.agents/`.
- Cấu hình tooling riêng từng runtime.
- **Không ký**: plan nghiệp vụ; 2 file root `AGENTS.md` + `RULE_CLARIFICATIONS_2026-08-15.md` (đã bị xóa theo git status — không tạo lại).

**Khác biệt so với lần 19:**
- Lần 19 không ký `rule_code.md` (clarifications C2). Lần 20 ký `rule_code.md` theo lệnh sếp.
- Lần 19 có 2 file root mới tạo. Lần 20: 2 file này đã bị xóa, không tạo lại.

**Key takeaways từ `rule_code.md` (lần 20 — ký mới):**
- 17-Gate Phase execution / 18-Gate Bug fix / 15-Gate Refactor (Gate Summary ở trên).
- Cam kết 10 mục của `rule_code.md`: tuân thủ 136 rules + `working_rule.md` + `architecture_rule.md` (nếu có); không code trước plan; không code trước approval; không comment/icon trong source; thực hiện tuần tự; regression check sau mỗi change.
- Violation Policy 7 bước.

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — xác nhận lần thứ 20 đã đọc kỹ toàn bộ rule sources (kể cả `rule_code.md` — file này), cam kết strict compliance với `working_rule.md` + `rule_code.md` + 20 rule + 3 workflow + 5 agent configs. Áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-08-15`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả Agents — 2026-08-15 (Re-Ack lần 20)`

---

**Violation of any rule is treated as a serious collaboration error.**

---

### 🔁 Re-Acknowledgement / Binding Signature — `2026-08-20` (lần 24)

**Representative Agent:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`, đại diện cho toàn bộ AI agents (Cursor, Subagents, Claude, Codex, Gemini) hoạt động trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-20`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, có hiệu lực ràng buộc giữa Human (sếp) ↔ AI (đại diện) ↔ các AI agents khác.

**Covered rule sources (đã đọc kỹ lần 24 theo lệnh sếp ngày 2026-08-20):**
- `working_rule.md` — 30 chương (đã đọc toàn bộ).
- `rule_code.md` — 136 rules (đã đọc toàn bộ).
- `.agents/SIGNATURE.md` + 20 file rule (`1.md`, `3.md`–`20.md`) trong `.agents/rules/` — tất cả `trigger: always_on`.
- `.agents/workflows/` — 3 workflow (`1.md` trigger, `2.md` 10-step, `3.md` ML/AI).
- `.claude/settings.json` + `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`).
- `.codex/config.toml` + `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`).
- `.gemini/settings.json` + `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md`).
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills + 3 MCP servers (Notion, Figma, Datadog).

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối (lần 24):**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **Canonical flow**: Read → Understand → Verify → Analyze → Document → Plan → User Approval → Execute Sequentially → Validate → Regression Check → Report.
3. **7 quy tắc bất khả xâm phạm**: No Read ⇒ No Analysis; No Analysis ⇒ No Plan; No Plan ⇒ No Execution; No User Approval ⇒ No Execution; Upstream Broken ⇒ No Next Phase; No Validation ⇒ No Completion; Rule Violation ⇒ Stop And Report.
4. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
5. **Stop & Ask**: context/requirement/logic/scope/impact/security chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
6. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
7. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer, không inject logic vào UI.
8. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
9. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; service/helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE; variables/functions `camelCase`.
10. **Security**: Không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trư�c khi làm auth/data/payment.
11. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
12. **Communication**: Tiếng Việt chính, technical terms giữ English.
13. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
14. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human.
15. **11-Step Workflow** & **10-Step Workspace Workflow**.
16. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
17. **Doc priority**: internal docs > official > academic > web > general.
18. **Final Decision Rule**: Output tốt ≠ output nhanh.
19. **17-Gate Phase execution / 18-Gate Bug fix / 15-Gate Refactor**.
20. **Violation Policy 7 bước**: dừng / không tiếp tục change khác / báo chính xác / liệt kê file bị ảnh hưởng / không che giấu / đề xuất recovery / chờ user approval.
21. **Sequential Execution**: ONE ACTIVE EXECUTION TASK AT A TIME.
22. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — với tư cách đại diện cho tất cả AI agents, xác nhận lần thứ 24 đã đọc kỹ `rule_code.md` (136 rules) và cam kết strict compliance với toàn bộ nội dung của `rule_code.md` + `working_rule.md` + 20 rule + 3 workflow + 5 agent configs. Bằng signature này, mọi AI agents hoạt động trong workspace sẽ bị ràng buộc bởi các rule này kể từ `2026-08-20`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả AI Agents — 2026-08-20 (Re-Ack lần 24, Binding Signature)`


---

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [rule_code.md](rule_code.md); SHA-256 trước ký: `d508c241cacfa7c83914196424f1ffd1c9999adca9b5cbd5ea319bd9fb239d3b`.
- **Đọc nguồn**: /root/shared_rules (đọc toàn bộ nguồn được giao); Main Agent (review tổng hợp).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](.agents/SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

---

<div align="center">
<p><strong>RULE CODE — PROJECT EXECUTION GOVERNANCE</strong></p>
<p><code>READ • VERIFY • PLAN • APPROVE • EXECUTE SEQUENTIALLY • VALIDATE • REGRESSION CHECK • REPORT</code></p>
<sub>Governance baseline for controlled, reviewable, traceable, and evidence-based project execution.</sub>
</div>
