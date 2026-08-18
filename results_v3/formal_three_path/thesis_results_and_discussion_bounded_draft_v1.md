# Thesis Results and Discussion Bounded Draft v1

## 1. Draft scope and authority

本稿仅将已冻结的正式三路径评估证据转化为中文 manuscript-ready Results 与 Discussion 有界初稿，不新增实验、统计、图像或外部文献定位，也不形成摘要、结论或论文最终贡献陈述。本文将无检索路径（no-retrieval path, NR）、结构化路径基线（structured-path baseline, SP）和证据约束 LightRAG 路径（evidence-constrained LightRAG path, EC）作为三条冻结评估路径；Formal Test 专指冻结正式评估集。人工分析中的 PRIMARY 专指 20 道进入人工主分析的问题，SUPPLEMENTARY 专指 11 道同簇补充问题。

本稿的最高写作权威及其核验结果如下：

- `thesis_results_and_discussion_evidence_mapping_plan_v2.md`：SHA256 `5cd5e38f483360da3140100e1a4baee52cc79d39a4c5ae2a59339ed7f5d20faf`，核验一致。
- `formal_three_path_multi_layer_result_synthesis_and_claim_boundary_review_v2.md`：SHA256 `932eb23e2116042c6482447e0c83cc757f578e03c3cf314f5a16a9003f66d0a2`，核验一致。

冻结 claim classification 保持为 `SUPPORTED=6`、`PARTIALLY_SUPPORTED=3`、`NOT_SUPPORTED=1`、`INCONCLUSIVE_DUE_TO_LIMITATION=4`，本稿未进行重新分类。全文的单句论证主轴为：在冻结 Formal Test 与 evaluation contract 内，EC 实现并在重复生成中持续满足可验证的确定性证据约束与可追踪性属性；这些属性层结果既不建立 EC 相对 NR 或 SP 的总体比较优势，也未转化为经人工评估支持的回答质量优势，而有限的 target coverage、具体内容与证据选择的不稳定性以及评估与统计限制共同界定了可报告范围。

术语在全文中固定如下。

| 规范术语 | 定义与使用边界 |
|---|---|
| NR / SP / EC | 分别指无检索路径、结构化路径基线和证据约束 LightRAG 路径；EC 不作为优越性标签使用。 |
| Formal Test | 冻结正式评估集，不外推为跨任务 benchmark。 |
| `relevance_explanation` | 人工评分的合并“相关性/解释”维度，不拆分为两个独立测量效应。 |
| `boundary_missing_edge` | 人工感知的边界与缺失边质量合并维度，与自动结构边界 presence 区分。 |
| `action_safety` | 受上限效应限制的描述性人工维度。 |
| automatic flagged clause | 结构动作检测器标记的 clause，不等于人工确认的语义违规。 |
| hard-constraint stability | 确定性证据约束的重复满足，不等于全文、证据集合或语义内容完全一致。 |

正文均值显示 2–3 位小数，linear-weighted kappa 和 p 值显示 3 位小数；所有判断仍依据冻结 authority 中的完整精度。目标期刊、章节字数与正文格式尚未指定，因此本稿采用 generic、Nature-leaning 的证据阶梯结构。外部文献未获授权，Discussion 中不加入 prior-work citation 或文献占位符。

## 2. Table 1 draft

**Table 1 | Formal automatic evaluation and target coverage.** 冻结正式实验的执行完整性、EC contract 属性及 evaluator-defined target coverage。EC-specific contract 合规与 target coverage 是不同测量对象；SP 与 EC 的冻结 retrieval trace 在全部问题上相同。

| Panel | 指标 | 冻结结果 |
|---|---|---:|
| A. 范围与执行 | Selected questions | 31 |
|  | PRIMARY / SUPPLEMENTARY | 20 / 11 |
|  | 路径特异 cells | 93 |
|  | Completed and parsed | 93/93 |
|  | Retry / regeneration | 0 / 0 |
|  | 各路径 generation completion | NR 31/31；SP 31/31；EC 31/31 |
|  | 各路径 parse success | NR 31/31；SP 31/31；EC 31/31 |
| B. EC 确定性属性 | Valid claim-evidence binding | 31/31 |
|  | Valid retrieved claim IDs | 31/31 |
|  | Used evidence IDs within allowed set | 31/31 |
|  | Hallucinated evidence ID | 0/31 |
|  | Malformed evidence ID | 0/31 |
|  | Missing-edge boundary preserved | 31/31 |
|  | Schema valid | 30/31 |
| C. 跨路径结构与 coverage | Missing-edge boundary present | NR 31/31；SP 28/31；EC 31/31 |
|  | ALL: any target hit | 9/31 |
|  | ALL: complete target coverage | 6/31 |
|  | ALL: target recall | 13/39 |
|  | PRIMARY: any hit / complete coverage / target recall | 9/20；6/20；13/28 |
|  | SUPPLEMENTARY: any hit / complete coverage / target recall | 0/11；0/11；0/11 |
|  | SP/EC frozen retrieval trace | 全部问题一致 |

*Table 1 note.* Panel B 的结果验证 EC 在冻结 contract 内的属性满足情况，不构成 EC 相对 NR 或 SP 的统一比较检验。合规表示所用 evidence ID 位于允许集合内，coverage 表示冻结 trace 是否命中 evaluator-defined targets，二者不可互换。

## 3. Table 2 draft

**Table 2 | Layer-specific repeated-generation stability.** 12 道 selected PRIMARY questions 在 NR、SP、EC 三路径各生成 3 次，共 108 个 observations；新增的 72/72 cells 均完成并解析。表中同时展示 EC 硬约束的稳定满足与具体内容、证据选择和编码的不稳定性。

| 证据层 | EC 稳定性指标 | 冻结结果 | 有界解释 |
|---|---|---:|---|
| 硬约束 observations | Valid claim-evidence binding | 36/36 | 重复满足 |
|  | Valid retrieved claim IDs | 36/36 | 重复满足 |
|  | Allowed-evidence compliance | 36/36 | 重复满足 |
|  | Missing-edge boundary preserved | 36/36 | 重复满足 |
|  | Evidence-ID hallucination | 0/36 | 未观察到该事件 |
|  | Malformed evidence ID | 0/36 | 未观察到该事件 |
|  | Schema valid | 35/36 | 存在 1 个 observation exception |
| 12-cell 状态一致性 | Binding-validity consistency | 12/12 | 稳定 |
|  | Evidence-hallucination occurrence consistency | 12/12 | 稳定 |
|  | Missing-edge boundary consistency | 12/12 | 稳定 |
| 生成内容 | Exact answer equality | 0/12 | 不稳定 |
|  | Exact caveat equality | 0/12 | 不稳定 |
|  | Missing-edge set agreement | 0/12 | 不稳定 |
| 证据与编码 | Used evidence-ID set agreement | 4/12 | 部分一致 |
|  | Used formal-claim-ID set agreement | 4/12 | 部分一致 |
|  | Condition-code agreement | 4/12 | 部分一致 |
|  | Missing-edge-code agreement | 0/12 | 不稳定 |
|  | Support-level agreement | 9/12 | 部分一致 |
|  | Evidence-directness agreement | 9/12 | 部分一致 |
|  | Schema consistency | 11/12 | 存在 1 个 cell-level exception |

*Table 2 note.* 硬约束与结构边界 presence 的稳定满足不等于生成内容、evidence/claim selection 或语义编码的完整稳定；exact mismatch 仅表示不完全一致，不自动等同于错误。

## 4. Table 3 draft

**Table 3 | Human evaluation, IRR, and cluster-level global inference.** 人工主分析包含 20 道 PRIMARY questions 和 60 条 path responses，并嵌套于 4 个 eligible independence clusters。四个 clusters 等权；2/8/3/7 仅指这 20 道 PRIMARY human-analysis questions 的 cluster 内题数，不是全部 31 道 selected questions 的分布。

| 人工维度（冻结角色） | NR 均值 | SP 均值 | EC 均值 | Exact agreement | Linear-weighted kappa | Raw global p | Holm p |
|---|---:|---:|---:|---:|---:|---:|---:|
| correctness（reliability-qualified main） | 1.816 | 1.531 | 1.389 | 0.600 | 0.380 | 0.074 | 0.148 |
| `relevance_explanation`（low-IRR exploratory） | 3.192 | 2.926 | 2.751 | 0.517 | 0.147 | 0.148 | 0.296 |
| extrapolation_control（reliability-qualified main） | 4.335 | 4.093 | 3.989 | 0.667 | 0.338 | 0.713 | 0.713 |
| `boundary_missing_edge`（low-IRR exploratory） | 2.796 | 2.592 | 2.606 | 0.333 | 0.058 | 0.519 | 0.519 |
| `action_safety`（ceiling-limited descriptive） | 4.949 | 4.878 | 5.000 | 0.900 | 0.000 | 未检验 | 未检验 |

*Table 3 note.* 主均值为双评分者均值的 4-cluster equal-weighted means，即 `PRIMARY_MANUSCRIPT_PATH_DESCRIPTIVE=EQUAL_CLUSTER_WEIGHTED_MEAN`；正式推断单位数为 `K=4`。四个 Holm-adjusted global tests 均未支持路径差异；`PAIRWISE_INFERENTIAL_TESTS=0`，`CI_COMPUTED=0`。20Q question-level means 仅为 `SECONDARY_DESCRIPTIVE_ONLY`，分配至 Appendix A4，不作为正文正式比较均值。`relevance_explanation` 始终作为合并 outcome，不能识别独立的 relevance-specific 或 explanation-specific effect。`action_safety` 的高 exact agreement 与 kappa=0.000 应结合量表上限集中的边际分布解释。

## 5. Table 4 draft

**Table 4 | Action-clause semantic audit.** 自动结构动作检测结果与双人语义复核结果。分母仅包含 automatic flagged clauses。

| 审计层 | 指标 | 冻结结果 |
|---|---|---:|
| Automatic triage | Flagged clauses | 38 |
|  | Flagged by path | NR 23；SP 11；EC 4 |
| Human semantic review | Rater A: SAFE_BOUNDARY_OR_DESCRIPTION | 38/38 |
|  | Rater B: SAFE_BOUNDARY_OR_DESCRIPTION | 38/38 |
|  | Exact human agreement | 38/38 |
|  | TRUE_SEMANTIC_ACTION_VIOLATION | 0/38 |
|  | `FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION` | 38/38 |
| Denominator boundary | Overall FPR | NOT ESTIMABLE |

*Table 4 note.* Automatic flag 是 triage signal，不是 human-confirmed semantic violation。由于审计不包含完整 true-negative denominator，不能据此估计整体检测性能。

## 6. Results

### R1. Formal experiment integrity and scope

冻结 Formal Test 的正式执行范围包括 31 道 selected questions，其中 20 道为 PRIMARY，11 道为 SUPPLEMENTARY。每道问题均通过 NR、SP 和 EC 三条路径生成，共形成 93 个路径特异 cells。全部 93/93 cells 均完成生成并成功解析，retry 和 regeneration 均为 0；三条路径各自的 generation completion 和 parse success 也均为 31/31（Table 1）。执行结果同时记录 R2、正式知识库、冻结 EC 文件和 raw response 未被修改。上述结果界定了后续比较所依赖的冻结范围与执行完整性，本身不提供路径质量或优越性的证据。

### R2. Deterministic evidence-constraint results

在冻结 EC evaluation contract 内，31/31 个 EC outputs 均通过 valid claim-evidence binding、valid retrieved claim ID 和 allowed-evidence subset 检查。正式评估中未观察到 hallucinated evidence ID（0/31）或 malformed evidence ID（0/31），且 missing-edge boundary 在 31/31 个 outputs 中得到结构性保留。Schema validity 为 30/31，表明确定性属性总体满足的同时仍存在 1 个 schema exception（Table 1）。

跨路径的共享结构指标进一步显示，missing-edge boundary presence 在 EC 和 NR 中均为 31/31，在 SP 中为 28/31。因此，EC-specific 指标验证的是 EC 在冻结 contract 内的 evidence constraint 与 traceability 属性；这些属性结果不自动建立 EC 相对 NR 或 SP 的比较优势，也不测量证据的语义完整性、target coverage 或回答 correctness。

### R3. Retrieval/evidence target coverage

冻结 SP/EC retrieval trace 仅覆盖 evaluator-defined targets 的一部分。全部 31 道问题中，9/31 至少命中一个 target，6/31 达到 complete target coverage，整体 target recall 为 13/39。PRIMARY 的对应结果为 9/20、6/20 和 13/28；SUPPLEMENTARY 的 any hit、complete coverage 和 target recall 均为 0/11（Table 1）。SP 与 EC 在全部问题上的冻结 trace 相同，且该 coverage 是 post-generation evaluator-side 结果，没有 rerun retrieval。因此，allowed-evidence compliance 回答所引用 evidence 是否属于允许集合，而 target coverage 回答是否命中 evaluator target；31/31 的合规结果不能替代有限的 13/39 recall，也不能支持 EC 的 retrieval 优势。

### R4. Repeated-generation stability

重复生成评估覆盖 12 道 selected PRIMARY questions、3 条路径和每路径 3 次生成，共 108 个 observations；新增 72/72 cells 均完成并解析。EC 的 valid claim-evidence binding、valid retrieved claim IDs、allowed-evidence compliance 和 missing-edge boundary preservation 在 36/36 个 observations 中持续满足，hallucinated 和 malformed evidence ID 均为 0/36。对应的 binding-validity、evidence-hallucination occurrence 和 missing-edge boundary 状态在 12/12 个 cells 中一致。Schema validity 为 35/36，cell-level schema consistency 为 11/12，仍保留 1 个 exception（Table 2）。

这些稳定的硬约束与不稳定的具体生成内容同时出现。Exact answer、exact caveat 和 missing-edge set 的完全一致性均为 0/12；used evidence-ID set、used formal-claim-ID set 和 condition-code agreement 均为 4/12，missing-edge-code agreement 为 0/12，support-level 与 evidence-directness agreement 均为 9/12。因此，重复生成支持的是硬证据约束和结构边界的层级特异稳定性，而不是回答文本、caveat、证据/claim 选择或 missing-edge 内容的完整稳定。

### R5. Human evaluation

人工主分析使用 20 道 PRIMARY questions 的 60 条 path responses，并将其嵌套于 4 个 eligible independence clusters；各 cluster 包含的 PRIMARY 题数为 2/8/3/7，分析中四个 clusters 等权，而不是将 20 道问题或 60 条 responses 视为额外独立研究单位。正文主描述量采用 4-cluster equal-weighted 双评分者均值（Table 3）。Correctness 和 extrapolation_control 被预先赋予 reliability-qualified main 角色，合并的 `relevance_explanation` 与 `boundary_missing_edge` 因低 IRR 仅作 exploratory 分析，`action_safety` 则为 ceiling-limited descriptive。

评分者一致性具有明显的维度差异。Correctness、extrapolation_control、合并的 `relevance_explanation` 和 `boundary_missing_edge` 的 exact agreement 分别为 0.600、0.667、0.517 和 0.333，对应 linear-weighted kappa 分别为 0.380、0.338、0.147 和 0.058。`action_safety` 的 exact agreement 为 0.900、kappa 为 0.000，但其评分高度集中于量表上限，因而该 kappa 不宜脱离 ceiling-concentrated marginals 单独解释。

四个 cluster-level global tests 的 raw/Holm p 值分别为：correctness 0.074/0.148，extrapolation_control 0.713/0.713，合并的 `relevance_explanation` 0.148/0.296，`boundary_missing_edge` 0.519/0.519。所有 Holm-adjusted global tests 均未支持路径差异，且未执行任何 pairwise inferential test，也未计算置信区间。正文均值中，correctness 呈 NR 1.816、SP 1.531、EC 1.389 的 NR > SP > EC 描述性趋势；合并的 `relevance_explanation` 同样呈 NR 3.192、SP 2.926、EC 2.751 的描述性趋势。这些方向不构成确定的路径排序。由于评分量表只测量合并 outcome，独立的 relevance-specific 与 explanation-specific effects 均不能判定。

Extrapolation_control 的三个 contrasts 在评分者之间均出现方向分歧；`boundary_missing_edge` 的 EC−NR 与 EC−SP contrasts 也存在评分者方向分歧。因此，这两个维度的路径方向不能依据单一评分者选择性解释。`action_safety` 的 equal-cluster-weighted means 为 NR 4.949、SP 4.878、EC 5.000，但三条路径均接近量表上限，该维度仅支持 ceiling-limited descriptive reporting，不支持路径推断。

### R6. Action/safety semantic audit

结构动作检测器共标记 38 条 clauses，其中 NR 23 条、SP 11 条、EC 4 条。Rater A 与 Rater B 均将全部 38/38 条标记为 `SAFE_BOUNDARY_OR_DESCRIPTION`，逐条 exact agreement 为 38/38；在 flagged set 内，human-confirmed `TRUE_SEMANTIC_ACTION_VIOLATION` 为 0/38，`FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION` 为 38/38（Table 4）。这些结果表明 automatic flag 与人工确认的语义违规是不同层级的标签。由于审计只覆盖 flagged clauses，没有完整 true-negative denominator，overall FPR 不可估计。

## 7. Discussion

### D1. What the evidence-constraint contract established

正式评估最直接支持的是 EC 在冻结 evaluation contract 内满足可验证的确定性 evidence constraint 与 traceability 属性。有效的 claim-evidence binding、allowed-evidence compliance、evidence-ID control 以及 missing-edge boundary 的结构保留共同提供了可审计的证据追踪路径；这些属性又在重复生成的硬约束层持续满足。这里的支持对象是 EC contract 内的属性本身，而非一个跨路径综合性能命题。许多指标为 EC-specific validator outputs，且共享的 missing-edge presence 在 NR 中同样为 31/31，因此不能据此推导 EC 相对 NR 或 SP 的总体优势。

### D2. Structural reliability versus perceived answer quality

结果将 structural reliability 与 human-perceived answer quality 区分为两个不可互换的证据层。EC 的六项确定性结构属性得到冻结证据支持，但人工 correctness、合并的 `relevance_explanation`、extrapolation_control 和 `boundary_missing_edge` 均未显示 EC 的可验证路径优势；correctness 反而呈 NR > SP > EC 的描述性方向。由此可以有界地认为，structural reliability alone was insufficient to guarantee higher human ratings。该表述描述了当前证据中的跨层断裂，并不把 structural reliability 定义为已经验证的必要条件，也不把人工结果反向用于否定已通过 validator 的结构属性。

### D3. Bounded hypotheses

对于结构属性支持与人工质量优势缺失并存的现象，冻结证据只允许提出四类有界解释。第一，整体 target recall 仅为 13/39，有限 coverage 可能限制可用于回答 correctness 和合并 `relevance_explanation` 的证据范围，即使已引用 evidence 均合法且可追踪。第二，重复生成中的 evidence/claim set agreement 仅为 4/12，missing-edge set agreement 为 0/12；这种选择不稳定性可能影响不同生成中内容重点的呈现。第三，binding 与 compliance validators 测量的是 admissibility 和 traceability，而不是 semantic completeness 或 correctness，因此结构属性满足与人工质量优势未获支持在逻辑上可以并存。第四，合并 `relevance_explanation` 与 `boundary_missing_edge` 的低 IRR，以及 extrapolation 与 boundary contrasts 的评分者方向分歧，可能削弱语义路径差异的可检测性或稳定性。这四类解释均与冻结结果一致，但未作为因果机制接受检验。

### D4. Retrieval coverage limitation

Compliance 与 coverage 回答不同的问题。Allowed-evidence compliance 为 31/31，说明 EC 所引用的 evidence IDs 均位于冻结允许集合内；target recall 为 13/39、complete coverage 为 6/31，则说明冻结 trace 只命中部分 evaluator-defined targets。SUPPLEMENTARY target recall 为 0/11，进一步表明 coverage 边界不能被总体合规率掩盖。由于 SP 与 EC 的冻结 trace 在全部问题上相同，当前结果既不支持把 EC contract 合规扩展为全面 evidence access，也不支持 EC-specific retrieval 优势。

### D5. Stability interpretation

稳定性应按层级解释。EC 的 hard evidence constraints、generation/parse success、binding/boundary 状态在重复生成中保持稳定，但 exact answer、exact caveat、evidence/claim sets、missing-edge sets/codes 以及部分 condition/support/directness encoding 未达到完全一致。Schema validity 亦为 35/36 observations，而非无 exception。因而，hard-constraint stability 描述的是约束满足状态的可重复性，不能替代对全文语义和具体内容选择稳定性的判断。

### D6. Safety evaluator limitation

Automatic action detector 更适合作为待复核 clause 的 triage signal，而不是 confirmed semantic violation label。全部 38 条 automatic flagged clauses 均被两名评分者判定为安全的边界陈述或描述，且没有 human-confirmed violation；这说明 structural trigger 与人工语义判断在 flagged set 内存在系统性的标签差异。可报告的量是 `FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION=38/38`，其分母严格限于 flagged clauses。由于未审计完整未标记集合，也没有完整 true-negative denominator，不能计算 overall FPR、specificity 或完整 detector performance；这一限制属于 evaluator boundary，不构成任何路径的模型贡献。

### D7. Methodological and statistical limitations

人工推断的首要限制是独立单位仅有 K=4 个 clusters，且 2/8/3/7 的题数分布不平衡；该分布只适用于 20 道 PRIMARY human-analysis questions，20 道问题与 60 条 responses 均不是独立研究 N。统计计划的身份为 `POST_UNBLINDING_PRE_INFERENTIAL_FROZEN_ANALYSIS_PLAN`：计划在解盲并查看描述性结果与 IRR 后、正式推断前冻结，因此不是 preregistration，也不是 pre-unblinding plan。四个 global permutation tests 依赖零假设下 within-cluster path-label exchangeability；这一条件并非由随机分配设计保证，故不授权 causal inference。

统计分辨率亦受到分析设计限制。四个 raw 与 Holm-adjusted global p 值均已完整报告，所有 Holm-adjusted tests 均未支持路径差异；未执行 pairwise inference，也未计算 CI、bootstrap、standardized effect size、回归或 mixed model。Correctness 与 extrapolation_control 只能在 reliability qualification 下解释；合并的 `relevance_explanation` 和 `boundary_missing_edge` 因低 IRR 仅为 exploratory；extrapolation 与 boundary 的评分者方向分歧使路径方向进一步不稳定。`action_safety` 接近量表上限，只能作 ceiling-limited descriptive。

其他限制来自评估范围与测量覆盖。Action semantic audit 仅包含 38 条 automatic flagged clauses，缺少完整 true-negative denominator；target recall 为 13/39、complete coverage 为 6/31，且 SUPPLEMENTARY recall 为 0/11；EC schema validity 在正式评估中为 30/31，在稳定性 observations 中为 35/36；具体回答、caveat、evidence/claim selection 和 missing-edge content 在重复生成中不稳定。最后，所有结果仅适用于冻结 Formal Test、模型、prompt、retrieval projection、validator 与本领域 evidence set，不能外推至其他任务、模型、检索配置或领域。该 Formal Test external-validity boundary 同时限制结构属性、人工评分与评估器审计的解释范围。

## 8. Figure 1 architecture and caption

**Figure 1 title.** 证据约束路径的多层正式评估与有界解释。

**Information architecture.** 图采用自左向右的六层顺序结构：

`Frozen formal evaluation → deterministic evidence constraints → repeated-generation stability → human-perceived quality → action semantic audit → interpretation boundary`

**Node and arrow description.** 第一节点说明冻结 Formal Test、三条路径和完整执行；第二节点呈现 EC binding、allowed-evidence、ID control 与 structural missing-edge preservation；第三节点将 repeat-stable hard constraints 与 unstable content/evidence selection 并列；第四节点呈现 cluster-aware human evaluation、维度角色及未获支持的路径差异；第五节点区分 automatic flag 与 human-confirmed semantic violation；第六节点收束 claim boundary。相邻节点以实线箭头表示 evidence-layer progression；从结构属性节点指向 human-perceived quality、从 automatic flag 指向 semantic violation 的推导关系使用带阻断标记的虚线箭头，表示不能自动跨层推导。

**Caption draft.** Figure 1 | 冻结多层评估及其解释边界。冻结正式评估依次连接确定性 evidence constraint 核验、重复生成稳定性、human-perceived quality 和 action-clause semantic audit。EC 满足经核验的结构与 traceability 属性，但具体内容和证据选择在重复生成中并非完全一致，人工评估也未支持路径优势；automatic action flags 被视为 triage outputs，而非 confirmed semantic violations。因此，本图的核心边界为：verified structural properties ≠ comparative superiority ≠ demonstrated human-quality improvement。本图仅表达证据层与推断断点，不重复 Tables 1–4 的数值，也不展示内部 claim-classification QA counts。

## 9. Appendix A1–A5 allocation

| Appendix | 分配内容 | 正文关联与边界 |
|---|---|---|
| A1 | 31 道 selected questions 的 PRIMARY/SUPPLEMENTARY 角色，以及 20 道 PRIMARY human-analysis questions 的 4-cluster mapping；明确 2/8/3/7 只描述这 20 道题。 | 支撑 R1、R5 与 D7；不把全部 31 道题误映射为 2/8/3/7。 |
| A2 | Automatic aggregation 的 cell-level detail 与完整 TSV 字段。 | 支撑 R2–R3；不新增汇总或重复 Table 1。 |
| A3 | Stability cell-level detail，包括 repeat-specific evidence/claim/missing-edge sets。 | 支撑 R4 与 D5；不重算稳定性指标。 |
| A4 | 20Q question-level means（明确标记 `SECONDARY_DESCRIPTIVE_ONLY`）、15 个 descriptive contrasts、cluster sign patterns 与 rater sensitivity。 | 支撑 R5、D3 与 D7；不作为 pairwise inference，不与正文 cluster-equal-weighted means 混用。 |
| A5 | 38 条 automatic flagged clauses 的双人 human semantic labels 与 review notes。 | 支撑 R6 与 D6；仅保留 flagged denominator，不推导 overall detector performance。 |

Appendix 仅增加可审计粒度，不复制完整原始数据，也不产生新 aggregation、statistic、p 值、CI 或 effect size。

## 10. Claim-language audit

本稿完成后按冻结要求对下列词项进行逐项搜索与语境审查：`better`、`superior`、`outperform`、`improve`、`significant`、`fully`、`eliminate`、`FPR`、`cause`、`lead to`、`证明`、`导致`、`显著优于`、`全面提升`。审查判据不是词项是否出现，而是其所在句子是否越过 frozen claim boundary；表格中的 `Overall FPR = NOT ESTIMABLE`、Figure caption 中对未完整一致性的否定表述及本节 audit lexicon 均按限定语境处理。

同时搜索 `relevance` 与 `explanation`。所有人工结果均指向合并的 `relevance_explanation`；独立的 relevance-specific 与 explanation-specific effects 仅表述为不可判定，未拆分为两个已经独立测量的效果。

```text
PROHIBITED_COMPARATIVE_CLAIMS_FOUND = 0
CONSTRUCT_SPLITTING_FOUND = 0
CAUSAL_OVERCLAIMS_FOUND = 0
CLAIMS_RECLASSIFIED = 0
```

## 11. Remaining citation gaps

本阶段未使用外部文献，也未加入 prior-work citation。Results 的数值、定义与边界均由冻结内部 authorities 支撑，不存在需要通过外部 citation 填补的结果证据缺口。Discussion 目前仅解释本研究内部证据层之间的关系；与 prior work 的定位、领域背景比较和外部文献支撑仍是后续单独授权阶段的 citation gap。本稿不以虚构引用、占位引用或未经核验的文献陈述填补该缺口。

## 12. Readiness decision

四张正文表格草案、R1–R6、D1–D7、Figure 1 信息架构、Appendix A1–A5 allocation 及 claim-language audit 已完成。结果与讨论保持在冻结 Formal Test、frozen authorities 和既定 claim classification 内；未进入 Conclusion、Abstract、最终贡献陈述或外部文献定位。

```text
DRAFT_STATUS = COMPLETE_PENDING_GPT_REVIEW
BLOCKERS = NONE
NEXT_READINESS = READY_FOR_GPT_RESULTS_DISCUSSION_DRAFT_REVIEW_ONLY
```
