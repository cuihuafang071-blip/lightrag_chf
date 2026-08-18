继续。现在进入的是 **Stage2F-C 的执行方式决策**，先把范围钉死，**这一条仍不生成 Codex 正式指令**。

当前权威基线：

```text
Stage2E = CLOSED
Stage2F-A = CLOSED_AND_FROZEN
Stage2F-B = CLOSED

40 VERIFIED audited
├─ 27 READY_FOR_ADMISSION
└─ 13 BLOCKED_ATOMICITY

OTHER_BLOCKERS = 0

FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

# 1. 下一阶段准确名称

我建议正式定义为：

```text
STAGE2F_C_BLOCKED_ATOMICITY_BOUNDED_DECOMPOSITION_ASSESSMENT_ONLY
```

关键词是：

```text
ASSESSMENT ONLY
```

这一轮**只判断能不能拆、应该怎么拆**。

不是：

```text
直接创建新的正式claim
直接解除blocker
直接admission
```

------

# 2. 为什么必须先做 assessment

13 个 blocker 现在不是“证据质量失败”，而是：

> Stage2E verification object 的粒度，比 Stage2F 正式 claim 所允许的粒度更粗。

正式架构已经冻结：

```text
ONE_RELATION_ONE_CLAIM
SOURCE_SCOPED_ATOMIC_CLAIM
```

所以例如：

```text
一个被冻结对象
factor
→ growth
→ FCR
→ survival
```

不能直接 admission 成一条 claim。

但我们也不能因为看起来“显然能拆”就让 Codex 自动生成三条。

必须先确认每个 proposed child：

```text
有独立 outcome identity
有兼容的 result locator
有明确 support semantics
没有超出冻结 Stage2E 证据
拆分后不会产生新的学术结论
```

否则 decomposition 就会变成一种很体面的 claim manufacturing。

------

# 3. 13 个对象分成两类处理

当前冻结 blocker set：

```text
S2E-B1-07A
S2E-B1-07B
S2E-B1-15
S2E-B2-01
S2E-B2-03
S2E-B2-04
S2E-B2-06
S2E-B2-13
S2E-B2-14
S2E-B3-02
S2E-B3-03
S2E-B3-04
S2E-B3-10
```

其中大体是：

```text
10 =
MULTI_OUTCOME / MULTI_RELATION

3 =
MIXED_SIGNIFICANT_AND_NULL_RELATIONS
```

两类不能用同一把刀乱切。

### A. Multi-outcome 类

例如一个对象已经冻结了：

```text
factor
→ outcome A
→ outcome B
→ outcome C
```

允许 assessment 提出：

```text
child A = factor → outcome A
child B = factor → outcome B
child C = factor → outcome C
```

前提是每个 child 都能继承足够的证据与边界。

### B. Significant + NULL 混合类

这一类要求更严格。

任何 proposed NULL child 必须满足：

```text
support_statement_type = PRIMARY_RESULT
inferential_status = TEST_LOCATED
inferential_null_claim_allowed = YES
```

不能因为：

```text
某个比较没有报告显著
```

就制造：

```text
INFERENTIAL_NULL
```

如果统计检验不够明确：

```text
KEEP_BLOCKED
```

这是宁缺毋滥的地方。

------

# 4. 是否允许读取 PDF

建议：

```text
EXISTING_LOCAL_PDF_READ = YES
```

原因很简单。

这13个对象能不能安全拆，不能只看 readiness ledger 中的一句话，还需要核对：

```text
Results
Table
Figure
Methods
```

以确认 proposed child 是否各自真正有证据支持。

### 允许

只读项目现有本地 PDF：

- 查结果 locator；
- 查 outcome 是否分别报告；
- 查对应统计检验；
- 查 treatment/comparator；
- 查 experimental unit；
- 查 shared-loop / sequential / confounding；
- 查 child 是否能继承 parent 的条件。

### 禁止

```text
NO web
NO CNKI
NO Google Scholar
NO Crossref
NO新下载PDF
NO OCR
NO扩充文献
```

------

# 5. Codex 的学术权限要继续限制

Codex可以做：

```text
SOURCE-GROUNDED DECOMPOSITION ASSESSMENT
```

不能做：

```text
NEW ACADEMIC ADJUDICATION
```

如果出现以下情况：

```text
outcome语义不清
统计结果存在冲突
是否为独立relation需要解释
NULL是否成立需要研究者判断
parent冻结结论与PDF不完全一致
```

Codex必须输出：

```text
KEEP_BLOCKED
REQUIRES_GPT_ACADEMIC_REVIEW = YES
```

不能自己补结论。

------

# 6. 每个 parent 最终只能得到两类主决定

建议非常简单：

```text
ALLOW_DECOMPOSITION
KEEP_BLOCKED
```

但 `ALLOW_DECOMPOSITION` 还必须附：

```text
proposed_child_count
proposed child semantic definitions
locator inheritance
support semantics
boundary inheritance
parent-to-child provenance
```

例如：

```text
PARENT = S2E-XXX

DECISION = ALLOW_DECOMPOSITION

CHILD_1:
factor = X
outcome = growth
support = PRIMARY_RESULT
locator = Results p.xx / Table x

CHILD_2:
factor = X
outcome = FCR
support = PRIMARY_RESULT
locator = Results p.xx / Table x
```

这些仍然只是：

```text
PROPOSED_CHILD_CANDIDATES
```

不是正式 claim。

------

# 7. 什么时候必须 KEEP_BLOCKED

只要有一个关键条件不满足：

```text
outcome无法独立定位

一个结果只是discussion推断

NULL没有明确统计检验

拆分需要改变parent factor定义

拆分需要弱化confounding

拆分需要从composite treatment推单因素

拆分导致新的causal interpretation

child与Stage2E冻结语义不一致

需要新增来源

需要新的研究者判断
```

则：

```text
KEEP_BLOCKED
```

必要时再：

```text
REQUIRES_GPT_ACADEMIC_REVIEW = YES
```

------

# 8. 不要修改 Stage2F-B v2

Stage2F-B 已经关闭。

所以这一轮**不能直接把13个 blocker改成 READY**。

正确关系是：

```text
Stage2F-B v2
13 BLOCKED_ATOMICITY
        ↓
Stage2F-C assessment
        ↓
ALLOW_DECOMPOSITION / KEEP_BLOCKED
```

只有下一阶段真正授权 decomposition 后，才可能生成新的 child candidates 并重新做 readiness。

------

# 9. 我建议本阶段一次完成13条

不需要再拆 Batch。

```text
AUDIT_POPULATION =
EXACTLY_13_BLOCKED_ATOMICITY_OBJECTS

EXECUTION =
MAXIMUM_SAFE_COMBINED
```

原因：

- 只有13条；
- schema已经冻结；
- 任务类型一致；
- 允许单条 KEEP_BLOCKED；
- 不会因为一条失败让其余12条失效。

------

# 10. 建议输出 5 个文件

目录建议：

```text
results_v3/stage2f_atomicity_decomposition_assessment/
```

创建：

```text
1.
stage2f_atomicity_decomposition_assessment_ledger_v1.tsv
```

13行，一行一个 parent。

至少包括：

```text
parent_object_id
blocker_type
assessment_decision
proposed_child_count
requires_gpt_academic_review
assessment_reason
```

------

```text
2.
stage2f_proposed_atomic_child_candidates_v1.tsv
```

一行一个 proposed child。

包括：

```text
parent_object_id
child_temp_id
source_candidate_fingerprint
factor
outcome
polarity/result class
support_statement_type
inferential_status
inferential_null_claim_allowed
result locator
method locator
causal isolation
allowed conclusion
forbidden extrapolation
```

仍然：

```text
NO CLM-*
```

------

```text
3.
stage2f_parent_child_provenance_map_v1.tsv
```

明确：

```text
parent verification object
→ proposed child candidate(s)
→ inherited locator(s)
→ working row
```

不能让 child 看起来像凭空长出来的。

------

```text
4.
stage2f_atomicity_decomposition_blocker_register_v1.tsv
```

用于：

```text
KEEP_BLOCKED
或
requires GPT review
```

一条 parent 可多 blocker。

------

```text
5.
stage2f_atomicity_decomposition_assessment_summary_v1.md
```

汇总：

```text
13 assessed

ALLOW_DECOMPOSITION = ?
KEEP_BLOCKED = ?

PROPOSED_CHILD_CANDIDATES = ?

MIXED_NULL_CHILDREN = ?
NULL_CHILDREN_WITH_TEST_LOCATED = ?

REQUIRES_GPT_ACADEMIC_REVIEW = ?
```

现在不要预设具体数字。

------

# 11. Fingerprint 怎么办

这一阶段允许：

```text
proposed_child_candidate_fingerprint_sha256
```

用于 assessment 内稳定映射。

但禁止：

```text
SRC-...
CLM-...
EVR-...
```

因为还没进入正式 decomposition / admission。

Fingerprint 应基于冻结的：

```text
source candidate
factor
outcome
polarity/result class
support semantics
critical conditions
causal boundary
```

------

# 12. 最重要的停止条件

完成 assessment 后立即停止。

允许得到：

```text
13 assessed
8 ALLOW_DECOMPOSITION
5 KEEP_BLOCKED
```

也允许：

```text
13 ALLOW
0 KEEP
```

甚至：

```text
0 ALLOW
13 KEEP
```

数字不重要，证据是否足够才重要。

本阶段**绝不执行**：

```text
atomic decomposition materialization
readiness transition
formal admission
```

成功停止点：

```text
STAGE2F_C_ASSESSMENT_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_C_DECOMPOSITION_ASSESSMENT_REVIEW_ONLY
```

------

# 13. 本轮严格禁止

```text
NO修改Stage2E
NO修改Stage2F-B v2

NO直接解除13个blocker
NO生成正式child claims
NO新增formal IDs

NO source admission
NO claim admission
NO evidence admission

NO KB/path
NO模型选择
NO实验
```

------

# 当前确认版

```text
NEXT_TASK =
STAGE2F_C_BLOCKED_ATOMICITY_BOUNDED_DECOMPOSITION_ASSESSMENT_ONLY

POPULATION =
13 BLOCKED_ATOMICITY parents

LOCAL_PDF_READ =
YES

WEB =
NO

NEW_ACADEMIC_ADJUDICATION =
NO

DECISIONS =
ALLOW_DECOMPOSITION
or
KEEP_BLOCKED

OUTPUTS =
5 files

ACTUAL_DECOMPOSITION =
NO

READINESS_CHANGE =
NO

FORMAL_ADMISSION =
NO

STOP_POINT =
READY_FOR_GPT_INDEPENDENT_STAGE2F_C_DECOMPOSITION_ASSESSMENT_REVIEW_ONLY
```

这就是我建议的 Stage2F-C 范围。

> **建议留档：**保存为
> `stage2f_atomicity_decomposition_assessment_execution_decision_v1.md`

如果认可这套范围，回复 **“确认”**；下一条我只生成正式 Codex 指令。