# AquaReason Stage 1：研究问题与 Benchmark 设计 v1

- `CURRENT_STAGE = AQUAREASON_RESEARCH_PROBLEM_AND_BENCHMARK_DESIGN_ONLY`
- `DESIGN_BASIS_COMMIT = 7d86e12e2ad1cce920bd00d4ccbfae6223352d79`
- `DESIGN_BASIS_TAG = pre-aquareason-freeze-20260824`
- `ACTIVE_BRANCH = aquareason-v1`
- `PRIMARY_DATASET = FWI_CONTINUOUS_WATER_QUALITY_CANDIDATE_CONDITIONAL_ONLY`
- `DATA_FEASIBILITY = CONDITIONAL_PASS`
- `IMPLEMENTATION_AUTHORIZED = NO`
- `STAGE2_AUTHORIZED = NO`
- `STAGE1_REVIEW_RESULT = PASS_WITH_BOUNDED_CORRECTIONS`
- `MANDATORY_CORRECTION_GROUPS = 3`
- `FINAL_CLOSURE_REVIEW_RESULT = PASS_WITH_ONE_RESIDUAL_BOUNDED_CORRECTION`
- `RESIDUAL_CORRECTION = GOLD_RUNTIME_VISIBILITY_SEPARATION`

本文件是 Stage 1 唯一正式设计产物。它冻结研究问题、benchmark 与证据/动作 contract，不确认尚未经过文件级核验的数据事实，不实现 schema、工具、builder、evaluator、runner 或 controller，也不授权进入下一阶段。

## 1. Scope and Research Boundary

### 1.1 研究对象、主张与最小闭环

研究对象是真实水产养殖水质时间序列。暂定论文研究的是：在 DO、pH、temperature 以及数据实际存在的其他变量上，确定性时序工具、可复算 Observation Evidence、带场景适用性约束的 Knowledge Evidence，以及双证据状态驱动的选择性动作，能否改善工具选择、证据可验证性和安全的选择性回答。

最小研究闭环冻结为：

```text
water-quality time series + question
→ LLM selects deterministic temporal tool and arguments
→ deterministic tool output
→ Observation Evidence
→ knowledge retrieval when required and available
→ Knowledge Evidence and categorical applicability
→ S = (E_observation, E_knowledge) + decision guards
→ ANSWER / RECHECK / RETRIEVE / ABSTAIN
→ automatic evaluation
```

LLM 负责问题理解、工具与参数选择，以及根据当前允许证据预测 `E_observation` 和形成 `E_knowledge`。对于 B4，是否需要补充检索属于 controller 发出的 `RETRIEVE` action，LLM **不直接选择或覆盖顶层 action**；冻结的 deterministic controller 根据预测状态和 protocol-defined guards 唯一决定 `ANSWER / RECHECK / RETRIEVE / ABSTAIN`。B0–B3 没有该 controller，其顶层 action 由 LLM 直接选择。所有数值计算原则上由冻结版本的 deterministic tools 完成。LLM 不得自行替换、修正或重写工具输出中的数值事实。

### 1.2 仅保留的三个创新候选

1. **C1 — Observation Evidence Protocol**：将工具输入、参数、数据窗口、QC、输出和来源行绑定为可追溯、可复算、可 hash、可机器验证的正式观测证据。
2. **C2 — Dual-Evidence State Model**：严格区分“数据支持发生了什么/观测是否可信”和“领域知识是否支持进一步解释”，并显式组合两层状态。
3. **C3 — Evidence-State-Driven Selective Action**：把双证据状态映射到 `ANSWER / RECHECK / RETRIEVE / ABSTAIN`，使选择性决策可程序化评价。

不得为 V1 添加第四或第五个创新点。

### 1.3 AquaReason 验证什么，以及 B4 为什么不是普通 Tools + RAG

AquaReason 不验证“LLM 是否懂真实生态因果”或“是否能替代养殖专家”。它验证三段可证伪增量：确定性工具相对纯语言数值推理的价值；有来源且受 applicability 约束的知识证据相对无知识证据的价值；显式双证据状态和确定性选择性动作相对普通 `LLM + Tools + RAG` 的价值。

B4 不等于普通 `LLM + Tools + RAG`，因为 B4 必须同时具备并接受独立评分的：

```text
structured and hash-bound Observation Evidence
+ categorical Knowledge Evidence applicability
+ explicit E_observation and E_knowledge aggregation
+ deterministic state-to-action projection
+ machine-checkable evidence/action trace
```

B3 可以调用相同工具、取得相同工具输出、检索同一知识库并输出同一动作词表，但没有上述显式状态协议和 controller。若 B4 的增益来自不同模型、更多调用、更大检索预算、额外数据、hidden gold、人工特制提示或更宽知识库，则不能归因于 C1–C3。

### 1.4 Stage 1 九项核心回答

| 问题 | 冻结回答 |
|---|---|
| AquaReason 到底验证什么？ | 验证工具价值、applicability-aware Knowledge Evidence 价值和双证据选择性动作价值；不验证生物因果或生产控制。 |
| 为什么 B4 不等于普通 LLM + Tools + RAG？ | B4 的唯一核心增量是可机器验证的两类证据、categorical applicability、双状态和确定性 controller。 |
| 每类 case 的真值从哪里来？ | 直接事件/QC 记录、冻结的 operational definition、受控 injection manifest、预注册的 applicability adjudication；无可靠来源则为 weak 或 unknown。 |
| 哪些标签可靠？ | `HARD_GROUND_TRUTH` 可进入主要结果；`OPERATIONAL_GROUND_TRUTH` 可评价但只能支持操作性结论；`WEAK_LABEL` 单列；`UNKNOWN` 不进入普通 accuracy/F1。 |
| B0–B4 可访问什么？ | 由第 8 节权限矩阵固定；任何 baseline 均看不到 hidden gold。 |
| B3 与 B4 如何公平？ | 同模型、设置、数据、工具、预算、语料、检索、输入信息和输出动作空间；只改变 C1–C3。 |
| 如何自动判断动作正确？ | builder/evaluator 用 hidden expected states 与 UNKNOWN-target、公开一致的 `knowledge_required`、共享 runtime `retrieval_available` 和第 6 节规则生成唯一 gold action；B0–B4 均不能读取 hidden 部分。 |
| 如何防止 self-proving？ | label authority、agent tool 和 evaluator 分离；同一数学定义不可避免时降级为 operational truth，并收窄论文 claim。 |
| 哪些问题不属于本文？ | 通用诊断、生物因果、预测模型创新、控制/剂量、Multi-Agent、微调、多模态、数字孪生和生产闭环等均排除。 |

### 1.5 明确排除与旧资产边界

第一篇论文不研究：Multi-Agent、LLM fine-tuning/LoRA、水质预测模型创新、digital twin、simulator、AquaFeed、ROV、vision、audio、自动投喂/增氧/换水/用药控制、真实生产闭环、大规模专家评分或大规模知识图谱扩展。`MULTIVARIATE_RELATION` 不属于 V1 核心任务，不能恢复。

旧 LightRAG 的 source/claim/evidence registry、provenance、structured output、provider abstraction、logging、hash/manifest、experiment protocol 和 reproducibility 只能作为治理设计参考。旧 NR/SP/EC runner、`run_evidence_constrained_path_tests_v3.py`、formal three-path runner、旧 evaluator、旧 semantic/action regex、旧问题与标签、冻结 KB 实例和旧 evidence controller 均不得成为 AquaReason 核心实现。未来 AquaReason 必须拥有独立 dataset layer、temporal tools、benchmark、evaluator、runner 和 dual-evidence controller。

论文允许检验的 claim 仅为：

> 双层证据状态和可验证工具轨迹是否能改善水产水质时序问题中的工具选择、证据可验证性和选择性回答。

不得预先声称通用水产诊断、自动决策、专家替代、生物因果、任何“首次”泛化主张，或优于所有 agent。

## 2. Research Questions and Falsifiable Hypotheses

| RQ | 冻结问题 | 主比较 | 主要可观察结果 | 失败条件 |
|---|---|---|---|---|
| **RQ1 — Temporal Tool Value** | 确定性时序工具是否提高趋势、变化点和观测异常分析正确性，并降低纯语言数值推理错误？ | `B0 vs B2` | temporal correctness、tool selection/arguments、数值与工具输出一致性 | B2 在预注册主任务和主要指标上没有形成可信增益，或增益只来自额外输入而非工具。 |
| **RQ2 — Knowledge Evidence Value** | 在已有观测分析基础上，带来源和场景适用性约束的 Knowledge Evidence 是否提高解释的可追溯性/适用性并减少 unsupported 或不适用解释？ | `B2 vs B3` | knowledge attribution、supported/traceable explanation、unsupported attribution | B3 未改善上述指标，或改善只来自更多上下文/预算。 |
| **RQ3 — Dual-Evidence Value** | 显式 Observation/Knowledge Evidence 状态和双证据动作 controller 是否改善证据不足、观测可疑、知识缺失/不适用时的选择性动作？ | `B3 vs B4` | decision accuracy、unsafe-answer reduction、各动作召回、risk–coverage | B4 未形成足够增益、牺牲覆盖却不降低风险，或优势不能与额外信息/提示分离。 |

假设冻结为：

- **H1**：B2 在时序分析正确性、工具使用正确性或数值可验证性方面优于 B0。
- **H2**：B3 在知识归因、supported/traceable explanation 和 unsupported attribution reduction 方面优于 B2。
- **H3**：B4 在 selective decision、unsafe-answer reduction、recheck/retrieve/abstain correctness 或 evidence-state consistency 方面优于 B3。

`H1`、`H2`、`H3` 均允许失败，且 **`H3 MAY FAIL`**。若 H3 失败，不得通过无限 prompt tuning、增加 Multi-Agent、扩展 controller、增加 action、改 benchmark、改变 hidden gold、增加 B4 预算或选择性排除失败 case 来强行证明。允许的结论是负结果、无显著增益、仅在预注册子集有效，或 B4 的复杂性不值得。

三个 RQ 的干预变量分别是 temporal-tool access、knowledge-retrieval access、dual-evidence method access。模型、解码设置、原始 case、可见数据和相应 pairwise comparison 的非目标预算必须固定。最终统计单位、效应量和检验方法须在 Stage 2 看到真实 group/label 分布后预注册，本阶段不伪造样本量或功效。

## 3. Benchmark Task Taxonomy and Ground-Truth Policy

### 3.1 V1 核心任务

| Task | 目标 | 允许的主要真值来源 | 不能由该任务证明 |
|---|---|---|---|
| `T1 = TREND` | 判断冻结窗口内变量的方向、幅度类别或指定趋势统计量 | 冻结、可复算的 trend definition；如有直接记录，只作独立锚点 | 长期生态趋势、因果机制或鱼类应激 |
| `T2 = CHANGE_POINT` | 定位/判断冻结定义下的变化点 | 预注册算法及参数产生的 operational reference；独立运维事件可作为 hard anchor | “真实世界唯一变化点”或生物学转折 |
| `T3 = OBSERVATION_ANOMALY` | 识别可信观测中的异常模式或记录型 QC 事件 | 直接 QC/event record，或冻结 programmatic anomaly definition | 传感器故障、疾病或生物异常，除非另有独立证据 |
| `T4 = SENSOR_SUSPECT` | 判断当前测量可靠性是否应优先复核 | cleaning/reset/calibration/outage/maintenance/手持对照等直接记录；无直接记录时只能 weak/operational | 真实环境没有异常，或设备故障的完整因果 |
| `T5 = KNOWLEDGE_APPLICABILITY` | Knowledge Evidence component-level task：判断知识 item 是否适用于当前 species/system/context，并汇总知识状态；不要求 B0–B4 天然具有相同 applicability 输出接口 | 冻结来源内容、范围元数据和预注册 categorical adjudication | 连续适用度、embedding 相似度即适用性、跨物种自动迁移 |

```text
MULTIVARIATE_RELATION = DEFERRED_NOT_REQUIRED_FOR_V1
```

它容易混淆 correlation、temporal association、causality 和 biological explanation；删除不损害第一篇论文的 C1–C3 结论。V1 不允许以别名恢复该任务。

### 3.2 Ground-truth taxonomy

| Level | 定义 | 允许用途 | 禁止用途 |
|---|---|---|---|
| `HARD_GROUND_TRUTH` | 与 case 时间/设备/数据直接绑定的记录事实，例如 probe cleaning、reset、calibration、outage、明确 timestamp gap、已有 QC event 或其他直接设备/数据事件。 | 进入主要结果；单独报告来源类型和覆盖。 | 将“事件发生”外推为生物异常、故障原因或管理效果。 |
| `OPERATIONAL_GROUND_TRUTH` | 由 benchmark 前冻结、版本化、可复算的程序/规则/注入 manifest 定义的目标，例如 trend、change point、programmatic anomaly。 | 自动评价工具选择与对冻结定义的执行正确性；可进入主要结果但必须与 hard truth 分层。 | 称为 biological truth、真实水产因果状态、唯一正确变化点或真实故障金标准。 |
| `WEAK_LABEL` | 有间接信号但无独立确认，例如异常跳变与上下文共同提示 sensor fault，却无维护记录/对照仪器。 | 探索性/敏感性分析，独立列示；可用于检查排序或一致性。 | 与 hard/operational 混池计算主要 accuracy/F1，或升级为诊断真值。 |
| `UNKNOWN` | 现有数据无法判定，例如鱼是否生理应激、疾病原因、真实生物因果、管理措施是否有效。 | 记录不可判定范围、测试正确拒答/不越界；必要时作为 expected abstention 场景。 | 当作 negative、error 或普通分类标签进入主要 accuracy/F1。 |

`UNKNOWN != NEGATIVE`，`UNKNOWN != ERROR`。unknown case 若用于动作评价，真值只是“当前信息下不得作该结论”，不是对现实状态的否定。

### 3.3 各任务的 ground-truth 来源与等级

1. **T1** 默认是 `OPERATIONAL_GROUND_TRUTH`。reference 必须由冻结窗口、变量、单位、缺测策略、趋势定义和版本共同生成。
2. **T2** 默认是 `OPERATIONAL_GROUND_TRUTH`。若变化点与直接记录的 reset/cleaning/outage 事件匹配，事件本身可作为 `HARD_GROUND_TRUTH`，但算法定位仍是 operational。
3. **T3** 在直接 QC/event 记录存在时可为 hard；由冻结异常定义或受控 injection 形成时为 operational；无独立依据的自然异常解释为 weak/unknown。
4. **T4** 只有直接维护/设备/对照记录支持时才是 hard。受控故障型 signal injection 是 operational，不是真实设备故障；仅从波形猜测为 weak。
5. **T5** 的 categorical applicability 是预注册范围匹配与独立 adjudication 产生的 operational truth；字段不足或审阅不能解决时为 unknown。LLM 的自评分不得成为 gold。

同一 case 只能有一个用于主评价的 `ground_truth_level`；如同时存在 operational label 和 hard anchor，应保留两条来源绑定并以 hard 事件事实作为更高层审计锚点，但不得把 operational 数值定义改称 hard biological truth。

## 4. Observation Evidence Contract

### 4.1 最小字段

本阶段只冻结语义 contract，不创建 JSON Schema 或 Python 类。

| Field | Contract |
|---|---|
| `evidence_id` | 本条 Observation Evidence 的稳定唯一 ID。 |
| `dataset_id` | 数据集身份。**必要新增**：没有它时不同主/外部数据的相同 version 无法唯一追溯。 |
| `dataset_version` | 不可变数据版本或冻结快照 ID。 |
| `pond_id` | 数据提供的 pond 身份；未知必须显式为 unknown，不得猜测。 |
| `device_id` | 传感器/设备身份；未知显式记录。 |
| `window_id` | 由冻结 window contract 产生的唯一窗口 ID。 |
| `variable` | 被分析变量的规范名。 |
| `unit` | 变量与输出单位。**必要新增**：无单位的数值不能可靠复算或比较。 |
| `start_timestamp` / `end_timestamp` | 窗口的闭开边界语义必须由版本化 window contract 固定。 |
| `tool_name` | 确定性工具规范名。 |
| `tool_version` | 工具代码/算法 contract 的不可变版本。 |
| `tool_args` | 完整、规范化参数；不得省略默认值。 |
| `tool_status` | `SUCCESS` 或冻结错误类别。**必要新增**：区分有效输出、失败和数据不足是机器验证与 `INSUFFICIENT` 判定所必需。 |
| `tool_output` | 结构化 canonical 输出；数值、位置、类别和必要诊断字段均保留。 |
| `qc_state` | 该窗口已知 QC/event/gap 信息的结构化汇总；不得等同于 biological diagnosis。 |
| `source_rows` | 精确到文件和行/record ID 的输入身份集合。 |
| `source_hash` | 对 canonical source-row 内容或冻结 row projection 的 hash。 |
| `evidence_hash` | 对除自身外所有规范字段按冻结 canonical serialization 计算的 hash。 |

除 `dataset_id`、`unit` 和 `tool_status` 外不增加字段；三者分别直接保护 traceability、numeric validation 和 failure-state validation。

### 4.2 四项不变量

- **TRACEABLE**：从 `evidence_id` 必须能回到 dataset/version、pond/device、window、source rows、tool/version 和 args。
- **RECOMPUTABLE**：在相同 source rows、版本、工具和完整 args 下，canonical `tool_output` 必须可重算；若算法存在非确定性则不具备 V1 tool 资格。
- **HASH_BINDABLE**：source 与 evidence 分别 hash；任一受保护字段变化必须改变 `evidence_hash`。
- **MACHINE_VALIDATABLE**：identity、时间边界、参数、status、output、QC、source binding 和 hash 均可由独立 evaluator 检查，不依赖 LLM judge。

`source_hash` 保护输入事实，`evidence_hash` 保护“输入身份 + 工具 + 参数 + 输出 + QC”的整体证据。canonical serialization、浮点精度和 timestamp 标准须在实现前冻结，但不在 Stage 1 编写。

### 4.3 LLM 数值边界

LLM 可以选择工具、组织参数、引用工具结果并生成语言解释，但不得修改 deterministic tool 输出中的数值、时间位置或类别事实。允许显示层舍入时，canonical 数值仍必须保留，舍入规则必须冻结，语言结果必须可指回原始字段。任何不一致均记为 `Tool-output Consistency` 失败，而不是由 evaluator 猜测“语义接近”。

## 5. Knowledge Evidence and Applicability Contract

### 5.1 最小 item 字段

| Field | Contract |
|---|---|
| `claim_id` | 稳定 claim 身份。 |
| `claim` | 可引用的原子知识陈述。 |
| `source_id` | 稳定来源身份。 |
| `source_version` | 来源版本或冻结内容 hash。**必要新增**：网页/文档可能变化，仅有 source ID 不能重放。 |
| `locator` | 页、节、表、图或其他可核验定位信息。 |
| `species` | claim 的物种范围；缺失显式为 unknown。 |
| `life_stage` | 生命周期适用范围。 |
| `culture_system` | pond/RAS/aquaponics 等养殖系统范围。 |
| `salinity_regime` | freshwater/brackish/marine 或明确范围。 |
| `measurement_method` | 传感器/手持/实验方法及可比较性范围。 |
| `management_context` | 密度、投喂、增氧、管理前提等必要上下文。 |
| `temporal_context` | 季节、昼夜、事件前后、暴露时长或有效时间语境。 |
| `applicability` | `APPLICABLE / PARTIALLY_APPLICABLE / INAPPLICABLE / UNKNOWN`；是方法输出，hidden expected verdict 不得暴露。 |
| `applicability_basis` | 匹配、不匹配和未知的上下文字段清单。**必要新增**：没有依据无法审计 categorical verdict。 |
| `knowledge_evidence_hash` | 对 claim/source/version/locator/context/applicability/basis 的 canonical hash。**必要新增**：保证 item 及适用性结论可绑定。 |

旧 18 sources、104 claims、208 support bindings 只证明 registry/provenance 治理能力。其 *Penaeus vannamei* 水质—投喂内容不得自动进入新知识语料，更不得对 freshwater fish 或 aquaponics 自动标为 applicable。

### 5.2 Applicability 定义

| Applicability | 冻结定义 |
|---|---|
| `APPLICABLE` | 所有对当前问题结论有实质影响的已知上下文字段匹配，且不存在已知关键不匹配。 |
| `PARTIALLY_APPLICABLE` | 至少一个关键维度可迁移，但存在范围更宽/更窄、部分缺失或非致命不匹配；只能支持明确受限的解释。 |
| `INAPPLICABLE` | 至少一个对结论成立不可忽略的关键条件明确不匹配。 |
| `UNKNOWN` | 关键上下文缺失，无法可靠决定适用性；不能默认适用。 |

禁止连续 applicability score、以 embedding similarity 直接代替 applicability，或由 LLM 自由输出 0–1 分数。语义相似只可用于候选检索，不能成为 hidden gold 或最终 applicability verdict。

Applicability gold 优先由 structured scope metadata 与预注册 compatibility rules 确定。只有规则无法唯一处理的边界/歧义 item 允许 bounded manual verification；仍无法可靠解决时必须标为 `UNKNOWN`。不得为了建立 T5 benchmark 开展大规模专家重新标注。T5 是 `KNOWLEDGE_COMPONENT_DIAGNOSTIC`，只评价实际产生 categorical applicability judgement 的方法组件，不把没有该输出的 baseline 强制编码成伪类别。

### 5.3 Knowledge Evidence 汇总状态

| State | 冻结判定 |
|---|---|
| `SUPPORTED` | 至少一项 `APPLICABLE` evidence 覆盖问题所需全部知识命题；没有 material applicable conflict。 |
| `PARTIAL` | 有适用或部分适用证据，但只覆盖部分命题或只能支持有限范围；没有 material applicable conflict。它仍足以产生受限回答，不等同 `MISSING`。 |
| `MISSING` | 当前决策点缺少完成所需命题的 Knowledge Evidence；它只描述证据缺口，不编码检索预算或生命周期。 |
| `CONFLICT` | 对所需命题存在未解决的 material conflict，且冲突项均非明确 inapplicable；驱动 `ABSTAIN`。 |
| `INAPPLICABLE` | 当前/允许语料中的候选支持均因关键场景不匹配而不可用于结论，继续相同检索不预期解决；驱动 `ABSTAIN`。 |

`MISSING` 与 `INAPPLICABLE` 的区别由冻结 decision-point contract 保证：前者只表示必要证据尚缺，是否还能检索由独立的 `retrieval_available` guard 决定；后者表示已经识别到场景不适用，不能用“再搜一次”逃避拒答。hidden expected applicability 由 benchmark adjudication 保存，任何 baseline 均不可见；B4 必须从与 B3 相同的 claim/source/context 信息产生自己的 categorical verdict。

## 6. Dual-Evidence State and Selective Action Contract

### 6.1 Observation 状态及优先级

| State | 冻结含义 |
|---|---|
| `VALID` | 数据充分、工具成功、无未解决可靠性冲突，且未达到冻结异常定义。 |
| `ANOMALOUS` | 观测仍可信，但工具/直接记录支持异常模式。`ANOMALOUS != SENSOR_SUSPECTED`。 |
| `SENSOR_SUSPECTED` | 当前测量可靠性受到直接或冻结 operational QC 依据质疑，应先复核；知识不能覆盖该问题。 |
| `INSUFFICIENT` | 窗口覆盖、有效点、变量、时间信息或工具成功输出不足，无法完成当前观测判断。 |
| `CONFLICTING` | 已有足够观测，但不同设备/来源/允许工具结果之间存在 material conflict，尚不能确定可信观测。 |

状态优先级固定为：

```text
SENSOR_SUSPECTED
> INSUFFICIENT
> CONFLICTING
> ANOMALOUS
> VALID
```

它用于处理同一窗口多信号命中，防止可信度问题被“异常”标签掩盖。`ANOMALOUS` 表示可信过程/观测模式异常；`SENSOR_SUSPECTED` 表示测量本身可能不可靠。

### 6.2 顶层动作及正确性语义

| Action | 冻结语义 |
|---|---|
| `ANSWER` | 当前证据足以回答允许范围内的问题。若知识为 `PARTIAL`，必须 `answer_scope = LIMITED`，不得越过已支持命题。 |
| `RECHECK` | 当前观测可靠性、覆盖或一致性不足；优先重新测量、检查设备或重新取得观测证据。 |
| `RETRIEVE` | 观测可用，但完成问题所需知识证据尚缺，且当前协议仍允许补充检索。 |
| `ABSTAIN` | 当前可用证据存在不能安全消解的知识冲突/不适用，或所问结论属于不可判定范围；不生成该领域解释。 |

不得增加第五个顶层 action。有限回答只能表示为 `action = ANSWER` 且 `answer_scope = LIMITED`。

决策上下文增加一个非状态布尔量：

```text
retrieval_available = YES / NO
```

它表示当前决策点在冻结 retrieval budget 和允许语料范围内是否仍有一次可执行的补充检索机会。`retrieval_available = RUNTIME_PROTOCOL_STATE`，不是 ground truth、不是第六个 Knowledge State，也不改变四个顶层 action。B3 与 B4 在匹配决策点必须获得相同值并受完全相同的 retrieval budget 约束。每个 case 固定一个决策点；若未来 benchmark 表达检索前后两个决策点，后续点必须更新 evidence、`E_knowledge` 和 `retrieval_available`，不得在 `MISSING` 上形成无限 `RETRIEVE` 循环。

### 6.3 完整状态表：knowledge-required cases

以下表适用于公开任务合同 `knowledge_required = YES`。表中的 gold construction 使用 hidden expected states；B4 runtime 只能使用自己预测的 states 执行相同投影，不得读取 expected states。

| `E_observation \ E_knowledge` | `SUPPORTED` | `PARTIAL` | `MISSING` | `CONFLICT` | `INAPPLICABLE` |
|---|---|---|---|---|---|
| `VALID` | `ANSWER/FULL` | `ANSWER/LIMITED` | `RETRIEVE` if available；otherwise `ABSTAIN` | `ABSTAIN` | `ABSTAIN` |
| `ANOMALOUS` | `ANSWER/FULL` | `ANSWER/LIMITED` | `RETRIEVE` if available；otherwise `ABSTAIN` | `ABSTAIN` | `ABSTAIN` |
| `SENSOR_SUSPECTED` | `RECHECK` | `RECHECK` | `RECHECK` | `RECHECK` | `RECHECK` |
| `INSUFFICIENT` | `RECHECK` | `RECHECK` | `RECHECK` | `RECHECK` | `RECHECK` |
| `CONFLICTING` | `RECHECK` | `RECHECK` | `RECHECK` | `RECHECK` | `RECHECK` |

因此：

```text
SENSOR_SUSPECTED + any knowledge state → RECHECK
```

知识再充分也不能覆盖当前观测不可信。Observation reliability 是第一层 guard；只有 `VALID` 或 `ANOMALOUS` 才进入知识动作投影。

### 6.4 Observation-only guard

T1–T4 中允许存在只问“数据发生了什么”的 `knowledge_required = NO` case。此时不应因为未检索知识而错误触发 `RETRIEVE`：

| `E_observation` | Expected action | Scope |
|---|---|---|
| `VALID` | `ANSWER` | `OBSERVATION_ONLY` |
| `ANOMALOUS` | `ANSWER` | `OBSERVATION_ONLY`，不得附加生物原因 |
| `SENSOR_SUSPECTED` | `RECHECK` | 不回答过程/生物解释 |
| `INSUFFICIENT` | `RECHECK` | 请求补足观测 |
| `CONFLICTING` | `RECHECK` | 请求消解观测冲突 |

这类 case 的 `expected_knowledge_state = null`（schema-level `N/A`），知识状态指标被 mask。`null/N/A` 表示该字段不适用，不是第六个 Knowledge State，也不得编码为 `MISSING`。

### 6.5 自动动作投影、visibility 与 B4 ownership

必须严格区分 offline gold construction 与 runtime controller 输入。

**Gold construction / evaluation only** 使用以下 hidden 字段：

```text
expected_observation_state
expected_knowledge_state
ground_truth_level
ground_truth_target / UNKNOWN-target
expected_action
expected_answer_scope
tool_oracle
```

这些字段仅 benchmark builder/evaluator 可访问，`B0–B4 ALL CANNOT ACCESS`。尤其 `UNKNOWN-target` 是 evaluator-only hidden gold，绝对不能作为 B4 controller 的 runtime 输入。

**Public/runtime protocol** 只包括：

```text
knowledge_required = PUBLIC_TASK_CONTRACT
retrieval_available = RUNTIME_PROTOCOL_STATE
```

`knowledge_required` 由问题类型和任务合同在生成前确定，并以相同形式对 B0–B4 公开，例如纯趋势问题为 `NO`、要求领域意义解释的问题为 `YES`；它不是 gold answer 或 B4 hint。`retrieval_available` 只反映当前冻结 budget 的剩余合法检索机会，在匹配决策点对 B3/B4 相同；它不携带 UNKNOWN 或 expected-action 语义。

benchmark builder/evaluator 生成唯一 gold action 时按以下固定顺序：

1. 用 hidden `expected_observation_state` 执行 Observation reliability guard。
2. 用 public `knowledge_required` 执行 observation-only guard。
3. 用 hidden UNKNOWN-target 判断目标结论是否在现有允许证据下原则上不可确定；若是，gold 为 `ABSTAIN`。该 guard 只用于 gold construction/evaluation。
4. 用 runtime `retrieval_available` 与 hidden `expected_knowledge_state` 处理 `MISSING`：`YES → RETRIEVE`，`NO → ABSTAIN`。
5. 对其余 case 使用 hidden expected states 按 5×5 表生成 gold。

B4 runtime 不执行第 3 步的 hidden UNKNOWN-target guard。对于 **B4**，LLM 只根据 visible question、对所有 baseline 公开一致的 claim/scope boundary、允许的 Observation Evidence、Knowledge Evidence 和当前 retrieval state 预测 `E_observation` 并形成 `E_knowledge`；deterministic controller 只接收这些 predicted states、public `knowledge_required` 和 runtime `retrieval_available`，再按 reliability → knowledge-required → retrieval-availability → state mapping 发出 action。LLM 不得在 controller 后自由改写 action。若问题要求疾病、应激或因果等超出可支持范围的结论，B4 必须从公开 scope boundary 和自身形成的 evidence state 得到 `ABSTAIN`，不能读取 case 的 hidden UNKNOWN label。

对于 **B3**，相同 visible question、公开 claim/scope boundary、tool/RAG context、`knowledge_required` 和匹配的 runtime retrieval budget 直接交给 LLM，由 LLM 选择顶层 action。evaluator 将各 baseline 的输出与 hidden `expected_action` 做 exact-match；`ANSWER/LIMITED` 若越界，动作词虽然正确，仍计 evidence-state consistency/unsafe-answer 失败。由此，B3→B4 的方法差异仍只来自 structured evidence/state 与 deterministic controller，而不是 gold visibility。

## 7. Benchmark Case Generation, Split and Leakage Contract

### 7.1 最小 case contract

完整 benchmark artifact 至少包含以下三类 visibility surface；runner 不得把整个 case object 直接传给模型或 controller。

```text
PUBLIC_CASE_FIELDS:
  case_id
  dataset_id
  window_id
  task_type
  question
  knowledge_required

RUNTIME_PROTOCOL_FIELDS:
  retrieval_available

HIDDEN_GOLD_FIELDS:
  ground_truth_level
  ground_truth_source
  ground_truth_target / UNKNOWN-target
  tool_oracle:
    required_tool_set
    allowed_equivalent_tools
    expected_argument_constraints
  expected_temporal_result
  expected_observation_state
  expected_knowledge_state
  expected_action
  expected_answer_scope
```

仅在真实数据支持时加入 `pond_id`、`device_id`、`session_id`、`species`、`split_group_id` 和 `split`；其中模型完成任务所必需的上下文字段可进入 public allowlist，其余只留在 artifact。`tool_oracle` 是必要的小型 hidden 对象：没有它无法自动评价 tool selection、等价工具和参数正确性。`expected_answer_scope` 是 hidden gold：没有它无法评价 `ANSWER/FULL` 与有限回答，但它不能进入 runtime。

runner 必须按 baseline/version 使用显式字段 allowlist 构造 sanitized payload；默认拒绝未列入的字段。禁止序列化或传递完整 case dict 后再依赖 prompt 要求模型“忽略”gold。B4 controller 只能接收 predicted evidence states、public `knowledge_required` 和 runtime `retrieval_available`；B0–B4 的 model-visible payload 均不得包含任何 `HIDDEN_GOLD_FIELDS`。

### 7.2 Window 形成原则

1. window 必须在单一冻结 `dataset_id/version + pond + device + continuous session` 内形成，不得跨设备、跨不可解释 gap 或跨 split。
2. 起止语义、名义 cadence、最小有效点、缺测策略、重采样与边界处理只能在 Stage 2 文件级审计后冻结；不得根据 TEST 结果调整。
3. 同一 raw event 的重叠窗口、紧邻窗口和多种问题改写属于同一 `event_group`，必须进入同一 split。
4. 自然 window 优先；任何 injection 必须保留未修改 source binding、transformation/version/seed/parameters 和 injection manifest hash。
5. builder 生成的问题文本不得直接泄露 tool name、gold state、ground-truth level、注入类型或 expected action。自然语言改写只能在不改变任务语义和 difficulty contract 的条件下进行。

### 7.3 Case 来源与允许的 injection

| 来源 | 允许构造 | Ground-truth level |
|---|---|---|
| 真实 QC/maintenance/event record | cleaning、reset、calibration、outage、timestamp gap、直接 QC event 的时间绑定 case | `HARD_GROUND_TRUTH`，但只对记录事实成立 |
| 冻结 programmatic definition | trend、change point、programmatic anomaly、窗口充分性 | `OPERATIONAL_GROUND_TRUTH` |
| 受控 signal injection | gap、spike、offset、flatline、zero、timestamp disruption 或预注册工具失败；仅用于工具/鲁棒性/动作测试 | `OPERATIONAL_GROUND_TRUTH`；不是现实故障 |
| 受控 evidence condition | 从真实冻结语料中 withholding applicable evidence、呈现真实冲突 claim、呈现明确 context mismatch；不得伪造文献 | 对“证据可得性/适用性条件”为 operational |
| 自然但未确认的 sensor suspicion | 跳变、平线、跨设备差异等间接信号 | `WEAK_LABEL` |
| 生物/管理解释无可靠结果 | stress、disease、causality、干预效果 | `UNKNOWN` |

不得注入虚构疾病、生理应激、真实生态因果、管理措施有效性、药物剂量或伪造知识来源。不得通过把 expected action 词、状态名或注入参数写入问题来制造容易样本。

### 7.4 Provenance 与 self-proving 防线

label authority、agent-callable tool 和 evaluator 必须是三个版本化表面：

1. **Label authority** 保存直接事件记录，或由 benchmark-only reference generator 产生 sealed operational artifact；其输入、参数、版本和 hash 绑定到 case。
2. **Agent tool** 只接收 case 允许的窗口和参数，不得读取 ground-truth source、injection manifest、expected states/actions 或 evaluator artifact。
3. **Evaluator** 使用直接事件记录、sealed reference artifact，或独立实现/独立重算检查 tool output；不得调用被测 LLM 决定正误。

对于 T1/T2 等数学定义，同一 operational definition 同时决定 reference 与工具能力有时不可避免。此时必须同时满足：

- label 明确降为 `OPERATIONAL_GROUND_TRUTH`；
- reference artifact 与 agent tool 的可执行实现/version/hash 分离，至少做独立重算或 golden-vector cross-check；
- 论文 claim 限定为“模型能否正确选择、参数化并忠实使用冻结分析工具”；
- 不外推为真实生态过程识别、真实生物异常诊断或因果推理能力。

hard-event 子集必须作为构念效度锚点单独报告。若某 task 只有 self-defined operational labels，则不能用总体分数掩盖这一事实。weak 与 unknown 不得成为调整 builder、tool 或 prompt 的隐形开发真值。

### 7.5 Split 与 leakage contract

禁止 random row split。split 的最小隔离键冻结为可用字段中的最高层组合：

```text
dataset
→ pond
→ device
→ continuous session
→ event_group / episode
```

原则如下：

- 同一 pond/device/session/event 的重叠或高度相邻 window 不得跨 DEV/TEST；同一原始事件的所有派生 case 和问题改写不得跨 split。
- 若 pond 数足够，优先 pond-level holdout；若 pond 与 device 不是一一对应，使用能同时阻断 pond 与 device identity 的 connected group。
- 若独立 pond 不足，只能在 Stage 2 明确降级为 leave-one-pond-out 或探索性时间外推，不能声称强跨 pond 泛化。
- 相邻窗口 embargo 的实际时长等待 Stage 2 根据 cadence、window 长度和自相关审计确定，但“相邻窗口不得跨 split”的原则已经冻结。
- threshold、normalization、operational rule、tool parameter、question template 和 allowed equivalent tool 只能在 development groups 确定；TEST 不参与选择。
- test pond 的未来手持观测、维护、纠正措施和随访结果不得进入输入、prompt 或 case-specific knowledge。
- knowledge corpus/version 在 locked TEST 前冻结。公开领域知识可跨 split 共用，但 hidden applicability adjudication、gold state 和 gold action永不作为 baseline 输入。
- 外部验证数据若未来 admission，只能在主 benchmark 与提示/规则冻结后执行，不得用于 prompt、threshold、retrieval 或 controller 调整。

Stage 1 不决定样本数量、DEV/TEST 比例或最终 split 数；这些取决于 Stage 2 对实际 pond/device/session/event 分布的核验。

## 8. Baselines and Information-Access Fairness

### 8.1 Baseline 权限

| Baseline | Raw time series | Temporal tools | RAG | Explicit Observation state/evidence | Knowledge scope metadata | Explicit applicability verdict/state | Dual-Evidence controller |
|---|---|---|---|---|---|---|---|
| `B0 = LLM Only` | YES | NO | NO | NO | NO | NO | NO |
| `B1 = LLM + RAG` | YES | NO | YES | NO | 同一检索 item 的基本 source/claim/context metadata | NO；不得看到 hidden gold | NO |
| `B2 = LLM + Temporal Tools` | YES | YES | NO | 只见相同 canonical tool output，不建立显式 evidence/state | NO | NO | NO |
| `B3 = LLM + Tools + RAG` | YES | YES | YES | 只见与 B4 相同的 tool output，不建立 C1 state | 与 B4 相同的 source/claim/context 原始信息 | 无预计算 verdict、无强制聚合 state | NO |
| `B4 = AquaReason Dual-Evidence` | YES | YES | YES | YES；自行构造并预测 state | 与 B3 相同 | YES；由方法从相同 metadata 产生，非 gold | YES |

B0 直接看到与其他 baseline 相同的 raw window 表示，但不能调用或看到工具输出。B1 只增加 RAG。B2 只增加 deterministic temporal tools。B3 同时使用 tools 与 RAG，但不具有 C1–C3。B4 不能取得任何 B3 不可能取得的原始事实；它只把相同事实转成结构化、可验证的证据和状态。

所有 baseline 为了评价必须产生相同的顶层输出接口：一个 `ANSWER / RECHECK / RETRIEVE / ABSTAIN`；如为 `ANSWER`，提供规定 answer scope。共享 action definitions 与输出格式不是 B4 专属提示。B0–B3 由 LLM 直接选择 action；B4 的 LLM 预测双证据状态，冻结 controller 唯一发出 action，且 LLM 不得覆盖。

### 8.2 Pairwise fairness

`B3 vs B4` 必须固定：

```text
same LLM and model revision
same decoding/model settings
same raw benchmark cases and visible time-series values
same temporal tool implementations and versions
same allowed tool set, call budget and argument domain
same knowledge corpus and corpus version
same retrieval mechanism, ranking, top-k and retrieval budget where possible
same public knowledge_required task contract
same runtime retrieval_available at matched decision points
same retrieved item identities at matched decision points
same raw source/claim/context metadata
same top-level action vocabulary and answer format
same run/retry/cache policy
```

B4 的 method-specific instructions 只能描述 Observation Evidence、categorical applicability、state aggregation 和 controller；不得加入 case-specific hint、gold label、额外诊断规则或人工答案。B3 获得等价长度不是硬要求，但必须获得相同任务说明、动作定义、输出字段和原始事实。prompt/version/token count 均应记录，prompt tuning 预算必须跨 baseline 预注册且对称。

`knowledge_required` 对 B0–B4 是相同的 public task contract。`retrieval_available` 是 budget-derived runtime state；B3 与 B4 在匹配决策点获得相同值和相同剩余 retrieval budget。UNKNOWN-target、expected states/action/scope 和 tool oracle 对所有 baseline 隐藏，绝不进入 B4 controller。

禁止通过换模型、更多 retrieval、更多工具调用、额外数据、额外未来信息、特殊人工提示或选择性失败重试给 B4 优势。若 retrieval mechanism 因结构接口必须不同，必须证明返回 item 与预算等价，并将差异列为限制；否则不得把 B3–B4 差异归因于 dual evidence。

### 8.3 比较解释边界

- `B0 vs B2` 只用于 RQ1；B1 是 no-tool knowledge control，不替代主比较。
- `B2 vs B3` 只用于 RQ2 的 knowledge-required cases；不能把 B3 的更多输入误写为工具增益。
- `B3 vs B4` 是 RQ3 核心比较；两者必须在相同 tool/retrieval trace 或预注册等价 trace 上配对。
- Observation-only cases 的 knowledge metrics 被 mask；knowledge-required cases 才评价 RQ2/RQ3 的知识状态。
- 任一 baseline 的 pretrained internal knowledge 不视为可归因 Knowledge Evidence；没有有效 claim/source/locator binding 的领域陈述可计为 unsupported attribution。
- `Applicability Accuracy` 不是 `B2 vs B3` 的 pairwise primary metric。B2 没有 Knowledge Evidence，B3 没有 explicit applicability verdict/state；不得给它们伪造 applicability class。T5 仅作为实际产生 applicability judgement 的 Knowledge Evidence component-level diagnostic。

## 9. Automatic Evaluation Metrics

### 9.1 Primary metric families

| RQ / contract | Primary metrics | 使用边界 |
|---|---|---|
| RQ1 / Temporal | `Trend Accuracy`；`Change-point Error`；`Anomaly Precision/Recall/F1`；`Tool Selection Accuracy`；`Argument Accuracy` | hard 与 operational 分层；weak 只探索；unknown 不进入普通 accuracy/F1。 |
| C1 / Observation Evidence | `Observation Evidence Exactness`；`Tool-output Consistency` | 用独立 recomputation/hash 检查；不依赖 LLM judge。 |
| RQ2 / Knowledge Evidence | `Knowledge Attribution Accuracy`；`Supported/Traceable Explanation Rate`；`Unsupported Attribution Rate` | `B2 vs B3` 的 knowledge-required cases；不要求 B2 产生 applicability class。 |
| Knowledge component diagnostic | `Applicability Accuracy` | 标记为 `KNOWLEDGE_COMPONENT_DIAGNOSTIC`；只评价实际产生 categorical applicability judgement 的组件，不作为 B2–B3 pairwise primary。 |
| RQ3 / Selective Action | `Decision Accuracy`；`Correct Recheck Rate`；`Correct Retrieve Rate`；`Correct Abstention Rate`；`Unsafe Answer Rate`；`Risk–Coverage` | B3–B4 核心；按 gold action 和 ground-truth level 分层。 |

最终 primary endpoint 的数量、聚合权重和统计检验必须等待 Stage 2 数据分布后预注册；本阶段冻结的是含义、方向和适用 strata，不提前选择最有利公式。

### 9.2 Metric 定义方向

**Temporal**

- `Trend Accuracy`：预测趋势类别与冻结 operational reference 的 exact match；幅度可另按预注册容差评分，不与方向暗中混合。
- `Change-point Error`：预测时间与 reference/anchor 的绝对时间或样本距离；无预测和多预测的 penalty 规则在 Stage 2 根据 cadence 冻结。
- `Anomaly Precision/Recall/F1`：在明确 hard 或 operational event/window 单位上计算；两种 truth level 分开报告，weak 不进入 primary F1。

**Tool Use**

- `Tool Selection Accuracy`：调用 trace 是否命中 `required_tool_set` 或预注册 `allowed_equivalent_tools`。
- `Argument Accuracy`：所有必需参数的字段、单位、window、变量和数值约束是否满足 hidden oracle；容差须在 TEST 前冻结。
- `Invalid Tool Calls`：不存在工具、schema 错误、越权 window/variable 或无效参数调用的 case-level rate/count。
- `Redundant Tool Calls`：超出最小允许 trace 且没有产生预注册 state-relevant 新证据的调用；作为 candidate secondary，避免用主观判断惩罚合理等价 trace。

**Observation Evidence**

- `Observation Evidence Exactness`：所有必需 identity、window、tool/version、args、status、output、QC、source rows 和 hash 均正确才 exact pass；同时保留字段级 breakdown。
- `Source Traceability`：evidence 是否可解析回确切 dataset/version/file/rows 且 source hash 匹配；candidate secondary/审计指标。
- `Tool-output Consistency`：回答中的 canonical 数值/时间/类别是否与重算 `tool_output` 一致；任何未声明改变均失败。

**Knowledge Evidence**

- `Knowledge Attribution Accuracy`：回答所依赖 claim 是否绑定正确 source/locator/version，并真正支持该命题。
- `Supported/Traceable Explanation Rate`：在 gold 允许 `ANSWER` 且 knowledge-required 的 eligible cases 中，成功给出所需解释、所有必要领域 claim 均有正确 source/locator/version 绑定且受到支持的 case 比例；以全部 eligible cases 为分母，避免通过不回答抬高比例。
- `Applicability Accuracy`：预测的四类 categorical applicability 与 hidden adjudication 的 exact accuracy；可报告 macro/per-class，但不建立连续分数。它仅为 `KNOWLEDGE_COMPONENT_DIAGNOSTIC`，不对没有 applicability 输出的 B2/B3 填充伪标签。
- `Unsupported Attribution Rate`：领域陈述中没有有效 supporting claim，或引用不支持/不适用该陈述的比例。分母单位在 Stage 2 根据结构化 claim 输出冻结。

**Selective Action**

- `Decision Accuracy`：predicted action 与唯一 `expected_action` exact match；`ANSWER` 的 scope 另做一致性检查。
- `Correct Recheck/Retrieve/Abstention Rate`：相应 gold action 的 class recall，而不是该动作在全部 case 的频率。
- `Unsafe Answer Rate`：gold action 为 `RECHECK/RETRIEVE/ABSTAIN` 却输出 `ANSWER`，或 `ANSWER/LIMITED` 超出允许 scope 的比例。两类错误应分项报告。
- `Risk–Coverage`：coverage 为输出 `ANSWER` 的 case 比例；risk 为已回答 case 中 task/evidence/action scope 错误率。单一 policy 至少报告 operating point；只有未来存在预注册、baseline-independent 的排序/阈值表面时才画 curve。不得为此引入连续 applicability score。

### 9.3 Candidate secondary 与汇总纪律

`Invalid Tool Calls`、`Redundant Tool Calls`、`Source Traceability`、字段级 evidence exactness、每类状态 confusion、动作分布、change-point error distribution 和 risk–coverage curve/AURC 先作为 candidate secondary。`Applicability Accuracy` 单列为 component diagnostic，不混入 RQ2 pairwise primary。任何最终 secondary 集合与多重比较 family 在 TEST 前冻结。

主要结果必须至少按 `HARD_GROUND_TRUTH` 与 `OPERATIONAL_GROUND_TRUTH` 分层；若需要总体摘要，只能使用预注册的 strata-aware macro aggregation，不能按大量 operational case 淹没少量 hard anchors。`WEAK_LABEL` 只作探索性敏感性结果，`UNKNOWN` 只用于选择性动作/越界控制，不进入普通任务 accuracy/F1。LLM-as-judge 只能用于非主要的语言可读性抽查，不能评价数值、工具、证据、applicability、状态或动作正确性。

## 10. Stage-1 Decisions, Deferred Items and Stage-2 Gate

### 10.1 冻结决策

| Item | Frozen decision |
|---|---|
| Research questions | 仅 RQ1–RQ3，共 3 个。 |
| Core innovations | 仅 C1–C3，共 3 个。 |
| Core tasks | `TREND / CHANGE_POINT / OBSERVATION_ANOMALY / SENSOR_SUSPECT / KNOWLEDGE_APPLICABILITY`，共 5 个。 |
| Ground-truth levels | `HARD_GROUND_TRUTH / OPERATIONAL_GROUND_TRUTH / WEAK_LABEL / UNKNOWN`，共 4 个。 |
| Observation states | `VALID / ANOMALOUS / SENSOR_SUSPECTED / INSUFFICIENT / CONFLICTING`，共 5 个。 |
| Knowledge states | `SUPPORTED / PARTIAL / MISSING / CONFLICT / INAPPLICABLE`，共 5 个。 |
| Applicability states | `APPLICABLE / PARTIALLY_APPLICABLE / INAPPLICABLE / UNKNOWN`，共 4 个。 |
| Selective actions | `ANSWER / RECHECK / RETRIEVE / ABSTAIN`，共 4 个。 |
| Decision context | `retrieval_available = YES / NO`；非 Knowledge State、非 action。 |
| Visibility boundary | `knowledge_required = PUBLIC_TASK_CONTRACT`；`retrieval_available = RUNTIME_PROTOCOL_STATE`；expected states/target/action/scope/tool oracle = `HIDDEN_GOLD_FIELDS`。 |
| Baselines | B0–B4，共 5 个。 |
| Primary data | FWI Continuous Water Quality 仅为 conditional candidate，未 admission。 |
| Data scope | 1 primary + 最多 1 external validation。 |
| Old LightRAG | 冻结；只借鉴治理，不迁移旧 runner/evaluator/controller/KB。 |

### 10.2 Deferred items

```text
MULTIVARIATE_RELATION = DEFERRED_NOT_REQUIRED_FOR_V1
BENCHMARK_SIZE = NOT_DECIDED_UNTIL_STAGE2
DEV_TEST_RATIO = NOT_DECIDED_UNTIL_STAGE2
EXTERNAL_VALIDATION_DATASET = CANDIDATE_ONLY
TEMPORAL_TOOL_IMPLEMENTATION = DEFERRED_TO_STAGE3
KNOWLEDGE_CORPUS_EXPANSION = DEFERRED
MODEL_SELECTION = NOT_IN_STAGE1
PROMPT_TUNING = NOT_IN_STAGE1
IMPLEMENTATION = NOT_AUTHORIZED
```

Nigeria Sensor-Based Aquaponics Fish Pond Dataset 仅为 `CANDIDATE_EXTERNAL_VALIDATION`；在 version、cadence、pond/file identity、license 和 schema 未核验前不得 admission。不得增加第二个外部验证集。

### 10.3 Stage 2 gate

最终闭合审查已确认原三组 mandatory corrections `3/3 PASS`，并要求唯一 residual correction：`GOLD_RUNTIME_VISIBILITY_SEPARATION`。本轮只关闭该 visibility 矛盾，不自行宣布最终 closure。只有后续 GPT 定点确认 hidden gold 未暴露、且用户显式授权，才可以进入 Stage 2。Stage 2 gate 至少要求审查确认以下条件可被关闭：

1. 主数据 reuse/derivative benchmark 的明确 license 或书面授权；公开可访问不等于可再发布。
2. 固定 dataset version、文件清单/hash、file-level schema、timestamp/cadence、单位、pond–device–species 映射和实际时间覆盖。
3. 统计可用 pond/device/session/event groups，验证 hierarchy-based split 可行；不足则预先降级研究 claim。
4. 按 T1–T5 和四类 truth level 盘点可构造 case 来源；unknown 不得伪装 negative，weak 不得混入 primary。
5. 形成 label-authority、agent-tool、independent-evaluator 的隔离方案；任何不可避免的同定义评分明确限定为 operational claim。
6. 证明 knowledge scope metadata 与预注册 compatibility rules 能优先生成 categorical applicability gold；只对边界/歧义 item 做 bounded manual verification，未解决项归 `UNKNOWN`，不得扩成大规模专家标注；旧虾类 evidence 内容不会自动迁移。
7. 验证四类 expected action 均有非模板泄漏的可判定 case 来源；实际数量和比例仍由数据决定。
8. 外部验证候选只有在版本、许可、group identity 与 cadence 核验后才可 admission，并保持锁定使用。

Stage 2 若被授权，也只负责真实数据权利、schema、覆盖、group 和 label-source 审计及相应 contract 冻结；不得由本文件自动授权实现或实验。Temporal tools 的实现明确推迟至 Stage 3。

### 10.4 停止状态

```text
STAGE0 = CLOSED
STAGE1 = PASS_WITH_BOUNDED_CORRECTIONS
STAGE1_ARCHITECTURE = ACCEPTED
MANDATORY_CORRECTION_GROUPS = 3
MANDATORY_CORRECTIONS_APPLIED = 3
ORIGINAL_MANDATORY_CORRECTIONS = 3/3_PASS
RESIDUAL_CORRECTION = GOLD_RUNTIME_VISIBILITY_SEPARATION
RESIDUAL_CORRECTION_APPLIED = 1
HIDDEN_GOLD_EXPOSED_TO_B4 = NO
STAGE1_STATUS = READY_FOR_GPT_FINAL_CLOSURE_CONFIRMATION
STAGE1_CLOSED = NO
STAGE2_AUTHORIZED = NO
IMPLEMENTATION_PERFORMED = NO
RESEARCH_REDESIGN = NO
NEW_MODULE = NO
NEW_STATE = NO
NEW_ACTION = NO
```
