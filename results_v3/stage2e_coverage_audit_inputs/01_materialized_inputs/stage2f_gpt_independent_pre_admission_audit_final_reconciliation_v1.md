已经完成 **Stage2F-B 最终 reconciliation**。这次可以正式收口，不需要再给 Codex 补修。

```text
GPT_INDEPENDENT_STAGE2F_B_FINAL_RECONCILIATION =
PASS

STAGE2F_B_PRE_ADMISSION_READINESS_AUDIT =
CLOSED
```

## 1. 最终计数独立复算通过

我直接读取了 5 个 TSV 和 summary，程序复算得到：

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

27 + 13 = 40
```

与 bounded-correction summary 完全一致。

同时确认：

```text
SOURCE_CANDIDATES = 18
CLAIM_CANDIDATES = 40
LOCATOR_CANDIDATES = 80

REVERSE_MAP_ROWS = 40
BLOCKER_REGISTER_ROWS = 13
```

80 个 locator 恰好是：

```text
40 DIRECT_RESULT
+
40 METHOD_BOUNDARY
```

即每个 verification object 两个 locator。

------

## 2. 我把 v1 和 v2 真正逐字段比较了

这个检查比 Codex 自己写一句“OBJECTS_CORRECTED=6”更有价值。

### Readiness ledger

v1 → v2 的**共同字段**中：

```text
CHANGED_OBJECT_ROWS = 6
```

恰好只有：

```text
S2E-B1-14
S2E-B3-06A
S2E-B3-06B
S2E-B3-07A
S2E-B3-07B
S2E-B3-08
```

其他：

```text
34 / 40 objects
COMMON_FIELD_CHANGES = 0
```

所以没有发生偷偷顺手“优化”其他对象的情况。

v2 新增了少量用于记录本次 correction 的审计字段，例如：

```text
variable_identity_gate
causal_isolation
gpt_academic_review_completed
bounded_correction_adjudication_basis
```

它们是本轮裁决落盘所需的审计元数据，没有改变其余34条的既有 readiness 语义。

------

# 3. 五个 envelope narrowing 全部正确

### S2E-B1-14

现在只保留：

```text
composite feed-type treatment
→ TAN
```

并显式禁止：

```text
NO2-N进入当前claim candidate
```

与早期 coverage 冻结的“B1-14只覆盖TAN”一致。

### S2E-B3-06A / 06B

已经恢复为真正的两个 atomic outcomes：

```text
06A → ammonia removal
06B → nitrite removal
```

而且继续保持：

```text
DESCRIPTIVE_ONLY
NO_TEST_LOCATED
inferential_null_claim_allowed = NO
```

没有再把两个 outcome 粘回同一结论。Stage2E 原始核验本来就要求这两条保持拆分。

### S2E-B3-07A / 07B

现在分别是：

```text
07A → feeding latency
07B → total feeding time
```

并保留：

```text
causal_isolation = NO
sequential 0→15→38 FAU
time/cohort confounding
body-size confounding
shared RAS loop
```

没有再写成“turbidity caused...”。这与冻结的 Stage2E 学术边界一致。

------

# 4. S2E-B3-08 readiness correction 正确

最终已经从：

```text
BLOCKED_VARIABLE_IDENTITY
```

变为：

```text
READY_FOR_ADMISSION
```

但没有假装论文中的 `NO2 / nitrate` 术语冲突消失。

现在实际字段是：

```text
variable_identity_gate =
PASS_WITH_BOUNDED_CONFLICT

source_internal_consistency_status =
BOUNDED_TERMINOLOGY_CONFLICT_NON_FATAL_FOR_CONSTRAINT_ONLY

support_statement_type =
CONSTRAINT_ONLY

inferential_status =
NOT_APPLICABLE

independence_count_eligibility =
UNRESOLVED_DO_NOT_COUNT

GPT_ACADEMIC_REVIEW_COMPLETED =
YES
```

允许结论也只剩：

```text
prediction associations / feature importance
do not establish direct causal identification
```

没有生成“NO2 causes mortality”之类的因果关系。这个处理与 Stage2E 对 B3-08 的原始定位一致：它的价值是 **prediction / feature importance ≠ causality**。

------

# 5. 13 个 atomicity blocker 完整保留

最终 blocker set 精确为：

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

与上一轮我接受的13条**完全相同**。

其结构：

```text
10 =
FROZEN_OBJECT_CONTAINS_MULTIPLE_OUTCOME_RELATIONS
REQUIRING_FUTURE_AUTHORIZED_ATOMIC_SPLIT

3 =
MIXED_SIGNIFICANT_AND_NULL_RELATIONS
REQUIRE_FUTURE_AUTHORIZED_ATOMIC_SPLIT
```

没有进行：

```text
atomic decomposition
readiness transition
new claim candidate creation
```

这也符合 v2.1：一个 verification object 如果含多个 atomic relation，必须先 block，不能未经授权自行拆分。

------

# 6. Fingerprint reconciliation 通过

这一点我额外检查了 v1/v2 文件本身。

### Source candidate

v1 和 v2 **字节级完全一致**：

```text
SHA-256 =
9eb32e52311611227dc2e64175db1c3e754f67b7c19da9f4319ff248ab43318e
```

### Locator candidate

v1 和 v2也是**字节级完全一致**：

```text
SHA-256 =
778d32dcea5adc03459a987370b2da570493e1c05ee787b93d86c90dc1697679
```

所以：

```text
SOURCE_FINGERPRINTS_CHANGED = 0
LOCATOR_FINGERPRINTS_CHANGED = 0
```

不是只靠报告自称。

Claim fingerprints 保持不变也是合理的。此次五条主要修的是原先与结构化 `factor/outcome` 已不一致的 conclusion envelope；B3-08 修的是 readiness 和 bounded-conflict 状态。源、原子 factor/outcome、polarity/support class 等 claim identity 核心没有变化。summary 也明确记录六个 fingerprint 已重新计算而没有变化。

------

# 7. Reverse map 和 blocker register 也干净

v1 → v2 reverse map：

```text
CHANGED_ROWS = 6
```

五条 READY 只增加 correction reconciliation note；

只有：

```text
S2E-B3-08
```

发生：

```text
BLOCKED_VARIABLE_IDENTITY
→ READY_FOR_ADMISSION
```

blocker register 则：

```text
v1 = 14
v2 = 13
```

唯一删除：

```text
S2E-B3-08
```

其余13条 blocker 的共同字段：

```text
CHANGED_CELLS = 0
```

非常干净。

------

# 8. v2.1 support semantics 再次验证通过

我对最终 40-row ledger 重新执行组合检查：

```text
INFERENTIAL_NULL + non-PRIMARY_RESULT = 0
INFERENTIAL_NULL + non-TEST_LOCATED = 0
INFERENTIAL_NULL + null_allowed != YES = 0

DESCRIPTIVE_ONLY + TEST_LOCATED = 0
DESCRIPTIVE_ONLY + null_allowed YES = 0

MODEL_OR_PREDICTION + null_allowed YES = 0
```

所以前面折腾到 v2.1 的架构规则终于确实落到了数据上，而不是只作为几份精致 Markdown 的室内装饰。

------

# 9. 没有越权 materialization

我扫描了6个最终产物，没有发现任何实例化：

```text
SRC-...
CLM-...
EVR-...
```

并确认：

```text
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
ADMITTED_OBJECTS = 0
```

因此 Stage2F-B 到此仍然只是：

> **pre-admission readiness audit**

不是正式 admission。

------

# 10. Stage2F-B 最终权威状态

现在可以正式冻结：

```text
STAGE2F_B_STATUS =
CLOSED

AUTHORITATIVE_AUDIT_PACKAGE =
V2

VERIFIED_OBJECTS_AUDITED = 40

READY_FOR_ADMISSION = 27

BLOCKED_ATOMICITY = 13

OTHER_BLOCKERS = 0

SOURCE_CANDIDATES = 18
CLAIM_CANDIDATES = 40
LOCATOR_CANDIDATES = 80

GPT_ACADEMIC_REVIEW_PENDING = 0

FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

Audit-level 状态保持：

```text
COMPLETED_WITH_BLOCKERS
```

这是正确的，因为13条 atomicity blocker 是合法审计结果，而不是全局失败。

## 最终 v2 package SHA-256

```text
stage2f_pre_admission_readiness_ledger_v2.tsv
50ef82c9296ab34f09e65a4e911c394ec2a5defe450856c387071035f2644b94

stage2f_pre_admission_source_identity_candidates_v2.tsv
9eb32e52311611227dc2e64175db1c3e754f67b7c19da9f4319ff248ab43318e

stage2f_pre_admission_locator_candidates_v2.tsv
778d32dcea5adc03459a987370b2da570493e1c05ee787b93d86c90dc1697679

stage2f_pre_admission_reverse_map_v2.tsv
fcb2c59eb76ea05daebcda373101478fcc878063dced47148a2a948a8e3f8af1

stage2f_pre_admission_blocker_register_v2.tsv
604b8db78e123ced3b40796cdc64ad6449feb33e20fa4bb1b942a04565f309cd

stage2f_pre_admission_readiness_audit_bounded_correction_summary_v1.md
c5c4515d4a34019732c51d3462da6017b5c764feb752599576e64e6be45681e9
```

------

# 下一步

我仍然**不建议现在直接 admission 那27条**。

13/40，也就是 **32.5%** 的 VERIFIED objects 被 atomicity 挡住，这不是几个无关紧要的尾项。下一阶段更合理的是：

```text
STAGE2F_C_BLOCKED_ATOMICITY_BOUNDED_DECOMPOSITION_ASSESSMENT_ONLY
```

目标只有一个：

> 判断这13个对象中，哪些可以依据**已有冻结学术结果 + 已定位PDF证据**安全拆成若干 `SOURCE_SCOPED_ATOMIC_CLAIM` candidates，哪些仍需保持 blocked。

不是现在直接拆，也不是重新做 Stage2E。

我建议 Stage2F-C 先产生：

```text
13-object decomposition assessment
→ proposed atomic child relations
→ locator inheritance
→ support-semantics split
→ parent-to-child provenance
→ ALLOW_DECOMPOSITION / KEEP_BLOCKED
```

特别要把：

```text
10 multi-outcome objects
```

和：

```text
3 mixed significant + NULL objects
```

分开处理，因为后者对 inferential NULL 的要求明显更严格。

当前新的唯一 readiness：

```text
NEXT_STAGE =
STAGE2F_C_BLOCKED_ATOMICITY_BOUNDED_DECOMPOSITION_ASSESSMENT_ONLY

FORMAL_ADMISSION_AUTHORIZED =
NO
```

按照既定治理规则，这里先停在**阶段范围决策**，暂不生成 Codex 正式指令。

> **建议留档：**这一条是 Stage2F-B 最终关闭结论，建议保存为
> `stage2f_gpt_independent_pre_admission_audit_final_reconciliation_v1.md`。
> 后续应以 `27 READY + 13 BLOCKED_ATOMICITY + 0 other blockers` 作为唯一权威基线。