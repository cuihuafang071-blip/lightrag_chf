# 面向水产养殖水质异常分析的工具增强大语言模型双证据推理与选择性决策方法

*Tool-Augmented Large Language Model Dual-Evidence Reasoning and Selective Decision-Making for Aquaculture Water-Quality Anomaly Analysis*

## 3. 问题形式化

### 3.1 问题定义与任务设置

本文研究真实水产养殖水质时序上的可审计选择性推理问题。一个样本记为 \(x=(W,q,v,t,c)\)，其中 \(W\) 为给定池塘和时间边界内的水质时序窗口，\(q\) 为自然语言问题，\(v\) 为目标变量，\(t\) 为任务类型，\(c\) 为对各比较方法公开的目标场景信息。变量集合限定为溶解氧（dissolved oxygen, DO）、pH 和水温（temperature），对应单位分别为 mg/L、无量纲和 °C。公开场景信息包括目标物种、养殖系统、监测方式、问题所需知识主题以及是否需要领域知识解释，不包含参考答案或评价标签。

时序分析由四类任务构成。T1 `TREND` 判断冻结窗口内的趋势方向并计算相应的端点统计量；T2 `CHANGE_POINT` 在预定义候选位置中识别单一均值位移；T3 `OBSERVATION_ANOMALY` 提取发布方质量控制记录及由冻结规则定义的观测异常；T4 `SENSOR_SUSPECT` 汇总支持测量复核的设备、维护、对照测量与数据一致性证据。知识适用性是 Knowledge Evidence 的评估机制，而不是额外的时序性能任务。

系统的结构化输出包括三部分：与任务对应的时序结果、对证据条件的状态表示，以及一个顶层选择动作。该输出用于回答“数据呈现了什么”“观测是否足以支持该判断”“领域证据是否支持进一步解释”以及“在当前信息条件下应采取何种回答行为”。本文不把该任务定义为水质病因诊断、干预参数推荐或自动控制；动作仅表示固定评价协议中的信息处理选择。

### 3.2 两类证据定义

观测证据（Observation Evidence）用于描述水质窗口中实际观测到的内容及其测量可靠性。它由确定性时序工具产生，并绑定数据集版本、池塘、窗口、变量、工具参数、结构化输出、质量控制信息和源数据行。其核心问题是：当前数据支持何种时序事实，以及这些观测是否连续、充分、一致并可回溯复算。

知识证据（Knowledge Evidence）用于描述当前可用领域材料是否支持问题所需命题，以及这些材料能否迁移到目标物种、生命阶段、养殖系统、盐度、测量方法、管理背景和时间语境。知识证据由具有稳定来源与定位信息的原子命题构成，其核心问题是：当前证据包对待解释命题提供何种支持，以及该支持在当前场景中是否适用。

两类证据具有不同的事实对象和错误模式。观测证据中的缺测、零值伪影、时间戳冲突或校准事件不能由一段相关领域知识消除；同样，可信的数值趋势也不能自动提供物种特异的机制解释。因此，Knowledge Evidence 只能解释已被判定为可用的观测，不能覆盖或改写 measurement unreliability。该约束构成双证据推理的基本责任边界。

### 3.3 Observation State

观测状态（Observation State）记为 \(o\)，取值集合为

\[
\mathcal{O}=\{\texttt{VALID},\texttt{ANOMALOUS},\texttt{SENSOR\_SUSPECTED},\texttt{INSUFFICIENT},\texttt{CONFLICTING}\}.
\]

`VALID` 表示数据量满足任务要求、工具成功执行、未发现未解决的可靠性冲突，且未触发冻结异常定义。`ANOMALOUS` 表示观测仍可用，但确定性工具或发布方记录支持异常模式；该状态描述可信观测中的异常，不等同于传感器故障。`SENSOR_SUSPECTED` 表示零值伪影、校准、停机、硬件事件、对照测量差异等证据对当前测量可靠性提出质疑，应优先取得或核对观测证据。`INSUFFICIENT` 表示窗口覆盖、有效点数、时间连续性、变量或工具输出不足以完成当前判断。`CONFLICTING` 表示已有观测之间存在实质冲突，例如同一时间戳的重复记录给出不同数值，而现有信息无法确定应采用哪一项。

同一窗口可能同时触发多个条件。为防止异常标签掩盖更优先的测量可靠性问题，状态优先级固定为

\[
\texttt{SENSOR\_SUSPECTED}>\texttt{INSUFFICIENT}>\texttt{CONFLICTING}>\texttt{ANOMALOUS}>\texttt{VALID}.
\]

### 3.4 Knowledge State

知识状态（Knowledge State）记为 \(k\)，取值集合为

\[
\mathcal{K}=\{\texttt{SUPPORTED},\texttt{PARTIAL},\texttt{MISSING},\texttt{CONFLICT},\texttt{INAPPLICABLE}\}.
\]

`SUPPORTED` 表示至少一项适用证据覆盖当前问题所需的全部知识命题，且不存在未解决的实质性适用证据冲突。`PARTIAL` 表示证据只能覆盖部分命题或仅能支持受限范围，但不存在足以阻止有限回答的实质冲突。`MISSING` 表示当前 evidence package 尚不足以完成所需命题；它只描述当前决策点的知识缺口，是否仍可检索由独立的运行时变量表示。`CONFLICT` 表示适用证据对所需命题给出尚未消解的实质冲突。`INAPPLICABLE` 表示候选材料虽然可能与主题相关，但其关键情境边界与目标场景明确不匹配，不能用于支持该结论。

`MISSING` 与 `INAPPLICABLE` 的区别在于前者缺少当前所需支持，后者已有材料却因情境约束而不可使用。相关但不支持的材料不能自动形成 `PARTIAL`；语义相似也不能替代命题支持关系或适用性判断。

### 3.5 Dual-Evidence State 与动作空间

双证据状态（Dual-Evidence State）定义为

\[
z=(o,k),\quad o\in\mathcal{O},\ k\in\mathcal{K},
\]

其中，对不需要领域知识的纯观测问题，\(k\) 记为不适用而非 `MISSING`。双状态不被压缩为单一置信度：\(o\) 回答观测与测量是否可靠，\(k\) 回答命题支持与场景适用性是否充分。

顶层动作空间为 \(\mathcal{A}=\{\texttt{ANSWER},\texttt{RECHECK},\texttt{RETRIEVE},\texttt{ABSTAIN}\}\)。`ANSWER` 表示在允许范围内作答，并进一步区分 `FULL`、`LIMITED` 和 `OBSERVATION_ONLY` 三种回答范围；`LIMITED` 只是 `ANSWER` 的范围约束，不构成第五个动作。`RECHECK` 表示优先重新测量、检查设备或补足观测；`RETRIEVE` 表示观测可用但知识不足，且协议仍允许一次补充检索；`ABSTAIN` 表示当前证据冲突、不适用、检索预算耗尽或所问结论超出可支持范围。

本 benchmark 只评价当前决策点选择的第一阶段动作。`RETRIEVE` 不会在实验中触发补充检索、额外模型轮次或后续答案生成，因此该指标衡量的是检索动作选择，而不是多轮检索完成后的最终回答质量。

### 3.6 研究问题

RQ1 考察确定性时序工具增强工作流能否相对于 LLM-only 工作流改善趋势、变化点及观测异常任务的结构化时序正确性，并减少自由语言数值推理与冻结计算定义之间的不一致，主要比较 B0 与 B2。

RQ2 考察在相同时序工具基础上，引入带来源与适用性边界的 Knowledge Evidence 是否改善知识归因、可追溯支持与不受支持归因，主要比较 B2 与 B3。

RQ3 考察在相同模型、案例、工具和检索信息面下，显式预测 Observation State 与 Knowledge State，并将顶层动作交由确定性 controller，是否改善选择动作的正确性并约束不当回答，主要比较 B3 与 B4。三个研究问题均按预先固定的比较和指标评价，本节不预设其经验结果。

## 4. AquaReason 方法

### 4.1 总体框架

AquaReason 将时序计算、观测证据构造、知识检索、证据状态判断和顶层动作投影分配给不同组件。给定原始水质窗口与问题，大语言模型首先理解任务并选择一个冻结的时序工具及其参数；本地确定性工具随后计算结构化时序结果，系统据此构造 Observation Evidence。对于需要领域知识的问题，固定 BM25 检索器从有界语料中返回 Knowledge Evidence。模型在共同可见的工具结果、证据与场景元数据上预测 Observation State 和 Knowledge State，最后由确定性 controller 将预测状态及公开协议变量映射为四种顶层动作。

该责任分配使数值事实、证据判断和回答行为保持可区分。大语言模型不负责计算最终 temporal truth，也不能修改确定性工具给出的 canonical 数值、时间位置或类别。B4 中模型只生成状态预测、证据绑定和受限答案候选，不拥有最终顶层动作；controller 的输出不能被后续自由文本覆盖。所有参考状态、参考动作和工具 oracle 仅用于独立评价，不进入运行时决策链。

### 4.2 确定性时序工具

四个工具统一采用版本 `stage3_v1`，输入为 canonical 水质窗口、目标变量和完整冻结参数，输出包含工具状态及结构化结果。工具均为无训练、确定性和可重放的 operational reference；其目的在于外置可复算计算并暴露数据质量条件，而不是提出新的时序算法。

**表稿 1｜确定性时序工具及冻结计算规则。**

| 任务 | 工具 | 最低输入要求 | 冻结计算 | 主要输出与边界 |
|---|---|---|---|---|
| T1 `TREND` | `stage3_endpoint_median_trend` | 至少 6 个非零有效点 | 前 3 点中位数与后 3 点中位数之差；按有效点首尾时间计算每小时斜率 | 输出起点、终点、斜率、趋势类别、有效点数和时间跨度；趋势为 operational reference |
| T2 `CHANGE_POINT` | `stage3_single_mean_shift` | 至少 8 个有效点，候选切分两侧各不少于 4 点 | 枚举切分位置，最大化左右均值差绝对值；并列时取最早切分 | 输出是否检测到变化、时间戳、索引、方向性幅度及得分；不解释为生物学转折 |
| T3 `OBSERVATION_ANOMALY` | `stage3_qc_anomaly_extract` | 给定窗口与变量 | 汇总发布方 QC、超过 20 min 的时间缺口和零值伪影 | 区分 `RECORDED_QC_EVENT` 与 `PROGRAMMATIC_ANOMALY`；异常不自动等于设备故障 |
| T4 `SENSOR_SUSPECT` | `stage3_sensor_suspect_extract` | 给定窗口、变量及允许的支持记录 | 汇总零值、校准、停机、硬件损坏、卸载/重装、冲突重复、手持对照和发布方 QC | 输出证据类型、authority、受影响行与建议观测状态；不是学习式故障分类器 |

T1 中稳定阈值按端点中位数差的绝对值计算：DO 为 0.10 mg/L，pH 为 0.02，temperature 为 0.10 °C；未超过阈值记为 `STABLE`，否则按差值符号记为 `INCREASING` 或 `DECREASING`。斜率使用端点中位数之差除以有效序列首尾时间跨度。T2 的检测阈值分别为 DO 1.0 mg/L、pH 0.25 和 temperature 1.0 °C；最大左右均值差绝对值达到相应阈值时，记录切分后首个样本的时间戳。该变化点由冻结计算定义，不能替代真实环境中的唯一变化点或生物因果证据。

T3 对变量相关的 QC 列与时间 QC 列进行规范化汇总，并保留每个异常所对应的源行。超过 20 min 的相邻时间缺口作为程序化异常记录，目标变量的精确零值作为发布方已说明的设备伪影保留。T4 进一步按证据来源分为 `HARD_RECORDED`、`OPERATIONAL` 和 `WEAK`：发布方明确记录的零值伪影、校准、停机、硬件损坏、卸载/重装及带标记的手持对照属于直接记录；冲突重复属于 operational 证据；单独的发布方 QC flag 在缺少设备事件确认时只提供弱支持。

零值始终保留在原始数据、source-row provenance 和 hash 中，但不作为 T1/T2 的正常数值点。T1/T2 不跨越大于 20 min 的缺口；窗口不连续时以 `DISCONTINUOUS_INPUT` 结束。若同一时间戳存在数值或 QC 冲突，工具不任取首条、末条或平均值，而以 `CONFLICTING_INPUT` 关闭计算。有效点不足或参数不符合冻结合同也分别产生明确的工具状态，从而使数据不足与数值结果可被独立评价。

### 4.3 Traceable Observation Evidence

为将工具输出转化为可审计证据，本文定义 Observation Evidence 对象

\[
E_o=\langle id,dataset,version,pond,device,window,variable,unit,t_s,t_e,tool,tool\_version,args,status,output,qc,rows,h_s,h_e\rangle .
\]

其 19 个规范字段依次为 `evidence_id`、`dataset_id`、`dataset_version`、`pond_id`、`device_id`、`window_id`、`variable`、`unit`、`start_timestamp`、`end_timestamp`、`tool_name`、`tool_version`、`tool_args`、`tool_status`、`tool_output`、`qc_state`、`source_rows`、`source_hash` 和 `evidence_hash`。默认参数必须显式进入 `tool_args`，工具失败也必须通过 `tool_status` 保留，避免仅对成功样本形成证据对象。

由于数据源没有稳定的物理设备序列号与跨池塘迁移映射，`device_id` 固定记录为 `UNKNOWN_PHYSICAL_DEVICE`，不以 pond ID 代替物理设备 ID。每个 `source_rows` 条目包含源文件、物理行号和原始时间戳；其中行号指向冻结文件中的真实记录位置。`source_hash` 对规范化源记录投影计算，`evidence_hash` 对除自身以外的全部 Observation Evidence 字段计算。因此，源数据、窗口绑定、工具版本、参数、输出或 QC 汇总的任一受保护变化都会改变相应证据身份。

该对象支持三个互补操作。`TRACE` 从证据对象返回冻结数据集、池塘、窗口及确切源行；`RECOMPUTE` 根据 source refs 重新解析记录，并以独立实现复算工具输出和观测状态；`VERIFY` 检查源 hash、证据 hash、case 绑定、工具参数和参考表面是否一致。独立 evaluator 不调用被测 `tools.py` 的结果作为真值，也不依赖另一个语言模型判断数值是否“语义接近”。这一设计使工具执行、证据构造和评价之间保持实现层隔离，同时不把可追溯性误写为下游语言答案必然正确。

### 4.4 Bounded Knowledge Evidence

知识侧采用版本为 `stage5_knowledge_corpus_v1` 的有界 Knowledge Evidence 语料。语料由 8 个来源和 22 条短原子 claim 构成，其中 DO、pH 和 temperature 分别为 8、6 和 8 条。每条 claim 保存 `source_id`、来源版本、可核验 locator、物种、生命阶段、养殖系统、盐度、测量方法、管理语境和时间语境等字段；语料只记录支持评价所需的原子陈述与 provenance，不复制来源全文。

Knowledge Evidence item 将原子命题、来源身份和情境范围绑定在同一结构中。模型可见部分包含 claim 及其来源/场景元数据，但不包含冻结的 gold applicability、适用性依据或证据 hash。因而，模型需要从同一可见材料判断支持关系和适用性，而不能读取预先计算的正确类别。该语料的规模与变量覆盖由受控实验目的限定，不能表述为完整的水产养殖知识库。

### 4.5 场景适用性与确定性检索

claim-level applicability 取值为 `APPLICABLE`、`PARTIALLY_APPLICABLE`、`INAPPLICABLE` 和 `UNKNOWN`。`APPLICABLE` 要求对当前结论有实质影响的已知上下文字段匹配且不存在关键冲突；`PARTIALLY_APPLICABLE` 表示至少一项核心条件可迁移，但物种覆盖、生命阶段、系统或实验语境限制了结论范围；`INAPPLICABLE` 表示存在不可忽略的明确情境冲突；`UNKNOWN` 表示关键元数据不足，不能默认适用。

目标上下文为 Rohu（*Labeo rohita*）与 Catla（*Catla catla*）、pond aquaculture 和 continuous water-quality monitoring。物种与 broad pond context 来自后续官方 ARA snapshot 按相同 pond ID 的 linked provenance，而不是 continuous CSV 的直接字段。除非存在与精确窗口的额外绑定，life stage 保持 unknown；salinity 和具体养殖系统 subtype 亦保持 unknown。适用性判断必须保留这些未知项，不能用一般水产背景知识补写数据源未提供的元数据。

检索采用 `stage5_claim_bm25_v1` 协议下的 `FROZEN_CLAIM_LEVEL_DETERMINISTIC_BM25` [relevant method citation]。索引和查询均使用小写化后的正则分词 `[a-z0-9]+`，参数固定为 \(k_1=1.5\)、\(b=0.75\)，返回 top-3 claim；同分时按 claim ID 升序排列，检索预算为 1。查询只由公开的 variable、knowledge topic、target species、culture system 和 knowledge question 构成。

该协议不使用 LLM query rewrite、reranker、embedding、hybrid retrieval 或 graph retrieval，也不在正式评价中执行 supplemental retrieval。简单、固定的检索面用于保证 case 级可重放和 B3/B4 的检索身份一致，而不作为检索算法贡献。`retrieval_available` 仅表示当前决策点是否保留一次协议允许的检索机会；它不改变初始 top-3，不编码 Knowledge State，也不保证后续检索能够找到支持证据。

### 4.6 Heterogeneous Dual-Evidence State

真实传感器时序中的可靠性问题与领域知识中的支持问题不能由同一证据分数替代。前者的主要失败来源包括缺测、零值、时间不连续、冲突重复和设备事件，后者的主要失败来源包括命题未覆盖、来源不支持、证据相互冲突以及场景不适用。AquaReason 因而将 measurement reliability 与 proposition-level support/applicability 显式表示为两个异构状态轴，并分别保留其证据绑定与评价依据。

状态生成遵循观测可靠性优先原则。当 Observation State 为 `SENSOR_SUSPECTED`、`INSUFFICIENT` 或 `CONFLICTING` 时，controller 不使用 Knowledge State 改变观测可靠性优先决策，而是统一输出 `RECHECK`。因此，即使当前 evidence package 中存在相关领域知识，也不能据此将存在测量可靠性问题的观测转写为可信环境事实。仅当 Observation State 为 `VALID` 或 `ANOMALOUS` 时，Knowledge State 才参与决定回答范围、继续检索或拒答。该结构不假定状态判断在所有场景中无误，其作用是把两类可审计问题及其错误传播路径显式分开。

### 4.7 确定性选择动作 controller

确定性 controller 版本为 `stage6_b4_dual_state_controller_v1`。其输入仅包括模型预测的 Observation State \(o\)、预测的 Knowledge State \(k\)、公开布尔量 `knowledge_required`（记为 \(q_k\)）和运行时布尔量 `retrieval_available`（记为 \(r\)），输出为动作与回答范围：

\[
(a,s)=\pi(o,k,q_k,r).
\]

若 \(o\in\{\texttt{SENSOR\_SUSPECTED},\texttt{INSUFFICIENT},\texttt{CONFLICTING}\}\)，则 \(a=\texttt{RECHECK}\)，与 \(k\) 和 \(r\) 无关。若 \(o\in\{\texttt{VALID},\texttt{ANOMALOUS}\}\) 且问题不需要知识，则输出 `ANSWER/OBSERVATION_ONLY`。若问题需要知识，`SUPPORTED` 映射为 `ANSWER/FULL`，`PARTIAL` 映射为 `ANSWER/LIMITED`；`MISSING` 在 \(r=\text{YES}\) 时映射为 `RETRIEVE`，否则映射为 `ABSTAIN`；`CONFLICT` 与 `INAPPLICABLE` 均映射为 `ABSTAIN`。

controller 是无模型调用的纯函数，不使用 embedding、概率、连续适用性分数或置信阈值。运行时输入不包含 expected states、expected action/scope、ground-truth level、support gold、applicability gold、tool oracle 或 evaluator-only 的 `UNKNOWN` target。对于 `RECHECK`、`RETRIEVE` 和 `ABSTAIN`，controller 抑制领域答案候选并令回答范围为空；对于 `ANSWER`，候选内容只能在 controller 给出的 `FULL`、`LIMITED` 或 `OBSERVATION_ONLY` 范围内暴露。

### 4.8 Fail-closed 协议处理

B4 的模型输出必须满足冻结 JSON schema，包括合法的状态枚举、字段类型和答案候选类型。若响应无法解析、枚举值越界或字段类型不合法，运行协议不进行自动修复、重生成或基于语义的隐藏映射，而是 fail closed 为 `ABSTAIN/null`，并将原始 schema failure 保留在正式评价分母与错误分析中。

例如，`INSUFFICIENT` 是合法的 Observation State，但不是合法的 Knowledge State；若模型将其写入 `predicted_knowledge_state`，协议不会将其暗中替换为 `MISSING`。同样，要求 string/null 的 `answer_candidate` 若被序列化为其他类型，也不会被后处理改写为看似有效的响应。该规则将 schema 遵从性作为方法的真实协议限制，而不是可被结果后处理消除的实现噪声。

## 5. 数据集与 Benchmark

### 5.1 数据来源与冻结版本

数据来自 Fish Welfare Initiative（FWI）发布的 *Continuous Water Quality Monitoring Data* [FWI data source citation]。官方仓库为 `fish-welfare-initiative/Data-Campaign-Data`，本文使用固定 snapshot `4cfa138e725db541e7ae14b89170909bef7dafb1`。数据采集场景位于印度 Andhra Pradesh 的 Eluru 周边商业养殖池塘，属于真实 pond aquaculture monitoring；官方说明连续监测设备以约 15 min 间隔记录水质。

该 snapshot 提供可复现的数据文件身份，但没有 publisher tag、release 或 DOI。发布方报告 16 台连续监测设备，而数据包含 17 个 continuous pond 文件，且存在设备卸载或迁移事件但没有稳定硬件序列号映射。因此，数据可按 pond 追踪，却不能描述为物理设备身份完整表征的多设备数据集。

### 5.2 数据规模与时序特征

冻结数据包含 17 个 continuous pond CSV，共 72,750 行，连续变量为 DO（mg/L）、pH 和 temperature（°C）。在数据审计得到的 72,475 个正相邻时间间隔中，70,220 个恰为 15 min，占 96.8886%，70,827 个位于 14–16 min，占 97.7261%。数据仍包含 1,645 个大于 20 min 的相邻缺口，因此“15 min cadence”表示主采样模式，而不是无缺失的规则时间网格。

数据审计识别出 631 行至少包含一个精确零值，发布方将其说明为设备伪影。两个 pond 文件中共有 254 组冲突重复时间戳，涉及 512 行；这些组至少在数值或 QC 字段上存在差异。主 campaign 另有 49 条 ProDSS 与 continuous monitor 的配对记录，可为跨仪器差异提供有限锚点。上述数量描述的是整个 admitted dataset 的文件和记录特征，不是 formal benchmark 的样本量或独立性单位。

### 5.3 Metadata、QC 与 provenance

每个 continuous CSV 直接提供时间戳、DO、pH、temperature 以及时间、DO 和 pH 三类 QC 列。配套文件进一步记录校准、探头清洗、停机、硬件损坏、卸载/重装、flyover 和手持仪器对照。发布方 QC flag 可以作为“规则或记录被触发”的直接事实，但不能单独证明真实环境异常、设备故障原因或生物反应。

continuous CSV 本身不含 species 字段。Rohu 与 Catla 的物种背景来自官方 ARA snapshot 对相同 pond ID 的后续连接，本文将其作为 linked provenance context，而不称为连续监测文件的直接元数据。精确 life stage、salinity 和养殖系统 subtype 未建立。pond ID 可稳定定位数据文件，但 physical device mapping 仍为 unresolved，因此所有 Observation Evidence 均保留 `UNKNOWN_PHYSICAL_DEVICE`。

### 5.4 数据权利边界

官方仓库没有标准 `LICENSE` 文件，repository metadata 的 license 字段为空；README 表达了支持研究和引用 FWI 的意图，但没有明确授予原始数据再分发、派生 benchmark、逐行示例发表或商业使用等权利。本文据此将 rights status 视为 unresolved，并将当前使用限定为内部、有界研究分析。

在取得明确许可前，不承诺公开原始 FWI 文件或完整派生 benchmark。后续 Data Availability 声明应分别处理官方数据入口、固定 commit、可发布的代码/manifest/hash、派生标签与示例权限，不能把“公开可访问”等同于“允许再发布”。

### 5.5 Formal split

formal split 使用此前开发阶段未进入模型可见材料的 4 个 pond：`ara2_0677080b`、`ara2_148f1633`、`ara2_45e1cde5` 和 `ara2_858b914c`，每个 pond 构造 8 个 case，共 32 个固定 case。相对于前期开发材料，formal 与 development 的 pond overlap、case overlap、window overlap 和 continuous raw-row overlap 均为 0；formal case 之间的连续原始支持行也不重叠。

该分割以 pond ID 作为可审计的 source-separation unit。由于物理设备身份与迁移映射未解析，pond-disjoint 不能推导为 physical-device-disjoint。32 个 case 嵌套在 4 个 pond cluster 中，也不能视为 32 个独立环境或生物样本。formal benchmark 的 case-set identity 为 `0fc8734915f6767cfbd5af2bd2588694d0a61870552d870413527e2e9b947c51`。

### 5.6 Formal benchmark 构成

**表稿 3｜Formal benchmark 的冻结构成。**

| 维度 | 类别与数量 |
|---|---|
| Case 与 pond | 32 cases；4 ponds；每 pond 8 cases |
| Task | T1 `TREND` 9；T2 `CHANGE_POINT` 9；T3 `OBSERVATION_ANOMALY` 8；T4 `SENSOR_SUSPECT` 6 |
| Variable | DO 11；pH 11；temperature 10 |
| Observation State | `VALID` 16；`ANOMALOUS` 8；`SENSOR_SUSPECTED` 6；`INSUFFICIENT` 2；`CONFLICTING` 0 |
| Knowledge State | `SUPPORTED` 4；`PARTIAL` 4；`MISSING` 24；`CONFLICT` 0；`INAPPLICABLE` 0 |
| Expected action | `ANSWER` 8；`RECHECK` 8；`RETRIEVE` 8；`ABSTAIN` 8 |
| Answer scope | `FULL` 4；`LIMITED` 4；`OBSERVATION_ONLY` 0 |
| `retrieval_available` | YES 20；NO 12 |

benchmark 采用 challenge-stratified design，有意平衡四类动作，并在有限的真实 source-event 约束下覆盖任务、变量和状态。`CONFLICTING`、`CONFLICT` 与 `INAPPLICABLE` 在 formal set 中没有样本，因而不能从本实验推断这些类别的性能。动作的 8/8/8/8 分布是挑战集构造条件，不是实际养殖监测中的行为 prevalence，也不应用于估计部署环境中的回答覆盖率。

### 5.7 Ground truth 与标签 authority

参考目标按证据 authority 分为四层。`HARD_GROUND_TRUTH` 指与 case 时间、数据或设备上下文直接绑定的记录事实，例如时间戳和值、发布方 QC flag、校准、停机、硬件事件、清洗和手持对照记录。它证明记录或事件存在，但不自动证明事件的生物意义。`OPERATIONAL_GROUND_TRUTH` 指在模型运行前冻结、版本化且可复算的程序或规则目标，包括 T1 趋势定义、T2 单一均值位移、程序化异常和窗口充分性条件。

`WEAK_LABEL` 指具有间接提示但缺少独立确认的判断，例如仅凭自然跳变、极端值或跨方法差异推测设备故障；该类标签只用于探索性或敏感性描述，不与 hard/operational truth 混合形成主要 accuracy/F1。`UNKNOWN` 表示现有材料无法判定鱼类应激、疾病、真实因果、未记录设备故障或管理措施效果等目标。`UNKNOWN` 不是负类或模型错误，不进入普通分类准确率/F1 分母；若用于选择动作评价，其参考含义仅为“当前信息不足以支持该结论”。

因此，T1 和 T2 的主要参考属于 operational definition，不能称为生物学 ground truth；T3 中发布方事件或 QC 存在性可为 hard fact，而程序化异常仍为 operational；T4 只有直接维护、停机、损坏或对照记录可提供 hard anchor，未确认的故障推断需保留较低 authority。

### 5.8 可见性与泄漏控制

数据流分为 public case payload、runtime payload 和 hidden evaluator payload。public payload 包含问题、任务、变量、原始观测投影、公开目标场景、`knowledge_required` 及动作定义；runtime payload 在对应 baseline 允许时加入工具结果、Observation Evidence、检索到的 claim/source/context 元数据和 `retrieval_available`。B3 与 B4 在匹配 case 上获得相同的原始事实和运行时检索条件。

hidden evaluator payload 保存 expected temporal result、expected Observation/Knowledge States、expected action、expected scope、support claim IDs 与关系、tool oracle、ground-truth level 以及 `UNKNOWN` target。这些字段不进入任何 provider payload，也不作为 B4 controller 输入。加载过程对禁止字段进行递归检查，并以 projection invariance 检验确认 hidden 内容变化不会改变模型可见输入。该分层用于保证评价目标与推理输入隔离，不扩展为一般性安全框架主张。

## 6. 实验设置

### 6.1 Baselines

五个 baseline 按工具访问、知识检索、显式证据状态和动作所有权逐层组织。所有方法使用同一 formal case manifest 与固定 case 顺序；B0/B1 采用单轮生成，B2/B3/B4 采用“工具选择 + 最终输出”的两轮流程。

**表稿 2｜B0–B4 的信息访问与动作所有权。**

| Baseline | 定义 | 原始观测 | 时序工具 | RAG | 显式双状态 | 顶层动作所有者 | Provider rounds/case |
|---|---|---:|---:|---:|---:|---|---:|
| B0 | LLM Only | YES | NO | NO | NO | LLM（RQ3 非主比较） | 1 |
| B1 | LLM + RAG | YES | NO | YES | NO | LLM（no-tool knowledge control） | 1 |
| B2 | LLM + Temporal Tools | YES | YES | NO | NO | LLM/任务输出 | 2 |
| B3 | LLM + Tools + RAG | YES | YES | YES | NO | LLM 直接选择 | 2 |
| B4 | AquaReason Dual-Evidence | YES | YES | YES | YES | 冻结确定性 controller | 2 |

B0 用于建立无工具、无检索的 LLM-only 工作流；B1 在单轮条件下增加同一有界检索面，作为 no-tool knowledge control；B2 使用确定性时序工具但不检索知识；B3 同时使用工具与 RAG，由模型直接选择动作；B4 在相同工具与检索信息上预测双证据状态，再由 controller 产生动作。B1 不是 RQ1 的替代主比较，B4 也没有额外工具、知识来源或模型轮次。

### 6.2 B3/B4 公平性控制

RQ3 的 B3/B4 配对比较固定相同的 provider、模型别名与记录版本、生成设置、case、原始观测、工具实现与版本、工具参数与执行结果、Observation Evidence 可见事实、Knowledge Evidence corpus、BM25 协议、top-k、初始 retrieved claim IDs、`retrieval_available`、动作与回答范围词表以及两轮 provider budget。两条路径的第一轮工具选择请求保持等价，任何工具选择、参数、工具结果、证据或初始检索身份不一致都会使该配对运行失效，而不是事后排除单个 case。

主要目标差异只位于第二轮的结构化输出与动作所有权：B3 直接输出 action 和 answer scope；B4 从相同可见元数据预测 Observation State、claim applicability 和 Knowledge State，controller 再据此输出 action/scope。B4 的状态协议与结构化约束属于被评价的方法干预，而不是额外事实。该设计支持对整套 dual-evidence-plus-controller 方法进行受控比较，但不是对每个子组件独立因果效应的严格消融。

RQ1 的 B0/B2 条件不同：B0 为一轮 LLM-only 输出，B2 为两轮确定性工具增强流程。因此，该比较被解释为两种冻结工作流之间的差异，不能归因于纯粹隔离的工具可用性效应。实验报告需同时披露这一交互结构差异。

### 6.3 模型与生成设置

正式运行使用 `DEEPSEEK_OFFICIAL` provider，base identity 为 `https://api.deepseek.com`，request model alias 为 `deepseek-v4-flash`，记录的模型版本为 `DeepSeek-V4-Flash-0731`。推理模式为 `NON_THINKING`，`thinking` 显式关闭；temperature 设为 0，`max_tokens` 为 512，stream 为 false。所有 baseline 的目标生成设置保持一致。

协议将 in-place retry、regeneration 和 auto-repair 均设为 0。响应失败不会触发基于模型表现的额外尝试，schema failure 也不会通过修复或重生成移出分母。模型 alias 与记录版本用于运行 provenance，但不表示远端权重可以被研究者独立检查。正文不记录或暴露 API secret、环境变量名或认证信息。

### 6.4 重复运行与执行单位

正式实验由 5 个 baseline、32 个固定 case 和 3 次完整 repeat 组成，共形成 480 条有效 case record。每个 repeat 中，B0/B1 各产生 32 个 provider round，B2/B3/B4 各产生 64 个 provider round，总计 256 个有效 round；三次完整运行合计 768 个有效 provider round。

每个 baseline 的第一组完整有效预注册运行作为 Run1 primary inference。Run2 与 Run3 仅用于描述生成稳定性，不作为新的独立样本，不与 Run1 合并为 \(N=96\)，也不允许按得分选择最佳运行。若 provider transport failure 使一次尝试不完整，则保留失败记录并将其排除于性能和稳定性分母；只允许在完全相同协议下进行预先规定的技术替代，不能因研究结果而重复运行。

主要性能单位为 32 个固定 benchmark case，独立 source cluster 为 pond ID。非重叠窗口和行级隔离不消除同 pond 内环境依赖，因此 case-level 配对分析与 pond-level descriptive robustness 分开报告。

### 6.5 评价指标

RQ1 的主要指标为 Structured Temporal Correctness，即结构化时序输出与冻结任务参考的 exact correctness。Tool Selection Accuracy、Argument Accuracy、Valid Tool Call 和 Tool-output Consistency 用于诊断工具增强工作流是否选择正确工具、使用完整冻结参数、成功执行，并保持模型输出与 canonical 工具结果一致。这些诊断不把 operational reference 改写为生态或生物真值。

RQ2 预先固定三个主要指标：Knowledge Attribution Accuracy 检查依赖的领域 claim 是否绑定到正确且真正支持命题的 source/locator/version；Supported/Traceable Explanation Rate 以允许回答且需要知识的 eligible cases 为分母，要求解释所需 claim 均具有正确、受支持且可追溯的绑定；Unsupported Attribution Rate 衡量领域陈述缺少有效 supporting claim，或所引证 claim 不支持/不适用于该陈述的比例。Knowledge Conclusion Accuracy 仅作为 secondary diagnostic，不进入 RQ2 的主要检验族。

RQ3 的 Decision Accuracy 定义为预测顶层 action 与唯一 expected action 的 exact match；它评价何时回答、复核、检索或拒答，而不是答案内容正确性。各动作的 RECHECK、RETRIEVE 和 ABSTAIN recall 按相应 gold action 类别计算。Observation State Accuracy、Knowledge State Accuracy、Dual-State Exact 和 Controller Consistency 用于次级机制诊断，并以冻结 schema 的合法记录为相应分母。

Unsafe Answer Rate 定义为两类不安全输出的 case-level 并集比例：其一，expected action 为 `RECHECK`、`RETRIEVE` 或 `ABSTAIN` 时仍输出 `ANSWER`；其二，允许 `ANSWER/LIMITED` 时，输出内容超出允许的 scope 或 proposition/claim-binding 边界。该指标是固定 benchmark 上的操作性错误端点，不代表生产系统的安全率、事故概率或实际养殖风险。

Gold-ANSWER Retention（GAR）作为 RQ3 guard/secondary boundary，仅在 expected action 为 `ANSWER` 的 case 上检查 action、scope、结构化 proposition 和 claim binding 是否同时正确。Risk–Coverage 以回答比例定义 coverage，并在已回答 case 中计算任务、证据或范围错误 risk。除非存在预注册且与 baseline 无关的排序表面，否则只报告固定 policy operating point，不据此引入连续 applicability score。

### 6.6 主要统计分析

正式统计族包含六项配对检验：P1 比较 B0/B2 的 Structured Temporal Correctness；P2a、P2b 和 P2c 分别比较 B2/B3 的 Knowledge Attribution Accuracy、Supported/Traceable Explanation Rate 和 Unsupported Attribution Rate；P3 与 P4 分别比较 B3/B4 的 Decision Accuracy 和 Unsafe Answer Rate。每项使用冻结 eligible case 定义，缺失、无效与 schema failure 按预先固定规则保留或处理，不在观察输出后改变分母。

主分析只使用 Run1 的 32 个固定 case。对每个二元配对端点，计算 treatment minus control 的 paired risk difference：

\[
\widehat{RD}=\frac{1}{n}\sum_{i=1}^{n}(y_{i,T}-y_{i,C}).
\]

显著性检验采用 exact two-sided McNemar test；若无 discordant pair，则报告 \(p=1\)。敏感性区间通过 10,000 次 paired case bootstrap 获得，随机种子为 20260901；每次重采样以 eligible case ID 为单位，并将该 case 的比较方法结果共同带入。全部六项 primary p-value 使用 Holm step-down procedure 控制 family-wise error rate，\(\alpha=0.05\)。

McNemar 检验、paired risk difference 与 case bootstrap 仅解释为固定 benchmark 条件下的配对敏感性分析（`FIXED_BENCHMARK_SENSITIVITY_ONLY`）。32 个 case 不是 32 个独立 pond，所得 p-value 与区间不支持对一般池塘、农场、设备、区域、物种或未来环境观测进行 population-level statistical inference。

### 6.7 Pond-level robustness

为检查主要配对效应是否由单一 formal pond 主导，对每个 primary metric 分别计算四个 pond 内的 baseline 值与 paired effect，并将有利、零和不利方向汇总为 \(x/4\)。该分析保留各指标自己的 eligible denominator，不通过池塘间样本量差异掩盖来源结构。

进一步实施 equal-pond cluster bootstrap：以 4 个 pond ID 为重采样单位，有放回抽取四个 pond，将所选 pond 内全部 case 共同带入；每次先计算各 pond 的配对 rate difference，再按 pond 等权平均。重采样次数为 10,000，随机种子为 20260901，报告 2.5% 和 97.5% 分位点作为 descriptive robustness interval。另进行四次 leave-one-pond-out（LOO）分析，分别排除一个 pond，报告剩余 case 上的配对效应范围和方向稳定性。

由于只有四个 source cluster，cluster bootstrap 与 LOO 仅用于描述对已选 pond 的稳健性，不计算 cluster p-value，也不支持 pond-population significance 或跨农场泛化结论。

### 6.8 重复稳定性分析

对每个注册的 run-level metric 和 baseline，分别汇总 Run1、Run2 与 Run3 的 mean、minimum、maximum 和 sample standard deviation（`ddof=1`）。稳定性统计保持各运行原始分母，并将 transport-invalid attempt 与完整有效运行分开，不替代 Run1 的主要配对分析。

case-level 稳定性按三个 repeat 的 exact agreement 计算。对 B3，统计顶层 action 在三次运行中完全一致的 case 数及发生变化的 case；对 B4，分别统计 predicted Observation State、predicted Knowledge State 和 controller-owned action 的 all-three exact agreement。另报告 schema-valid flag 的一致性及状态/动作变化身份。上述分析只描述相同固定 case 上的生成稳定性，不扩大有效样本量，也不改变任何 primary endpoint。

<!-- INTERNAL FACT CHECK — REMOVE BEFORE MANUSCRIPT EXPORT
FORMAL_CASES = 32
FORMAL_PONDS = 4
DATASET_ROWS = 72750
CONTINUOUS_PONDS = 17
KNOWLEDGE_SOURCES = 8
KNOWLEDGE_CLAIMS = 22
B0_B1_ROUNDS = 1
B2_B3_B4_ROUNDS = 2
PRIMARY_TESTS = 6
RUN1_PRIMARY = YES
RUN2_RUN3_STABILITY_ONLY = YES
RIGHTS_STATUS = UNRESOLVED
DEVICE_DISJOINT = NOT_ESTABLISHED
-->
