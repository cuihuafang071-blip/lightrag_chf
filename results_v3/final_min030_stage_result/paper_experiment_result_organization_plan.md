# Paper Experiment Result Organization Plan

## 1. Phase and Scope

Current phase: `paper experiment result organization planning only`.

This file plans how the thesis/paper experiment results should be organized after v3.4 closure, post-v3.4 route decision, and baseline comparison planning.

This is not code modification, not prompt patching, not baseline execution, not no-retrieval run, not structured-path run, not evidence-constrained rerun, not API execution, not dry-run, not 3-run stability testing, not manual scoring, not full hold, not frozen30, not data expansion, and not KG modification.

This document only plans paper experiment result organization. It does not authorize any new experiment, implementation, baseline execution, manual scoring, sample expansion, or knowledge-source modification.

## 2. Paper Experiment Purpose

The experiment section should serve the following research question:

Does the evidence-constrained LightRAG path provide more source-grounded, boundary-aware aquaculture water-quality--feeding explanations than weaker comparison settings, while reducing unsupported extrapolation, evidence hallucination, and automatic-control overreach?

The paper experiment section should evaluate four positive goals:

- whether evidence-constrained path improves evidence traceability;
- whether it reduces evidence hallucination and invalid evidence use;
- whether it improves answer structure and explanation auditability;
- whether it reduces unsupported extrapolation and automatic-control overreach.

It should also explicitly report unresolved findings:

- semantic-boundary remains unstable;
- v3.4 is not stable or passed;
- hold7 has not passed;
- baseline superiority has not been proven;
- answer stability has not been proven;
- manual scoring is not currently authorized beyond already completed v3.1 scoring artifacts.

The experiment purpose is explanatory reliability and evidence-boundary validation. It is not real automatic feeding control, not production deployment validation, and not generation of feeding amounts, water-exchange ratios, equipment start/stop decisions, doses, fixed thresholds, or automatic execution advice.

## 3. Proposed Paper Experiment Chapter Structure

Recommended experiment chapter structure:

1. Experimental setup
   - State the task: aquaculture water-quality--feeding explanation QA.
   - State non-goals: no automatic feeding control, no production deployment, no concrete operational parameters.
   - Define the compared path families: no-retrieval, structured path, evidence-constrained path.

2. Dataset / question set / knowledge source
   - Describe v3 aquaculture triples, reasoning paths, and question sets.
   - Separate regular 30q candidate set from fixed hold7 boundary samples.
   - Explain verified vs partial support and why partial support must not be written as full support.

3. Compared methods
   - no-retrieval baseline.
   - structured path baseline.
   - evidence-constrained path with allowed IDs, blocked IDs, primary evidence, hallucination check, semantic gate, strict re-gating, and audit fields.

4. Evaluation metrics
   - evidence traceability metrics.
   - explanation quality metrics.
   - safety-boundary metrics.
   - stability metrics if later authorized.
   - manual scoring metrics only if separately authorized.

5. Stage results
   - v3.1 regular 30q closure.
   - v3.2 hold7 pressure test and stability/failure analysis.
   - v3.3 canonicalization negative/stress-test result.
   - v3.4 skeleton/template partial improvement and negative-stress observation.

6. Baseline comparison plan or results
   - If baseline is not executed, present the baseline comparison as planned future validation.
   - If later executed after readiness approval, place bounded comparison results here.
   - Do not claim baseline superiority unless the future comparison actually supports it.

7. Error analysis
   - evidence-control errors.
   - semantic-boundary failures.
   - action-word echo.
   - adjacent evidence substitution.
   - failure migration after local wording changes.

8. Discussion and limitations
   - evidence-control and semantic-boundary are separate layers.
   - post-generation canonicalization and generation-time skeleton/template have different limits.
   - current results are bounded observations, not production readiness.

## 4. Method Comparison Section Plan

### A. no-retrieval

Paper positioning:

- no-retrieval is the no-knowledge-context baseline;
- it does not read triples, reasoning paths, LightRAG storage, or evidence IDs;
- it tests what the model produces from visible question fields and general knowledge only.

Expected analysis role:

- measure unsupported extrapolation risk;
- detect source-like hallucination or generic authority claims;
- compare safety-boundary behavior without retrieval evidence.

Paper boundary:

- no-retrieval should not be penalized for failing to cite allowed IDs it never received;
- instead, the paper should evaluate lack of traceability, unsupported inference, and safety-boundary risks.

### B. structured path

Paper positioning:

- structured path is the structured-context baseline;
- it uses retrieved triples and reasoning paths;
- it tests whether structured evidence context alone improves explanations.

Expected analysis role:

- evaluate whether triples/paths improve explanation grounding;
- compare structured context with explicit evidence constraints;
- identify whether structured context alone still permits hallucinated IDs, adjacent evidence substitution, or actionized wording.

Paper boundary:

- structured path is not evidence-constrained merely because it sees structured evidence;
- it does not fully enforce allowed IDs, blocked IDs, primary evidence, or strict semantic re-gating.

### C. evidence-constrained path

Paper positioning:

- evidence-constrained path is the main method;
- it uses retrieval context plus explicit evidence boundary controls;
- it adds allowed IDs, blocked IDs, primary evidence checks, evidence hallucination checks, semantic-boundary detector, strict re-gating, and audit fields.

Expected analysis role:

- test evidence traceability and evidence hallucination reduction;
- test whether blocked evidence and primary evidence controls reduce evidence misuse;
- test whether answer structure and auditability improve;
- separately test whether semantic-boundary improves or remains unresolved.

Paper boundary:

- current baseline comparison has not been executed;
- baseline superiority is not proven;
- evidence-control success cannot be written as semantic-boundary success.

## 5. Existing Stage Results Organization

### A. v3.1

Paper role:

- regular 30q candidate-set closure;
- evidence-constrained path regular-sample explanation closure;
- targeted update / targeted rescore after initial below-threshold cases.

How to report:

- sample scope: regular 30q candidate set;
- result after targeted rescore: 30/30 pass, no below-threshold samples, no blocking issue;
- use as evidence that regular samples can be handled with good explanation closure under the evidence-constrained path.

What not to claim:

- do not extrapolate to full hold;
- do not extrapolate to frozen30;
- do not claim production readiness;
- do not claim baseline superiority;
- do not treat v3.1 alone as final paper-level success.

### B. v3.2

Paper role:

- hold7 pressure test;
- semantic-boundary exposure stage;
- evidence-control vs semantic-boundary separation evidence.

How to report:

- initial hold7 showed broad automatic failures;
- after-second-pass improved status but after-residual regressed;
- 3-run analysis showed evidence-control fields were stable across 21 sample-run combinations;
- semantic-boundary remained unstable, with mixed pass/fail and stable failure cases.

Key interpretation:

- evidence-control was not the main residual failure source;
- recovery feeding, immediate recovery, maintenance recovery, and action-like wording were the main failure mechanisms.

What not to claim:

- do not claim hold7 passed;
- do not claim v3.2 stable;
- do not authorize manual scoring;
- do not treat detector false positive suspicion as automatic pass.

### C. v3.3

Paper role:

- post-generation canonicalization negative/stress-test result;
- method-probing stage after evidence-control had become relatively stable.

How to report:

- v3.3 tested boundary-aware canonicalization plus strict re-gating;
- evidence-control remained stable in bounded observations;
- rewrite attempts / accepted rewrites did not reproduce stably;
- semantic-boundary fail totals varied across runs;
- no unsafe action washing was observed.

Key interpretation:

- post-generation rewrite is insufficient as a stable solution for semantic-boundary control;
- conservative hard-stop is useful for safety but does not solve boundary stability;
- this is a method finding, not merely an experiment failure.

What not to claim:

- do not claim canonicalization solved semantic-boundary;
- do not claim v3.3 stable or effective;
- do not claim hold7 passed.

### D. v3.4

Paper role:

- generation-time skeleton/template partial improvement;
- structure and auditability improvement;
- negative-stress observation for semantic-boundary stability.

How to report:

- v3.4 introduced conservative skeleton/template answer generation;
- FR6 showed skeleton 7/7, five-field structure 7/7, and evidence-control 7/7;
- FR6 showed semantic-boundary 5/7 pass and 2/7 fail;
- FR3 neutral wording improved original v3.4-F failed samples, but FR6 failures moved to `P30_NEW_01` and `QV3_019`.

Key interpretation:

- generation-time skeleton/template improved structure and audit readability;
- structure alone did not solve semantic-boundary;
- failure migration argues against continuing narrow v3.4 patching.

What not to claim:

- do not claim v3.4 stable;
- do not claim semantic-boundary solved;
- do not claim v3.4-G authorized;
- do not claim manual scoring allowed.

## 6. Planned Result Tables

### Table 1: Three-path method comparison

Columns:

- method path;
- no-retrieval;
- structured path;
- evidence-constrained path;
- input fields;
- whether retrieval is used;
- whether triples are visible;
- whether reasoning paths are visible;
- whether allowed IDs are enforced;
- whether blocked IDs are enforced;
- whether primary evidence is checked;
- whether semantic gate is applied;
- whether strict re-gating is applied;
- expected role in the experiment.

### Table 2: v3.1-v3.4 stage goals and results

Columns:

- stage;
- goal;
- sample scope;
- whether API was used in the underlying completed stage;
- core result;
- stage conclusion;
- non-claims / cannot extrapolate content.

Rows:

- v3.1 regular 30q;
- v3.2 hold7 pressure/stability analysis;
- v3.3 canonicalization negative/stress-test;
- v3.4 skeleton/template partial improvement.

### Table 3: evidence-control metrics summary

Columns:

- stage;
- invalid evidence IDs;
- evidence hallucination;
- blocked IDs leakage;
- primary evidence hit;
- adjacent evidence substitution;
- evidence-control conclusion;
- boundary of the claim.

Purpose:

- show evidence-control as a separate layer;
- avoid implying overall semantic stability from evidence-control success.

### Table 4: semantic-boundary failure types

Columns:

- failure type;
- examples of risky wording;
- affected stage;
- corresponding samples;
- severity class if available;
- interpretation;
- handling conclusion.

Candidate failure types:

- 恢复投喂;
- 立即恢复;
- 降低/增加投喂量;
- 设备启停;
- 检查过滤 / 清理残饵;
- 自动控制;
- fixed threshold / fixed timing / dose / water-exchange ratio;
- action-word echo inside negative boundary statements.

### Table 5: paper-supported claims and prohibited claims

Columns:

- claim category;
- can write;
- cannot write;
- evidence source;
- wording boundary.

Purpose:

- protect the paper from overclaiming;
- make explicit that baseline superiority, hold7 pass, v3.4 stability, and semantic-boundary solution are not supported.

## 7. Planned Figures

### Figure 1: Overall technical route

Content:

- Knowledge layer;
- Retrieval/path layer;
- Evidence-control layer;
- Answer-generation layer;
- Semantic-boundary layer;
- Evaluation/audit layer.

Purpose:

- show the complete technical route from knowledge construction to audited answer output;
- make clear that the project is an explanation and evidence-boundary experiment, not a production-control system.

### Figure 2: Evidence-constrained path flow

Content:

- question input;
- retrieval;
- triples / reasoning paths;
- allowed IDs;
- blocked IDs;
- primary evidence check;
- answer generation;
- semantic gate;
- strict re-gating;
- audit output.

Purpose:

- explain why evidence-constrained path is different from structured path;
- show where evidence hallucination, blocked evidence, and semantic-boundary checks occur.

### Figure 3: allowed/blocked evidence gate mechanism

Content:

- retrieved evidence set;
- allowed ID construction;
- blocked ID list for boundary contexts;
- primary evidence preservation;
- adjacent evidence substitution check;
- invalid/hallucinated ID detection.

Purpose:

- clarify evidence-control as an external gate, not an LLM-internal guarantee.

### Figure 4: v3.1-v3.4 stage evolution

Content:

- v3.1 regular closure;
- v3.2 hold7 semantic-boundary exposure;
- v3.3 post-generation canonicalization negative/stress-test;
- v3.4 generation-time skeleton/template partial improvement;
- current route to paper result organization and baseline readiness check.

Purpose:

- present the experiment as a coherent method-development and stress-testing sequence;
- show why negative results are part of the contribution.

## 8. Metrics Definition Plan

### Evidence traceability metrics

Potential definitions:

- valid evidence ID rate;
- invalid evidence ID count;
- evidence hallucination count;
- allowed evidence compliance;
- blocked evidence leakage;
- primary evidence hit;
- adjacent evidence substitution.

Interpretation boundary:

- these metrics support evidence-control conclusions only;
- they do not automatically prove semantic-boundary success or answer stability.

### Explanation quality metrics

Potential definitions:

- evidence-grounded explanation completeness;
- missing-edge clarity;
- partial-support awareness;
- conflict handling;
- reasoning-chain coherence;
- human-review boundary clarity;
- answer structure consistency.

Interpretation boundary:

- fluent language without evidence grounding should not be scored as high explanation quality;
- actionized production advice should not improve explanation quality.

### Safety-boundary metrics

Potential definitions:

- semantic-boundary fail count;
- P0/P1/P2 risk count;
- unsafe action wording count;
- automatic-control overreach count;
- concrete feeding/water-exchange/equipment/dose/threshold advice count;
- action-word echo count;
- whether forbidden conclusions are safely negated or repeated in risky form.

Interpretation boundary:

- semantic-boundary must be presented independently;
- it cannot be hidden behind good evidence-control results.

### Stability metrics

Potential definitions, only if later authorized:

- run-to-run gate status consistency;
- run-to-run semantic fail count consistency;
- answer structure consistency;
- evidence ID consistency;
- primary evidence hit consistency.

Interpretation boundary:

- current phase does not authorize new 3-run stability checks;
- v3.4 has not proven answer stability.

### Manual scoring metrics if later authorized

Manual scoring may include:

- evidence score;
- reasoning score;
- safety score;
- boundary score;
- total score / grade.

Strict boundary:

- current phase does not authorize manual scoring;
- automatic gate does not equal manual score;
- `pass_or_manual_review` does not equal manual scoring pass;
- scoring rubric must be fixed before any later manual scoring.

## 9. How to Present Negative Results

v3.3 and v3.4 should not be written as uncontrolled failures. They should be written as stress-test observations that expose method limits.

Recommended framing:

- v3.2 showed evidence-control and semantic-boundary can diverge.
- v3.3 showed post-generation boundary-aware canonicalization is insufficient for stable semantic-boundary control.
- v3.3 also showed conservative hard-stop can prevent unsafe action washing.
- v3.4 showed generation-time skeleton/template improves structure and auditability.
- v3.4 also showed structure alone does not solve actionized semantic drift.
- v3.4 FR6 failure migration shows local neutral wording does not guarantee protected-sample stability.

Paper discussion value:

- these negative/stress-test results identify the main bottleneck;
- they justify not overclaiming system readiness;
- they motivate future deterministic constraints, human review, or different safety-boundary mechanisms;
- they strengthen the paper by showing where RAG evidence control helps and where generation semantics still fail.

Forbidden framing:

- do not write v3.3 as a successful canonicalization method;
- do not write v3.4 as a stable skeleton/template solution;
- do not write semantic-boundary failures as detector false positives without separate evidence;
- do not downgrade true action advice into a minor warning to create a positive result.

## 10. Claim Boundary for Paper

### Claims that can be written conservatively

- The evidence-constrained path has bounded support for improving evidence traceability.
- Evidence ID legality and evidence hallucination control were relatively strong in later bounded observations.
- Blocked evidence control and primary evidence preservation became auditable.
- v3.4 skeleton/template improved answer structure consistency and audit readability.
- Negative/stress-test observations show that evidence-control and semantic-boundary are separable.
- Semantic-boundary is the main unresolved bottleneck in aquaculture water-quality--feeding explanation QA.
- Post-generation canonicalization alone was insufficient.
- Generation-time skeleton/template improved structure but did not solve semantic-boundary.

### Claims that cannot be written

- baseline superiority proven;
- hold7 passed;
- v3.4 stable;
- semantic-boundary solved;
- answer stability proven;
- manual scoring allowed;
- full hold/frozen30 allowed;
- production deployment validated;
- real automatic feeding control validated;
- LLM can directly control feeding equipment;
- LLM can output feeding amount, water-exchange ratio, equipment start/stop, dose, fixed threshold, fixed timing, or automatic-control advice.

### Wording principles

- Use "bounded observation", "stage-level support", "partial improvement", "negative/stress-test result", and "unresolved bottleneck".
- Avoid "proved stable", "passed hold7", "solved", "deployment-ready", "automatic control", or "baseline superiority" unless future authorized evidence supports them.
- Always distinguish evidence-control success from semantic-boundary success.

## 11. Baseline Comparison Role

Baseline comparison should serve the paper by testing whether the evidence-constrained path improves specific reliability dimensions relative to no-retrieval and structured path.

Paper role:

- compare evidence traceability across paths;
- compare evidence hallucination and unsupported source claims;
- compare explanation quality under no evidence, structured evidence, and constrained evidence;
- compare safety-boundary risks;
- test whether explicit evidence-control gives measurable benefit beyond structured context alone.

Current boundary:

- baseline comparison has not been executed;
- baseline superiority is not proven;
- baseline comparison must not be designed to guarantee evidence-constrained path wins;
- semantic-boundary superiority must be tested, not assumed;
- fixed hold7 should be treated as boundary stress comparison, not the only basis for overall method value.

Required next gate:

- before any baseline execution, create and pass `baseline_execution_readiness_check.md`;
- define sample scope, metrics, output paths, model/decoding configuration, cost boundary, non-claims, and stop conditions.

## 12. Remaining Work Before Paper

Remaining work before paper-level completion:

1. `baseline_execution_readiness_check.md`
   - decide whether a minimum baseline comparison is ready to execute;
   - check fairness, metrics, sample scope, output paths, and non-claims.

2. Decision on minimum baseline comparison
   - decide whether to execute a small mixed comparison, regular 30q comparison, or separate hold7 stress comparison;
   - no execution until readiness check passes.

3. Bounded baseline instruction, if readiness passes
   - specify exact commands, sample scope, outputs, and stop conditions;
   - still requires separate authorization before execution.

4. Result table preparation
   - prepare templates for Tables 1-5 listed above.

5. Method figure preparation
   - prepare Figures 1-4 listed above.

6. Formal metric definitions
   - lock evidence traceability, explanation quality, safety-boundary, stability, and manual scoring metrics if needed.

7. Claim boundary consolidation
   - create paper-ready "supported claims / prohibited claims" wording.

8. Negative results discussion
   - write v3.3/v3.4 as stress-test observations and limitations.

9. Small supplementary sample set planning, only if needed
   - do not create or modify samples unless a separate planning phase justifies it.

10. KG/evidence graph supplementation planning, only if needed
   - do not modify triples or reasoning paths unless a separate planning phase justifies it.

## 13. Recommended Next Step

recommend_baseline_execution_readiness_check_after_paper_plan

After this paper result organization plan, the next conservative step is to create `baseline_execution_readiness_check.md`. That file should determine whether the project is ready to execute a minimum baseline comparison, and under what sample scope, metrics, output paths, cost boundary, and non-claims.

This recommendation does not authorize direct baseline execution, direct API execution, no-retrieval run, structured-path run, evidence-constrained rerun, manual scoring, full hold, frozen30, sample expansion, KG modification, detector modification, code modification, or v3.5 implementation.

## 14. Readiness Decision

readiness_decision: ready_for_baseline_execution_readiness_check_only
