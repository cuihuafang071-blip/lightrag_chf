Stage2F-D v2 已完成最终独立复核。

# 最终结论

```text
STAGE2F_D_GPT_FINAL_RECONCILIATION = PASS

STAGE2F_D = CLOSED
AUTHORITATIVE_PACKAGE = STAGE2F_D_V2

FORMAL_ADMISSION_AUTHORIZED = NOT_YET
```

这次修正已经把 Davidson 2017 同一数据集被拆成两个 independence cluster 的问题处理干净，汇总口径也已区分为 decomposed-child、carried-forward 和 active-successor 三个范围。

## 独立复算通过

```text
PARENTS_SUPERSEDED = 13
CHILDREN_MATERIALIZED = 77

CARRIED_FORWARD_CANDIDATES = 27
ACTIVE_SUCCESSOR_CANDIDATES = 104

READY_FOR_ADMISSION = 104
BLOCKED_CANDIDATES = 0
```

跨表结构核对：

```text
parent supersession rows = 13
parent-child materialization rows = 77
successor candidate rows = 104
readiness rows = 104
reverse-map rows = 104
locator associations = 208
blocker rows = 0
```

并且：

- 104个 successor keys 唯一；
- 104个 pre-admission fingerprints 唯一；
- candidate、readiness、reverse-map 的 key 集合完全一致；
- 每个候选恰好有1个 `DIRECT_RESULT` locator和1个 `METHOD_BOUNDARY` locator；
- 208个 locator 全部为 `LOCATED`；
- 77个 materialized-child fingerprints 均能按冻结算法重新计算；
- 没有正式 `SRC-*`、`CLM-*`、`EVR-*`；
- 没有执行 formal admission、KB、模型或实验。

# Davidson 修正通过

当前：

```text
dataset_family_id =
DAVIDSON_2017_NITRATE

independence_cluster =
DAVIDSON_2017_NITRATE
```

对应：

```text
1 dataset family
→ 1 independence cluster
```

涉及的8条 children：

```text
S2E-B1-15 = 5
S2E-B2-13 = 3
```

均已重新计算 fingerprint，并同步更新所有关联表。

我对 v1 和 v2 的差异复核结果是：

```text
parent supersession ledger：
0行变化

materialization map：
仅8条Davidson children变化
字段仅cluster + fingerprint

candidate ledger：
仅8条Davidson children变化
字段仅cluster + fingerprint

readiness ledger：
仅8条Davidson children变化
字段仅cluster + fingerprint

locator map：
仅16条关联行更新fingerprint引用

reverse map：
仅8条Davidson children变化

blocker register：
保持0条数据行
```

没有发现趁修 cluster 顺手改 claim 语义的行为。工具这次总算只修了被授权修的地方，没有突然决定重构宇宙。

# 三层统计口径通过

## Decomposed-child scope

```text
DECOMPOSED_CHILD_CANDIDATES = 77
DECOMPOSED_CHILD_INFERENTIAL_NULL = 56
DATASET_FAMILIES = 8
INDEPENDENCE_CLUSTERS = 8
COUNT_ELIGIBLE_CLUSTERS = 7
```

## Carried-forward scope

```text
CARRIED_FORWARD_CANDIDATES = 27
CARRIED_FORWARD_INFERENTIAL_NULL = 7
DATASET_FAMILIES = 11
INDEPENDENCE_CLUSTERS = 11
COUNT_ELIGIBLE_CLUSTERS = 10
```

## Active-successor global scope

```text
ACTIVE_SUCCESSOR_CANDIDATES = 104
ACTIVE_SUCCESSOR_INFERENTIAL_NULL = 63

ACTIVE_SUCCESSOR_DATASET_FAMILIES = 18
ACTIVE_SUCCESSOR_INDEPENDENCE_CLUSTERS = 18
ACTIVE_SUCCESSOR_COUNT_ELIGIBLE_CLUSTERS = 16
ACTIVE_SUCCESSOR_UNRESOLVED_DO_NOT_COUNT_CLUSTERS = 2
```

继续不计为独立证据的两个 cluster 是：

```text
LI_2019_SHARED_LOOP_FLOW
SEA8_SENEGALESE_SOLE_OPERATIONAL_DATA_FAMILY
```

上述结果与修正总结一致。

# 当前项目权威状态

```text
Stage2E
= CLOSED

Stage2F-A
= CLOSED_AND_FROZEN
architecture v2.1

Stage2F-B
= CLOSED
27 READY + 13 BLOCKED_ATOMICITY

Stage2F-C
= CLOSED
13 parents → 77 approved atomic children

Stage2F-D
= CLOSED
13 parents superseded
77 children materially created
104 active successor candidates
104 READY_FOR_ADMISSION
0 blocked
```

但现在仍然是：

```text
FORMAL_SOURCE_RECORDS = 0
FORMAL_CLAIM_RECORDS = 0
FORMAL_EVIDENCE_SUPPORT_RECORDS = 0

FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
KB_MATERIALIZED = NO
EXPERIMENT = NO
```

换句话说，104条已经站在正式准入门口，名单、证件和证据都检查完了，但还没有真正盖章入场。

# 下一阶段

下一阶段不应直接让 Codex随手给104条编号并宣布“正式准入完成”。

先进入：

```text
STAGE2F_E_FORMAL_EVIDENCE_ADMISSION
_EXECUTION_METHOD_AND_TRANSACTION_SCOPE_DECISION_ONLY
```

这一阶段需要先确定：

1. 18个 canonical source records 如何生成；
2. 104个 canonical claim records 如何逐条事务化 admission；
3. 每个 claim 对应的 result/method evidence-support records 如何物化；
4. 正式 `SRC-* / CLM-* / EVR-*` ID生成规则；
5. admission失败时是单claim回滚还是整批 fail-closed；
6. 104条是否一次任务内完成、但保持逐claim原子事务；
7. formal admission完成后怎样独立审查；
8. 是否暂时只准入，不立即建KB。

本轮先决定方法，不生成 Codex执行指令。正式 admission 是第一次把候选层转成权威研究层，最好别用“批量处理一下”这种充满事故气息的表达糊弄过去。

## 建议留档

**文件名：**

```text
stage2f_gpt_independent_materialization_and_successor_reaudit_final_reconciliation_v1.md
```

**文件夹：**

```text
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/
```

**完整路径：**

```text
/Users/cuihuafang/projects/LightRAG/results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/stage2f_gpt_independent_materialization_and_successor_reaudit_final_reconciliation_v1.md
```

这份文件属于 Stage2F-D 最终关闭记录，不要放进 `stage2f_file_governance`。