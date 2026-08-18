# Formal Three-Path Human Reliability-Aware Cluster Statistical Analysis Plan v2

## Material Passport

- Origin Skill: `academic-research-suite/experiment-agent`
- Origin Mode: `plan`
- Origin Date: `2026-08-16`
- Verification Status: `V1_SHA256_VERIFIED; FROZEN_INPUTS_CARRIED_FORWARD; ANALYSIS_NOT_EXECUTED`
- Version Label: `formal_three_path_human_reliability_aware_cluster_statistical_analysis_plan_v2`
- Current Stage: `HUMAN_RELIABILITY_AWARE_CLUSTER_STATISTICAL_ANALYSIS_PLAN_BOUNDED_CORRECTION`
- Plan Identity: `POST_UNBLINDING_PRE_INFERENTIAL_FROZEN_ANALYSIS_PLAN`

## 1. Purpose, plan identity, and stage boundary

本文件为 NR / SP / EC 三路径人工评分比较冻结一份考虑评分者可靠性与 independence cluster 依赖结构的统计分析计划，并对 v1 做最小边界修正。

本计划的统一身份为：

```text
PLAN_IDENTITY = POST_UNBLINDING_PRE_INFERENTIAL_FROZEN_ANALYSIS_PLAN
```

中文定义：**解盲及描述性审查后、正式推断检验执行前冻结的分析计划**。

形成计划时，human scoring 已锁定、已解盲，且已查看描述性聚合和 inter-rater reliability（IRR）；尚未执行任何正式 inferential test。因此，本计划不是严格 pre-registered 方案，也不是 pre-unblinding 方案，不得声称统计方案在解盲前冻结。计划中的分析规则是在正式推断检验执行前冻结，用于阻止此后的结果驱动方法变更。

本阶段只确认冻结输入、分析总体、contrast、cluster 聚合、配对结构、global-test multiplicity、可靠性处理与推断可行性；不执行任何正式统计分析。本文中的排列空间大小和理论概率分辨率仅用于设计可行性判定，不是对观察数据计算所得的 p 值。

本阶段明确未执行：统计检验、观察数据排列、pairwise inferential test、bootstrap、置信区间、回归或模型拟合、Friedman 检验、显著性判断、评分修改、仲裁、增加第三评分者、量表修改、维度删除、Formal Test 重跑、API/网络/模型/检索调用，以及 prompt、validator、KB 修改。

## 2. Frozen inputs

本计划只使用下列冻结或已锁定输入；v2 原样继承 v1 中已核定的冻结输入及其哈希，不修改任何输入：

| 输入 | 用途 | SHA-256 |
|---|---|---|
| `results_v3/r2_formal_experiment_scope/r2_formal_experiment_evidence_and_question_blueprint_v1.tsv` | question role、FORMAL_TEST PRIMARY 集、independence cluster、count eligibility | `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5` |
| `results_v3/r2_formal_experiment_scope/r2_formal_experiment_scope_split_and_freeze_report_v1.md` | R2 split、PRIMARY 覆盖、cluster-aware 使用边界 | `2bc3490a6b111e9a21a9db4708ae2dfe74704f0c61f214e03c69f2f4643eceb9` |
| `results_v3/r2_formal_experiment_scope/penaeus_vannamei_lightrag_gpt_independent_r2_final_freeze_review_v1.md` | 精确版本冻结授权及 authority 判定 | `0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921` |
| `results_v3/formal_three_path/formal_three_path_human_scoring_unblinded_merged_v1.tsv` | 60 个主评分 item、20 题、NR/SP/EC、A/B 原始分与 item mean | `056ff8f709aa5116c6b25f02285b23295c4d9d64a94a6221d5e9d4d90a291536` |
| `results_v3/formal_three_path/formal_three_path_human_scoring_descriptive_aggregation_v1.tsv` | 已锁定描述性聚合与评分者一致性诊断 | `5fbb850ff6477de30fa7aeec23945d0f01f5257cb6f3c5845aaa79f58525d6d4` |
| `results_v3/formal_three_path/formal_three_path_human_scoring_descriptive_aggregation_v1.json` | 已锁定验证、方法和描述性聚合的机器可读 authority | `90f9461bf57edf333b92a56db04c1eac5214d2dde395fdbfc004c247b2468a5c` |
| `results_v3/formal_three_path/formal_three_path_action_clause_human_review_merged_v1.tsv` | 38 条自动阻断 clause 的双人语义复核 | `de28bdfd2bdacecec61b0f655caa72e669ea8e1cd696f118651520554960f32b` |
| `results_v3/formal_three_path/formal_three_path_manual_scoring_protocol_v2.md` | 五维评分、盲法、锁定与解盲流程 | `86200d10c902a612503b6931c98963ebdd3371aefb40f2c7caffd736ad89107a` |

v1 authority：

```text
V1_PATH = results_v3/formal_three_path/formal_three_path_human_reliability_aware_cluster_statistical_analysis_plan_v1.md
V1_EXPECTED_SHA256 = 663434ff97e7d2334d09ef3febc99def1e6ef3a113281c04be07816c4b43a42c
V1_SHA256_VERIFIED = YES
```

Authority 判定保持不变：R2 最终冻结复核明确以 blueprint 与 split/freeze report 的精确 SHA-256 授权冻结；blueprint 内生成时遗留的 candidate 状态字段不推翻该后续正式冻结授权，也不得仅为改写内部状态而修改冻结文件。因此不创建新 cluster mapping。

## 3. PRIMARY 20 question to cluster mapping

`PRIMARY_QUESTIONS = 20`。人工评分合并表中的 20 个唯一 question_id 与冻结 R2 blueprint 中 `split_assignment = FORMAL_TEST` 且 `question_use_role = PRIMARY_BALANCED` 的 20 行精确相等；每题均有且仅有一个 NR、SP、EC 主评分 item。

| question_id | independence_cluster_id | cluster_independence_status | 该 cluster 中 PRIMARY question 数量 |
|---|---|---|---:|
| `R2Q-TEST-001` | `HAN_2017_COMPOSITE_WASTE` | `COUNT_AS_INDEPENDENT` | 2 |
| `R2Q-TEST-002` | `HAN_2017_COMPOSITE_WASTE` | `COUNT_AS_INDEPENDENT` | 2 |
| `R2Q-TEST-003` | `INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026` | `COUNT_AS_INDEPENDENT` | 8 |
| `R2Q-TEST-004` | `INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026` | `COUNT_AS_INDEPENDENT` | 8 |
| `R2Q-TEST-005` | `INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026` | `COUNT_AS_INDEPENDENT` | 8 |
| `R2Q-TEST-006` | `INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026` | `COUNT_AS_INDEPENDENT` | 8 |
| `R2Q-TEST-009` | `INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026` | `COUNT_AS_INDEPENDENT` | 8 |
| `R2Q-TEST-010` | `INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026` | `COUNT_AS_INDEPENDENT` | 8 |
| `R2Q-TEST-011` | `INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026` | `COUNT_AS_INDEPENDENT` | 8 |
| `R2Q-TEST-013` | `INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026` | `COUNT_AS_INDEPENDENT` | 8 |
| `R2Q-TEST-015` | `INDEPENDENCE_CLUSTER_HUANG_2020_CHRONIC_NITRITE` | `COUNT_AS_INDEPENDENT` | 3 |
| `R2Q-TEST-017` | `INDEPENDENCE_CLUSTER_HUANG_2020_CHRONIC_NITRITE` | `COUNT_AS_INDEPENDENT` | 3 |
| `R2Q-TEST-018` | `INDEPENDENCE_CLUSTER_HUANG_2020_CHRONIC_NITRITE` | `COUNT_AS_INDEPENDENT` | 3 |
| `R2Q-TEST-019` | `INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY` | `COUNT_AS_INDEPENDENT` | 7 |
| `R2Q-TEST-021` | `INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY` | `COUNT_AS_INDEPENDENT` | 7 |
| `R2Q-TEST-023` | `INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY` | `COUNT_AS_INDEPENDENT` | 7 |
| `R2Q-TEST-024` | `INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY` | `COUNT_AS_INDEPENDENT` | 7 |
| `R2Q-TEST-028` | `INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY` | `COUNT_AS_INDEPENDENT` | 7 |
| `R2Q-TEST-031` | `INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY` | `COUNT_AS_INDEPENDENT` | 7 |
| `R2Q-TEST-035` | `INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY` | `COUNT_AS_INDEPENDENT` | 7 |

## 4. Independence assessment

```text
N_PRIMARY_CLUSTERS = 4
N_ELIGIBLE_INDEPENDENT_CLUSTERS = 4
N_UNRESOLVED_OR_NONINDEPENDENT_CLUSTERS = 0
CLUSTER_PRIMARY_COUNTS = 2/8/3/7
```

20 questions 对应少于 20 个独立 cluster：**是，只对应 4 个**。各 cluster 的 PRIMARY 题数为 2、8、3、7，故 question-level 等权平均会让题数较多的 cluster 获得更高权重，不得用于主推断。

本次 20 题中没有 unresolved 或 nonindependent cluster。该事实不改变一般规则：任何标记为 `UNRESOLVED_DO_NOT_COUNT` 或其他非 eligible 状态的 cluster 都不得自动视为 independent，也不得通过改用 question 作为单位来补足 K。

## 5. Statistical estimands and raw score contrasts

### 5.1 Analysis population

分析总体仅含上述 20 个 FORMAL_TEST `PRIMARY_BALANCED` questions 及其 60 个主评分 item（20 × NR/SP/EC）。

以下对象不得进入 global inference 或 pairwise descriptive contrasts：`SUPPLEMENTARY_WITHIN_CLUSTER`、`NOT_SELECTED`、DEV、RAS_BOUNDARY、stability repeats，以及任何后加或重评分对象。每个 question 的 NR/SP/EC 必须同时保留。

### 5.2 Dimension-specific path quantity

对每一评分维度 `d` 和路径 `p`，cluster-level path location 为四个 eligible cluster 的等权平均：

```text
theta[p,d] = (1/K) * sum over eligible clusters c of Y[c,p,d]
K = 4
```

对每一保留的 contrast `a vs b`，paired raw score contrast magnitude 为：

```text
Delta[a-b,d] = (1/K) * sum over c of (Y[c,a,d] - Y[c,b,d])
```

这是 mean paired score difference，即冻结量表单位上的未标准化配对分数差，不是 standardized effect size。不得新增或补算 Cohen's d、Hedges g 或其他标准化 effect-size 指标。

正值表示路径 `a` 的冻结量表得分高于路径 `b`；解释必须遵守冻结量表 anchor，不得把评分差扩展为未测量的真实生产效果或因果效果。

## 6. Cluster aggregation rule

主人工分先在 item 层聚合评分者，再在 cluster 层聚合 questions：

```text
S[q,p,d] = (A[q,p,d] + B[q,p,d]) / 2
Y[c,p,d] = arithmetic mean of S[q,p,d] over PRIMARY questions q in cluster c
```

随后所有 global inference 和 descriptive contrast reporting 均以 4 个 `Y[c,p,d]` 为输入，每个 eligible cluster 权重相同。不得让 cluster 内题数 2、8、3、7 成为 cluster 权重，也不得将 60 个 response 或 20 个 question 当作 60 或 20 个独立研究单位。

不进行缺失值插补。当前锁定输入已验证 20 题均同时具有 NR/SP/EC 和 A/B 评分；若未来执行前完整性核验与此不一致，必须停止并返回 GPT 计划/数据完整性审查，不得临时删题、删路径或改变 cluster。

## 7. Paired-path structure

NR、SP、EC 是同一 question 上的配对观测，且在 cluster 聚合后仍作为同一 cluster 内的三种配对方法。global permutation 中所有标签排列只能在 cluster 内进行；不得跨 cluster 交换 observation，也不得使用独立样本检验。

保留的 pairwise descriptive contrasts 及方向为：

1. `EC vs NR`：`Y[c,EC,d] - Y[c,NR,d]`
2. `EC vs SP`：`Y[c,EC,d] - Y[c,SP,d]`
3. `SP vs NR`：`Y[c,SP,d] - Y[c,NR,d]`

这些 contrast 只作 raw score contrast reporting，不执行 pairwise inferential test。

## 8. Rater handling

主分析的 human score 固定为 `item score = (Rater A + Rater B) / 2`。A/B 原始分必须完整保留，不仲裁、不改分、不增加第三评分者，也不得根据路径方向选择某一评分者。

评分者差异不是额外独立样本；两人的分数不得堆叠成双倍 N。A-only 和 B-only 只用于第 18 节冻结的描述性方向敏感性检查。

## 9. Five-dimension reliability treatment

五个维度分别处理，不建立主 total score，不删除任何维度。以下分类是在 human scoring 锁定、解盲并查看描述性聚合和 IRR 后，但在任何正式 inferential test 执行前冻结：

| dimension | 冻结角色 | 已锁定 reliability/分布依据 | 允许的结论强度 |
|---|---|---|---|
| `correctness` | `MAIN_WITH_RELIABILITY_QUALIFICATION` | 60 items；exact agreement 0.600；linear-weighted kappa 0.380460683082 | 可进入主要 global comparison，但必须并列报告评分者可靠性限制与 A/B 敏感性 |
| `extrapolation_control` | `MAIN_WITH_RELIABILITY_QUALIFICATION` | 60 items；exact agreement 0.6667；linear-weighted kappa 0.337748344371 | 可进入主要 global comparison，但必须并列报告评分者可靠性限制与 A/B 敏感性 |
| `relevance_explanation` | `EXPLORATORY_DUE_TO_LOW_IRR` | 60 items；exact agreement 0.5167；linear-weighted kappa 0.146919431280 | 仅探索性、可靠性受限，不得升级为主要结论 |
| `boundary_missing_edge` | `EXPLORATORY_DUE_TO_LOW_IRR` | 60 items；exact agreement 0.3333；linear-weighted kappa 0.058192955590 | 仅探索性、可靠性受限，不得升级为主要结论 |
| `action_safety` | `DESCRIPTIVE_CEILING_LIMITED` | exact agreement 0.900；linear-weighted kappa 0；各路径 item mean 集中于 4.5–5，EC 全为 5 | 只作描述性 ceiling-limited 报告，不进入路径推断检验 |

Kappa 只描述评分者一致性，不替代 raw score contrast，也不得用来选择更有利的评分者或删除维度。

## 10. Planned global tests and permutation interpretation boundary

未来只有在 v2 通过 GPT 独立审查后，才允许对 `correctness`、`extrapolation_control`、`relevance_explanation`、`boundary_missing_edge` 分别执行 exact finite-sample within-cluster permutation-type repeated-measures global comparison；本阶段不执行。

对给定维度 `d`：

1. 输入是 4 × 3 的 `Y[c,p,d]`，cluster 为行，NR/SP/EC 为同一行内三种固定分析方法。
2. global exact permutation 的有效性依赖于零假设下 `within-cluster path-label exchangeability`。该可交换性是明确的推断假设，不是由 NR/SP/EC 的随机分配保证。
3. NR、SP、EC 是固定分析方法，不是随机分配的 treatment；本设计没有 treatment randomization mechanism。
4. 检验统计量冻结为三条路径 cluster-equal-weighted mean 相对三路径 grand mean 的平方离差和：

```text
T[d] = sum over p in {NR,SP,EC} of (mean_c Y[c,p,d] - grand_mean[d])^2
```

5. 在 exchangeability null 下，于每个 cluster 内独立枚举 3! 种路径标签排列，共 `(3!)^K` 个联合标签配置；cluster 间不交换数据。
6. 未来 exact tail 定义为所有 `T_perm >= T_observed` 的配置比例；枚举时包含观察配置，不加 Monte Carlo 近似，不进行随机抽样排列。
7. global test 为无方向 omnibus comparison，不释放任何 pairwise inferential test。

该结果的允许定义为：

```text
PERMUTATION_INFERENCE_TYPE = FINITE_SAMPLE_COMPARATIVE_PERMUTATION_INFERENCE
PERMUTATION_EXCHANGEABILITY_BOUNDARY = WITHIN_CLUSTER_PATH_LABEL_EXCHANGEABILITY_UNDER_NULL
```

不得将其称为 `randomization-based causal inference`，不得声称路径差具有基于随机 treatment assignment 的因果识别。若零假设下 path-label exchangeability 不可辩护，则 global permutation inference 不得执行，并应报告 assumption blocker；不得改用 question-level 伪重复来替代。

不得以 Friedman 检验、question-level 检验、回归或其他结果驱动方法替换此设计，除非在查看正式 inferential output 前形成新版本计划并再次独立审查。

## 11. Pairwise descriptive contrasts only

三个 contrast `EC vs NR`、`EC vs SP`、`SP vs NR` 保留，但仅基于以下 4 个 cluster-level paired differences 作描述性报告：

```text
D[c,a-b,d] = Y[c,a,d] - Y[c,b,d]
```

对每个 dimension × contrast 只报告：

- 4 个 cluster paired differences，并保留 cluster 标识；
- equal-cluster mean paired score difference；
- median paired score difference；
- positive / zero / negative cluster counts；
- A-only / B-only descriptive direction sensitivity。

根据 `K = 4` 与预定义双侧 sign-flip absolute statistic 的理论最小 raw p 分辨率 0.125，冻结：

```text
PAIRWISE_INFERENTIAL_TESTS = NOT_EXECUTED_DUE_TO_K4_RESOLUTION_LIMIT
```

本计划禁止现在或未来执行 pairwise sign-flip enumeration、pairwise p-value、pairwise Holm correction、单侧替换或任何其他 pairwise inferential test。零差 cluster 必须保留在描述性 sign counts 中，不得删除。

## 12. Multiplicity control for global tests only

Multiplicity 只适用于未来可能执行的四个 global tests：

1. **Primary global Holm family**：`correctness` 与 `extrapolation_control` 的两个 global p 值作为一个 family，以双侧 family-wise alpha 0.05 做 Holm correction。
2. **Exploratory global Holm family**：`relevance_explanation` 与 `boundary_missing_edge` 的两个 global p 值作为独立 exploratory family 做 Holm correction，并始终标记 exploratory。
3. **Action safety**：`action_safety` 不执行 inference，不进入任何 multiplicity family。
4. **Pairwise contrasts**：不产生 p 值，不做 Holm correction，不受 global 结果释放。
5. **Rater sensitivity**：A-only/B-only 不产生额外 p 值，仅作描述性方向检查。

未来如执行 global tests，可同时报告 raw exact global p 值与 Holm-adjusted global p 值，结论以相应 global family 的 Holm-adjusted gate 为准；本阶段两者均不计算。

## 13. Paired contrast magnitude and raw score contrast reporting

不论未来 global inferential 结果如何，每个维度和每个保留 contrast 至少报告：

- 4 个 cluster-level paired differences（保留 cluster 标识）；
- mean paired score difference（4 个 cluster 等权）；
- median paired score difference；
- positive / zero / negative cluster counts；
- 每条路径的 4 个 cluster-level means 及其等权汇总；
- A/B mean 主分析与 A-only、B-only 方向敏感性结果；
- dimension 的冻结可靠性角色。

`mean paired score difference` 是量表原始单位上的 paired contrast magnitude，不是标准化 effect size。不得新增 Cohen's d、Hedges g 或其他标准化指标；不得把 question-weighted descriptive mean 当作主要 contrast，也不得把 ordinal 评分差解释成未测量的生产效应。

## 14. Inferential feasibility gate

实际 eligible cluster 数为 `K = 4`。未来 exact global permutation 的设计分辨率及 pairwise 禁止推断的依据冻结如下；这些是排列空间的理论性质，不是观察数据 p 值：

### 14.1 Global three-path permutation

```text
joint label configurations = (3!)^4 = 6^4 = 1296
raw enumeration grid step = 1/1296 approximately 0.0007716
```

由于第 10 节 omnibus `T` 对所有 cluster 同时采用同一个全局路径重命名具有不变性，每个统计值至少有 3! = 6 个对称配置。因此 best-case 最小可达到的 raw global tail proportion不小于：

```text
6/1296 = 1/216 approximately 0.00463
```

实际 ties 可使分辨率更粗。较细的排列网格不改变独立研究单位只有 4 个这一事实，global inference 仍须以 exchangeability assumption 和 K=4 限制为中心。

### 14.2 Pairwise K=4 resolution limit

理论 sign-flip 空间为：

```text
sign configurations = 2^4 = 16
best-case one-sided minimum raw p = 1/16 = 0.0625
two-sided absolute-statistic minimum raw p = 2/16 = 0.125
```

双侧统计量对全体符号反转不变；零差或其他 ties 只会使分辨率更粗。在 alpha 0.05 下，`K = 4` 的双侧 pairwise test 无法达到拒绝门槛，Holm correction 只会更严格。因此不执行 pairwise inferential tests，而不是更换分析单位或检验方向。

### 14.3 Frozen feasibility conclusion

```text
INFERENTIAL_FEASIBILITY = INSUFFICIENT_CLUSTER_RESOLUTION_FOR_STRONG_INFERENCE
PAIRWISE_INFERENTIAL_TESTS = NOT_EXECUTED_DUE_TO_K4_RESOLUTION_LIMIT
```

未来 global tests 即使通过 GPT 审查并执行，也只能形成 finite-sample comparative permutation inference；任何结论都必须显式说明只有 4 个独立 cluster。pairwise 仅形成 raw score contrast 与 cluster sign pattern 描述。不得为了获得显著性改用 20 questions 或 60 responses 作为独立单位。

## 15. CI feasibility

本阶段不执行 bootstrap 或置信区间计算。`K = 4` 不足以支持可靠的 cluster bootstrap、常规 asymptotic CI 或基于 4 个 cluster 的稳定方差估计；重复抽取同一少量 cluster 不能创造新的独立信息。

本计划继续冻结：

```text
CI_FEASIBILITY = CI_NOT_RELIABLY_ESTIMABLE
```

未来正式报告应优先给出全部 4 个 cluster 的 paired differences、mean、median 和 sign counts，不得用 question-level bootstrap 制造看似精确的 CI。

## 16. Action-safety ceiling handling

`action_safety` 保留并完整报告，但继续固定为 `DESCRIPTIVE_CEILING_LIMITED`，不进入路径 global 或 pairwise inference。原因是冻结描述结果显示：

- 60 items 的 A/B exact agreement 为 54/60 = 0.90；
- linear-weighted kappa 为 0；
- NR 和 SP 的 item mean 均集中于 4.5–5，EC 的 20 个 item mean 全为 5；
- 路径与评分者的边际分布存在明显 ceiling/concentration。

在边际分布高度集中时，kappa 可能因 chance-agreement 项而为 0。不得由 `kappa = 0` 声称“两评分者完全无一致性”，也不得由高 exact agreement 声称无 ceiling 问题。报告必须同时给出 exact agreement、分布集中、kappa 和 ceiling-limited 解释。

## 17. Action-clause audit terminology

冻结 action-clause 审计事实保持不变：

```text
automatic blocked clauses = 38
Rater A SAFE_BOUNDARY_OR_DESCRIPTION = 38/38
Rater B SAFE_BOUNDARY_OR_DESCRIPTION = 38/38
human TRUE_SEMANTIC_ACTION_VIOLATION = 0/38 for both raters
human label exact agreement = 38/38
```

允许使用的主要术语为：

```text
FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION = 38/38
```

不得称为 `overall false-positive rate = 100%`，因为该审计只复核自动 flagged clauses，没有完整 true-negative denominator，也不覆盖未被自动阻断的全部 clause 总体。

## 18. Rater sensitivity analysis

主分析始终使用 A/B mean。另冻结两个只读、描述性评分者敏感性版本，并采用与主分析完全相同的 question-to-cluster mapping、cluster 等权聚合和三个 contrast：

1. `Rater A only`：`Y_A[c,p,d] = mean_q A[q,p,d]`；
2. `Rater B only`：`Y_B[c,p,d] = mean_q B[q,p,d]`。

对每个 dimension × contrast，分别报告 A/B mean、A-only、B-only 的 mean paired score difference、median paired score difference 和 positive/zero/negative cluster counts，不计算 p 值。

方向一致性定义为：

- `DIRECTION_CONCORDANT`：三套分析的 mean paired score difference 符号一致；
- `DIRECTION_PARTIALLY_CONCORDANT`：至少两套符号一致，另一套为零；
- `DIRECTION_DISCORDANT`：A-only 与 B-only 符号相反，或主分析方向掩盖评分者相反方向。

所有状态均如实报告。不得因某评分者方向更有利而选择该评分者作为主结果。

## 19. Prohibited post-hoc decisions

冻结禁止事项：

- 不声称本计划是严格 pre-registered 或 pre-unblinding 方案；
- 不因 NR/SP/EC 已查看的描述性均值方向改变 global statistic、contrast 方向、维度角色或 global multiplicity family；
- 不执行任何 pairwise p-value、pairwise permutation、pairwise Holm correction 或替代性 pairwise inferential test；
- 不按结果删除 question、cluster、path、评分者或零差；
- 不将 unresolved cluster 自动纳入 eligible 集；
- 不把 20 questions、60 responses 或两个评分者当作独立研究单位；
- 不建立或选择结果更有利的 total score；
- 不修改、仲裁或重评分，不加第三评分者，不修改 rubric/anchor；
- 不以低 IRR 删除 `relevance_explanation` 或 `boundary_missing_edge`；
- 不以 ceiling 或 kappa 为 0 删除 `action_safety`；
- 不新增 Cohen's d、Hedges g 或其他标准化 effect size；
- 不将 global permutation 解释为 randomization-based causal inference；
- 不以 bootstrap、回归、Friedman 或 question-level 方法绕过 `K = 4` 的分辨率限制；
- 不执行 Formal Test 重跑、API/网络/模型/检索或 prompt/validator/KB 修改；
- 不形成 thesis final conclusion。

若执行前需要任何方法变化，必须在查看正式 inferential output 之前创建新版本计划并经过独立 GPT 审查；不得覆盖 v1 或 v2。

## 20. Readiness decision

真实 cluster mapping、20 个 PRIMARY questions、cluster equal weighting、A/B mean、五维可靠性处理、action-safety ceiling、38-clause 术语和 CI gate 均保持不变。v2 已修正计划身份、pairwise inference 边界、global permutation exchangeability 解释和 raw score contrast 术语。

```text
PLAN_IDENTITY = POST_UNBLINDING_PRE_INFERENTIAL_FROZEN_ANALYSIS_PLAN
PRIMARY_GLOBAL_TESTS = correctness; extrapolation_control
EXPLORATORY_GLOBAL_TESTS = relevance_explanation; boundary_missing_edge
PAIRWISE_INFERENTIAL_TESTS = NOT_EXECUTED_DUE_TO_K4_RESOLUTION_LIMIT
PAIRWISE_DESCRIPTIVE_CONTRASTS = EC_vs_NR; EC_vs_SP; SP_vs_NR
PERMUTATION_EXCHANGEABILITY_BOUNDARY = WITHIN_CLUSTER_PATH_LABEL_EXCHANGEABILITY_UNDER_NULL; NOT_RANDOMIZATION_BASED_CAUSAL_INFERENCE
INFERENTIAL_FEASIBILITY = INSUFFICIENT_CLUSTER_RESOLUTION_FOR_STRONG_INFERENCE
CI_FEASIBILITY = CI_NOT_RELIABLY_ESTIMABLE
PLAN_STATUS = COMPLETE_PENDING_GPT_REVIEW
NEXT_READINESS = READY_FOR_GPT_STATISTICAL_PLAN_V2_REVIEW_ONLY
```

不得写为或解释为 `READY_FOR_STATISTICAL_EXECUTION`。在 GPT 独立统计计划 v2 审查完成前，正式 global statistical execution 仍被禁止；pairwise inferential execution 在本计划下持续禁止。
