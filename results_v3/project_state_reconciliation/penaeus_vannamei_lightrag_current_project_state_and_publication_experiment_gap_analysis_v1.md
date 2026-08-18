# 南美白对虾 LightRAG 当前项目状态与论文实验缺口分析 v1

## 0. 审计边界与结论摘要

本报告是在冻结研究方向下完成的本地只读状态核对。未重新进行 A/B 比较，未重新设计研究方向，未运行 Python、builder、validator、dry-run、LightRAG、embedding、索引、检索、模型、API、baseline 或实验；未读取 secret 文件或其内容；未修改正式证据及任何既有文件。

当前项目已经完成的最重要成果不是可运行的论文实验系统，而是一个可审计的正式证据上游：18 个正式来源、104 条正式 claim、208 条正式 evidence support 和 104 个完整原子事务；同时已经冻结南美白对虾主方向，并完成正式证据到派生检索层的设计。当前尚未完成正式问题集、开发/测试划分、面向冻结方向的派生知识库、有效 LightRAG 索引、最终生成模型、embedding、四路径统一实现、正式实验合同和可支持论文结论的正式结果。

因此，项目状态应定义为：`FORMAL_EVIDENCE_READY_BUT_PUBLICATION_EXPERIMENT_NOT_READY`。下一阶段只能从 R2 问题数据集与证据范围冻结开始，不能把历史 frozen30、hold7、v3.x 或 min_exec_v1 结果升级解释为正式论文实验。

## 1. 冻结研究目标、研究问题和非目标

### 1.1 冻结目标

主研究方向固定为：面向南美白对虾水质—摄食解释的条件化证据充分性与动作边界约束 LightRAG 方法。核心水质变量为溶解氧、氨氮和亚硝酸盐；核心摄食维度包括摄食量、摄食行为、直接测量与代理指标的区分、生理应激和生产表现。RAS 仅保留为维护与动作边界的次级泛化场景。

本次状态解释以以下文件为当前治理依据：

- `results_v3/research_direction_reconciliation/direction_ab_formal_evidence_comparison_matrix_v1.tsv`
- `results_v3/research_direction_reconciliation/direction_ab_research_and_experiment_decision_report_v1.md`
- `results_v3/formal_experiment_master_plan/penaeus_vannamei_evidence_constrained_lightrag_publication_grade_experiment_master_plan_v1.md`

### 1.2 冻结研究问题

- RQ1，条件适用性：检索到相关 claim 后，物种、养殖系统、暴露条件、测量对象和实验边界是否适用于问题条件。
- RQ2，证据充分性：能否区分直接摄食测量、代理指标、模型预测和作者推断，并据此判断完整支持、部分支持或证据不足。
- RQ3，路径完整性与动作边界：能否识别 missing edge、冲突/null、条件不匹配，并阻止证据不足时生成投喂或维护动作。
- RQ4，可追溯性与回答质量：回答是否可回溯到 `formal_claim_id` 和完整 evidence transaction，同时保持解释正确、边界清楚和结果稳定。

### 1.3 非目标

非目标包括生产控制器、在线事务系统、设备闭环、现场设备扩展、真实养殖场因果有效性证明、通用生产 backend、重新核验或修改正式证据、重新进行 A/B 方向选择，以及在问题集和实验合同冻结前运行模型。现有 RAS 内容只能用于次级边界场景，不能替代南美白对虾主问题。

## 2. 项目目录及核心代码结构

项目包含三类明显不同的资产：

1. LightRAG 本地库代码：`lightrag/` 中存在 `lightrag.py`、基础接口及 NetworkX、NanoVectorDB、JSON KV 等存储实现。这证明本地具备 LightRAG 软件代码，但不证明冻结方向的知识库或索引已经构建。
2. 研究方法代码：根目录存在 B1、B3 和 M 的历史 runner，以及评价、边界分类和控制器代码。`run_evidence_constrained_path_tests_v3.py`、`evidence_constrained_explanation_controller_v1.py`、`semantic_boundary_taxonomy.py` 当前相对 Git 工作树为修改状态，`minimal_execution_v1.py` 为未跟踪文件；因此它们不是已冻结的正式实验实现。
3. 研究资产与历史记录：`results_v3/stage2e_*`、`stage2f_*`、`stage2g_*` 保存正式证据和设计；`results_v3/final_min030_stage_result/`、`results_v3/min_exec_v1/` 保存大量历史运行、修补、复核和压力测试记录。

核心调用基础如下：

| 路径 | 主要文件 | 当前解释 |
|---|---|---|
| B1 No Retrieval | `run_no_retrieval_tests_v3.py` | 可复用 runner 骨架；使用环境给定的模型，绑定旧问题 schema，未绑定冻结 R2 数据集和正式合同。 |
| B2 Ordinary LightRAG | `run_aquaculture_tests.py`、`run_aquaculture_tests_v2.py` | 能对旧文本知识运行普通 LightRAG 的历史实现；没有面向 Stage2F 正式 claim 和冻结方向的当前 B2 runner。 |
| B3 Structured Evidence Path | `run_structured_path_tests_v3.py` | 使用 triples、reasoning paths 和词法 TF-IDF/余弦与主题重排；不是普通 LightRAG 索引路径。 |
| M Proposed Method | `run_evidence_constrained_path_tests_v3.py`、`evidence_constrained_explanation_controller_v1.py` | 已有 evidence-ID、边界、canonicalization 和 gate 等丰富技术储备，但仍绑定旧 v3 triples/paths 与历史问题，不是 Stage2F 原子事务的正式下游实现。 |
| 评价 | `evaluation_engine_v1.py`、`semantic_boundary_taxonomy.py` | 可复用指标和失败类型实现思路；需在 R5 合同中重绑定当前问题类型和正式 evidence authority。 |
| 历史编排 | `minimal_execution_v1.py` | 只编排 no-retrieval、structured-path、evidence-constrained 三路径，缺少 Ordinary LightRAG；不能作为四路径正式入口。 |

## 3. 当前数据集现状

### 3.1 正式证据数据集

正式证据资产已经形成并通过独立闭环复核。其数量由注册表实际数据行而非文件名确认：

| 对象 | 直接文件来源 | 实测数据行 | 状态核对 |
|---|---|---:|---|
| FORMAL_SOURCE | `results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_source_registry_v1.tsv` | 18 | 18 行均为 ADMITTED |
| FORMAL_CLAIM | `results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_claim_registry_v1.tsv` | 104 | 104 行均为 ADMITTED |
| FORMAL_EVIDENCE_SUPPORT | `results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_evidence_support_registry_v1.tsv` | 208 | 208 行均为 ADMITTED |
| ATOMIC_TRANSACTION | `results_v3/stage2f_formal_evidence_admission/stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv` | 104 | 104 行均为 COMPLETE_ADMITTED |

`stage2f_e_formal_admission_summary_v1.md` 同时记录 18/104/208 和 104 个完整事务、0 个不完整事务。`stage2f_gpt_independent_stage2f_e_final_closure_review_v1.md` 是该批正式 admission 的独立闭环复核。

上游 Stage2E 仍有审计价值：`stage2e_working_candidate_records_source_reconstructed_v1.tsv` 为 87 个 working candidate，`stage2e_verification_objects_final_46_post_b4_f1_v1.tsv` 为 46 个 verification object；独立闭环报告记录 40 VERIFIED、6 HOLD。它们是正式证据形成过程的谱系材料，不替代 Stage2F-E 的正式身份注册表。

### 3.2 现有问题和状态样本

- `aquaculture_questions_v3.tsv` 有 15 条数据，全部标为 `calibration`，且正式 triple/path gold 字段仍存在未决占位；它不是冻结的正式问题集。
- `aquaculture_state_cases_v3.tsv` 有 5 条 calibration 状态案例，采用通用鱼类/养殖表述，不是当前南美白对虾正式集。
- `v3_question_set_blueprint.md` 规划 60 个槽位（12 calibration、48 test），文件自身明确 test 槽位仍是规划，不能视为正式 test TSV；其主题含 pH、温度、浊度、过滤和通用鱼类，需按冻结主方向修订。
- `aquaculture_questions_v3_sanity25_candidate.tsv`、历史 frozen30 和 hold7 已被反复用于调试、API 观察、人工评分、修补和压力测试，因数据泄漏与方向变化只能保留为开发/回归样本。
- 名为 `aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` 的历史 frozen30 含 30 条，其中正式准备度为 ready 14、partial 16；“frozen”文件名不等于当前正式数据冻结。

结论：`FORMAL_QUESTION_DATASET = NOT_FROZEN`，`DEV_TEST_SPLIT = NOT_FROZEN`。当前没有可用于论文最终统计的独立测试集。

## 4. 当前知识库和正式证据现状

### 4.1 权威分层

当前正式下游必须遵守 Stage2G-A 已明确的分层：

- 身份与 admission 权威：Stage2F-E source/claim/evidence/transaction registries。
- claim 语义与 locator 权威：`stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv`（104 个 active successor）和 `stage2f_d_successor_locator_association_map_v2.tsv`（208 个 locator association）。
- 来源元数据与字段 provenance 权威：Stage2F-E0 bibliographic metadata、field provenance 和 canonical payload registry。
- 图、检索文本、别名和索引：只能是可重建的非权威派生层，不能反向覆盖正式 registry。

### 4.2 旧 v3 轻量知识资产

`aquaculture_triples_v3.tsv` 当前有 78 条 triple，其中 53 条 `verified=yes`、25 条 `needs_review`；support type 包括 47 条 `inherited_v2_verified`、16 条 `expert_candidate`、9 条 `needs_literature` 和 6 条 `approved_formal_candidate_v3_2`。`aquaculture_reasoning_paths_v3.md` 有 13 条路径，7 条 fully supported、6 条 partial。`references_v3/source_registry.tsv` 只有表头，没有来源记录。

因此这些文件是历史轻量结构知识，而不是 104 个正式 claim 的当前派生知识库。`aquaculture_knowledge_v3_stats.md` 仍记录 72 triples、47 verified、10 paths 和 4 fully supported，与当前文件的 78/53/13/7 不一致，已经过时。

### 4.3 Stage2G 状态

`stage2g_a_design_summary_v1.md` 和 `stage2g_a_stage_closure_with_residual_implementation_prerequisites_v1.md` 明确 Stage2G-A 为 DESIGN_ONLY：预计可派生 366 个节点、728 条边和 104 条 retrieval record，但未生成 graph、KB、embedding、向量/检索索引或 workspace。`stage2g_b0_minimal_research_adapter_and_reproducible_derived_package_design_v1.md` 只定义未来 normalizer、validator、retrieval projection 和 evidence resolver 及可重复派生包；独立复核结论为设计通过但 implementation 未授权。

结论：当前正式证据 registry 已完成，但面向冻结方向的最小知识库和检索投影尚未实际构建。

## 5. 当前问题集及开发集/测试集现状

正式问题集必须从 104 条 claim 中按完整支持、partial support、missing edge、conflict/null、condition mismatch、action boundary 六类构造，并冻结问题—claim—transaction 对应关系。当前不存在满足这一条件的 TSV。

历史 15/25/30/7 样本可以用于 R2 的失败类型回顾、schema 参考和回归检查，但不能同时承担正式开发集或测试集。尤其 frozen30 与 hold7 已被用于模型输出检查、人工评分、目标修补和重复运行，独立性已经消失。未来正式划分必须在问题文本、变量组合、证据路径和调参访问上隔离；在该冻结发生前，不得宣称开发集/测试集已完成。

## 6. 当前模型、embedding 和调用链现状

根目录 v3 runner 通过环境变量读取生成模型；代码中没有当前方向下冻结的 exact model identifier、版本、参数或调用合同。`experimental_protocol_v1.py` 和历史报告曾使用/建议 Qwen2.5-14B 级模型，但当前 master plan 明确 `MODEL_SELECTION = NOT_COMPLETED`，因此历史模型只能作为候选或历史观察模型。

旧 Ordinary LightRAG runner 同样从环境读取 embedding。历史报告提及过 `BAAI/bge-m3`，但没有当前方向的 embedding 选择比较、冻结记录或共享检索预算合同。B3 当前实际上采用词法 TF-IDF/余弦检索，不等于已选 embedding。

结论：`FINAL_GENERATION_MODEL_SELECTED = NO`，`EMBEDDING_MODEL_SELECTED = NO`。调用链代码存在，但没有冻结的四路径统一模型、prompt、top-k、参数、重试和运行次数合同。

## 7. 历史实验及其当前证据效力

项目真实完成过多轮开发性运行和人工/自动观察：

- v3.1 frozen30 三路径历史评分报告记录 no-retrieval、structured path、evidence-constrained 的均分分别为 13.17、13.80、15.40；报告自身明确这不是最终论文结论或稳定性证明。
- v3.2 hold7 用于小范围困难样本与回归检查，出现跨样本迁移和未解决边界失败。
- v3.3 三轮 21 个 sample-run 保持 evidence-ID 控制，但 semantic-boundary 失败不稳定；`v3_3_paper_experiment_record.md` 将其定义为 negative/stress-test result，而非正式成功结果。
- v3.4 后的 bounded baseline 对 30q 和 hold7 的三个路径各运行一次，但没有 Ordinary LightRAG B2；总结明确不构成 frozen30、三轮稳定性或最终论文结论。
- `results_v3/min_exec_v1/` 包含大量 RC、contract、persistence、replay、API observation 和静态复核技术资产，但其最新 rebaseline 报告把这些历史运行限定为开发证据，并指出正式实验未运行。

这些结果证明代码曾可产生输出、部分 gate 能工作、边界失败类型有实际观察基础；可用于方法设计、风险清单、回归测试和论文局限性背景。它们不能用于当前冻结方向的主效应比较，因为问题集、正式证据投影、模型、B2、合同和独立测试集均不同或未冻结。

结论：`PUBLICATION_SUPPORTING_FORMAL_RESULTS = NO`。

## 8. 四路径现有基础

| 路径 | 现有基础 | 当前完成度 | 论文实验前必要修订 |
|---|---|---|---|
| B1 No Retrieval | 独立 runner、输出和评价字段 | 历史可执行骨架 | 绑定 R2 问题集、冻结模型/prompt/参数和统一日志合同。 |
| B2 Ordinary LightRAG | v1/v2 runner 和旧 graph/KV/vector 文件 | 仅历史实现；当前方向缺失 | 用正式派生语料构建最小索引；与 B3/M 共享 embedding、top-k 和检索预算；验证索引完整性。 |
| B3 Structured Evidence Path | v3 triples/paths 词法检索 runner | 历史可执行骨架 | 换成正式 claim/transaction 投影；冻结路径构造与缺失边规则；避免把旧专家候选当正式证据。 |
| M Proposed Method | 大型 runner、控制器、证据 ID 与边界 gates | 技术储备较强但未冻结 | 接入 Stage2F authority 和 Stage2G sidecar；以 R2 archetype 重建条件适用性、F0–F5、missing-edge 与动作边界合同。 |

`minimal_execution_v1.py` 只有三路径，缺少 B2。因此 `FOUR_PATHS_EXECUTABLE_UNDER_ONE_FROZEN_CONTRACT = NO`。

## 9. 可复用性分类

### 9.1 可直接复用

- Stage2F-E 的 18/104/208/104 正式注册表及 admission manifest/invariant audit。
- Stage2F-D v2 的 104 条 successor semantics 和 208 条 locator association。
- Stage2F-E0 的 source metadata、field provenance、canonical payload 和 ID profile。
- A/B 矩阵中对 104 claim 的当前方向标注及方向冻结报告。
- Stage2G-A/B0 的 authority、派生 ID、isolation、retrieval policy 和最小 adapter 设计，作为后续实现规格。

### 9.2 需要修订后复用

- B1、B3、M runner、控制器、评价引擎和语义边界 taxonomy。
- 旧 triples/paths 的 schema、部分关系类型和失败模式，但不能复用其非正式证据身份。
- 历史问题 blueprint 的题型分层、calibration/test 隔离原则及评分字段。
- 历史人工评分 rubric 和自动 gate 字段，需要按 RQ1–RQ4 与正式 transaction 重绑定。

### 9.3 仅作历史记录

- `rag_storage_aquaculture*`、旧文本知识库、v2/v3 历史结果、sanity25、frozen30、hold7、v3.1–v3.4 和 min_exec_v1 API/RC/persistence 资产。
- 历史模型和 embedding 绑定、历史评分和旧方向运行日志。

### 9.4 不再作为当前输入

- 被 v2 或正式 registry 超越的 v1 ledgers、过时 stats、空的旧 source registry、重复的早期 master plan 文件。
- 任何把旧 graph/vector 文件解释为当前正式知识库的路线。

## 10. 是否存在已构建可检索知识库和有效索引

本地确有历史 LightRAG 存储文件：`rag_storage_aquaculture/` 图文件含约 16 个节点和 17 条边，`rag_storage_aquaculture_v2/` 图文件含约 229 个节点和 119 条边，且均有 chunk/entity/relation 向量 JSON。这些目录分别由 `run_aquaculture_tests.py` 与 `run_aquaculture_tests_v2.py` 绑定早期 `aquaculture_knowledge.txt` 和 `aquaculture_knowledge_v2.txt`。

但这些索引早于 Stage2F 正式证据，未绑定南美白对虾冻结方向、104 个正式 claim、208 个 support 或当前问题集；本次也未运行 validator/检索去验证其可加载性和一致性。因此：

- `HISTORICAL_LIGHTRAG_STORAGE_FILES_EXIST = YES`
- `CURRENT_FORMAL_KNOWLEDGE_BASE_BUILT = NO`
- `CURRENT_LIGHTRAG_INDEX_EXISTS_AND_IS_VALID = NO`

这里的最后一个 NO 表示不存在经当前正式输入和冻结合同验证的有效索引，不是否认旧目录有文件。

## 11. 模型选择和正式实验合同是否完成

当前 master plan 明确 `MODEL_SELECTION = NOT_COMPLETED`、`KNOWLEDGE_BASE_BUILD = NOT_STARTED`、`FORMAL_EXPERIMENT_CONTRACT = NOT_FROZEN`、`FORMAL_EXPERIMENT = NOT_STARTED`。项目中存在历史 protocol/RC 文件，但它们形成于方向冻结和正式证据 admission 之前或绑定旧样本，不能升级为当前合同。

事实结论：

| 必核事实 | 结论 |
|---|---|
| 正式问题数据集是否冻结 | 否 |
| 开发集/测试集是否划分 | 否；只有历史标签和规划槽位 |
| 当前正式知识库是否实际构建 | 否 |
| 当前 LightRAG 索引是否存在且有效 | 否；仅存在旧方向存储文件，未按当前输入验证 |
| 最终生成模型是否选择 | 否 |
| embedding 是否选择 | 否 |
| 四路径是否均有当前可执行实现 | 否；B2 缺当前实现，其他路径未绑定冻结输入/合同 |
| 正式实验合同是否冻结 | 否 |
| 是否有可支持论文结论的正式结果 | 否 |

## 12. 距离完整论文实验的必要缺口

按必要性而非工程完备性，缺口只有以下九组：

1. R2 正式证据范围：从 104 claims 中冻结主方向 claim 子集、条件维度、独立性簇、F0–F5、missing edge 和 action boundary 标签。
2. R2 问题集：形成六类问题、gold claim/transaction 对应、开发/测试隔离及不可调参测试集。
3. 模型与 embedding 选择：仅在开发集上冻结 exact identifier、版本、参数、失败处理和共享 embedding/检索预算。
4. 最小派生输入：按 Stage2G-B0 只实现 normalizer、validator、retrieval projection 和 evidence resolver，完成两次一致构建；不建设生产 backend。
5. 小规模链路验证：确认问题到 claim、完整 transaction、B2 索引召回和 M sidecar resolution 一致，不生成论文结论。
6. 四路径合同：冻结同一问题集、模型、prompt 公平性、top-k、运行次数、日志字段、automatic gates、人工 rubric、统计方法和停止条件。
7. 正式实验：一次性执行 B1/B2/B3/M，并保留不可变 run manifest、输入 hash 和逐题结果。
8. 评价与统计：automatic gates 完整且达门槛后，才进行盲法人工评分、重复性和配对统计。
9. 论文收口：报告主效应、失败类型、动作边界、RAS 次级泛化、局限性和可复现材料。

## 13. 按依赖排序的最短后续路线

最短路线与现有 master plan 一致，不需要新增工程阶段：

`R2 问题数据集和证据范围冻结`
→ `模型与 embedding 选择`
→ `最小知识库和实验输入构建`
→ `小规模检索链验证`
→ `四路径实验合同冻结`
→ `正式实验`
→ `自动评价`
→ `人工评分与统计`
→ `论文结果收口`

依赖依据是：没有 R2 就无法防止题目/证据泄漏；没有模型与 embedding 冻结就无法构建公平 B2/M 检索条件；没有最小派生输入和链路验证就无法确认四路径输入等价；没有四路径合同就不能把运行解释为正式实验；没有 automatic gate 完整性就不应启动高成本人工评分。

该路线不包含生产 backend、在线事务、设备接入、通用架构扩张或新增文献阶段。Stage2G-A/B0 只作为实现规格储备，在 R2 结束前继续暂停。

## 14. 当前 readiness 与停止结论

当前状态：

```text
RESEARCH_DIRECTION = FROZEN
FORMAL_EVIDENCE_AUTHORITY = READY
FORMAL_QUESTION_DATASET = NOT_FROZEN
DEV_TEST_SPLIT = NOT_FROZEN
CURRENT_FORMAL_KNOWLEDGE_BASE = NOT_BUILT
CURRENT_VALID_LIGHTRAG_INDEX = NOT_AVAILABLE
FINAL_GENERATION_MODEL = NOT_SELECTED
EMBEDDING_MODEL = NOT_SELECTED
FOUR_PATH_CONTRACT = NOT_FROZEN
FORMAL_EXPERIMENT = NOT_RUN
PUBLICATION_CONCLUSION_READINESS = NOT_READY
```

本次任务在完成项目状态盘点后停止，不自动进入 R2、模型选择、知识库构建或代码修改。唯一下一 readiness 为：

```text
READY_FOR_GPT_INDEPENDENT_PROJECT_STATE_REVIEW_ONLY
```
