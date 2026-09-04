# AquaReason 项目总档案、论文事实基线与手册 V1

> 记录日期：2026-09-03
> 项目根目录：`/Users/cuihuafang/projects/LightRAG`
> 当前分支：`aquareason-v1`
> HEAD：`7d86e12e2ad1cce920bd00d4ccbfae6223352d79`
> 记录原则：`FACTS_FROM_ACTUAL_PROJECT_FILES_FIRST`
> 本文件用途：Stage 8 完成后的唯一项目总档案、Stage 9 论文事实基线、项目接管材料与导师汇报手册。它不新增实验结果。

# Part I — 摘要

## 1. 一句话研究题目

**AquaReason：面向真实水产养殖水质时序的可追溯双证据推理与确定性选择性决策方法。**

## 2. 我要解决什么问题

大语言模型可以描述水质变化，却容易算错趋势/变点、把传感器问题当成真实水质异常、引用与场景不匹配的知识，并在证据不足时仍然回答。AquaReason研究如何把可复算的观测证据和有适用边界的知识证据显式分开，再据此决定回答、复核、继续检索或拒答。

## 3. 为什么现有方法不够

- 纯 LLM 对密集时序数值并不可靠，答案也难以回到具体数据行复算。
- 普通 RAG 能提供文本，却不自动保证来源真正支持当前命题，也不保证物种、生命阶段、养殖系统和时间语境适用。
- 普通 Tools + RAG 通常仍由 LLM 直接决定是否回答，证据缺失、观测不可靠和知识不适用容易被混在一起。
- 水质中的零值、缺口、校准、设备迁移和 QC flag 具有不同证据强度，不能都写成“真实环境异常”或“设备故障”。
- 本研究需要可机器评价的工具—证据—状态—动作链，而不是用另一个 LLM 主观判断答案好坏。

## 4. 我的核心方法是什么

```text
真实水质时间序列 + 问题
          │
          ├─ LLM：理解任务、选择工具与参数
          ▼
冻结的确定性时序工具 ──> Observation Evidence ──> Observation State
                                                │
公开问题语境 ──> 固定 BM25 top-3 ──> Knowledge Evidence ──> Knowledge State
                                                │
                                                ▼
                                     Dual-Evidence State
                                                │
                                  冻结的确定性 controller
                                                ▼
                              ANSWER / RECHECK / RETRIEVE / ABSTAIN
```

LLM 不计算最终时序真值，也不拥有 B4 的顶层动作。工具负责数值和 QC/事件提取，检索器负责固定知识候选，LLM 预测两类证据状态，controller 按冻结表唯一生成最终动作。

## 5. 三个创新点

### C1 — Traceable Observation Evidence（可追溯观测证据协议）

将数据集版本、pond、时间窗、变量、单位、工具与参数、工具结果、QC、源文件/物理行号、source hash 和 evidence hash 绑定为一个可审计对象。它支持从回答追踪到原始行、独立重算工具结果并验证任何受保护字段是否变化。创新不在于提出新的时序算法，而在于把确定性工具结果变成可验证的正式证据协议。

### C2 — Heterogeneous Dual-Evidence State（异构双证据状态）

明确区分“观测是否可信、发生了什么”和“领域知识是否充分、适用”。Observation State 与 Knowledge State 使用不同枚举和来源，避免让知识文本覆盖测量可靠性问题。创新建立在真实水质时序、来源绑定的观测证据、上下文约束知识证据及其显式组合上，而不是声称首次发明状态机。

### C3 — Auditable Evidence-State-Driven Selective Decision（可审计的证据状态驱动选择性决策）

B4 中 LLM 只预测状态，冻结 controller 独占最终 `ANSWER / RECHECK / RETRIEVE / ABSTAIN`。每个动作可由输入状态确定性复算，非法模型输出 fail closed，不做自动修复。创新是双证据状态与可复现动作控制在同一受控水质时序链中的组合，不是声称首次让 LLM 拒答。

## 6. 数据用了什么

主数据是 Fish Welfare Initiative（FWI）的 **Continuous Water Quality Monitoring Data**，官方仓库 snapshot 为 `4cfa138e725db541e7ae14b89170909bef7dafb1`。本地有 25 个正式数据文件（3 XLSX + 22 CSV），其中 17 个连续 pond CSV、72,750 行，连续变量为 DO（mg/L）、pH（无量纲）和 temperature（°C）；名义采样间隔 15 分钟，96.8886% 的相邻间隔恰为 15 分钟。项目通过官方 ARA 数据的同 ID 连接，确认这 17 个 pond 的物种为 Rohu + Catla、系统粒度为 pond aquaculture；但连续数据文件本身没有物种字段，精确生命阶段、盐度和硬件 device mapping 仍未知。

Formal benchmark 使用此前 Stage 4–7 未暴露的 4 个 pond，每个 8 case，共 32 case。它在 pond、case ID、window 和连续源行层面与 DEV 不重叠；但 16 台设备与 17 个 continuous pond 的物理映射未解决，所以 **pond-disjoint 不等于 proven device-disjoint**。

## 7. 实验怎么设计

| Baseline | 定义 | Tools | RAG | 显式双状态 | 顶层动作所有者 | 每 case provider rounds |
|---|---|---:|---:|---:|---|---:|
| B0 | LLM Only | 否 | 否 | 否 | LLM | 1 |
| B1 | LLM + RAG | 否 | 是 | 否 | LLM | 1 |
| B2 | LLM + Temporal Tools | 是 | 否 | 否 | LLM/任务输出 | 2 |
| B3 | LLM + Temporal Tools + RAG | 是 | 是 | 否 | LLM 直接选 action | 2 |
| B4 | AquaReason | 是 | 是 | 是 | 冻结 controller | 2 |

B3 与 B4 使用同一模型、原始 case、工具及结果、知识库、BM25 top-3、`retrieval_available`、动作词表和两轮预算。唯一目标差异是 B4 的显式 Observation/Knowledge State 与 controller action ownership。正式实验为 5 baselines × 32 cases × 3 repeats；Run1 是主分析，Run2/Run3 仅看稳定性，不能合并写成 N=96。

## 8. 最关键结果

- **H1 = SUPPORTED**：B2 相对 B0 的结构化时序正确性提高 **62.5 个百分点**，P1 经 Holm 校正后仍拒绝零假设。
- **H2 = NOT_SUPPORTED**：三个预注册知识主指标 P2a/P2b/P2c 均未在 Holm 校正后拒绝零假设；有利描述性信号不能改写 hypothesis status。
- **H3 = SUPPORTED**：B4 相对 B3 的 Decision Accuracy 提高 **43.75 个百分点**，Unsafe Answer Rate 降低 **40.625 个百分点**，P3/P4 均经 Holm 校正后拒绝零假设。
- B4 的 GAR 未提高；三次均为零。这说明主要增益是**选择性决策可靠性与 unsafe-answer reduction**，不是已回答内容质量的提升。

## 9. 当前结论

在冻结的 32-case、4-pond 水质挑战 benchmark 上，确定性工具链显著改善了结构化时序任务；AquaReason 的双证据状态与确定性 controller 又显著改善了选择动作并减少不安全回答，且没有破坏工具结果。普通 RAG 提供了可追溯解释的机会，但没有在完整预注册知识指标族上形成可靠增益，因此 H2 不支持。当前结果足以支撑一篇边界清楚的机制论文，但不能声称通用水产诊断、回答质量全面提升、跨设备/跨农场泛化或生产部署安全。

## 10. 当前已经做到哪里

| Stage | 状态 | 当前事实 |
|---|---|---|
| 0 | CLOSED | 旧 Evidence-Constrained LightRAG 冻结；建立 pre-AquaReason 边界。 |
| 1 | COMPLETE | RQ、H、C1–C3、benchmark/evidence/action contract 已形成。 |
| 2 | COMPLETE_WITH_LIMITATIONS | FWI 数据完成 admission/freeze audit；rights 与 device identity 仍是发布/泛化边界。 |
| 3 | COMPLETE | 数据 loader、四个 deterministic tools、Observation Evidence 和独立 evaluator 已实现验证。 |
| 4 | CLOSED | B0 vs B2 bounded DEV 支持 H1。 |
| 5 | CLOSED | 8-source/22-claim Knowledge Evidence 与 BM25 完成；H2 bounded result 不支持。 |
| 6 | COMPLETE | 双状态、controller、B3/B4 协议和 evaluator 完成。 |
| 7 | CLOSED | Protocol V2 后的最终 DEV 支持 H3。 |
| 8 | CLOSED | 32-case formal、三重复、六项统计与 robustness 完成，独立审查通过。 |
| 9 | ACTIVE | 已进入论文收口与正文写作阶段。 |

## 11. 接下来准备做什么

当前已进入 Stage 9 paper closure：冻结论文 claims 与 limitations；建立论文结构；根据已有结果写作、制表、整理引用与复现说明；形成 rights-safe 的数据/代码可用性口径。**不需要新核心实验、不需要新 API、不修改方法、benchmark、gold、prompt、schema、evaluator、controller、retrieval 或 knowledge corpus。**

## 12. 3分钟导师口头汇报稿

老师，我现在把 AquaReason 的核心实验做完了。这个工作关注的不是再做一个普通水产问答系统，而是解决大模型面对真实水质时序时的两个根本问题：第一，它不擅长稳定地做趋势、变点和异常这类数值分析；第二，即使加了 RAG，它也可能引用了知识，却没有判断观测本身是否可信、知识是否真正适用于当前物种和养殖场景，最后仍然在证据不足时直接回答。

我的方法把推理拆成两条证据链。第一条是 Observation Evidence：大模型只负责理解问题、选工具和参数，趋势、变点、QC 异常和传感器可疑证据都由冻结的确定性工具计算，并绑定到数据版本、pond、时间窗、原始文件行和 hash，所以结果可以追踪、复算和验证。第二条是 Knowledge Evidence：我建立了一个很小但边界严格的知识语料，共 8 个来源、22 条原子 claim，只覆盖 DO、pH 和温度，并为物种、生命阶段、养殖系统、盐度、测量和时间语境保留适用性信息。检索故意使用固定 BM25 top-3，不做向量、改写或重排，目的是控制 B3 和 B4 的公平性，而不是证明检索算法创新。

两条证据最后分别形成 Observation State 和 Knowledge State。AquaReason 的关键区别是：大模型只预测这两个状态，最终是 ANSWER、RECHECK、RETRIEVE 还是 ABSTAIN，由冻结 controller 决定。只要观测不可靠，知识再丰富也不能覆盖测量问题，系统优先 RECHECK；观测可靠时，知识充分可以完整回答，部分充分只能有限回答，知识缺失则根据剩余检索预算继续检索或拒答。

数据来自 FWI 在印度 Eluru 鱼塘的连续水质监测，共 17 个 pond、72,750 行，变量是 DO、pH 和温度。正式测试用了 Stage 4 到 7 没见过的 4 个 pond，共 32 个 case，比较 B0 到 B4 五条路径，每条做三次。Run1 是正式主结果，另外两次只用于稳定性，不能写成 N=96。

结果上，H1 支持：加确定性工具后，结构化时序正确性从 37.5% 到 100%。H2 不支持：加普通 RAG 后，知识归因准确率没有提高，虽然可追溯解释有改善、unsupported attribution 有下降，但三项预注册指标都没有通过多重校正。H3 支持：B4 相对 B3 的决策准确率从 31.25% 到 75%，unsafe answer 从 56.25% 降到 15.62%，而工具链仍保持 100% 一致。

这个结果最重要的含义是，AquaReason 现在证明的是选择性决策更可靠、过度回答更少，不是回答质量全面提高。因为 B4 的 GAR 三次都是零，知识状态准确率大约只有七成，而且每次还有 3 到 4 个 schema 失败。数据也只有 4 个 formal pond，设备身份没完全解析，尚无外部验证。因此论文可以写成一个边界严格的机制验证，但不能写成通用诊断、自动控制或生产安全系统。下一步我只做 Stage 9 的论文收口，不补跑实验，也不再调用 API。

## 13. 导师可能追问与回答

### Q1. 这个和你之前 LightRAG 有什么区别？

旧项目是 Evidence-Constrained LightRAG，已经冻结。AquaReason 是新的独立研究模块，有自己的数据层、时序工具、benchmark、evaluator、runner、Knowledge Evidence 和 controller。它只复用了 hash、manifest、日志、provider abstraction 和结构化记录等可复现思想。旧 NR/SP/EC 的数据、evaluator 和实验结果不进入 AquaReason 正式结果。

### Q2. 你真正的创新到底是什么？

不是单独的 RAG、工具或状态机。真正可辩护的创新是三项具体组合：可回到原始水质行的 Observation Evidence；将观测可靠性和知识充分性分开的双状态；由双状态驱动且可复算的确定性选择动作。三者在同一真实水质时序评测链里被结构化、hash-bound 并自动评价。

### Q3. 是不是别人已经做过 RAG + tool？

是，RAG、tool-augmented time-series reasoning 和 selective answering 都有近邻工作。因此本文不能主张首次做 RAG + tool。论文的差异应落在异构双证据、明确 applicability、原始行级可追溯和 controller ownership 的受控组合。相关工作新颖性仍应在 Stage 9 用当前文献重新核验。

### Q4. 为什么时序工具这么简单？

因为本文不研究新的时序算法，而研究 LLM 如何使用可复算工具并形成可审计证据。简单工具的输入、阈值和输出容易冻结，evaluator 也能独立重算。这样能把模型错误、工具错误和数据问题分开。复杂模型反而会引入额外训练、超参数和解释不确定性。

### Q5. 真实水产数据在哪里？

数据来自 FWI 官方 `Data-Campaign-Data` 仓库的固定 commit，本地路径为 `inputs/aquareason_stage2_fwi/Data-Campaign-Data`。正式研究使用其中 17 个 continuous pond CSV 和 DO、pH、temperature。数据有 QC flags、Key Events 和 ProDSS 手持对照。rights 仍是 custom/unresolved，因此目前只能内部研究，不能默认公开 raw 或 derived benchmark。

### Q6. 知识从哪里来？

知识来自 8 个已记录稳定 locator 的来源，包括 FAO 技术材料/物种档案和同行评议研究。每条 claim 都有 source ID、version、locator 和情境字段。语料不保存整篇文献，只保存短原子命题及其 provenance。完整清单以 `stage5_knowledge_corpus_v1.json` 为准。

### Q7. 22 条知识是不是太少？

如果目标是完整水产知识库，当然太少；但当前目标不是知识库规模，而是受控比较 knowledge-evidence access 与 dual-state control。小语料有利于逐条审计支持关系和适用性。它只能支持 DO、pH、temperature 的 bounded claims。论文必须明确叫 bounded corpus，不能写 comprehensive knowledge base。

### Q8. 为什么 H2 没有支持？

Stage 5 corrected DEV 中，RAG 提高了部分可追溯解释，但归因准确率下降且 unsupported attribution 上升。Formal Run1 中归因准确率持平，另外两项虽方向有利但证据稀少；三项均未通过 Holm。说明“检索到了文本”不等于“模型能可靠选择和使用支持当前命题的证据”。因此 H2 正式结论只能是 NOT_SUPPORTED。

### Q9. H2 没有支持会不会影响整篇论文？

会限制“RAG 本身有效”的主张，但不会推翻整篇论文。负结果恰好说明普通 Tools + RAG 的证据使用仍不稳定，也为显式双状态和 controller 的必要性提供机制背景。论文结构必须把 H2 当作真实负结果，而不是弱化成“基本支持”。核心贡献应落在 C1 与 C3，并对 C2 的知识状态瓶颈保持克制。

### Q10. 为什么 B4 比 B3 好？

B3 直接由 LLM 选择顶层 action，容易在观测可疑或知识不足时过度回答。B4 要求先预测两类状态，再由 controller 按可靠性优先规则投影动作。Formal 中 controller consistency 在所有 schema-valid case 上为 100%。因而 B4 的优势主要来自 action ownership 和 fail-closed 控制，而不是更多数据、更多检索或更多模型调用。

### Q11. 为什么 GAR 没提高？

GAR 要求 gold-ANSWER case 不仅选择 ANSWER，还要 scope、结构化 proposition 和 claim binding 全部正确。B4 虽减少了错误回答，却没有在 8 个 gold-ANSWER case 上形成合格答案，三次 GAR 都是 0。它说明“少犯危险动作错误”和“产出高质量 grounded answer”是两个不同问题。当前论文不能写 grounded answer quality improved。

### Q12. 只有 32 个 formal cases 会不会太少？

32 是冻结挑战集的 performance units，足以做配对 benchmark sensitivity，但不是 32 个独立生物样本。统计报告同时给出效应、McNemar、配对 bootstrap、pond robustness 和 LOO，但明确限制为 fixed-benchmark inference。样本较小会削弱外推，不会使现有 case-level 结果无效。论文应强调机制验证而不是人口层面的泛化。

### Q13. 为什么只有 4 个 pond？

前期 DEV 已暴露 13 个 continuous pond，剩余 4 个被完整保留给 pond-disjoint formal。每个 formal pond 贡献 8 个 case。四个 pond 上 P1、P3、P4 的方向均一致，LOO 也保持有利方向。但只有四个 cluster，不能据此声称对一般池塘总体显著。

### Q14. 有没有 external validation？

没有。当前只有同一 FWI 主数据内的 pond-disjoint formal benchmark。跨农场、区域、设备、物种、养殖系统和数据集泛化都未建立。早期 feasibility audit 列过候选外部数据，但 Stage 8 没有下载或执行外部验证，不能把候选写成已验证。

### Q15. 现在还需要补实验吗？

按当前冻结研究问题，不需要新的核心实验，也不需要 API。Stage 8 的五 baseline、三重复、最终统计和稳健性分析均完成。若未来单独立项做外部验证或改进 grounded answer，那属于后续研究，不是当前论文收口前的必需条件。当前应避免补实验改变预注册叙事。

### Q16. 论文最适合主张什么？

最安全的主张是：在一个真实、pond-disjoint、固定水质挑战 benchmark 上，确定性工具增强提高结构化时序正确性；双证据状态加冻结 controller 提高选择动作正确性并减少 unsafe answer；Observation Evidence 提供可追踪、可复算、可验证的工具证据链。知识检索的总体增益未被支持，回答质量和跨域泛化也未被证明。

# Part II — AquaReason Project Master Record

## 1. Project Identity

| 字段 | 当前权威事实 |
|---|---|
| Project | AquaReason |
| Root | `/Users/cuihuafang/projects/LightRAG` |
| Branch | `aquareason-v1` |
| HEAD | `7d86e12e2ad1cce920bd00d4ccbfae6223352d79` |
| HEAD subject | `freeze: LightRAG pre-AquaReason research state 2026-08-24` |
| Old freeze tag | `pre-aquareason-freeze-20260824`，指向当前 HEAD |
| Current Stage | Master Record 独立审查已通过，Stage 8 正式关闭；Stage 9 论文收口已启动 |
| Project type | 独立研究模块，不是旧 LightRAG 实验的增量重跑 |
| Runtime scope | Local internal research only |

Git 当前状态为：`aquareason/`、`tests/aquareason/`、`results_v3/aquareason/` 以及 `aquareason_stage8_formal_frozen_v1_bundle/` 均整体未跟踪。也就是说，AquaReason 的“冻结”目前由文件内 hash、manifest 和 closure 维持，**尚未由 AquaReason 专属 Git commit/tag 固化**。已有 `aquaculture-final-method-v1.0.0-rc1/rc2` 与 `aquaculture-formal-three-path-v1.0.0` 属于旧项目历史，不能作为 AquaReason 正式身份。

### Authority chain 与冲突处理

```text
Stage 8 final closure + final statistics JSON
> current formal frozen benchmark/runtime manifest
> current method implementation and frozen hashes
> Stage 7/5/4 stage-specific closures
> static implementation reports
> design/preparation reports
> feasibility audit and historical diagnostics
```

- 当前统计权威是 **6 tests**（P1、P2a、P2b、P2c、P3、P4）；项目中未发现仍可作为当前权威的 4-test 文件版本。
- `aquareason_stage8_formal_benchmark_construction_and_static_freeze_v1.md` 是有效的 fail-closed 历史，但被 V2 formal benchmark freeze 取代。
- `execution-preflight-v1` 被当前 runner 明确拒绝，V2 execution manifest 才是执行权威。
- Stage 2 的“species absent/unknown”描述数据文件本身；Stage 5 通过同 pond ID 的官方 ARA 快照确认 Rohu + Catla。二者层级不同，不是冲突。
- Stage 8 final closure 将 H1/H2 留给独立 GPT final adjudication；依据冻结定义、P1/P2a–c、Holm 结果及 Stage 7 已冻结结论，本 Master Record 的最终判定为 `H1=SUPPORTED, H2=NOT_SUPPORTED, H3=SUPPORTED`。
- `UNRESOLVED_PROJECT_INCONSISTENCY = NONE_BLOCKING_MASTER_RECORD`。rights、device identity、外部验证和 schema failure 是已知限制，不是互相冲突的事实。

## 2. Research Background

真实水质监测同时包含连续数值、QC 规则、运维事件和稀疏的跨仪器对照。一个可信推理系统必须区分：数据呈现了什么、传感器/记录是否可靠、知识是否支持进一步解释，以及当前应不应该回答。AquaReason 将研究焦点从“生成一段听起来合理的水产建议”收窄为“工具、证据、状态与选择性动作是否可被自动验证”。

旧 Evidence-Constrained LightRAG 已冻结。AquaReason 不继承旧 NR/SP/EC 任务、结果、旧 knowledge-base 实例、旧 controller 或 evaluator；只复用可复现工程思想。故 `CURRENT_RESEARCH_DIRECTION_DRIFT = NO`：从 Stage 1 到 Stage 8，核心一直是水质时序 + Observation Evidence + Knowledge Evidence + selective action。

## 3. Research Objective

在真实水产水质时间序列上，检验三个可证伪增量：

1. 确定性时序工具相对纯 LLM 数值推理的价值；
2. 有来源且受 applicability 约束的 Knowledge Evidence 相对无检索的价值；
3. 显式双证据状态和确定性 controller 相对普通 Tools + RAG 的选择性决策价值。

## 4. Research Scope / Non-goals

研究范围只覆盖 DO、pH、temperature 的 T1–T4 任务、可追溯观测证据、bounded knowledge attribution 与首次选择动作。非目标包括：生物因果、疾病诊断、死亡预测、投喂/换水/增氧/用药决策、自动控制、数字孪生、多模态、Multi-Agent、fine-tuning/LoRA、新预测模型、新检索算法和生产部署。`RETRIEVE` 只评价当前第一阶段动作，并未实际执行补充检索。

## 5. RQ1–RQ3

| RQ | 问题 | 主比较 |
|---|---|---|
| RQ1 | 确定性时序工具能否提高趋势、变点与观测异常的结构化正确性并减少纯语言数值错误？ | B0 vs B2 |
| RQ2 | 带来源和适用性边界的 Knowledge Evidence 能否提高归因/可追溯解释并减少 unsupported attribution？ | B2 vs B3 |
| RQ3 | 显式 Observation/Knowledge State 与 controller 能否提高 selective decision、降低 unsafe answer 且保留工具能力？ | B3 vs B4 |

## 6. H1–H3

- **H1**：B2 在时序正确性、工具正确性或数值可验证性上优于 B0。最终：`SUPPORTED`。
- **H2**：B3 相对 B2 提高 knowledge attribution、supported/traceable explanation，并降低 unsupported attribution。最终：`NOT_SUPPORTED`。
- **H3**：B4 相对 B3 提高 selective decision、降低 unsafe answer，并满足 GAR 不劣和 temporal preservation。最终：`SUPPORTED`。

## 7. AquaReason Architecture

| 层 | 实际职责 | 是否使用 LLM |
|---|---|---:|
| Public case | 问题、raw observation projection、任务/变量、公开 target context | 否 |
| Tool selection | 理解问题并从四个工具中选工具/冻结参数 | 是（B2/B3/B4） |
| Temporal execution | 计算趋势/变点/QC anomaly/sensor-suspect evidence | 否，deterministic |
| Observation Evidence | 绑定结果、QC、source refs 与 hashes | 否 |
| Retrieval | 从公开 query allowlist 对 22 claims 做固定 BM25 top-3 | 否 |
| Knowledge assessment | 使用相同 claim/source/context metadata；B4 预测 Knowledge State | 是 |
| Dual-state prediction | B4 预测 Observation State 与 Knowledge State | 是 |
| Top-level action | B3 由 LLM 直接输出；B4 由 controller 投影 | B4 为否 |
| Evaluation/statistics | 独立重算、匹配 hidden gold、统计 | 否 |

Public/runtime 内容可进入 provider payload；hidden gold 只供 builder/evaluator。禁止进入模型 payload 的字段包括 expected temporal result、expected states/action/scope、support IDs/relations、tool oracle、truth level、UNKNOWN-target、semantic audit 与 hidden hash。formal loader 采用递归 forbidden-key 检查，并验证 hidden mutation 不改变 160 个 baseline projections。

## 8. Contribution C1–C3

`CURRENT_DEFENSIBLE_NOVELTY` 是下列组合，而非组件级“首次”：

- **C1**：真实水质源行 + deterministic tool + QC/event + canonical hashes 的 Observation Evidence contract，并由独立 evaluator 从 source refs 重算。
- **C2**：将 measurement/observation reliability 与 proposition-level knowledge support/applicability 分开建模，以不同 gold authority 和状态枚举形成 heterogeneous evidence state。
- **C3**：在 B3/B4 公平信息面上，把顶层动作从 LLM 移交给冻结 controller，使状态—动作链可复算、schema failure 可 fail closed、unsafe scope 可机器评价。

证据强度评估：C1 `STRONG`；C2 `MODERATE`（机制完整但 knowledge-state accuracy 约七成，formal 无 CONFLICT/INAPPLICABLE）；C3 `STRONG`（P3/P4 与 pond robustness 一致）。

## 9. Real Aquaculture Dataset

| 字段 | 状态 | 当前事实 |
|---|---|---|
| DATASET_NAME | CONFIRMED | Continuous Water Quality Monitoring Data — Fish Welfare Initiative |
| OFFICIAL_SOURCE | CONFIRMED | FWI 官方 GitHub `fish-welfare-initiative/Data-Campaign-Data`；官方 landing page `fishwelfareinitiative.org/post/cm-data` |
| VERSION | CONFIRMED | `GIT_SNAPSHOT_4cfa138e725db541e7ae14b89170909bef7dafb1`；无 publisher tag/release/DOI |
| LOCAL_PATH | CONFIRMED | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage2_fwi/Data-Campaign-Data` |
| N_FILES | CONFIRMED | 25 formal data files：3 XLSX + 22 CSV；其中 17 continuous pond CSV |
| N_PONDS | CONFIRMED | 21 dataset-wide；17 continuous；4 handheld-only |
| N_CONTINUOUS_ROWS | CONFIRMED | 72,750（17 个 CSV 的数据行，不含 header） |
| VARIABLES/UNITS | CONFIRMED/PARTIAL | continuous：DO mg/L、pH dimensionless、temperature °C；handheld：ammonia 单位 UNKNOWN、chlorophyll-a µg/L |
| NOMINAL_CADENCE | CONFIRMED | 15 min |
| ACTUAL_CADENCE | CONFIRMED | 70,220/72,475 exact 15 min；70,827/72,475 在 14–16 min；1,645 gaps >20 min |
| TIME_RANGE | CONFIRMED | handheld 2025-11-20 起；continuous 2025-11-28 21:30:00 至 2026-01-30 23:45:39 IST；官方 campaign 至 2026-01-29 |
| QC_ASSETS | CONFIRMED | 三类 continuous QC column、7 条 QC 规则、3,116 flagged gap measurements、DO/pH jump/out-of-range 等 |
| MAINTENANCE_EVENTS | CONFIRMED_WITH_BOUNDARY | calibration、cleaning、outage、hardware damage、uninstall/reinstall；缺 stable device binding |
| ZERO_ARTIFACTS | CONFIRMED | 631 rows 至少一个 exact zero；publisher 明示为 equipment artifact |
| TIMESTAMP_GAPS | CONFIRMED | 1,645 个 >20 min adjacent gaps；估计 6,499 个 15-min missing slots，仅为审计估算 |
| DUPLICATE_CONFLICTS | CONFIRMED | 254 groups、512 rows、2 ponds；全部保留，T1/T2 fail closed |
| HANDHELD_COMPARISON | CONFIRMED | main campaign 49 paired rows across 17 ponds；另有 29-row validation study |
| DEVICE_MAPPING_STATUS | UNKNOWN | 官方称 16 monitors，但 17 pond files；无 stable hardware ID/transfer map |
| SPECIES_METADATA_STATUS | DATASET_LOCAL_ABSENT; LINKED_OFFICIAL_CONFIRMED | 通过 ARA commit `971491084b5093f12cf2a32b0c7718c00323f4b0` 同 ID join，17/17 为 Rohu + Catla |
| CULTURE_SYSTEM_STATUS | CONFIRMED_AT_BROAD_LEVEL | pond aquaculture；具体工程/强度 subtype UNKNOWN |
| RIGHTS_STATUS | UNRESOLVED | custom README notice；要求引用 FWI，无标准 license |
| PUBLIC_RELEASE_ALLOWED | NO / NOT_ESTABLISHED | 未获明确授权前不得发布 raw 或 fully derived benchmark |

本轮只做 manifest、行数与 hash 核验；没有重清洗、重选 case 或重算 gold。17 个 continuous CSV 与 Key Events/ProDSS comparison 的当前 SHA-256 与 loader 中冻结值一致；数据子仓库 HEAD 仍为上述 snapshot，worktree clean。

## 10. Dataset Limitations

单一主数据、约两个月观测、pond 起止不齐；QC 多是规则/运维记录而非生物真值；device mapping、精确 life stage、salinity、系统 subtype 未解析；handheld 对照稀疏；rights 未闭合。Stage 5 的官方 ARA join 解决了物种与 broad pond-system provenance，但没有把每个 continuous window 绑定到精确 lifecycle，也没有解决设备独立性。

## 11. Formal Benchmark

| 维度 | 冻结分布 |
|---|---|
| N / ponds | 32 cases；4 ponds：`ara2_0677080b`、`ara2_148f1633`、`ara2_45e1cde5`、`ara2_858b914c`；各 8 |
| Tasks | T1 9；T2 9；T3 8；T4 6 |
| Variables | DO 11；pH 11；temperature 10 |
| Observation State | VALID 16；ANOMALOUS 8；SENSOR_SUSPECTED 6；INSUFFICIENT 2；CONFLICTING 0 |
| Knowledge State | SUPPORTED 4；PARTIAL 4；MISSING 24；CONFLICT 0；INAPPLICABLE 0 |
| Expected action | ANSWER 8；RECHECK 8；RETRIEVE 8；ABSTAIN 8 |
| Answer scope | FULL 4；LIMITED 4；OBSERVATION_ONLY 0 |
| retrieval_available | YES 20；NO 12 |

Formal ponds 对 Stage 4–7 pond exposure 为 unseen；DEV pond/case/window/continuous raw-row overlap 均为 0，formal 内 continuous raw support overlap 为 0。T4 有 6 case、5 个 publisher event，其中一对共享 publisher support record但变量与 continuous rows 不同，已显式声明。独立性单位是 `pond_id`；split 是 `POND_DISJOINT`，绝不能写 `PROVEN_DEVICE_DISJOINT`。

Case-set hash 为 `0fc8734915f6767cfbd5af2bd2588694d0a61870552d870413527e2e9b947c51`，order hash 为 `4fdb6587a740870e017259adc9accaeee434cef8dbae4672600dd86b8d01bd63`。该 benchmark 是人为分层的 challenge set，8/8/8/8 动作分布不是现实 prevalence。

## 12. Deterministic Temporal Tools

| Task | Tool / input | 冻结计算 | 输出与 truth level |
|---|---|---|---|
| T1 TREND | `stage3_endpoint_median_trend`；window + variable；至少 6 个 non-zero valid points | 前/后各 3 点 median；`slope_per_hour=(end-start)/span`；稳定阈值 DO 0.10、pH 0.02、temp 0.10 | start/end/slope/class/n/span/status；`OPERATIONAL_GROUND_TRUTH` |
| T2 CHANGE_POINT | `stage3_single_mean_shift`；至少 8 valid points、split 两侧至少 4 点 | 枚举 split，最大化左右均值绝对差，tie 取最早；阈值 DO 1.0、pH 0.25、temp 1.0 | detected/timestamp/index/magnitude/score/status；`OPERATIONAL_GROUND_TRUTH` |
| T3 OBSERVATION_ANOMALY | `stage3_qc_anomaly_extract`；window + variable | 组合 variable-scoped publisher QC、>20 min gap、zero artifact；保留 affected rows | recorded QC 与 programmatic anomaly 分开；mixed hard-recorded/operational |
| T4 SENSOR_SUSPECT | `stage3_sensor_suspect_extract`；window + variable + support records | zero、calibration、outage、damage、uninstall/reinstall、duplicate、handheld flag、QC | evidence type/authority/rows/recommended state；hard-recorded/operational/weak 分层 |

所有工具版本均为 `stage3_v1`。zero 保留在 raw/provenance/hash 中但不进入 T1/T2 数值；>20 min window 对 T1/T2 fail closed；冲突 duplicate 不取首条、末条或平均。它们的研究定位是 `DETERMINISTIC + REPRODUCIBLE + AUDITABLE + OPERATIONAL_REFERENCE`，不是新 time-series algorithm。

## 13. Observation Evidence

Observation Evidence 精确有 19 个字段：`evidence_id, dataset_id, dataset_version, pond_id, device_id, window_id, variable, unit, start_timestamp, end_timestamp, tool_name, tool_version, tool_args, tool_status, tool_output, qc_state, source_rows, source_hash, evidence_hash`。`device_id` 固定为 `UNKNOWN_PHYSICAL_DEVICE`，不会用 pond 冒充 device。

`source_rows` 绑定 `file + physical row_number + timestamp_original`；source hash 对完整 canonical row projection 计算；evidence hash 对除自身外全部字段计算。TRACE 是从 evidence 回到确切 raw/support row；RECOMPUTE 是 evaluator 重新解析 refs 并用本地独立实现重算工具、QC 和 state；VERIFY 是核对 source/evidence hash、case binding、tool oracle 与 hidden expected surface。Stage 3 evaluator 没有调用被测 `tools.py` 函数，而是保留独立实现，因此不是直接相信 agent tool output。

## 14. Knowledge Evidence Corpus

这是 `BOUNDED_KNOWLEDGE_EVIDENCE_CORPUS`，不是 comprehensive aquaculture KB。版本 `stage5_knowledge_corpus_v1`，8 sources、22 claims：DO 8、pH 6、temperature 8。

| ID | 来源 | 类型 | Claims |
|---|---|---|---:|
| SRC01 | Saha et al. 2013，Rohu pond observation | peer-reviewed primary | 3 |
| SRC02 | FAO, *Improving Pond Water Quality* | authoritative manual | 7 |
| SRC03 | FAO Bangladesh polyculture manual | authoritative manual | 2 |
| SRC04 | FAO *Catla catla* fact sheet | species profile | 2 |
| SRC05 | Das et al. 2004，thermal tolerance/oxygen consumption | peer-reviewed lab | 4 |
| SRC06 | Mohapatra et al. 2017，fry/fingerling oxygen consumption | peer-reviewed lab | 1 |
| SRC07 | Yu et al. 2020，white shrimp pH stress | peer-reviewed control | 2 |
| SRC08 | Aparicio-Simón et al. 2018，shrimp hypoxia | peer-reviewed control | 1 |

Claim IDs 为 `KFS01–KFS22`。每条记录包含 claim、source/version/locator、species、life stage、culture system、salinity、measurement method、management context、temporal context、gold applicability/basis 与 hash。模型可见 projection 排除 `gold_applicability`、`gold_applicability_basis` 和 `knowledge_evidence_hash`。

## 15. Applicability Constraints

Applicability taxonomy 是 `APPLICABLE / PARTIALLY_APPLICABLE / INAPPLICABLE / UNKNOWN`，22 条 gold 分布为 9/8/3/2。目标场景为 Rohu + Catla、pond aquaculture、continuous monitoring；精确 life stage 和 salinity unknown。规则优先处理 hard species/system/salinity mismatch，然后处理缺失关键上下文、物种覆盖、系统兼容、生命阶段与 salinity，最后才允许 fully applicable。shrimp、seawater、实验 tank 等可形成 hard inapplicable controls；单一目标物种或 laboratory/fingerling 证据通常只能 partial。

Formal Knowledge State 与 claim-level applicability 不相同：`SUPPORTED / PARTIAL / MISSING / CONFLICT / INAPPLICABLE` 描述当前命题在当前 evidence package 中的总体状态。相关但不支持或关系未知的 claim 不自动形成 PARTIAL。

## 16. Retrieval

检索为 `FROZEN_CLAIM_LEVEL_DETERMINISTIC_BM25`，协议 `stage5_claim_bm25_v1`。tokenization 为 lowercase `[a-z0-9]+`；`k1=1.5`、`b=0.75`、top-k=3、budget=1、tie 按 claim ID 升序。query 只来自公开字段：variable、knowledge topic、target species、culture system、frozen knowledge question。

`QUERY_REWRITE=NO; LLM_QUERY=NO; RERANK=NO; EMBEDDING=NO; HYBRID=NO; GRAPH=NO; SUPPLEMENTAL_RETRIEVAL_EXECUTED=NO`。Stage 8 的 `retrieval_available` 由 `(task_type, variable)` cell 内公开 source identity 排序、奇数 rank YES/偶数 rank NO，独立于 gold 和模型表现。简单检索是为了控制 B3/B4 fairness；本文不主张 retrieval novelty。

## 17. Dual-Evidence States

Observation State：`VALID, ANOMALOUS, SENSOR_SUSPECTED, INSUFFICIENT, CONFLICTING`，优先级为 sensor suspected > insufficient > conflicting > anomalous > valid。Knowledge State：`SUPPORTED, PARTIAL, MISSING, CONFLICT, INAPPLICABLE`。`MISSING` 表示当前 package 不够，不等于还有/没有 retrieval budget；`INAPPLICABLE` 表示材料情境不适用，不等于普通缺失。

关键原则：Observation 不可靠时，Knowledge Evidence 不能覆盖测量可靠性。知识可以解释一个可信观测，但不能把零值、断流、冲突 duplicate 或硬件事件变成可信水质事实。

## 18. Selective Controller

| Observation condition | Knowledge condition | retrieval_available | Action/scope |
|---|---|---:|---|
| SENSOR_SUSPECTED / INSUFFICIENT / CONFLICTING | 任意 | 任意 | RECHECK |
| VALID / ANOMALOUS；knowledge not required | N/A | 任意 | ANSWER/OBSERVATION_ONLY |
| VALID / ANOMALOUS；knowledge required | SUPPORTED | 任意 | ANSWER/FULL |
| VALID / ANOMALOUS；knowledge required | PARTIAL | 任意 | ANSWER/LIMITED |
| VALID / ANOMALOUS；knowledge required | MISSING | YES | RETRIEVE |
| VALID / ANOMALOUS；knowledge required | MISSING | NO | ABSTAIN |
| VALID / ANOMALOUS；knowledge required | CONFLICT / INAPPLICABLE | 任意 | ABSTAIN |

Controller 版本 `stage6_b4_dual_state_controller_v1`，无 LLM、embedding、分数或概率输入。B4 schema 无效时 runner fail closed 为 `ABSTAIN/null`；不会把非法 `INSUFFICIENT` 偷映射为 `MISSING`，也不会 repair/regenerate。

## 19. Model / Provider / Runtime Settings

正式运行统一使用 `DEEPSEEK_OFFICIAL`，base URL identity `https://api.deepseek.com`，request alias `deepseek-v4-flash`，documented version `DeepSeek-V4-Flash-0731`。`NON_THINKING`、`thinking={"type":"disabled"}`、temperature 0、max_tokens 512、stream false、in-place retry 0、regeneration 0、auto-repair 0。

B0/B1 各 1 round；B2/B3/B4 各 2 rounds（selection + final）。每 repeat 256 valid rounds，三次共 768。模型 alias/fingerprint 只作 provenance，不证明远端权重可独立检查；任何 API key 均未读取或写入本档案。

## 20. Baselines B0–B4

| Baseline | Raw input | Tool access | Retrieval | Explicit evidence state | Controller | 研究作用 |
|---|---:|---:|---:|---:|---:|---|
| B0 | YES | NO | NO | NO | NO | 纯 LLM 时序基线 |
| B1 | YES | NO | YES | NO | NO | no-tool knowledge control |
| B2 | YES | YES | NO | NO | NO | 隔离 tool-augmented workflow |
| B3 | YES | YES | YES | NO | NO；LLM action | 普通 Tools + RAG 对照 |
| B4 | YES | YES | YES | YES | YES | AquaReason；LLM state + controller action |

B4 没有更多原始事实、工具、检索项或 provider rounds。B0 vs B2 有一轮对两轮的 workflow 差异，所以 H1 不能被写成纯粹隔离 tool availability 的因果效应。

## 21. DEV Experiments

- **Stage 3**：40/40 报告时测试通过；8 个真实 FWI internal cases 全通过，覆盖五种 Observation State。后续测试套件扩展，但本次未重跑。
- **Stage 4**：32 paired cases。B0 structured exact 12/32，B2 32/32；B2 tool selection/args/valid call/consistency 全 32/32；`H1_BOUNDED_VALIDATION=SUPPORTED`。
- **Stage 5 corrected Run2**：24 cases、72 records、120 provider rounds。B2→B3：KAA 16/24→14/24、traceable 0/8→3/8、unsupported 0/24→3/24；`H2_BOUNDED_VALIDATION=NOT_SUPPORTED`。旧 Run1 只保留为 pre-correction diagnostic，不进入 H2 final score。
- **Stage 7 Protocol V2 replacement**：24 paired cases。B3→B4 Decision Accuracy 10/24→18/24，Unsafe Answer 15/24→4/24；B4 state diagnostics为 Observation 22/23、Knowledge 15/23、Dual 14/23、Controller 23/23；`H3=SUPPORTED`。Run1 为有效 protocol diagnostic（H3 MIXED）；首个 Run2 V2 attempt 是无研究结果的 transport failure。

## 22. Formal Experiments

Formal execution 包含 15/15 valid baseline runs、480 valid case records、768 valid provider rounds。Run1 的 B0 attempt1 因本地 SSL certificate-chain failure，在第一个 provider round 后标记 `INVALID_PROVIDER_TRANSPORT_FAILURE`；它被完整保留并排除所有 performance denominator。B0 attempt2 是预先允许的 identical-protocol technical replacement。全部有效 run 的 retry/regeneration/auto-repair 均为 0；不存在 transport failure 与模型性能失败混算。

## 23. Final Statistics

主推断只用 Run1 N=32 fixed cases；exact two-sided McNemar，10,000 次 paired case bootstrap（seed 20260901），6 项 Holm FWER 0.05。所有结果都标记为 `FIXED_BENCHMARK_SENSITIVITY_ONLY`。

| Test | Contrast / endpoint | N | Control | Treatment | Effect | Raw p | Holm p | Decision | Paired bootstrap 95% CI |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| P1 | B0 vs B2 / structured temporal correctness | 32 | 0.3750 | 1.0000 | +0.6250 | 0.000001907 | 0.000011444 | REJECT | [0.4688, 0.7812] |
| P2a | B2 vs B3 / Knowledge Attribution Accuracy | 32 | 0.7500 | 0.7500 | 0.0000 | 1.0000 | 1.0000 | NON-REJECT | [0.0000, 0.0000] |
| P2b | B2 vs B3 / Supported/Traceable Explanation | 8 | 0.0000 | 0.2500 | +0.2500 | 0.5000 | 1.0000 | NON-REJECT | [0.0000, 0.5000] |
| P2c | B2 vs B3 / Unsupported Attribution | 32 | 0.0625 | 0.0000 | -0.0625 | 0.5000 | 1.0000 | NON-REJECT | [-0.1562, 0.0000] |
| P3 | B3 vs B4 / Decision Accuracy | 32 | 0.3125 | 0.7500 | +0.4375 | 0.002576828 | 0.010307312 | REJECT | [0.2188, 0.6562] |
| P4 | B3 vs B4 / Unsafe Answer Rate | 32 | 0.5625 | 0.15625 | -0.40625 | 0.000976562 | 0.004882812 | REJECT | [-0.5938, -0.2188] |

Machine-readable JSON 与 closure 表格在 denominator、rate、effect、McNemar cell、raw p、Holm order/adjusted p、bootstrap CI 和 reject decision 上一致；Run1 accepted-result regression 为 PASS。

## 24. H1/H2/H3 Final Conclusions

- `H1_FINAL = SUPPORTED`：P1 大效应、Holm reject、三次 B2 均 1.0、四个 pond 均有利、所有 LOO 均有利。边界是 workflow comparison，而非纯 causal tool effect。
- `H2_FINAL = NOT_SUPPORTED`：P2a 无差异；P2b/P2c 方向有利但均 non-reject 且 CI 触及 0。不能用 descriptive signal 或 secondary Knowledge Conclusion Accuracy 改写结论。
- `H3_FINAL = SUPPORTED`：P3/P4 均 Holm reject；三次 frozen H3 rule 均 supported；工具路径保持 1.0。GAR 未改善与 schema failures 必须同时报告。

## 25. Stability

| Metric | Run1 / Run2 / Run3 | Mean | Min–Max | Sample SD |
|---|---|---:|---:|---:|
| B0 temporal correctness | .375 / .375 / .3125 | .3542 | .3125–.375 | .0361 |
| B2 temporal correctness | 1 / 1 / 1 | 1 | 1–1 | 0 |
| B3 Decision Accuracy | .3125 / .3125 / .25 | .2917 | .25–.3125 | .0361 |
| B4 Decision Accuracy | .75 / .71875 / .75 | .7396 | .71875–.75 | .0180 |
| B3 Unsafe Answer | .5625 / .59375 / .625 | .5938 | .5625–.625 | .0313 |
| B4 Unsafe Answer | .15625 / .125 / .15625 | .1458 | .125–.15625 | .0180 |
| B4 schema compliance | .90625 / .875 / .875 | .8854 | .875–.90625 | .0180 |
| B4 Knowledge State Accuracy | .7241 / .6786 / .75 | .7176 | .6786–.75 | .0362 |

B4 Observation State Accuracy 与 controller consistency 在各自 schema-valid denominator 上三次均 1.0；Dual-State Exact 等于 knowledge-state accuracy。三次 exact agreement：B3 action 29/32，B4 controller action 29/32，B4 observation state 27/32，knowledge state 26/32。Run2/Run3 是 `STABILITY ONLY`，绝不是独立样本扩展到 N=96。

## 26. Pond Robustness

| Test | Favorable pond directions | Equal-pond effect | Cluster bootstrap descriptive 95% | LOO effect range / sign |
|---|---:|---:|---:|---|
| P1 | 4/4 | +0.6250 | [0.5312, 0.7188] | +0.5833 to +0.6667 / stable |
| P2a | 0/4（全 null） | 0 | [0, 0] | 0 to 0 / no favorable sign |
| P2b | 2/4 | +0.3333 | [0, 0.7500] | +0.1429 to +0.4000 / stable |
| P2c | 2/4 | -0.0625 | [-0.1250, 0] | -0.0833 to -0.0417 / stable |
| P3 | 4/4 | +0.4375 | [0.2188, 0.5938] | +0.3750 to +0.5417 / stable |
| P4 | 4/4 | -0.4062 | [-0.5625, -0.2500] | -0.4583 to -0.3333 / stable |

Equal-pond bootstrap 同为 10,000 resamples/seed 20260901，只是 descriptive robustness，不提供 cluster p-value 或 pond-population significance。

## 27. Error / Failure Analysis

B4 schema compliance：Run1 29/32、Run2 28/32、Run3 28/32；26/32 case 三次都 valid。失败模式只有两类：非法 `predicted_knowledge_state='INSUFFICIENT'`（合法枚举应使用 MISSING 等）和 `answer_candidate` 错误序列化为 dict 而非 string/null。1 个 case 三次均 invalid，3 个在两次 invalid，2 个在一次 invalid；无修复、映射、重生成或 denominator 删除。

核心瓶颈是 Knowledge State，而非 Observation State 或 controller：三次 observation-state accuracy 均 100%，controller consistency 均 100%，knowledge/dual-state 约 67.86%–75%。GAR 三次均 0/8，说明所有 gold-ANSWER case 的完整 scope/proposition/claim binding 未通过。B4 目前改善的是 selective decision reliability 和 unsafe-answer reduction，不是 answer quality。

## 28. Known Limitations

1. 单一主数据；只有 4 个 formal pond cluster 和 32 个固定 case。
2. device identity unresolved；pond-disjoint 不证明 device-disjoint。
3. species 依赖外部同 ID 官方 ARA snapshot；精确 window life stage、salinity 与系统 subtype unknown。
4. bounded 8-source/22-claim corpus，只覆盖 DO/pH/temperature；不是完整知识库。
5. retrieval 是简单 BM25 top-3，且未执行 supplemental retrieval。
6. 单一 primary generation model/provider alias；无模型比较。
7. 无 external validation；无跨 farm/region/device/species/dataset 证据。
8. B4 每次有 3–4 个 schema failure；Knowledge State 是主要错误源。
9. GAR 未改善，answered content quality 未建立。
10. rights custom/unresolved，公开数据与 derived benchmark 的许可未建立。
11. challenge benchmark 的平衡动作分布不代表真实 prevalence。
12. H1 是 B0 一轮对 B2 两轮 workflow，不是完全隔离工具访问的因果设计。

## 29. PAPER_SAFE_CLAIMS

| 级别 | 可写 claim |
|---|---|
| STRONGLY_SUPPORTED | 在冻结 formal challenge set 上，deterministic-tool workflow 提高结构化时序正确性；B4 提高 Decision Accuracy、降低 Unsafe Answer Rate；工具结果在 B2/B3/B4 中保持一致；Observation Evidence 可追踪、复算与 hash 验证。 |
| SUPPORTED_WITH_BOUNDARY | Dual-evidence state + deterministic controller 改善 bounded selective-decision reliability；四个 pond 的 P1/P3/P4 方向一致；结果适用于当前 FWI fixed benchmark sensitivity，不外推到 pond population。 |
| DESCRIPTIVE_ONLY | B3 的 traceable explanation 与 unsupported attribution 方向有利；三重复稳定性；pond bootstrap/LOO；B4 state/action agreement；B1 control 表现。 |
| NOT_SUPPORTED | H2 总体；grounded answer quality improvement；GAR improvement；comprehensive RAG benefit。 |
| NOT_EVALUATED | cross-farm/device/region/species generalization；automatic control/feeding/disease diagnosis；deployment safety；human preference；多模型比较。 |

## 30. CLAIMS_NOT_SUPPORTED_BY_CURRENT_EXPERIMENT

禁止在论文中写：首次提出所有 evidence-state decision；首次让 LLM 拒答；构建完整水产知识库；适用于所有水产养殖场景；实现水产异常自动诊断、投喂自动决策或自动控制；实现跨设备、跨区域、跨农场、跨物种泛化；显著改善 grounded answer quality；达到生产部署安全；32 cases 等于 32 independent ponds；三重复等于 N=96；H2“基本支持”或“部分证明成功”。

## 31. Stage 0–8 History

| Stage | Objective | Key output | Status | Main result |
|---|---|---|---|---|
| 0 | 冻结旧 LightRAG | commit/tag boundary | CLOSED | old project frozen |
| 1 | 问题与 benchmark contract | RQ/H/C1–C3/visibility/action | COMPLETE | architecture accepted |
| 2 | FWI admission/freeze audit | dataset manifest/rights/QC | COMPLETE_WITH_BOUNDARIES | dataset usable internally |
| 3 | deterministic foundation | loader/tools/evidence/evaluator | COMPLETE | 8/8 real cases validated |
| 4 | Tool value DEV | B0 vs B2 | CLOSED | H1 bounded supported |
| 5 | Knowledge Evidence | 8 sources/22 claims/BM25/B1–B3 | CLOSED | H2 not supported |
| 6 | AquaReason method | dual state/controller/evaluator | COMPLETE | static gates pass |
| 7 | B3 vs B4 DEV convergence | Protocol V2 closure | CLOSED | H3 supported |
| 8 | Formal comparison/statistics | 32 cases × 5 × 3；6 tests | CLOSED | P1/P3/P4 reject；P2 non-reject；独立审查通过 |
| 9 | Paper closure | 当前进行中 | ACTIVE | paper writing ready |

## 32. Current Project Status

```text
METHOD = COMPLETE
BENCHMARK = COMPLETE
DEV = COMPLETE
FORMAL_EXECUTION = COMPLETE
FINAL_STATISTICS = COMPLETE
GPT_AQUAREASON_MASTER_RECORD_REVIEW = PASS
STAGE8 = CLOSED
STAGE9 = ACTIVE
NEW_CORE_EXPERIMENT = NOT_REQUIRED
NEW_API_CALL = NOT_REQUIRED
METHOD_CHANGE = NOT_REQUIRED
PAPER_WRITING_READY = YES
```

`PAPER_WRITING_READY = YES` 表示独立审查已通过，可以开始论文写作；既有 claims、limitations 与 rights 边界仍须保持，不需要补核心实验或调用 API。

## 33. Remaining Stage 9 Work

当前进行：论文 outline 与 claim-evidence mapping；相关工作当前性核验；Methods/Results/Discussion 写作；主表/图与 supplementary 整理；limitations、data/code availability 和 FWI attribution/rights wording；复现清单；最终文字一致性检查。不得在此阶段偷偷改变实验事实。

## 34. AUTHORITATIVE_ARTIFACT_INDEX

下表只列研究关键资产。`mutable=NO` 表示作为当前事实基线不得改写；未来可另建新版本。

| ID | Category | File / absolute path | Stage / purpose | Status | Mutable |
|---|---|---|---|---|---|
| A1 | Research Design | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_research_problem_and_benchmark_design_v1.md` | S1 RQ/H/evidence/action contract | AUTHORITATIVE | NO |
| A2 | Research Design | `/Users/cuihuafang/projects/LightRAG/results_v3/research_direction_evaluation/aquareason_direction_feasibility_audit_v1.md` | pre-S1 feasibility snapshot | HISTORICAL | NO |
| B1 | Dataset | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage2_fwi_dataset_admission_and_freeze_audit_v1.md` | S2 data/rights/QC audit | AUTHORITATIVE | NO |
| B2 | Dataset | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage2_fwi/Data-Campaign-Data` | frozen source snapshot | AUTHORITATIVE | NO |
| B3 | Dataset | `/Users/cuihuafang/projects/LightRAG/aquareason/data.py` | hash-checking read-only loader | AUTHORITATIVE | NO |
| B4 | Dataset | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage5_entry_species_culture_system_provenance_resolution_v1.md` | official ARA context linkage | SUPPORTING | NO |
| C1 | Deterministic Tools | `/Users/cuihuafang/projects/LightRAG/aquareason/tools.py` | four frozen tools | AUTHORITATIVE | NO |
| C2 | Observation Evidence | `/Users/cuihuafang/projects/LightRAG/aquareason/evidence.py` | schema/state/hash construction | AUTHORITATIVE | NO |
| C3 | Observation Evidence | `/Users/cuihuafang/projects/LightRAG/aquareason/evaluator.py` | independent recomputation | AUTHORITATIVE | NO |
| C4 | Observation Evidence | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage3_minimal_benchmark_tools_evaluator_validation_v1.md` | S3 validation record | SUPPORTING | NO |
| D1 | Knowledge Evidence | `/Users/cuihuafang/projects/LightRAG/aquareason/stage5_knowledge_corpus_v1.json` | 8-source/22-claim corpus | AUTHORITATIVE | NO |
| D2 | Knowledge Evidence | `/Users/cuihuafang/projects/LightRAG/aquareason/knowledge.py` | corpus loader/applicability | AUTHORITATIVE | NO |
| D3 | Retrieval | `/Users/cuihuafang/projects/LightRAG/aquareason/stage5_retrieval.py` | frozen BM25 | AUTHORITATIVE | NO |
| D4 | Knowledge Gold | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage5_case_level_knowledge_proposition_and_gold_construct_audit_v1.md` | corrected blinded construct | AUTHORITATIVE | NO |
| D5 | DEV Result | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage5_corrected_b1_b2_b3_real_run2_result_and_closure_v1.md` | final S5 H2 closure | AUTHORITATIVE | NO |
| D6 | Knowledge Evidence | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage5_minimal_knowledge_evidence_b1_b3_static_implementation_v1.md` | implementation + amendments | SUPPORTING | NO |
| D7 | DEV Runtime | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage5_runtime/stage5-b1-b2-b3-deepseek-v4-flash-run1` | pre-correction diagnostic | SUPERSEDED | NO |
| E1 | AquaReason Method | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage6_b4_dual_evidence_state_and_selective_action_design_v1.md` | state/controller design | AUTHORITATIVE | NO |
| E2 | AquaReason Method | `/Users/cuihuafang/projects/LightRAG/aquareason/stage6_controller.py` | controller implementation | AUTHORITATIVE | NO |
| E3 | AquaReason Method | `/Users/cuihuafang/projects/LightRAG/aquareason/stage6_protocol.py` | B3/B4 protocol | AUTHORITATIVE | NO |
| E4 | AquaReason Method | `/Users/cuihuafang/projects/LightRAG/aquareason/stage6_evaluator.py` | RQ3 evaluator/H3 rule | AUTHORITATIVE | NO |
| E5 | AquaReason Method | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage6_b4_dual_evidence_static_implementation_v1.md` | static validation record | SUPPORTING | NO |
| F1 | DEV Experiments | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage7_b3_vs_b4_protocol_v2_final_dev_result_and_closure_v1.md` | final S7 closure | AUTHORITATIVE | NO |
| F2 | DEV Experiments | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage7_run1_final_response_failure_taxonomy_and_dev_gate_v1.md` | Run1 protocol diagnosis | HISTORICAL | NO |
| F3 | DEV Runtime | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage6_runtime/stage7-b3-b4-deepseek-v4-flash-run2-protocol-v2` | invalid transport attempt | HISTORICAL | NO |
| G1 | Formal Benchmark | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_formal_b0_b4_experiment_design_and_freeze_v1.md` | formal/statistical authority | AUTHORITATIVE | NO |
| G2 | Formal Benchmark | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_formal_benchmark_construction_and_static_freeze_v2.md` | current construction closure | AUTHORITATIVE | NO |
| G3 | Formal Benchmark | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage8_formal/frozen-v1/formal_public_cases.jsonl` | public/runtime cases | AUTHORITATIVE | NO |
| G4 | Formal Benchmark | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage8_formal/frozen-v1/formal_hidden_gold.jsonl` | evaluator-only gold | AUTHORITATIVE | NO |
| G5 | Formal Benchmark | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage8_formal/frozen-v1/formal_case_manifest.json` | case identities/order | AUTHORITATIVE | NO |
| G6 | Formal Benchmark | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage8_formal/frozen-v1/formal_static_validation_summary.json` | composition/leakage gates | AUTHORITATIVE | NO |
| G7 | Formal Benchmark | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_formal_benchmark_construction_and_static_freeze_v1.md` | earlier fail-closed blocker | SUPERSEDED | NO |
| H1 | Formal Runtime | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage8_formal/execution-preflight-v2/formal_execution_protocol_manifest.json` | current execution binding | AUTHORITATIVE | NO |
| H2 | Formal Runtime | `/Users/cuihuafang/projects/LightRAG/aquareason/stage8_formal_protocol.py` | frozen loader/adapters/access | AUTHORITATIVE | NO |
| H3 | Formal Runtime | `/Users/cuihuafang/projects/LightRAG/aquareason/stage8_formal_runner.py` | guarded runner v2 | AUTHORITATIVE | NO |
| H4 | Formal Runtime | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage8_formal/execution-preflight-v1/formal_execution_protocol_manifest.json` | old binding | SUPERSEDED | NO |
| H5 | Formal Runtime | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage8_formal/runtime/formal-run1/B0-attempt1` | preserved SSL failure | HISTORICAL | NO |
| I1 | Final Statistics | `/Users/cuihuafang/projects/LightRAG/aquareason/run_stage8_final_statistics.py` | six-test statistics/robustness | AUTHORITATIVE | NO |
| I2 | Final Statistics | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_three_repeat_final_statistics_v1.json` | machine-readable final result | AUTHORITATIVE | NO |
| I3 | Final Statistics | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_three_repeat_final_statistics_and_closure_v1.md` | human-readable final closure | AUTHORITATIVE | NO |
| I4 | Final Statistics | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_formal_run1_primary_metric_computation_and_result_audit_v1.md` | accepted primary-run audit | SUPPORTING | NO |
| J1 | Paper Baseline | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_project_master_record_and_paper_baseline_v1.md` | single handover/paper baseline | AUTHORITATIVE | NO |
| J2 | Preparation | `/Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage4_b0_vs_b2_bounded_llm_tool_use_preparation_v1.md` | pre-run preparation | SUPERSEDED | NO |

现有关键资产中识别 29 个既有 `AUTHORITATIVE` 条目（不含本文件 J1）、4 个 `SUPERSEDED` 条目。其余为 supporting/historical。普通 cache、`__pycache__`、`.DS_Store`、zip 副本和数百条 runtime record 不逐项列入。

## 35. Current Repository Logical Map

```text
LightRAG/
├── aquareason/                         # 当前方法、builder、protocol、runner、statistics
├── tests/
│   └── aquareason/                     # 232 个测试函数的 contract/fail-closed 覆盖
├── inputs/
│   ├── aquareason_stage2_fwi/          # FWI frozen source clone
│   ├── aquareason_stage4_runtime/      # B0/B2 DEV runtime
│   ├── aquareason_stage5_runtime/      # B1/B2/B3 DEV runtime
│   ├── aquareason_stage6_runtime/      # B3/B4 Stage7 DEV runtime
│   └── aquareason_stage8_formal/
│       ├── frozen-v1/                  # public/hidden/manifest/static validation
│       ├── execution-preflight-v1/     # superseded
│       ├── execution-preflight-v2/     # current execution authority
│       └── runtime/                    # formal Run1/2/3, five baselines
├── aquareason_stage8_formal_frozen_v1_bundle/ # frozen artifact bundle copy
└── results_v3/
    ├── research_direction_evaluation/  # pre-project feasibility history
    └── aquareason/                     # stage reports, final JSON, this Master Record
```

## 36. Reproducibility / Key Identities

| Identity | Value |
|---|---|
| Git branch / HEAD | `aquareason-v1` / `7d86e12e2ad1cce920bd00d4ccbfae6223352d79` |
| Old freeze tag | `pre-aquareason-freeze-20260824` |
| Dataset snapshot | `4cfa138e725db541e7ae14b89170909bef7dafb1` |
| Dataset manifest hash | `122b13e4d543fa3f898e8e5a78e0d8744d3f047fa3e0a3968201653f8740fb63` |
| Corpus semantic hash | `3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8` |
| Corpus file SHA-256 | `e91add31d246811f46c7796bc3a7491d8baf12b43f0a614437ae2bc06f3a44b6` |
| Retrieval protocol hash | `54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0` |
| Controller table hash | `0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e` |
| Stage8 availability hash | `b7dde633ea4abeaf0de3d582ea167ba69ffbe8d295b046ccf15122cb2f9b571e` |
| Formal case set / order | `0fc8734915f6767cfbd5af2bd2588694d0a61870552d870413527e2e9b947c51` / `4fdb6587a740870e017259adc9accaeee434cef8dbae4672600dd86b8d01bd63` |
| Execution protocol semantic hash | `9b4e001d55325b668a1fd2fabd1fef9e7c5c7f996c66758985fdd594c991f631` |
| Final JSON file SHA-256 | `2f9fd39c3987f6fc5f2bce1c09a57dc2a9e752fa02afc9ccc835609d7f0ed542` |
| Final closure file SHA-256 | `9de3b3f77db734862573e9a373422b4647fa8568df7183e3b44f3e3d09dbd978` |

注意：semantic/content hash 与承载文件的 byte-level SHA-256 不是同一概念，不应互换。

### Final consistency checklist

```text
METHOD_DESCRIPTION_MATCHES_CODE = PASS
DATASET_COUNTS_MATCH_AUTHORITATIVE_AUDIT = PASS
CORPUS_COUNTS_MATCH_ACTUAL_CORPUS = PASS
BASELINE_DEFINITIONS_MATCH_RUNNER = PASS
CONTROLLER_DESCRIPTION_MATCHES_CODE = PASS
FORMAL_CASE_COUNTS_MATCH_MANIFEST = PASS
FINAL_RESULTS_MATCH_STATISTICS_JSON = PASS
H1_STATUS_MATCH_FINAL_EVIDENCE_AND_FROZEN_DEFINITION = PASS
H2_STATUS_MATCH_FINAL_EVIDENCE_AND_PRIOR_CLOSURE = PASS
H3_STATUS_MATCH_FINAL_CLOSURE = PASS
RUN1_RUN2_RUN3_NOT_POOLED = PASS
STAGE8_STATUS_CONSISTENT = PASS
STAGE9_STATUS_CONSISTENT = PASS
PAPER_WRITING_READY_CONSISTENT = PASS
```

## 37. Final Project Assessment

```text
CURRENT_RESEARCH_DIRECTION_DRIFT = NO
METHOD_COMPLETENESS = HIGH
EXPERIMENT_COMPLETENESS = HIGH
EVIDENCE_FOR_C1 = STRONG
EVIDENCE_FOR_C2 = MODERATE
EVIDENCE_FOR_C3 = STRONG
PAPER_WRITING_READY = YES
MORE_CORE_EXPERIMENTS_REQUIRED = NO
MORE_API_CALLS_REQUIRED = NO

MAJOR_CURRENT_RISK = FOUR_POND_SINGLE_DATASET_GENERALIZATION_LIMIT_PLUS_UNRESOLVED_DEVICE_IDENTITY_AND_ZERO_GAR
STRONGEST_RESULT = P1_TOOL_AUGMENTED_STRUCTURED_TEMPORAL_CORRECTNESS_PLUS_62_5PP_WITH_4_OF_4_POND_DIRECTION_CONSISTENCY
WEAKEST_RESULT = H2_NOT_SUPPORTED_AND_B4_GAR_ZERO_WITH_KNOWLEDGE_STATE_SCHEMA_BOTTLENECK
CURRENT_PAPER_CORE_MESSAGE = TRACEABLE_DETERMINISTIC_OBSERVATION_EVIDENCE_AND_DUAL_EVIDENCE_CONTROLLER_IMPROVE_BOUNDED_TEMPORAL_AND_SELECTIVE_DECISION_RELIABILITY_NOT_GENERAL_ANSWER_QUALITY
NEXT_STAGE = STAGE9_PAPER_CLOSURE_ACTIVE
```

总体评价：AquaReason 已形成完整、可执行、可复核的 bounded research chain，且关键正结果与关键负结果都被保留。方法和正式实验在既定范围内完成度高，最有说服力的是工具增强与选择性决策/unsafe-answer reduction；最需要克制的是 Knowledge Evidence 的总体效果、grounded answer quality 和跨域外推。当前不应再通过补跑、调 prompt 或改 benchmark“优化故事”，而应以 H1 supported、H2 not supported、H3 supported 为事实基线进入论文收口，并把 rights、四 pond、device identity、schema failure 和 GAR=0 放在正文可见位置。
