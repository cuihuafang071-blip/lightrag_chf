我已对 **8个 Stage2F-D 文件**逐表复算。结论不是完全通过，而是：

```text
STAGE2F_D_GPT_INDEPENDENT_REVIEW =
PASS_WITH_MANDATORY_BOUNDED_CORRECTION

CURRENT_V1_PACKAGE_AUTHORITATIVE =
NO

FORMAL_ADMISSION_AUTHORIZED =
NO
```

主体物化成功，但出现了一个真实的跨表独立性标识错误，以及一组汇总口径混淆。文件越多，数字越喜欢各自建立独立王国。

# 一、已经通过的部分

以下结构全部正确：

```text
PARENTS_SUPERSEDED = 13
CHILDREN_MATERIALIZED = 77
CARRIED_FORWARD_CANDIDATES = 27
ACTIVE_SUCCESSOR_CANDIDATES = 104

SUCCESSOR_CANDIDATE_ROWS = 104
READINESS_ROWS = 104
REVERSE_MAP_ROWS = 104
LOCATOR_ASSOCIATIONS = 208
BLOCKER_ROWS = 0
```

独立检查还确认：

- 13个 parent 均标记为 `SUPERSEDED_BY_AUTHORIZED_ATOMIC_DECOMPOSITION`；
- 77个 child 与 parent materialization map 一一对应；
- 104个 successor key 唯一；
- 104个 pre-admission fingerprints 唯一；
- candidate、readiness、reverse map 的104个 key 集合完全一致；
- 每个候选恰好有2个 locator：
  - 1个 `DIRECT_RESULT`
  - 1个 `METHOD_BOUNDARY`
- 208个 locator 全部为 `LOCATED`；
- 104条均未分配正式ID、未执行 formal admission；
- 没有出现 `SRC-*`、`CLM-*`、`EVR-*`；
- 104条 readiness 当前均记录为 `READY_FOR_ADMISSION`；
- 13个旧 parent 没有重新混入 active pool。

Codex summary 对物化数量和“未进入 formal admission、KB、模型与实验”的声明是准确的。

# 二、强制修正一：Davidson 数据集被拆成了两个 independence cluster

这是核心问题。

在104条 active successor candidates 中，同一个：

```text
dataset_family_id =
DAVIDSON_2017_NITRATE
```

被写成了两个不同 cluster。

原27条 carried-forward 中的 `S2E-B2-12` 使用：

```text
independence_cluster =
DAVIDSON_2017_NITRATE
```

而8条新物化的 Davidson children 使用：

```text
independence_cluster =
INDEPENDENCE_CLUSTER_DAVIDSON_2017_NITRATE
```

涉及：

```text
S2E-B1-15 children = 5
S2E-B2-13 children = 3
合计 = 8
```

这导致同一个 Davidson 2017 实验在 active successor pool 中被算成两个 independence clusters。

## 当前错误结果

```text
ACTIVE_DATASET_FAMILIES = 18
ACTIVE_INDEPENDENCE_CLUSTERS = 19
```

其中 Davidson 一个 family 对应两个 clusters。

这违反了已经冻结的原则：

```text
同一数据集/同一实验产生多个claims
不等于产生多份独立证据
```

Stage2F-C v2 明确要求 child rows 与独立证据计数分开，并为同一数据集共享 cluster。

## 必须怎么修正

为了保护原27条 carried-forward records 和原 fingerprints 不变，建议：

```text
保留 carried-forward 的 canonical cluster：

DAVIDSON_2017_NITRATE
```

将8条新 child 的：

```text
INDEPENDENCE_CLUSTER_DAVIDSON_2017_NITRATE
```

统一改为：

```text
DAVIDSON_2017_NITRATE
```

由于 independence cluster 参与 child fingerprint，必须重新计算这8条 child fingerprints，并同步更新所有引用。

修正后应为：

```text
ACTIVE_DATASET_FAMILIES = 18
ACTIVE_INDEPENDENCE_CLUSTERS = 18
ACTIVE_COUNT_ELIGIBLE_CLUSTERS = 16
ACTIVE_UNRESOLVED_DO_NOT_COUNT_CLUSTERS = 2
```

两个不计数 cluster 应是：

```text
SEA8_SENEGALESE_SOLE_OPERATIONAL_DATA_FAMILY
LI_2019_SHARED_LOOP_FLOW
```

# 三、强制修正二：summary把 child-only 数字写成了全池数字

当前 summary 报告：

```text
INFERENTIAL_NULL_CANDIDATES = 56
DATASET_FAMILY_IDS = 8
INDEPENDENCE_CLUSTERS = 8
COUNT_ELIGIBLE_CLUSTERS = 7
```

这些数字对 **77条 decomposed children** 是正确的。Stage2F-C v2 本来就是：

```text
77 children
56 inferential-null
8 dataset families
8 clusters
7 count-eligible clusters
```



但 Stage2F-D 的 active successor pool 是：

```text
27 carried-forward
+
77 children
=
104
```

所以不能把 child-only 指标直接写成 successor-pool 总指标。

我对104条 candidate ledger 独立复算得到：

## Decomposed-child scope

```text
DECOMPOSED_CHILD_CANDIDATES = 77
DECOMPOSED_CHILD_INFERENTIAL_NULL = 56
DECOMPOSED_CHILD_DATASET_FAMILIES = 8
DECOMPOSED_CHILD_INDEPENDENCE_CLUSTERS = 8
DECOMPOSED_CHILD_COUNT_ELIGIBLE_CLUSTERS = 7
```

## Carried-forward scope

```text
CARRIED_FORWARD_CANDIDATES = 27
CARRIED_FORWARD_INFERENTIAL_NULL = 7
CARRIED_FORWARD_DATASET_FAMILIES = 11
CARRIED_FORWARD_INDEPENDENCE_CLUSTERS = 11
CARRIED_FORWARD_COUNT_ELIGIBLE_CLUSTERS = 10
```

## Active successor global scope

在修复 Davidson cluster 后：

```text
ACTIVE_SUCCESSOR_CANDIDATES = 104
ACTIVE_SUCCESSOR_INFERENTIAL_NULL = 63

ACTIVE_SUCCESSOR_DATASET_FAMILIES = 18
ACTIVE_SUCCESSOR_INDEPENDENCE_CLUSTERS = 18
ACTIVE_SUCCESSOR_COUNT_ELIGIBLE_CLUSTERS = 16
ACTIVE_SUCCESSOR_UNRESOLVED_CLUSTERS = 2
```

注意不能简单算成：

```text
8 + 11 = 19
```

因为 Davidson 同时存在于 carried-forward 和 decomposed-child 两组中，只能计一次。

# 四、NULL语义本身没有问题

虽然 summary 少报了7条 carried-forward NULL，但 candidate ledger 中实际63条 NULL 均满足：

```text
support_statement_type = PRIMARY_RESULT
inferential_status = TEST_LOCATED
inferential_null_claim_allowed = YES
```

所以这里是**汇总口径错误**，不是新增的学术语义错误。

正确区分是：

```text
56 = 新物化children中的NULL
63 = 104条active successor中的NULL总数
```

# 五、104条 READY 当前怎么处理

目前不需要把104条全部打回 blocker。

更准确的结论是：

```text
104 candidate-level readiness judgments
可以暂时保留

但Stage2F-D package-level independence reconciliation
尚未通过
```

也就是：

- claim级原子性、locator、NULL、边界和provenance基本通过；
- package级 dataset-family / independence-cluster 汇总存在错误；
- 修正并重新静态核验后，104条仍可能全部为 `READY_FOR_ADMISSION`；
- 当前不能直接进入 formal admission。

`S2E-B3-08` 保留的两个：

```text
PASS_WITH_BOUNDED_CONFLICT
```

属于此前冻结的 NO2/nitrate术语冲突，不是本轮新 blocker。

# 六、下一任务范围

下一轮只能做：

```text
STAGE2F_D_SUCCESSOR_INDEPENDENCE_RECONCILIATION
_AND_REPORTING_BOUNDED_CORRECTION_ONLY
```

任务内容：

1. 不覆盖v1，生成完整v2八文件包；
2. 将8条 Davidson children 的 cluster 统一为 `DAVIDSON_2017_NITRATE`；
3. 重算这8条 child fingerprints；
4. 同步更新：
   - parent-child materialization map；
   - successor candidate ledger；
   - readiness ledger；
   - locator association map；
   - reverse map；
5. parent supersession ledger保持语义不变；
6. blocker register继续表头-only；
7. summary明确区分：
   - decomposed-child scope；
   - carried-forward scope；
   - active-successor global scope；
8. 重跑104条静态一致性检查；
9. 不执行 formal admission、KB或实验。

预期修正目标：

```text
PARENTS_SUPERSEDED = 13
CHILDREN_MATERIALIZED = 77
ACTIVE_SUCCESSOR_CANDIDATES = 104
READY_FOR_ADMISSION = 104
BLOCKED_CANDIDATES = 0

DECOMPOSED_CHILD_INFERENTIAL_NULL = 56
ACTIVE_SUCCESSOR_INFERENTIAL_NULL = 63

ACTIVE_SUCCESSOR_DATASET_FAMILIES = 18
ACTIVE_SUCCESSOR_INDEPENDENCE_CLUSTERS = 18
ACTIVE_SUCCESSOR_COUNT_ELIGIBLE_CLUSTERS = 16

DAVIDSON_DATASET_FAMILY_TO_CLUSTER_CARDINALITY = 1
```

# 当前正式结论

```text
STAGE2F_D_V1 =
STRUCTURALLY_SUBSTANTIAL_PASS
WITH_MANDATORY_PACKAGE_LEVEL_CORRECTION

ACTUAL_ATOMIC_DECOMPOSITION =
YES

SUCCESSOR_READINESS_REAUDIT =
COMPLETED_BUT_PACKAGE_RECONCILIATION_REQUIRED

STAGE2F_D =
NOT_YET_CLOSED

FORMAL_ADMISSION =
NOT_AUTHORIZED
```

## 建议留档

**文件名：**

```text
stage2f_gpt_independent_materialization_and_successor_reaudit_review_v1.md
```

**文件夹：**

```text
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/
```

**完整路径：**

```text
/Users/cuihuafang/projects/LightRAG/results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/stage2f_gpt_independent_materialization_and_successor_reaudit_review_v1.md
```

确认采用这两项修正后，回复：

```text
确认修正Stage2F-D
```