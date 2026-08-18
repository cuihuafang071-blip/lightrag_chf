# Post-v3.4 Route Decision

## 1. Phase and Scope

Current phase: `post-v3.4 route decision only`.

This file makes the route decision after v3.4 phase closure, overall experiment status review, and overall technical route / paper-readiness review.

This is not code modification, not prompt patching, not dry-run, not API execution, not 3-run stability testing, not manual scoring, not baseline execution, not no-retrieval or structured-path execution, not full hold, not frozen30, and not v3.5 implementation.

This document only decides the next project route. It does not authorize any new experiment or implementation.

## 2. Decision Context

The current project state is:

- v3.1 regular 30q showed good explanation closure after targeted rescore: 30/30 pass, no below-threshold samples, and no blocking issue in that candidate set.
- v3.1 cannot be expanded into full hold, frozen30, production-readiness, or final paper-level success claims.
- v3.2 hold7 exposed semantic-boundary instability under pressure testing.
- v3.2 showed evidence-control was stronger than semantic-boundary control, but it did not establish hold7 stability.
- v3.3 boundary-aware canonicalization is a negative/stress-test result.
- v3.3 preserved evidence-control and avoided unsafe action washing, but post-generation rewrite/canonicalization did not stabilize semantic-boundary behavior.
- v3.4 generation-time skeleton/template is a partial improvement / negative-stress observation.
- v3.4 improved answer structure consistency and audit readability, and FR6 preserved evidence-control at 7/7.
- v3.4 FR6 still had semantic-boundary 5/7 pass and 2/7 fail, with failures at `P30_NEW_01` and `QV3_019`.
- FR3 neutral wording locally improved original v3.4-F failures, but FR6 showed failure migration to other protected samples.
- Evidence-control is relatively stable in bounded observations.
- Semantic-boundary remains unresolved and not stable.
- Baseline superiority has not been proven.

Current non-claims remain active: do not claim hold7 passed, v3.4 stable, semantic-boundary solved, baseline superiority proven, answer stability proven, manual scoring allowed, full hold/frozen30 allowed, or production deployment validated.

## 3. Route Option A: continue_to_v3_5_A_method_planning

### Goal

Option A would continue work on the semantic-boundary bottleneck, but only as a new planning phase: `v3.5-A method planning`.

The purpose would be to design a method-level alternative after v3.4, not to continue v3.4 patching. The likely direction would be answer-level constrained generation or a more deterministic conservative template that reduces free generation around recovery feeding, equipment, dosing, water exchange, fixed thresholds, and automatic-control language.

### What v3.5-A should plan

If selected, v3.5-A should plan:

- a stricter answer-level constrained generation method;
- a deterministic conservative template with less free text around action-sensitive fields;
- explicit separation between evidence-supported explanation and action-prohibited conclusions;
- stronger handling of forbidden action phrases without downgrading P0/P1 severity;
- audit fields that show whether each answer field was deterministic, generated, or blocked;
- stop conditions for action-word echo, unsafe washing, detector relaxation, evidence-control regression, and protected-sample regression.

### Why it may have value

Option A could be valuable because semantic-boundary is the core unsolved bottleneck. A new method-level design might produce a cleaner contribution than another narrow wording patch if it genuinely changes the answer-generation mechanism from free-form generation to constrained evidence-boundary filling.

It could also help clarify whether the remaining failure is solvable by generation-form constraints or whether it requires a fundamentally different non-LLM or human-in-the-loop boundary mechanism.

### Risks

Option A has substantial risks:

- It may extend the semantic patch loop under a new version label.
- It may consume time without producing stable hold7 behavior.
- It may introduce new failure migration.
- It may tempt detector relaxation or P0/P1 downgrading, which is not allowed.
- It may delay baseline comparison planning and paper result organization.
- It may still fail because v3.2, v3.3, and v3.4 already suggest semantic-boundary is not solved by incremental prompt/code changes.

### Preconditions

Option A would require:

- explicit approval to enter `v3.5-A method planning`;
- a clear statement that v3.5-A is planning-only;
- a new method rationale distinct from v3.4 skeleton/template patching;
- preservation of all evidence-control gains;
- no detector relaxation;
- no downgrade of true P0/P1 action advice;
- no assumption that suspected detector false positives are automatic passes.

### Strict boundaries

If Option A is selected:

- v3.5-A can only be method planning.
- No direct code implementation is allowed.
- No dry-run or API run is allowed.
- No manual scoring is allowed.
- No baseline execution is allowed.
- No no-retrieval or structured-path run is allowed.
- No full hold or frozen30 is allowed.
- No continuation of v3.4 prompt/code patching is allowed.
- No claim may be made that semantic-boundary is solved.

## 4. Route Option B: stop_semantic_patch_and_enter_overall_summary_or_baseline_planning

### Goal

Option B stops further semantic patching after v3.4 and treats v3.4 as a bounded partial improvement plus negative-stress observation. The project then moves into overall experiment summary, paper result organization, and baseline comparison planning.

This option does not execute baseline. It only prepares the next planning layer needed to decide whether, how, and under what safeguards baseline comparison can later be run.

### Why stop semantic patching

Stopping semantic patching is technically conservative for five reasons:

- v3.2 showed hold7 semantic-boundary instability even when evidence-control was relatively stable.
- v3.3 showed post-generation canonicalization did not produce stable rewrite behavior.
- v3.4 showed generation-time skeleton/template improved structure but did not solve semantic-boundary.
- v3.4 FR3 produced local improvement but FR6 showed failure migration to `P30_NEW_01` and `QV3_019`.
- Further narrow semantic patching risks another patch loop and may weaken the paper narrative.

The core observation is now clear enough for thesis use: evidence-control and semantic-boundary are separable. Evidence-control has bounded support; semantic-boundary remains the limiting factor.

### How to write v3.4

Under Option B, v3.4 should be written as:

- a local structural improvement;
- a successful auditability improvement;
- bounded preservation of evidence-control;
- a negative-stress observation for semantic-boundary stability;
- evidence that structure alone does not solve actionized wording;
- evidence that local neutral wording can improve original failures but still cause failure migration.

It must not be written as a stable pass, hold7 pass, semantic-boundary solution, or baseline superiority result.

### Follow-up planning

Under Option B, the immediate follow-up should be:

- baseline comparison planning;
- paper experiment result organization planning;
- baseline execution readiness review only after planning;
- claim-boundary consolidation for thesis/paper writing;
- final experiment summary preparation.

### Risks

Option B also has risks:

- It leaves semantic-boundary unsolved at the method level.
- It may reduce the chance of obtaining a stronger final positive result before thesis writing.
- Baseline comparison planning may reveal that further data organization is needed before any fair comparison.
- The paper must present negative results carefully so they read as method findings and limitations, not as uncontrolled failure.

### Preconditions

Option B requires:

- acceptance that v3.4 is closed as partial improvement / negative-stress observation;
- agreement not to continue v3.4 patching;
- agreement not to claim semantic-boundary solved;
- a planning-only baseline comparison step before any baseline execution;
- a paper result organization plan that clearly separates evidence-control success from semantic-boundary failure.

### Strict boundaries

If Option B is selected:

- The next step can only be baseline comparison planning or paper experiment result organization planning.
- No direct baseline execution is allowed.
- No direct no-retrieval or structured-path run is allowed.
- No API run, dry-run, or 3-run stability check is allowed.
- No manual scoring is allowed.
- No full hold or frozen30 is allowed.
- No v3.5 implementation is allowed.
- No baseline superiority may be claimed.

## 5. Comparative Assessment

| Dimension | Option A: continue_to_v3_5_A_method_planning | Option B: stop_semantic_patch_and_enter_overall_summary_or_baseline_planning |
|---|---|---|
| Goal | Continue semantic-boundary research via planning-only v3.5-A. | Stop semantic patching and organize results / baseline planning. |
| Expected benefit | May design a stronger deterministic answer-boundary method. | Protects thesis timeline and converts current findings into a coherent paper route. |
| Main risk | Extends patch loop and uncertainty. | Leaves semantic-boundary unsolved as a limitation. |
| Time cost | Higher; method planning may lead to implementation pressure later. | Lower; focuses on planning and paper organization. |
| Help to paper main line | Useful only if v3.5 later succeeds; otherwise may dilute the narrative. | Strong; supports clear bounded claims, negative results, and next comparison plan. |
| Patch-loop risk | Medium to high, especially if it becomes another wording-control phase. | Low, because semantic patching stops. |
| Contribution to overall goal | Potentially helps safety boundary and stability, but uncertain. | Helps complete comparison planning and paper-readiness; does not solve semantic-boundary. |
| Fit for current phase | Weaker fit unless there is strong evidence for a new method. | Stronger fit after v3.2-v3.4 repeated semantic-boundary instability. |
| Baseline readiness | Delays baseline planning. | Directly prepares baseline comparison planning without executing baseline. |
| Claim safety | Risk of over-claiming if v3.5 is treated as continuation momentum. | Better protects non-claims and conservative paper positioning. |

## 6. Recommended Route

selected_route: `stop_semantic_patch_and_enter_overall_summary_or_baseline_planning`

Rationale:

- Semantic patch收益递减已经比较明确：v3.2 residual tightening caused regression, v3.3 canonicalization did not stabilize, and v3.4 skeleton/template still left semantic-boundary failures.
- Failure migration has appeared: v3.4 FR3 improved original failed samples, but FR6 failures moved to `P30_NEW_01` and `QV3_019`.
- Evidence-control already has useful bounded observations: invalid evidence IDs, evidence hallucination, blocked IDs, missing primary evidence, and adjacent evidence substitution were relatively controlled in later bounded observations.
- The thesis/paper now needs a credible experiment narrative: what worked, what did not, what is bounded, and what remains unresolved.
- Baseline superiority has not been proven, so the next useful step is not more semantic patching but baseline comparison planning and paper result organization.
- Continuing to v3.5 would increase time cost and uncertainty, and it could weaken the main narrative by extending a semantic patch loop.

This route does not abandon semantic-boundary as a research problem. It records it as the core unresolved bottleneck and shifts the immediate project work toward conservative result organization and future comparison planning.

## 7. Immediate Next Step After Decision

recommend_baseline_comparison_planning_and_paper_result_organization_planning

This next step is planning-only. It does not authorize direct code modification, direct API execution, direct baseline execution, no-retrieval run, structured-path run, manual scoring, full hold, frozen30, or v3.5 implementation.

## 8. Work Plan Under Selected Route

Under selected Option B, the next file-level tasks should be:

1. `results_v3/final_min030_stage_result/baseline_comparison_planning_after_v3_4.md`
   - Define what a fair no-retrieval / structured path / evidence-constrained comparison would require.
   - Clarify inputs, outputs, metrics, non-claims, and stop conditions.
   - Planning only; no baseline execution.

2. `results_v3/final_min030_stage_result/paper_experiment_result_organization_plan.md`
   - Organize v3.1-v3.4 into paper-ready sections: method, results, negative findings, limitations, and future work.
   - Separate evidence-control observations from semantic-boundary observations.

3. `results_v3/final_min030_stage_result/baseline_execution_readiness_check.md`
   - Review whether baseline comparison can later be authorized.
   - Check sample scope, fairness, metrics, cost/risk, and output interpretation.
   - This is still not baseline execution.

4. `results_v3/final_min030_stage_result/bounded_baseline_comparison_instruction.md`
   - Create only if baseline planning and readiness check pass.
   - Should specify a bounded instruction, not run it automatically.

5. `results_v3/final_min030_stage_result/final_experiment_summary_for_paper.md`
   - Summarize final bounded claims for thesis/paper use after planning artifacts are complete.
   - Must preserve all explicit non-claims.

## 9. Explicit Non-claims

This route decision does not support the following claims:

- hold7 passed;
- v3.4 stable;
- semantic-boundary solved;
- baseline superiority proven;
- answer stability proven;
- manual scoring allowed;
- full hold/frozen30 allowed;
- LLM 可以直接进行投喂控制；
- 可以输出投喂量、换水比例、设备启停、剂量、固定阈值或自动控制；
- 真实生产部署已验证。

Additional boundaries:

- evidence-control success is not semantic-boundary success;
- `pass_or_manual_review` is not manual scoring pass;
- suspected detector false positive is not automatic pass;
- true P0/P1 action advice must not be downgraded to P2 warning.

## 10. Readiness Decision

readiness_decision: ready_for_baseline_comparison_planning_and_paper_result_organization_only
