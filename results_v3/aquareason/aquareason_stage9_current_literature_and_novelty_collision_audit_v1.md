# AquaReason Stage 9-B Current Literature and Novelty Collision Audit V1

> TASK = `AQUAREASON_STAGE9B_CURRENT_LITERATURE_AND_NOVELTY_COLLISION_AUDIT_V1`
>
> AUDIT_STATUS = `CURRENT_LITERATURE_AUDIT_AS_OF_2026_09_04`
>
> PROJECT_ROOT = `/Users/cuihuafang/projects/LightRAG`
>
> STAGE8_FROZEN_COMMIT = `9bfa3a237cab8d6e66b3ad47cd356998b2d52fdd`
>
> STAGE8_TAG = `aquareason-stage8-complete-20260903`
>
> STAGE8 = `CLOSED`; STAGE9A = `CLOSED`; STAGE9B = `ACTIVE`

## 1. Audit Scope and Date

本审计的唯一任务，是在 2026-09-04 已重新核验的关键近邻文献边界下，冻结 AquaReason 的相关工作位置、新颖性碰撞、C1/C2/C3 可辩护性、撤销主张、研究空白、贡献措辞、工作题目与 Stage9B Gate。

本审计不新增或重解释实验，不修改 H1/H2/H3，不替代 Stage9-A 的 claim–evidence map，也不构成第二份 Master Record。

本审计采用以下项目事实：C1 的项目内证据强度为 `STRONG`，C2 为 `MODERATE`，C3 为 `STRONG`；H1 与 H3 为 `SUPPORTED`，H2 为 `NOT_SUPPORTED`；B3/B4 的 Grounded-Answer Retention（GAR）均为 0/8。

项目内 `STRONG` 表示在冻结实验与边界内具有强证据支持，不自动等于组件级或通用方法新颖性强。

`AUDIT_ARGUMENT = AquaReason is defensible as a bounded application-AI method combination, not as a first aquaculture RAG system, first tool-augmented time-series reasoner, first evidence-state framework, or first deterministic state-to-action policy.`

## 2. Literature Search / Verification Boundary

本文件使用用户提供、已由 GPT 于 2026-09-04 完成当前性核验的 RW01–RW11 作为核心 nearest-neighbor set，不在本任务中发起扩张式网络检索。

`NEAREST_NEIGHBOR_SET_SIZE = 11`

文献事实仅使用本任务中已冻结的题名、年份、发表载体、DOI/arXiv 标识及核心机制描述。矩阵中 `N/E` 表示该属性未在当前核验事实集中建立，不能据此解释为论文明确没有该属性。

本地事实优先级为：Stage9-A claim–evidence map 与当前 Master Record > Stage8 closure 中的已冻结结果 > 早期 feasibility audit。早期 feasibility audit 的 `NOVELTY_COLLISION_RISK = MEDIUM` 是 2026-08-24 历史快照，不能覆盖本次包含 EPRAG、OODA-Tool、WQ-RAG、AquaGPT 与 Evidence Sufficiency Benchmark 的更新判断。

本审计不把题名相似视为直接支持；碰撞判断依据已核验的任务、机制、状态、动作与应用范围。

## 3. Nearest-Neighbor Literature Matrix

| ID | Work | Year | Domain | Temporal data | Tools | RAG | Evidence state | Applicability | Deterministic action policy | Abstention/selective action | Raw-source traceability | AquaReason overlap | Critical difference | Collision level |
|---|---|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| RW01 | Asai et al., *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection*, ICLR | 2024 | General RAG | NO | Retrieval/generation/critique workflow | YES | Reflection tokens; not AquaReason dual axes | N/E | NO frozen state table established | Adaptive continuation/critique | N/E | Adaptive retrieval, evidence-aware generation, retrieval/generation/critique | AquaReason binds real sensor observations to deterministic recomputation and separates measurement reliability from knowledge support/applicability before a frozen four-action policy | MEDIUM |
| RW02 | Yan et al., *Corrective Retrieval Augmented Generation*, arXiv:2401.15884 | 2024 | General RAG | NO | Retrieval evaluator and corrective retrieval | YES | Retrieval-quality assessment | N/E | Different corrective actions; frozen policy status N/E | Corrective retrieval action | N/E | Retrieval/evidence quality drives downstream action | AquaReason uses two heterogeneous evidence axes, prioritizes measurement reliability, and evaluates `ANSWER/RECHECK/RETRIEVE/ABSTAIN` on real sensor cases | MEDIUM_HIGH |
| RW03 | Wu et al., *TimeART: Towards Agentic Time Series Reasoning via Tool-Augmentation*, arXiv:2601.13653 | 2026 | General time-series reasoning | YES | External analytical time-series tools | NO core RAG claim | Agentic/tool state; AquaReason evidence taxonomy not established | N/E | N/E | Agentic tool choice | N/E | LLM reasoning plus analytical time-series tools | AquaReason contributes source-row/QC provenance, independent recomputation, heterogeneous dual evidence, and selective action rather than tool-augmented time-series reasoning itself | MEDIUM_HIGH |
| RW04 | *TimerBed: Testbed for LLMs Reasoning Time Series*, NAACL | 2025 | Time-series benchmark | YES | Benchmark-dependent; N/E in frozen facts | NO | NO core evidence-state claim | N/E | NO | NO core selective policy claim | N/E | Motivates deterministic/complex/probabilistic time-series capability boundaries | Motivation only; AquaReason evaluates an auditable evidence-and-action mechanism on real aquaculture sensor records | LOW_MEDIUM |
| RW05 | *When LLM Meets Time Series: Can LLMs Perform Multi-Step Time Series Reasoning and Inference* (TSAIA), arXiv:2509.01822 | 2025 | Multi-step time-series reasoning | YES | N/E | NO core RAG claim | NO core dual-evidence claim | N/E | NO | NO core selective policy claim | N/E | Establishes complex time-series reasoning as an existing research direction and documents limitations across 33 task formulations | AquaReason does not claim to originate LLM time-series reasoning; it studies auditable real-sensor evidence separation and action control | LOW_MEDIUM |
| RW06 | Zhang & Wu, *Do LLMs Know When Evidence is Insufficient? An Evidence Sufficiency Benchmark for Answer-Abstention Calibration in Retrieval-Augmented Generation*, CMC 89(1), DOI 10.32604/cmc.2026.086343 | 2026 | General RAG evidence sufficiency | NO | Retrieval/evaluation setting | YES | Full Support/Partial Support/Irrelevant/Absent/Conflicting | Support relevance; domain applicability axis not AquaReason-specific | NO frozen state-to-action table established | Answer/abstention calibration | N/E | Evidence sufficiency, missing/conflicting evidence, over-answering, abstention | AquaReason separates sensor/QC reliability from proposition support/applicability and includes recheck/retrieve actions plus raw-row recomputation | MEDIUM_HIGH |
| RW07 | Kinalioglu, *EPRAG: An epistemic policy framework for action selection in multi-source enterprise retrieval-augmented generation*, Knowledge-Based Systems, DOI 10.1016/j.knosys.2026.116929 | 2026 | Enterprise multi-source RAG | NO | Retrieval/policy framework | YES | Six-state epistemic taxonomy | Multi-source epistemic relevance; AquaReason sensor-context applicability differs | YES | YES | N/E | Explicit diagnosis/response separation and deterministic state-to-action policy | AquaReason's defensible scope is real water-quality sensor provenance, measurement-reliability priority, applicability-aware knowledge, heterogeneous two-axis state, and fair B3/B4 evaluation | HIGH |
| RW08 | Guo et al., *From State to Action: OODA-Tool for Reliable Multi-Turn Tool Use*, arXiv:2608.24368 | 2026 | General multi-turn tool use | Task state, not sensor series | YES | N/E | Controller-checked intermediate task states | N/E | Controller-mediated action realization | Selective/reliable tool action | N/E | State preservation separated from action realization; intermediate state to controller to action | AquaReason state semantics are Observation reliability plus Knowledge support/applicability, with measurement-priority rules and water-quality evidence provenance | MEDIUM_HIGH |
| RW09 | *AI-enabled root-cause diagnosis of water quality anomalies in continuous monitoring networks using a retrieval-augmented generation (RAG) approach*, Journal of Environmental Management 416, 130753, DOI 10.1016/j.jenvman.2026.130753 | 2026 | Water-quality monitoring | YES | Anomaly detector | YES | Anomaly/root-cause workflow; dual evidence not established | Regulatory/domain explanation; explicit claim-level applicability N/E | N/E | Explanation after detection | N/E | Continuous water-quality anomalies plus RAG explanation | AquaReason centers deterministic auditable tools, source-row/QC Observation Evidence, applicability-aware Knowledge Evidence, heterogeneous states, and a frozen selective-action policy | MEDIUM_HIGH |
| RW10 | *AI-driven aquaculture management system with AquaGPT for smart aquaculture*, Aquacultural Engineering 113, 102692, DOI 10.1016/j.aquaeng.2026.102692 | 2026 | Aquaculture management | N/E | N/E | YES | N/E | Context-based guidance; formal applicability state N/E | N/E | Guidance/decision support | Traceable/context-based guidance, but raw-row contract N/E | Aquaculture RAG, Mistral-7B, traceable/context-based disease and management guidance | AquaReason is bounded anomaly-analysis decision support with real sensor provenance, no disease/management automation claim, and no intervention recommendation | MEDIUM |
| RW11 | Danvirutai et al., *An integrating RAG-LLM and deep Q-network framework for intelligent fish control systems*, Scientific Reports 15, 21377, DOI 10.1038/s41598-025-05892-3 | 2025 | Aquaculture control | Sensor/IoT streams | DQN plus actuator chain | YES | Control/safety state; AquaReason taxonomy not established | N/E | DQN/control policy | Automated control action | N/E | Aquaculture sensors to RAG/LLM to actions | AquaReason explicitly excludes autonomous control, intervention parameters, and deployment; it evaluates auditable first-action selection over evidence reliability | MEDIUM_HIGH |

`HIGH_COLLISION_WORKS = RW07_EPRAG`

EPRAG is the strongest direct collision for generic C3 because it already separates evidence diagnosis from response selection and uses a deterministic action-selection policy. OODA-Tool strengthens the same generic collision from the tool-agent side, while RW06 supplies the answer/abstention evidence-state collision.

WQ-RAG, AquaGPT, and Danvirutai et al. jointly close off application-first claims about water-quality RAG, aquaculture RAG, and aquaculture sensor-to-action systems.

## 4. Time-Series Tool-Augmentation Landscape

TimeART directly establishes LLM reasoning with external analytical time-series tools and agentic tool use. TimerBed and TSAIA establish that deterministic, complex, probabilistic, and multi-step time-series reasoning by LLMs is already an active evaluation domain.

`WHAT_EXISTING_WORK_ALREADY_DOES = tool-augmented LLM time-series reasoning and systematic evaluation of LLM time-series limitations.`

`WHAT_AQUAREASON_DOES_NOT_CLAIM = a new time-series algorithm, the first use of tools for LLM time-series reasoning, or the discovery that LLMs have time-series reasoning limitations.`

`SPECIFIC_REMAINING_DIFFERENCE = formal source-row-bound Observation Evidence for real aquaculture sensor windows, including QC/events, hashes, tool/version/arguments/output, and independent recomputation, connected to two-axis evidence states and selective action.`

TimerBed and TSAIA belong primarily in motivation and field positioning. They must not be used as evidence that AquaReason originated the time-series reasoning problem.

## 5. RAG / Evidence Sufficiency Landscape

Self-RAG already combines adaptive retrieval, generation, and critique through self-reflection. CRAG evaluates retrieval quality and triggers corrective retrieval actions. RW06 explicitly evaluates Full Support, Partial Support, Irrelevant, Absent, and Conflicting evidence conditions for answer/abstention calibration.

`WHAT_EXISTING_WORK_ALREADY_DOES = adaptive/corrective RAG, evidence-quality assessment, evidence sufficiency taxonomies, conflict/missing conditions, and answer-abstention calibration.`

`WHAT_AQUAREASON_DOES_NOT_CLAIM = adaptive retrieval, evidence-aware generation, evidence sufficiency state, conflicting/missing evidence state, or evidence-driven abstention as component novelty.`

`SPECIFIC_REMAINING_DIFFERENCE = Knowledge Evidence is proposition-level and applicability-aware, but it is not allowed to substitute for sensor/QC/data reliability; that second question is represented by a separate Observation State backed by recomputable source rows.`

The formal H2 result remains `NOT_SUPPORTED`. The literature audit cannot convert ordinary RAG access into an experimentally supported AquaReason contribution.

## 6. State-to-Action / Abstention Landscape

EPRAG already provides an epistemic state taxonomy, separates evidence diagnosis from response selection, and uses a deterministic policy to select actions. OODA-Tool already separates intermediate-state preservation from action realization through a controller-oriented loop. RW06 covers evidence-conditioned answer/abstention calibration.

`WHAT_EXISTING_WORK_ALREADY_DOES = evidence/task state diagnosis, deterministic or controller-mediated action selection, selective answering, and abstention.`

`WHAT_AQUAREASON_DOES_NOT_CLAIM = the first evidence-state-driven action, the first deterministic state-to-action policy, the first separation of state diagnosis and response generation, or the first LLM abstention mechanism.`

`SPECIFIC_REMAINING_DIFFERENCE = a fixed policy over heterogeneous Observation reliability and Knowledge support/applicability states, with measurement reliability priority and four bounded actions, evaluated under an information-matched B3/B4 comparison.`

Generic state-to-action novelty is therefore collided at `HIGH`; the AquaReason-specific combination remains separately auditable.

## 7. Water-Quality / Aquaculture Application Landscape

WQ-RAG combines continuous water-quality anomaly detection with RAG-based root-cause/regulatory explanation. AquaGPT establishes aquaculture RAG decision support and traceable/context-based guidance. Danvirutai et al. connect aquaculture IoT sensors, RAG-LLM, DQN, and actuator-oriented automation.

`WHAT_EXISTING_WORK_ALREADY_DOES = water-quality anomaly plus RAG explanation, aquaculture RAG guidance, and aquaculture sensor-to-LLM/RAG-to-action or control workflows.`

`WHAT_AQUAREASON_DOES_NOT_CLAIM = the first water-quality RAG system, the first water-quality anomaly RAG system, the first aquaculture RAG system, or the first aquaculture LLM/RAG decision-support system.`

`SPECIFIC_REMAINING_DIFFERENCE = AquaReason is a non-control, non-intervention method study that binds real pond sensor rows and QC/maintenance evidence to deterministic recomputation, separately tests knowledge applicability, and evaluates selective first actions.`

Application relevance does not authorize claims of diagnosis accuracy, autonomous management, deployment readiness, or production safety.

## 8. C1 Novelty Audit — Traceable Observation Evidence Protocol

`C1_GENERIC_COMPONENT_NOVELTY = NOT_CLAIMED`

C1 does not claim novelty for provenance in general, tool calling, deterministic time-series algorithms, hashes in isolation, or auditable logging in isolation.

C1's defensible object is a formal Observation Evidence contract that binds:

- real aquaculture water-quality source rows;
- dataset, pond, window, variable, unit, and time identity;
- deterministic temporal tool name, version, arguments, status, and output;
- QC, maintenance, gap, zero-artifact, anomaly, and sensor-suspect evidence;
- physical row references and original timestamps;
- source hash and evidence hash;
- independent evaluator recomputation rather than trust in the tested tool output.

The nearest set establishes tool-augmented time-series reasoning and several traceability/evidence mechanisms, but does not establish this exact real-sensor Observation Evidence contract in the current verified facts.

`C1_NOVELTY_COLLISION = LOW_MEDIUM`

`C1_DEFENSIBILITY = STRONG`

This is `SPECIFIC_COMBINATION_DEFENSIBILITY`, not a global firstness proof. The paper should describe C1 as a protocol contribution and report its reproducibility/audit properties, not as a new time-series algorithm.

## 9. C2 Novelty Audit — Heterogeneous Dual-Evidence State

`GENERIC_EVIDENCE_STATE_NOVELTY = NOT_CLAIMABLE`

Evidence sufficiency, partial/missing/conflicting evidence, epistemic states, and answer-abstention calibration have clear near neighbors in RW06 and RW07. C2 must therefore remain more conservative than C1 and AquaReason-specific C3.

Observation State is frozen as:

`VALID / ANOMALOUS / SENSOR_SUSPECTED / INSUFFICIENT / CONFLICTING`

It answers: `Is the measurement/observation reliable, and what kind of observation condition is present?`

Knowledge State is frozen as:

`SUPPORTED / PARTIAL / MISSING / CONFLICT / INAPPLICABLE`

It answers: `Does the available knowledge support the proposition, and is that support applicable to the current context?`

Observation reliability and Knowledge sufficiency are not the same axis. Knowledge Evidence can help interpret a credible observation, but cannot repair or override zero artifacts, gaps, duplicate conflicts, QC flags, calibration events, outage evidence, or unresolved sensor reliability.

The literature collision is substantial because evidence-state taxonomies and epistemic policies are established; the remaining distinction is the explicit separation of measurement reliability from proposition support/applicability in a real sensor-evidence chain.

`C2_NOVELTY_COLLISION = MEDIUM_HIGH`

`C2_DEFENSIBILITY = MODERATE`

C2 must not be upgraded to strong generic novelty. Its project evidence is also bounded by Knowledge State accuracy of approximately 0.68–0.75, schema failures, and the absence of formal `CONFLICT`/`INAPPLICABLE` cases in the current 32-case benchmark.

## 10. C3 Novelty Audit — Auditable Evidence-State-Driven Selective Decision

### 10.1 Generic C3

`GENERIC_C3 = state -> deterministic policy/controller -> action or abstention`

EPRAG, OODA-Tool, and RW06 collectively collide with this general structure.

`C3_GENERIC_NOVELTY_COLLISION = HIGH`

No component-firstness claim is defensible for state-to-action mapping, deterministic response selection, diagnosis/action separation, controller mediation, selective answering, or abstention.

### 10.2 AquaReason-Specific C3

The defensible AquaReason-specific bundle is:

- real aquaculture water-quality time series;
- traceable deterministic Observation Evidence;
- source-row, QC, event, tool, version, argument, output, and hash binding;
- measurement/QC reliability state;
- applicability-aware Knowledge Evidence and Knowledge State;
- heterogeneous two-axis state rather than one epistemic score;
- explicit priority of measurement reliability;
- frozen deterministic mapping to `ANSWER/RECHECK/RETRIEVE/ABSTAIN`;
- same model, same cases, same tools, same retrieval, same action vocabulary, and same two-round budget for B3 versus B4;
- formal Decision Accuracy and Unsafe Answer Rate evaluation.

The formal benchmark supports B4 over B3 for Decision Accuracy and the frozen Unsafe Answer Rate endpoint while preserving the temporal-tool path. It does not support improved grounded-answer quality, because GAR is 0/8 for both B3 and B4.

`C3_SPECIFIC_COMBINATION_DEFENSIBILITY = STRONG`

Here `STRONG` means strong experimental support and specific-combination defensibility under the current literature boundary. It does not mean strong generic novelty and does not establish causal contribution of every bundled component separately.

## 11. Overall Collision Matrix

| Claim surface | Closest collision | Collision / status | Final audit decision |
|---|---|---|---|
| Aquaculture LLM/RAG | AquaGPT; Danvirutai et al. | HIGH at application-firstness level | NOT_CLAIMABLE |
| Water-quality anomaly + RAG | WQ-RAG | HIGH at application-firstness level | NOT_CLAIMABLE |
| Tool-augmented LLM time-series reasoning | TimeART; TimerBed/TSAIA context | MEDIUM_HIGH | NOT_CLAIMABLE |
| Generic evidence state/sufficiency | RW06; EPRAG | HIGH | NOT_CLAIMABLE |
| Generic evidence-aware abstention | RW06; EPRAG | HIGH | NOT_CLAIMABLE |
| Generic state diagnosis to deterministic action | EPRAG; OODA-Tool | HIGH | NOT_CLAIMABLE |
| C1 formal Observation Evidence contract | TimeART plus generic traceability mechanisms | LOW_MEDIUM | STRONG specific-combination defensibility |
| C2 heterogeneous Observation/Knowledge axes | RW06; EPRAG | MEDIUM_HIGH | MODERATE defensibility only |
| C3 AquaReason-specific policy/evaluation bundle | EPRAG; OODA-Tool; RW06; WQ-RAG | MEDIUM_HIGH | STRONG specific-combination defensibility |
| Overall generic novelty surface | Combined RW01–RW11 | MEDIUM_HIGH | Narrow all generic claims |

`OVERALL_GENERIC_NOVELTY_COLLISION = MEDIUM_HIGH`
`AQUACULTURE_LLM_RAG_NOVELTY = NOT_CLAIMABLE`
`WATER_QUALITY_RAG_NOVELTY = NOT_CLAIMABLE`
`TOOL_AUGMENTED_TIME_SERIES_NOVELTY = NOT_CLAIMABLE`
`GENERIC_EVIDENCE_STATE_NOVELTY = NOT_CLAIMABLE`
`GENERIC_ABSTENTION_NOVELTY = NOT_CLAIMABLE`
`GENERIC_STATE_TO_ACTION_NOVELTY = NOT_CLAIMABLE`
`AQUAREASON_SPECIFIC_METHOD_COMBINATION = DEFENSIBLE`

## 12. NOVELTY_CLAIMS_WITHDRAWN_OR_FORBIDDEN

The following novelty claims are withdrawn or forbidden as affirmative paper claims:

- `first aquaculture RAG`;
- `first water-quality RAG`;
- `first water-quality anomaly RAG`;
- `first tool-augmented LLM time-series reasoning`;
- `first evidence state`;
- `first evidence sufficiency state`;
- `first evidence-aware abstention`;
- `first LLM abstention`;
- `first state-to-action controller`;
- `first separation of state diagnosis and action generation`;
- `first deterministic response-selection policy`;
- `first aquaculture sensor -> LLM/RAG -> action workflow`;
- `first evidence-aware generation or adaptive retrieval`;
- `first-ever`, `首次`, `首创`, `首次实现`, `填补空白`, and `unprecedented` unless future extraordinary evidence and a separately reviewed scope justify the exact wording.

The paper must also avoid substituting marketing synonyms such as “unique worldwide,” “no prior work,” or “the only framework” for the forbidden firstness claims.

`FIRSTNESS_CLAIMS_USED = NO`

## 13. Defensible Research Gap

### 13.1 Claims that must not appear

- “现有工作尚未将 LLM/RAG 用于水质异常分析。”
- “现有研究没有根据证据状态决定是否回答。”
- “现有 tool-LLM 方法没有时序工具。”
- “AquaReason 首次解决了水产传感器时序的证据状态决策问题。”

### 13.2 Frozen gap wording for the Introduction

现有研究已分别推进工具增强时序推理、RAG grounding、证据充分性与拒答校准、状态驱动动作选择、水质异常的 RAG 解释，以及水产养殖中的 RAG 决策支持与自动控制。对 AquaReason 当前研究范围而言，仍需解决的具体问题不是把这些组件首次放入水产场景，而是如何在真实水产养殖传感器时序中，将 measurement/observation reliability 与 domain-knowledge support/applicability 作为两类异构证据显式分离；同时保留 raw-source traceability、deterministic recomputation 与 QC/event provenance，并以冻结、可审计的策略控制 `ANSWER/RECHECK/RETRIEVE/ABSTAIN`，最后在相同模型、工具、检索和轮次信息面的 B3/B4 比较中自动评价选择性决策效果。

这里的“仍需解决”表示当前核验文献集合留下的具体方法与评价问题，不表示此前无人研究，也不构成优先权声明。

### 13.3 Frozen novelty wording

> 面向真实水产养殖水质时序异常分析，AquaReason 将可回溯并可独立复算的观测证据与具有场景适用性约束的领域知识证据显式分离，并通过异构双证据状态和冻结的确定性策略控制 ANSWER、RECHECK、RETRIEVE 与 ABSTAIN。
>
> 与一般的工具增强时序推理、证据充分性判断或状态驱动动作策略不同，本研究重点处理传感器观测可靠性与知识支持充分性不能被同一证据状态替代的问题，并在相同工具、检索和模型信息面的受控比较中评价其选择性决策效果。

`NOVELTY_WORDING = SUPPORTED_WITH_CURRENT_LITERATURE_BOUNDARY`

## 14. Related Work Positioning

Related Work 应按机制组织为四个主题群，而不是按作者或年份流水账排列。

### RW-A — LLM time-series reasoning and tool augmentation

`WHAT_EXISTING_WORK_ALREADY_DOES = TimerBed and TSAIA characterize LLM time-series reasoning limits; TimeART performs agentic time-series reasoning with external analytical tools.`

`WHAT_AQUAREASON_DOES_NOT_CLAIM = the first LLM time-series study, the first tool-augmented time-series reasoner, or a new temporal-analysis algorithm.`

`SPECIFIC_REMAINING_DIFFERENCE = AquaReason turns deterministic outputs over real pond windows into row-bound, QC/event-aware, independently recomputable Observation Evidence and carries that evidence into selective action.`

### RW-B — RAG, evidence sufficiency, and grounded generation

`WHAT_EXISTING_WORK_ALREADY_DOES = Self-RAG and CRAG adapt retrieval/generation using reflection or retrieval-quality evaluation; RW06 operationalizes multiple support, absence, irrelevance, and conflict conditions.`

`WHAT_AQUAREASON_DOES_NOT_CLAIM = adaptive/corrective RAG, evidence-aware generation, evidence sufficiency, conflict detection, or grounded generation as new components.`

`SPECIFIC_REMAINING_DIFFERENCE = proposition support and scenario applicability form the Knowledge axis, which remains explicitly separate from source-row-backed measurement reliability.`

### RW-C — Selective answering, abstention, and state-driven action

`WHAT_EXISTING_WORK_ALREADY_DOES = RW06 studies answer-abstention calibration; EPRAG separates epistemic diagnosis from deterministic response selection; OODA-Tool separates state preservation from action realization.`

`WHAT_AQUAREASON_DOES_NOT_CLAIM = the first abstention method, evidence-state controller, diagnosis/action separation, or deterministic action policy.`

`SPECIFIC_REMAINING_DIFFERENCE = AquaReason uses two domain-grounded state axes, gives measurement reliability priority, maps to four bounded actions, and tests the bundle under information-matched B3/B4 conditions.`

### RW-D — Water-quality and aquaculture LLM/RAG systems

`WHAT_EXISTING_WORK_ALREADY_DOES = WQ-RAG links continuous water-quality anomaly detection to RAG explanation; AquaGPT provides aquaculture RAG guidance; Danvirutai et al. connect sensors, RAG-LLM, DQN, and control.`

`WHAT_AQUAREASON_DOES_NOT_CLAIM = first water-quality/aquaculture RAG, autonomous diagnosis, actuator control, intervention recommendation, or deployment readiness.`

`SPECIFIC_REMAINING_DIFFERENCE = the paper evaluates a non-control evidence protocol and selective first-action mechanism centered on source-row provenance, QC reliability, knowledge applicability, and deterministic auditability.`

Each theme should end with its scope boundary and the exact AquaReason difference. The strongest collision, EPRAG, must remain visible rather than being hidden behind broad RAG citations.

## 15. Introduction Contribution Wording

The following three bullets are frozen drafts for the Introduction:

- **C1 — Traceable Observation Evidence Protocol.** We formalize a source-row-bound Observation Evidence contract for real aquaculture water-quality windows that records dataset/pond/window identity, deterministic tool version and arguments, tool output, QC and maintenance context, source/evidence hashes, and supports independent recomputation. This is a protocol contribution rather than a new time-series algorithm or generic provenance claim.

- **C2 — Heterogeneous Dual-Evidence State.** We explicitly represent measurement/observation reliability and proposition-level knowledge support/applicability as separate state axes, so retrieved knowledge cannot override sensor, QC, missingness, or conflict failures. This contribution is bounded to the proposed formulation and receives moderate, not universal, novelty support.

- **C3 — Auditable Selective Decision and Formal Evaluation.** We combine the two evidence axes with a frozen deterministic policy over `ANSWER/RECHECK/RETRIEVE/ABSTAIN` and evaluate the bundle against a Tools+RAG baseline under matched model, cases, tools, retrieval, action vocabulary, and round budget, using Decision Accuracy and the frozen Unsafe Answer Rate endpoint. The evidence supports bounded selective-decision improvement, not grounded-answer quality or deployment safety.

The contribution order should remain C1 → C2 → C3. C1 is the strongest protocol contribution; C2 is deliberately restrained; C3 is strong only as a specific combination plus controlled formal evaluation.

## 16. Title Review

Scoring vocabulary: `HIGH` is favorable for match, safety, clarity, and fit; for `OVERCLAIM_RISK`, `LOW` is favorable.

| ID | Candidate title | MATCH_TO_METHOD | MATCH_TO_RESULTS | NOVELTY_SAFETY | CLARITY | OVERCLAIM_RISK | JOURNAL_FIT | Decision |
|---|---|---|---|---|---|---|---|---|
| T1 | 面向水产养殖水质异常分析的工具增强大语言模型时序推理与双证据验证方法 | HIGH | MEDIUM_HIGH | MEDIUM | HIGH | MEDIUM | HIGH | Retains Stage9-A wording but “验证” under-specifies the selective-action result and foregrounds collided tool-augmented temporal reasoning |
| T2 | 面向水产养殖水质异常分析的工具增强大语言模型时序推理与双证据约束决策方法 | HIGH | HIGH | HIGH | MEDIUM_HIGH | LOW_MEDIUM | HIGH | Accurate but long; preserves temporal reasoning and adds the experimentally supported decision mechanism |
| T3 | 面向水产养殖水质异常分析的工具增强大语言模型双证据推理与选择性决策方法 | HIGH | HIGH | HIGH | HIGH | LOW | HIGH | Best balance: foregrounds the specific dual-evidence/selective-decision contribution without claiming generic firstness |

`RECOMMENDED_TITLE = 面向水产养殖水质异常分析的工具增强大语言模型双证据推理与选择性决策方法`

T3 is recommended because “选择性决策” matches the supported P3/P4 result surface, while “双证据推理” retains the method's two-axis mechanism. The title does not imply autonomous control, general answer-quality improvement, or deployment readiness.

This recommendation does not modify the Stage9-A file; it is the Stage9B working-title decision for subsequent writing review.

## 17. Paper Positioning

`PAPER_POSITIONING = APPLICATION_AI_METHOD_MECHANISM_PAPER`

The closest paper communities are:

- aquaculture intelligent analysis;
- environmental AI;
- applied LLM reasoning;
- decision-support methodology.

The paper should not be positioned as:

- a new general-purpose RAG theory;
- a new generic agent architecture;
- a new foundational ML/NLP theory;
- an autonomous aquaculture control or deployment paper.

The appropriate core message is that a bounded, auditable evidence-and-action mechanism is evaluated in a real aquaculture water-quality setting, with both positive selective-decision results and negative/limiting results visible.

## 18. Limitations of This Novelty Audit

`AUDIT_TYPE = CURRENT_LITERATURE_AUDIT_AS_OF_2026_09_04`

This audit is not a systematic review, patent search, exhaustive multilingual search, or mathematical proof that no unobserved work exists.

The eleven-work set is the current verified nearest-neighbor boundary supplied for Stage9B. Work outside that set may contain additional collisions, especially very recent, unindexed, non-English, workshop, industrial, thesis, or patent material.

arXiv and very recent 2026 publications may change title, authorship, version, review status, content, or venue. OODA-Tool was submitted on 2026-08-25; the Evidence Sufficiency Benchmark issue was published on 2026-08-13; WQ-RAG was published on 2026-09-01. These dates make future rechecking important before submission.

Matrix entries marked `N/E` are unknown under the supplied verified fact set, not demonstrated absences. They must not be converted into priority claims without source-level re-verification.

Collision levels evaluate overlap with the paper's claim surfaces, not overall paper quality. A `HIGH` generic collision can coexist with defensible domain-specific composition and evaluation.

The Stage8 results come from one FWI source, four formal ponds, 32 fixed cases, one primary model/provider, three variables, a bounded 8-source/22-claim corpus, and no external validation. They cannot establish general aquaculture effectiveness or population-level generalization.

The appropriate novelty conclusion is `DEFENSIBLE_UNDER_THE_VERIFIED_CURRENT_LITERATURE_SET`, not `MATHEMATICALLY_PROVEN_FIRSTNESS`.

## 19. Stage9B Gate

No new local fact conflict was found that requires a major novelty block. The updated literature does, however, require withdrawal of all generic and application-firstness claims and a clear separation between generic C3 collision and AquaReason-specific C3 defensibility.

`OVERALL_GENERIC_NOVELTY_COLLISION = MEDIUM_HIGH`
`AQUAREASON_SPECIFIC_METHOD_COMBINATION = DEFENSIBLE`
`NOVELTY_WORDING = SUPPORTED_WITH_CURRENT_LITERATURE_BOUNDARY`
`PAPER_POSITIONING = APPLICATION_AI_METHOD_MECHANISM_PAPER`
`STAGE9B_GATE = PASS_AQUAREASON_NOVELTY_DEFENSIBLE_WITH_NARROWED_CLAIMS`
`READY_FOR_GPT_STAGE9B_REVIEW = YES`

This Gate authorizes only GPT review and subsequent claim-bounded paper writing. It does not authorize method, code, benchmark, gold, prompt, retrieval, controller, corpus, hypothesis, Stage9-A, Master Record, experiment, API, commit, tag, or push changes.

```text
FILES_CREATED = 1
FILES_MODIFIED = 0
EXPERIMENT_RUN = NO
API_CALLS = NO
CODE_MODIFIED = NO
BENCHMARK_MODIFIED = NO
GOLD_MODIFIED = NO
PROMPT_MODIFIED = NO
RETRIEVAL_MODIFIED = NO
CONTROLLER_MODIFIED = NO
CORPUS_MODIFIED = NO
H1_H2_H3_MODIFIED = NO
STAGE9A_MODIFIED = NO
MASTER_RECORD_MODIFIED = NO
GIT_COMMIT_EXECUTED = NO
GIT_TAG_EXECUTED = NO
GIT_PUSH_EXECUTED = NO
```
