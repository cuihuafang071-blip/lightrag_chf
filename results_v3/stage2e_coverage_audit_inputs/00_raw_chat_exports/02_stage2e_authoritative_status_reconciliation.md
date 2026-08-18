可以。我把**本对话里已经出现并被后续接受/冻结的 Stage 2C、2D、2E 记录**按“阶段状态 → 做了什么 → 产物/计数 → 当前权威结论”重新梳理出来。这里不掺后续 Codex coverage audit 的新设想，只整理已经在本对话中成立的记录。

# 一、Stage 2C：剩余全文 candidate-claim 提取

本对话中对 Stage 2C 的权威记录是：

```text
Stage 2C =
remaining 20 fulltexts candidate-claim extraction completed
```

也就是在 Stage 2B 完成8篇 pilot extraction 并做 patch 之后，Stage 2C 继续处理了剩余全文。

当时形成的总体候选池后来经过 Stage 2D 归一化，最终得到：

```text
84 original candidates
+ 4 net additions from splitting
- 1 demoted manipulation check
= 87 normalized candidate claims
```

需要特别注意：

```text
87 normalized candidate claims
=
WORKING RECORDS
```

不是：

```text
87 verified claims
87 formal evidence claims
87 admitted KB records
```

### Stage 2C 当前应理解为

```text
stage2c_extraction =
COMPLETED

role =
WORKING_CANDIDATE_GENERATION

formal_verification =
NO

formal_admission =
NO
```

Stage 2C 的结果后来成为 Stage 2D QC 和 Stage 2E 用户核验的输入。

------

# 二、Stage 2D：完整 candidate pool QC

本对话明确记录的 Stage 2D 状态为：

```text
stage2d_status =
WORKING_BASELINE_ACCEPTED

stage2d_process_conclusion =
PASS_AS_WORKFLOW_CONCLUSION_ONLY

independent_row_level_audit =
NOT_COMPLETED

normalized_candidate_claims =
87 working records

hold_items =
2

method_notes =
2

formal_verified_claims =
0
```

这是非常关键的一组状态。

## Stage 2D 到底“通过”了什么

通过的是：

> **候选池形成、拆分、归一化、QC流程层面的工作基线。**

而不是：

> **87条逐行都经过独立事实核验。**

因此当时专门冻结了：

```text
WORKING_BASELINE_ACCEPTED
≠
INDEPENDENT_ROW_LEVEL_VERIFIED
```

以及：

```text
87 working records
≠
87 formal claims
```

### 87条的形成逻辑

本对话中明确记录为：

```text
84 original candidates
+ 4 net additions from splitting
- 1 demoted manipulation check
= 87 normalized candidate claims
```

所以 Stage 2D 的核心产物可以概括为：

```text
87 normalized candidate claims
=
current working candidate baseline
```

到目前为止，这87条仍然保持：

```text
normalized_candidate_claims =
87 WORKING_RECORDS_UNCHANGED
```

没有因为 Stage 2E 的用户核验被直接改写。

------

# 三、Stage 2E：用户原文核验阶段

Stage 2E 是本对话里记录最多的一段，而且目前**尚未整体完成**。

它目前已经完成了：

```text
Batch 1 user-verdict process
+
Batch 2 user-verdict process
```

但：

```text
Stage 2E overall =
NOT_COMPLETED
```

原因是：

> 目前核验的是 verification objects，而不是已经完成87条working records的逐行覆盖闭环。

------

# 四、Stage 2E Batch 1

## 1. Batch 1 最初的对象数修正

本对话里专门修正过一次计数。

最初：

```text
15 parent verification items
```

其中：

```text
B1-07 split into 2 atomic units
B1-09 split into 2 atomic units
```

所以：

```text
15 original parent items
+ 2 net atomic units
= 17 atomic verdict units
```

再加：

```text
2 isolated original HOLD objects
```

最终：

```text
total_unique_verdict_objects =
19
```

并且特别纠正：

```text
S2E-B1-14
```

已经包含在17个atomic objects中，**不能再额外算一次**。

------

## 2. Batch 1 首轮完成后的状态

经过 B1-01 到 B1-15、HOLD-H1、HOLD-H2 的首次用户判定后：

```text
USER_VERIFIED =
4

NARROWING_REQUIRED =
12

USER_ADJUDICATED_HOLD =
3

REJECTED =
0
```

当时4个直接 VERIFIED 为：

```text
S2E-B1-11
S2E-B1-12
S2E-B1-13
S2E-B1-14
```

三个 HOLD：

```text
S2E-B1-05
HOLD-H1
HOLD-H2
```

12条进入重新收窄签字。

------

## 3. Batch 1 Reverification R1

对象：

```text
S2E-B1-01
S2E-B1-02
S2E-B1-03
S2E-B1-04
```

最终：

```text
4 / 4 VERIFIED
```

累计变为：

```text
USER_VERIFIED =
8

NARROWING_REQUIRED_NOT_REVERIFIED =
8

USER_ADJUDICATED_HOLD =
3
```

------

## 4. Batch 1 Reverification R2

对象：

```text
S2E-B1-06
S2E-B1-07A
S2E-B1-07B
```

最终：

```text
3 / 3 VERIFIED
```

累计：

```text
USER_VERIFIED =
11

NARROWING_REQUIRED_NOT_REVERIFIED =
5

USER_ADJUDICATED_HOLD =
3
```

------

## 5. Batch 1 Reverification R3

对象：

```text
S2E-B1-08
S2E-B1-09A
S2E-B1-09B
S2E-B1-10
S2E-B1-15
```

最终：

```text
5 / 5 VERIFIED
```

所以 Batch 1 最终用户判定状态为：

```text
total_unique_verdict_objects =
19

USER_VERIFIED =
16

USER_ADJUDICATED_HOLD =
3

NARROWING_REQUIRED =
0

REJECTED =
0
```

三个HOLD继续冻结：

```text
S2E-B1-05
=
temperature completely confounded with recirculating-system identity

HOLD-H1
=
publication internal survival-result conflict

HOLD-H2
=
feed-intake direction unresolved
+
experimental-unit independence unresolved
```

因此已经成立：

```text
STAGE2E_BATCH1_USER_VERDICT_PROCESS =
COMPLETED
```

但仍不是：

```text
Stage 2E =
COMPLETED
```

------

# 五、Stage 2E Batch 2

Batch 2 的定位和 Batch 1 不一样。

它专门处理：

```text
NULL
BOUNDARY
CONSTRAINT
LIMITED-SCOPE
```

不是继续找“更多显著关系”。

## Batch 2 对象数

设计并冻结为：

```text
14 verification objects

shrimp =
7

RAS =
7
```

编号：

```text
S2E-B2-01
...
S2E-B2-14
```

并分成：

```text
B2-V1 = 01–04
B2-V2 = 05–08
B2-V3 = 09–14
```

------

# 六、Batch 2 schema 修正记录

在进入真正判定前，本对话专门做过一次 schema hardening。

### 修正1

```text
boundary_type
→
boundary_types
```

允许多值。

### 修正2

`support_polarity` 增加：

```text
CONSTRAINT_ONLY
```

用于例如：

```text
S2E-B2-07 Han 2017
```

这种**边界对象，而不是NULL对象**。

### 修正3

增加：

```text
source_internal_consistency_flag
```

用于区分来源内部冲突、局部冲突、宽泛摘要需要收窄等情况。

------

# 七、Batch 2 V1

对象：

```text
B2-01
B2-02
B2-03
B2-04
```

第一次审计结果：

```text
B2-01 =
NARROWING_REQUIRED

B2-02 =
HOLD

B2-03 =
VERIFIED

B2-04 =
VERIFIED
```

### B2-01

Araujo 2025。

后来冻结：

```text
actual analyzed replication =
2.5 mg/L: 5 ponds
3.5 mg/L: 3 ponds
4.5 mg/L: 5 ponds
```

处理必须视为：

```text
COMPOSITE_DO_MANAGEMENT_TREATMENT
```

因为包含：

```text
DO setpoint
+ automatic primary aeration
+ secondary/back-up aeration management
+ AQ1 low-DO feed suspension
```

------

### B2-02

冻结为：

```text
HOLD
```

原因：

```text
FEED_INPUT_NULL_NOT_DIRECTLY_LOCATED_WITH_INFERENTIAL_STATISTICS
```

关键边界：

```text
FEED_INPUT
≠
FEED_INTAKE
```

------

### B2-03 / B2-04

San Andres 2025：

```text
VERIFIED
```

但实际分析重复数：

```text
low = 4 tanks
medium = 3 tanks
high = 4 tanks
```

并继续保留：

```text
source_internal_consistency_flag =
KNOWN_LOCALIZED_CONFLICT

conflict_scope =
SURVIVAL_OUTCOME_ONLY
```

------

# 八、Batch 2 V2

对象：

```text
B2-05
B2-06
B2-07
B2-08
```

最终：

```text
B2-05 =
HOLD

B2-06 =
VERIFIED

B2-07 =
VERIFIED

B2-08 =
VERIFIED
```

### B2-05

Seidman & Lawrence 1985：

```text
HOLD
```

原因：

```text
FULL_TEXT_RESULT_LEVEL_SUPPORT_INCOMPLETE
```

目前只有正式摘要级：

```text
apparent total dry-matter digestibility NULL
```

但缺全文结果表、具体数值、实验单位结构等。

------

### B2-06

Huang 2020：

```text
VERIFIED
```

只允许覆盖：

```text
CAT mRNA
SOD
GSH-PX
MDA
```

且：

```text
selected antioxidant NULL
≠
overall biological effect NULL
```

------

### B2-07

Han 2017：

```text
VERIFIED
support_polarity =
CONSTRAINT_ONLY
```

核心：

```text
COMPOSITE_WASTE_ACCUMULATION_PROGRAM
```

不能拆成：

```text
ammonia alone
nitrite alone
water-exchange alone
```

------

### B2-08

Pedersen 2012：

```text
VERIFIED
```

SGR NULL，但因素仍为：

```text
COMPOSITE_LOAD_TREATMENT
```

------

# 九、Batch 2 V3

对象：

```text
B2-09
B2-10
B2-11
B2-12
B2-13
B2-14
```

审计后：

```text
B2-09 =
VERIFIED

B2-10 =
VERIFIED

B2-11 =
VERIFIED

B2-12 =
NARROWING_REQUIRED

B2-13 =
VERIFIED

B2-14 =
VERIFIED
```

### B2-12 是关键特殊对象

Davidson 2017。

原本差点被写成：

```text
10 vs 99 mg/L NO3-N
→ survival NULL
```

后来修正为：

```text
comparison_support_type =
DESCRIPTIVE_ONLY
```

真正支持的是：

```text
~10 mg/L group:
cumulative survival >99%

~99 mg/L group:
cumulative survival >99%
```

但：

```text
survival_specific_inferential_test =
NOT_LOCATED
```

所以：

```text
inferential_null_claim_allowed =
NO
```

当前临时字段：

```text
support_polarity =
NOT_ASSIGNED_PENDING_FORMAL_MAPPING
```

只能是：

```text
PACKAGE_LEVEL_PLACEHOLDER_ONLY
```

不能写回87条working records。

后来 B2-12 完成收窄重新签字，最终：

```text
B2-12 =
VERIFIED
```

但 VERIFIED 的是**描述性结果对象**，不是NULL。

------

# 十、Batch 2 最终状态

经过 B2-01 和 B2-12 的 narrowed-text reverification：

```text
batch2_total_verification_objects =
14

batch2_USER_VERIFIED =
12

batch2_USER_ADJUDICATED_HOLD =
2

batch2_NARROWING_REQUIRED =
0

batch2_REJECTED =
0
```

两个HOLD：

```text
B2-02
B2-05
```

所以已经成立：

```text
STAGE2E_BATCH2_USER_VERDICT_PROCESS =
COMPLETED
```

------

# 十一、Stage 2E 当前累计状态

Batch 1：

```text
19 objects
16 VERIFIED
3 HOLD
```

Batch 2：

```text
14 objects
12 VERIFIED
2 HOLD
```

累计：

```text
completed verification objects =
33

USER_VERIFIED =
28

USER_ADJUDICATED_HOLD =
5

NARROWING_REQUIRED =
0

REJECTED =
0
```

但是一直冻结：

```text
33 verification objects
≠
33 working candidate rows

28 USER_VERIFIED
≠
28 formal verified claims

5 HOLD
≠
5 rejected claims
```

这是目前 Stage 2E 最重要的总账边界。

------

# 十二、Stage 2E 目前还没有完成

目前不能写：

```text
STAGE2E =
COMPLETED
```

原因不是 Batch 1/2 还有未签字对象。

它们已经分别闭合。

真正缺的是：

```text
87 working records
↔
33 completed verification objects
```

之间还没有完成**权威逐行coverage mapping**。

所以当前已经转入的下一阶段不是 Batch 3，而是：

```text
STAGE2E_REMAINING_WORKING_CANDIDATE_COVERAGE_AND_NEXT_BATCH_SCOPE_DECISION_ONLY
```

后来又进一步冻结执行方式为：

```text
Codex =
LOCAL_READONLY_COVERAGE_MAPPER

GPT =
INDEPENDENT_REVIEW_AND_SCOPE_GATEKEEPER

User =
FINAL_SCOPE_DECISION
```

当前最新停止点已经推进到：

```text
READY_FOR_CODEX_COVERAGE_AUDIT_INSTRUCTION_GENERATION_ONLY
```

但**正式Codex指令尚未生成**。

------

# 十三、一条线看完 Stage 2C → 2D → 2E

```text
Stage 2C
剩余20篇全文candidate extraction
↓
形成working candidate pool

Stage 2D
candidate pool QC / normalization
↓
87 normalized candidate claims
↓
WORKING_BASELINE_ACCEPTED
但没有independent row-level audit

Stage 2E Batch 1
19 verification objects
↓
16 VERIFIED + 3 HOLD

Stage 2E Batch 2
14 verification objects
↓
12 VERIFIED + 2 HOLD

累计
33 verification objects
↓
28 VERIFIED + 5 HOLD

但：
33 objects ≠ 33 working rows
↓
因此Stage 2E仍未完成
↓
下一步：
只读coverage audit
↓
确认87 working records与33 objects的覆盖关系
↓
再决定Batch 3范围
```

## 当前最权威的一句话

> **Stage 2C 已完成 working candidate 提取；Stage 2D 已把候选池归一化为87条 working records，但仅属于 workflow/QC baseline，不是逐行独立验证；Stage 2E 已完成 Batch 1 和 Batch 2 共33个 verification objects 的最终用户判定，其中28 VERIFIED、5 HOLD，但尚未建立33个verification objects与87条working records之间的完整coverage map，因此Stage 2E整体尚未闭合，也尚未授权formal evidence admission。**