下一步不是处理那 13 个 `BLOCKED_ATOMICITY`，也不是 formal admission。现在先把刚才已经由我裁决的 **6 个对象修正机械落盘**，把 Stage2F-B 的账本收干净。

当前唯一正确阶段是：

```text
STAGE2F_B_PRE_ADMISSION_AUDIT_BOUNDED_CORRECTION_ONLY
```

## 1. 为什么必须先做这一步

现在 Codex 的 v1 audit 还是：

```text
READY_FOR_ADMISSION = 26
BLOCKED_ATOMICITY = 13
BLOCKED_VARIABLE_IDENTITY = 1
```

但经过独立审查，权威结论已经变成：

```text
READY_FOR_ADMISSION = 27
BLOCKED_ATOMICITY = 13
BLOCKED_VARIABLE_IDENTITY = 0
```

同时有 5 个原本已经 READY 的对象，`allowed_conclusion` 写得过宽，需要收窄，但**不改变 READY 状态**。

所以现在存在：

```text
GPT authoritative review
!=
machine-readable audit artifacts
```

必须先对齐。不能一边拿 27 READY 当真，一边项目里的 TSV 还写着 26。数据库这种东西对“精神上已经修好了”通常不太买账。

------

# 2. 本轮只允许改 6 个对象

### A. 5 个 conclusion-envelope normalization

```text
S2E-B1-14
S2E-B3-06A
S2E-B3-06B
S2E-B3-07A
S2E-B3-07B
```

它们：

```text
primary_object_result = READY_FOR_ADMISSION
```

保持不变。

只收窄 claim candidate 的 conclusion envelope。

### `S2E-B1-14`

只能保留：

```text
composite feed-type treatment
→ TAN
```

不得再把 `NO2-N` 一起写进当前 candidate。

### `S2E-B3-06A`

只允许：

```text
feeding-frequency treatment
→ observed ammonia-removal comparison
```

不携带 nitrite outcome。

### `S2E-B3-06B`

只允许：

```text
feeding-frequency treatment
→ observed nitrite-removal comparison
```

不携带 ammonia outcome。

两者都继续保持：

```text
DESCRIPTIVE_ONLY
no treatment-effect significance claim
component scope only
```

### `S2E-B3-07A`

只保留：

```text
sequential turbidity periods
→ feeding latency
```

### `S2E-B3-07B`

只保留：

```text
sequential turbidity periods
→ total feeding time
```

两者都禁止写：

```text
turbidity caused...
```

必须保留：

```text
causal_isolation = NO
sequential order
time/cohort confounding
body-size confounding
shared RAS loop
```

------

# 3. 第 6 个对象是正式 readiness correction

```text
S2E-B3-08
```

从：

```text
BLOCKED_VARIABLE_IDENTITY
```

修正为：

```text
READY_FOR_ADMISSION
```

但不是“术语冲突消失了”。

正确状态应该体现：

```text
variable_identity_gate =
PASS_WITH_BOUNDED_CONFLICT

source_internal_consistency_status =
BOUNDED_TERMINOLOGY_CONFLICT_NON_FATAL_FOR_CONSTRAINT_ONLY
```

核心 claim candidate 仍然只是：

```text
prediction / feature importance
does not establish causal identification
```

不得产生：

```text
NO2 causes mortality
nitrate causes mortality
specific nitrogen variable is causal
```

并保持：

```text
independence_count_eligibility =
UNRESOLVED_DO_NOT_COUNT
```

这条也应该把：

```text
REQUIRES_GPT_ACADEMIC_REVIEW
```

从待复核状态改成类似：

```text
NO
```

同时记录：

```text
GPT_ACADEMIC_REVIEW_COMPLETED = YES
```

以及引用我们刚保存的独立审查文件作为 adjudication basis。

------

# 4. 13 个 atomicity blocker 一律不动

冻结：

```text
BLOCKED_ATOMICITY = 13
```

本轮：

```text
NO atomic decomposition
NO新增claim candidate
NO把multi-outcome object拆开
```

即使已经很清楚怎么拆，也不允许 Codex 顺手做。顺手通常就是治理文件开始长腿的地方。

------

# 5. 推荐一次做成完整 v2 audit package

为了版本自洽，我建议**不只改其中几个 TSV**，而是生成一套新的 v2 package，旧 v1 全部保留。

创建：

```text
1.
stage2f_pre_admission_readiness_ledger_v2.tsv

2.
stage2f_pre_admission_source_identity_candidates_v2.tsv

3.
stage2f_pre_admission_locator_candidates_v2.tsv

4.
stage2f_pre_admission_reverse_map_v2.tsv

5.
stage2f_pre_admission_blocker_register_v2.tsv

6.
stage2f_pre_admission_readiness_audit_bounded_correction_summary_v1.md
```

目录仍然：

```text
results_v3/stage2f_pre_admission_audit/
```

### 为什么 source candidate 文件也生成 v2

理论上18个 source candidates 应该完全不变。

但生成同版本 package 后，我们可以明确检查：

```text
SOURCE_CANDIDATES = 18
source identities changed = 0
```

不用以后把 v1 source table 和 v2 readiness ledger 拼着用。版本拼盘是文件治理里一种很廉价的惊喜。

------

# 6. Fingerprint 怎么处理

这是这一轮必须严格的地方。

不能人工规定：

```text
fingerprint unchanged
```

也不能人工规定：

```text
fingerprint must change
```

应该按冻结算法**重新计算**。

对于6个修正对象：

```text
recompute claim_candidate_fingerprint_sha256
```

如果 claim fingerprint 改变，则必须同步重算所有依赖它的：

```text
locator_candidate_fingerprint_sha256
reverse-map references
```

如果按照冻结 fingerprint inputs 算出来确实不变，也接受。

要求：

```text
DETERMINISTIC_RECOMPUTATION_ONLY
```

不允许为了保持与 v1 一致而复制旧 hash。

------

# 7. 修完后的预期计数

这次预期非常明确：

```text
AUDIT_INPUT_OBJECTS = 46
VERIFIED_AUDITED = 40
HOLD_EXCLUDED = 6

READY_FOR_ADMISSION = 27

BLOCKED_ATOMICITY = 13

BLOCKED_VARIABLE_IDENTITY = 0
BLOCKED_LOCATOR = 0
BLOCKED_SOURCE_IDENTITY = 0
BLOCKED_PROVENANCE = 0
BLOCKED_METHOD_BOUNDARY = 0

TOTAL_OBJECT_RESULTS = 40
```

其他结构预期：

```text
SOURCE_CANDIDATES = 18
CLAIM_CANDIDATES = 40
LOCATOR_CANDIDATES = 80

BLOCKER_REGISTER_ROWS = 13
```

Dataset independence 预计仍：

```text
COUNT_AS_INDEPENDENT = 38 object records
UNRESOLVED_DO_NOT_COUNT = 2 object records
DO_NOT_COUNT_AS_INDEPENDENT = 0
```

其中 B3-08 虽然 READY，仍属于：

```text
UNRESOLVED_DO_NOT_COUNT
```

### 但这些数字只是 expected

Codex 必须程序复算。

如果得到不同数字：

```text
FAIL_CLOSED / REPORT_DIFFERENCE
```

不得为了吻合预期手改。

------

# 8. 严格禁止

这一轮边界：

```text
NO PDF重新学术核验
NO web
NO OCR
NO Stage2E verdict change

NO处理13 atomic blockers
NO atomic split
NO新增verification object
NO新增claim candidate beyond existing 40

NO formal source_id
NO formal claim_id
NO evidence_record_id

NO canonical materialization
NO formal admission

NO KB
NO reasoning paths
NO model/API/experiment
```

------

# 9. 成功后的停止点

如果机械修正全部通过：

```text
READY = 27
BLOCKED_ATOMICITY = 13
OTHER_BLOCKERS = 0
```

Codex只能停止在：

```text
NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_B_FINAL_RECONCILIATION_ONLY
```

然后我会做一次很短的最终复核，重点只检查：

```text
6 corrected objects
13 blocker set unchanged
27/13 counts
fingerprint propagation
source/locator/reverse-map consistency
formal-ID boundary
```

通过以后才正式：

```text
STAGE2F_B =
CLOSED
```

------

# 10. 再下一步暂时不要做

Stage2F-B关闭以后，我们才决定：

```text
A. 先 admission 27 READY
```

还是：

```text
B. 先授权处理13个 BLOCKED_ATOMICITY
```

我目前仍倾向 **B：先做一次 bounded atomic decomposition assessment**，因为 13/40 占比不低。

但那是 Stage2F-B 关闭后的新决策，**这一轮禁止提前处理**。

------

## 当前任务确认版

```text
TASK =
STAGE2F_B_PRE_ADMISSION_AUDIT_BOUNDED_CORRECTION_ONLY

OBJECTS_CHANGED =
6

READINESS_TRANSITION =
S2E-B3-08:
BLOCKED_VARIABLE_IDENTITY -> READY_FOR_ADMISSION

READY_ENVELOPE_NARROWING =
5 objects

ATOMICITY_BLOCKERS_CHANGED =
0

EXPECTED_FINAL =
27 READY
13 BLOCKED_ATOMICITY
0 OTHER BLOCKERS

OUTPUT_PACKAGE =
6 new versioned files

FORMAL_ADMISSION =
NO

STOP_POINT =
READY_FOR_GPT_INDEPENDENT_STAGE2F_B_FINAL_RECONCILIATION_ONLY
```

如果按这个范围执行，你下一条回复 **“确认”**，我再生成正式 Codex 指令。

> **建议留档：**这份执行方式决策也值得保存，文件名可用
> `stage2f_pre_admission_audit_bounded_correction_execution_decision_v1.md`。