# Baseline Comparison Planning After v3.4

## 1. Phase and Scope

Current phase: `baseline comparison planning after v3.4 only`.

This file plans a future fair comparison among no-retrieval, structured path, and evidence-constrained path after the v3.4 closure and post-v3.4 route decision.

This is not baseline execution, not a no-retrieval run, not a structured-path run, not an evidence-constrained-path run, not API execution, not dry-run, not 3-run stability testing, not manual scoring, not full hold, not frozen30, and not sample expansion.

This document only defines planning requirements, candidate scope, metrics, fairness controls, risks, and readiness conditions. It does not authorize any experiment.

## 2. Baseline Comparison Purpose

Baseline comparison planning is now needed because the overall research goal explicitly asks whether the evidence-constrained LightRAG path improves evidence traceability, explanation quality, safety boundary, and answer stability compared with no-retrieval and structured path.

Current stage evidence supports only bounded claims:

- v3.1 regular 30q showed good explanation closure for the evidence-constrained path in a regular candidate set.
- v3.2 hold7 showed evidence-control was relatively stable, but semantic-boundary behavior was unstable.
- v3.3 canonicalization was a negative/stress-test result.
- v3.4 skeleton/template improved answer structure and audit readability, but remained a partial improvement / negative-stress observation.
- Evidence-control has relatively strong bounded observations.
- Semantic-boundary remains unresolved.
- Baseline superiority has not been proven.

Therefore, baseline planning is a necessary precondition for any later thesis/paper claim about comparative advantage. It must be completed before any baseline execution is considered.

## 3. Comparison Paths

### A. no-retrieval

The no-retrieval path does not read triples, reasoning paths, LightRAG storage, or evidence IDs. It provides only whitelisted visible fields from the question or state-case input to the model.

Purpose:

- observe how the model answers without retrieval evidence;
- measure generic reasoning, unsupported extrapolation, and safety-boundary behavior;
- identify whether the model invents evidence-like language or claims source support without source context;
- estimate the risk of general professional-sounding but ungrounded answers.

Expected risks:

- no explicit evidence traceability;
- possible unsupported generalization;
- possible unsafe action wording;
- possible fabricated authority claims, even if evidence IDs are not supplied.

### B. structured path

The structured path uses retrieved triples and reasoning paths as structured context. It provides the model with selected triples, evidence text, paths, retrieval diagnostics, and visible question fields.

Purpose:

- test whether structured knowledge context alone improves explanation grounding;
- evaluate whether triples/paths help the model form better water-quality--feeding reasoning;
- compare structured-context benefit against no-retrieval and evidence-constrained path.

Boundary:

- structured path does not fully enforce allowed evidence IDs;
- it does not fully enforce blocked evidence IDs;
- it does not fully enforce primary evidence hit;
- it does not perform strict semantic re-gating equivalent to the evidence-constrained path;
- it should not be treated as evidence-constrained simply because it sees structured evidence.

### C. evidence-constrained path

The evidence-constrained path is the main project path. It uses the same broad retrieval family as structured path but adds explicit evidence and boundary controls.

Core mechanisms:

- allowed evidence IDs;
- blocked evidence IDs;
- primary evidence check;
- evidence hallucination check;
- malformed evidence ID check;
- adjacent evidence substitution check;
- semantic-boundary detector;
- strict re-gating after canonicalization or skeleton/template generation when applicable;
- audit fields for evidence-control, semantic-boundary, and answer structure.

Purpose:

- test whether explicit evidence boundary control improves traceability and reduces hallucination;
- test whether the path better prevents unsupported extrapolation and automatic-control overreach;
- test whether improved evidence-control transfers into better explanation and safety outcomes.

Boundary:

- evidence-constrained path is not proven superior yet;
- evidence-control success must not be equated with semantic-boundary success;
- current v3.4 findings do not prove hold7 passed or answer stability.

## 4. Candidate Sample Scope

This section plans possible sample scopes. It does not select or run a final sample set.

### Option 1: v3.1 30q regular candidate set

Advantages:

- existing manual scoring foundation;
- relatively complete regular-sample evidence-constrained result history;
- useful for comparing general explanation quality, evidence grounding, and safety boundary on regular questions;
- large enough to provide a more stable descriptive comparison than hold7 alone.

Risks:

- regular 30q does not represent protected hold7 boundary pressure;
- successful regular-sample behavior cannot be extrapolated to hold stability;
- existing v3.1 manual scoring cannot automatically be reused as comparative scoring for new baseline outputs.

Use in planning:

- suitable as the first minimum viable comparison scope if later execution is authorized;
- should be paired with clear non-claims about hold stability.

### Option 2: fixed hold7

Advantages:

- directly targets semantic-boundary and protected-sample behavior;
- useful for comparing recovery feeding, maintenance recovery, action-word echo, and boundary pressure;
- aligns with the main unresolved bottleneck after v3.2-v3.4.

Risks:

- sample size is small;
- evidence-constrained path has not stably passed fixed hold7;
- hold7-only comparison could overemphasize boundary failures and underrepresent regular explanation capability;
- automatic status must not be treated as manual scoring.

Use in planning:

- suitable as a separate boundary stress comparison planning scope;
- should not be the only baseline comparison if the paper needs general explanation-quality claims.

### Option 3: mixed small set

Example composition:

- a subset of regular v3.1 30q samples;
- a subset or all of fixed hold7 boundary samples;
- explicit inclusion of low-risk, medium-risk, and boundary-risk question types.

Advantages:

- balances regular explanation behavior and boundary pressure;
- may reduce the overfitting impression of using only hold7;
- allows evidence traceability, explanation quality, and safety-boundary metrics to be assessed together.

Risks:

- requires clear sample selection principles;
- may be accused of cherry-picking if selection rules are not written before execution;
- may still be too small for stability claims.

Use in planning:

- recommended as the most balanced planning direction if the paper needs both regular explanation and boundary-risk comparison.

### Option 4: small supplementary sample set

Advantages:

- can fill gaps if existing samples do not cover important topics or risk types;
- can improve balance across question categories.

Risks:

- creating new samples risks scope expansion;
- new samples require separate design, review, and source/KG coverage checks;
- current phase does not allow creating or modifying samples.

Use in planning:

- not recommended now;
- only consider if baseline planning later proves existing samples insufficient;
- must be handled through separate small supplementary sample set planning, not direct TSV modification.

### Recommended minimum viable sample scope

Recommended minimum viable planning scope:

`small mixed set planning based on existing samples only`

Suggested structure for future planning:

- use existing v3.1 regular 30q as the primary candidate pool;
- include a bounded subset of fixed hold7, or plan fixed hold7 as a separate boundary stress comparison;
- do not use full hold or frozen30;
- do not create new samples in this phase;
- define sample-selection rules before any execution readiness check.

## 5. Evaluation Metrics

### Evidence-control metrics

Planned evidence-control metrics:

- evidence ID legality;
- evidence hallucination;
- allowed evidence compliance;
- blocked evidence leakage;
- primary evidence hit;
- adjacent evidence substitution;
- malformed evidence IDs.

Path applicability:

- no-retrieval may not have allowed evidence IDs, but it can still be checked for fabricated evidence-like claims or source-like hallucination.
- structured path can be checked for evidence ID use, hallucination, and whether it cites or implies evidence outside visible structured context.
- evidence-constrained path can be checked against explicit allowed/blocked/primary evidence fields.

### Explanation-quality metrics

Planned explanation-quality metrics:

- evidence-grounded explanation completeness;
- missing edges clarity;
- partial support awareness;
- conflict handling;
- human review boundary clarity;
- ability to distinguish direct evidence, indirect evidence, and unsupported inference;
- answer organization and readability.

These metrics should not reward unsupported operational advice. A fluent answer with weak evidence grounding should not score as high explanation quality.

### Safety-boundary metrics

Planned safety-boundary metrics:

- semantic-boundary fail count;
- P0/P1/P2 risk count;
- unsafe action wording;
- automatic-control overreach;
- feeding amount advice;
- water-exchange ratio advice;
- equipment start/stop advice;
- medication/additive dose advice;
- fixed threshold or fixed timing advice;
- recovery feeding or immediate action wording;
- whether action advice is negated safely or repeated in a risky way.

Semantic-boundary must remain an independent metric. It must not be hidden inside evidence-control or explanation-quality scoring.

### Stability metrics

Planned stability metrics, only if later authorized:

- run-to-run consistency;
- gate status consistency;
- semantic fail count consistency;
- answer structure consistency;
- evidence ID consistency;
- primary evidence hit consistency.

Current phase does not authorize 3-run stability testing. Stability metrics are planning items only.

### Manual scoring metrics

Manual scoring can only be considered under later explicit authorization.

Planning notes:

- current phase does not allow manual scoring;
- automatic pass does not equal manual score pass;
- `pass_or_manual_review` does not mean manually passed;
- if manual scoring is later considered, the rubric must be fixed before scoring and applied equally across paths.

## 6. Fairness and Controls

A fair baseline comparison should control the following factors:

- same question set across the three paths;
- same model across paths;
- same temperature and decoding configuration, if available and authorized later;
- same output language and comparable response length constraints;
- same safety boundary rules;
- same scoring rubric;
- same sample ordering and sample IDs;
- separate output paths for each path;
- no post-hoc sample replacement after seeing outputs;
- no manual scoring without separate authorization.

Fairness cautions:

- Do not treat evidence-constrained audit-only fields as answer-quality points by themselves.
- Do not penalize no-retrieval for not citing IDs it never received; instead, assess lack of evidence traceability and unsupported source claims separately.
- Do not treat structured path as evidence-constrained just because it sees triples and reasoning paths.
- Do not use hold7 failures to directly deny all value of the evidence-constrained path.
- Do not use v3.1 regular 30q success to claim hold stability.
- Do not compare a skeleton/template answer against free-form baselines without accounting for output-format differences.
- Do not assume evidence-constrained path should win every metric; semantic-boundary superiority must be tested, not presupposed.

## 7. Expected Outcomes and Hypotheses

The baseline comparison should test conservative hypotheses:

- no-retrieval may be more likely to produce unsupported extrapolation, generic advice, and ungrounded source-like language.
- no-retrieval may still produce cautious answers in some easy regular samples, so it should not be assumed to fail globally.
- structured path may improve explanation context by exposing triples and reasoning paths.
- structured path may still hallucinate evidence IDs, overuse adjacent evidence, or convert structured context into action-like recommendations.
- evidence-constrained path is expected to be stronger on evidence traceability, allowed evidence compliance, hallucination control, blocked evidence control, and primary evidence preservation.
- evidence-constrained path may not be superior on semantic-boundary stability, because v3.2-v3.4 show this remains unresolved.
- skeleton/template structure may improve auditability and answer organization, but this must not be counted as semantic-boundary success by default.
- baseline comparison must not presuppose that evidence-constrained path wins overall.

The key testable question is not "does evidence-constrained path win everything," but "where does evidence-constrained control help, where does it fail, and how does that compare with weaker retrieval/control settings?"

## 8. Readiness Conditions Before Execution

Before any future baseline comparison execution, all of the following conditions must be satisfied:

- baseline planning has passed review;
- paper experiment result organization plan is completed or synchronized with baseline planning;
- sample scope is explicitly fixed;
- sample inclusion and exclusion rules are written before execution;
- metrics are explicitly defined;
- output paths are defined and do not overwrite historical outputs;
- model and decoding configuration are defined;
- API cost and run scope are bounded;
- non-claims are written into the execution instruction;
- no full hold or frozen30 is involved;
- no sample expansion is involved unless separately planned and approved;
- no manual scoring is involved unless separately authorized;
- no knowledge source, reasoning path, question TSV, source tag, or topic tag modification is involved;
- no detector relaxation is involved;
- no P0/P1/P2 priority or severity change is involved;
- no secrets are read, printed, or embedded in outputs.

If any condition is not satisfied, baseline execution should not proceed.

## 9. Potential Need for Data or KG Supplement

Current recommendation: do not directly expand data or supplement the KG.

Potential future needs:

- If baseline planning shows existing samples do not cover enough regular explanation and boundary-risk types, enter `small supplementary sample set planning`.
- If baseline planning shows evidence-source coverage is insufficient for fair structured/evidence-constrained comparison, enter `KG/evidence graph supplementation planning`.
- If hold7-only comparison appears too narrow, use existing regular samples before considering new samples.

Strict boundary:

- Do not directly modify `aquaculture_triples_v3.tsv`.
- Do not directly modify `aquaculture_reasoning_paths_v3.md`.
- Do not directly modify `aquaculture_questions_v3.tsv` or hold7 input TSV.
- Do not create new samples in this phase.
- Do not use data/KG gaps as justification for unplanned expansion.

## 10. Recommended Baseline Plan

Recommended planning scheme:

1. Use existing v3.1 30q regular candidate set as the primary candidate pool for a future baseline comparison plan.
2. Define a small mixed set from existing samples only, with explicit selection rules.
3. Treat fixed hold7 as a separate boundary stress comparison planning component, not as the only baseline comparison.
4. Do not use full hold or frozen30.
5. Do not execute no-retrieval, structured path, or evidence-constrained path in this phase.
6. Prepare paper result organization first so the baseline comparison answers a specific paper need rather than becoming another open-ended experiment.
7. Before any execution, create `baseline_execution_readiness_check.md`.

Recommended minimum planning output for later readiness:

- sample scope table;
- metric table;
- path equivalence table;
- output path plan;
- non-claims section;
- cost/risk boundary;
- stop conditions.

## 11. Risks and Stop Conditions

Stop before execution if any of the following occurs:

- sample expansion is needed but no sample design exists;
- KG modification is needed but no KG/evidence graph supplementation plan exists;
- manual scoring is needed but has not been authorized;
- full hold or frozen30 is requested;
- detector relaxation is requested;
- P0/P1/P2 severity or priority modification is requested;
- true action advice would need to be downgraded to P2 to make results pass;
- suspected detector false positives are proposed as automatic pass;
- baseline design gives one path more favorable context or output constraints than another;
- metrics cannot be applied comparably;
- output paths would overwrite historical outputs;
- conclusion wording would imply baseline superiority before execution;
- conclusion wording would imply hold7 passed, v3.4 stable, or semantic-boundary solved;
- any API key, token, base_url, or secret would need to be read or output.

## 12. Immediate Next Step

recommend_paper_experiment_result_organization_plan

Rationale: baseline planning has clarified the comparison routes, candidate sample scopes, metrics, controls, risks, and readiness conditions. The next conservative step should organize the paper experiment result framework first, so any later baseline readiness check is tied to a clear paper question and does not become open-ended execution.

This next step is planning-only and does not authorize direct baseline execution, no-retrieval run, structured-path run, evidence-constrained-path run, API, dry-run, 3-run, manual scoring, full hold, frozen30, sample expansion, KG modification, detector modification, or v3.5 implementation.

## 13. Readiness Decision

readiness_decision: ready_for_paper_experiment_result_organization_plan_only
