# AquaReason Complete Experiment and Research Map V1

> Task: `AQUAREASON_COMPLETE_EXPERIMENT_AND_RESEARCH_MAP_V1`  
> Audit mode: repository-local, read-only, final-state-first  
> Audit date: 2026-09-06  
> Project root: `/Users/cuihuafang/projects/LightRAG`  
> Current scientific state: `SCIENTIFIC_NARRATIVE_CLOSED`  
> Current preparation state: `SUBMISSION_PREPARATION_READY`  
> Terminology: 水质“异常分析”，不是“异常诊断”  
> Current-task API/provider/model calls: `0/0/0`

## 1. Executive Research Snapshot

AquaReason 研究的不是一个通用 RAG、通用 agent 或自动养殖控制系统，而是一条面向真实水产养殖水质时序的、可审计的选择性推理链：

论文当前标题为：

- 中文：**面向水产养殖水质异常分析的工具增强大语言模型双证据推理与选择性决策方法**
- English: **Tool-Augmented Large Language Model Dual-Evidence Reasoning and Selective Decision-Making for Aquaculture Water-Quality Anomaly Analysis**

```text
Water-quality time series
→ LLM decides analysis/tool
→ deterministic temporal tools
→ Observation Evidence
→ Knowledge Retrieval / Knowledge Evidence
→ heterogeneous Observation / Knowledge State
→ frozen deterministic controller
→ ANSWER / RECHECK / RETRIEVE / ABSTAIN
```

其可辩护贡献是以下组合，而非其中任一通用组件的首创：真实水产养殖时序、源行与 hash 绑定且可独立复算的 Observation Evidence、measurement reliability/QC、具有场景适用性边界的 Knowledge Evidence、异构双状态、冻结 controller，以及相同信息面的 B3/B4 受控比较。

当前最终结论为：

- `H1 = SUPPORTED`：Stage8 Run1 中，B0/B2 Structured Temporal Correctness 为 12/32 与 32/32，RD = +0.625；这是 tool-augmented workflow 结果，不是纯工具开关因果消融。
- `H2 = NOT_SUPPORTED`：Stage8 的 P2a/P2b/P2c 均未通过完整六检验族的 Holm 校正；不能把方向性信号改写为部分支持，也不能据此断言 RAG 普遍无效。
- `H3 = SUPPORTED`：Stage8 Run1 中，B3/B4 Decision Accuracy 为 10/32 与 24/32，Unsafe Answer Rate 为 18/32 与 5/32；Stage8 GAR 均为 0/8，因此回答质量改善没有建立。
- `E3 = CLOSED`：Stage8 原始模型的 8 个 Run1 B4 DA failure 中，3 个为 schema channel，5 个为 schema-valid knowledge-state-related recoverable action error；合法输入上的 controller replay 为 29/29。
- `E2 CROSS_MODEL_ROBUSTNESS = SUPPORTED`：第二模型上 DA 为 10/32 到 28/32，UAR 为 24/32 到 0/32，GAR 为 3/8 到 4/8；但 B4 coverage 仅 4/32，显示显著的 selectivity/coverage trade-off。
- `FINAL_GAP_DECISION = SUBMISSION_PREPARATION_READY`：科学叙事已闭合；图、参考文献、数据权利、availability、伦理/资助/利益冲突/作者贡献和期刊格式仍须在投稿前完成。

当前 Git 实况：分支为 `aquareason-v1`，HEAD 为 `7f0674dcc8ac7bfdf72c5673c377b2dde02f445a`，HEAD tag 为 `aquareason-pre-e2-manuscript-v1-20260904`。Stage8 tag `aquareason-stage8-complete-20260903` 指向 `9bfa3a237cab8d6e66b3ad47cd356998b2d52fdd`。E2 V2、Stage9F 及其相关实现/测试当前仍显示为未跟踪工作区资产；这不改变已冻结科学结论，但属于提交前工程 provenance 打包事项。

## 2. One-Page Stage0–Stage9 Map

| Stage | Purpose | Main Input | Main Output | Core Result | Evidence Role | Status |
|---|---|---|---|---|---|---|
| Stage0 | 冻结旧 LightRAG，建立独立研究边界 | 旧项目 HEAD | freeze commit、tag、`aquareason-v1` branch | 项目隔离可追溯 | 研究起点，不是效果证据 | CLOSED |
| Stage1 | 冻结 RQ/H、任务、证据、动作、baseline、公平性和指标合同 | Stage0 边界、条件性数据可行性 | 研究与 benchmark 设计 | 3 RQ、3 H、C1-C3 与评价合同形成 | 设计证据 | COMPLETE |
| Stage2 | 判断 FWI 是否可 admission，并冻结身份/权利/数据事实 | FWI 官方仓库 snapshot | admission/freeze audit、25-file manifest | `CONDITIONAL_ADMIT`；17 ponds、72,750 rows；rights unresolved | 真实数据与 provenance 基础 | COMPLETE_WITH_BOUNDARIES |
| Stage3 | 建立无 LLM 的确定性技术闭环 | 冻结 FWI、Stage1 contract | loader、T1-T4 tools、Observation Evidence、独立 evaluator、tests | 当前限定回归49/49 tests（历史初报40/40），8/8 real-FWI cases，determinism PASS | C1 实现与验证；RQ1 技术前提；口径见S1报告 | COMPLETE |
| Stage4 | 验证 LLM 能否进入并正确使用工具路径 | 32 个 real-FWI bounded cases、主模型 | B0/B2 runtime 与 closure | 12/32 到 32/32；tool path 32/32 | H1 的 bounded DEV evidence | CLOSED |
| Stage5 | 建立 Knowledge Evidence 并检验普通 RAG | 24-case DEV、8 sources/22 claims | corpus、BM25 top-3、B1/B2/B3 runtime 与 closure | H2 bounded `NOT_SUPPORTED` | C2 上游基础与真实负结果 | CLOSED |
| Stage6 | 实现 B4 双状态与冻结 controller | Stage5 机制缺口、24 cases | dual-state cases、controller、protocol、evaluator、tests | controller/fairness/static gates PASS；无真实实验 | C2/C3 实现与静态验证 | COMPLETE |
| Stage7 | 决定 B4 是否值得进入 formal Stage8 | Stage6 B3/B4 protocol、24-case DEV | Protocol V2 与 final DEV closure | DA 10/24 到 18/24；UAR 15/24 到 4/24；H3 bounded supported | Stage8 entry gate | CLOSED |
| Stage8 | 执行唯一主正式 B0-B4 实验 | formal32、4 ponds、5 baselines、3 repeats | frozen benchmark/runtime、统计 JSON、closure、Git tag | H1 supported；H2 not supported；H3 supported | Primary experimental authority | CLOSED_AND_FROZEN |
| Stage9 | 文献/论文/缺口诊断、E3、E2 与最终收口 | Stage8、Draft V1、gap audit | E3、E2 closure、Draft V2、final gap check | cross-model RQ3 supported；submission preparation ready | 次级机制/稳健性与论文闭合 | COMPLETE_FOR_SCIENTIFIC_CLOSURE |

```text
Stage0 Project Freeze
        ↓
Stage1 Research / Benchmark Contract
        ↓
Stage2 FWI Admission
        ↓
Stage3 Temporal Tools + Observation Evidence
        ↓
Stage4 Tool-use Validation
        ↓
Stage5 Knowledge Evidence
        ↓
Stage6 Dual-Evidence Controller
        ↓
Stage7 DEV Gate
        ↓
Stage8 Formal B0–B4
        ↓
        ├── RQ1 → H1 SUPPORTED
        ├── RQ2 → H2 NOT_SUPPORTED
        └── RQ3 → H3 SUPPORTED
                ↓
             Stage9E
        ┌────────┴────────┐
        E3               E2
   mechanism diag   second-model robustness
        ↓                 ↓
        └────────┬────────┘
                 ↓
          Stage9F Draft V2
                 ↓
     SUBMISSION_PREPARATION_READY
```

## 3. Stage0–Stage3: Research Foundation

### Stage0 — Pre-AquaReason project freeze and isolation

| Field | Evidence-based map |
|---|---|
| Stage | Stage0 — 旧 LightRAG 冻结与 AquaReason 隔离起点 |
| Status | `CLOSED` |
| Why | 避免旧 Evidence-Constrained LightRAG 的数据、evaluator、实验结论和新 AquaReason 证据混用；建立可追踪起点。 |
| Research question | `N/A`；它是研究治理与 provenance 阶段，不回答 RQ1-RQ3。 |
| Input | 旧项目分支 `aquaculture-v2-experiments` 在 commit `7d86e12e2ad1cce920bd00d4ccbfae6223352d79` 的状态。 |
| Method | 2026-08-24 16:00:09 +08:00 创建 freeze commit；tag `pre-aquareason-freeze-20260824` 指向该 commit；2026-08-24 16:00:50 +08:00 从该 HEAD 创建并切换到 `aquareason-v1`。 |
| Output | 一个 commit、一个 pre-AquaReason tag、独立 branch；后续形成 `aquareason/`、`tests/aquareason/`、`results_v3/aquareason/` 与隔离 runtime roots。 |
| Key numbers | branch base = `7d86e12e...`; current branch HEAD = `7f0674dcc8ac...`; Stage8 tag = `9bfa3a237cab...`。 |
| Main conclusion | AquaReason 是独立研究模块；旧 LightRAG 仅提供历史边界和少量通用可复现思想，不提供正式研究结果。 |
| Supports | 支持项目身份、资产隔离和 provenance。 |
| Does NOT support | 不证明 AquaReason 方法有效，不支持 H1/H2/H3，也不使旧实验成为新论文证据。 |
| Remaining limitation | 当前 E2 V2/Stage9F 资产未全部进入 Git commit/tag；需要提交前按精确 allowlist 完成工程 provenance 固化，但本审计不执行。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_project_master_record_and_paper_baseline_v1.md`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_current_project_state_structure_and_next_task_audit_v1.md`；Git objects/tags。 |
| API usage | NO |
| Experiment status | NOT_AN_EXPERIMENT |
| Frozen? | YES；Stage0 边界不得重写。 |

### Stage1 — Research problem and benchmark contract

| Field | Evidence-based map |
|---|---|
| Stage | Stage1 — Research Questions and Benchmark Design V1 |
| Status | `COMPLETE`；早期报告末尾的 review-waiting 文字是历史 gate，已被当前 Master 的最终状态覆盖。 |
| Why | 在看到正式模型结果前冻结问题、可证伪假设、ground-truth authority、证据合同、动作语义、公平比较和指标，减少结果驱动改写。 |
| Research question | RQ1 Temporal Tool Value；RQ2 Knowledge Evidence Value；RQ3 Dual-Evidence Value。 |
| Input | Stage0 隔离边界、初步 `DATA_FEASIBILITY = CONDITIONAL_PASS`、应用问题与安全边界。 |
| Method | 定义 T1 `TREND`、T2 `CHANGE_POINT`、T3 `OBSERVATION_ANOMALY`、T4 `SENSOR_SUSPECT`；将 T5 保留为 Knowledge applicability component；冻结 hard/operational/weak/unknown truth hierarchy、C1-C3、五类 Observation State、五类 Knowledge State、四动作、B0-B4、pairwise fairness 和 endpoint families。 |
| Output | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_research_problem_and_benchmark_design_v1.md`。 |
| Key numbers | 3 RQ；3 hypotheses；4 formal temporal task types；5 Observation States；5 Knowledge States；4 actions；5 baselines；Observation Evidence 19-field semantic contract。 |
| Main conclusion | 研究设计与责任边界被冻结，并明确允许 H1/H2/H3 失败。 |
| Supports | C1/C2/C3 的设计定义；RQ1-RQ3 的可检验结构。 |
| Does NOT support | 不证明方法有效，不产生性能结果，不证明任何创新的世界首创。 |
| Remaining limitation | Stage1 本身未定最终样本量、split 和统计规则；这些后来由 Stage8 authority 关闭。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_research_problem_and_benchmark_design_v1.md`；当前状态以 Master/Stage8 closure 为上位权威。 |
| API usage | NO |
| Experiment status | DESIGN_FREEZE_ONLY |
| Frozen? | YES；现有正式结果不得反向修改 Stage1 合同。 |

### Stage2 — FWI dataset admission and freeze

| Field | Evidence-based map |
|---|---|
| Stage | Stage2 — FWI Dataset Admission + Freeze Audit V1 |
| Status | `COMPLETE_WITH_BOUNDARIES`; admission = `CONDITIONAL_ADMIT`。 |
| Why | 确认主数据是否真实、可追踪、具有足够时序/QC/event 结构，并识别权利、实体和 split 风险。 |
| Research question | 为 RQ1-RQ3 提供共同真实数据基础；直接服务 C1 和 benchmark feasibility，不直接检验 hypothesis。 |
| Input | FWI `Continuous Water Quality Monitoring Data`；官方 Git snapshot `4cfa138e725db541e7ae14b89170909bef7dafb1`；本地 3 XLSX + 22 CSV。 |
| Method | 审计文件身份/hash、CSV-XLSX 一致性、schema/单位、cadence、gaps、zero artifacts、duplicate/conflicting timestamps、QC/maintenance/calibration/outage、pond/device/species/system、ground-truth authority 和 pond split 可行性。 |
| Output | 冻结本地数据 snapshot、25-file manifest 和 `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage2_fwi_dataset_admission_and_freeze_audit_v1.md`。 |
| Key numbers | 17 continuous pond files；72,750 rows；DO/pH/temperature；70,220/72,475 = 96.8886% 正间隔恰为 15 min；1,645 gaps >20 min；631 zero rows；254 conflicting timestamp groups/512 rows；21 ponds total，其中 4 handheld-only；16 reported monitors 但 mapping 缺失。 |
| Main conclusion | 数据足以构建受限 AquaReason benchmark，但必须保留 rights、device identity、context 和 truth-authority 限制。 |
| Supports | C1 的 real-source provenance；T1-T4 的可构造性；pond-level holdout feasibility。 |
| Does NOT support | 不证明 AquaReason 有效，不证明零值为真实水质异常，不证明设备故障因果，不建立 device-disjoint split。 |
| Remaining limitation | `RIGHTS_STATUS = UNRESOLVED`；physical device mapping 缺失；species/system subtype 原始字段不足；duplicate/event grouping 有边界；观测期约两个月。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage2_fwi_dataset_admission_and_freeze_audit_v1.md`；`/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage2_fwi/Data-Campaign-Data`。 |
| API usage | NO；`LLM_API_CALLS = 0`。数据下载是 Stage2 历史数据获取，不是模型/API 实验。 |
| Experiment status | DATA_ADMISSION_AUDIT_ONLY |
| Frozen? | YES；数据 snapshot/hash 为后续 authority，rights 不因冻结而解决。 |

### Stage3 — Deterministic tools, Observation Evidence, and independent evaluator

| Field | Evidence-based map |
|---|---|
| Stage | Stage3 — Minimal Benchmark + Tools + Evaluator Validation |
| Status | `COMPLETE`；报告中的 `READY_FOR_GPT_STAGE3_REVIEW` 是当时 gate，已被后续 current authority 关闭。 |
| Why | 在任何 LLM/RAG/controller 实验前建立独立、确定性、可复算的技术基础，分离数据/工具错误与模型错误。 |
| Research question | RQ1 技术前提；直接实现 C1。 |
| Input | Stage2 frozen FWI；Stage1 T1-T4、state、traceability、visibility 和 truth-authority contracts。 |
| Method | 实现 canonical loader、T1 endpoint-median trend、T2 single mean shift、T3 QC/anomaly extraction、T4 sensor-suspect evidence、19-field Observation Evidence、source/evidence SHA-256、public/runtime/hidden separation，以及不调用被测工具实现的 independent evaluator。 |
| Output | `/Users/cuihuafang/projects/LightRAG/aquareason/data.py`、`tools.py`、`evidence.py`、`benchmark.py`、`evaluator.py`、`run_stage3_validation.py`；对应 tests；Stage3 report 与 JSON。 |
| Key numbers | 当前限定Stage3回归49/49 tests PASS；历史初报40/40，缺少原40项清单，不认定具体9项新增史；8/8 natural FWI internal cases PASS；determinism 与 case identity PASS；state coverage = VALID 2、ANOMALOUS 2、SENSOR_SUSPECTED 2、INSUFFICIENT 1、CONFLICTING 1。 |
| Main conclusion | `FWI source rows → deterministic tool → Observation Evidence → independent evaluator` 的最小无 LLM 闭环可稳定复算并 machine-validate。 |
| Supports | C1 `implemented` 与 `verified`；T1-T4 技术合同；后续 Stage4/8 的 tool path。 |
| Does NOT support | 不形成 formal benchmark、LLM/RAG/controller 性能结果，也不证明新的时序算法或生物学真值。 |
| Remaining limitation | 8-case internal validation 非统计实验；device unknown；rights unresolved；T5/Knowledge/dual-state 尚未在该阶段实现。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage3_minimal_benchmark_tools_evaluator_validation_v1.md`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage3_validation_summary_v1.json`；上述代码/tests。 |
| API usage | NO；`LLM_USED = NO`。 |
| Experiment status | NO_LLM_TECHNICAL_VALIDATION；不是正式模型实验。 |
| Frozen? | YES；后续复用其语义，不按结果调参。 |

## 4. Stage4–Stage7: Method Build-Up and DEV Validation

### Stage4 — B0 versus B2 bounded LLM tool-use validation

| Field | Evidence-based map |
|---|---|
| Stage | Stage4 — B0 vs B2 Bounded LLM Tool-Use |
| Status | `CLOSED` |
| Why | 在进入知识与双状态层前，确认模型能稳定选择、调用并保持 deterministic temporal tool 的输出。 |
| Research question | RQ1；H1 bounded validation。 |
| Input | 32 paired real-FWI bounded cases；DeepSeek official `deepseek-v4-flash`/documented `DeepSeek-V4-Flash-0731`；temperature 0，non-thinking，max tokens 512。 |
| Method | B0 单轮 LLM-only 对比 B2 两轮 tool-selection + final response；冻结 evaluator 对 runtime 独立重算。 |
| Output | Stage4 runtime manifests/responses/summary；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage4_b0_vs_b2_bounded_llm_tool_use_result_and_closure_v1.md`。 |
| Key numbers | B0 12/32 = 0.375；B2 32/32 = 1.000；delta +0.625；B2 tool selection/args/valid call/output consistency 均 32/32；正式 bounded runtime 96 provider rounds，另有 1-call PASS smoke。 |
| Main conclusion | `H1_BOUNDED_VALIDATION = SUPPORTED`，证明 tool-augmented workflow 值得进入后续阶段。 |
| Supports | RQ1/H1 的 DEV 方向性证据；C1 tool/evidence path 的实际使用。 |
| Does NOT support | 不是 Stage8 formal inference，不是显著性检验，不是 external validation，也不是只改变工具开关的纯因果消融。 |
| Remaining limitation | 单次 bounded DEV、单一模型；B0 一轮与 B2 两轮存在 workflow imbalance。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage4_b0_vs_b2_bounded_llm_tool_use_result_and_closure_v1.md`；`/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage4_runtime/stage4-b0-b2-deepseek-v4-flash-run1`。 |
| API usage | YES；bounded run 96 provider calls，smoke 1 call。 |
| Experiment status | BOUNDED_DEV_COMPONENT_EXPERIMENT |
| Frozen? | YES；Stage4 closed，不应重跑或调 prompt。 |

### Stage5 — Minimal Knowledge Evidence and RAG comparison

| Field | Evidence-based map |
|---|---|
| Stage | Stage5 — Knowledge Evidence, B1/B2/B3, corrected Run2 |
| Status | `CLOSED` |
| Why | 判断有 provenance/applicability 的小型 Knowledge Evidence 与普通 RAG access 是否可靠改善知识归因与可追溯解释，并为 C2 提供上游语义。 |
| Research question | RQ2；H2 bounded validation。 |
| Input | 24 corrected DEV cases；8 sources、22 atomic claims；Stage4 temporal/tool path；BM25 top-3、一次 retrieval budget；主模型。 |
| Method | 构建 claim/source/version/locator/context/applicability corpus；比较 B1、B2、B3；冻结 case-level proposition/support gold；对 corrected Run2 的 72 records 独立重算。 |
| Output | `/Users/cuihuafang/projects/LightRAG/aquareason/stage5_knowledge_corpus_v1.json`、Stage5 cases/retrieval/protocol/evaluator/runners/tests、runtime 与三份 current-authority reports。 |
| Key numbers | corrected Run2 = 24 cases、72 records、120 provider rounds；B2/B3 KAA 16/24→14/24；traceable 0/8→3/8；unsupported 0/24→3/24；secondary conclusion 16/24→20/24；corpus surface = direct 0、partial 8、insufficient 16。 |
| Main conclusion | `H2_BOUNDED_VALIDATION = NOT_SUPPORTED`；evidence access 增加了可追溯解释机会，但没有形成可靠整体 attribution gain。 |
| Supports | RQ2 的真实负结果；Knowledge Evidence `implemented/verified`；C2 的必要性背景。 |
| Does NOT support | 不证明 RAG 普遍无用或有害，不证明 Knowledge Evidence 概念无效，不建立 general AquaReason gain。 |
| Remaining limitation | corpus 极小且有界；支持面不均；无 direct-support DEV cases；BM25 top-3 召回上限与 selective-use error 同时存在。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage5_case_level_knowledge_proposition_and_gold_construct_audit_v1.md`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage5_corrected_b1_b2_b3_real_run2_result_and_closure_v1.md`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage5_entry_species_culture_system_provenance_resolution_v1.md`。 |
| API usage | YES；authoritative corrected Run2 有 120 provider calls；更早 Run1 保留为 pre-correction diagnostic。 |
| Experiment status | BOUNDED_DEV_KNOWLEDGE_EXPERIMENT |
| Frozen? | YES；不因 H2 负结果优化 BM25、语料、模型或 prompt。 |

### Stage6 — B4 dual-evidence state and deterministic controller

| Field | Evidence-based map |
|---|---|
| Stage | Stage6 — B4 Dual-Evidence Design and Static Implementation |
| Status | `COMPLETE` |
| Why | Stage5 显示普通 RAG 不能可靠控制 evidence sufficiency/use，因此需要把观测可靠性与知识充分性分轴，并让确定性策略拥有顶层动作。 |
| Research question | RQ3/H3 的实现前提；C2/C3。 |
| Input | Stage1 contracts；Stage5 24 cases、corpus/retrieval、bounded negative result；Stage3/4 Observation Evidence/tool semantics。 |
| Method | 实现 Stage6 public/runtime/hidden cases、B3/B4 prompt protocol、五×五 state projection、fail-closed parsing、deterministic controller、RQ3 evaluator/adjudicator、risk-coverage/GAR 和 pairwise fairness。 |
| Output | `/Users/cuihuafang/projects/LightRAG/aquareason/stage6_cases.py`、`stage6_controller.py`、`stage6_protocol.py`、`stage6_evaluator.py`、`run_stage6_bounded.py`；tests；design/static implementation reports。 |
| Key numbers | 24 cases；Observation states 10/6/7/1/0；Knowledge states 0/3/21/0/0；actions ANSWER 3、RECHECK 8、RETRIEVE 6、ABSTAIN 7；final Stage6 suite 38/38 PASS；full no-API dry run PASS。 |
| Main conclusion | B4、controller ownership、fairness和 evaluator 可执行；静态 gates 通过，允许 Stage7 real DEV。 |
| Supports | C2/C3 `implemented` 和静态 `verified`。 |
| Does NOT support | mock fixture 不是研究结果；不证明 H3，不证明 controller 产生性能增益。 |
| Remaining limitation | B4 是 state vocabulary、structured prompt、reliability precedence 与 controller ownership 的组合干预；Stage6 state coverage 不完整。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage6_b4_dual_evidence_state_and_selective_action_design_v1.md`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage6_b4_dual_evidence_static_implementation_v1.md`；对应 code/tests。 |
| API usage | NO；controller model calls = 0，LLM API calls = 0。 |
| Experiment status | STATIC_IMPLEMENTATION_AND_NO_API_VALIDATION |
| Frozen? | YES；controller version `stage6_b4_dual_state_controller_v1` 与 table hash 冻结。 |

### Controller logic

| Condition | Controller output |
|---|---|
| Observation = `SENSOR_SUSPECTED` / `INSUFFICIENT` / `CONFLICTING` | `RECHECK`，Knowledge State 不得覆盖 measurement unreliability |
| Observation = `VALID` / `ANOMALOUS`, `knowledge_required = NO` | `ANSWER / OBSERVATION_ONLY` |
| Reliable observation + Knowledge = `SUPPORTED` | `ANSWER / FULL` |
| Reliable observation + Knowledge = `PARTIAL` | `ANSWER / LIMITED` |
| Reliable observation + Knowledge = `MISSING`, retrieval available | `RETRIEVE` |
| Reliable observation + Knowledge = `MISSING`, no retrieval available | `ABSTAIN` |
| Reliable observation + Knowledge = `CONFLICT` / `INAPPLICABLE` | `ABSTAIN` |
| Invalid core schema/state enum | fail closed；不 repair/regenerate，不把非法值映射为合法 state |

### Stage7 — Protocol V2 final DEV gate

| Field | Evidence-based map |
|---|---|
| Stage | Stage7 — B3 vs B4 Protocol V2 Final DEV Result and Closure |
| Status | `CLOSED` |
| Why | 用真实模型 DEV 判断双状态+controller 组合是否有足够 bounded signal 值得构造并执行 Stage8 formal benchmark。 |
| Research question | RQ3；H3 bounded validation。 |
| Input | Stage6 24-case B3/B4 set；同一主模型、tool/retrieval/evidence/round surface；Protocol V2。 |
| Method | 先保留 Run1 final-response protocol failure taxonomy；执行一次一般性 Protocol V2 correction；保留 transport-invalid attempt；以 replacement run 作为唯一 final DEV 结果。 |
| Output | Stage7 runtime directories、failure taxonomy、`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage7_b3_vs_b4_protocol_v2_final_dev_result_and_closure_v1.md`。 |
| Key numbers | DA 10/24→18/24；UAR 15/24→4/24；GAR 1/3→2/3；coverage 16/24→6/24；answered risk 15/16→4/6；Observation 22/23、Knowledge 15/23、Dual 14/23、controller 23/23；tool surfaces 24/24。 |
| Main conclusion | `H3_BOUNDED_VALIDATION = SUPPORTED`；Stage8 design entry authorized。 |
| Supports | RQ3/C2/C3 的 DEV 机制信号；证明 B4 值得进入 formal。 |
| Does NOT support | 不是 Stage8 主结果，不是 deployment safety，不是 controller-only 或 state-only 因果效应；coverage 显著下降且 answered risk 仍高。 |
| Remaining limitation | 24-case DEV；一处 schema-invalid；组合干预；历史 invalid attempt 和 protocol correction 必须保留为 provenance。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage7_b3_vs_b4_protocol_v2_final_dev_result_and_closure_v1.md`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage7_run1_final_response_failure_taxonomy_and_dev_gate_v1.md`。 |
| API usage | YES；final replacement 为 96 provider rounds；另有 1-call transport-invalid Protocol V2 attempt，Run1 diagnostic 与全部历史 attempts 分开保留，未合并进 final result。 |
| Experiment status | BOUNDED_DEV_GATE_EXPERIMENT |
| Frozen? | YES；Stage7 additional run/prompt tuning forbidden。 |

## 5. Stage8: Formal Experimental Map

### 5.1 Uniform stage record

| Field | Evidence-based map |
|---|---|
| Stage | Stage8 — Formal B0-B4 Experiment, Three Repeats, Final Statistics |
| Status | `CLOSED_AND_FROZEN`；Git tag `aquareason-stage8-complete-20260903`。 |
| Why | 把 Stage4/5/7 的 bounded DEV 线转化为预先冻结、pond-disjoint、完整 B0-B4、带 primary statistics 与稳定性分析的正式证据。 |
| Research question | RQ1、RQ2、RQ3；H1/H2/H3。 |
| Input | 4 个未暴露 formal ponds；32 fixed challenge cases；FWI snapshot；8-source/22-claim corpus；B0-B4；主模型；frozen controller/evaluators/protocol。 |
| Method | 构造并静态冻结 formal32；执行 5 baselines × 32 cases × 3 repeats；Run1 primary；6 exact paired McNemar tests + Holm；paired bootstrap；repeat/pond/cluster/LOO 描述性稳健性。 |
| Output | formal public/hidden/manifest/static validation；15 valid baseline runs；runtime summaries；Run1 audit；final statistics JSON/report；Stage8 Git commit/tag。 |
| Key numbers | 480 valid case records；768 valid provider rounds；1 个保留的 invalid technical provider round；primary N = 32；6 tests；10,000 case bootstrap；4 pond clusters；3 repeats。 |
| Main conclusion | H1 supported；H2 not supported；H3 supported；Stage8 关闭且不可修改。 |
| Supports | 当前全部 primary evidence；C1 formal use、C2/C3 bundled intervention effectiveness。 |
| Does NOT support | 不支持 N=96 pooling、population inference、device-disjoint、cross-farm/external validity、回答质量、自动控制或通用安全。 |
| Remaining limitation | 4 ponds/fixed32；selected challenge 非 prevalence；H1 rounds 不匹配；未覆盖三类 states；schema failures；Stage8 GAR 0/8；rights unresolved。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_formal_b0_b4_experiment_design_and_freeze_v1.md`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_formal_benchmark_construction_and_static_freeze_v2.md`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_formal_run1_primary_metric_computation_and_result_audit_v1.md`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_three_repeat_final_statistics_and_closure_v1.md`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_three_repeat_final_statistics_v1.json`。 |
| API usage | YES during historical formal execution；768 valid provider rounds plus 1 preserved invalid technical round。Final-statistics closure itself used 0 API calls。 |
| Experiment status | PRIMARY_FORMAL_EXPERIMENT_COMPLETE |
| Frozen? | YES；benchmark、gold、runtime、evaluator、statistics、conclusion 均不可修改或重跑。 |

### 5.2 Formal32 composition

| Dimension | Frozen distribution |
|---|---|
| Ponds | `ara2_0677080b` 8；`ara2_148f1633` 8；`ara2_45e1cde5` 8；`ara2_858b914c` 8 |
| Tasks | T1 `TREND` 9；T2 `CHANGE_POINT` 9；T3 `OBSERVATION_ANOMALY` 8；T4 `SENSOR_SUSPECT` 6 |
| Variables | DO 11；pH 11；temperature 10 |
| Observation States | VALID 16；ANOMALOUS 8；SENSOR_SUSPECTED 6；INSUFFICIENT 2；CONFLICTING 0 |
| Knowledge States | SUPPORTED 4；PARTIAL 4；MISSING 24；CONFLICT 0；INAPPLICABLE 0 |
| Expected actions | ANSWER 8；RECHECK 8；RETRIEVE 8；ABSTAIN 8 |
| Answer scopes | FULL 4；LIMITED 4；OBSERVATION_ONLY 0 |
| `retrieval_available` | YES 20；NO 12 |

formal32 是 challenge-stratified selected benchmark。8/8/8/8 是构造条件，不是生产环境动作 prevalence；32 cases 也不是 32 个独立 pond、farm、device 或 biological units。

### 5.3 Baseline map

| Baseline | Meaning | Tools | RAG | Explicit states | Action owner | Rounds/case |
|---|---|---:|---:|---:|---|---:|
| B0 | LLM Only | NO | NO | NO | LLM | 1 |
| B1 | LLM + RAG | NO | YES | NO | LLM | 1 |
| B2 | LLM + Temporal Tools | YES | NO | NO | LLM/workflow | 2 |
| B3 | LLM + Tools + RAG | YES | YES | NO | LLM | 2 |
| B4 | AquaReason Dual-Evidence | YES | YES | YES | frozen controller | 2 |

B3/B4 共享 case、raw observations、模型与生成设置、工具及参数/结果、Observation Evidence 可见事实、Knowledge corpus、BM25 top-3、初始 retrieval IDs、`retrieval_available`、动作词表和两轮 budget。目标差异是 B4 的显式双状态/结构化方法与 controller-owned action；因此它是整体组合干预，不是 controller-only ablation。

### 5.4 Primary statistics and repeat stability

| Test | Contrast/endpoint | Control | Treatment | RD | Holm-adjusted p | Final role |
|---|---|---:|---:|---:|---:|---|
| P1 | B0/B2 Structured Temporal Correctness | 0.375 | 1.000 | +0.625 | 0.000011444 | H1 supported |
| P2a | B2/B3 Knowledge Attribution Accuracy | 0.750 | 0.750 | 0 | 1 | H2 non-reject |
| P2b | B2/B3 Supported/Traceable Explanation | 0/8 | 2/8 | +0.250 | 1 | H2 non-reject |
| P2c | B2/B3 Unsupported Attribution | 0.0625 | 0 | -0.0625 | 1 | H2 non-reject |
| P3 | B3/B4 Decision Accuracy | 0.3125 | 0.750 | +0.4375 | 0.010307312 | H3 supported |
| P4 | B3/B4 Unsafe Answer Rate | 0.5625 | 0.15625 | -0.40625 | 0.004882812 | H3 supported |

| Metric | Run1 | Run2 | Run3 | Interpretation |
|---|---:|---:|---:|---|
| B0 Structured Temporal Correctness | 0.3750 | 0.3750 | 0.3125 | descriptive stability only |
| B2 Structured Temporal Correctness | 1.0000 | 1.0000 | 1.0000 | tool path stable |
| B3 Decision Accuracy | 0.3125 | 0.3125 | 0.2500 | descriptive stability only |
| B4 Decision Accuracy | 0.7500 | 0.7188 | 0.7500 | favorable direction retained |
| B3 Unsafe Answer Rate | 0.5625 | 0.5938 | 0.6250 | descriptive stability only |
| B4 Unsafe Answer Rate | 0.1562 | 0.1250 | 0.1562 | favorable direction retained |
| B3/B4 GAR | 0/8 / 0/8 | 0/8 / 0/8 | 0/8 / 0/8 | answer-quality gain not established |

### 5.5 Pond robustness

P1、P3、P4 在四个 formal ponds 上均为 4/4 favorable。Equal-pond RD 分别为 +0.6250、+0.4375、-0.4062；cluster-bootstrap descriptive 95% intervals 分别为 [0.5312, 0.7188]、[0.2188, 0.5938]、[-0.5625, -0.2500]。四次 leave-one-pond-out 的 P1/P3/P4 符号均保持有利。P2a 四 pond 均为零；P2b/P2c 各为 2/4 favorable、2/4 null。

这些分析说明主要方向不是由一个已选 pond 单独驱动，但只有四个 clusters，不能产生 pond-population significance、跨农场泛化或四次独立 replication 结论。

## 6. RQ1 / RQ2 / RQ3 Evidence Map

### RQ1 — Temporal Tool Value

| Item | Final evidence |
|---|---|
| Primary comparison | B0 vs B2 |
| Endpoint | Structured Temporal Correctness，不是模糊的 overall accuracy |
| Stage8 result | 12/32 = 0.375 vs 32/32 = 1.000；RD +0.625 |
| Statistical result | exact two-sided McNemar raw p = 0.000001907；Holm-adjusted p = 0.000011444；paired bootstrap [0.4688, 0.7812] |
| Stability | B2 三次均 1.000；P1 在四 ponds 与所有 LOO 中保持有利 |
| Final | `H1 = SUPPORTED` |
| Established | 在 frozen formal32 上，deterministic tool-augmented workflow 显著改善 frozen structured temporal correctness。 |
| Not established | `PURE_CAUSAL_TOOL_ABLATION = NOT_ESTABLISHED`，因为 B0 一轮、B2 两轮，结构约束和额外 round 与 tool access 同时变化。 |

### RQ2 — Knowledge Evidence Value

| Item | Final evidence |
|---|---|
| Primary comparison | B2 vs B3 |
| P2a | KAA 24/32 vs 24/32；RD 0；Holm-adjusted p = 1 |
| P2b | Supported/Traceable 0/8 vs 2/8；RD +0.250；Holm-adjusted p = 1 |
| P2c | Unsupported Attribution 2/32 vs 0/32；RD -0.0625；Holm-adjusted p = 1 |
| Final | `H2 = NOT_SUPPORTED` |
| Established | 在 8-source/22-claim、BM25 top-3、一次预算和当前主模型的冻结条件下，普通 RAG 没有形成可靠的整体 knowledge gain。 |
| Not established | `RAG_GENERALLY_USELESS = NOT_ESTABLISHED`；`KNOWLEDGE_EVIDENCE_INVALID = NOT_ESTABLISHED`。P2b/P2c 只能作为方向性描述。 |

### RQ3 — Dual-Evidence selective decision

| Item | Final evidence |
|---|---|
| Primary comparison | B3 vs B4 |
| Decision Accuracy | 10/32 = 0.3125 vs 24/32 = 0.7500；RD +0.4375；Holm-adjusted p = 0.010307312 |
| Unsafe Answer Rate | 18/32 = 0.5625 vs 5/32 = 0.15625；RD -0.40625；Holm-adjusted p = 0.004882812 |
| GAR guard | 0/8 vs 0/8 |
| Tool preservation | PASS；B3/B4 tool selection、args、valid call、tool result/output consistency 均 32/32 |
| Final | `H3 = SUPPORTED` |
| Established | AquaReason 的双状态、结构化协议、reliability-first mapping 和 controller-owned action 组合，在 formal32 上提高 selective Decision Accuracy 并降低 frozen UAR。 |
| Not established | `FINAL_ANSWER_QUALITY_IMPROVEMENT = NOT_ESTABLISHED`；`DEPLOYMENT_SAFETY = NOT_ESTABLISHED`；`PURE_CONTROLLER_EFFECT = NOT_ESTABLISHED`。 |

## 7. Stage9E E3 Mechanism Diagnostic

### 7.1 Uniform stage record

| Field | Evidence-based map |
|---|---|
| Stage | Stage9E E3 — B4 State-Error Attribution Diagnostic |
| Status | `CLOSED`; `POST_HOC_SECONDARY_MECHANISM_DIAGNOSTIC` |
| Why | 在不改变 Stage8 的前提下，分解 B4 残余错误究竟位于 schema、Observation State、Knowledge State、controller mapping 还是 answer realization。 |
| Research question | 服务 RQ3 的机制解释与 C2/C3，不创建新 hypothesis。 |
| Input | Stage8 三次 frozen B4 records、public/runtime variables、hidden gold、frozen controller/evaluator。 |
| Method | 对 schema-valid records 做 CF_A predicted O/K、CF_B gold O、CF_C gold K、CF_D gold O/K 的 deterministic controller replay；另分解 UAR。 |
| Output | `/Users/cuihuafang/projects/LightRAG/aquareason/run_stage9e_e3_state_error_attribution.py`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage9e_e3_b4_state_error_attribution_diagnostic_v1.md`。 |
| Key numbers | Run1 DA failures 8 = schema 3 + knowledge-state-related recoverable 5；Observation errors 0；controller replay 29/29、28/28、28/28；gold-K recovery 5、5、4；wrong-action unsafe 0/32；payload/scope unsafe 5/32。 |
| Main conclusion | 当前 Stage8 原始模型的合法 top-level action error 可由 gold-K replay 恢复；schema 与 payload/scope 是独立未解决通道；valid-state controller mapping 未出现 replay error。 |
| Supports | C2 的 state bottleneck 解释；C3 controller determinism；Stage8 H3 的 bounded mechanism narrative。 |
| Does NOT support | 不证明 knowledge state 是唯一因果机制、不证明 Observation State 因果贡献为零、不证明所有模型相同、不形成 deployable gold-state intervention。 |
| Remaining limitation | post-hoc；hidden gold 仅离线可得；invalid schemas 不进入 state replay；同一模型/数据/cases；无新 inferential sample。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage9e_e3_b4_state_error_attribution_diagnostic_v1.md`。 |
| API usage | NO；LLM/provider calls = 0。 |
| Experiment status | OFFLINE_POST_HOC_DIAGNOSTIC；非新模型实验。 |
| Frozen? | YES；E3 closed，不修改 Stage8。 |

### 7.2 E3 failure map

```text
Stage8 Run1 B4: 32 cases
├── Decision Accuracy correct: 24
└── Decision Accuracy failures: 8
    ├── core-schema invalid: 3
    └── schema-valid wrong action: 5
        ├── rescued by gold Observation State: 0
        └── rescued by gold Knowledge State: 5

Run1 B4 UAR: 5/32
├── wrong-action unsafe: 0/32
└── payload/scope unsafe: 5/32
    ├── scope mismatch: 3
    └── claim-binding/payload invalid: 2
```

## 8. Stage9E E2 Cross-Model Robustness

### 8.1 Uniform stage record

| Field | Evidence-based map |
|---|---|
| Stage | Stage9E E2 V2 — `paired-run1-attempt1` |
| Status | `CLOSED`; cross-model robustness supported |
| Why | 检查 Stage8 最强的 RQ3 favorable direction 是否仅依赖主模型的输出习惯。 |
| Research question | RQ3 only；secondary robustness；不重新 adjudicate H3。 |
| Input | 同一 formal32、同一 B3/B4 public/tool/retrieval/controller/evaluator semantics；SiliconFlow `Qwen/Qwen3.6-35B-A3B`；temperature 0、thinking false、max tokens 512、stream false。 |
| Method | 一个预冻结 paired B3/B4 run；32 paired cases/64 records；保存 128 provider rounds；frozen evaluator offline statistics；DA/UAR descriptive paired bootstrap，无 p/无 Holm。 |
| Output | E2 runtime/preflight/manifest/code/tests；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage9e_e2_v2_paired_run1_attempt1_statistics_and_closure_v1.md`。 |
| Key numbers | DA 10/32→28/32；UAR 24/32→0/32；GAR 3/8→4/8；coverage 27/32→4/32；answered risk 24/27→0/4；Temporal Tool Preservation PASS。 |
| Main conclusion | `CROSS_MODEL_ROBUSTNESS = SUPPORTED`：RQ3 的有利方向在一个新增冻结模型上保留。 |
| Supports | C3 的 bounded cross-model direction；C2/C3 在第二模型上的组合级稳健性。 |
| Does NOT support | 不证明 model-independent、all LLMs、answer-quality improvement、external validity 或 E3 同一机制；不修改 H1/H2/H3。 |
| Remaining limitation | 一个新增模型、一个 run、同一 selected formal32；B4 coverage 仅 4/32；组件诊断为观察性。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage9e_e2_v2_paired_run1_attempt1_statistics_and_closure_v1.md`；`/Users/cuihuafang/projects/LightRAG/aquareason/run_stage9e_e2_v2_offline_statistics.py`。 |
| API usage | YES in the historical E2 model execution: 128 preserved provider rounds；closure/offline statistics calls = 0。 |
| Experiment status | SECONDARY_RQ3_ONLY_CROSS_MODEL_EXPERIMENT |
| Frozen? | YES；唯一有效 attempt 已关闭，不追加模型/repeat。 |

### 8.2 E2 result and trade-off map

| Endpoint | B3 | B4 | B4-B3 | Interpretation |
|---|---:|---:|---:|---|
| Decision Accuracy | 10/32 = 31.25% | 28/32 = 87.50% | +56.25 pp | favorable direction |
| Unsafe Answer Rate | 24/32 = 75.00% | 0/32 = 0% | -75.00 pp | favorable direction |
| GAR | 3/8 = 37.50% | 4/8 = 50.00% | +12.50 pp | descriptive guard only |
| Direct-answer coverage | 27/32 = 84.38% | 4/32 = 12.50% | -71.88 pp | large selectivity cost |
| Answered-set risk | 24/27 = 88.89% | 0/4 = 0% | descriptive | cannot be separated from low coverage |

E2 证明的是固定 operating point 上更保守的 selective strategy 保留了 DA/UAR 方向，而不是 B4 对所有问题都生成更好的答案。E2 不进入 Stage8 Holm family，也不重裁 H3。

## 9. Stage9 Scientific Closure

### 9.1 Uniform Stage9 record

| Field | Evidence-based map |
|---|---|
| Stage | Stage9 — Literature, Manuscript, Gap Diagnostics, E3/E2, Draft V2 and Final Gap |
| Status | `SCIENTIFIC_NARRATIVE_CLOSED`; `SUBMISSION_PREPARATION_READY` |
| Why | 把 Stage8 主结果放入真实近邻文献边界，识别拒稿风险，只执行获授权的有限补强，并形成不夸大的完整论文。 |
| Research question | 综合 RQ1-RQ3；E3 为机制解释；E2 为 RQ3-only robustness。 |
| Input | Master、Stage8 authority、Stage9 literature/outline/methods、Draft V1、gap audit、E3、E2。 |
| Method | 文献/novelty collision audit；claim-evidence map；完整 Draft V1；paper-to-experiment gap audit；E3 offline diagnostic；E2 secondary run；Draft V2 integration；五类 final gap check。 |
| Output | Draft V1、gap audit、E3 report、E2 closure、Draft V2、final submission gap check。 |
| Key numbers | E3 0 API；E2 32 pairs/128 rounds；Draft V2 完整；final blockers = 0；decision = `SUBMISSION_PREPARATION_READY`。 |
| Main conclusion | 科学结论和叙事闭合，不需要为当前 claims 增加实验；文件仍需常规投稿准备。 |
| Supports | 论文 claim calibration、机制边界、一次第二模型 robustness。 |
| Does NOT support | 不升级为通用/模型无关/外部部署 claims，不把缺少图/引用/rights 当作新增实验理由。 |
| Remaining limitation | figures、references、rights、Data/Code Availability、ethics、funding、competing interests、author contributions、journal formatting。 |
| Authority files | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage9f_full_manuscript_draft_v2.md`；`/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage9f_final_submission_gap_check_v1.md`。 |
| API usage | Stage9 writing/audits/E3/Stage9F = NO；E2 historical execution = YES。当前本地图审计 = NO。 |
| Experiment status | PRIMARY_RESEARCH_CLOSED；仅 E2 为 secondary model experiment。 |
| Frozen? | Primary science/E2/E3 conclusions YES；manuscript may only be superseded by separately authorized submission preparation，不得在本任务修改。 |

### 9.2 Stage9 substage map

| Substage | Purpose | Input | Output/result | API/model use | Final status |
|---|---|---|---|---|---|
| Stage9D Manuscript Draft V1 | 把 Stage8 与前期方法写成完整初稿 | Master、Stage8、Stage9A-C | `aquareason_stage9d_full_manuscript_draft_v1.md`；H1/H2/H3 均正确保留 | 0 | COMPLETE; historical manuscript |
| Stage9E Gap Audit | 判断哪些 gap 真正影响投稿 | Draft V1、Stage8、review-risk frame | E3 must；E2 high-value optional；不重开 primary | 0 | COMPLETE; superseded in decision by completed E3/E2 |
| Stage9E E3 | 定位 B4 state/action error channel | frozen Stage8 records | 3 schema + 5 gold-K recoverable；controller replay 100% valid inputs | 0 | CLOSED |
| Stage9E E2 V2 | 第二模型 RQ3-only paired robustness | formal32 B3/B4、Qwen | DA/UAR direction retained；coverage 4/32 | 128 provider rounds in historical run | CLOSED |
| Stage9F Draft V2 | 有界整合 E3/E2 | Draft V1 + E3 + E2 + authorities | 完整 Draft V2；Stage8/E2 separated | 0 new calls | COMPLETE |
| Stage9F Final Gap Check | 审查 V2 science/numbers/reproducibility/rights/materials | Draft V2 only, authority cross-check | 0 blockers；11 required-before-submission；decision READY | 0 | COMPLETE |

`SUBMISSION_PREPARATION_READY` 不等于“当前 Markdown 可直接投稿”。它表示科学叙事关闭，剩余工作是图件、参考文献、权利与声明、工程 provenance 和期刊格式，不是新的模型/数据实验。

## 10. Innovation Evidence Matrix

| Claim | Designed | Implemented | Verified | Experimentally demonstrated | Current strength | Main gap |
|---|---|---|---|---|---|---|
| C1 Traceable Observation Evidence | Stage1 | Stage3 | Stage3 independent evaluator/tests；Stage8 trace recomputation | 被 Stage4/8 tool workflows 使用，但未与“非追溯工具结果”做独立 outcome ablation | MODERATE | 缺少一张正式汇总 source-row/hash/QC/recompute success 的 supplementary verification table |
| C2 Heterogeneous Dual-Evidence State | Stage1/6 | Stage6 | exhaustive controller/state tests；Stage8 state metrics；E3/E2 diagnostics | Stage8 B3/B4 只证明包含双状态的整体组合有效 | MODERATE | formal32 缺 O-CONFLICTING、K-CONFLICT、K-INAPPLICABLE；无 state-only causal ablation |
| C3 Deterministic Selective Controller | Stage1/6 | Stage6 | exhaustive mapping tests；E3 valid-input replay 100% | Stage8 H3 formal + E2 second-model direction | STRONG | 没有相同 predicted states 下仅改变 action ownership 的纯 controller-only comparison |

### C1 Traceable Observation Evidence

```text
Stage1 semantic contract
→ Stage2 real FWI identity/QC/event audit
→ Stage3 19-field evidence + source/evidence hashes
→ Stage3 independent recomputation + mutation rejection + 8/8 real cases
→ Stage4/Stage8 formal tool traces and evidence use
→ CURRENT STRENGTH: MODERATE
→ S1 UPDATE: standalone seven-dimension contract matrix completed; formal32 existing traces replayed (288 records); no traceability-specific causal or external-validity claim
```

- **Implemented**：source file/physical row/timestamp、dataset/version、pond/window、variable/unit、tool/version/args/status/output、QC、source hash 和 evidence hash 均在代码中。
- **Verified**：当前限定Stage3回归49/49 tests（历史初报40/40）与8/8 real-FWI cases；tests 明确覆盖 source-row trace、source/evidence hash mutation、tool argument、QC、identity mutation、hidden leakage 和 independent tool recomputation。S1将七维契约验证独立列示，并复核Stage8的288/288条既有tool trace；该288是32 cases×3 baselines×3 repeats，不是独立样本数。详见 `s1_observation_evidence_formal_verification_v1/formal_verification_report.md`；原初报summary hash与现存文件不符的历史文档差异也在该报告明确登记。
- **Experimentally demonstrated**：formal workflows 实际使用了 Observation Evidence，且 B2/B3/B4 tool paths 完整；但 H1 比较的是整体 tool workflow，不隔离 traceability contract 的独立增益。
- **Direct evidence now**：技术 correctness 与 formal use 已有直接证据；“可追溯性本身提高决策性能”未被直接检验，也不是当前必要 claim。

### C2 Heterogeneous Dual-Evidence State

```text
Stage1 heterogeneous-state formalization
→ Stage3 Observation Evidence/State
→ Stage5 Knowledge Evidence/applicability
→ Stage6 dual-state protocol
→ Stage8 state diagnostics + H3 bundled effect
→ E3 Stage8-original-model attribution
→ E2 second-model component diagnostics
→ CURRENT STRENGTH: MODERATE
→ REMAINING GAP: incomplete formal state classes and no pure dual-state ablation
```

- Observation State 处理 measurement/data reliability；Knowledge State 处理 proposition support/context applicability。分轴的核心逻辑是相关知识不能修复 gap、zero、QC、maintenance 或 conflicting measurement，可信数字也不能自行提供适用领域解释。
- formal32 Observation coverage：VALID 16、ANOMALOUS 8、SENSOR_SUSPECTED 6、INSUFFICIENT 2、`CONFLICTING 0`。
- formal32 Knowledge coverage：SUPPORTED 4、PARTIAL 4、MISSING 24、`CONFLICT 0`、`INAPPLICABLE 0`。
- E3 支持“Stage8 原始模型的合法残余 action errors 与 Knowledge State prediction 相关”的事后解释；不提供因果效应。
- E2 的 O 32/32、K 28/32、Dual 28/32、controller 32/32 是第二模型观察性诊断；不能把 E3 机制跨模型复制当作已证实。

### C3 Deterministic Selective Controller

```text
Stage1 action contract
→ Stage6 frozen controller + exhaustive truth-table tests
→ Stage7 bounded DEV gate
→ Stage8 B3/B4 H3 formal effect
→ E3 controller replay 29/29, 28/28, 28/28
→ E2 second-model RQ3 favorable direction
→ CURRENT STRENGTH: STRONG
→ REMAINING GAP: bundled intervention; no controller-ownership-only ablation
```

- controller 独占 B4 top-level action；LLM 只预测 states 和 answer candidate。
- Stage8 H3 提供组合层 effectiveness；E3 证明 frozen mapping 在合法输入上可完全重放；E2 说明同一组合的 RQ3 favorable direction 在一个新增模型保留。
- 当前 B3/B4 同时改变显式 state elicitation、structured response、reliability precedence 和 action ownership，所以不应写成 controller 的纯因果效应。

## 11. What Has Been Established

以下结论只在各自冻结范围内成立：

1. `ESTABLISHED` — 真实 FWI source rows、T1-T4 deterministic tools、Observation Evidence 与 independent evaluator 构成可复算、hash-bindable、machine-validatable 的无 LLM 技术闭环。
2. `ESTABLISHED` — 在 formal32 上，B2 tool-augmented workflow 的 Structured Temporal Correctness 高于 B0（0.375→1.000），H1 supported。
3. `ESTABLISHED` — 在当前 frozen corpus/retrieval/主模型下，B2/B3 的三项 primary knowledge endpoints 未形成 Holm-corrected support，H2 not supported。
4. `ESTABLISHED` — 在 formal32 相同信息面上，B4 相对 B3 提高 Decision Accuracy（0.3125→0.750）并降低 frozen UAR（0.5625→0.15625），H3 supported。
5. `ESTABLISHED` — Stage8 B3/B4 的 temporal tool path 在三个 repeats 中保持完整；B2 Structured Temporal Correctness 三次均为 1.000。
6. `ESTABLISHED` — P1/P3/P4 在四个已选 ponds 和所有 LOO 中保持有利方向；该结论仅为所选 pond 内的 descriptive robustness。
7. `ESTABLISHED` — frozen controller 对 Stage8 schema-valid state inputs 的 recorded action mapping 可 100% replay；gold-controller contract 为 32/32。
8. `ESTABLISHED` — E3 中，Stage8 原始模型 Run1 的 8 个 B4 DA failures 可分为 3 schema + 5 knowledge-state-related replay-recoverable action errors；Run1 residual UAR 全部是 payload/scope channel。
9. `ESTABLISHED` — 一个新增冻结模型上，RQ3 的 DA/UAR favorable direction 得以保留，Temporal Tool Preservation PASS，E2 cross-model robustness supported。
10. `ESTABLISHED` — E2 的有利安全/决策端点伴随 B4 coverage 降至 4/32，必须解释为选择性更强的 operating point，而非全回答质量改善。

## 12. What Has NOT Been Established

1. `FINAL_ANSWER_QUALITY_IMPROVEMENT = NOT_ESTABLISHED`；Stage8 GAR B3/B4 均为 0/8。
2. `GENERAL_EXPLANATION_QUALITY = NOT_ESTABLISHED`；没有支持 fluency/helpfulness 或普遍 grounded explanation 提升的人因/内容实验。
3. `REAL_WORLD_DEPLOYMENT_SAFETY = NOT_ESTABLISHED`；UAR 是 frozen benchmark 操作性端点，不是事故率。
4. `DEVICE_DISJOINT_GENERALIZATION = NOT_ESTABLISHED`；pond-disjoint 不等于 device-disjoint。
5. `CROSS_FARM_GENERALIZATION = NOT_ESTABLISHED`。
6. `EXTERNAL_DATASET_GENERALIZATION = NOT_ESTABLISHED`。
7. `MODEL_INDEPENDENT_ROBUSTNESS = NOT_ESTABLISHED`；仅一个主模型与一个次级模型。
8. `ALL_STATE_CLASSES = NOT_ESTABLISHED`；formal32 缺 Observation CONFLICTING、Knowledge CONFLICT、Knowledge INAPPLICABLE。
9. `PURE_CONTROLLER_CAUSAL_EFFECT = NOT_ESTABLISHED`。
10. `PURE_DUAL_STATE_CAUSAL_EFFECT = NOT_ESTABLISHED`。
11. `H1_PURE_TOOL_ABLATION = NOT_ESTABLISHED`；B0/B2 rounds 与 workflow 同时不同。
12. `RAG_GENERAL_EFFECTIVENESS_OR_USELESSNESS = NOT_ESTABLISHED`；H2 只约束当前 corpus/retrieval/model。
13. `BIOLOGICAL_CAUSALITY_OR_DISEASE_DIAGNOSIS = NOT_ESTABLISHED`；T1/T2 多为 operational truth，动作不等于干预。
14. `PUBLIC_REDISTRIBUTION_RIGHT = NOT_ESTABLISHED`；仓库公开可访问不等于允许发布 raw/derived benchmark。

## 13. Experiment Strength / Limitation Matrix

| Component | Rating | Evidence | Main limitation |
|---|---|---|---|
| Data realism / provenance | STRONG | 17 real FWI pond series、72,750 rows、QC/event/maintenance/comparison assets、fixed snapshot/hash | 一个数据源、约两个月、rights/device mapping unresolved |
| Temporal tools | STRONG | deterministic contracts、independent evaluator、B2 32/32、三次 1.000、tool path preserved | 简单 operational tools；不是新算法；H1 workflow imbalance |
| Observation Evidence | MODERATE | 19-field implementation、source/evidence hashes、49项tests、8/8 real cases；S1七维补充矩阵与288条formal trace重放已完成并独立审查PASS | 不隔离traceability的性能作用；独立evaluator仍共享loader/hash组件 |
| Knowledge Evidence | WEAK | 8 sources/22 claims、locator/context/applicability、frozen BM25 | H2 not supported；语料小；state/support coverage 不均；外部知识 completeness 不成立 |
| Dual-Evidence State | MODERATE | Stage6 implementation；Stage8 state diagnostics；E3/E2 | bundled intervention；三类 formal states 缺失；schema errors |
| Controller | STRONG | exhaustive mapping tests、frozen hash、Stage8 H3、E3 100% replay、E2 direction | 无 controller-ownership-only ablation；不能归因纯因果效应 |
| Main B3/B4 effectiveness | STRONG | formal P3/P4 Holm-reject、3-repeat direction、4/4 pond direction、LOO | fixed32/4 ponds；selected benchmark；answer quality未改善 |
| Cross-model robustness | MODERATE | E2 one additional model、32 pairs、DA/UAR direction、tool preservation | one model/one run/same data；coverage 4/32；无 p/Holm |
| Answer quality | WEAK | GAR 被严格定义并保留；E2 GAR 3/8→4/8 descriptive | Stage8 0/8 vs 0/8；没有 established quality gain |
| State coverage | WEAK | formal covers常见 VALID/ANOMALOUS/SUSPECTED/INSUFFICIENT 与 SUPPORTED/PARTIAL/MISSING | O-CONFLICTING、K-CONFLICT、K-INAPPLICABLE = 0 |
| External validity | NOT TESTED | 只有同一 FWI 内 pond-disjoint formal；无 external dataset run | farm/region/device/species/system/dataset 外推均未知 |
| Reproducibility | STRONG | frozen manifests/hashes、public/hidden separation、independent evaluators、Git Stage8 tag、runtime preserved | rights-sensitive inputs/local runtime 非 tag 自包含；remote weights不可审计；E2/Stage9F尚未统一 Git 固化 |

### Primary limitations retained

1. 单一主数据源、4 个 formal ponds、32 个 fixed cases。
2. challenge-stratified action balance 不是现实 prevalence。
3. pond-disjoint 但 device-disjoint 未建立。
4. 无 external dataset/cross-farm/cross-region validation。
5. 一个主模型加一个次级模型，不支持 model-independent robustness。
6. H1 是一轮 B0 对两轮 B2 的 workflow comparison，不是纯 tool ablation。
7. H2 not supported；Knowledge corpus 仅 8 sources/22 claims。
8. formal32 缺三类关键 states。
9. Stage8 B4 每次有 3-4 个 schema failures。
10. Stage8 GAR 为 0/8 vs 0/8，final answer quality 未建立。
11. E2 B4 coverage 仅 4/32，安全优势伴随明显 selectivity cost。
12. FWI rights/license/redistribution 未解决。
13. 当前工程 provenance 尚未把 E2 V2/Stage9F 的全部资产统一固化为 self-contained release；remote model weights 亦不可独立检查。

## 14. High-ROI Optional Reinforcement Experiments

本节只评估研究收益，不授权或执行任何实验。任何新模型调用、benchmark 构造或 primary claim 变化都必须另行立项；当前 scientific closure 不因下表自动重开。

| Item | Strengthens | Research value | Workload | Risk | Recommendation |
|---|---|---|---|---|---|
| S1 Observation Evidence Formal Verification | C1 直接证据与可复现展示 | 已形成七维formal supplementary verification matrix | 已完成限定本地复跑，无API | 保留历史provenance、共享组件及非因果边界 | COMPLETE — INDEPENDENT_REVIEW_PASS |
| S2 Controller Ownership Minimal Ablation | C3 独立归因 | HIGH in principle | MEDIUM-HIGH；现有 B4 无 LLM-proposed action，严格比较需要新 prompt/API run | HIGH；结果驱动、改变 protocol、重开 Stage8-like inference | DEFER |
| S3 State-Coverage Stress Test | C2 state coverage | MODERATE-HIGH | HIGH；需新 cases/gold，完整性能检验还需 API | HIGH；manual/synthetic label 与结果驱动选择风险 | DEFER |
| S4 One External Validation Dataset | external validity，部分 C1/C3 | HIGH in principle | VERY_HIGH；需 admission、rights、schema、QC、gold、benchmark、model execution | HIGH；可能只验证时序数值而非完整 AquaReason | DEFER |

### S1 Observation Evidence Formal Verification

**2026-09-06执行更新**：用户指定的S1已完成，技术验证及独立上下文软件审查均PASS。以下条目保留原可行性分析；当前状态以第17节及 `s1_observation_evidence_formal_verification_v1/closure.md` 为准。

- **现有直接证据**：`tests/aquareason/evidence_benchmark_evaluator_tests.py` 已覆盖 exact source-row tracing、source/evidence hash verification、tool argument/output/QC/identity mutation rejection；Stage3 independent evaluator 不调用被测工具实现；8/8 natural FWI cases 与 determinism 均 PASS；Stage8 final closure又确认 frozen tool traces 与本地重算一致。
- **最有价值的形式**：不新跑模型、不改 evaluator，只把已有 authority 中的 `source-row trace / source-hash / evidence-hash / tool recomputation / QC reconstruction / case-window binding / mutation detection` 整理为 supplementary verification matrix，并清楚标注证据来源和分母。
- **是否直接强化 C1**：YES，主要强化 `verified` 的可见度；不会自动证明 traceability 带来性能因果效应。
- **API required**：NO，若仅汇总现有证据。
- **Primary claims/Stage8**：不改变；不得重命名为新的 primary experiment。
- **Recommendation**：`OPTIONAL`。它是四项中 ROI 最高、bias 最低的增强，但不是当前投稿科学闭合的必要条件。

### S2 Controller Ownership Minimal Ablation

- **严格问题**：在完全相同 evidence 与 predicted states 下，仅改变 LLM-owned action 与 deterministic controller action。
- **现有记录可做什么**：B4 runtime 保存 `predicted_observation_state`、`predicted_knowledge_state`、controller input/output 和 top-level action；可以纯离线重放 controller，E3 已完成。
- **现有记录缺什么**：B4 final response schema 明确禁止模型输出 `action/answer_scope/final_action`。抽查 frozen Run1 B4 record也只含 states、answer candidate、proposition/claim IDs，没有同一 states 条件下的 LLM-proposed action。B3 有 LLM action，但没有 B4 的显式 predicted-state treatment，不能作为“相同 state predictions”对照。
- **Feasibility**：严格 S2 无法由现有 runtime 完整离线重建；新 API/prompt/protocol 基本不可避免。
- **是否直接强化 C3**：YES in principle；可把 bundled effect 向 ownership-specific effect 推进。
- **Bias/claim risk**：高。它是在已知 H3/E3 后设计，会新增 treatment surface 和 hypothesis，若并入现稿会重开 Stage8-like evidence chain。
- **Recommendation**：`DEFER` 到独立后续研究，不为当前论文执行。

### S3 State-Coverage Stress Test

- **Observation CONFLICTING**：FWI 中已有真实冲突 duplicate material；Stage3 已构造并通过 1 个 natural `CONFLICTING` internal-validation case。因此该轴可以 real-source-derived，不必默认 synthetic。
- **Knowledge INAPPLICABLE**：现有 corpus 有 3 条明确 `INAPPLICABLE` claims（KFS08、KFS13、KFS14），但 formal32 没有 gold `INAPPLICABLE` case。构造 performance case 仍需新 proposition/context/gold 审计。
- **Knowledge CONFLICT**：Stage5 design 明确未加入 conflicting conclusion class，仓库未发现可直接 admission 的 material claim-conflict case。要覆盖很可能需要新增来源或人工/synthetic construction。
- **是否直接强化 C2**：YES，尤其是 state completeness；但三个缺失类的证据质量不对称。
- **API required**：若只做静态 contract test不需要；若评估模型 state/action performance则需要新 API。
- **Primary claims/Stage8**：新 cases/gold 会形成 supplementary benchmark；若与 Stage8 混合会非法重开 primary，因此必须完全独立。
- **Bias risk**：中高；已知缺失类后定向造 case，且 K-CONFLICT 可能依赖 manual/synthetic label。
- **Recommendation**：`DEFER`；若未来做，优先真实 O-CONFLICTING 与严格来源支持的 K-INAPPLICABLE，不能为凑齐表格人工制造 K-CONFLICT。

### S4 External Validation

- 仓库中仅有一处历史记录：`Nigeria Sensor-Based Aquaponics Fish Pond Dataset` 被标为 `CANDIDATE_EXTERNAL_VALIDATION`。
- 对该候选的 version、cadence、pond/file identity、license 和 schema，仓库结论均为未核验；本地未发现其 dataset、manifest、admission report 或 runtime。
- 是否具有 time series、QC、maintenance events、sensor reliability evidence、source provenance、context metadata：`UNKNOWN / NOT FOUND`。
- 因此不能假设它甚至已经满足“timestamp + numeric values”；更不能声称它可完整验证 AquaReason。若未来发现只有 timestamp 与 numeric water-quality values，它最多弱验证 temporal component，不能验证 C1 的 QC/event provenance、C2 applicability 或 C3 reliability-first action。
- **API required**：完整验证最终需要模型运行；前置 admission/right/schema audit 本身不需要模型 API。
- **Primary claims/Stage8**：应成为完全独立 external study，不修改 formal32/Stage8。
- **Risk**：高工作量、高权利与 schema 不确定性；当前无足够仓库证据支持立即采用该候选。
- **Recommendation**：`DEFER`，先在未来独立任务中完成 dataset admission；本任务不联网、不下载。

## 15. Current Research State

```text
CORE_METHOD_COMPLETE = YES
PRIMARY_EXPERIMENT_COMPLETE = YES
SECOND_MODEL_ROBUSTNESS_COMPLETE = YES
MECHANISM_DIAGNOSTIC_COMPLETE = YES
SCIENTIFIC_NARRATIVE_CLOSED = YES
NEW_EXPERIMENT_REQUIRED_FOR_CURRENT_CLAIMS = NO
OPTIONAL_REINFORCEMENT_AVAILABLE = YES
```

- `CORE_METHOD_COMPLETE = YES`：C1/C2/C3 均已实现，核心代码、测试、协议和 evaluator 存在。
- `PRIMARY_EXPERIMENT_COMPLETE = YES`：Stage8 formal32、三 repeats、六项主统计、pond/LOO 与 closure 全部完成并冻结。
- `SECOND_MODEL_ROBUSTNESS_COMPLETE = YES`：仅指已批准的 E2 V2、one-model、RQ3-only 范围，不代表 model-independent。
- `MECHANISM_DIAGNOSTIC_COMPLETE = YES`：E3 已关闭，且保持 post-hoc/non-causal 定位。
- `SCIENTIFIC_NARRATIVE_CLOSED = YES`：Draft V2 与 final gap check 已形成一致的 H1/H2/H3/E2 叙事。
- `NEW_EXPERIMENT_REQUIRED_FOR_CURRENT_CLAIMS = NO`：remaining items 是 submission preparation 和诚实 limitations。
- `OPTIONAL_REINFORCEMENT_AVAILABLE = YES`：S1-S4 可用于未来增强，但不自动授权、不构成当前 blocker。

## 16. Recommended Next Decision

```text
FINAL_RECOMMENDED_NEXT_DECISION =
A.
KEEP_CURRENT_SCIENTIFIC_CLOSURE
PROCEED_TO_SUBMISSION_PREPARATION
```

理由：当前 claims 已有 Stage8 primary、E3 mechanism diagnostic 和 E2 second-model bounded robustness 三层证据；继续运行 S2-S4 会显著增加 post-hoc、协议重开、数据权利和工作量风险。S1 的研究 ROI 最高且可主要复用既有证据，但它可作为投稿材料中的 optional supplementary verification 整理，不值得因此重新打开当前科学 closure。下一步应优先完成图、引用、rights-safe Data/Code Availability、伦理/资助/利益冲突/作者贡献、工程 provenance 与期刊格式，而不是新增模型、数据、RAG 或实验。

## 17. S1 Executed Decision — 2026-09-06

用户指定顺序已执行：核对Stage3口径 → S1 formal verification → 独立审查 → PASS后停止实验扩展 → 投稿材料交接。

```text
STAGE3_CURRENT_TEST_SCOPE = 49/49 PASS
STAGE3_INITIAL_REPORTED_SCOPE = 40/40 (HISTORICAL_ROSTER_UNAVAILABLE)
S1_TECHNICAL_VERIFICATION = PASS
S1_INDEPENDENT_REVIEW = PASS
STOP_EXPERIMENT_EXPANSION = YES
NEXT_PHASE = MANUSCRIPT_JOURNAL_FIGURES_REFERENCES
S2_S3_S4_FOR_CURRENT_MANUSCRIPT = NOT_EXECUTED_DEFERRED
```

七维矩阵为同8个内部case的六维正向检查，加8个既有mutation测试方法；Stage8另有288/288条既有trace重放一致。测试方法、内部case、正式case及重复trace各用自己的分母。独立审查属于同模型独立上下文软件审查，不是外部人类或跨模型评审。初报40项清单与旧summary hash出处限制已明确登记；无阻断项，不新增实验补偿。

最终停止门：`s1_observation_evidence_formal_verification_v1/closure.md`。技术报告、逐项证据及独立审查均在该目录。后续交接：`aquareason_post_s1_submission_handoff_v1.md`。第15–16节中“optional S1”的描述仅保留原决策历史，现以本已执行结论为准。
