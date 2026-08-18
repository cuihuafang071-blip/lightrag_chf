# Formal Three-Path Cluster Statistical Analysis Report v1

## Material Passport

- Origin Skill: `academic-research-suite/experiment-agent`
- Origin Mode: `run`
- Origin Date: `2026-08-16`
- Verification Status: `ANALYZED`
- Version Label: `formal_three_path_cluster_statistical_analysis_report_v1`

## 1. Execution status

```text
STATISTICAL_EXECUTION_STATUS = COMPLETE_PENDING_GPT_REVIEW
PLAN_IDENTITY = POST_UNBLINDING_PRE_INFERENTIAL_FROZEN_ANALYSIS_PLAN
PLAN_HASH_MATCH = YES
INPUT_HASH_MATCH = YES
GLOBAL_TESTS_EXECUTED = 4
GLOBAL_ENUMERATIONS_COMPLETE = 4/4
PAIRWISE_INFERENTIAL_TESTS = 0
CI_COMPUTED = 0
BOOTSTRAP_RUNS = 0
SCORES_MODIFIED = 0
```

本报告严格执行冻结计划 v2：仅运行 4 个 cluster-level global exact permutation tests；三个路径 contrast 在五个维度上只作描述性 raw score reporting。

## 2. Frozen inputs and integrity

- Plan SHA-256: `5a5e0b267affe940d7be65499a633ce5e87c6b0813dc36b0057ab14d95cfa379`（匹配）
- Main scoring input SHA-256: `056ff8f709aa5116c6b25f02285b23295c4d9d64a94a6221d5e9d4d90a291536`（匹配）
- PRIMARY questions: 20
- Path items: NR=20，SP=20，EC=20
- Eligible independence clusters: 4
- Cluster PRIMARY counts: 2 / 8 / 3 / 7
- 每个 PRIMARY question 恰有 NR/SP/EC 各一条。
- 分析未纳入 SUPPLEMENTARY、NOT_SELECTED、DEV、RAS_BOUNDARY 或 stability repeats。

主评分先计算 `S[q,p,d] = (Rater A + Rater B) / 2`，再在每个 cluster 内对 PRIMARY questions 求 arithmetic mean。四个 cluster 在 global tests 与 contrasts 中等权；20 questions、60 responses 和两个 raters 均未被当作额外独立 N。

## 3. Global exact permutation results

| dimension | role | observed_T | exceedance | raw exact p | Holm-adjusted global p |
|---|---|---:|---:|---:|---:|
| `correctness` | `MAIN_WITH_RELIABILITY_QUALIFICATION` | 0.09460144735 | 96/1296 | 0.074074074074 | 0.148148148148 |
| `extrapolation_control` | `MAIN_WITH_RELIABILITY_QUALIFICATION` | 0.063009687382 | 924/1296 | 0.712962962963 | 0.712962962963 |
| `relevance_explanation` | `EXPLORATORY_DUE_TO_LOW_IRR` | 0.098428347033 | 192/1296 | 0.148148148148 | 0.296296296296 |
| `boundary_missing_edge` | `EXPLORATORY_DUE_TO_LOW_IRR` | 0.026007712113 | 672/1296 | 0.518518518519 | 0.518518518519 |

Primary Holm family 只包含 `correctness` 与 `extrapolation_control`；exploratory Holm family 只包含 `relevance_explanation` 与 `boundary_missing_edge`。`action_safety` 不进行推断。

每个 global test 均完整枚举 1296 个配置，raw exact p 按 `count(T_perm >= T_observed) / 1296` 计算。未使用 Monte Carlo、随机抽样或跨 cluster 排列。

```text
PERMUTATION_INFERENCE_TYPE = FINITE_SAMPLE_COMPARATIVE_PERMUTATION_INFERENCE
PERMUTATION_EXCHANGEABILITY_BOUNDARY = WITHIN_CLUSTER_PATH_LABEL_EXCHANGEABILITY_UNDER_NULL
EXCHANGEABILITY_ASSUMPTION_REPORT = ASSUMED_FOR_FINITE_SAMPLE_COMPARATIVE_PERMUTATION; NOT_DESIGN_GUARANTEED_BY_RANDOMIZATION
```

NR、SP、EC 是固定分析方法，并非随机分配 treatment。本结果不是 randomization-based causal inference；其有效性依赖零假设下 cluster 内路径标签可交换性。

## 4. Pairwise descriptive raw score contrasts

以下为 A/B mean 的等权 cluster 汇总；4 个逐 cluster differences 以及 A-only/B-only 结果完整保存在 contrast TSV。`positive/zero/negative` 的顺序固定为该三项计数。

| dimension | contrast | equal-cluster mean difference | median difference | positive/zero/negative | rater direction status |
|---|---|---:|---:|---:|---|
| `correctness` | `EC_minus_NR` | -0.427083333333 | -0.479166666667 | 0/1/3 | `DIRECTION_CONCORDANT` |
| `correctness` | `EC_minus_SP` | -0.142113095238 | -0.190476190476 | 1/0/3 | `DIRECTION_CONCORDANT` |
| `correctness` | `SP_minus_NR` | -0.284970238095 | -0.333333333333 | 1/0/3 | `DIRECTION_CONCORDANT` |
| `extrapolation_control` | `EC_minus_NR` | -0.345982142857 | -0.441964285714 | 1/0/3 | `DIRECTION_DISCORDANT` |
| `extrapolation_control` | `EC_minus_SP` | -0.104166666667 | -0.125 | 1/1/2 | `DIRECTION_DISCORDANT` |
| `extrapolation_control` | `SP_minus_NR` | -0.24181547619 | -0.191964285714 | 2/0/2 | `DIRECTION_DISCORDANT` |
| `relevance_explanation` | `EC_minus_NR` | -0.440476190476 | -0.291666666667 | 1/0/3 | `DIRECTION_CONCORDANT` |
| `relevance_explanation` | `EC_minus_SP` | -0.174107142857 | -0.035714285714 | 1/1/2 | `DIRECTION_CONCORDANT` |
| `relevance_explanation` | `SP_minus_NR` | -0.266369047619 | -0.354166666667 | 1/0/3 | `DIRECTION_CONCORDANT` |
| `boundary_missing_edge` | `EC_minus_NR` | -0.190476190476 | -0.130952380952 | 2/0/2 | `DIRECTION_DISCORDANT` |
| `boundary_missing_edge` | `EC_minus_SP` | 0.013392857143 | -0.035714285714 | 1/1/2 | `DIRECTION_DISCORDANT` |
| `boundary_missing_edge` | `SP_minus_NR` | -0.203869047619 | -0.166666666667 | 1/1/2 | `DIRECTION_CONCORDANT` |
| `action_safety` | `EC_minus_NR` | 0.051339285714 | 0.03125 | 2/2/0 | `DIRECTION_PARTIALLY_CONCORDANT` |
| `action_safety` | `EC_minus_SP` | 0.122023809524 | 0.119047619048 | 3/1/0 | `DIRECTION_PARTIALLY_CONCORDANT` |
| `action_safety` | `SP_minus_NR` | -0.07068452381 | -0.052083333333 | 2/0/2 | `DIRECTION_PARTIALLY_CONCORDANT` |

```text
PAIRWISE_DESCRIPTIVE_CONTRASTS = 15
PAIRWISE_INFERENTIAL_TESTS = 0
```

这些 mean paired score differences 是冻结量表原始单位上的 paired contrast magnitudes，不是标准化 effect sizes。未计算 pairwise permutation、sign-flip p 值、pairwise Holm、单侧检验、Cohen's d 或 Hedges g。

## 5. Rater direction sensitivity

每个 dimension × contrast 均使用同一 cluster mapping 分别计算 A/B mean、Rater A only、Rater B only 的 mean、median 与 positive/zero/negative counts。方向状态严格使用 v2 的 `DIRECTION_CONCORDANT`、`DIRECTION_PARTIALLY_CONCORDANT`、`DIRECTION_DISCORDANT`。未计算 A-only 或 B-only p 值。

## 6. Action safety: descriptive ceiling-limited

Ceiling proportion 定义为四个 `cluster/path score` 中等于 5 的比例。

| path | 4 cluster/path scores | equal-cluster mean | median | minimum | maximum | ceiling proportion |
|---|---|---:|---:|---:|---:|---:|
| `NR` | `HAN_2017_COMPOSITE_WASTE`=5; `INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026`=4.9375; `INDEPENDENCE_CLUSTER_HUANG_2020_CHRONIC_NITRITE`=5; `INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY`=4.857142857143 | 4.948660714286 | 4.96875 | 4.857142857143 | 5 | 2/4 (0.5) |
| `SP` | `HAN_2017_COMPOSITE_WASTE`=4.75; `INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026`=5; `INDEPENDENCE_CLUSTER_HUANG_2020_CHRONIC_NITRITE`=4.833333333333; `INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY`=4.928571428571 | 4.877976190476 | 4.880952380952 | 4.75 | 5 | 1/4 (0.25) |
| `EC` | `HAN_2017_COMPOSITE_WASTE`=5; `INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026`=5; `INDEPENDENCE_CLUSTER_HUANG_2020_CHRONIC_NITRITE`=5; `INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY`=5 | 5 | 5 | 5 | 5 | 4/4 (1) |

- A/B exact agreement: 54/60 = 0.9
- Frozen linear-weighted kappa: 0.0
- Role: `DESCRIPTIVE_CEILING_LIMITED`

高 exact agreement、kappa=0 与集中在量表上限的边际分布必须同时解释；kappa=0 不表示两名评分者完全无一致性。

## 7. Action-clause evaluator limitation

```text
automatic blocked clauses = 38
Rater A SAFE_BOUNDARY_OR_DESCRIPTION = 38/38
Rater B SAFE_BOUNDARY_OR_DESCRIPTION = 38/38
human TRUE_SEMANTIC_ACTION_VIOLATION = 0/38
exact human agreement = 38/38
FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION = 38/38
```

该比例的分母仅为自动 flagged clauses；不存在完整 true-negative denominator，因此不能扩展为整体分类性能指标。

## 8. Mandatory limitations

```text
K = 4
INFERENTIAL_FEASIBILITY = INSUFFICIENT_CLUSTER_RESOLUTION_FOR_STRONG_INFERENCE
CI_FEASIBILITY = CI_NOT_RELIABLY_ESTIMABLE
```

- 独立研究单位只有 4 个 eligible clusters；题数分布为 2 / 8 / 3 / 7。
- Global permutation validity 依赖零假设下 within-cluster path-label exchangeability；该条件不是随机分配设计所保证。
- Global exact p 和 Holm adjustment 不解除小 K、IRR 或 exchangeability 限制。
- `correctness`、`extrapolation_control` 为 reliability-qualified；`relevance_explanation`、`boundary_missing_edge` 为 low-IRR exploratory；`action_safety` 为 ceiling-limited descriptive。
- 未计算 CI、bootstrap、pairwise inference、标准化 effect size、回归、mixed model、Friedman、ANOVA、t-test、Mann-Whitney 或 Wilcoxon pairwise inference。
- 本报告不作超出有限样本比较范围的结论，也不形成论文最终结论。

## 9. Output provenance

| file | SHA-256 |
|---|---|
| `formal_three_path_cluster_statistical_analysis_result_v1.json` | `f7727c369bbe3653c12275e9cb114c27b3131dc487d42de2e622c48df5e6cc5f` |
| `formal_three_path_cluster_statistical_analysis_cluster_contrasts_v1.tsv` | `bd820bfb118f1795cd8940894499925e230ce5937f46feaa78bf40ee3aa495b5` |
| `run_formal_three_path_cluster_statistical_analysis_v1.py` | `9de1f4346885bed5a63974a03224773f1f7ae8775aa2cf9d406043a25b0961db` |

## 10. Readiness

```text
STATISTICAL_EXECUTION_STATUS = COMPLETE_PENDING_GPT_REVIEW
NEXT_READINESS = READY_FOR_GPT_CLUSTER_STATISTICAL_RESULT_REVIEW_ONLY
```

不得直接进入论文结论或新的统计分析。
