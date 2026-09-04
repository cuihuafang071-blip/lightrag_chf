# AquaReason Stage 9-A Paper Outline and Claim–Evidence Map V1

> TASK = `AQUAREASON_STAGE9A_PAPER_OUTLINE_AND_CLAIM_EVIDENCE_MAP_V1`
>  
> SCOPE = `PAPER_STRUCTURE_AND_CLAIM_FREEZE_ONLY`
>  
> BRANCH = `aquareason-v1`
>  
> STAGE8_RESEARCH_SNAPSHOT_COMMIT = `9bfa3a237cab8d6e66b3ad47cd356998b2d52fdd`
>  
> STAGE8_TAG = `aquareason-stage8-complete-20260903`
>  
> STAGE8 = `CLOSED`; STAGE9 = `ACTIVE`; PAPER_WRITING_READY = `YES`

## 0. Freeze scope and authority

This document is the sole Stage 9-A paper-structure and claim-freeze artifact. It introduces no experiment, recomputation, model/API call, method change, benchmark change, gold change, prompt change, retrieval change, controller change, corpus expansion, or new literature claim.

Authority aliases used below:

| Alias | Authoritative source |
|---|---|
| `M` | `aquareason_project_master_record_and_paper_baseline_v1.md` |
| `S1` | `aquareason_research_problem_and_benchmark_design_v1.md` |
| `S2` | `aquareason_stage2_fwi_dataset_admission_and_freeze_audit_v1.md` |
| `S4` | `aquareason_stage4_b0_vs_b2_bounded_llm_tool_use_result_and_closure_v1.md` |
| `S5` | `aquareason_stage5_corrected_b1_b2_b3_real_run2_result_and_closure_v1.md` |
| `S6` | `aquareason_stage6_b4_dual_evidence_state_and_selective_action_design_v1.md` |
| `S7` | `aquareason_stage7_b3_vs_b4_protocol_v2_final_dev_result_and_closure_v1.md` |
| `S8D` | `aquareason_stage8_formal_b0_b4_experiment_design_and_freeze_v1.md` |
| `S8C` | `aquareason_stage8_three_repeat_final_statistics_and_closure_v1.md` |
| `S8J` | `aquareason_stage8_three_repeat_final_statistics_v1.json` |

Authority order for this document: current Master Record facts plus Stage8 final statistics/closure > current Stage8 formal design > Stage7/5/4 closures > Stage6 method design > Stage1 design > superseded or historical materials.

`POTENTIAL_SOURCE_CONFLICT_01 = M retains the pre-Stage8 Git identity HEAD 7d86e12e... and an earlier untracked-state description; the current checked-out branch, user-frozen identity, commit 9bfa3a237cab8d6e66b3ad47cd356998b2d52fdd, and tag aquareason-stage8-complete-20260903 govern Stage 9-A.`

`POTENTIAL_SOURCE_CONFLICT_02 = S8C/S8J preserve their pre-independent-review status for H1/H2 and say Stage9 had not started; M and the current frozen task state provide the later adjudication H1=SUPPORTED, H2=NOT_SUPPORTED, H3=SUPPORTED and Stage9=ACTIVE. No statistic is changed.`

## 1. Working title and one-sentence paper argument

**WORKING TITLE (English):** Tool-Augmented Large Language Model Temporal Reasoning and Dual-Evidence Verification for Aquaculture Water-Quality Anomaly Analysis

**工作题目（中文，冻结）：** 面向水产养殖水质异常分析的工具增强大语言模型时序推理与双证据验证方法

`TITLE_STATUS = STAGE9_WORKING_TITLE_FROZEN`

Only minor wording refinement is allowed after the Stage 9-B current-literature novelty audit; the research object and method line must remain unchanged.

**CORE PAPER STORY（冻结的一句话论证）：** 在真实 FWI 水产养殖水质固定挑战 benchmark 上，LLM Only 的密集时序推理不可靠，确定性时序工具提高结构化时序正确性并支持 H1，普通 RAG 的证据访问未形成可靠的整体知识增益且 H2 不支持，而 AquaReason 通过可追溯、可复算的 Observation Evidence、异构 Observation/Knowledge States 与拥有最终动作权的冻结确定性 controller，提高 Decision Accuracy 并降低 Unsafe Answer Rate，从而支持 H3，但不证明 grounded answer quality 或域外泛化改善。

```text
LLM Only
→ dense water-quality temporal reasoning is unreliable

+ Deterministic Temporal Tools
→ structured temporal correctness improves
→ H1 SUPPORTED

+ Ordinary RAG
→ evidence access alone does not yield reliable overall knowledge gains
→ H2 NOT_SUPPORTED

+ AquaReason Dual-Evidence State + deterministic controller
→ Decision Accuracy improves
→ Unsafe Answer Rate decreases
→ H3 SUPPORTED
```

Mechanism interpretation is frozen as:

```text
traceable deterministic Observation Evidence
+ heterogeneous Observation / Knowledge states
+ deterministic selective-action ownership
≠ merely giving the model more information
```

## 2. Terminology ledger

| Canonical term | First-use definition / locked usage | Do not substitute with |
|---|---|---|
| AquaReason | dual-evidence-constrained, auditable LLM temporal reasoning framework | generic RAG system; autonomous diagnosis system |
| Observation Evidence | source-row-bound, deterministic-tool-derived, QC/event-aware observation evidence | raw context; model-generated observation |
| Knowledge Evidence | bounded, provenance-bearing claims with applicability metadata | comprehensive knowledge base |
| Observation State | `VALID/ANOMALOUS/SENSOR_SUSPECTED/INSUFFICIENT/CONFLICTING` | confidence score |
| Knowledge State | `SUPPORTED/PARTIAL/MISSING/CONFLICT/INAPPLICABLE` | retrieval score; Observation State |
| Dual-Evidence State | heterogeneous pair of Observation State and Knowledge State | one homogeneous evidence score |
| deterministic controller | frozen mapping that exclusively owns B4 final action/scope | LLM decision head |
| action space | `ANSWER/RECHECK/RETRIEVE/ABSTAIN` | automatic intervention/control |
| Decision Accuracy | exact top-level action agreement on fixed cases | answer correctness |
| Unsafe Answer Rate | frozen unsafe-action/scope union over fixed cases | deployment safety rate |
| GAR | Gold-ANSWER Retention under exact action/scope/proposition/claim-binding requirements | general answer quality |
| formal benchmark | 32 fixed challenge cases nested in four pond clusters | 32 independent ponds; population sample |

## 3. Frozen contributions and manuscript mapping

| Contribution | Frozen contribution | Evidence strength | Primary paper locations | Principal claims | Visual support | Required boundary |
|---|---|---|---|---|---|---|
| C1 — Traceable Observation Evidence Protocol | Bind real water-quality source rows, deterministic temporal tool and arguments, QC/event evidence, source/evidence hashes, and independent recomputation into an auditable evidence object. | `STRONG` | 3.2, 4.2–4.3, 5.3, 7.1 | CLM01–CLM03, CLM07 | Fig. 1–2; Table 3 | Protocol contribution, not a new time-series algorithm. |
| C2 — Heterogeneous Dual-Evidence State | Explicitly separate observation reliability/event state from knowledge support/applicability state. | `MODERATE` | 3.2–3.4, 4.4–4.6, 7.6, 8.4 | CLM09, CLM13, CLM17 | Fig. 1–2; Table 3 | Do not claim the first evidence state/state machine; Knowledge State remains the main B4 bottleneck. |
| C3 — Auditable Evidence-State-Driven Selective Decision | The LLM predicts evidence states; a frozen deterministic controller exclusively maps them to `ANSWER/RECHECK/RETRIEVE/ABSTAIN`, under a fair B3/B4 information surface. | `STRONG` | 3.5, 4.7–4.8, 6.2–6.3, 7.3 | CLM05–CLM07 | Fig. 1–4; Tables 2–4 | Do not claim first abstention/state-to-action/selective answering; claim bounded decision reliability, not production safety. |

## 4. RQ–hypothesis–result placement

| RQ | Hypothesis | Contrast | Primary endpoint | Formal result | Final status | Paper section |
|---|---|---|---|---|---|---|
| RQ1 | H1 | B0 vs B2 | P1 structured temporal correctness | B0=0.375, B2=1.000, RD=+0.625, Holm p=0.000011444091796875, `REJECT` | `SUPPORTED` | 3.6, 6.4–6.5, 7.1, 8.1 |
| RQ2 | H2 | B2 vs B3 | P2a Knowledge Attribution Accuracy; P2b Supported/Traceable Explanation; P2c Unsupported Attribution | P2a: 0.750→0.750, RD=0, Holm p=1; P2b: 0→0.25, RD=+0.25, Holm p=1; P2c: 0.0625→0, RD=-0.0625, Holm p=1; all `NON-REJECT` | `NOT_SUPPORTED` | 3.6, 6.4–6.5, 7.2, 8.2 |
| RQ3 | H3 | B3 vs B4 | P3 Decision Accuracy; P4 Unsafe Answer Rate; GAR and temporal-preservation guards | P3: 0.3125→0.750, RD=+0.4375, Holm p=0.01030731201171875, `REJECT`; P4: 0.5625→0.15625, RD=-0.40625, Holm p=0.0048828125, `REJECT`; GAR 0/8→0/8; temporal preservation `PASS` | `SUPPORTED` | 3.6, 6.4–6.5, 7.3, 8.3–8.5 |

All six tests are `FIXED_BENCHMARK_SENSITIVITY_ONLY`; none establishes significance in a general aquaculture, pond, farm, device, regional, or biological population.

## 5. Primary formal result ledger

| Test | Contrast / endpoint | Control | Treatment | RD | Holm p | Decision | Paper-safe interpretation |
|---|---|---:|---:|---:|---:|---|---|
| P1 | B0 vs B2 / structured temporal correctness | 0.375 | 1.000 | +0.625 | 0.000011444091796875 | `REJECT` | The frozen deterministic-tool workflow improved structured temporal correctness on the 32 fixed cases. |
| P2a | B2 vs B3 / Knowledge Attribution Accuracy | 0.750 | 0.750 | 0 | 1 | `NON-REJECT` | No formal improvement was detected. |
| P2b | B2 vs B3 / Supported/Traceable Explanation | 0 | 0.25 | +0.25 | 1 | `NON-REJECT` | A descriptive favorable signal occurred, without Holm-supported evidence. |
| P2c | B2 vs B3 / Unsupported Attribution | 0.0625 | 0 | -0.0625 | 1 | `NON-REJECT` | A descriptive favorable signal occurred, without Holm-supported evidence. |
| P3 | B3 vs B4 / Decision Accuracy | 0.3125 | 0.750 | +0.4375 | 0.01030731201171875 | `REJECT` | B4 improved selective top-level decision accuracy on the fixed benchmark. |
| P4 | B3 vs B4 / Unsafe Answer Rate | 0.5625 | 0.15625 | -0.40625 | 0.0048828125 | `REJECT` | B4 reduced the frozen unsafe-answer endpoint on the fixed benchmark. |

`H2_NEGATIVE_RESULT_POLICY = MAIN_TEXT_VISIBLE_MEANINGFUL_NEGATIVE_RESULT`

H2 must receive a normal Results subsection and Discussion interpretation. It must not be hidden in supplementary material, called “basically supported,” “partially confirmed,” or used to imply general harm from RAG. The mechanism implication is narrower: evidence access alone did not reliably control proposition support and applicability under the frozen bounded corpus/retrieval protocol.

`GAR_BOUNDARY = B3_GAR_0_OF_8; B4_GAR_0_OF_8`

Therefore the current paper supports selective-decision reliability and unsafe-answer reduction, not improved grounded-answer generation or general answer quality.

## 6. Detailed paper outline

Each node below is a writing contract. `EVIDENCE USED` names the source aliases from Section 0; Stage 9-B will supply current literature only for Related Work and novelty positioning.

### 1. Introduction

| Node | PURPOSE | KEY MESSAGE | EVIDENCE USED | DO_NOT_OVERCLAIM |
|---|---|---|---|---|
| 1 Introduction | Funnel from water-quality evidence needs to the bounded AquaReason claim. | Reliability requires separating deterministic observation analysis, applicable knowledge support, and final action ownership. | M; S1; P1–P4 summary | Do not open with deployment, diagnosis, or universal aquaculture claims. |
| 1.1 Real-world problem | Establish why dense water-quality records require auditable interpretation. | Continuous DO/pH/temperature streams contain QC, gaps, zero artifacts, and maintenance context that change what can safely be inferred. | M §9–13; S2 | Do not equate QC patterns with biological truth or device fault. |
| 1.2 Why LLM-only temporal reasoning is insufficient | Motivate deterministic computation. | B0 was unreliable on structured temporal tasks, while the frozen tool workflow was fully correct on P1. | S8C/S8J P1; S4 as bounded precursor | Do not claim LLMs generally cannot reason over all time series. |
| 1.3 Why RAG alone does not solve evidence reliability | Motivate proposition support and applicability control. | Retrieved evidence can be present without reliable overall attribution/use; H2 is not supported. | S8C/S8J P2a–c; S5 | Do not claim RAG is generally ineffective or harmful. |
| 1.4 Research gap | Define the exact capability gap to be audited in Stage 9-B. | The target gap is a single chain joining recomputable observation evidence, heterogeneous evidence states, and deterministic selective-action ownership in real aquaculture temporal analysis. | M §8, §29; S1; Stage9-B pending | No `first`, priority, or literature-exhaustiveness claim before Stage 9-B. |
| 1.5 AquaReason overview | Give the reader the full pipeline before details. | LLM selects tools and predicts states; deterministic tools compute observations; BM25 retrieves bounded claims; the controller owns B4 action. | M §4, §7; S6 | Do not imply the LLM computes final temporal truth or owns B4 final action. |
| 1.6 Contributions | State exactly C1–C3. | C1 traceable Observation Evidence; C2 heterogeneous dual states; C3 auditable controller-owned selective decision. | Section 3; M §8 | No fourth contribution; no new time-series/retrieval algorithm or component-level first claim. |

### 2. Related Work

| Node | PURPOSE | KEY MESSAGE | EVIDENCE USED | DO_NOT_OVERCLAIM |
|---|---|---|---|---|
| 2 Related Work | Define the literature questions that Stage 9-B must answer. | Position by technical mechanism and unresolved scope, not by author chronology. | Stage9-B current literature audit pending | No new web search or novelty adjudication in Stage 9-A. |
| 2.1 LLMs for time-series reasoning | Ask how prior work evaluates numerical, trend, change-point, and anomaly reasoning. | Identify whether outputs are recomputable and whether real dense sensor streams/QC are included. | Stage9-B pending; internal motivation S1/S4 | Do not treat all time-series tasks as equivalent. |
| 2.2 Tool-augmented LLM reasoning | Ask who selects tools, who computes results, and how tool fidelity is evaluated. | Contrast tool availability with source-row-bound, independently recomputable evidence. | Stage9-B pending; C1 contract | Do not claim deterministic tools or tool use are new. |
| 2.3 RAG and evidence-grounded generation | Ask how support, attribution, applicability, and retrieval failure are distinguished. | Evidence access is not identical to proposition support or contextual applicability. | Stage9-B pending; H2 negative result | Do not use H2 to generalize beyond this corpus/protocol. |
| 2.4 Selective answering, abstention, and evidence-aware control | Ask whether the LLM or a fixed policy owns the final action and how unsafe answering is scored. | AquaReason's position depends on auditable dual-state-to-action ownership, not inventing abstention. | Stage9-B pending; S6 | Do not claim first abstention, first state-to-action, or first selective answering. |
| 2.5 AI/LLM for water-quality and aquaculture decision support | Ask which settings use real time series, explicit QC, provenance, and bounded actions. | The application scope is anomaly analysis support for DO/pH/temperature, not diagnosis or control. | Stage9-B pending; M/S2 scope | Do not infer production readiness from application relevance. |
| 2.6 Positioning of AquaReason | Synthesize nearest-neighbor differences after the audit. | Position the combination of traceability, heterogeneous states, applicability, deterministic ownership, and fair B3/B4 comparison. | Stage9-B output + C1–C3 | Keep C2 wording moderate; no priority claim without verified literature evidence. |

### 3. Problem Formulation

| Node | PURPOSE | KEY MESSAGE | EVIDENCE USED | DO_NOT_OVERCLAIM |
|---|---|---|---|---|
| 3 Problem Formulation | Define inputs, evidence objects, states, actions, and RQs independently of implementation prose. | The task is auditable selective reasoning over a fixed water-quality case and bounded knowledge surface. | S1; S6 | Do not formulate biological diagnosis or intervention optimization. |
| 3.1 Task setting | Specify case inputs, T1–T4 outputs, variables, and scope. | Inputs are real water-quality windows/questions; outputs are structured temporal results plus a first top-level action. | M §4, §12; S1 | RETRIEVE is evaluated as the first action; supplemental retrieval was not executed. |
| 3.2 Observation Evidence | Define the traceable/recomputable evidence object and invariants. | Source rows, tool/version/args/output, QC, and hashes bind observation claims. | S1 §4; M §13 | Do not call operational temporal definitions biological ground truth. |
| 3.3 Knowledge Evidence | Define bounded claims, provenance, locator, and applicability context. | Knowledge support is claim-level and context-constrained rather than mere semantic relevance. | S1 §5; M §14–16 | Do not call 8 sources/22 claims comprehensive. |
| 3.4 Dual-Evidence State | Formalize the heterogeneous pair and reliability priority. | Observation reliability and knowledge support/applicability use distinct enumerations; unreliable observations dominate. | S1 §6; S6 §4–7 | Do not collapse states into one score or claim a universal state machine. |
| 3.5 Action space | Define `ANSWER/RECHECK/RETRIEVE/ABSTAIN` and scope. | A frozen projection maps predicted states plus protocol guards to one action; limited answers remain `ANSWER/LIMITED`. | S1 §6; S6 §7–8 | Actions are decisions in the benchmark, not physical farm control. |
| 3.6 Research questions | Freeze RQ1–RQ3 and their falsifiable contrasts. | Each RQ isolates a successive workflow contrast and retains possible failure, including H2's observed failure. | Section 4; S1 §2; S8D §11 | Do not rewrite hypotheses after seeing results. |

### 4. AquaReason Method

| Node | PURPOSE | KEY MESSAGE | EVIDENCE USED | DO_NOT_OVERCLAIM |
|---|---|---|---|---|
| 4 AquaReason Method | Describe what the system is before reporting how well it performed. | AquaReason is a constrained evidence-and-action pipeline with explicit ownership boundaries. | M §7; S6 | Keep method rationale separate from performance claims. |
| 4.1 Overall framework | Walk through question → tool → Observation Evidence → retrieval → dual states → controller action. | Each layer has one auditable responsibility and visibility boundary. | M §4, §7; S6 | Do not imply hidden gold is model-visible. |
| 4.2 Deterministic temporal tools | Define T1–T4 tool inputs, outputs, thresholds, and fail-closed rules. | Tools supply operational, reproducible temporal results rather than a new algorithmic contribution. | M §12; S1 | Do not advertise a new time-series algorithm. |
| 4.3 Traceable Observation Evidence | Explain row-level references, canonical hashes, and independent recomputation. | TRACE, RECOMPUTE, and VERIFY make the observation chain auditable. | M §13; S1 §4 | Do not equate traceability with correctness of downstream language. |
| 4.4 Bounded Knowledge Evidence | Describe the 8-source/22-claim corpus and provenance fields. | The corpus is intentionally small and auditable, covering only DO/pH/temperature. | M §14 | Do not claim breadth, completeness, or a general aquaculture KB. |
| 4.5 Applicability-aware retrieval | Describe fixed claim-level BM25 top-3 and context applicability. | Retrieval is frozen for controlled comparison; applicability is not embedding similarity. | M §15–16; S5 | Do not claim retrieval novelty or optimality. |
| 4.6 Heterogeneous dual states | Explain state construction and why Knowledge Evidence cannot overwrite observation unreliability. | Different gold authorities and state meanings preserve two evidence questions. | M §17; S6 | C2 evidence is moderate; avoid universal mechanism claims. |
| 4.7 Deterministic selective controller | Specify controller inputs, truth table, action/scope outputs, and ownership. | B4 action is a reproducible projection from predicted states and public/runtime guards. | M §18; S6 §7–10 | Do not say B4 received more facts, retrieval, or provider rounds than B3. |
| 4.8 Fail-closed handling | Define illegal schema response handling without repair/regeneration. | Invalid B4 schema produces `ABSTAIN/null`; failures stay in top-level denominators. | M §18, §27; S8C | Do not count fail-closed abstention as successful controller execution. |

### 5. Dataset and Benchmark

| Node | PURPOSE | KEY MESSAGE | EVIDENCE USED | DO_NOT_OVERCLAIM |
|---|---|---|---|---|
| 5 Dataset and Benchmark | Establish data provenance, benchmark construction, truth authority, and leakage boundaries. | The study uses real FWI records but a deliberately stratified fixed challenge benchmark. | M §9–15; S2; S8D | Do not equate real data with representative population sampling. |
| 5.1 FWI source | Identify owner, canonical source, snapshot, location, and attribution. | FWI Continuous Water Quality Monitoring Data is frozen at source commit `4cfa138e...`. | M §9; S2 §2–3 | Public accessibility is not a reuse license. |
| 5.2 Dataset characteristics | Report 17 continuous ponds, 72,750 rows, nominal 15-min cadence, and DO/pH/temperature. | The source is a real pond-aquaculture monitoring record with explicit gaps and artifacts. | M §9; S2 §4–7 | Do not imply that ammonia or chlorophyll-a are included in the formal benchmark; formal benchmark outcomes are limited to DO, pH, and temperature. |
| 5.3 QC and maintenance assets | Describe flags, gaps, zero artifacts, calibration, outage, damage, movement, and handheld comparison. | These assets support graded observation evidence and operational truth. | S2 §8–9; M §9 | Do not convert all flags or zeros into true faults or environmental anomalies. |
| 5.4 Dataset limitations and rights | Put rights and metadata limits in the main text. | Rights are unresolved/custom; device identity, precise life stage, salinity, and system subtype remain unresolved. | S2 §2, §6, §11–12; M §10 | Do not promise public raw/derived benchmark release. |
| 5.5 DEV/formal separation | Explain why four formal ponds were unseen in Stage4–7. | DEV/formal pond, case, window, and continuous-row overlap is zero. | M §11; S8D §3 | Pond-disjoint is not proven device-disjoint. |
| 5.6 Formal 32-case benchmark | Report 32 cases, 4 ponds, T1/T2/T3/T4=9/9/8/6 and action=8/8/8/8. | The benchmark is a balanced challenge set, not a prevalence sample. | M §11; S8D §5 | Do not write 32 independent ponds or real-world action prevalence. |
| 5.7 Ground-truth authority | Separate hard-recorded, operational, weak, and unknown truth. | Deterministic temporal definitions are operational references; QC/event facts can be hard recorded facts. | S1 §3; S2 §9 | Do not claim unique ecological change points or biological causality. |
| 5.8 Leakage controls | Explain public/runtime/hidden fields, recursive forbidden-key checks, and projection mutation tests. | Hidden gold did not enter provider payloads; formal cases are pond-disjoint from DEV. | M §7, §11; S8D §3, §7 | Do not claim device-level leakage has been ruled out. |

### 6. Experimental Setup

| Node | PURPOSE | KEY MESSAGE | EVIDENCE USED | DO_NOT_OVERCLAIM |
|---|---|---|---|---|
| 6 Experimental Setup | Make comparisons, metrics, and inference roles reproducible. | Five frozen baselines test three incremental questions under explicit fairness and statistical boundaries. | M §19–23; S8D | No retrospective endpoint or protocol change. |
| 6.1 B0–B4 | Define LLM-only, RAG-only, tools, tools+RAG, and AquaReason conditions. | B0–B4 separate tool access, knowledge access, and state/controller ownership. | M §20; S8D §8 | Do not treat B1 as a primary RQ contrast. |
| 6.2 Provider/model settings | Report DeepSeek official alias/version, non-thinking, temperature 0, max tokens 512, no repair. | All formal paths used one frozen provider/model configuration. | M §19; S8D §8 | Alias/fingerprint does not prove independently inspectable remote weights. |
| 6.3 Fairness controls | Detail pairwise input, tool, retrieval, budget, and action-vocabulary identity. | B3/B4 share facts and two rounds; only state prediction and deterministic ownership differ. | S6 §9; S8D §8 | H1 is not a pure tool-availability causal effect because B0 has one round and B2 two. |
| 6.4 Primary metrics | Define P1, P2a–c, P3, P4 and endpoint denominators. | Six frozen paired binary tests map exactly to RQ1–RQ3. | Section 5; S8D §11 | Do not promote secondary Knowledge Conclusion Accuracy. |
| 6.5 Statistical analysis | Explain Run1 primary, exact two-sided McNemar, paired bootstrap, and six-test Holm. | Inference is fixed-case benchmark sensitivity only. | S8D §11; S8C/S8J | Do not call it pond-population or aquaculture-population significance. |
| 6.6 Stability | Define Run2/Run3 as descriptive repeats. | Three-run summaries assess output stability without increasing inferential N. | S8C/S8J | Never pool repeats as N=96 or select the best run. |
| 6.7 Pond-level robustness | Define per-pond effects, equal-pond bootstrap, and leave-one-pond-out. | Robustness checks dependence on the four selected pond clusters. | S8C/S8J | Descriptive 4-pond robustness is not cluster-population inference. |

### 7. Results

| Node | PURPOSE | KEY MESSAGE | EVIDENCE USED | DO_NOT_OVERCLAIM |
|---|---|---|---|---|
| 7 Results | Present findings in RQ order, then robustness and failures. | H1 and H3 are supported; H2 is not supported; boundaries are results, not footnotes. | S8C/S8J | Keep explanation/mechanism speculation for Discussion. |
| 7.1 RQ1: Deterministic tools | Report P1 and temporal/tool diagnostics. | B0 0.375 vs B2 1.000, RD +0.625, Holm reject; H1 supported. | P1; S8C/S8J; S4 context | Claim the workflow contrast, not a pure causal tool effect or universal LLM failure. |
| 7.2 RQ2: Knowledge Evidence/RAG | Report all P2a–c with equal prominence and formal decisions. | KAA was unchanged; two favorable descriptive signals did not survive Holm; H2 not supported. | P2a–c; S8C/S8J; S5 context | No “partial confirmation,” cherry-picking, or supplement-only placement. |
| 7.3 RQ3: AquaReason selective decision | Report P3/P4, temporal preservation, and GAR together. | B4 improved Decision Accuracy and reduced Unsafe Answer Rate while preserving tools; GAR remained 0/8. | P3–P4; S8C/S8J; S7 context | Do not say grounded answers improved or that the system is safe for deployment. |
| 7.4 Stability | Report concise three-run ranges/means for the main endpoints. | Direction and scale were descriptively stable; B4 schema validity was imperfect. | S8C/S8J stability | Do not turn repeats into independent replication units. |
| 7.5 Pond robustness | Report 4/4 favorable directions for P1/P3/P4 plus bounded LOO ranges. | The key favorable effects were not driven by one selected formal pond. | S8C/S8J pond analysis | Do not claim significance or generalization over pond populations. |
| 7.6 State/schema/error analysis | Report state accuracy, controller consistency, failure counts, and failure types. | Observation State/controller were exact on valid records; Knowledge State and schema compliance were bottlenecks. | M §25, §27; S8C/S8J | Do not delete invalid cases or call fail-closed outputs corrected predictions. |

### 8. Discussion

| Node | PURPOSE | KEY MESSAGE | EVIDENCE USED | DO_NOT_OVERCLAIM |
|---|---|---|---|---|
| 8 Discussion | Interpret the evidence ladder and competing explanations. | The supported advance concerns auditable temporal and selective-decision reliability, bounded by negative and null results. | Sections 4–7; M §37 | Do not repeat Results figure by figure. |
| 8.1 What deterministic tools contribute | Explain why externalized, recomputable computation matters. | Deterministic tools move dense numerical operations out of free-form generation and bind them to evidence. | P1; CLM02–03, CLM07 | Simplicity is deliberate; do not imply algorithmic novelty or ecological truth. |
| 8.2 Why ordinary RAG did not support H2 | Treat H2 as a meaningful negative result. | Retrieval gave access but did not guarantee proposition-level support, applicability, or restraint. | P2a–c; S5 mechanism context | Do not infer that all RAG fails or is harmful. |
| 8.3 Why B4 reduces unsafe answers | Interpret B3/B4 under fair access. | Explicit state prediction plus deterministic action ownership constrained over-answering without adding information. | P3/P4; fairness controls; S7 | Association is with the bundled B4 intervention; do not isolate an untested single component causally. |
| 8.4 Observation vs Knowledge State bottleneck | Explain asymmetric diagnostic performance. | Observation State and controller consistency were 1.0 on schema-valid formal records; Knowledge State accuracy was about 0.68–0.75. | S8C/S8J; M §25, §27 | This is descriptive diagnosis, not a universal cognitive mechanism. |
| 8.5 Decision reliability vs answer quality | Separate action selection from generated content quality. | P3/P4 improved while both GAR values were 0/8. | GAR and P3/P4 | Never use “grounded answer quality improved.” |
| 8.6 Practical implications | State what the framework could support under human/research oversight. | The design offers an auditable prototype for when to answer, recheck, retrieve, or abstain on bounded water-quality analyses. | C1–C3; formal outcomes | No automatic diagnosis, feeding, control, or production-safety claim. |
| 8.7 Generalization boundary | Close the hourglass with exact external validity limits. | Evidence covers one FWI source, four formal ponds, one model/provider, three variables, and one bounded corpus. | M §28; Section 10 | Do not imply cross-farm/region/device/species generalization. |

### 9. Limitations

| Node | PURPOSE | KEY MESSAGE | EVIDENCE USED | DO_NOT_OVERCLAIM |
|---|---|---|---|---|
| 9 Limitations | Make all material constraints visible in the main text. | Data, independence, corpus/model, schema/state, endpoint, workflow, prevalence, validation, and rights limits jointly bound the paper. | Section 10; M §28; S8C §11 | Do not outsource core limitations to supplementary material. |
| 9.1 Data, sampling, and external validity | Consolidate L1–L7, L14, and L16. | One FWI dataset and four ponds do not establish population or cross-domain generalization; rights remain unresolved. | S2; S8D; S8C | Do not imply representative prevalence or release permission. |
| 9.2 Method, model, and protocol constraints | Consolidate L8–L11 and L15. | One model/provider, fixed BM25 top-3, schema failures, Knowledge State bottleneck, and H1 round imbalance remain. | M §19, §27–28; S8C | Do not hide failures as implementation noise. |
| 9.3 Outcome and inference constraints | Consolidate L12–L13 and fixed-benchmark inference. | GAR did not improve and H2 is not supported despite positive selective-decision results. | S8C/S8J | Do not convert action reliability into answer-quality or knowledge-reasoning claims. |

### 10. Conclusion

| Node | PURPOSE | KEY MESSAGE | EVIDENCE USED | DO_NOT_OVERCLAIM |
|---|---|---|---|---|
| 10 Conclusion | Close with contribution → decisive evidence → implication → boundary. | Traceable deterministic Observation Evidence and controller-owned dual-state decisions improved bounded temporal/selective reliability; ordinary RAG and answer quality did not show general gains. | P1–P4; H1–H3; C1–C3; GAR | No new data, citation, mechanism, first claim, or generalization promise. |

## 7. Claim–evidence map

Claim level is restricted to `STRONGLY_SUPPORTED`, `SUPPORTED_WITH_BOUNDARY`, `DESCRIPTIVE_ONLY`, `NOT_SUPPORTED`, or `NOT_EVALUATED`.

| Claim ID | Paper claim | Claim level | Section | Evidence source | Exact evidence/result | Safe wording | Forbidden extension |
|---|---|---|---|---|---|---|---|
| CLM01 | The study uses real aquaculture water-quality time series. | `SUPPORTED_WITH_BOUNDARY` | 1.1, 5.1–5.3 | M; S2 | FWI source; 17 continuous ponds; 72,750 rows; DO/pH/temperature; nominal 15-min cadence. | “Real FWI pond water-quality records” with source/scope stated. | Representative of all aquaculture, farms, regions, species, or devices. |
| CLM02 | Observation Evidence is traceable and independently recomputable. | `STRONGLY_SUPPORTED` | 3.2, 4.3 | M §13; S1 §4; frozen evaluator record | Source rows, source/evidence hashes, tool/version/args/output, QC, and independent recomputation contract. | “Provides a source-row-bound, recomputable, hash-verifiable evidence chain.” | Guarantees downstream answer truth or biological validity. |
| CLM03 | Deterministic temporal tools improve structured correctness. | `STRONGLY_SUPPORTED` | 7.1, 8.1 | S8C/S8J P1 | B0 0.375; B2 1.000; RD +0.625; Holm p 0.000011444091796875; reject. | “Improved structured temporal correctness on the frozen 32-case benchmark.” | New time-series algorithm; universal LLM inferiority; pure causal tool effect. |
| CLM04 | Ordinary RAG reliably improves overall knowledge reasoning in this setting. | `NOT_SUPPORTED` | 7.2, 8.2 | S8C/S8J P2a–c; S5 | All three primary RQ2 tests Holm p=1 and non-reject; H2 not supported. | “H2 was not supported; favorable P2b/P2c directions were descriptive only.” | H2 partially supported; overall significant RAG gain; RAG generally harmful. |
| CLM05 | B4 improves Decision Accuracy. | `STRONGLY_SUPPORTED` | 7.3, 8.3 | S8C/S8J P3 | B3 0.3125; B4 0.750; RD +0.4375; Holm p 0.01030731201171875; reject. | “Improved Decision Accuracy on the fixed benchmark.” | General aquaculture decision accuracy or deployment efficacy. |
| CLM06 | B4 reduces Unsafe Answer Rate. | `STRONGLY_SUPPORTED` | 7.3, 8.3 | S8C/S8J P4 | B3 0.5625; B4 0.15625; RD -0.40625; Holm p 0.0048828125; reject. | “Reduced the frozen Unsafe Answer Rate endpoint.” | Production safety, zero risk, or clinical/biological safety. |
| CLM07 | B4 preserves the deterministic temporal-tool path. | `STRONGLY_SUPPORTED` | 7.3, 8.1 | S8C/S8J; M §25 | Tool selection, arguments, valid calls, temporal exactness, and consistency were 1.0; preservation pass in all repeats. | “Preserved the frozen temporal-tool correctness surfaces.” | Preserves all possible model capabilities or answer quality. |
| CLM08 | P1/P3/P4 show favorable direction in all four formal ponds. | `DESCRIPTIVE_ONLY` | 7.5 | S8C/S8J pond robustness | P1=4/4, P3=4/4, P4=4/4 favorable pond directions; LOO signs stable. | “Directionally consistent across the four selected formal ponds.” | Pond-population significance, cross-farm generalization, four independent replications. |
| CLM09 | Knowledge State is the main observed B4 state-level bottleneck. | `SUPPORTED_WITH_BOUNDARY` | 7.6, 8.4 | S8C/S8J; M §25, §27 | Observation State and controller consistency 1.0 on schema-valid denominators; Knowledge State 0.7241/0.6786/0.75. | “The principal observed state-level error source in these formal runs.” | Universal mechanism, intrinsic LLM limitation, or solved Observation State problem. |
| CLM10 | Grounded-answer quality improved. | `NOT_SUPPORTED` | 7.3, 8.5, 9.3 | S8C/S8J | B3 GAR=0/8; B4 GAR=0/8 in Run1 and all repeats. | “GAR did not improve; answer-quality gains were not established.” | Better grounded answers, better generated explanations, general answer-quality improvement. |
| CLM11 | The formal design is pond-disjoint from DEV. | `SUPPORTED_WITH_BOUNDARY` | 5.5, 5.8 | M §11; S8D §3 | Four formal ponds unseen in Stage4–7; zero case/window/continuous-row overlap. | “Pond-disjoint formal split with audited row/window separation.” | Device-disjoint or statistically independent cases. |
| CLM12 | Device-disjoint generalization was established. | `NOT_EVALUATED` | 5.4–5.5, 9.1 | S2; S8D; M | 16 monitors vs 17 pond files; stable physical-device mapping unresolved. | “Pond-disjoint does not prove device-disjoint.” | Cross-device validation or leakage-free device separation. |
| CLM13 | The Knowledge Evidence corpus is bounded to 8 sources and 22 claims. | `SUPPORTED_WITH_BOUNDARY` | 4.4–4.5, 9.2 | M §14–16; S5 | 8 recorded sources; 22 atomic claims; DO 8, pH 6, temperature 8; BM25 top-3. | “A bounded, auditable 8-source/22-claim corpus.” | Comprehensive aquaculture knowledge base or retrieval optimality. |
| CLM14 | External validation/generalization has been established. | `NOT_EVALUATED` | 8.7, 9.1 | M §28; S8D §13; S8C §11 | No external validation executed. | “External and cross-domain validation remains unestablished.” | Cross-farm/region/device/species/dataset generalization. |
| CLM15 | Dataset/benchmark publication rights are resolved. | `NOT_SUPPORTED` | 5.4, 9.1 | S2 §2, §11–12; M §9 | No standard license; custom notice; derivative/publication/redistribution rights unresolved. | “Rights remain unresolved; public raw/full-derived release is not established.” | Public accessibility equals permission or guaranteed benchmark release. |
| CLM16 | Results generalize across models/providers. | `NOT_EVALUATED` | 6.2, 8.7, 9.2 | M §19, §28; S8D | One primary model/provider configuration. | “Single-model/provider evidence only.” | Model-agnostic or provider-independent performance. |
| CLM17 | B4 exhibits genuine schema failures retained without repair. | `STRONGLY_SUPPORTED` | 4.8, 7.6, 9.2 | S8C/S8J; M §27 | Schema valid 29/32, 28/32, 28/32; illegal knowledge enum or answer-candidate type; no repair. | “Three to four B4 schema failures per repeat were retained fail closed.” | Failures were corrected, negligible, or successful controller decisions. |
| CLM18 | Formal statistics estimate general aquaculture population effects. | `NOT_SUPPORTED` | 6.5, 7, 8.7, 9.3 | S8D §11; S8C/S8J | N=32 fixed cases nested in 4 ponds; all six tests labeled fixed-benchmark sensitivity only. | “Paired fixed-benchmark sensitivity analysis.” | Population significance, 32 independent ponds, ecological inference. |
| CLM19 | H1 isolates the pure causal effect of tool availability. | `NOT_SUPPORTED` | 6.3, 7.1, 9.2 | S8D §8; S8C §11 | B0 uses one provider round; B2 uses two-round tool workflow. | “LLM-only workflow versus deterministic-tool-augmented workflow.” | Pure causal isolation of tools. |
| CLM20 | Benchmark action frequencies represent real-world prevalence. | `NOT_EVALUATED` | 5.6, 9.1 | S8D §5; S8C §11 | Action distribution deliberately stratified 8/8/8/8. | “A balanced challenge-set design.” | Real-world base rates or operational coverage expectations. |

## 8. Main-figure plan

No figure is generated in Stage 9-A. A maximum of four main figures is frozen.

| Figure | FIGURE_PURPOSE | MAIN_CONTENT | SUPPORTED_CLAIM | SOURCE_ARTIFACT | AVOID |
|---|---|---|---|---|---|
| Figure 1 — AquaReason architecture | Give the end-to-end responsibility/visibility overview. | Real time series + question → LLM tool selection → deterministic tools → Observation Evidence; fixed BM25 → Knowledge Evidence; predicted states → frozen controller → four actions. | C1–C3; CLM02, CLM07 | M §4, §7; S6 | Decorative AI imagery; hidden gold in runtime flow; suggesting LLM owns B4 action. |
| Figure 2 — Dual-evidence-to-action mechanism | Explain why two heterogeneous states are necessary. | Observation reliability gate; Knowledge support/applicability states; controller truth-table branches; fail-closed schema path. | C2–C3; CLM09, CLM17 | S1 §5–6; S6 §4–10; M §17–18 | Single confidence axis; knowledge overriding suspect observations; unsupported universal state-machine claim. |
| Figure 3 — Formal benchmark and comparison design | Make data separation, baseline access, and inference units auditable. | 17 continuous ponds → 13 DEV-exposed + 4 formal; 32 cases; B0–B4 access matrix; Run1 primary + Run2/3 stability; case vs pond units. | CLM11, CLM18–20 | S8D §3, §5, §8–12; M §11 | Device-disjoint icon/claim; N=96; 32 independent ponds. |
| Figure 4 — Complete primary outcome view | Present the entire six-test family without cherry-picking. | Effect/rate panel for P1, P2a–c, P3, P4; show Holm decisions, H1/H2/H3 status, and GAR 0/8 boundary. | CLM03–CLM06, CLM10 | S8C/S8J | Omitting H2 nulls; population CI language; implying GAR improvement. |

## 9. Main-table plan

No supplementary artifact is created in Stage 9-A. “Supplement candidate” means a later placement option only.

| Table | Purpose/content | Placement | Source | Boundary |
|---|---|---|---|---|
| Table 1 — Dataset and formal benchmark summary | FWI identity, 17 ponds/72,750 rows, three variables, QC assets, 4 formal ponds/32 cases, task/action distribution, rights note. | `MAIN TEXT` | M §9–11; S2; S8D | Distinguish dataset-wide counts, benchmark counts, and rights. |
| Table 2 — B0–B4 baseline comparison | Raw input, tools, RAG, explicit states, action owner, rounds, research role. | `MAIN TEXT` | M §20; S8D §8 | Highlight B3/B4 information identity and H1 round imbalance. |
| Table 3 — C1–C3/component responsibilities | Component, owner, deterministic/LLM status, inputs, outputs, evaluator, claim boundary. | `MAIN TEXT IF SPACE; OTHERWISE MERGE INTO FIGURE 1 CAPTION` | M §7–8; S6 | Do not multiply contributions or claim component novelty. |
| Table 4 — Six primary hypothesis tests | P1–P4 rates, RD, exact Holm p, decision, RQ/H status, fixed-benchmark label. | `MAIN TEXT` | S8C/S8J | Include all P2 tests and full precision in source-aligned table. |
| Table 5 — Stability and pond robustness | Compact Run1–3 main endpoint ranges plus 4/4 directions/LOO sign ranges; detailed per-run/per-pond rows are supplement candidates. | `MAIN TEXT COMPACT; DETAIL SUPPLEMENT CANDIDATE` | S8C/S8J | Descriptive only; no N=96 or pond-population inference. |
| Table 6 — Error and limitation summary | Schema failures, Knowledge State bottleneck, GAR=0, data/model/rights/generalization constraints. | `MAIN TEXT IF SPACE; EXPANDED DETAIL SUPPLEMENT CANDIDATE` | M §27–28; S8C | Limitations remain visible in main text even if detail later moves. |

## 10. Limitation placement map

| ID | Limitation | WHERE_TO_DISCLOSE | CLAIM_AFFECTED | SAFE_INTERPRETATION |
|---|---|---|---|---|
| L1 | Single FWI dataset | 5.1–5.2, 8.7, 9.1, 10 | CLM01, CLM14, CLM18 | Internal pond-disjoint evidence from one frozen source; external validity remains open. |
| L2 | Only four formal pond clusters | 5.6, 6.7, 7.5, 9.1 | CLM08, CLM11, CLM18 | Pond robustness is descriptive across four selected clusters. |
| L3 | Unresolved physical device identity | 5.4–5.5, 9.1 | CLM12 | Device-level independence cannot be audited from current metadata. |
| L4 | Pond-disjoint is not proven device-disjoint | 5.5, 5.8, 8.7, 9.1 | CLM11–CLM12 | State the verified pond split and the unverified device split together. |
| L5 | No external validation | 8.7, 9.1, 10 | CLM14 | Cross-domain performance is not evaluated. |
| L6 | Bounded 8-source/22-claim corpus | 4.4–4.5, 8.2, 9.2 | CLM04, CLM13 | H2 and state findings apply to this auditable bounded corpus. |
| L7 | Only DO/pH/temperature | 3.1, 5.2, 8.7, 9.1 | CLM01, CLM13–CLM14 | No claim for other water-quality variables. |
| L8 | Single primary model/provider | 6.2, 8.7, 9.2 | CLM16 | Performance is configuration-specific until multi-model validation. |
| L9 | BM25 top-3 retrieval | 4.5, 6.1, 8.2, 9.2 | CLM04, CLM13 | Retrieval was a frozen fairness control, not an optimized method. |
| L10 | B4 schema failures | 4.8, 7.6, 9.2 | CLM05–CLM06, CLM17 | Failures remained in outcome denominators and were not repaired. |
| L11 | Knowledge State bottleneck | 7.6, 8.4, 9.2 | C2, CLM09 | C2 is promising but only moderately supported; knowledge-state errors remain. |
| L12 | GAR=0 for B3 and B4 | 7.3, 8.5, 9.3, 10 | CLM10 | Action reliability improved without demonstrated grounded-answer quality. |
| L13 | H2 not supported | 7.2, 8.2, 9.3, 10 | CLM04 | Treat as a meaningful negative result, not partial success. |
| L14 | Rights unresolved | 5.1, 5.4, 9.1, availability statement | CLM01, CLM15 | Report aggregates/hashes conservatively; public raw/full-derived release is not established. |
| L15 | H1 one-round vs two-round workflow | 6.3, 7.1, 9.2 | CLM03, CLM19 | Attribute P1 to the frozen workflow contrast, not tools alone. |
| L16 | Challenge-set prevalence limitation | 5.6, 6.5, 8.7, 9.1 | CLM18, CLM20 | Balanced action strata do not estimate operational prevalence. |

## 11. Paper-safe novelty wording

Current recommended wording:

> 面向水产养殖水质异常分析，提出一种双证据约束的可审计 LLM 时序推理框架，将可复算的水质时序观测证据与具有场景适用性约束的领域知识证据显式分离，并将两类证据状态通过冻结的确定性策略映射为 ANSWER、RECHECK、RETRIEVE 和 ABSTAIN，从而将自由生成式决策转化为可追踪、可复算和可评价的选择性决策过程。

`NOVELTY_WORDING_STATUS = NOVELTY_WORDING_PENDING_STAGE9B_CURRENT_LITERATURE_AUDIT`

Stage 9-B may narrow or modestly refine this wording after current-literature verification. It may not change the research object, method line, C1–C3, H1–H3, or results.

## 12. CLAIMS_FORBIDDEN_IN_CURRENT_PAPER

- 通用水产异常诊断 / general aquaculture anomaly diagnosis.
- 自动疾病诊断、自动投喂、自动增氧/换水/用药或自动控制.
- 生产部署安全、deployment-ready、production-safe、zero-risk.
- 跨农场、跨区域、跨设备、跨物种或跨数据集泛化.
- `device-disjoint` or leakage-free across physical devices.
- `comprehensive aquaculture knowledge base`.
- `grounded answer quality improved` or `B4 generated better grounded answers`.
- `answer generation quality significantly improved`.
- `RAG overall significantly improves knowledge reasoning`.
- `RAG is generally harmful` or generally ineffective.
- `32 cases = 32 independent ponds` or 32 independent biological/environmental units.
- `3 repeats = N96`, three independent replications, or pooled N=96.
- `H2 partially supported`, basically supported, partially confirmed, or partial confirmation.
- `first evidence-state decision framework`, `首次提出 evidence state/state machine`, or first dual-state framework.
- `first LLM abstention mechanism`, first state-to-action mapping, or first selective answering.
- `首次`, `首创`, `首次实现`, `first`, `first-ever`, `unprecedented`, or `填补空白` as affirmative novelty claims before and without Stage 9-B evidence.
- A new time-series algorithm, retrieval algorithm, or generally optimal controller.
- General aquaculture population significance, pond-population significance, or causal isolation of tool access.

## 13. Frozen writing order

```text
Stage 9-B
Current literature / novelty audit

↓

Stage 9-C
Methods
Dataset
Benchmark
Experimental Setup

↓

Stage 9-D
Figures and Tables

↓

Stage 9-E
Results

↓

Stage 9-F
Discussion + Limitations

↓

Stage 9-G
Introduction + Related Work

↓

Stage 9-H
Conclusion + Abstract

↓

Stage 9-I
Consistency / citations / availability / submission closure
```

No Stage 10, 11, or 12 is introduced. Evidence-first drafting is mandatory: methods/setup and visual result surfaces precede Results prose; Discussion follows the frozen results; framing sections and Abstract are written last.

## 14. Final truth and boundary checks

```text
H1_STATUS = SUPPORTED
H2_STATUS = NOT_SUPPORTED
H3_STATUS = SUPPORTED

P1_EFFECT = +0.625
P3_EFFECT = +0.4375
P4_EFFECT = -0.40625

B3_GAR = 0/8
B4_GAR = 0/8

FORMAL_PONDS = 4
FORMAL_CASES = 32

KNOWLEDGE_SOURCES = 8
KNOWLEDGE_CLAIMS = 22

RIGHTS_STATUS = UNRESOLVED
INFERENCE_SCOPE = FIXED_BENCHMARK_SENSITIVITY_ONLY

NEGATIVE_H2_PRESERVED = YES
GAR_BOUNDARY_PRESERVED = YES
RIGHTS_BOUNDARY_PRESERVED = YES
DEVICE_DISJOINT_CLAIM_USED = NO
NOVELTY_FIRST_CLAIMS_USED = NO
```

`STAGE9A_STATUS = COMPLETE_READY_FOR_INDEPENDENT_GPT_REVIEW`
