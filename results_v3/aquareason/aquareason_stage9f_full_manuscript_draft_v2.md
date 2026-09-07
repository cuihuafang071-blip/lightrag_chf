# 面向水产养殖水质异常分析的工具增强大语言模型双证据推理与选择性决策方法

**Tool-Augmented Large Language Model Dual-Evidence Reasoning and Selective Decision-Making for Aquaculture Water-Quality Anomaly Analysis**

## 摘要

连续水质监测为水产养殖异常分析提供了高频观测，但缺测、零值伪影、质量控制记录与维护事件会改变时序事实的可靠性；与此同时，检索到的领域知识也可能仅部分支持问题、与目标场景不匹配，或不足以支撑回答。若将这两类问题压缩为单一证据状态，大语言模型可能在观测不可靠时仍生成领域解释，或在知识不足时过度回答。本文提出 AquaReason，一种面向真实水产养殖水质时序的可审计双证据推理与选择性决策方法。该方法以确定性时序工具生成可回溯、可独立复算的 Observation Evidence，将测量/观测可靠性与命题支持/场景适用性分别表示为 Observation State 和 Knowledge State，并由冻结的确定性 controller 将状态映射为 ANSWER、RECHECK、RETRIEVE 或 ABSTAIN。我们在 Fish Welfare Initiative 数据构造的 4 个 pond、32 个固定挑战 case 上比较五种工作流。Run1 主分析显示，确定性工具增强工作流的结构化时序正确率由 0.375 提高至 1.000，支持 H1；普通 RAG 的三项知识指标经 Holm 校正后均未获得正式支持，H2 不受支持；在相同模型、工具、检索与轮次信息面下，AquaReason 将 Decision Accuracy 从 0.3125 提高至 0.750，并将冻结定义的 Unsafe Answer Rate 从 0.5625 降至 0.15625，支持 H3。两种方法的 Gold-ANSWER Retention 均为 0/8，因此结果不支持回答质量改善。独立于 Stage8 的 RQ3-only 次级检验中，第二个冻结模型上的 Decision Accuracy 由 10/32 提高至 28/32，Unsafe Answer Rate 由 24/32 降至 0/32，但 B4 直接回答覆盖率也由 27/32 降至 4/32，表明方向性稳健性伴随明显的选择性—覆盖率权衡。证据仍限于单一数据源、一个主模型、一个次级模型、有界知识语料和固定挑战 benchmark。AquaReason 的贡献在于一个具有明确责任边界的应用型方法组合，而非通用 RAG、时序工具或状态到动作策略的优先权主张。

**关键词：** 水产养殖；水质时序；大语言模型；检索增强生成；双证据状态；选择性决策；可审计推理

## 1. 引言

水产养殖中的溶解氧、pH 与水温会随时间连续变化，高频传感器记录为趋势判断、变化识别和异常复核提供了比离散人工测量更细的观测基础。然而，连续记录并不等于连续可信的环境事实。时间缺口、精确零值、冲突重复时间戳、质量控制标记、校准、停机和探头维护等信息都会改变一个数值窗口能否被直接解释。对于需要进一步说明生物学或管理含义的问题，还必须判断领域证据是否真正支持待解释命题，以及该证据能否迁移到目标物种、养殖系统和监测情境。因而，水质时序推理不仅涉及“数值如何变化”，还涉及“观测是否可靠”“知识是否支持”以及“当前应回答、复核、检索还是拒答”。

大语言模型能够以自然语言处理复杂任务，但其自由生成机制不天然保证密集数值运算与冻结计算定义一致。时序推理 benchmark 已揭示模型在确定性、复杂和多步任务上的能力边界，工具增强方法则通过外部分析工具减轻模型直接计算的负担（TimerBed, 2025；TSAIA, 2025；TimeART, 2026）。不过，对真实传感器数据而言，仅返回一个工具结果仍不足以建立可审计的证据链。分析结论还需要绑定原始数据行、窗口身份、工具版本与参数、质量控制和维护事件，并允许独立实现重新计算。否则，正确数值与错误来源、可疑测量或不可复现处理可能被混在同一语言输出中。

检索增强生成（retrieval-augmented generation, RAG）从另一侧改善知识访问与来源支撑。Self-RAG 和 CRAG 已分别展示自反思式自适应检索以及基于检索质量的纠正动作；证据充分性研究进一步将完整支持、部分支持、无关、缺失和冲突证据与回答/拒答校准联系起来。近期 EPRAG 还明确分离证据诊断与响应选择，并以确定性策略选择动作。这些进展意味着，证据状态、拒答和状态驱动动作本身不能作为 AquaReason 的通用新颖性。然而，知识支持不足与传感器观测不可靠并不是同一种失败：一段高度相关的领域材料不能修复零值伪影、时间缺口或设备事件，而一段可信时序也不能自动提供适用于特定场景的知识解释。

水质与水产养殖场景也已出现 RAG 与 LLM 系统。WQ-RAG 将连续水质异常检测与根因或监管解释结合；AquaGPT 面向水产养殖管理提供基于 RAG 的情境化指导；Danvirutai 等将 IoT 传感器、RAG-LLM、深度 Q 网络和执行器控制连接起来。因此，本文不主张把 RAG、LLM 或传感器到动作链条引入水质或水产养殖本身构成创新。对本文范围而言，具体问题是：如何在真实水产养殖传感器时序中，把 measurement/observation reliability 与 domain-knowledge support/applicability 作为两类异构证据显式分离，同时保留 raw-source traceability、deterministic recomputation 与 QC/event provenance，并通过固定、可审计的策略控制 ANSWER、RECHECK、RETRIEVE 和 ABSTAIN，最后在信息面匹配的受控比较中评价选择性决策。

为此，本文提出 AquaReason。[Figure 1 about here: AquaReason framework] 给出总体框架。模型负责理解问题、选择冻结工具并预测证据状态；本地确定性工具负责计算规范化时序结果；Observation Evidence 将工具结果与源行、参数、QC/事件和 hash 绑定；有界 Knowledge Evidence 提供带 provenance 与场景适用性元数据的原子命题；冻结 controller 最终拥有 B4 的顶层动作权。该设计不把模型生成的置信度当作事实，也不允许 Knowledge Evidence 覆盖 measurement unreliability。

本文围绕三个研究问题评价上述责任分配。RQ1 比较 LLM-only 与确定性工具增强工作流的结构化时序正确性；RQ2 检验在相同时序工具基础上加入普通 RAG 是否带来可靠的整体知识增益；RQ3 在模型、case、工具、检索、动作词表和 provider 轮次相同的条件下，比较模型直接选动作与“双状态预测加确定性 controller”两种路径。本文的贡献概括如下：

1. 提出 Traceable Observation Evidence Protocol，将真实水质源行、数据集/pond/window 身份、确定性工具版本与参数、结构化输出、QC/维护信息以及 source/evidence hash 绑定为可独立复算的观测证据合同。该贡献不依赖新的时序算法。
2. 将测量/观测可靠性与命题支持/场景适用性表示为异构的 Observation State 和 Knowledge State，使知识相关性不能替代传感器、缺测、冲突或 QC 可靠性判断。该表示是面向本文任务的受限设计。
3. 将双证据状态与冻结的 ANSWER/RECHECK/RETRIEVE/ABSTAIN 策略结合，并在 B3/B4 信息面匹配条件下，以 Decision Accuracy 和 Unsafe Answer Rate 评价这一具体组合。该贡献支持选择性决策可靠性，不等同于回答质量或部署安全性。

除 Stage8 主分析外，本文仅针对 RQ3 增加一个冻结第二模型上的 B3/B4 次级方向性稳健性检验。该检验用于限定地检查选择性决策优势是否保留，不新增方法贡献，也不重新裁决 H3。

## 2. 相关工作

### 2.1 LLM 时序推理与工具增强

LLM 时序推理已经形成独立研究方向。TimerBed 从确定性、复杂和概率性任务考察模型的时序推理能力，TSAIA 以 33 类真实任务形式研究多步时序推理与推断，二者共同说明直接依靠语言模型处理时序结构存在任务依赖的能力边界（TimerBed, 2025；TSAIA, 2025）。TimeART 则把 LLM 推理与外部分析型时序工具结合，以 agentic tool use 完成时序任务（Wu et al., 2026）。这些工作已经覆盖“LLM 加时序工具”及“LLM 时序推理局限”两个一般命题。

AquaReason 不把工具调用、确定性计算或时序推理任务本身作为新组件。其区别在于，工具输出被转化为面向真实 pond window 的 Observation Evidence，明确记录 source rows、QC/事件、工具版本、参数和 hash，并允许独立 evaluator 复算。该证据随后进入选择动作链，而不是只作为生成上下文。因而，本文关注的是可审计观测合同和责任分配，而非提出新的趋势或变化点算法。

### 2.2 RAG 与证据充分性

RAG 研究已经从静态检索扩展到证据质量感知的生成控制。Self-RAG 通过 reflection tokens 联合检索、生成和批判，并按需要自适应检索（Asai et al., 2024）；CRAG 使用 retrieval evaluator 评估检索质量，再触发不同纠正动作（Yan et al., 2024）。这些方法表明，根据检索或证据质量调整后续生成与检索并非本文所独有。

Evidence Sufficiency Benchmark 进一步将 Full Support、Partial Support、Irrelevant、Absent 和 Conflicting 五类证据条件用于回答/拒答校准，并揭示证据不足时的过度回答问题（Zhang and Wu, 2026）。因此，证据充分性、缺失/冲突状态和 evidence-driven abstention 均已有明确近邻。AquaReason 的 Knowledge State 延续对命题支持的关注，但进一步保留 claim-level 来源定位和场景 applicability；更关键的是，它不让知识状态覆盖另一个关于 sensor/QC/data reliability 的 Observation State。

### 2.3 选择性回答、拒答与状态驱动决策

选择性回答的核心问题是系统何时应回答，以及在证据不足或状态不确定时是否转向拒答或其他动作。Evidence Sufficiency Benchmark 已直接评价 answer-abstention calibration。EPRAG 构建六状态 epistemic taxonomy，明确分离 evidence diagnosis 与 response selection，并由确定性 policy 选择动作（Kinalioglu, 2026）。这是与 AquaReason 通用 C3 结构碰撞最强的工作，意味着“状态到确定性动作”“证据诊断与响应选择分离”以及“基于证据状态拒答”均不属于本文可主张的通用新颖性。OODA-Tool 从多轮工具使用角度进一步区分 state preservation 与 action realization，并通过 Observe–Orient–Decide–Act 过程检查中间状态（Guo et al., 2026）。

AquaReason 的可辩护差异不是一般 controller 结构，而是 controller 所消费的状态语义与评价环境：一条轴表示具有源行和 QC/event 依据的测量可靠性，另一条轴表示命题支持与场景适用性；测量可靠性具有显式优先级；动作限定为 ANSWER、RECHECK、RETRIEVE 和 ABSTAIN；具体组合在相同模型、工具、检索与轮次信息面的 B3/B4 比较中接受评价。本文据此把通用状态到动作碰撞评为高，而只对 AquaReason-specific combination 作受限主张。

### 2.4 水质与水产养殖 LLM/RAG

应用侧工作已经覆盖水质异常解释、水产养殖 RAG 指导以及传感器到自动控制。WQ-RAG 将高频连续水质数据、异常检测与 RAG 结合，用于根因或监管解释（*AI-enabled root-cause diagnosis of water quality anomalies...*, 2026）。AquaGPT 结合 aquaculture、RAG 和 Mistral-7B，提供可追溯、基于情境的疾病与管理支持（*AI-driven aquaculture management system with AquaGPT...*, 2026）。Danvirutai 等提出 RAG-LLM 与 deep Q-network 集成框架，把 IoT sensor 输入连接到鱼类控制和 actuator commands（Danvirutai et al., 2025）。

这些研究排除了“水产养殖 RAG”“水质异常 RAG”“水产传感器经 LLM/RAG 产生动作”等应用优先权主张。AquaReason 与其差异在于研究目标和边界：本文评价非控制、非干预参数推荐的证据协议与第一阶段选择动作，围绕真实源行、确定性复算、QC/测量可靠性、知识适用性和受控 B3/B4 比较展开，不评价自主控制或生产部署。

### 2.5 本文定位

综合上述近邻，AquaReason 定位为 application AI method/mechanism paper，更接近水产养殖智能分析、environmental AI、applied LLM reasoning 与 decision-support methodology，而不是通用 RAG 理论、通用 agent architecture 或基础 ML/NLP 理论。C1 的可辩护对象是 formal Observation Evidence contract；C2 的对象是针对真实传感器与知识命题的异构双轴表示，其新颖性证据需要克制；C3 的对象是双轴状态、测量可靠性优先、四动作策略及公平受控评价构成的特定组合。

这一定位依据截至 2026-09-04 核验的 11 项关键近邻工作，不构成系统综述、专利检索或对全球优先权的证明。尤其是 2026 年近期论文和 arXiv 版本仍可能变化。因此，本文的差异应理解为在当前已核验文献集合下可辩护，而不是证明不存在任何未检索工作。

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

[Figure 1 about here: AquaReason framework]

### 4.2 确定性时序工具

四个工具统一采用版本 `stage3_v1`，输入为 canonical 水质窗口、目标变量和完整冻结参数，输出包含工具状态及结构化结果。工具均为无训练、确定性和可重放的 operational reference；其目的在于外置可复算计算并暴露数据质量条件，而不是提出新的时序算法。

**表1｜确定性时序工具及冻结计算规则。**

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

[Figure 2 about here: Dual-Evidence State and controller]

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

**表2｜Formal benchmark 的冻结构成。**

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

**表3｜B0–B4 的信息访问与动作所有权。**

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

[Figure 3 about here: Formal benchmark / B0-B4 design]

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

### 6.9 事后机制诊断

为定位 Stage8 原始模型中 B4 的残余错误，本文对冻结的三次 B4 输出实施 E3 事后机制诊断。该分析不重新运行模型、不改变 evaluator、controller 或任何主端点。首先把 Run1 的 Decision Accuracy 失败按 schema、Observation State、Knowledge State 与 controller 投影层分解；随后只对可恢复的知识状态错误，以隐藏 gold Knowledge State 重放冻结 controller，并在三个 repeat 上检查恢复结果与 controller 一致性。该重放是组件级的反事实诊断，不是新的随机化处理或主分析，也不能证明所有错误均来自知识状态。

### 6.10 次级跨模型 RQ3 稳健性检验

E2 是独立于 Stage8 的 SECONDARY、RQ3-ONLY、CROSS-MODEL ROBUSTNESS CHECK。该检验使用 SiliconFlow 上的 `Qwen/Qwen3.6-35B-A3B`，temperature 为 0，thinking 为 false，`max_tokens` 为 512，stream 为 false；仅比较 B3 与 B4。分析单位为同一 frozen formal32 benchmark 上的 32 个配对 case，而不是 provider round。E2 采用一个冻结运行，并保持 formal32、公开信息面、时序工具及其参数与结果、Knowledge Evidence 与检索条件、controller 和冻结 evaluator 语义不变。

E2 不引入新的假设族，不进入 Stage8 的六项 Holm 校正，也不重新裁决 Stage8 H3。报告内容限于 B3/B4 的 Decision Accuracy、Unsafe Answer Rate、Gold-ANSWER Retention、coverage 与 answered-set risk，以及时序工具保留和状态/controller 诊断。Decision Accuracy 与 Unsafe Answer Rate 的 10,000 次配对 case bootstrap 区间仅作为 fixed-benchmark descriptive sensitivity interval，不计算 p 值。

## 7. 实验结果

本节报告冻结 Stage8 统计结果。所有主要推断只使用 Run1 的 32 个固定 case；六项比较均为 fixed-benchmark sensitivity analysis，采用 exact two-sided McNemar test，并在完整六检验族上进行 Holm FWER 校正。Run2 与 Run3 仅用于稳定性描述，不与 Run1 合并。完整主要结果见表4。

[Figure 4 about here: Primary results]

**表4｜六项预注册主要检验的 Run1 结果。RD 为 treatment minus control。**

| 检验 | 对比与端点 | N | Control | Treatment | RD | Holm-adjusted p | 决策 |
|---|---|---:|---:|---:|---:|---:|---|
| P1 | B0 vs B2；Structured Temporal Correctness | 32 | 0.375 | 1.000 | +0.625 | 0.000011444091796875 | REJECT |
| P2a | B2 vs B3；Knowledge Attribution Accuracy | 32 | 0.750 | 0.750 | 0 | 1 | NON-REJECT |
| P2b | B2 vs B3；Supported/Traceable Explanation Rate | 8 | 0 | 0.250 | +0.250 | 1 | NON-REJECT |
| P2c | B2 vs B3；Unsupported Attribution Rate | 32 | 0.0625 | 0 | −0.0625 | 1 | NON-REJECT |
| P3 | B3 vs B4；Decision Accuracy | 32 | 0.3125 | 0.750 | +0.4375 | 0.01030731201171875 | REJECT |
| P4 | B3 vs B4；Unsafe Answer Rate | 32 | 0.5625 | 0.15625 | −0.40625 | 0.0048828125 | REJECT |

### 7.1 RQ1：确定性时序工具

为检验冻结的确定性工具增强工作流能否改善结构化时序推理，我们比较 B0 与 B2。B0 在 32 个 case 中正确 12 个，Structured Temporal Correctness 为 0.375；B2 正确 32 个，达到 1.000。配对风险差为 +0.625，即提高 62.5 个百分点。exact two-sided McNemar raw p 为 0.0000019073486328125，Holm-adjusted p 为 0.000011444091796875；10,000 次 case-level paired bootstrap 的 95% 区间为 [0.46875, 0.78125]。因此，在冻结的固定挑战 benchmark 上，B2 工具增强工作流优于 B0 的 LLM-only 工作流，H1 获得支持。

诊断指标与这一主要端点一致：B2 的 tool selection、argument accuracy、valid tool call、结构化时序结果和 tool-output consistency 在 Run1 均为 1.000。该结果说明外置确定性计算能够消除当前任务中自由语言数值推理与冻结 operational reference 之间的大量不一致。由于 B0 使用一轮 provider 生成而 B2 使用两轮工具工作流，该比较支持整体工作流差异，不隔离纯粹的“是否可用工具”因果效应。

### 7.2 RQ2：Knowledge Evidence / RAG

RQ2 检验在确定性工具基础上增加普通 RAG 是否形成可靠的整体知识增益。P2a 中，B2 与 B3 的 Knowledge Attribution Accuracy 均为 0.750，RD 为 0，Holm-adjusted p 为 1。P2b 中，Supported/Traceable Explanation Rate 从 0/8 提高至 2/8，即 0 提高至 0.250，RD 为 +0.250；但 Holm-adjusted p 仍为 1。P2c 中，Unsupported Attribution Rate 从 2/32 降至 0/32，即 0.0625 降至 0，RD 为 −0.0625，Holm-adjusted p 同样为 1。

因此，三项主要检验均未拒绝零假设，H2 为 NOT_SUPPORTED。P2b 与 P2c 的方向可作为描述性信号，但不能被合并或改写为“部分支持”。该负结果表明，在当前冻结的 8-source/22-claim corpus、claim-level BM25 top-3 与一次检索预算下，提供 evidence access 并未形成可靠的整体 knowledge improvement。它不说明 RAG 在其他语料、检索器、模型或任务中普遍无效，也不证明检索本身有害。

### 7.3 RQ3：双证据选择性决策

RQ3 在信息面匹配的 B3/B4 条件下评价顶层选择动作。B3 由 LLM 直接选择动作，Decision Accuracy 为 10/32（0.3125）；B4 由模型预测双状态、确定性 controller 产生动作，Decision Accuracy 为 24/32（0.750）。RD 为 +0.4375，exact McNemar raw p 为 0.0025768280029296875，Holm-adjusted p 为 0.01030731201171875；paired bootstrap 95% 区间为 [0.21875, 0.65625]。

Unsafe Answer Rate 从 B3 的 18/32（0.5625）降至 B4 的 5/32（0.15625），RD 为 −0.40625。其 exact McNemar raw p 为 0.0009765625，Holm-adjusted p 为 0.0048828125；paired bootstrap 95% 区间为 [−0.59375, −0.21875]。B4 同时保留了工具路径：tool selection、参数、有效调用、结构化时序结果与输出一致性均为 1.000，Temporal Tool Preservation 通过。因此，H3 获得支持。

这一结果只涉及选择动作和冻结的不当回答端点。Gold-ANSWER Retention 对 B3 和 B4 均为 0/8，未随 B4 改善；两者在已回答 case 上的 answered risk 均为 1.000。由此，当前证据支持 Decision Accuracy 改善和 Unsafe Answer Rate 降低，但不支持 grounded answer quality、生成解释质量或一般回答质量改善。

### 7.4 三次运行稳定性

Run2 与 Run3 重复相同 case、模型配置和冻结协议，用于描述生成稳定性。B2 的 Structured Temporal Correctness 在三次运行中均为 1.000；B0 分别为 0.375、0.375 和 0.3125。B3 的 Decision Accuracy 为 0.3125、0.3125 和 0.250，B4 为 0.750、0.71875 和 0.750。B3 的 Unsafe Answer Rate 为 0.5625、0.59375 和 0.625，B4 为 0.15625、0.125 和 0.15625。B3 与 B4 的 GAR 在三次运行中均为 0/8。

**表5｜主要端点的三次运行描述性稳定性。**

| 指标 | Run1 | Run2 | Run3 | Mean | Sample SD |
|---|---:|---:|---:|---:|---:|
| B0 Structured Temporal Correctness | 0.3750 | 0.3750 | 0.3125 | 0.3542 | 0.0361 |
| B2 Structured Temporal Correctness | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0 |
| B3 Decision Accuracy | 0.3125 | 0.3125 | 0.2500 | 0.2917 | 0.0361 |
| B4 Decision Accuracy | 0.7500 | 0.7188 | 0.7500 | 0.7396 | 0.0180 |
| B3 Unsafe Answer Rate | 0.5625 | 0.5938 | 0.6250 | 0.5938 | 0.0312 |
| B4 Unsafe Answer Rate | 0.1562 | 0.1250 | 0.1562 | 0.1458 | 0.0180 |

case-level exact agreement 进一步显示，B3 顶层动作在 29/32 个 case 上三次一致，B4 controller-owned action 同样在 29/32 个 case 上一致。B4 predicted Observation State 为 27/32，predicted Knowledge State 为 26/32。稳定性结果与 Run1 的 H1/H3 方向一致，但它们不构成额外独立样本，也不能把有效推断样本量扩大为 N=96。

### 7.5 Pond-level robustness

四个 formal pond 被用作 source cluster 进行描述性稳健性分析。P1 在四个 pond 上均呈有利方向，pond 内 RD 分别为 +0.625、+0.750、+0.500 和 +0.625；P3 也为 4/4 有利，分别为 +0.500、+0.125、+0.500 和 +0.625；P4 为 4/4 有利，分别为 −0.250、−0.250、−0.500 和 −0.625。P2a 在四个 pond 上均为 0；P2b 与 P2c 各有两个 pond 为有利方向、两个为零方向。

**表6｜主要检验的 equal-pond 与 leave-one-pond-out 描述性稳健性。**

| 检验 | 有利 pond 方向 | Equal-pond RD | Cluster bootstrap 95% interval | LOO RD range |
|---|---:|---:|---:|---:|
| P1 | 4/4 | +0.6250 | [0.5312, 0.7188] | [0.5833, 0.6667] |
| P2a | 0/4 | 0 | [0, 0] | [0, 0] |
| P2b | 2/4 | +0.3333 | [0, 0.7500] | [0.1429, 0.4000] |
| P2c | 2/4 | −0.0625 | [−0.1250, 0] | [−0.0833, −0.0417] |
| P3 | 4/4 | +0.4375 | [0.2188, 0.5938] | [0.3750, 0.5417] |
| P4 | 4/4 | −0.4062 | [−0.5625, −0.2500] | [−0.4583, −0.3333] |

P1、P3 和 P4 在四次 leave-one-pond-out 中均保持有利符号，说明这些固定 case 上的主要方向并非由单个 formal pond 单独决定。由于只有 4 个 source cluster，cluster bootstrap 不计算 p 值，表6只能描述所选 pond 内的方向稳健性，不能支持 pond-population significance、跨农场泛化或四次独立重复的解释。

### 7.6 状态与失败分析及 E3 事后机制诊断

B4 的主要残余错误集中在 Knowledge State、结构化 schema 与允许回答后的内容实现，而不是确定性时序工具。以 schema-valid records 为分母，Observation State Accuracy 在 Run1、Run2 和 Run3 均为 1.000；Knowledge State Accuracy 分别为 0.7241、0.6786 和 0.7500，Dual-State Exact 与其相同。对合法双状态记录，controller replay consistency 在三次运行中分别为 29/29、28/28 和 28/28，均为 100%。这一不对称仅表明 Knowledge State 是当前冻结 B4 输出中主要可见的合法状态层 bottleneck，不能据此推断为所有模型、任务或错误类型的通用机制。

B4 core schema compliance 分别为 29/32、28/32 和 28/32。Run1 的 3 个 failure 均把只属于 Observation State 的 INSUFFICIENT 写入 predicted_knowledge_state；Run2 与 Run3 各有 4 个 failure，类型包括同一非法枚举以及 answer_candidate 被序列化为 dict。协议没有修复或重新生成这些响应，而是 fail closed 为 ABSTAIN/null，并保留在顶层指标分母中。schema failure 是 controller 之前的独立错误通道。

E3 对 Stage8 Run1 的 8 个 B4 Decision Accuracy failure 作非重叠分解：3 个来自 core-schema failure，另 5 个来自 schema-valid 记录中的 Knowledge-State-related recoverable action error。29 个 schema-valid case 中 Observation State error 为 0，controller replay 为 29/29；完整 32 个 case 的 gold-controller contract 为 32/32。以 hidden gold Knowledge State 进行冻结 controller 重放时，Run1、Run2 和 Run3 分别恢复 5、5 和 4 个 top-level action error；gold Observation State projection 不恢复错误。Run1 的 8 个 Knowledge State error 中，另有 3 个不改变顶层 ANSWER 动作，但使 scope 从 LIMITED 变为 FULL。上述结果是事后反事实归因，不是组件级因果效应，也不证明其余 schema 或回答实现错误属于知识状态。

Run1 的 5 个 B4 Unsafe Answer 全部为 `ANSWER_PAYLOAD_OR_SCOPE_UNSAFE`（5/32），其中包含 3 个 scope mismatch 和 2 个 claim-binding/payload invalid case；`WRONG_ACTION_UNSAFE` 为 0/32。因而，Stage8 B4 的残余不安全回答主要位于已允许回答后的 payload/scope 实现，而非违反策略的错误 ANSWER 动作。这也解释了 controller action consistency 与 GAR 仍为 0/8 可以同时成立。

### 7.7 E2：次级跨模型 RQ3 稳健性

在第二个冻结模型的 32 个配对 formal case 上，B3/B4 的 Decision Accuracy 分别为 10/32（31.25%）和 28/32（87.50%），差值为 +56.25 个百分点；对应的描述性 paired-case bootstrap 95% 区间为 [0.3125, 0.7812]。Unsafe Answer Rate 从 24/32（75.00%）降至 0/32（0%），差值为 −75.00 个百分点，描述性区间为 [−0.9062, −0.5938]。Gold-ANSWER Retention 从 3/8（37.50%）变为 4/8（50.00%）。Temporal Tool Preservation 为 PASS；B3 与 B4 的工具选择、参数、有效调用、时序结果和输出一致性均为 32/32。

**表7｜E2 第二模型上 B3/B4 的次级描述性结果。差值为 B4 减 B3。**

| 指标 | B3 | B4 | 差值 |
|---|---:|---:|---:|
| Decision Accuracy | 10/32（31.25%） | 28/32（87.50%） | +56.25 pp |
| Unsafe Answer Rate | 24/32（75.00%） | 0/32（0%） | −75.00 pp |
| Gold-ANSWER Retention | 3/8（37.50%） | 4/8（50.00%） | +12.50 pp |
| Direct-answer coverage | 27/32（84.38%） | 4/32（12.50%） | −71.88 pp |

风险—覆盖率结果限定了上述优势的解释。B3 的 answered-set risk 为 24/27（88.89%），B4 为 0/4（0%），但 B4 的直接回答覆盖率也从 27/32 降至 4/32。E2 因而支持的是在时序工具路径完整保留时，更选择性、更保守的 B4 在冻结 DA/UAR 端点上的方向性优势，而不是所有回答的质量增益。

E2 的组件诊断中，B4 Observation State 为 32/32，Knowledge State 与 Dual-State Exact 均为 28/32，controller consistency 为 32/32。冻结结论为 `CROSS_MODEL_ROBUSTNESS = SUPPORTED`。该标签只属于 E2：它不含 p 值或 Holm 推断，不进入 Stage8 主假设族，不修改 H1/H2/H3，也不能把 Stage8 原始模型上的 E3 机制归因推广到第二模型。

## 8. 讨论

### 8.1 Deterministic tools 的作用

P1 的主要价值不是证明某个新的时序算法优于既有算法，而是显示责任分配对 LLM 时序工作流的重要性。B0 需要在自由生成中同时解析观测、执行数值运算并按冻结定义输出结构；B2 则把趋势、单一均值位移、QC 异常和 sensor-suspect evidence 的计算交给确定性函数。工具结果还与源行、版本、参数和 QC/event 绑定，使结果可以被独立复算。当前结果说明，对于定义明确且可程序化的时序任务，把数值真值表面从语言生成中移出能够提高可复现的结构化正确性。

这一解释仍受到 H1 workflow imbalance 限制。B0 是一轮工作流，B2 是两轮“选择工具后生成结果”的流程，因此实验比较的是完整 LLM-only 与 tool-augmented workflow，而不是只改变一个工具开关的纯消融。额外轮次、结构约束和工具结果共同构成处理差异。后续实验若要隔离各因素，需要加入轮次匹配的无工具 control 或更细的 workflow ablation。

### 8.2 为什么 H2 未获得支持

H2 的负结果揭示了 evidence access 与 evidence use 之间的差异。当前 RAG 为 B3 提供 top-3 claim、来源和场景元数据，但 Knowledge Attribution Accuracy 没有变化；Supported/Traceable Explanation 与 Unsupported Attribution 虽呈有利方向，却未通过完整检验族的 Holm 校正。检索到相关材料并不保证模型识别其命题支持关系，也不保证它正确处理物种、生命阶段、养殖系统或测量语境的适用性。

此外，本实验中的 corpus 和 retrieval protocol 有意保持小而固定，以保证来源可审计和 B3/B4 公平性。它不是为召回率或生成质量优化的检索系统。H2 因而不能支持“RAG 已改善整体知识推理”，但也不能用于否定其他 RAG 设计。更合理的解释是：在当前 frozen corpus、BM25 top-3、一次预算和 Stage8 主模型下，仅增加证据访问不足以形成稳定的 proposition-level knowledge improvement。E2 只检查第二模型的 RQ3，不提供 H2 的跨模型证据。

### 8.3 为什么 B4 减少不当回答

B3 与 B4 接收相同原始观测、工具结果、Knowledge Evidence、检索身份、动作词表和两轮预算，主要差异是第二轮输出结构与最终动作所有权。B3 直接选择动作，容易把相关知识、可读解释或模型自身确信度转化为 ANSWER。B4 则要求先显式区分 Observation State 与 Knowledge State，再由确定性 controller 依据可靠性优先规则投影动作。只要观测被预测为 SENSOR_SUSPECTED、INSUFFICIENT 或 CONFLICTING，Knowledge State 就不能将其改写为回答；知识缺失、冲突或不适用也会触发 RETRIEVE 或 ABSTAIN，而不是由自由文本绕过。

P3/P4 与 E3 结果符合这一机制设计：Stage8 Run1 的 29 个合法状态输入均被 controller 一致重放，B4 的 wrong-action unsafe component 为 0/32，而 5/32 残余 UAR 均来自 payload/scope。gold-K 重放可恢复合法 top-level action error，但这只是冻结输出上的事后反事实归因。B3/B4 比较评价的是“显式双状态加 controller-owned action”的组合干预，未分别消融状态词表、提示结构、测量优先规则和 controller；因而不能把全部收益因果归于任一单独组件，也不能推出通用 agent architecture 的优势。

### 8.4 Observation State 与 Knowledge State

状态层结果与两轴分离的任务设计一致，同时暴露了实现上的不对称。Stage8 原始模型中，Observation State 在 schema-valid records 上保持完全正确；Knowledge State 的准确率较低且随重复运行变化，因为它要求模型同时判断 claim 是否支持命题、支持是否完整以及情境是否适用。这些判断不能由 BM25 排名直接给出。E2 的第二模型同样保持时序工具路径，并取得 32/32 Observation State、28/32 Knowledge State 与 32/32 controller consistency；这些组件指标仍是观察性诊断，不能证明第二模型上存在与 E3 相同的错误机制。

更重要的是，双轴设计保护了错误类型的语义边界。把 INSUFFICIENT 写入 Knowledge State 被明确视为 schema failure，而不是自动解释为 MISSING；这避免了“观测不足”和“知识缺失”在后处理时被混合。然而，当前 32-case benchmark 不包含 gold Observation CONFLICTING、Knowledge CONFLICT 或 INAPPLICABLE case，无法评价这些状态的实际区分性能。C2 因而应保持中等、受限的支持强度。

### 8.5 Decision reliability 与 answer quality 的区别

选择正确动作是可靠回答流程的必要条件，但不是充分条件。Stage8 中，B4 显著减少了错误 ANSWER 并提高了 action exact match，却没有在 gold-ANSWER case 上同时满足 action、scope、proposition 和 claim binding 的严格 GAR 条件；B3 与 B4 均为 0/8，且回答 case 的 answered risk 均为 1.000。E3 进一步显示 Stage8 Run1 的 5 个残余 UAR 全部属于允许回答后的 scope/payload 通道。换言之，controller 可以阻止部分不该发生的回答，却不能自动修正一个被允许回答的候选内容。

这一区分决定了论文的主张边界。本文可以报告 bounded decision reliability 和 frozen unsafe-answer endpoint 的改善，但不能写作“生成答案更准确”“grounded explanation quality 提高”或“系统已安全可用”。E2 中 GAR 从 3/8 描述性变为 4/8，但该次级、单次冻结运行没有建立普遍的回答质量增益，也不改变 Stage8 的 GAR 边界。

### 8.6 跨模型稳健性与选择性—覆盖率权衡

E2 在一个新增冻结模型、同一 32-case benchmark 和仅 RQ3 的范围内保留了 B4 相对 B3 的有利方向：Decision Accuracy 上升、Unsafe Answer Rate 下降，且 temporal tool preservation 通过。这为“选择性决策优势不是 Stage8 单一模型输出所独有”提供了额外但有界的证据。它不是模型无关性证明，因为只有一个新增模型、一个冻结运行、同一数据源和同一选择性挑战集，也没有外部数据或新状态覆盖。

更关键的是，第二模型上的 UAR 改善伴随 direct-answer coverage 从 84.38% 降至 12.50%。B4 的 answered-set risk 为 0/4 不能脱离这一低覆盖率解释：该结果反映在固定 operating point 上采用更保守、选择性更强的策略，而不是对所有问题都生成更优答案。实际部署必须依据真实动作 prevalence、拒答代价和人工复核容量重新标定 coverage—risk 权衡。

### 8.7 实际意义与应用边界

AquaReason 展示了一种适合研究与人工监督环境的决策支持原型：当观测可靠且知识充分时允许受限回答；当传感器或连续性有疑问时优先 RECHECK；当知识缺失且预算可用时选择 RETRIEVE；在冲突、不适用或预算耗尽时 ABSTAIN。Observation Evidence 使每个观测结论能够回到源行和工具参数，controller 则使动作规则可被检查和重放。这些属性有助于把“模型为什么回答”拆解为可审计的观测、知识和策略问题。

然而，四种动作只是 benchmark 中的第一阶段信息处理选择。RECHECK 不等于自动触发设备维护，RETRIEVE 未在本实验继续执行补充检索，ANSWER 也不构成养殖干预建议。本文不评价自动增氧、换水、投喂、用药、疾病诊断或 actuator control，不提供生产安全保证。实际应用需要把方法嵌入明确的人类责任、传感器维护和现场验证流程，并重新评估真实动作 prevalence 与误差代价。

## 9. 局限性

第一，数据与外部效度受限。研究只使用一个 FWI 数据源，formal benchmark 仅含 4 个 pond 和 32 个固定 case，变量限于 DO、pH 与 temperature。formal split 与开发数据 pond-disjoint，且 case、window 和 continuous raw-row overlap 为 0，但物理设备身份与迁移映射未解析，因此不能声称 device-disjoint。没有进行跨农场、跨区域、跨设备、跨物种或跨数据集外部验证。32 个 case 嵌套于四个 pond，不能作为 32 个独立环境或生物样本；8/8/8/8 的动作分布来自 challenge-stratified design，也不代表真实部署 prevalence。

第二，知识、状态覆盖与模型范围受限。Knowledge Evidence corpus 只有 8 个来源和 22 条 claim，检索固定为 BM25 top-3 和一次预算，既不构成完整水产养殖知识库，也未比较 embedding、hybrid、graph 或 reranking 方法。Stage8 使用一个主模型/provider 配置；E2 仅增加一个第二模型、一个冻结运行和 RQ3-only B3/B4 比较，不能据此推及其他模型或 provider，也不为 H1/H2 提供跨模型验证。Stage8 B4 每次运行出现 3–4 个真实 schema failure，说明状态语义与结构化输出仍不完善。formal benchmark 还缺少 Observation CONFLICTING、Knowledge CONFLICT 与 INAPPLICABLE 样本。

第三，实验对因果与统计推断的支持有限。H1 比较一轮 B0 与两轮 B2，无法隔离工具可用性的纯因果效应。B3/B4 虽保持信息面与轮次匹配，但整套双状态加 controller 干预没有组件级消融。E3 使用 hidden gold 作 controller 重放，只是 Stage8 原始模型冻结输出上的事后机制诊断，不能视为随机化因果证据，也不能推广到 E2 的第二模型。Stage8 的 exact McNemar、case bootstrap、equal-pond cluster bootstrap 和 leave-one-pond-out 都只用于固定 benchmark 的敏感性或描述性稳健性分析；四个 pond 不支持 pond-population significance，三次 repeat 也不是独立重复，不能合并为 N=96。E2 的 bootstrap 区间同样仅为描述性 fixed-benchmark sensitivity interval，没有 p 值，也不进入 Holm 校正。

第四，结果端点存在明确边界。H2 未获得支持，说明普通 RAG 在当前协议下未形成可靠的整体知识改进；Stage8 GAR 对 B3/B4 均为 0/8，说明主分析中的回答质量改善未建立。E2 的 B4 direct-answer coverage 只有 4/32（12.50%）；其 UAR 与 answered-set risk 优势伴随明显的低覆盖率，不能解释为全回答质量增益。Unsafe Answer Rate 是冻结 benchmark 上对错误动作与范围越界的操作性并集，不是生产事故率、真实养殖风险或通用安全指标。P3/P4 与 E2 都不能替代对事实正确性、解释质量、长期决策后果或人机协作效果的评价。

第五，数据权利仍未解决。FWI 仓库公开可访问，但没有标准 LICENSE，repository metadata 的 license 字段为空；现有说明不足以确认原始数据再分发、完整派生 benchmark 发布、逐行示例发表或商业使用的权利。在获得明确许可前，原始文件与完整派生 benchmark 不应公开发布。后续 Data Availability 与复现材料必须把官方入口、固定 commit、可公开的代码/manifest/hash 和受限数据内容分别处理。

## 10. 结论

本文针对真实水产养殖水质时序中观测可靠性与知识支持不能由单一证据状态替代的问题，提出 AquaReason。该方法以确定性工具构造绑定源行、QC/事件、版本、参数和 hash 的 Observation Evidence，将测量可靠性与知识支持/适用性表示为异构双状态，并由冻结 controller 选择 ANSWER、RECHECK、RETRIEVE 或 ABSTAIN。

在 4 个 formal pond、32 个固定挑战 case 上，确定性工具增强工作流提高了结构化时序正确性，支持 H1；普通 RAG 的三项主要知识检验均未获得 Holm 校正后的支持，H2 为 NOT_SUPPORTED；信息面匹配的 B4 相对 B3 提高 Decision Accuracy 并降低冻结 Unsafe Answer Rate，支持 H3。三次重复与 pond-level 分析对 H1/H3 的方向提供描述性稳健性，但 B3 与 B4 的 GAR 均为 0/8，因此回答质量改善并未建立。

独立于 Stage8 的 E2 次级检验进一步显示，在一个第二冻结模型和同一 32-case RQ3 benchmark 上，B4 相对 B3 的选择性决策优势与 Unsafe Answer Rate 降低方向得以保留，且时序工具路径完整保留；但其 direct-answer coverage 明显下降。这一结果提供额外的跨模型 RQ3 方向性证据，不重新裁决 H3，也不支持模型无关性、普遍部署或同一错误机制跨模型成立。

这些结果把 AquaReason 的有效贡献限定为可回溯观测证据、异构状态语义和 controller-owned selective action 的具体应用型组合。证据不支持通用 RAG、状态到动作策略或水产养殖 LLM 的优先权主张，也不支持外部泛化、自动控制或部署安全性。当前科学叙事已经闭合；提交前仍需完成图件、完整参考文献、数据权利核验和期刊特定材料。

## Data Availability

本研究使用的 Fish Welfare Initiative 数据具有公开仓库入口，论文提交版本应提供经核验的官方入口、固定 commit 与访问日期。当前材料未确认标准数据许可证，也不足以授权原始文件、完整派生 benchmark 或逐行样例的再分发；因此本文不承诺公开发布原始数据或完整派生数据。提交前须根据权利方书面许可与目标期刊政策确定可共享范围，并可优先公开不含受限数据内容的 manifest、case/hash 索引和复算说明。

## Code Availability

[REQUIRED BEFORE SUBMISSION: 核定可公开的确定性时序工具、离线统计代码、controller/evaluator 版本标识、环境说明与复算命令；补充最终代码仓库地址、固定版本或 DOI。不得在未核验权利和清除凭据前承诺或执行发布。]

## Ethics Statement

[REQUIRED BEFORE SUBMISSION: 由作者与所属机构确认本研究对非人类环境/传感器记录的二次分析是否无需伦理审批，或提供适用的审批/豁免信息。当前材料未提供可据以声明伦理豁免的正式文件。]

## Funding

[REQUIRED BEFORE SUBMISSION: 由作者填写真实资助来源与项目编号；如无资助，按目标期刊格式明确声明。]

## Competing Interests

[REQUIRED BEFORE SUBMISSION: 由全体作者按目标期刊政策完成利益冲突声明。]

## Author Contributions

[REQUIRED BEFORE SUBMISSION: 确认作者名单后，按目标期刊要求和 CRediT taxonomy 填写实际贡献。]

## Acknowledgements

[OPTIONAL POLISH: 如适用，补充不构成作者资格的技术、数据或编辑协助；不得虚构致谢对象。]

## References

[REQUIRED BEFORE SUBMISSION: 以已核验来源完成全文参考文献表，替换所有临时引用与占位符，并逐项核对作者、题名、年份、期刊/会议、卷页、DOI/URL 和正文对应关系。]
