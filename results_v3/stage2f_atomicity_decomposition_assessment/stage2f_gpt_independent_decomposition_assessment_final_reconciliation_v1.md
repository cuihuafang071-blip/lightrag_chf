已完成对 **Stage2F-C v2 修正版五文件包**的独立复核。

# 最终审查结论

```text
STAGE2F_C_GPT_FINAL_RECONCILIATION = PASS

STAGE2F_C_ASSESSMENT = CLOSED
CURRENT_PACKAGE = AUTHORITATIVE_ASSESSMENT_V2
```

Codex 的汇报数字全部成立。此次没有靠复制行数凑出 77 条，科研表格终于表现得像表格，而不是许愿池。

## 独立复算结果

```text
PARENTS_ASSESSED = 13
ALLOW_DECOMPOSITION = 13
KEEP_BLOCKED = 0

PROPOSED_CHILD_CANDIDATES = 77
PROPOSED_INFERENTIAL_NULL_CHILDREN = 56
NULL_CHILDREN_WITH_TEST_LOCATED = 56

PROVENANCE_ROWS = 77
BLOCKER_ROWS = 0

DATASET_FAMILY_IDS = 8
INDEPENDENCE_CLUSTERS = 8
```

进一步检查通过：

- 13个 parent 唯一且与冻结集合完全一致；
- 77个 temporary child IDs 全部唯一；
- 77个 child fingerprints 全部唯一；
- 77个 fingerprints 均能按照 summary 声明的字段顺序重新计算；
- 77条 child 与77条 provenance 一一对应；
- parent、source、working reference、dataset family、cluster 和 locator 映射无错位；
- 56个 NULL child 全部为：
  - `PRIMARY_RESULT`
  - `TEST_LOCATED`
  - `inferential_null_claim_allowed = YES`；
- blocker register 保留表头、0条数据行；
- 没有出现 `SRC-*`、`CLM-*`、`EVR-*` 正式标识。

修正版也明确保持：77条 child rows 只对应8个数据集家族和8个独立性 cluster，不能被误算为77份独立证据；其中只有7个 cluster 当前可计为独立，Li 2019 shared-loop 继续保持 `UNRESOLVED_DO_NOT_COUNT`。

# 三项强制修正均已正确落实

## 1. B3-02 / B3-03

结果正确：

```text
新增恢复期 NULL children = 9
```

9个原 directional children 只保留：

- 暴露期方向性结果；
- 非推断性的恢复趋势。

“恢复后与对照无显著差异”已被拆成独立 NULL child，没有再藏在 directional relation 里面。

## 2. B2-13

已由：

```text
KEEP_BLOCKED
```

修正为：

```text
ALLOW_DECOMPOSITION
academic_adjudication_authority = GPT_DELEGATED_BY_USER
```

只增加了批准的3条：

1. selected tissue histopathology；
2. fin-quality scores；
3. Month-2 saprolegniasis prevalence。

并完整禁止：

```text
chloride NULL
HCO3/bicarbonate NULL
all blood chemistry NULL
cataract inference
all health indicators unchanged
universal nitrate safety
```

没有顺手制造第四条“整体健康无差异”。这一点通过。

## 3. 独立证据计数保护

所有 child 和 provenance 均补充：

```text
dataset_family_id
independence_cluster
independence_counting_unit
independence_count_eligibility
```

共享数据集映射正确：

```text
B1-07A + B1-07B
→ AUBURN_PAM_HYPOXIA_2026

B1-15 + B2-13
→ DAVIDSON_2017_NITRATE

B2-03 + B2-04 + B3-04
→ SANANDRES_2025_DIURNAL_DO

B3-02 + B3-03
→ LIN_2024_AMMONIA_RECOVERY
```

因此：

```text
CHILD_CLAIM_ROW_COUNT = 77
INDEPENDENT_EVIDENCE_CLUSTER_COUNT = 8
COUNT_ELIGIBLE_CLUSTER_COUNT = 7
```

# v1 到 v2 的改动边界也通过

我对 v1 和 v2 做了逐行比较：

```text
v1 children retained = 65
new children = 12
removed children = 0
```

新增12条正好是：

```text
B3-02/B3-03 recovery NULL = 9
B2-13 restricted NULL = 3
```

原65条共有记录中，除新增计数保护字段和重新计算 fingerprint 外，只有批准的9个 directional children 修改了 `allowed_conclusion`，没有发现其他未经授权的语义漂移。

# 当前项目权威状态

```text
Stage2E = CLOSED

Stage2F-A = CLOSED_AND_FROZEN

Stage2F-B = CLOSED
baseline:
27 READY_FOR_ADMISSION
13 BLOCKED_ATOMICITY

Stage2F-C = CLOSED_AS_APPROVED_ASSESSMENT
13/13 decomposition feasible
77 proposed atomic children
56 inferential-null children
```

但必须继续区分：

```text
ASSESSMENT APPROVED = YES
ACTUAL DECOMPOSITION PERFORMED = NO
READINESS TRANSITIONS = 0
FORMAL IDS ASSIGNED = NO
FORMAL ADMISSION = NO
```

也就是说，**我们已经确认77条应该怎么拆，但尚未把它们真正物化为新的 pre-admission claim candidates。**

# 下一阶段建议

建议下一阶段定义为：

```text
STAGE2F_D_AUTHORIZED_ATOMIC_DECOMPOSITION_MATERIALIZATION
_AND_PRE_ADMISSION_REAUDIT_ONLY
```

采用最大安全合并方式完成：

1. 将批准的77条 proposed children 实际物化为 pre-admission claim candidates；
2. 13个 parent 不删除，标记为被授权原子拆分所替代；
3. 保留完整 parent → child provenance；
4. 与原有27个 READY candidates 合并；
5. 对新的总候选集合执行 pre-admission readiness re-audit；
6. 不生成正式 `SRC/CLM/EVR` ID；
7. 不执行 formal admission、KB、模型或实验。

预期 successor population：

```text
原27个 READY candidates
+
77个 decomposed child candidates
=
104个 pre-admission claim candidates
```

这里只能预先冻结总数 `104`，不能提前宣布全部104条 READY。readiness 必须由下一轮审计结果决定，毕竟提前宣布结果这种事比较适合新闻发布会，不适合研究审计。

------

## 建议留档

**文件名：**

```text
stage2f_gpt_independent_decomposition_assessment_final_reconciliation_v1.md
```

**文件夹：**

```text
results_v3/stage2f_atomicity_decomposition_assessment/
```

**完整路径：**

```text
/Users/cuihuafang/projects/LightRAG/results_v3/stage2f_atomicity_decomposition_assessment/stage2f_gpt_independent_decomposition_assessment_final_reconciliation_v1.md
```

这个文件属于 Stage2F-C 最终审查，**不要放到 `stage2f_file_governance`**。

下一步先确认采用“实际原子化物化 + readiness re-audit 最大安全合并版”。确认后回复：

```text
确认进入Stage2F-D
```