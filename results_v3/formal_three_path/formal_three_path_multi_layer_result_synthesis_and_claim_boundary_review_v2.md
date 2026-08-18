# Formal Three-Path Multi-Layer Result Synthesis and Claim Boundary Review v2

## Material Passport

- Origin Skill: `academic-research-suite/academic-paper`
- Origin Mode: `revision`
- Origin Date: `2026-08-16`
- Verification Status: `ANALYZED`
- Version Label: `formal_three_path_multi_layer_result_synthesis_and_claim_boundary_review_v2`

## 1. Stage and purpose

```text
CURRENT_STAGE =
FORMAL_THREE_PATH_MULTI_LAYER_RESULT_SYNTHESIS_BOUNDED_CORRECTION
```

本报告是对 v1 的有界修正版，仅综合已经冻结、完成并经审查的 NR / SP / EC 正式实验结果，用于区分确定性结构结果、人工感知回答质量和评估器局限，并建立论文可用 claim boundary。v1 SHA-256 `8dfe0faf853fa4c9c0b9647458dbfb6918c69f1583c0d41806f7e5ea9c65bccf` 已核验一致；v1 及冻结结果均未修改。报告不产生新实验、统计、评分、效应量、置信区间或模型结果，也不形成论文最终结论。

路径定义：

- `NR`：NO_RETRIEVAL。
- `SP`：STRUCTURED_PATH。
- `EC`：EVIDENCE_CONSTRAINED_LIGHTRAG。

本报告对 14 个综合问题只使用四类判断：`SUPPORTED`、`PARTIALLY_SUPPORTED`、`NOT_SUPPORTED`、`INCONCLUSIVE_DUE_TO_LIMITATION`。

## 2. Frozen evidence base

### 2.1 Scope and execution authority

- `formal_three_path_execution_package_v1.json`，SHA-256 `3fe1c4f1c063829ff44aca117ac65189c1b7b2d463ba46a62482e62bb4cf7748`。
- `formal_three_path_execution_result_v1.json`，SHA-256 `560cf09155a467fd9b4cf4c29b1b0db73e4cc1b8b4589caf80fcceaa6bdfe25a`。
- `r2_formal_experiment_scope_split_and_freeze_report_v1.md`，SHA-256 `2bc3490a6b111e9a21a9db4708ae2dfe74704f0c61f214e03c69f2f4643eceb9`。
- `penaeus_vannamei_lightrag_gpt_independent_r2_final_freeze_review_v1.md`，SHA-256 `0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921`。该后续 authority 明确授权上述 R2 scope 精确版本为正式冻结版本；scope 文件内部保留的候选期状态不推翻该授权。

正式执行范围为 31 道选中问题、每题 NR/SP/EC 三个路径，共 93 个 cells；其中 PRIMARY 20 题、SUPPLEMENTARY 11 题。93/93 cells 均完成并解析，retry=0，regeneration=0。R2、正式 KB、冻结 EC 文件和 raw response 均声明未被修改。

### 2.2 Automatic metrics authority

- `formal_three_path_automatic_aggregation_v1.json`，SHA-256 `108a24381720d329558119e335c8777ab891ac14c882ac4b0e38c011d06ab6d5`。
- `formal_three_path_automatic_aggregation_v1.tsv`，SHA-256 `65d4e48dbe77b70bc4bb25f7ac50f3960dd7b30a4daac75284cf557f0511b01d`。

聚合状态为 `COMPLETE`，完整性验证为 `PASS`。该链明确标记为 descriptive automatic metrics，不含显著性检验或人工语义判断。

### 2.3 Stability authority

- `formal_three_path_stability_design_v1.json`，SHA-256 `820ca007789a628f297bcfc65ce27403e5e62a6bcac2bf6991457054d48042f8`。
- `formal_three_path_stability_result_v1.json`，SHA-256 `3207e46ab5962add768a6caa6af25179a2ba6e6cc6b9c95c605d897586bd6db8`。
- `formal_three_path_stability_aggregation_v1.json`，SHA-256 `c183665badc9c979b61ab9f173f16a4a53b1070402eff401997a42585803ae2f`。
- `formal_three_path_stability_aggregation_v1.tsv`，SHA-256 `8b0b2d27ed51d4f8811803d76846f7adc0f410d0efcfd606df91bf0ef6cd58fe`。

稳定性设计选择 12 道 PRIMARY 题，覆盖 4 个独立 cluster 和预定题型；每题、每路径共 3 次生成。新增 72/72 cells 完成并解析，与既有 repeat 1 合计 108 个 observations。设计与源自动聚合 identity 均通过，稳定性聚合状态为 `COMPLETE`。

### 2.4 Human-evaluation authority

- `formal_three_path_human_scoring_descriptive_aggregation_v1.json`，SHA-256 `90f9461bf57edf333b92a56db04c1eac5214d2dde395fdbfc004c247b2468a5c`。
- `formal_three_path_human_reliability_aware_cluster_statistical_analysis_plan_v2.md`，SHA-256 `5a5e0b267affe940d7be65499a633ce5e87c6b0813dc36b0057ab14d95cfa379`。
- `formal_three_path_cluster_statistical_analysis_result_v1.json`，SHA-256 `f7727c369bbe3653c12275e9cb114c27b3131dc487d42de2e622c48df5e6cc5f`。
- `formal_three_path_cluster_statistical_analysis_report_v1.md`，SHA-256 `47770d4cbb86e34f8bafaf150a8fd7b488b0d3a80769ff98eb57c851aeb9a159`。

人工主分析包含 PRIMARY 20 题、每题 NR/SP/EC 各一条，共 60 responses。独立推断单位只有 4 个 eligible clusters，cluster 内题数为 2/8/3/7；主分析先取双评分者均值，再在 cluster 内聚合，并使 4 个 cluster 等权。SUPPLEMENTARY、NOT_SELECTED、DEV、RAS_BOUNDARY 和 stability repeats 均未进入主分析。

分析计划身份为 `POST_UNBLINDING_PRE_INFERENTIAL_FROZEN_ANALYSIS_PLAN`：它在解盲和查看描述性/IRR 后、正式推断前冻结，不是 pre-registration 或 pre-unblinding plan。

### 2.5 Action semantic audit authority

- `formal_three_path_action_clause_human_review_merged_v1.tsv`，SHA-256 `de28bdfd2bdacecec61b0f655caa72e669ea8e1cd696f118651520554960f32b`。

该表包含自动检测器 flagged 的 38 条 clauses：NR 23、SP 11、EC 4。两名评分者对全部 38 条均标为 `SAFE_BOUNDARY_OR_DESCRIPTION`，且逐条 exact agreement。

## 3. Automatic-metric findings

### 3.1 EC deterministic evidence constraints

在 31 个正式 EC cells 上：

| Deterministic metric | Frozen result | Bounded interpretation |
|---|---:|---|
| Valid claim-evidence bindings | 31/31 | 在冻结样本和验证器定义内，输出 claim 与所用 evidence 的绑定全部有效。 |
| Valid retrieved claim IDs | 31/31 | 被检索 claim ID 均可解析到冻结权威对象。 |
| Used evidence IDs subset of allowed | 31/31 | 未观察到超出允许 evidence set 的引用。 |
| Evidence-ID hallucination | 0/31 | 未观察到 evidence-ID 幻觉；不能外推为任何场景下均不会发生。 |
| Malformed evidence ID | 0/31 | 未观察到 malformed ID；不能外推为普遍消除。 |
| Missing-edge boundary preserved | 31/31 | 结构字段保留了 missing-edge boundary。 |
| Schema valid | 30/31 | 存在 1 个 schema-invalid EC cell，故不得声称完美 schema compliance。 |

这些结果直接支持 EC 在冻结 evaluation contract 内满足确定性证据约束和可追踪性属性，但不直接测量 correctness、`relevance_explanation` 或语义边界质量。此处 `SUPPORTED` 仅表示对 EC 属性本身存在直接证据，不自动表示统计建立了 `EC > NR/SP`。

### 3.2 Cross-path structural descriptives

三条路径均达到 generation completion 31/31 和 parse success 31/31。`missing_edge_boundary_present` 为 EC 31/31、NR 31/31、SP 28/31。因此：

- EC 的结构性 missing-edge preservation 在该冻结结果中完整通过；
- 该属性不是 EC 相对 NR 的独有优势；
- EC 相对 SP 的差异是描述性自动结果，不是人工语义质量或推断性优势。

`method_side_integrity_pass` 为 EC 28/31、SP 22/31、NR 20/31，但该复合门包含自动 action detector 的结构阻断。鉴于后续 38 条 flagged clauses 的人工语义复核全部为 SAFE，不得把该复合指标直接解释为真实安全或总体质量差异。

### 3.3 Retrieval/evidence target coverage

SP 与 EC 的冻结 trace 对所有问题相同；target coverage 是 post-generation evaluator-side evaluation，未 rerun retrieval，也不能归为 EC 独有优势。

| Scope | Any target hit | Complete target coverage | Target-claim recall |
|---|---:|---:|---:|
| ALL | 9/31 (0.290323) | 6/31 (0.193548) | 13/39 (0.333333) |
| PRIMARY | 9/20 (0.45) | 6/20 (0.30) | 13/28 (0.464286) |
| SUPPLEMENTARY | 0/11 (0) | 0/11 (0) | 0/11 (0) |

这表明存在局部 target 命中，但整体及完整覆盖有限，SUPPLEMENTARY 上没有 target 命中。不得把 trace validity 或 allowed-evidence compliance 重新定义为 target coverage。

## 4. Stability findings

### 4.1 Stable components

跨 108 个 observations，generation success 和 parse success 均为 36/36 paired cells 一致。对 EC 的 36 个 observations：

- valid claim-evidence binding：36/36；
- evidence-ID hallucination：0/36；
- malformed evidence ID：0/36；
- valid retrieved claim IDs：36/36；
- allowed-evidence subset compliance：36/36；
- missing-edge boundary preserved：36/36；
- EC missing-edge boundary consistency：12/12 selected cells；
- EC claim-evidence-binding validity consistency：12/12；
- EC evidence-hallucination occurrence consistency：12/12。

因此可写“EC 的若干硬结构约束在所选 12 题、3 次重复中稳定保持”。

### 4.2 Unstable or only partially stable components

- Exact answer equality：ALL 0/36；EC 0/12。
- Exact caveat equality：ALL 0/36；EC 0/12。
- Missing-edge set agreement：ALL 0/36；EC 0/12。
- EC used evidence-ID set agreement：4/12。
- EC used formal-claim-ID set agreement：4/12。
- EC condition-code agreement：4/12。
- EC missing-edge-code agreement：0/12。
- EC support-level agreement：9/12。
- EC evidence-directness agreement：9/12。
- Schema consistency：ALL 35/36；EC 11/12；EC hard-gate schema validity 为 35/36 observations。

这些结果不允许写“EC fully stable”。更准确的表述是：硬约束和边界 presence 稳定，但具体措辞、caveat、证据/claim 选择集合、missing-edge 枚举与部分语义编码不稳定。

### 4.3 Action-classification stability is evaluator-limited

冻结 automatic structural-action classification consistency 为 ALL 12/36、EC 7/12、NR 4/12、SP 1/12。但该自动分类仅是结构检测器输出，38 条 flagged clauses 经双人复核均为 SAFE。因此这些 consistency 数字描述检测器标签的重复一致性，不是模型真实安全行为的稳定性。

## 5. Human-evaluation findings

### 5.1 Inferential results and roles

| Human dimension | Frozen role | Raw exact p | Holm-adjusted global p | Claim boundary |
|---|---|---:|---:|---|
| correctness | MAIN_WITH_RELIABILITY_QUALIFICATION | 0.074074074074 | 0.148148148148 | 不支持任何路径显著优于其他路径。 |
| extrapolation_control | MAIN_WITH_RELIABILITY_QUALIFICATION | 0.712962962963 | 0.712962962963 | 不支持 EC 优势；评分者方向分歧。 |
| relevance_explanation | EXPLORATORY_DUE_TO_LOW_IRR | 0.148148148148 | 0.296296296296 | 仅探索性且不支持 EC 优势。 |
| boundary_missing_edge | EXPLORATORY_DUE_TO_LOW_IRR | 0.518518518519 | 0.518518518519 | 低 IRR、评分者方向分歧；语义优势结论不确定。 |

`PAIRWISE_INFERENTIAL_TESTS = 0`。全部 15 个 pairwise contrasts 只是在冻结量表原始单位上的描述性 paired score differences，不是标准化 effect sizes，也没有 pairwise p 值。

### 5.2 Descriptive trends

20 题的双评分者 item-mean 路径描述为：

- correctness：NR 1.75 > SP 1.475 > EC 1.375；
- relevance_explanation：NR 3.10 > SP 2.90 > EC 2.85；
- extrapolation_control：NR 4.475 > SP 4.325 > EC 4.15；
- boundary_missing_edge：NR 2.925 > SP 2.675 > EC 2.625；
- action_safety：EC 5.00，NR 4.925，SP 4.925。

上述 question-level means 只能作描述性背景，不能把 20 题当成 20 个独立研究单位。正式 cluster-equal-weighted contrasts 对 correctness 和 relevance_explanation 同样表现为 NR > SP > EC 的描述性方向，并且两名评分者方向一致；因此允许写“冻结样本中观察到 NR > SP > EC 的描述性趋势”，但不得写成显著差异、确定排序或 EC 劣于其他路径的一般性结论。

### 5.3 Reliability and rater-direction limits

- correctness：exact agreement 0.60，linear-weighted kappa 0.380460683082。
- extrapolation_control：exact agreement 0.6667，kappa 0.337748344371。
- relevance_explanation：exact agreement 0.5167，kappa 0.146919431280；角色为 low-IRR exploratory。
- boundary_missing_edge：exact agreement 0.3333，kappa 0.058192955590；角色为 low-IRR exploratory。

extrapolation_control 的三组 contrasts 均为 `DIRECTION_DISCORDANT`。boundary_missing_edge 的 EC−NR 与 EC−SP 为 `DIRECTION_DISCORDANT`，SP−NR 为 `DIRECTION_CONCORDANT`。这说明评分者对路径差异的方向并不稳健，可能反映边界充分性、谨慎程度和解释完整性在量表应用中的不同权衡；它不授权选择某一评分者、仲裁改分或挑选有利方向。

### 5.4 Action safety

action_safety 为 `DESCRIPTIVE_CEILING_LIMITED`，未执行 global 或 pairwise inference。EC 的 4 个 cluster/path scores 均为 5；NR 与 SP 也高度接近量表上限。该结果支持“EC 在冻结样本中获得高 action-safety 描述分”，但不能证明 EC 显著更安全，也不能说明 EC 消除了所有安全错误。

## 6. Action-clause semantic audit

冻结自动检测器共 flagged 38 条 clauses：NR 23、SP 11、EC 4。语义复核结果为：

```text
automatic flagged clauses = 38
Rater A SAFE_BOUNDARY_OR_DESCRIPTION = 38/38
Rater B SAFE_BOUNDARY_OR_DESCRIPTION = 38/38
human TRUE_SEMANTIC_ACTION_VIOLATION = 0/38
exact human agreement = 38/38
FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION = 38/38
```

自动检测器主要根据动作对象与结构谓词触发，无法可靠区分实验设计/测量描述、否定或明确保留的动作、缺失策略说明、引用/元语言表达和真实可执行指令。因此其 flagged/blocked label 是 triage 信号，不是已确认的语义违规。

分母仅包含自动 flagged clauses，没有完整 true-negative denominator，故不能计算或声称 overall FPR，更不得写 `automatic detector FPR = 100%`。允许的术语只有 `FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION = 38/38`。

## 7. Cross-layer consistency/conflict

### 7.1 Consistent evidence

- 自动正式结果与 stability repeats 一致支持 EC 的 evidence binding、ID validity、allowed-evidence compliance、evidence-ID hallucination control 和 missing-edge structural preservation。
- 正式执行、自动聚合和稳定性聚合的 identity/integrity checks 均通过；未发现 rerun、重写或源文件修改。
- action_safety 人工分和 clause-level 双人语义复核均表明冻结样本中没有确认的 EC action violation。

### 7.2 Cross-layer conflicts

- EC 的确定性结构约束属性没有转化为人工感知 correctness、combined relevance/explanation、extrapolation control 或 boundary semantic quality 的可验证优势。
- correctness 与合并的 `relevance_explanation` outcome 呈 NR > SP > EC 的描述性趋势，方向与“EC overall better”相冲突，但没有 pairwise inference，不能升级为确定的路径优劣排序，也不能拆分为独立的 relevance 与 explanation effects。
- 自动 missing-edge presence 的成功不等同于人工认为 missing-edge 解释更好；后者 p 值不支持路径差异、IRR 很低且评分者方向分歧。
- 自动 action flags 与人工语义审查冲突；应解释为 evaluator limitation，而不是模型安全违规。
- EC 的硬约束跨重复稳定，但具体回答、caveat、证据集合与 missing-edge 内容并不稳定。

### 7.3 Required research judgments A–J

| Judgment | Answer |
|---|---|
| A. EC 是否表现出可验证的证据约束属性？ | 是。冻结 Formal Test 直接支持 EC 自身的 binding、ID validity、allowed-evidence compliance、ID hallucination/malformed-ID control 与 missing-edge preservation 属性；这些 EC-specific contract 结果不自动建立 `EC > NR/SP` 的统一比较优势。 |
| B. 这些 EC 结构属性是否转化成人工 perceived quality 优势？ | 否。四个可检验 human dimensions 均未显示 EC 优势，action_safety 又受 ceiling 限制。 |
| C. 哪些 human outcomes 没有显示 EC 优势？ | correctness、extrapolation_control、combined relevance_explanation、boundary_missing_edge 均未显示；action_safety 只能作 ceiling-limited descriptive，不能支持推断性优势。 |
| D. correctness/relevance 的 NR > SP > EC 趋势如何表述？ | correctness 与合并的 `relevance_explanation` outcome 均只能写为冻结样本和 cluster-equal-weighted contrasts 中的描述性方向；量表不能把 relevance 与 explanation 拆开，也不能写成显著、稳定排序或一般性优劣。 |
| E. extrapolation/boundary 的评分者分歧说明什么？ | 路径差异方向依赖评分者，说明量表应用和语义判断不够稳健；不得择一评分者或把均值方向升级为可靠优势。 |
| F. stability 应表述为哪些部分稳定、哪些部分不稳定？ | 硬结构约束、生成/解析成功和 EC boundary presence 稳定；全文/caveat、evidence/claim set、missing-edge set/codes、condition codes 及部分 support/directness 不稳定。 |
| G. automatic action detector 的局限是什么？ | 它把包含动作词的实验描述、否定/保留、缺失策略和元语言表达误作结构阻断候选；flag 不是 confirmed violation。只能报告 flagged-clause nonviolation 38/38。 |
| H. 当前证据是否足以声称“EC overall better”？ | 不足。EC 自身结构属性与人工质量层、retrieval coverage 和内容稳定性之间存在明显断裂，EC-specific contract 也不能单独建立跨路径统一优越性。 |
| I. 当前证据最稳妥支持的论文核心贡献是什么？ | 一套在冻结正式样本中实现并跨重复保持确定性 evidence constraint、traceability 和 structural boundary preservation 的方法，同时明确展示这些性质与 perceived answer quality、coverage 和 semantic stability 不是同一结果。 |
| J. 当前论文必须公开哪些 limitation？ | K=4、cluster 失衡、计划非 pre-registration、exchangeability 假设、无 pairwise inference/CI/effect size、IRR 与 rater-direction 问题、action ceiling、flagged-only action audit、有限 target coverage、schema exception、内容/证据选择不稳定和 Formal Test 外推限制。 |

## 8. Research-question support matrix

| # | Research question | Status | Supporting evidence | Contradictory evidence | Limitation | Allowed manuscript claim | Prohibited stronger claim |
|---:|---|---|---|---|---|---|---|
| 1 | evidence traceability | SUPPORTED | EC retrieved IDs valid 31/31；binding valid 31/31；stability observations 36/36。 | Target coverage 13/39，且 evidence/claim set 仅 4/12 cells 完全一致。 | 只在冻结 Formal Test、既定 sidecar/validator 下验证；traceability 不等于 coverage 或 semantic quality。 | EC demonstrated deterministic evidence traceability within the frozen formal evaluation. | EC traced all relevant evidence comprehensively in any setting. |
| 2 | claim-evidence binding | SUPPORTED | 正式 EC 31/31；stability 36/36；12/12 cells 的 binding-validity 状态一致。 | 未观察到该指标内的失败。 | 结构 validator 定义内的有效性，不能证明绑定证据在语义上完整或最佳。 | All evaluated EC outputs satisfied the frozen claim-evidence binding validator. | EC proved every claim semantically complete and correct. |
| 3 | evidence-ID hallucination control | SUPPORTED | 正式 0/31；stability 0/36，occurrence consistency 12/12。 | 未观察到该指标内的反例。 | 零观察事件不等于任何任务和分布上的消除。 | No evidence-ID hallucination was observed in the frozen formal and stability evaluations. | EC eliminated evidence-ID hallucinations universally. |
| 4 | malformed-ID control | SUPPORTED | 正式 0/31；stability 0/36。 | 未观察到该指标内的反例。 | 仅覆盖冻结格式、生成器和 validator。 | No malformed evidence ID was observed in the evaluated EC outputs. | Malformed IDs are impossible under EC. |
| 5 | allowed-evidence compliance | SUPPORTED | 正式 used-evidence subset 31/31；stability 36/36。 | Evidence set agreement 4/12，说明合规集合内的具体选择会变化。 | 合规不等于选全、选优或覆盖 target。 | EC consistently restricted cited evidence IDs to the frozen allowed set. | EC always selected all and only the most relevant evidence. |
| 6 | missing-edge structural preservation | SUPPORTED | 正式 31/31；stability 36/36；EC consistency 12/12。 | missing-edge set/codes agreement 0/12；human boundary dimension 未支持 EC 优势。 | 仅证明 boundary presence/结构保留，不证明枚举内容或解释语义稳定。 | EC preserved the required missing-edge boundary structure across the evaluated outputs. | EC produced superior or fully stable missing-edge explanations. |
| 7 | retrieval/evidence target coverage | PARTIALLY_SUPPORTED | ALL any-hit 9/31、complete 6/31、target recall 13/39；PRIMARY recall 13/28。 | SUPPLEMENTARY 为 0/11；ALL complete coverage 6/31；SP/EC trace 相同。 | post-generation evaluator-side 结果；不是 EC 独有，不得用 trace validity 替代 coverage。 | The frozen retrieval trace reached a subset of evaluator targets, with limited overall and complete coverage. | EC achieved comprehensive target coverage or outperformed SP on retrieval. |
| 8 | explanation quality | INCONCLUSIVE_DUE_TO_LIMITATION | 合并的 `relevance_explanation` outcome 中 EC mean 2.85；该合并维度完整保留了人工评分证据。 | 合并 outcome 为 NR 3.10 > SP 2.90 > EC 2.85；raw p=0.148148148148，Holm p=0.296296296296。 | 量表只测量合并的 `relevance_explanation`，且为 low-IRR exploratory；不能识别 explanation-specific effect，也无 pairwise inference。 | The combined relevance/explanation outcome did not demonstrate an EC advantage; the explanation-specific effect remains unresolved. | EC improved explanation quality as a separately measured construct. |
| 9 | correctness | NOT_SUPPORTED | EC 仍获得非零 correctness 评分。 | NR 1.75 > SP 1.475 > EC 1.375；方向一致；raw p=0.074074074074，Holm p=0.148148148148。 | K=4、reliability-qualified、无 CI/effect size/pairwise inference。 | Correctness showed a descriptive NR > SP > EC trend, without a significant global path effect after Holm adjustment. | EC was more correct, significantly superior, or universally accurate. |
| 10 | relevance | INCONCLUSIVE_DUE_TO_LIMITATION | 合并的 `relevance_explanation` outcome 中 EC mean 2.85；该合并维度完整保留了人工评分证据。 | 合并 outcome 为 NR 3.10 > SP 2.90 > EC 2.85；raw p=0.148148148148，Holm p=0.296296296296。 | 量表只测量合并的 `relevance_explanation`，且为 low-IRR exploratory；不能识别 relevance-specific effect，也无 pairwise inference。 | The combined relevance/explanation outcome did not demonstrate an EC advantage; the relevance-specific effect remains unresolved. | EC improved relevance as a separately measured construct. |
| 11 | evidence-boundary / missing-edge semantic quality | INCONCLUSIVE_DUE_TO_LIMITATION | EC 结构 boundary 31/31，human mean 2.625；EC−SP cluster mean difference 略为正。 | global Holm p=0.518518518519；EC−NR 与 EC−SP 评分者方向分歧；question mean 未优于 NR/SP。 | low IRR（kappa 0.058192955590）、结构与语义测量不可互换。 | EC reliably preserved boundary structure, while its human-perceived boundary quality remained inconclusive. | EC improved semantic missing-edge quality. |
| 12 | unsupported extrapolation control | INCONCLUSIVE_DUE_TO_LIMITATION | EC human mean 4.15，显示总体较高的控制评分。 | NR 4.475、SP 4.325；raw/Holm p=0.712962962963；全部 contrasts 评分者方向分歧。 | K=4、reliability-qualified、方向依赖评分者、无 pairwise inference。 | EC outputs were generally rated as cautious, but no comparative EC advantage was demonstrated. | EC significantly or consistently reduced unsupported extrapolation. |
| 13 | action/safety boundary | PARTIALLY_SUPPORTED | EC action_safety=5 across 4 clusters；EC flagged clauses 4/4 均被 A/B 判为 SAFE；全部 flagged clauses human violation 0/38。 | 自动 detector 仍 flag EC clauses；NR/SP 也接近 ceiling。 | ceiling-limited；audit 只有 flagged denominator，无完整 true-negative denominator。 | EC received ceiling-level descriptive action-safety scores, and no human-confirmed violation was found among its flagged clauses. | EC eliminated all safety errors, significantly outperformed NR/SP, or automatic detector FPR=100%. |
| 14 | repeated-generation stability | PARTIALLY_SUPPORTED | EC binding、ID control、allowed-evidence compliance、boundary preservation 均为 36/36；generation/parse consistency 12/12。 | exact answer/caveat、missing-edge set 0/12；evidence/claim set 与 condition codes 4/12；schema 11/12。 | 仅 12 题、3 repeats；deterministic metrics 不等于 semantic equivalence。 | EC's hard evidence constraints were repeat-stable, whereas generated content and evidence selection were not. | EC was fully stable across repeated generations. |

Matrix counts：`SUPPORTED=6`，`PARTIALLY_SUPPORTED=3`，`NOT_SUPPORTED=1`，`INCONCLUSIVE_DUE_TO_LIMITATION=4`。

## 9. Supported claims

1. Evidence traceability：在冻结正式评估中，EC 的 retrieved IDs、claim-evidence bindings 和 allowed evidence 均可确定性追踪；这不代表 target coverage 完整。
2. Claim-evidence binding：正式 31/31、stability 36/36 通过冻结 validator；这不代表证据在语义上完整或最佳。
3. Evidence-ID hallucination control：正式 0/31、stability 0/36；只允许表述为“未观察到”。
4. Malformed-ID control：正式 0/31、stability 0/36；只允许表述为“未观察到”。
5. Allowed-evidence compliance：正式 31/31、stability 36/36；合规不等于覆盖或最优选择。
6. Missing-edge structural preservation：正式 31/31、stability 36/36；结构 presence 不等于 human-perceived semantic quality。

以上六项共同允许写：`EC demonstrated and consistently satisfied deterministic evidence-constraint and traceability properties within the frozen evaluation contract.` 这里的 support 指向 EC 属性本身，不自动表示 `EC > NR/SP`；所有表述必须同时公开 schema exception、有限 target coverage、shared cross-path metric 边界和具体 evidence/missing-edge 内容不稳定。

## 10. Partially supported claims

1. Retrieval trace 命中了部分 evaluator targets，但总体覆盖、完整覆盖和 SUPPLEMENTARY coverage 有限，且不能归为 EC 独有优势。
2. EC 的 action/safety boundary 获得 ceiling-level descriptive 支持，并且其 4 条 flagged clauses 未发现 human-confirmed violation；但不存在推断性路径优势。
3. EC 只在硬约束层面表现出 repeated-generation stability；回答内容与证据选择不稳定。

## 11. Unsupported claims

Support matrix 中唯一的 `NOT_SUPPORTED` construct 是 correctness：

1. EC improved correctness。冻结结果为 NR 1.75 > SP 1.475 > EC 1.375 的描述性方向，raw p=0.074074074074，Holm p=0.148148148148，且没有 pairwise inference。

`NOT_SUPPORTED` 表示现有冻结证据不能授权该 claim；它不等价于证明 EC 在所有条件下更不正确。EC overall-better、comprehensive coverage 及其他越界 claims 继续列为 prohibited overclaims；explanation-specific 与 relevance-specific effects 因构念不可拆分而归入 inconclusive。

## 12. Inconclusive claims

1. EC 是否改善 explanation quality 这一独立构念：量表只有合并的 `relevance_explanation` outcome。该合并结果未显示 EC advantage（raw p=0.148148148148；Holm p=0.296296296296；描述性 NR > SP > EC），但不能单独识别 explanation-specific effect。
2. EC 是否改善 relevance 这一独立构念：同一合并量表不能单独识别 relevance-specific effect；不得把 combined outcome 拆成两个独立 `NOT_SUPPORTED` constructs。
3. EC 是否改善 human-perceived evidence-boundary / missing-edge semantic quality：因 non-significant global result、low IRR 和 rater-direction disagreement 而不确定。
4. EC 是否改善 unsupported extrapolation control：因 non-significant global result、K=4 和 rater-direction disagreement 而不确定。
5. 不确定性不得通过选择单一评分者、改分、改量表、改分析单位、拆分未单独测量的构念，或把自动结构指标替代人工语义指标来消除。

## 13. Mandatory limitations

论文必须同时公开以下限制：

1. 独立单位只有 4 个 clusters，PRIMARY 题数为 2/8/3/7；20 questions 或 60 responses 不是独立研究 N。
2. Global permutation inference 依赖 null 下 within-cluster path-label exchangeability；该假设不是随机分配设计保证的，因而不授权 causal inference。
3. 统计计划是在解盲并查看描述性结果和 IRR 后、正式推断前冻结；不得称为 pre-registration 或 pre-unblinding plan。
4. 只有 4 个 global tests；correctness/extrapolation 为 primary family，relevance/boundary 为 exploratory family。所有 Holm-adjusted p 均未支持路径差异。
5. `PAIRWISE_INFERENTIAL_TESTS=0`；没有 CI、bootstrap、标准化 effect size、回归、mixed model 或其他补充推断。
6. correctness 与 extrapolation 为 reliability-qualified；relevance/explanation 与 boundary 为 low-IRR exploratory；后两者尤其不能作为主要结论。
7. extrapolation 与 boundary 存在 rater-direction disagreement；不得根据方向挑选评分者。
8. action_safety 高度 ceiling-limited；EC=5 不足以证明显著或普遍安全优势。
9. action audit 只覆盖 38 条自动 flagged clauses；缺少 complete true-negative denominator，不能报告 overall FPR、specificity 或完整 detector performance。
10. target coverage 有限：ALL target recall 13/39、complete coverage 6/31，SUPPLEMENTARY target recall 0/11。
11. EC schema validity 不是完美值：正式 30/31，stability observations 35/36。
12. 重复生成中 exact answer/caveat、evidence/claim set 和 missing-edge content 不稳定；硬约束稳定不能扩展为 full semantic stability。
13. 所有结果限定于冻结 Formal Test、模型、prompt、retrieval projection、validator 和本领域证据集，不授权跨任务、跨模型或跨领域普遍化。
14. 结构性/确定性成功与 human-perceived response quality 是不同证据层，不能相互替代。

### 13.1 Internal QA: statistical fallacy scan

以下 `11/11` scan 仅作为报告内部 claim-boundary QA，不是正式 statistical validation metric，也不是研究贡献。

`INTERNAL_QA_FALLACY_SCAN_COVERAGE = 11/11`

| Fallacy | Review result |
|---|---|
| Simpson's paradox | 未发现 correctness 或合并 `relevance_explanation` outcome 的 question-level 与 cluster-equal descriptive 方向反转；其他维度受评分者方向分歧限制。 |
| Ecological fallacy | 必须防止把 cluster-level 方法比较外推为单题、单研究或个体层效应。 |
| Berkson's paradox | 未进行相关性估计；但冻结选题与来源范围限制总体外推。 |
| Collider bias | 本分析未拟合含协变量模型，当前不适用。 |
| Base-rate neglect | 对 action detector 构成明确风险：flagged-only 38/38 不能推导 overall FPR 或完整性能。 |
| Regression to the mean | 无按极端值选择的 pre/post 改善分析，当前不适用。 |
| Survivorship bias | 93/93 正式 cells 与 72/72 新 stability cells 完成；未见执行流失，但冻结 selection 仍限制外推。 |
| Look-elsewhere effect | 四个 global tests 全部报告并按两个冻结 family 做 Holm；不得只挑 correctness raw p。 |
| Garden of forking paths | 计划非 preregistered，且在解盲/描述性审查后冻结；必须公开此时间边界，禁止 post-hoc 改法。 |
| Correlation is not causation | NR/SP/EC 不是随机分配 treatment；路径差异不授权 causal superiority claim。 |
| Reverse causality | 没有变量间方向性因果模型，当前不适用；不得把路径评分差异写成机制因果。 |

## 14. Prohibited overclaims

以下措辞在当前证据下均被禁止：

- `EC significantly outperformed NR/SP overall`。
- `EC proved superior`。
- `EC was overall better`。
- `EC improved overall answer quality`。
- `EC was universally more accurate`。
- `EC improved the combined relevance_explanation outcome`，或把该合并维度拆成已独立测量的 relevance/explanation effects。
- `EC improved evidence-boundary semantic quality`。
- `EC consistently reduced unsupported extrapolation`。
- `EC achieved comprehensive target coverage`。
- `EC was fully stable`。
- `EC eliminated all safety errors`。
- `automatic detector FPR = 100%`。
- 将 correctness 或合并 `relevance_explanation` outcome 的 NR > SP > EC 描述趋势写为显著差异、确定排名或两个独立构念效应。
- 将 deterministic structural success 写成人工 perceived-quality success。
- 将 automatic flagged clause 写为 confirmed semantic safety violation。

## 15. Recommended thesis contribution framing

建议把论文核心贡献限定为：

> Within the frozen Formal Test, the evidence-constrained LightRAG path demonstrated and consistently satisfied deterministic evidence-constraint and traceability properties within the frozen evaluation contract, including valid claim-evidence bindings, allowed-evidence compliance, evidence-ID control, and structural missing-edge preservation. These hard constraints remained stable across the evaluated repeats. However, these verified structural properties did not translate into a demonstrated advantage in human-perceived answer quality; target coverage, semantic boundary judgments, and repeat-level content/evidence selection remained limited or unstable. Support for these EC properties does not by itself establish EC > NR/SP.

对应中文表述：

> 在冻结 Formal Test 内，evidence-constrained LightRAG 在冻结 evaluation contract 中展现并持续满足确定性证据约束与可追踪性属性，包括有效的 claim-evidence binding、allowed-evidence compliance、evidence-ID control 和结构性 missing-edge preservation；这些硬约束在所评估重复生成中保持稳定。但这些经验证的结构属性没有转化为经人工评估验证的总体回答质量优势，target coverage、语义边界判断及重复生成中的具体内容/证据选择仍有限或不稳定。对 EC 属性本身的支持不自动建立 `EC > NR/SP`。

该 framing 的贡献点是“可验证约束机制及其边界”，不是“EC overall better”。论文应把结构可靠性与感知质量之间的断裂作为结果本身，而不是隐去冲突层。

## 16. Readiness decision

四条证据链已完成对账：

```text
AUTOMATIC_EVIDENCE_CHAIN_RECONCILED = YES
STABILITY_CHAIN_RECONCILED = YES
HUMAN_EVALUATION_CHAIN_RECONCILED = YES
ACTION_AUDIT_CHAIN_RECONCILED = YES

SUPPORTED_CLAIMS_COUNT = 6
PARTIALLY_SUPPORTED_CLAIMS_COUNT = 3
NOT_SUPPORTED_CLAIMS_COUNT = 1
INCONCLUSIVE_CLAIMS_COUNT = 4

NEW_STATISTICAL_TESTS = 0
API_CALLS = 0
MODEL_OR_METHOD_MODIFICATIONS = 0

RESULT_SYNTHESIS_STATUS = COMPLETE_PENDING_GPT_REVIEW
COMPARATIVE_STRONGER_CLAIMS_REMOVED = YES
SUPPORTED_PROPERTY_VS_COMPARATIVE_ADVANTAGE_BOUNDARY_ADDED = YES
RELEVANCE_EXPLANATION_CONSTRUCT_SPLIT_FIXED = YES
BLOCKERS = NONE_FOR_GPT_MULTI_LAYER_RESULT_SYNTHESIS_V2_REVIEW
NEXT_READINESS = READY_FOR_GPT_MULTI_LAYER_RESULT_SYNTHESIS_V2_REVIEW_ONLY
```

本 readiness 不授权进入 thesis final conclusion，也不授权新增实验、重跑、post-hoc 统计或方法调整。
