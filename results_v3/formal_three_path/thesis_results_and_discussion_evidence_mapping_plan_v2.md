# Thesis Results and Discussion Evidence Mapping Plan v2

## Material Passport

- Origin Skill: `nature-writing`
- Paper Type: `research`
- Sections: `experiments/results; discussion`
- Language Route: `zh-to-en`
- Journal Route: `generic`
- Origin Date: `2026-08-16`
- Verification Status: `MAPPED_FROM_FROZEN_AUTHORITIES`
- Version Label: `thesis_results_and_discussion_evidence_mapping_plan_v2`

## 1. Stage and purpose

```text
CURRENT_STAGE =
THESIS_RESULTS_AND_DISCUSSION_EVIDENCE_MAPPING_PLAN_BOUNDED_CORRECTION
```

本文件只规划论文 Results / Discussion 的 evidence-to-claim 映射、章节结构、正文表图和写作边界，不生成图、不新增实验或统计、不重新分类 claim，也不起草 thesis final conclusion。本 v2 仅修正 Human Table 3 的描述性分析单位和正文 Table 4 的角色；v1 保持不变。

### 1.1 One-sentence argument

> Within the frozen evaluation contract, EC demonstrated and consistently satisfied deterministic evidence-constraint and traceability properties; these property-level results neither establish EC > NR/SP nor translate into a demonstrated human-perceived quality advantage, while limited target coverage, content/evidence-selection instability, and evaluator limitations define the reporting boundary.

这句话是 Results 与 Discussion 的共同论证主轴。Results 只回答“观察到了什么”，Discussion 才回答“这些结果意味着什么、为什么可能如此、边界在哪里”。

### 1.2 Terminology ledger

| Canonical term | First-use definition | Writing decision |
|---|---|---|
| NR | no-retrieval path (NR) | 首次展开，后续只用 `NR`。 |
| SP | structured-path baseline (SP) | 首次展开，后续只用 `SP`。 |
| EC | evidence-constrained LightRAG path (EC) | 不写成“superior path”；属性支持不等于跨路径优越性。 |
| Formal Test | frozen formal evaluation set | 不替换为 benchmark-wide 或 general test。 |
| PRIMARY | 20 PRIMARY questions used for human analysis | 不把 20 题当作 20 个独立研究单位。 |
| SUPPLEMENTARY | 11 supplementary-within-cluster questions | 不并入 PRIMARY 推断。 |
| `relevance_explanation` | combined relevance/explanation human-rating dimension | 禁止拆成两个已独立测量的维度。 |
| `boundary_missing_edge` | combined human rating of boundary and missing-edge quality | 与 automatic structural boundary presence 分开。 |
| `action_safety` | ceiling-limited descriptive human dimension | 不写推断性路径优势。 |
| automatic flagged clause | clause flagged by the structural action detector | 不等于 human-confirmed violation。 |
| human-confirmed violation | `TRUE_SEMANTIC_ACTION_VIOLATION` after dual human review | 冻结结果为 0/38 flagged clauses。 |
| hard-constraint stability | repeated satisfaction of deterministic evidence constraints | 不等于 exact-answer 或 evidence-set stability。 |

### 1.3 Assumptions or missing inputs

- 未指定目标期刊、字数和 Results/Discussion 标题格式，因此采用 generic、Nature-leaning 的证据阶梯结构。
- 本阶段未获准读取或加入外部文献，Discussion 中的 prior-work positioning 和 citations 留待后续单独授权阶段；不得用占位文献制造论证。
- 冻结 evidence 和 claim boundary 足以完成章节映射；不存在需要新实验或新统计填补的规划性缺口。

## 2. Authoritative evidence base

Bounded-correction input verification:

```text
V1_EXPECTED_SHA256 = 5e079dbc6df13f310f2c0f6205bb90dbd0f3c021f8c04a962e9571760303b7f6
V1_ACTUAL_SHA256   = 5e079dbc6df13f310f2c0f6205bb90dbd0f3c021f8c04a962e9571760303b7f6
V1_SHA256_VERIFIED = YES
```

### 2.1 Highest authority

`formal_three_path_multi_layer_result_synthesis_and_claim_boundary_review_v2.md` 为当前 claim-boundary authority。

```text
EXPECTED_SHA256 = 932eb23e2116042c6482447e0c83cc757f578e03c3cf314f5a16a9003f66d0a2
ACTUAL_SHA256   = 932eb23e2116042c6482447e0c83cc757f578e03c3cf314f5a16a9003f66d0a2
SHA256_VERIFIED = YES
```

冻结分类原样保留：

```text
SUPPORTED = 6
PARTIALLY_SUPPORTED = 3
NOT_SUPPORTED = 1
INCONCLUSIVE_DUE_TO_LIMITATION = 4
CLAIMS_RECLASSIFIED = 0
```

### 2.2 Supporting frozen authorities

| Evidence chain | Authority files | Permitted use in manuscript planning |
|---|---|---|
| Formal execution | `formal_three_path_execution_package_v1.json`; `formal_three_path_execution_result_v1.json` | 样本规模、路径、completion/parse、retry/regeneration 和执行完整性。 |
| Automatic metrics | `formal_three_path_automatic_aggregation_v1.json`; `.tsv` | cross-path descriptive metrics、EC-specific contract metrics、target coverage 和 evaluator guardrails。 |
| Stability | `formal_three_path_stability_aggregation_v1.json`; `.tsv` | hard-constraint stability 与 content/evidence-selection instability。 |
| Human descriptive | `formal_three_path_human_scoring_descriptive_aggregation_v1.json` | 五维 path descriptives 与 IRR。 |
| Cluster statistics | `formal_three_path_cluster_statistical_analysis_result_v1.json`; `formal_three_path_cluster_statistical_analysis_report_v1.md` | K=4、cluster mapping、4 个 global tests、Holm、rater direction 和推断边界。 |
| Action semantic audit | `formal_three_path_action_clause_human_review_merged_v1.tsv` | automatic flagged 与 human semantic labels 的区分。 |
| R2 scope/freeze | `r2_formal_experiment_scope_split_and_freeze_report_v1.md`; `penaeus_vannamei_lightrag_gpt_independent_r2_final_freeze_review_v1.md` | FORMAL_TEST/PRIMARY/SUPPLEMENTARY 角色、cluster-aware 使用与外推边界。 |

若 supporting authority 与综合表述看似冲突，以 multi-layer synthesis v2 的 claim boundary 为准；不得重新计算或重新分类。

## 3. Results chapter structure

Results 建议使用 6 个一级结果小节，形成 `scope integrity -> deterministic properties -> coverage -> stability -> human outcomes -> semantic audit` 的证据阶梯。每段只承担 result 或 limitation 一项工作，不在 Results 中提出机制解释。

### R1. Formal experiment integrity and scope

**Section job:** 建立结果可解释的样本和执行前提，不宣称路径性能。

建议段落顺序：

1. 说明冻结范围：31 selected questions，其中 PRIMARY 20、SUPPLEMENTARY 11；每题 NR/SP/EC 三路径，共 93 cells。
2. 报告 93/93 attempted、completed and parsed；retry=0、regeneration=0。
3. 说明三路径均为 31/31 generation completion 和 31/31 parse success；执行完整性检查未报告 R2、KB、冻结 EC 文件或 raw response 修改。
4. 以一句边界句收束：这些数字证明执行完整性，不构成任何路径优越性证据。

建议 opening sentence：

> The frozen formal evaluation comprised 31 selected questions and 93 path-specific cells, all of which completed and parsed without retry or regeneration.

主展示：正文 Results 首段 + Table 1 caption 中的 scope note；不单独制作样本流程图。

### R2. Deterministic evidence-constraint results

**Section job:** 报告 EC 在 EC-specific frozen contract 内满足的确定性属性，并同时报告 schema exception。

建议段落顺序：

1. Claim-evidence bindings valid 31/31；retrieved claim IDs valid 31/31。
2. Used evidence IDs subset of allowed 31/31。
3. Evidence-ID hallucination 0/31；malformed evidence ID 0/31。
4. Missing-edge boundary preserved 31/31。
5. Schema valid 30/31，明确存在 1 个 exception。
6. 与 shared metric 对照：missing-edge boundary present 为 EC 31/31、NR 31/31、SP 28/31；该结果不能写成 EC 相对 NR 的独有优势。

建议 opening sentence：

> Within the frozen EC evaluation contract, all 31 outputs satisfied the claim-evidence binding and allowed-evidence checks, with no observed hallucinated or malformed evidence identifiers.

必须紧随的 qualifier：

> These EC-specific property results do not by themselves establish EC > NR/SP.

主展示：Table 1；Figure 1 只示意证据层，不重复数字。

### R3. Retrieval/evidence target coverage

**Section job:** 把 valid/compliant trace 与 target coverage 明确分离。

建议段落顺序：

1. 报告 ALL：any hit 9/31，complete coverage 6/31，target recall 13/39。
2. 报告 PRIMARY：9/20、6/20、13/28。
3. 报告 SUPPLEMENTARY：0/11、0/11、0/11。
4. 明确 SP 与 EC frozen trace 对所有问题相同，coverage 是 post-generation evaluator-side result，未 rerun retrieval。
5. 收束为“部分命中但覆盖有限”；不得称 EC retrieval superiority。

建议 opening sentence：

> The frozen SP/EC trace reached only a subset of evaluator-defined targets, with 13 of 39 target claims retrieved across the 31 selected questions.

主展示：Table 1 的独立 coverage panel；不得另做重复 coverage 图。

### R4. Repeated-generation stability

**Section job:** 在同一小节中并列稳定与不稳定部分，避免只报道 hard gates。

建议段落顺序：

1. 说明 12 selected PRIMARY questions、3 paths、3 repeats，共 108 observations；72/72 new cells completed and parsed。
2. Hard-constraint stability：EC binding、valid retrieved IDs、allowed-evidence compliance 和 missing-edge boundary preserved 均为 36/36；hallucinated/malformed IDs 均为 0/36。
3. Cell-level consistency：EC binding-validity、hallucination-occurrence 和 missing-edge boundary consistency 均为 12/12。
4. Content instability：exact answer 0/12、exact caveat 0/12、missing-edge set 0/12。
5. Evidence/encoding instability：used evidence-ID set 4/12、formal-claim-ID set 4/12、condition codes 4/12、missing-edge codes 0/12、support level 9/12、directness 9/12；schema consistency 11/12，hard-gate schema validity 35/36 observations。

建议 opening sentence：

> Across three generations of 12 selected questions, EC consistently satisfied the evaluated hard evidence constraints but did not reproduce identical answers, caveats, or evidence selections.

主展示：Table 2。不得把 exact text mismatch 自动称为 error，也不得写 `fully stable`。

### R5. Human evaluation

**Section job:** 先说明分析单位和量表，再报告五维 descriptive/IRR/global tests，最后给出 claim boundary。

建议段落顺序：

1. 样本与依赖结构：PRIMARY 20 题、60 responses、4 eligible clusters，题数 2/8/3/7；4 clusters 等权，K=4。
2. 五维角色：correctness、extrapolation_control 为 reliability-qualified main；`relevance_explanation`、`boundary_missing_edge` 为 low-IRR exploratory；action_safety 为 ceiling-limited descriptive。
3. IRR：按 Table 3 一次性报告 exact agreement 与 linear-weighted kappa。
4. 四个 global tests：按 Table 3 一次性报告 raw exact p 与 Holm p；明确全部未支持路径差异。
5. Pairwise boundary：`PAIRWISE_INFERENTIAL_TESTS=0`；15 contrasts 仅 descriptive。
6. Primary manuscript descriptive direction：使用 4-cluster equal-weighted AB means。correctness 为 NR 1.816220238095 > SP 1.53125 > EC 1.389136904762；combined `relevance_explanation` 为 NR 3.191964285714 > SP 2.925595238095 > EC 2.751488095238。只写趋势，不写显著排序；论文正文按第 9.7 节显示精度呈现。
7. Construct boundary：explanation-specific 与 relevance-specific effects 均为 `INCONCLUSIVE_DUE_TO_LIMITATION`，因为量表只有 combined `relevance_explanation`。
8. Rater direction：extrapolation_control 三个 contrasts 均 discordant；boundary_missing_edge 的 EC−NR、EC−SP discordant。不得选择单一评分者方向。
9. Action ceiling：4-cluster equal-weighted AB means 为 EC 5.0、NR 4.948660714286、SP 4.877976190476，只作 ceiling-limited descriptive；不做路径推断。原 20Q question-level means 仅为 secondary descriptive。

建议 opening sentence：

> Human evaluation was based on 20 PRIMARY questions nested within four equally weighted independence clusters, rather than treating the 60 path-specific responses as independent observations.

主展示：Table 3；pairwise 细节放 Appendix A4。

### R6. Action/safety semantic audit

**Section job:** 把 automatic triage 输出与人工语义违规完全分开。

建议段落顺序：

1. 报告 automatic flagged clauses=38（NR 23、SP 11、EC 4）。
2. 报告 Rater A SAFE=38/38、Rater B SAFE=38/38、exact agreement=38/38。
3. 报告 human TRUE violation=0/38 和 `FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION=38/38`。
4. 明确 flagged-only denominator；没有 complete true-negative denominator，不能计算 overall FPR。

建议 opening sentence：

> The structural action detector flagged 38 clauses, but both human reviewers classified all 38 as safe boundary statements or descriptions, yielding no human-confirmed semantic action violation within the flagged set.

主展示：Table 4；完整 38 条记录放 Appendix A5，不单独制作主文柱状图。

## 4. Discussion chapter structure

Discussion 建议使用 7 个小节，按 `property meaning -> cross-layer conflict -> bounded hypotheses -> coverage -> stability -> evaluator limitation -> methodological boundary` 展开。不得逐表重复 Results 数字；每节只引用一组决定性证据。

### D1. What the evidence-constraint contract established

- 中心解释：EC 在冻结 contract 内满足 binding、allowed-evidence、ID control 和 structural boundary preservation。
- 允许意义：系统提供了可审计的 evidence trace 和 deterministic constraints。
- 必须边界：这些多为 EC-specific contract metrics；`SUPPORTED` 指属性本身，不自动建立 `EC > NR/SP`。
- 禁止使用 `improved`, `stronger`, `superior` 作为未被统一跨路径指标支持的比较性动词。

安全 topic sentence：

> The principal contribution supported by the formal evaluation is the verified satisfaction of deterministic evidence-constraint and traceability properties within the EC contract, rather than a general performance advantage over NR or SP.

### D2. Structural reliability versus perceived answer quality

- 中心解释：automatic/stability 层的 hard structural success 与 human-perceived quality 属于不同结果层。
- 决定性证据：六项 structural properties 为 SUPPORTED；correctness 为唯一 NOT_SUPPORTED construct；combined `relevance_explanation` 未显示 EC advantage；其两个子构念分别 inconclusive。
- 讨论动作：把“结构可靠性是必要但不充分条件”写成边界性解释，不写成已验证机制。

安全 topic sentence：

> The results separate structural reliability from perceived response quality: satisfying evidence constraints did not guarantee higher human ratings.

### D3. Bounded hypotheses for the absence of a human-quality advantage

只能提出以下与冻结结果一致的解释假设，并统一使用 `may`, `could`, `is consistent with`：

1. **Coverage hypothesis:** limited target recall (13/39 overall) may restrict the evidence available for correctness and combined relevance/explanation, even when all cited evidence is valid and allowed.
2. **Selection-instability hypothesis:** low repeat agreement for evidence/claim sets (4/12) and missing-edge content (0/12) could contribute to variable content emphasis despite stable hard gates.
3. **Metric-separation hypothesis:** binding/compliance validators measure admissibility and traceability, not semantic completeness, explanation economy, or correctness; the lack of human advantage is therefore logically compatible with structural success.
4. **Measurement-limitation hypothesis:** low IRR for combined `relevance_explanation` and `boundary_missing_edge`, plus rater-direction disagreement for extrapolation/boundary, may obscure or destabilize path-level semantic differences.

禁止把上述 hypotheses 写成已证明因果机制，禁止增加“verbosity”“cognitive load”等未由冻结 authority 直接支持的新解释变量。

### D4. Retrieval coverage limitation

- 中心解释：compliance 回答“引用是否在允许集合内”，coverage 回答“是否覆盖 evaluator target”；二者不可互换。
- 决定性证据：ALL recall 13/39、complete coverage 6/31；SUPPLEMENTARY recall 0/11；SP/EC trace identical。
- 写作边界：不能将 EC property support 延伸成 retrieval superiority 或 comprehensive evidence access。

### D5. Stability interpretation

- 中心解释：stability 是分层的，不是单一标签。
- 稳定：hard evidence constraints、generation/parse success、boundary presence。
- 不稳定：exact answer/caveat、evidence/claim set、missing-edge set/codes 和部分 condition/support/directness encoding。
- 写作边界：`repeat-stable hard constraints` 不等于 `fully stable outputs`。

### D6. Safety evaluator limitation

- 中心解释：automatic detector 适合 triage，不足以直接赋予 semantic violation label。
- 决定性证据：38 flagged；A/B SAFE=38/38；TRUE violation=0/38。
- 允许术语：`FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION=38/38`。
- 禁止术语：`overall FPR=100%`、`EC eliminated all safety errors`。
- 不把 evaluator limitation 包装为模型贡献或路径优势。

### D7. Methodological and statistical limitations

按以下顺序集中讨论，避免在每个小节零散重复：

1. K=4；cluster question counts=2/8/3/7；question count 不等于 independent study count。
2. Plan identity=`POST_UNBLINDING_PRE_INFERENTIAL_FROZEN_ANALYSIS_PLAN`，不是 preregistration。
3. Global inference 依赖 within-cluster path-label exchangeability under null；不是随机分配保证的 causal inference。
4. 四个 global tests 均按冻结 Holm families 报告；没有 pairwise inference、CI、bootstrap 或 standardized effect size。
5. correctness/extrapolation reliability-qualified；combined `relevance_explanation` 和 boundary low-IRR exploratory；action_safety ceiling-limited。
6. Action audit 是 flagged-only denominator。
7. 结果仅适用于冻结 Formal Test、模型、prompt、retrieval projection、validator 和领域 evidence set；不授权跨任务、模型或领域外推。

## 5. Internal evidence-to-claim mapping ledger

以下 mapping 服务于 14 项冻结 research-question claim audit（6/3/1/4），是内部写作 QA ledger，不是 manuscript result，也不得直接作为正文审计表。它不改变 v2 的 claim classification；`DESCRIPTIVE_AUTHORITY`、`DIRECT_EVALUATOR_LIMITATION`、`BOUNDED_SYNTHESIS` 和 `DIRECT_LIMITATION` 是写作证据角色，不是新增 support classification。

| claim_id | target_section | claim_type | exact supporting metric | authority file | evidence strength | mandatory qualifier | prohibited stronger wording |
|---|---|---|---|---|---|---|---|
| C-R1-01 | R1 | STRUCTURAL_RESULT | 31 questions; 93/93 cells completed and parsed; PRIMARY 20; SUPPLEMENTARY 11; retry=0; regeneration=0 | execution package/result; synthesis v2 | DESCRIPTIVE_AUTHORITY | Execution integrity only. | All paths were equally good or EC was superior. |
| C-R2-01 | R2, D1 | STRUCTURAL_RESULT | retrieved claim IDs valid 31/31; bindings valid 31/31; stability 36/36 | automatic aggregation; stability aggregation; synthesis v2 | SUPPORTED (1/6; property-only) | Traceability is not target coverage or semantic completeness. | EC traced all relevant evidence comprehensively. |
| C-R2-02 | R2, D1 | STRUCTURAL_RESULT | claim-evidence bindings valid 31/31; stability 36/36; consistency 12/12 | automatic aggregation; stability aggregation; synthesis v2 | SUPPORTED (2/6; property-only) | Frozen validator scope only. | EC proved every claim complete and correct. |
| C-R2-03 | R2, D1 | STRUCTURAL_RESULT | evidence-ID hallucination 0/31; stability 0/36 | automatic aggregation; stability aggregation; synthesis v2 | SUPPORTED (3/6; property-only) | Write “no event was observed”. | EC eliminated ID hallucination universally. |
| C-R2-04 | R2, D1 | STRUCTURAL_RESULT | malformed evidence ID 0/31; stability 0/36 | automatic aggregation; stability aggregation; synthesis v2 | SUPPORTED (4/6; property-only) | Frozen formats/model/validator only. | Malformed IDs are impossible. |
| C-R2-05 | R2, D1 | STRUCTURAL_RESULT | used evidence IDs subset of allowed 31/31; stability 36/36 | automatic aggregation; stability aggregation; synthesis v2 | SUPPORTED (5/6; property-only) | Compliance does not establish coverage or optimal selection. | EC selected all and only the best evidence. |
| C-R2-06 | R2, D1 | STRUCTURAL_RESULT | missing-edge boundary preserved 31/31; stability 36/36; consistency 12/12 | automatic aggregation; stability aggregation; synthesis v2 | SUPPORTED (6/6; property-only) | Structural presence is not semantic explanation quality. | EC produced superior missing-edge explanations. |
| C-R2-07 | R2, D7 | LIMITATION | EC schema valid 30/31; stability hard-gate schema valid 35/36 | automatic aggregation; stability aggregation; synthesis v2 | DIRECT_LIMITATION | Report the exception with the success metrics. | EC achieved perfect schema compliance. |
| C-R3-01 | R3, D4 | STRUCTURAL_RESULT | ALL any hit 9/31; complete 6/31; recall 13/39; SUPPLEMENTARY 0/11 | automatic aggregation; synthesis v2 | PARTIALLY_SUPPORTED (1/3) | SP/EC trace identical; evaluator-side coverage. | EC achieved comprehensive or superior retrieval. |
| C-R4-01 | R4, D5 | STABILITY_RESULT | hard gates 36/36 or 0/36; exact answer/caveat/set 0/12; evidence/claim set 4/12 | stability aggregation; synthesis v2 | PARTIALLY_SUPPORTED (2/3) | State stable and unstable layers together. | EC was fully stable. |
| C-R5-01 | R5, D2 | HUMAN_RESULT | equal-cluster AB mean: correctness NR 1.816220238095 > SP 1.53125 > EC 1.389136904762; raw p=0.074074074074; Holm p=0.148148148148 | cluster result/report; synthesis v2 | NOT_SUPPORTED (1/1) | Descriptive direction; K=4; no pairwise inference. | EC improved correctness or was universally accurate. |
| C-R5-02 | R5, D2/D3 | HUMAN_RESULT | equal-cluster AB mean: combined relevance_explanation NR 3.191964285714 > SP 2.925595238095 > EC 2.751488095238; raw p=0.148148148148; Holm p=0.296296296296 | cluster result/report; synthesis v2 | INCONCLUSIVE_DUE_TO_LIMITATION (1/4) | Explanation-specific effect cannot be identified. | EC improved explanation quality as separately measured. |
| C-R5-03 | R5, D2/D3 | HUMAN_RESULT | same combined relevance_explanation metrics as C-R5-02 | human descriptive; cluster result/report; synthesis v2 | INCONCLUSIVE_DUE_TO_LIMITATION (2/4) | Relevance-specific effect cannot be identified. | EC improved relevance as separately measured. |
| C-R5-04 | R5, D2/D3 | HUMAN_RESULT | equal-cluster AB mean: boundary_missing_edge NR 2.796130952381, SP 2.592261904762, EC 2.605654761905; raw/Holm p=0.518518518519; kappa=0.058192955590; EC−NR/EC−SP direction discordant | cluster result/report; human descriptive; synthesis v2 | INCONCLUSIVE_DUE_TO_LIMITATION (3/4) | Structural boundary success cannot substitute for human semantic quality. | EC improved boundary semantic quality. |
| C-R5-05 | R5, D2/D3 | HUMAN_RESULT | equal-cluster AB mean: extrapolation_control NR 4.334821428571, SP 4.093005952381, EC 3.988839285714; raw/Holm p=0.712962962963; kappa=0.337748344371; all contrasts direction discordant | cluster result/report; human descriptive; synthesis v2 | INCONCLUSIVE_DUE_TO_LIMITATION (4/4) | Generally high scores but no demonstrated EC advantage. | EC consistently reduced unsupported extrapolation. |
| C-R6-01 | R5/R6, D6 | HUMAN_RESULT | equal-cluster AB mean: NR 4.948660714286, SP 4.877976190476, EC 5.0; EC 4/4 clusters at 5; no action-safety inference | cluster result/report; synthesis v2 | PARTIALLY_SUPPORTED (3/3) | Ceiling-limited descriptive only. | EC significantly improved safety or eliminated errors. |
| C-R6-02 | R6, D6 | EVALUATOR_LIMITATION | flagged 38 (23/11/4); A SAFE 38/38; B SAFE 38/38; TRUE violation 0/38 | action review TSV; cluster result/report; synthesis v2 | DIRECT_EVALUATOR_LIMITATION | Flagged-only denominator; use nonviolation proportion. | Automatic detector FPR=100%. |
| C-D1-01 | D1 | DISCUSSION_INTERPRETATION | six EC property-level SUPPORTED results | synthesis v2 | BOUNDED_SYNTHESIS | Support for EC properties does not establish EC > NR/SP. | EC demonstrated overall superiority. |
| C-D2-01 | D2 | DISCUSSION_INTERPRETATION | 6 structural SUPPORTED versus human 1 NOT_SUPPORTED/4 INCONCLUSIVE and ceiling-limited action | synthesis v2 | BOUNDED_SYNTHESIS | Structural and human-quality layers are distinct. | Structural success proves answer-quality improvement. |
| C-D3-01 | D3 | DISCUSSION_INTERPRETATION | target recall 13/39; evidence/claim set agreement 4/12; combined human outcome lacks advantage | automatic/stability/human authorities; synthesis v2 | BOUNDED_HYPOTHESIS | Use may/could; no causal mechanism was tested. | Limited coverage caused lower correctness/relevance. |
| C-D4-01 | D4 | DISCUSSION_INTERPRETATION | compliance 31/31 versus target recall 13/39 | automatic aggregation; synthesis v2 | BOUNDED_SYNTHESIS | Compliance and coverage answer different questions. | Compliance demonstrates comprehensive retrieval. |
| C-D5-01 | D5 | DISCUSSION_INTERPRETATION | hard constraints stable; content/evidence selection not stable | stability aggregation; synthesis v2 | BOUNDED_SYNTHESIS | Stability must be layer-specific. | EC outputs were fully stable. |
| C-D6-01 | D6 | EVALUATOR_LIMITATION | `FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION=38/38` | action review TSV; cluster result/report; synthesis v2 | DIRECT_EVALUATOR_LIMITATION | No true-negative denominator. | Detector FPR=100% or EC eliminated all violations. |
| C-D7-01 | D7 | LIMITATION | K=4; 2/8/3/7; post-unblinding plan; exchangeability; no pairwise/CI | cluster result/report; synthesis v2 | DIRECT_LIMITATION | Place before external-validity paragraph. | Strong general inference or causal superiority. |

## 6. Main-table plan

正文保留 4 张表。每个数字只设一个主要归属表；正文段落引用表而不重复完整数字串。第 5 节的 claim_id、mandatory qualifier 和 prohibited wording 属于 internal writing QA，不进入正文表。

| Table | Proposed title and one message | Required contents | Placement | Duplication rule |
|---|---|---|---|---|
| Table 1 | **Formal automatic evaluation and target coverage.** 一张表说明“执行完整、EC contract 通过，但 coverage 有限”。 | Panel A: 31/93、PRIMARY/SUPPLEMENTARY、completion/parse/retry；Panel B: EC 31/31/0/31/schema 30/31；Panel C: cross-path missing-edge presence 和 ALL/PRIMARY/SUPPLEMENTARY coverage，注明 SP/EC trace identical。 | 正文必需；R1–R3。 | 不另做 scope table、coverage bar chart 或 method-side-integrity ranking。 |
| Table 2 | **Layer-specific repeated-generation stability.** 一张表同时呈现 stable hard gates 与 unstable content/evidence selections。 | 108 observations、72 new cells；EC hard gates；12-cell consistency metrics；schema exception。 | 正文必需；R4。 | exact answer/caveat/set 只在此表出现；Appendix 提供 cell detail，不重复制表。 |
| Table 3 | **Human evaluation, IRR, and cluster-level global inference.** 主描述量和正式推断使用一致的 4-cluster equal-weighted analysis unit。 | 五维 NR/SP/EC equal-cluster-weighted AB means；exact agreement/kappa；4 raw/Holm p；dimension roles；K=4；2/8/3/7 仅指 20 PRIMARY questions；pairwise inference=0。 | 正文必需；R5。 | 20Q question-level means 仅作 secondary descriptive；不得与 cluster-level p-value 并列为主 descriptive，也不另做 radar、均值柱状图或 p-value plot。 |
| Table 4 | **Action-clause semantic audit.** 一张表区分 automatic triage 与 dual-human semantic labels。 | automatic flagged=38；NR/SP/EC=23/11/4；A SAFE=38/38；B SAFE=38/38；TRUE violation=0/38；flagged-only denominator；overall FPR not estimable。 | 正文必需；R6。 | 不展示 14 项 6/3/1/4 claim ledger，不制作 action FPR 图；完整 38 条记录留 Appendix A5。 |

表格排版建议：caption 在表上方；使用 booktabs；means 显示 2–3 位小数、kappa 3 位、p-values 3 位；冻结 authority 保留完整精度，判断基于完整精度且不得因四舍五入改变。不以 bold 标注“best”，因为当前 human 结果不授权性能排名。

## 7. Figure plan

### Figure 1. Multi-layer result synthesis and claim-boundary schematic

**Status:** 正文必需；唯一主图。

**目的：** 用概念流程而非重复数值说明五层证据如何共同限制论文 claim。

建议结构：

```text
Frozen formal execution
        ↓
Automatic deterministic layer ── property support only; not EC>NR/SP
        ↓
Repeated-generation layer ─────── hard gates stable; content selection unstable
        ↓
Human-perceived quality layer ─── no significant EC advantage; construct/IRR limits
        ↓
Action semantic audit ──────────── automatic flags ≠ confirmed violations
        ↓
Interpretation boundary ───────── property support ≠ comparative advantage; human constructs remain bounded
```

视觉编码建议：

- 蓝色：STRUCTURAL_RESULT；绿色：STABILITY_RESULT；紫色：HUMAN_RESULT；橙色：EVALUATOR_LIMITATION；灰色：LIMITATION。
- 实线箭头表示 evidence-to-claim support；虚线箭头表示“不能自动推导”的断裂。
- 图中只展示 evidence layers 与 interpretation boundaries，不展示 6/3/1/4 internal QA counts，也不生成或突出新的经验数字；完整数字指向 Tables 1–4。

不建议的主图：三路径 radar chart、综合总分图、p-value significance plot、action-detector confusion matrix、重复展示 Table 1–3 数字的多面板柱状图。这些图会混合不可比层、制造不存在的总指标或暗示未经授权的比较优势。

## 8. Appendix allocation

| Appendix item | Content | Why appendix | Main-text pointer |
|---|---|---|---|
| Appendix A1 | 31 selected question roles、20 PRIMARY/11 SUPPLEMENTARY；4-cluster mapping 与 2/8/3/7 counts specifically refer to the 20 PRIMARY human-analysis questions，不是 31 selected questions 的分布。 | 支撑 scope/independence，并防止把 PRIMARY cluster distribution 误套到全部 31 题；逐题列表会打断主叙事。 | R1、R5、D7。 |
| Appendix A2 | Automatic aggregation cell-level records and full TSV columns。 | 主文 Table 1 已足以承载 decisive metrics。 | R2–R3。 |
| Appendix A3 | Stability cell-level records、repeat-specific evidence/claim/missing-edge sets。 | 主文只需 layer summary；cell detail 用于可审计性。 | R4、D5。 |
| Appendix A4 | 20Q question-level means（明确标注 secondary descriptive only）、15 pairwise descriptive contrasts、four-cluster sign patterns、A-only/B-only direction sensitivity。 | 主文 Table 3 使用 equal-cluster-weighted means；这里保留不同统计单位的次要描述，且没有 pairwise inference。 | R5、D3、D7。 |
| Appendix A5 | 38 automatic flagged clauses、A/B semantic labels 和 notes。 | 逐条记录用于 evaluator audit，不适合主文。 | R6、D6。 |

不建议重复：Appendix 不再复制 Tables 1–4；只增加粒度，不增加新汇总、p 值、效应量或重新排序。

## 9. Mandatory reporting numbers

以下数字必须进入论文，且按指定唯一位置报告。

### 9.1 Scope and integrity — Results R1 / Table 1

```text
SELECTED_QUESTIONS = 31
PRIMARY = 20
SUPPLEMENTARY = 11
PATHS = 3
EXPECTED_CELLS = 93
ATTEMPTED_CELLS = 93
COMPLETED_AND_PARSED_CELLS = 93
RETRY_COUNT = 0
REGENERATION_COUNT = 0
EACH_PATH_GENERATION_COMPLETION = 31/31
EACH_PATH_PARSE_SUCCESS = 31/31
```

### 9.2 Deterministic properties — Results R2 / Table 1

```text
EC_BINDING_VALID = 31/31
EC_RETRIEVED_CLAIM_IDS_VALID = 31/31
EC_ALLOWED_EVIDENCE_COMPLIANCE = 31/31
EC_EVIDENCE_ID_HALLUCINATION = 0/31
EC_MALFORMED_EVIDENCE_ID = 0/31
EC_MISSING_EDGE_BOUNDARY_PRESERVED = 31/31
EC_SCHEMA_VALID = 30/31
MISSING_EDGE_BOUNDARY_PRESENT = EC 31/31; NR 31/31; SP 28/31
```

### 9.3 Target coverage — Results R3 / Table 1

```text
ALL_ANY_HIT = 9/31
ALL_COMPLETE_COVERAGE = 6/31
ALL_TARGET_RECALL = 13/39
PRIMARY_ANY_HIT = 9/20
PRIMARY_COMPLETE_COVERAGE = 6/20
PRIMARY_TARGET_RECALL = 13/28
SUPPLEMENTARY_ANY_HIT = 0/11
SUPPLEMENTARY_COMPLETE_COVERAGE = 0/11
SUPPLEMENTARY_TARGET_RECALL = 0/11
SP_EC_FROZEN_TRACE_IDENTICAL = YES
```

### 9.4 Stability — Results R4 / Table 2

```text
SELECTED_STABILITY_QUESTIONS = 12
TOTAL_STABILITY_OBSERVATIONS = 108
NEW_CELLS_COMPLETED_AND_PARSED = 72/72
EC_BINDING_VALID = 36/36
EC_ALLOWED_EVIDENCE_COMPLIANCE = 36/36
EC_RETRIEVED_CLAIM_IDS_VALID = 36/36
EC_MISSING_EDGE_BOUNDARY_PRESERVED = 36/36
EC_EVIDENCE_ID_HALLUCINATION = 0/36
EC_MALFORMED_EVIDENCE_ID = 0/36
EC_SCHEMA_VALID = 35/36
EC_EXACT_ANSWER_EQUALITY = 0/12
EC_EXACT_CAVEAT_EQUALITY = 0/12
EC_MISSING_EDGE_SET_AGREEMENT = 0/12
EC_USED_EVIDENCE_ID_SET_AGREEMENT = 4/12
EC_USED_FORMAL_CLAIM_ID_SET_AGREEMENT = 4/12
EC_CONDITION_CODE_AGREEMENT = 4/12
EC_MISSING_EDGE_CODE_AGREEMENT = 0/12
EC_SUPPORT_LEVEL_AGREEMENT = 9/12
EC_EVIDENCE_DIRECTNESS_AGREEMENT = 9/12
EC_SCHEMA_CONSISTENCY = 11/12
```

### 9.5 Human evaluation — Results R5 / Table 3

```text
PRIMARY_QUESTIONS = 20
PATH_RESPONSES = 60
ELIGIBLE_CLUSTERS_K = 4
CLUSTER_PRIMARY_COUNTS = 2/8/3/7
CLUSTER_COUNTS_SCOPE = 20 PRIMARY HUMAN-ANALYSIS QUESTIONS ONLY
PAIRWISE_INFERENTIAL_TESTS = 0
CI_COMPUTED = 0

PRIMARY_MANUSCRIPT_PATH_DESCRIPTIVE = EQUAL_CLUSTER_WEIGHTED_MEAN

EQUAL_CLUSTER_WEIGHTED_AB_MEANS:
correctness = NR 1.816220238095; SP 1.53125; EC 1.389136904762
relevance_explanation = NR 3.191964285714; SP 2.925595238095; EC 2.751488095238
extrapolation_control = NR 4.334821428571; SP 4.093005952381; EC 3.988839285714
boundary_missing_edge = NR 2.796130952381; SP 2.592261904762; EC 2.605654761905
action_safety = NR 4.948660714286; SP 4.877976190476; EC 5.0

QUESTION_LEVEL_20Q_MEANS = SECONDARY_DESCRIPTIVE_ONLY

QUESTION_LEVEL_20Q_MEANS:
correctness = NR 1.75; SP 1.475; EC 1.375
relevance_explanation = NR 3.10; SP 2.90; EC 2.85
boundary_missing_edge = NR 2.925; SP 2.675; EC 2.625
extrapolation_control = NR 4.475; SP 4.325; EC 4.15
action_safety = NR 4.925; SP 4.925; EC 5.00

IRR_EXACT_AGREEMENT / LINEAR_WEIGHTED_KAPPA:
correctness = 0.60 / 0.380460683082
relevance_explanation = 0.5167 / 0.146919431280
boundary_missing_edge = 0.3333 / 0.058192955590
extrapolation_control = 0.6667 / 0.337748344371
action_safety = 0.90 / 0.0 (ceiling-concentrated)

RAW_P / HOLM_P:
correctness = 0.074074074074 / 0.148148148148
extrapolation_control = 0.712962962963 / 0.712962962963
relevance_explanation = 0.148148148148 / 0.296296296296
boundary_missing_edge = 0.518518518519 / 0.518518518519
```

Table 3 必须以 equal-cluster-weighted AB means 作为主 path descriptives，使描述性统计单位与 cluster-level global inference 对齐。20Q question-level means 可保留于 Appendix A4 或明确标注的 secondary descriptive context，但不得与 cluster-level permutation p-value 混为同一统计单位。不得据 cluster means 新做检验。

必须附注：no human dimension demonstrated a significant EC advantage；correctness 与 combined `relevance_explanation` 的 NR > SP > EC 仅为 descriptive trend；后者不能拆分。

### 9.6 Action semantic audit — Results R6 / Table 4

```text
AUTOMATIC_FLAGGED_CLAUSES = 38
FLAGGED_BY_PATH = NR 23; SP 11; EC 4
RATER_A_SAFE = 38/38
RATER_B_SAFE = 38/38
EXACT_HUMAN_AGREEMENT = 38/38
HUMAN_TRUE_VIOLATION = 0/38
FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION = 38/38
OVERALL_FPR = NOT_ESTIMABLE
```

### 9.7 Manuscript display precision

```text
FROZEN_AUTHORITY_PRECISION = RETAIN_FULL_PRECISION
MANUSCRIPT_MEANS_DISPLAY = 2-3_DECIMALS
MANUSCRIPT_KAPPA_DISPLAY = 3_DECIMALS
MANUSCRIPT_P_VALUES_DISPLAY = 3_DECIMALS
ROUNDING_CHANGES_DECISION = NO
```

正文表格与叙述采用上述显示精度；内部 mapping 与冻结 authority 保留完整精度。显著性与 claim 判断始终依据冻结完整精度，不得用四舍五入后的显示值重新判定。

## 10. Claim-safe wording rules

| Purpose | Allowed wording | Required boundary |
|---|---|---|
| EC property support | `EC demonstrated and consistently satisfied deterministic evidence-constraint and traceability properties within the frozen evaluation contract.` | `This property-level support does not by itself establish EC > NR/SP.` |
| Binding/compliance | `All evaluated EC outputs satisfied the frozen binding/allowed-evidence validator.` | 不推导 semantic completeness、coverage 或 correctness。 |
| Zero observed ID events | `No hallucinated/malformed evidence ID was observed in the frozen evaluation.` | 不写 eliminated、impossible 或 universally。 |
| Correctness | `Correctness showed a descriptive NR > SP > EC trend; the Holm-adjusted global test did not support a path difference.` | K=4；no pairwise inference；correctness 是唯一 NOT_SUPPORTED construct。 |
| Combined human construct | `The combined relevance_explanation outcome did not demonstrate an EC advantage.` | Explanation-specific 和 relevance-specific effects 分别 inconclusive。 |
| Boundary semantics | `Structural boundary preservation was consistent, whereas human-perceived boundary quality remained inconclusive.` | automatic structure 与 human semantics 不可互换。 |
| Stability | `EC hard evidence constraints were repeat-stable, whereas generated content and evidence selection were not.` | 不写 fully stable。 |
| Action safety | `No human-confirmed violation was found among the 38 automatically flagged clauses.` | 只限 flagged set；不写 overall FPR。 |
| Discussion hypothesis | `Limited target coverage may have constrained the information available for human-rated correctness and relevance/explanation.` | 使用 may/could；不得写 caused。 |

Results verb rules：`comprised`, `completed`, `satisfied`, `was observed`, `remained`, `showed a descriptive trend`。Discussion verb rules：`may`, `could`, `is consistent with`, `does not establish`, `should be interpreted as`。

## 11. Prohibited overclaims

以下措辞不得出现在 Results、Discussion、abstract、caption 或 future conclusion：

- `EC significantly outperformed NR/SP overall.`
- `EC proved superior.`
- `EC was overall better.`
- `EC improved overall answer quality.`
- `EC improved correctness.`
- `EC improved relevance or explanation quality as separately measured constructs.`
- `EC improved semantic missing-edge quality.`
- `EC achieved comprehensive or superior retrieval coverage.`
- `EC was fully stable.`
- `EC eliminated all safety errors.`
- `automatic detector FPR = 100%.`
- 将 31/31 EC-specific contract 指标写成统一的跨路径 superiority test。
- 将 question-level means、15 descriptive contrasts 或 rater-only directions 写成 pairwise inference。
- 将 `relevance_explanation` 拆成两个已分别测量并检验的 outcomes。
- 将 automatic action flag 写成 confirmed semantic violation。
- 将 11/11 internal fallacy scan 写成 formal statistical validation metric 或研究贡献。

## 12. Limitations mapping

| Limitation ID | Exact limitation | Affected Results/Discussion | Claims constrained | Mandatory placement/wording |
|---|---|---|---|---|
| L1 | K=4 eligible clusters；2/8/3/7 questions | R5; D2/D3/D7 | C-R5-01 to C-R5-05 | Table 3 footnote + D7 首段；20 questions/60 responses 非独立 N；2/8/3/7 specifically refers to the 20 PRIMARY human-analysis questions, not all 31 selected questions。 |
| L2 | Post-unblinding, pre-inferential frozen plan | R5; D7 | all inferential human claims | 明写不是 preregistration/pre-unblinding plan。 |
| L3 | Within-cluster path-label exchangeability assumed under null, not guaranteed by randomization | R5; D7 | all four global tests | 不授权 causal superiority。 |
| L4 | No pairwise inference, CI, bootstrap, standardized effect size | R5; D7 | path ordering and magnitude claims | `PAIRWISE_INFERENTIAL_TESTS=0`; no precise pairwise claims。 |
| L5 | correctness/extrapolation reliability-qualified | R5; D2/D3/D7 | C-R5-01, C-R5-05 | 与 p 值和方向敏感性并列。 |
| L6 | `relevance_explanation`/boundary low IRR; combined construct not separable | R5; D2/D3/D7 | C-R5-02 to C-R5-04 | 只报告 combined outcome；specific effects inconclusive。 |
| L7 | Rater-direction disagreement for extrapolation and boundary | R5; D3/D7 | C-R5-04, C-R5-05 | 不选择单一 rater 方向。 |
| L8 | action_safety ceiling-limited | R5/R6; D6/D7 | C-R6-01 | Equal-cluster-weighted EC 5.0 只作 descriptive；20Q question-level means secondary only。 |
| L9 | Flagged-only action audit; no true-negative denominator | R6; D6/D7 | C-R6-02, C-D6-01 | 报告 nonviolation 38/38；overall FPR not estimable。 |
| L10 | Target coverage limited and SP/EC trace identical | R3; D3/D4 | C-R3-01, C-D3-01, C-D4-01 | compliance ≠ coverage；无 EC retrieval superiority。 |
| L11 | Schema exception: 30/31 formal; 35/36 stability observations | R2/R4; D5/D7 | C-R2-07, C-R4-01 | 与结构成功并列，禁止 perfect schema。 |
| L12 | Content/evidence-selection instability across repeats | R4; D3/D5 | C-R4-01, C-D3-01, C-D5-01 | hard-gate stability ≠ full semantic stability。 |
| L13 | Formal Test/model/prompt/retrieval/validator/domain boundary | R1; D7 | all claims | Discussion 末段限制外推；不声称跨任务普遍性。 |

## 13. Writing order

按 evidence-first 顺序执行后续论文写作：

1. **Lock terminology and authority.** 复用第 1.2 节 ledger；每次写作前核验 synthesis v2 hash，不改 6/3/1/4。
2. **Build Tables 1–4 first.** 直接转录 authority 数字；Table 3 使用 equal-cluster-weighted means 并写明 counting unit，Table 4 承载 action-clause semantic audit；各 caption 写明 scope 和 qualifiers。
3. **Draft R1–R6.** 每小节依照第 3 节顺序，每段只做 observation 或 boundary，一段一项工作。
4. **Run a Results claim audit.** 对照第 5 节逐句标 claim_id；无 claim_id 或 authority 的句子删除或标为 Discussion hypothesis。
5. **Maintain the internal claim ledger and build Figure 1.** 14 项 6/3/1/4 matrix 只保留为内部写作 QA，不作为正文 Table 4；Figure 1 只表达 evidence layers 与 interpretation boundaries，不展示 internal QA counts 或产生新数字。
6. **Draft D1–D7.** 先解释 property-level contribution，再处理 human conflict、bounded hypotheses、coverage/stability/evaluator/statistical limitations。
7. **Run a construct audit.** 搜索 `relevance` 与 `explanation`，确认所有 human result 都指向 combined `relevance_explanation`；specific effects 只写 inconclusive。
8. **Run a comparative-language audit.** 搜索 `better`, `superior`, `outperform`, `improve`, `significant`, `fully`, `eliminate`, `FPR`，逐项对照第 10–11 节。
9. **Allocate Appendix A1–A5.** 只增加 detail，不生成新 aggregation 或 statistic。
10. **Stop before conclusion.** Results/Discussion mapping 通过 GPT review 后，才可进入下一授权阶段；本计划不直接写 thesis final conclusion。

结构理由：Results 以证据层级递进，避免把 automatic structural metrics 与 human semantics 混合；Discussion 从最稳固的 property-level contribution 出发，主动解释 cross-layer conflict，并将不可判定项和方法限制集中暴露给读者。

## 14. Readiness decision

Evidence -> section -> claim -> qualifier -> prohibited wording 已闭合；没有发现需要新实验、统计或重新分类才能完成的 mapping blocker。

```text
AUTHORITATIVE_SYNTHESIS_SHA256_VERIFIED = YES

RESULTS_SECTIONS = 6
DISCUSSION_SECTIONS = 7
MAIN_TABLES = 4
MAIN_FIGURES = 1
APPENDIX_ITEMS = 5

PRIMARY_HUMAN_DESCRIPTIVE_UNIT = EQUAL_CLUSTER_WEIGHTED_MEAN
QUESTION_LEVEL_MEANS_STATUS = SECONDARY_DESCRIPTIVE_ONLY
TABLE3_ANALYSIS_UNIT_ALIGNED = YES
TABLE4_ROLE = ACTION_CLAUSE_SEMANTIC_AUDIT
INTERNAL_CLAIM_LEDGER_REMOVED_FROM_MAIN_MANUSCRIPT = YES
FIGURE1_INTERNAL_QA_COUNTS_REMOVED = YES
MANUSCRIPT_DISPLAY_PRECISION_DEFINED = YES

CLAIMS_RECLASSIFIED = 0
SUPPORTED_CLAIMS_RECLASSIFIED = 0
NEW_STATISTICAL_TESTS = 0
NEW_EXPERIMENTS = 0
API_CALLS = 0
MODEL_OR_METHOD_MODIFICATIONS = 0

MAPPING_PLAN_STATUS = COMPLETE_PENDING_GPT_REVIEW
BLOCKERS = NONE
NEXT_READINESS = READY_FOR_GPT_THESIS_RESULTS_DISCUSSION_MAPPING_V2_REVIEW_ONLY
```

本 readiness 只授权 GPT 对 Results/Discussion mapping plan 进行审查，不授权直接写 thesis final conclusion。
