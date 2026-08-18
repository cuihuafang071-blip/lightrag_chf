确认进入 **Stage2F-B 任务设计**。这里先把真正执行 40-object readiness audit 的边界一次定死，**这条仍不是 Codex 正式指令**。

当前冻结架构已经明确：40 个 VERIFIED 对象只能在未来审计中得到 `READY_FOR_ADMISSION` 或具体 `BLOCKED_*`，单对象 blocker 不等于全局失败；正式 ID 和 admission 仍然禁止。

# Stage2F-B 推荐执行方案

```text
CURRENT_STAGE =
STAGE2F_B_PRE_ADMISSION_READINESS_AUDIT_TASK_DESIGN_ONLY

EXECUTION_METHOD =
CODEX_LOCAL_READONLY_EVIDENCE_AUDIT
+
GPT_INDEPENDENT_REVIEW
```

## 1. 为什么必须做

Stage2E 的：

```text
VERIFIED = 40
```

只证明这些 verification objects 已经通过前一阶段学术核验。

Stage2F-B 要回答另一件事：

```text
这些对象是否已经具备
进入正式 source / claim / evidence 层
所需的身份、定位、原子性、方法边界和 provenance？
```

因此：

```text
VERIFIED
↓
Stage2F-B readiness audit
↓
READY_FOR_ADMISSION / BLOCKED_*
↓
以后才可能 formal admission
```

没有这一层，就直接 admission，相当于精心设计了门禁系统，然后把门拆了。

------

# 2. 是否允许 Codex 读取本地 PDF

我的建议：

```text
LOCAL_EXISTING_PDF_READ =
AUTHORIZED
```

但边界非常窄。

### 允许

Codex 可以只读现有本地来源文件，用来确认：

- source bibliographic identity；
- DOI 是否已经出现在本地 PDF / 已有材料；
- factor/outcome 原始术语；
- Methods 位置；
- Results/Table/Figure 位置；
- experimental unit；
- treatment conditions；
- statistics locator；
- source 内直接 supporting passage。

### 禁止

```text
NO web search
NO Google Scholar
NO Crossref
NO新下载PDF
NO补充新来源
NO新candidate claim
NO重新判Stage2E verdict
```

也不建议本轮 OCR。

若现有 PDF 无法可靠提取或定位：

```text
BLOCKED_LOCATOR
```

而不是让 Codex 猜。扫描件和机器抽取失败并不会因为项目快结束了就突然变得可信。

------

# 3. Codex 能不能作新的学术判断

不能。

本轮 Codex 的权限是：

```text
SOURCE_GROUNDING_AND_READINESS_AUDIT
```

而不是：

```text
NEW_ACADEMIC_ADJUDICATION
```

如果 PDF 中发现的内容与冻结对象出现新的语义冲突，例如：

- factor identity 不确定；
- outcome identity 可能不是冻结含义；
- 新发现 source 内部矛盾；
- causal boundary 无法与冻结结论协调；
- 是否应该拆 claim 需要重新解释实验；

则：

```text
不得修改原对象
不得自行裁决
```

只允许：

```text
specific BLOCKED_*
+
REQUIRES_GPT_ACADEMIC_REVIEW = YES
```

Stage2E verdict 原封不动保留。

------

# 4. Source identity 怎么审

本轮不联网。

优先级：

```text
A. 已存在且可验证的 DOI
   来自本地PDF或现有冻结材料

否则

B. BIBLIOGRAPHIC_FINGERPRINT
   title
   ordered authors
   year
   venue
   + compatible local artifact evidence
```

如果仍无法唯一解析：

```text
BLOCKED_SOURCE_IDENTITY
```

只生成：

```text
source_candidate_fingerprint_sha256
```

不得生成：

```text
SRC-...
```

也就是说，本轮可以确定“未来这是同一个 source candidate”，但不能给它发正式身份证。v2.1 已经要求首次真正 materialization 时才冻结正式 `source_identity_basis`。

------

# 5. Locator 精度

这是本轮最关键的执行标准。

一个 READY 对象必须至少有：

```text
RESULT_LOCATOR = REQUIRED
```

建议 locator 记录：

```text
pdf_artifact_reference
pdf_page_1based
printed_page_label      # 若存在
section
table / figure          # 若适用
result_anchor
```

`result_anchor` 只用于短定位，不保存大段原文。

### Primary-result claim

不能仅靠 Discussion。

必须直接落到：

```text
Results
Table
Figure
或明确的result-bearing source span
```

### 如果方法边界不是结果段能证明的

例如：

```text
experimental unit
shared RAS loop
sequential treatment
replication
duration
```

则额外需要：

```text
METHOD_LOCATOR
```

所以一个对象完全可以：

```text
locator_candidate_count > 1
```

这不会增加 claim 数量。v2.1 本来就允许一条 source-scoped claim 对应多个 evidence-support records。

------

# 6. 40 条是否一次完成

建议：

```text
AUDIT_POPULATION = ALL_40_VERIFIED_OBJECTS
MERGE_LEVEL = MAXIMUM_SAFE_COMBINED
```

不再人为拆 Batch1/2/3。

但执行内部应：

```text
GROUP_BY_SOURCE
```

先把同一 publication 的：

- source identity；
- PDF artifact；
- dataset family；
- bibliographic metadata；

检查一次，再映射到相关 verification objects。

这样避免同一篇论文被机械读取五遍，人类已经创造了足够多的重复劳动。

最终仍必须：

```text
EXACTLY_40_OBJECT_RESULTS
```

六个 HOLD 单独执行 exclusion check：

```text
EXACTLY_6_HOLD_EXCLUDED
```

------

# 7. 单对象 blocker 是允许结果

对象结果：

```text
READY_FOR_ADMISSION

BLOCKED_LOCATOR
BLOCKED_SOURCE_IDENTITY
BLOCKED_VARIABLE_IDENTITY
BLOCKED_PROVENANCE
BLOCKED_ATOMICITY
BLOCKED_METHOD_BOUNDARY
```

例如：

```text
READY = 31
BLOCKED_LOCATOR = 6
BLOCKED_METHOD_BOUNDARY = 3
```

这是合法结果：

```text
AUDIT_LEVEL_STATUS =
COMPLETED_WITH_BLOCKERS
```

不是失败。

### 多 blocker 情况

一个对象可以记录全部：

```text
blocking_reasons[]
```

为了让 `primary_object_result` 可重复，我建议沿用确定性 reporting precedence：

```text
BLOCKED_SOURCE_IDENTITY
>
BLOCKED_PROVENANCE
>
BLOCKED_LOCATOR
>
BLOCKED_VARIABLE_IDENTITY
>
BLOCKED_ATOMICITY
>
BLOCKED_METHOD_BOUNDARY
```

这个 precedence **只用于主状态统计**。

真正的信息以：

```text
blocking_reasons[]
```

为准，不代表前面的 blocker 在学术意义上“更严重”。

------

# 8. READY 的严格条件

一个对象只有所有 mandatory gates 通过才是：

```text
READY_FOR_ADMISSION
```

至少包括：

```text
source identity              PASS
atomicity                    PASS
factor/outcome identity      PASS
support semantics            PASS
direct locator               PASS
method boundary              PASS
causal isolation             resolved
experimental-unit structure  resolved
provenance                   PASS
authority preserved          PASS
historical/source text axes  valid
conclusion envelope          PASS
```

Dataset family 可以：

```text
UNRESOLVED
```

而不阻断 READY，但必须：

```text
independence_count_eligibility =
UNRESOLVED_DO_NOT_COUNT
```

不能因为暂时不知道是不是共享数据，就先把它统计成独立证据。

------

# 9. Support semantics 必须执行 v2.1 validator

尤其禁止：

```text
INFERENTIAL_NULL
+ support_statement_type != PRIMARY_RESULT

INFERENTIAL_NULL
+ inferential_status != TEST_LOCATED

DESCRIPTIVE_ONLY
+ TEST_LOCATED

MODEL_OR_PREDICTION
+ inferential_null_claim_allowed = YES

absence of test
→ inferential NULL
```

这是刚刚辛辛苦苦修到 v2.1 的东西，如果 audit 又不用它，那前面几轮架构审查就成了高级文档园艺。

------

# 10. 本轮建议一次生成 6 个文件

目录建议：

```text
results_v3/stage2f_pre_admission_audit/
```

创建：

```text
1.
stage2f_pre_admission_readiness_ledger_v1.tsv
```

严格：

```text
40 rows
1 row / VERIFIED object
```

包含全部 gate、primary result、blocking reasons。

```text
2.
stage2f_pre_admission_source_identity_candidates_v1.tsv
```

一行一个 distinct source candidate，包含：

```text
bibliographic metadata
DOI if locally supported
proposed source_identity_basis
source_candidate_fingerprint_sha256
artifact provenance
duplicate status
dataset family status
```

无 formal ID。

```text
3.
stage2f_pre_admission_locator_candidates_v1.tsv
```

一行一个 locator candidate：

```text
verification object
source fingerprint
claim fingerprint candidate
PDF
page
section/table/figure
locator role = RESULT / METHOD / SUPPORTING_BOUNDARY
source_evidence_text_status
4.
stage2f_pre_admission_reverse_map_v1.tsv
```

支持：

```text
object
↔ source candidate
↔ source-scoped claim candidate fingerprint
↔ locator candidates
↔ working row / NO_BASELINE_ROW
5.
stage2f_pre_admission_blocker_register_v1.tsv
```

一行一个 blocker，不是一行一个 blocked object，因此一个对象可以出现多行。

```text
6.
stage2f_pre_admission_readiness_audit_summary_v1.md
```

包含：

- 40-object reconciliation；
- 6 HOLD exclusion；
- READY / 各 BLOCKED 数；
- source candidates 数；
- claim candidates 数；
- locator 数；
- dataset independence；
- authority分布；
- semantic recovery；
- unresolved items；
- audit-level status；
- 下一 readiness。

------

# 11. 本轮最重要的“不生成”

必须保持：

```text
FORMAL_SOURCE_IDS = 0
FORMAL_CLAIM_IDS = 0
FORMAL_EVIDENCE_RECORD_IDS = 0

CANONICAL_SOURCE_RECORDS = 0
CANONICAL_CLAIM_RECORDS = 0
EVIDENCE_SUPPORT_RECORDS_ADMITTED = 0

FORMAL_ADMISSION_PERFORMED = NO
```

允许的是：

```text
source_candidate_fingerprint_sha256
claim_candidate_fingerprint_sha256
locator_candidate_fingerprint_sha256
```

这些只是 audit fingerprints，不是 formal IDs。

------

# 12. Global fail-closed 条件

只有下面这些才让**整个 audit**：

```text
FAILED_CLOSED
```

例如：

```text
46 / 40 / 6 frozen population不一致

VERIFIED对象缺失或重复

HOLD进入40-object population

v2.1 architecture输入版本/hash不一致

Stage2E frozen输入被修改

无法保证read-only执行

authority/provenance出现系统性丢失

输出无法对账到40对象

意外创建formal ID
意外创建canonical record
意外执行admission
```

而这些：

```text
某篇缺locator
某个DOI不确定
某对象variable conflict
某对象method boundary不足
```

只是 object-level blocker。

------

# 13. 成功停止点

如果结构执行正常，无论有没有 blocker：

```text
PRE_ADMISSION_AUDIT_PERFORMED = YES
OBJECT_RESULTS_ASSIGNED = 40

AUDIT_LEVEL_STATUS =
COMPLETED
or
COMPLETED_WITH_BLOCKERS
```

然后：

```text
FORMAL_ADMISSION_PERFORMED = NO
FORMAL_IDS_ASSIGNED = NO
```

停止在：

```text
NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_B_PRE_ADMISSION_AUDIT_REVIEW_ONLY
```

**不能自动进入 formal admission。**

我会随后独立复核：

```text
40-object population
6 HOLD exclusion
source grouping
locator sufficiency
support semantics
READY判定
每个BLOCKED原因
claim-candidate cardinality
dataset independence
以及是否存在Codex越权学术判断
```

------

## 本次执行范围确认版

```text
STAGE =
STAGE2F_B_PRE_ADMISSION_READINESS_AUDIT

EXECUTION =
CODEX_LOCAL_READONLY

EXISTING_LOCAL_PDF_READ =
YES

WEB =
NO

NEW_PDF =
NO

OCR =
NO

NEW_ACADEMIC_ADJUDICATION =
NO

AUDIT_POPULATION =
40 VERIFIED

HOLD_EXCLUSION_CHECK =
6

MERGE_LEVEL =
MAXIMUM_SAFE_COMBINED

OUTPUT_FILES =
6

FORMAL_IDS =
NO

FORMAL_ADMISSION =
NO

STOP_POINT =
READY_FOR_GPT_INDEPENDENT_STAGE2F_B_PRE_ADMISSION_AUDIT_REVIEW_ONLY
```

> **建议留档：**这份 Stage2F-B 执行方式决策已经足够重要，建议保存为
> `stage2f_pre_admission_readiness_audit_execution_method_decision_v1.md`。

请回复 **“确认”**。下一条我只生成可以直接发给 Codex 的正式 Stage2F-B 执行指令。