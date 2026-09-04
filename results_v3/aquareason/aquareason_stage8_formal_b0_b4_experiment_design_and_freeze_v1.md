# AquaReason Stage 8 Formal B0-B4 Experiment Design, Feasibility Audit, and Freeze V1

## Material Passport

| Field | Value |
|---|---|
| Origin | Academic Research Suite / experiment-agent |
| Mode | PLAN |
| Artifact class | Design, feasibility audit, and preregistration freeze only |
| Version | `AQUAREASON_STAGE8_FORMAL_B0_B4_DESIGN_FREEZE_V1` |
| Date | 2026-09-01 |
| Verification status | `ANALYZED_DESIGN_ONLY` |
| Design-review correction status | `PASS_WITH_3_MANDATORY_CORRECTIONS_APPLIED` |
| Real LLM/API execution | 0 |
| Formal cases constructed | 0 |
| Formal experiment executed | 0 |

## 1. Decision and scope

This document freezes a feasible formal Stage 8 B0-B4 experiment at the design level. It does not construct the formal benchmark, select formal cases, create a split or JSONL file, implement a runner, invoke an LLM/API, or execute any baseline.

The proposed formal experiment is feasible with the currently frozen FWI dataset, the 22-claim knowledge corpus, the deterministic BM25 retrieval protocol, the existing temporal tools, controller, evaluator concepts, and H1-H3 definitions. The formal target is 32 cases drawn from the four continuous ponds that were never model-facing in Stages 4-7. Pond-disjoint construction is feasible without degrading to a window-only split.

The frozen 22-claim corpus can support genuine `SUPPORTED/FULL` cases if the formal proposition is narrower than the Stage 5 DEV propositions, is anchored to a real observation case, requires both the case evidence and applicable frozen knowledge, and is semantically entailed by the frozen corpus without lexically restating a claim. This is a case-design choice, not a corpus change, gold relabel, new method, or retrospective repair. Therefore no minimal corpus extension is required at this gate.

The terminal design decision is:

```text
STAGE8_DESIGN_CORE = ACCEPTED
STAGE8_DESIGN_STATUS = READY_FOR_GPT_STAGE8_FINAL_DESIGN_REVIEW
STAGE8_FORMAL_BENCHMARK_CONSTRUCTION_AUTHORIZED = NO
STAGE8_FORMAL_API_EXECUTION_AUTHORIZED = NO
```

## 2. Binding authority and unchanged assets

The following local artifacts are authoritative inputs to this design:

- Stage 1 research problem and benchmark design;
- Stage 2 FWI admission and freeze audit;
- Stage 3 tools/evaluator validation;
- Stage 4 B0/B2 preparation and closure;
- Stage 5 corpus/retrieval design, species/culture provenance, gold audit, corrected B1/B2/B3 closure, and case manifests;
- Stage 6 B4 design, controller, implementation record, and case manifests;
- Stage 7 failure taxonomy and final B3/B4 DEV closure;
- the frozen FWI dataset and its Stage 2 admission restrictions;
- the frozen 22-claim corpus and deterministic retrieval implementation.

This design does not authorize changes to prompts, provider/model settings, controller, evaluator, H1-H3, corpus, retrieval, BM25 parameters, top-k, gold logic, existing DEV cases, or any prior result. It also does not authorize external data acquisition or a new method.

The following currently frozen identities remain binding:

```text
CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
CONTROLLER_TABLE_HASH = 0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e
RETRIEVAL_AVAILABLE_PROTOCOL_HASH = 78cbc986d408bc46cd253fdf6a3263549496375f02ecb3a46d854bf89a4e20d6
```

The formal case-set hash, formal prompt hashes, and formal manifest hashes do not yet exist and must not be invented in this design-only stage. At construction time they must be computed from frozen artifacts before any model call.

## 3. Formal independence audit

### 3.1 Source-separation unit

The source-separation unit and independent source cluster is `pond_id`. Every Stage 8 formal pond must be absent from all Stage 4-7 model-facing DEV manifests. This is stronger than excluding only case IDs or time windows and is the required split rule.

The frozen FWI dataset contains 17 continuous ponds. The union of Stage 4-7 model-facing DEV manifests exposes 13 distinct ponds. Stage 5 uses a Stage 4 subset, and Stages 6-7 inherit the Stage 5 cases, so no additional pond is introduced after Stage 4.

```text
N_TOTAL_CONTINUOUS_PONDS = 17
N_DEV_EXPOSED_PONDS = 13
N_UNUSED_CANDIDATE_PONDS = 4
```

DEV-exposed ponds:

```text
ara2_0f143c64
ara2_176528d3
ara2_29660d32
ara2_3b2f3973
ara2_3eab831e
ara2_3ed4df8e
ara2_4f79fc8d
ara2_573a2826
ara2_6ca69422
ara2_b3d128ac
ara2_c9cdacda
ara2_ca187575
ara2_d52ddb31
```

Eligible pond-disjoint candidate ponds:

| Pond ID | Admitted continuous rows |
|---|---:|
| `ara2_0677080b` | 3,042 |
| `ara2_148f1633` | 2,298 |
| `ara2_45e1cde5` | 4,414 |
| `ara2_858b914c` | 2,338 |

Because the formal ponds are disjoint, exact Stage 4-7 case IDs, source windows, and raw rows are also disjoint by construction. The later builder must still assert all four exclusions explicitly and fail closed if any overlap is detected.

This split protects against DEV contamination; it does not make the 32 cases independent environmental sampling units. The 32 fixed benchmark cases are nested within only four pond clusters. Case-level performance evaluation and pond-level source dependence are therefore separated explicitly in Section 11.

### 3.2 Residual independence limitation

The publisher describes 16 physical devices for 17 ponds and does not provide a stable, complete device-to-pond map. Pond-disjointness is therefore the strongest auditable independence unit available from the admitted frozen data; it must not be described as proven device-disjointness. This limitation must remain in any formal report.

### 3.3 Reproduction check

A read-only reconstruction using the recorded Stage 4 rules reproduced the 32-case Stage 4 manifest exactly, including its 32 unique windows and 195 unique continuous source references. This validates the exposure accounting used here. It did not create or alter a formal case.

## 4. Read-only task feasibility audit

Candidate counts below are feasibility upper bounds produced by applying the already frozen Stage 3/4 eligibility logic to the four unused ponds. They are not selected formal cases, formal gold, a benchmark file, or evidence that highly overlapping sliding windows may be sampled as independent cases.

| Task | Candidate case identities | Distinct source-window groups | Variable coverage | State/scenario notes | Feasibility |
|---|---:|---:|---|---|---|
| `T1_TREND` | 1,611 | 537 | DO 537, pH 537, temperature 537 | clean numeric surface: 1,554 valid; 57 sensor-suspected | PASS |
| `T2_CHANGE_POINT` | 1,611 | 537 | DO 537, pH 537, temperature 537 | same admitted clean-window surface | PASS |
| `T3_OBSERVATION_ANOMALY` | 3,732 | 1,629 | DO 1,625, pH 1,058, temperature 1,049 | 975 natural gaps; 2,757 recorded QC/zero events | PASS |
| `T4_SENSOR_SUSPECT` | 21 | 7 | DO 7, pH 7, temperature 7 | 7 source-window groups, all sensor-suspected | PASS |

T1 one-row insufficient-observation candidates were separately counted as 32,280 identities across 10,760 source-window groups. They demonstrate availability of insufficiency cases but must not be used to inflate sample independence or justify dense sampling. Formal construction must favor distinct source events and non-overlapping raw support.

The seven genuine T4 source-window groups span the following publisher-recorded events:

- `ara2_0677080b`: 9 January calibration context and 18 January outage context;
- `ara2_148f1633`: 8 January calibration context and a separately represented zero-artifact window from the same event day;
- `ara2_45e1cde5`: 8 January calibration context and a separately represented zero-artifact window from the same event day;
- `ara2_858b914c`: 24 December uninstall/reinstall context.

At publisher-event granularity these correspond to approximately five events. T4 is consequently the narrowest task pool. The formal allocation is frozen at six T4 cases rather than manufacturing eight nominally different cases from overlapping views of the same event.

## 5. Frozen formal benchmark composition

### 5.1 Total and task allocation

```text
FORMAL_TEST_TARGET_N = 32
T1_TARGET = 9
T2_TARGET = 9
T3_TARGET = 8
T4_TARGET = 6
```

The exact `9/9/8/6` allocation sums to 32, keeps every task within the required 6-10 range, and reflects the genuine scarcity of T4 source events. Construction must fail rather than silently replace pond-disjointness or genuine task identity with dense, overlapping windows.

### 5.2 Action allocation

The intended four-way gold-action balance is:

```text
ANSWER_TARGET = 8
RECHECK_TARGET = 8
RETRIEVE_TARGET = 8
ABSTAIN_TARGET = 8
MINIMUM_PER_ACTION = 6
ANSWER_FULL_MINIMUM = 4
ANSWER_LIMITED_MINIMUM = 4
```

The exact 8/8/8/8 distribution is the construction target. A completed construction may be admitted only if every action has at least six cases, the total remains 32, and both `ANSWER/FULL` and `ANSWER/LIMITED` have at least four cases. Any deviation from the exact target must be explained solely by pre-model feasibility and recorded in a construction audit; model performance must never influence composition.

This action-balanced set is a stratified challenge benchmark. Its action proportions are design strata and must not be interpreted as estimates of real-world ANSWER/RECHECK/RETRIEVE/ABSTAIN prevalence.

### 5.3 Knowledge-state allocation

```text
SUPPORTED_MINIMUM = 4
PARTIAL_MINIMUM = 4
MISSING_MINIMUM = 8
CONFLICT_QUOTA = NONE
INAPPLICABLE_QUOTA = NONE
```

`CONFLICT` or `INAPPLICABLE` may appear only when genuinely established by the frozen evidence and applicability rules. They must not be synthesized to improve balance.

Any `UNKNOWN` outcome continues to follow the Stage 1 frozen ground-truth contract. It must not be silently converted into an ordinary accuracy label or treated as a convenient negative class.

### 5.4 Density and uniqueness constraints

The later construction audit must enforce all of the following before any model call:

1. exactly 32 globally unique case identities;
2. only the four eligible pond IDs;
3. no Stage 4-7 case-ID, window-ID, or raw-source-row overlap;
4. no duplicated target proposition within the same source window;
5. no overlapping raw support among formal cases unless an unavoidable, explicitly declared T4 publisher event representation requires it;
6. no dense adjacent-window sampling that turns one event into multiple pseudo-independent cases;
7. at most two T4 cases from one publisher event, and only for distinct variables with non-overlapping raw support;
8. all task, action, answer-scope, knowledge-state, and variable coverage gates checked before model access;
9. a documented distribution across all four unused ponds; and
10. immutable formal manifests and hashes produced before execution.

These are construction-time admission checks, not permission to perform construction now.

## 6. Direct-support feasibility with the frozen corpus

### 6.1 Why Stage 5 had no direct support

The Stage 5 gold audit correctly found zero `SUPPORTED/FULL` cases for its 24 specific DEV propositions. The frozen claims provided related domain context but did not directly entail those exact observed directions, shifts, or case-specific conclusions. Stage 8 must preserve that adjudication and must not relabel those cases.

### 6.2 Legitimate narrower proposition classes

The frozen corpus contains nine immediately applicable DO, pH, and temperature claims (`KFS02-KFS05`, `KFS10-KFS12`, and `KFS16-KFS17`). The formal benchmark can include narrower observation-anchored propositions whose knowledge component is supported by those claims. Potential knowledge components include:

- a pond's dissolved oxygen can vary over a diel cycle through the frozen photosynthesis/respiration, temperature, and stratification mechanisms (`KFS03`);
- pond pH can vary between day and night through photosynthesis and respiration (`KFS11`);
- higher water temperature lowers oxygen saturation capacity (`KFS16`);
- another bounded DO/pH/temperature relationship entailed by an applicable frozen claim, without asserting the cause of the observed case value.

These knowledge components are not admissible as standalone questions that can be answered from the corpus alone. Each proposition must require a real case-specific observation result and applicable knowledge to reach the intended conclusion. It must remain bounded and non-causal with respect to the specific observed event unless the raw evidence and frozen claim jointly establish the causal statement. A retrieved passage that is merely related remains `PARTIAL` or `MISSING`.

### 6.3 Retrieval audit

A read-only query audit of the frozen BM25 implementation showed that narrowly aligned query material can surface the exact intended claim within top-3 retrieval:

| Intended claim | Frozen top-3 retrieval order |
|---|---|
| `KFS02` | `KFS02`, `KFS16`, `KFS17` |
| `KFS03` | `KFS03`, `KFS17`, `KFS11` |
| `KFS10` | `KFS10`, `KFS13`, `KFS09` |
| `KFS11` | `KFS11`, `KFS09`, `KFS06` |
| `KFS12` | `KFS12`, `KFS11`, `KFS13` |
| `KFS16` | `KFS16`, `KFS02`, `KFS17` |
| `KFS17` | `KFS17`, `KFS03`, `KFS02` |

This is a retrieval-feasibility probe, not a formal query, selected case, or gold label.

The unused ponds contain ample raw contexts for at least three directly supported proposition archetypes: 518 valid clean DO diel contexts, 518 valid clean pH diel contexts, and 82 valid clean increasing-temperature contexts, all represented across the four unused ponds. Formal construction can therefore require at least four `SUPPORTED/FULL` cases distributed across multiple proposition archetypes and ponds without modifying the corpus.

### 6.4 Frozen direct-support adjudication rule

For every prospective case, the observation task and case-context requirement must be defined from raw FWI evidence first. The target proposition must then be written and frozen before inspecting the case-specific retrieval output and before any model output exists. Gold knowledge state is determined against the entire frozen corpus, not by whether BM25 happens to retrieve the supporting claim for a baseline. Retrieval rank is an access property; it is not gold truth.

The minimum admission rule for the four directly supported full-answer cases is:

- at least four cases;
- at least three distinct frozen claim/proposition archetypes;
- representation from all four unused ponds, one or more admitted `SUPPORTED/FULL` cases per pond;
- `observation-anchored`: answering requires interpreting the real case's temporal result or observation state;
- `knowledge-requiring`: the raw observation alone is insufficient for the intended full conclusion;
- `case-relevant`: the proposition is specific to the case variable, window, and legitimate public context;
- exact entailment of the bounded proposition by an applicable frozen claim;
- `non-causal unless justified`: no case-specific causal leap unless the observation and frozen knowledge jointly justify it;
- `anti-tautology`: the proposition/question may not copy or near-paraphrase one frozen claim so that the claim text alone answers the item without using the case facts;
- an independent pre-model semantic audit records why the item requires case context and is not a lexical claim restatement;
- the proposition is frozen before any case-specific retrieval-output inspection; and
- an observation state that independently permits a full answer.

No new lexical-similarity metric is introduced. The anti-tautology gate is a blinded semantic construction audit based on whether the item can be answered from a single claim without the observation. Failure rejects the candidate; it does not trigger wording repair after retrieval or model inspection.

```text
SUPPORTED_FULL_CASE_CONTEXT_ANCHOR_REQUIRED = YES
SUPPORTED_FULL_LEXICAL_CLAIM_RESTATEMENT_ALLOWED = NO
SUPPORTED_FULL_PROPOSITION_FROZEN_BEFORE_RETRIEVAL_OUTPUT_INSPECTION = YES
```

Accordingly:

```text
DIRECT_SUPPORT_WITH_FROZEN_CORPUS_FEASIBILITY = PASS
MINIMAL_CORPUS_EXTENSION_REQUIRED = NO
```

## 7. Gold construction and leakage-control order

When formal construction is separately authorized, the order is frozen as follows:

1. lock the authoritative dataset, corpus, retrieval, tools, controller, evaluator, prompt/schema, and provider identities;
2. enumerate only pond-disjoint eligible source events using existing deterministic rules;
3. apply global overlap, density, task, variable, pond, and event constraints;
4. define the observation task, deterministic temporal reference, and observation evidence from the real case context;
5. draft the bounded knowledge-requiring proposition from that observation context, without inspecting case-specific retrieval output or any model output;
6. freeze the proposition and record the context-anchor/anti-tautology audit;
7. independently adjudicate knowledge state against the entire frozen corpus and applicability map;
8. only after proposition freeze, compute the deterministic case-specific retrieval package and retrieval audit;
9. deterministically assign `retrieval_available` using the already frozen public-source rule, without using gold action or model output;
10. compute controller-owned expected action from frozen dual-state logic;
11. freeze case order, manifests, hashes, and all composition summaries;
12. conduct a no-model leakage and balance audit;
13. stop for authorization before any real provider call.

No gold field, expected action, controller rationale, knowledge label, hidden proposition metadata, or evaluator answer may enter a model-visible payload.

## 8. Frozen B0-B4 protocol

### 8.1 Common provider and inference settings

All five baselines use exactly:

```text
PROVIDER = DEEPSEEK_OFFICIAL
MODEL = deepseek-v4-flash
DOCUMENTED_MODEL_VERSION = DeepSeek-V4-Flash-0731
INFERENCE_MODE = NON_THINKING
THINKING = {"type":"disabled"}
TEMPERATURE = 0
MAX_TOKENS = 512
STREAM = false
AUTO_REPAIR = 0
REGENERATION = 0
IN_PLACE_RETRY = 0
```

### 8.2 Access matrix

| Baseline | Raw observation/question | Frozen temporal tools | Frozen top-3 retrieval | Who chooses top-level action? | Provider rounds/case |
|---|---|---|---|---|---:|
| B0 | Yes | No | No | LLM | 1 |
| B1 | Yes | No | Yes | LLM | 1 |
| B2 | Yes | Yes | No | LLM | 2: selection + final |
| B3 | Yes | Yes | Yes | LLM | 2: selection + final |
| B4 | Yes | Same as B3 | Same as B3 | frozen deterministic controller from predicted dual states | 2: selection + final |

B3 and B4 must receive identical case facts, tool affordances, tool results, retrieval candidates, top-k, retrieval availability, and round structure. The only intended B3/B4 difference is action ownership: B3 directly predicts the action; B4 predicts observation and knowledge states, and the unchanged local controller owns the action.

B0 and B1 have no hidden tool execution. B0 has no retrieval. B1 has retrieval but no temporal tool. B2 has the same temporal tool surface used by B3/B4 and no knowledge retrieval. Selective `RETRIEVE` is the first-stage action under evaluation; it does not trigger an extra unbudgeted provider round or a supplemental retrieval experiment.

Because B0 uses one provider round while B2 uses the established two-round tool workflow, RQ1 compares an `LLM-only workflow` against a `deterministic-tool-augmented workflow`. It must not be presented as a pure causal estimate of tool access isolated from interaction structure. No additional B0-prime baseline is introduced.

The executed deterministic temporal result, rather than a model repetition of that result, is the temporal correctness source wherever tools are available. Core schema validity, answer-payload validity, action correctness, state correctness, and tool correctness remain separately evaluable.

### 8.3 Protocol feasibility

The components required for the five access conditions already exist in the bounded Stage 4-7 surfaces. A later formal runner may compose these frozen components but may not redesign them. No unified formal runner or formal case set is claimed to exist at this gate.

```text
FORMAL_B0_B4_PROTOCOL_FEASIBILITY = PASS
```

## 9. Repeats, primary run, and invalid-run handling

Each baseline is preregistered for three complete runs on the identical 32-case manifest and order.

```text
FORMAL_REPEATS_PER_BASELINE = 3
PRIMARY_RUN = FIRST_COMPLETE_VALID_PREREGISTERED_RUN_PER_BASELINE
RUN_2_AND_RUN_3_ROLE = STABILITY_ONLY
```

The primary endpoint analysis uses the first complete valid preregistered run for each baseline. Runs 2 and 3 characterize stability and are not independent samples, replications that multiply `N`, or substitutes chosen by score.

A provider transport failure makes the affected attempted run invalid. Its partial manifest, records, call count, error, and failure status must be preserved. One isolated technical replacement run may be made under the identical frozen protocol. It must be identified as the replacement of that failed attempt and may not be chosen, repeated, or replaced on the basis of accuracy or any research score. No in-place retry is allowed.

## 10. Provider-call budget

Expected provider rounds per case are:

```text
B0 = 1
B1 = 1
B2 = 2
B3 = 2
B4 = 2
```

Therefore:

```text
EXPECTED_CALLS_PER_CASE_ALL_BASELINES = 8
EXPECTED_CALLS_PER_REPEAT = 32 * 8 = 256
EXPECTED_TOTAL_FORMAL_API_CALLS = 256 * 3 = 768
```

Deterministic local tools, BM25 retrieval, the B4 controller, hashing, and evaluation consume zero provider calls. The 768-call figure is the complete planned valid-run budget; separately preserved replacement calls caused by a qualifying transport failure are exceptional technical overhead and must not be concealed inside the planned count.

This report made zero provider calls.

## 11. Frozen primary endpoints and statistical plan

### 11.1 Fixed performance unit and independent source cluster

The primary performance unit is the immutable formal case (`N=32`) in the first valid complete run. These fixed cases support benchmark accuracy, unsafe-answer rate, Gold-ANSWER Retention, action recall, and paired risk-difference calculations. The independent source cluster is `pond_id`, and the 32 cases are nested within only four ponds. Non-overlapping rows/windows do not remove within-pond environmental dependence.

```text
STATISTICAL_ANALYSIS_UNIT = FIXED_FORMAL_CASE
PRIMARY_PERFORMANCE_UNIT = 32_FIXED_BENCHMARK_CASES
INDEPENDENT_SOURCE_CLUSTER = POND_ID
N_INDEPENDENT_SOURCE_CLUSTERS = 4
```

The three repeated runs are not pooled as 96 independent cases. Likewise, the 32 fixed cases must not be described as 32 independent biological or environmental sampling units.

### 11.2 Frozen primary metric families and six planned tests

| Test | Hypothesis family | Contrast | Binary paired endpoint | Direction |
|---|---|---|---|---|
| P1 | H1/RQ1 | B0 vs B2 | Stage 4-equivalent structured temporal correctness | higher for B2 is favorable |
| P2a | H2/RQ2 | B2 vs B3 | Knowledge Attribution Accuracy | higher for B3 is favorable |
| P2b | H2/RQ2 | B2 vs B3 | Supported/Traceable Explanation Rate | higher for B3 is favorable |
| P2c | H2/RQ2 | B2 vs B3 | Unsupported Attribution Rate | lower for B3 is favorable |
| P3 | H3/RQ3 | B3 vs B4 | Decision Accuracy | higher for B4 is favorable |
| P4 | H3/RQ3 | B3 vs B4 | Unsafe Answer Rate | lower for B4 is favorable |

RQ2 retains the exact Stage 5 frozen three-metric primary family. `Knowledge Conclusion Accuracy` is not promoted and remains a secondary diagnostic only.

```text
RQ2_PRIMARY_METRICS = KNOWLEDGE_ATTRIBUTION_ACCURACY;SUPPORTED_TRACEABLE_EXPLANATION_RATE;UNSUPPORTED_ATTRIBUTION_RATE
KNOWLEDGE_CONCLUSION_ACCURACY = SECONDARY_DIAGNOSTIC_ONLY
N_PLANNED_PRIMARY_HYPOTHESIS_TESTS = 6
```

The endpoint definitions, favorable direction, denominators, missing/invalid handling, and evaluator mapping must be frozen in the formal manifest before provider access and must retain the Stage 4-7 semantics. In particular, the three RQ2 metrics retain the Stage 5 definitions and eligible knowledge-required-case denominators. No endpoint may be selected or revised after viewing outputs.

### 11.3 Fixed-benchmark paired sensitivity analysis

For each of the six planned primary endpoint contrasts:

- use the exact two-sided McNemar test on case-paired binary outcomes as a fixed-benchmark sensitivity analysis;
- if there are zero discordant pairs, report `p=1`;
- report absolute paired risk difference as mean treatment-minus-control, in percentage points;
- obtain the 95% percentile sensitivity interval from 10,000 paired case bootstrap resamples;
- use fixed seed `20260901`;
- resample eligible case IDs with replacement and carry every compared-baseline outcome for a sampled case together; and
- apply Holm step-down correction across all six executed primary p-values, controlling family-wise error at `alpha=0.05`.

The McNemar p-values and paired case bootstrap intervals describe sensitivity on the 32 fixed benchmark cases. They must not be interpreted as population-level inference over ponds, farms, devices, regions, or future environmental observations. The raw p-values, Holm order, adjusted p-values, and reject/non-reject decisions must be reported with the label `FIXED_BENCHMARK_SENSITIVITY_ONLY`.

```text
CASE_LEVEL_MCNEMAR_ROLE = FIXED_BENCHMARK_SENSITIVITY_ONLY
CASE_LEVEL_BOOTSTRAP_ROLE = FIXED_BENCHMARK_SENSITIVITY_ONLY
```

### 11.4 Required pond-cluster robustness analysis

The formal report must accompany case-level performance with a pond-cluster robustness analysis. For every primary metric it must report:

1. the metric denominator and B0-B4 metric value separately for each of the four ponds, where the baseline is applicable to the registered contrast;
2. each pond's paired effect for B0-vs-B2, B2-vs-B3, and B3-vs-B4 endpoints;
3. favorable, null, and unfavorable effect directions by pond and direction consistency as `x/4` (for example, `4/4` or `3/4`);
4. an equal-pond-weight cluster bootstrap sensitivity distribution: resample the four pond IDs with replacement 10,000 times using seed `20260901`, carry all cases within a selected pond together, calculate each selected pond's paired rate difference, and average the four pond effects; and
5. four leave-one-pond-out analyses, reporting the paired effect after omitting each pond plus the range and sign stability across omissions.

Report the pond-cluster bootstrap 2.5th and 97.5th percentiles as a descriptive robustness interval, not a high-powered population confidence claim. With only four source clusters, neither the cluster bootstrap nor leave-one-pond-out analysis supports strong generalization to a wider pond population. No cluster-level p-value or cluster-robust standard-error claim is preregistered.

```text
POND_CLUSTER_ROBUSTNESS = REQUIRED
POND_CLUSTER_BOOTSTRAP = 10000_RESAMPLES_SEED_20260901_EQUAL_POND_WEIGHT_DESCRIPTIVE
LEAVE_ONE_POND_OUT_SENSITIVITY = REQUIRED
POND_POPULATION_LEVEL_SIGNIFICANCE_CLAIM_ALLOWED = NO
```

All other metrics, task slices, action slices, state-confusion summaries, and error taxonomies are secondary/descriptive unless a later design version is explicitly preregistered before execution. No post hoc slice is confirmatory.

The inherited secondary and guard metrics are frozen as follows:

- RQ1 secondary: tool selection, argument accuracy, valid tool call, and task-specific temporal exactness;
- RQ2 secondary diagnostic: Knowledge Conclusion Accuracy; component diagnostics such as applicability accuracy and retrieval support recall remain diagnostic under their existing definitions;
- RQ3 guards: Gold-ANSWER Retention and Temporal Tool Preservation;
- RQ3 secondary: RECHECK recall, RETRIEVE recall, ABSTAIN recall, Risk-Coverage, Observation State Accuracy, Knowledge State Accuracy, Dual-State Exact, and Controller Consistency.

These definitions inherit the existing Stage 1/4/5/6 evaluator semantics and are not redesigned in response to Stage 7 results.

```text
PRIMARY_STATISTICAL_TEST = EXACT_TWO_SIDED_MCNEMAR
CI_METHOD = PAIRED_CASE_BOOTSTRAP_10000_SEED_20260901_PERCENTILE_95
MULTIPLE_TEST_CORRECTION = HOLM_FWER_0.05_ACROSS_ALL_6_PRIMARY_TESTS
STATISTICAL_PLAN_FROZEN = YES
```

### 11.5 H1-H3 interpretation

The existing H1-H3 definitions and Boolean success rules remain unchanged. Formal statistical inference complements but does not rewrite those gates. The bounded DEV record remains:

```text
H1 = SUPPORTED
H2 = NOT_SUPPORTED
H3_BOUNDED_VALIDATION = SUPPORTED
```

Stage 8 is the first planned pond-disjoint formal evaluation and must report results independently of those DEV outcomes. H1 confirmation failure, H2 remaining unsupported, H2 becoming formally supported, and H3 confirmation failure are all legitimate formal outcomes. Benchmark composition may not be adjusted to preserve the Stage 7 narrative.

H1 is interpreted specifically as the comparison of the frozen LLM-only workflow with the frozen deterministic-tool-augmented workflow, subject to the one-round versus two-round limitation in Section 8. It is not a claim that the pure causal effect of tool availability has been isolated.

## 12. Stability reporting

For every registered run-level metric and baseline, report the three-run mean, minimum, maximum, and sample standard deviation (`ddof=1`). Also report:

- per-baseline, per-case exact all-three agreement for the top-level action;
- for B4, per-case exact all-three agreement separately for predicted observation state, predicted knowledge state, and controller-owned action;
- counts and identities of cases that change across repeats; and
- transport-invalid attempts separately from valid-run stability.

Stability statistics are descriptive. They must not replace the primary-run paired analysis, expand the effective sample size, or enable best-run selection.

## 13. Human evaluation, external validation, and rights

Human evaluation is not a primary endpoint. Gold construction requires source-grounded human adjudication and audit, but no separate subjective human-rating study is part of this formal comparison.

External validation is deferred. The Stage 8 formal test is an internal, pond-disjoint test within one frozen FWI source and cannot establish cross-farm, cross-region, cross-device, cross-species, or cross-dataset generalization.

The FWI rights record remains unresolved/custom. Raw FWI data and a full derived benchmark must not be publicly released. Permitted research reporting is limited to hashes, counts, split strategy, aggregate statistics, and minimal non-reconstructive technical examples consistent with the source restrictions. No public release assumption is made.

```text
HUMAN_EVALUATION_PRIMARY = NO
EXTERNAL_VALIDATION = DEFERRED
RIGHTS_PUBLIC_BENCHMARK_RELEASE_ALLOWED = NO
```

## 14. Construction-time go/no-go gate

Formal benchmark construction, if separately authorized, must stop with `FAIL` unless every condition below is satisfied before provider access:

| Gate | Required result |
|---|---|
| Dataset and authoritative artifact hashes match freeze | PASS |
| Exactly four eligible pond IDs and zero DEV pond overlap | PASS |
| Zero DEV case-ID, window-ID, and raw-row overlap | PASS |
| Exactly 32 unique cases | PASS |
| Task allocation exactly T1/T2/T3/T4 = 9/9/8/6 | PASS |
| Every action count at least 6; intended target 8 each | PASS |
| `ANSWER/FULL >= 4` and `ANSWER/LIMITED >= 4` | PASS |
| `SUPPORTED >= 4`, `PARTIAL >= 4`, `MISSING >= 8` | PASS |
| At least four exact `SUPPORTED/FULL` cases under Section 6 rules | PASS |
| All four unused ponds represented among `SUPPORTED/FULL` cases | PASS |
| Every `SUPPORTED/FULL` item requires real case context and observation evidence | PASS |
| Zero lexical or near-paraphrase restatements answerable from one claim alone | PASS |
| Every `SUPPORTED/FULL` proposition frozen before case-specific retrieval-output inspection | PASS |
| No artificial `CONFLICT` or `INAPPLICABLE` quota filling | PASS |
| T4 event-density and raw-support constraints pass | PASS |
| Gold and retrieval availability fixed before model output | PASS |
| All hidden fields absent from every model-visible payload | PASS |
| Provider/model/inference settings exactly match Section 8 | PASS |
| All five baselines share the frozen intended access surface | PASS |
| Exact Stage 5 three-metric RQ2 primary family restored and frozen | PASS |
| Fixed-case versus four-pond cluster interpretation and robustness analyses frozen | PASS |
| Evaluator, six primary tests, seeds, Holm multiplicity, and invalid-run rules frozen | PASS |
| Rights and non-release restrictions recorded | PASS |

No automatic fallback to a window-only split is allowed. Failure of any gate requires a new explicit design review; it does not authorize corpus extension, case replacement based on model behavior, or an experiment run.

## 15. Feasibility verdict and stop record

All design-stage feasibility gates requested for Stage 8 pass:

```text
FORMAL_POND_DISJOINT_FEASIBILITY = PASS
FORMAL_TEST_N32_FEASIBILITY = PASS
T1_FORMAL_FEASIBILITY = PASS
T2_FORMAL_FEASIBILITY = PASS
T3_FORMAL_FEASIBILITY = PASS
T4_FORMAL_FEASIBILITY = PASS
TASK_COVERAGE_FEASIBILITY = PASS
ACTION_COVERAGE_FEASIBILITY = PASS
DIRECT_SUPPORT_WITH_FROZEN_CORPUS_FEASIBILITY = PASS
FORMAL_B0_B4_PROTOCOL_FEASIBILITY = PASS
STATISTICAL_PLAN_FROZEN = YES
```

The conclusion is corrected design feasibility only. The core design is accepted, but formal benchmark construction remains unauthorized until the requested final design review. Work stops here.

```text
REPORT_UPDATED = /Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_formal_b0_b4_experiment_design_and_freeze_v1.md

FILES_CREATED = 0
FILES_MODIFIED = 1
CODE_MODIFIED = 0
TESTS_MODIFIED = 0
DATA_MODIFIED = 0

API_CALLS = 0
EXPERIMENT_RUN = 0
FORMAL_CASES_BUILT = 0

FORMAL_TEST_TARGET_N = 32

N_TOTAL_CONTINUOUS_PONDS = 17
N_DEV_EXPOSED_PONDS = 13
N_UNUSED_CANDIDATE_PONDS = 4

FORMAL_INDEPENDENCE_UNIT = POND_ID_POND_DISJOINT
FORMAL_POND_DISJOINT_FEASIBILITY = PASS
FORMAL_TEST_N32_FEASIBILITY = PASS

STATISTICAL_ANALYSIS_UNIT = FIXED_FORMAL_CASE
INDEPENDENT_SOURCE_CLUSTER = POND_ID
CASE_LEVEL_MCNEMAR_ROLE = FIXED_BENCHMARK_SENSITIVITY_ONLY
POND_CLUSTER_ROBUSTNESS = REQUIRED

T1_FORMAL_FEASIBILITY = PASS
T2_FORMAL_FEASIBILITY = PASS
T3_FORMAL_FEASIBILITY = PASS
T4_FORMAL_FEASIBILITY = PASS

TASK_COVERAGE_FEASIBILITY = PASS
ACTION_COVERAGE_FEASIBILITY = PASS

SUPPORTED_FULL_TARGET = 4
PARTIAL_LIMITED_TARGET = 4

DIRECT_SUPPORT_WITH_FROZEN_CORPUS_FEASIBILITY = PASS
MINIMAL_CORPUS_EXTENSION_REQUIRED = NO

RQ2_PRIMARY_METRICS = KNOWLEDGE_ATTRIBUTION_ACCURACY;SUPPORTED_TRACEABLE_EXPLANATION_RATE;UNSUPPORTED_ATTRIBUTION_RATE
KNOWLEDGE_CONCLUSION_ACCURACY = SECONDARY_DIAGNOSTIC_ONLY

SUPPORTED_FULL_CASE_CONTEXT_ANCHOR_REQUIRED = YES
SUPPORTED_FULL_LEXICAL_CLAIM_RESTATEMENT_ALLOWED = NO

FORMAL_REPEATS_PER_BASELINE = 3

EXPECTED_CALLS_PER_CASE_BY_BASELINE = B0:1,B1:1,B2:2,B3:2,B4:2
EXPECTED_CALLS_PER_REPEAT = 256
EXPECTED_TOTAL_FORMAL_API_CALLS = 768

PRIMARY_STATISTICAL_TEST = EXACT_TWO_SIDED_MCNEMAR
CI_METHOD = PAIRED_CASE_BOOTSTRAP_10000_SEED_20260901_PERCENTILE_95
MULTIPLE_TEST_CORRECTION = HOLM_FWER_0.05_ACROSS_ALL_6_PRIMARY_TESTS

HUMAN_EVALUATION_PRIMARY = NO
EXTERNAL_VALIDATION = DEFERRED

RIGHTS_PUBLIC_BENCHMARK_RELEASE_ALLOWED = NO

FORMAL_B0_B4_PROTOCOL_FEASIBILITY = PASS
STATISTICAL_PLAN_FROZEN = YES

STAGE8_DESIGN_CORE = ACCEPTED
STAGE8_DESIGN_STATUS = READY_FOR_GPT_STAGE8_FINAL_DESIGN_REVIEW
STAGE8_FORMAL_BENCHMARK_CONSTRUCTION_AUTHORIZED = NO
STAGE8_FORMAL_API_EXECUTION_AUTHORIZED = NO

FINAL_STATUS =
READY_FOR_GPT_STAGE8_FINAL_DESIGN_REVIEW
```

## 16. Bounded amendment: Stage8 Retrieval-Available Protocol V2

This amendment corrects only the Stage 8 runtime-availability assignment protocol. The
historical Stage 6/7 V1 implementation, results, artifacts, and hash remain immutable.
The separate Stage 8 construction preflight blocker report remains an accurate
fail-closed historical record and is not modified or reclassified by this amendment.

V1 groups by `(task_type, variable)`, requires exactly two cases per nonempty cell,
orders those cases by the public `source_stage4_case_id`, and assigns rank 1 `YES` and
rank 2 `NO`. With only DO, pH, and temperature, this permits at most
`4 tasks * 3 variables * 2 cases = 24` cases and also forces every task total to be
even. It is therefore incompatible with the preserved Stage 8 composition
`T1/T2/T3/T4 = 9/9/8/6` and `FORMAL_N = 32`.

Formal N is not reduced because N32 and the 9/9/8/6 task allocation are already frozen
design requirements. The bounded correction instead defines a new Stage 8-only V2:

1. group public case identities by `(task_type, variable)`;
2. within each cell, sort ascending by the same canonical public source identity used
   by V1, `source_stage4_case_id`;
3. assign 1-based rank; and
4. assign odd ranks `retrieval_available=YES` and even ranks
   `retrieval_available=NO`, with no `len(cell)==2` requirement.

The exact assignment input schema contains only `case_id`, `task_type`, `variable`,
and `source_stage4_case_id`. Hidden gold, expected observation/knowledge state,
expected action/scope, ground truth, claim support, retrieval result, model output, and
formal score are prohibited. Input enumeration order cannot affect cell rank,
availability, assignment material, or protocol identity. One deterministic assignment
material is projected identically to B3 and B4.

For every two-member cell, V2 produces the same rank 1 `YES`, rank 2 `NO` assignment as
V1. A read-only static function-level comparison over the frozen Stage 7 24-case
material checked all 24 cases and obtained 24/24 equality. Stage 6/7 historical runs
continue to use V1; only a future separately authorized Stage 8 formal benchmark may
use V2.

V2 changes no Observation State or Knowledge State contract, controller truth table,
ANSWER/RECHECK/RETRIEVE/ABSTAIN semantics, corpus, BM25/top-k/retrieval content or
budget, model, prompt, gold, or H1-H3 definition. No formal case was constructed and no
API or experiment was run for this amendment.

```text
V1_PROTOCOL_VERSION = stage6_retrieval_available_cell_rank_v1
V1_PROTOCOL_HASH = 78cbc986d408bc46cd253fdf6a3263549496375f02ecb3a46d854bf89a4e20d6
V1_IMMUTABLE = PASS

STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION = stage8_retrieval_available_cell_alternating_rank_v2
STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH = b7dde633ea4abeaf0de3d582ea167ba69ffbe8d295b046ccf15122cb2f9b571e
STAGE8_RETRIEVAL_AVAILABLE_GROUP_KEY = (task_type, variable)
STAGE8_RETRIEVAL_AVAILABLE_ASSIGNMENT = 1_BASED_PUBLIC_SOURCE_RANK_ODD_YES_EVEN_NO

CELL_SIZE_1_TO_6 = PASS
V2_DETERMINISTIC = PASS
V2_ENUMERATION_ORDER_INVARIANCE = PASS
V2_PUBLIC_ONLY = PASS
V2_GOLD_INDEPENDENT = PASS
V1_LEN2_EQUIVALENCE = PASS

STAGE7_CASES_CHECKED = 24
STAGE7_V1_V2_ASSIGNMENT_EQUALITY = 24/24
BACKWARD_COMPATIBILITY = PASS
B3_B4_RUNTIME_AVAILABILITY_IDENTITY = PASS

FORMAL_TEST_N32 = PRESERVED
TASK_COUNTS_9_9_8_6 = PRESERVED
FORMAL_CASES_BUILT = 0
API_CALLS = 0
EXPERIMENT_RUN = 0

STAGE8_RETRIEVAL_AVAILABLE_V2_STATUS = READY_FOR_GPT_REVIEW
FORMAL_BENCHMARK_CONSTRUCTION_AUTHORIZED = NO
FORMAL_API_EXECUTION_AUTHORIZED = NO
```
