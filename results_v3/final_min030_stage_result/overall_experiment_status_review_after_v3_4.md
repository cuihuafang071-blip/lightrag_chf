# Overall Experiment Status Review After v3.4

## 1. Phase and Scope

Current phase: `overall experiment status review after v3.4`.

This document is a status review and route-decision preparation note after the v3.4 phase closure. It is not a code modification, not a dry-run, not an API run, not a 3-run stability check, not manual scoring, not baseline execution, not full hold or frozen30 execution, and not v3.5 implementation.

This document does not authorize any new experiment. It organizes already observed stage results and defines the conservative next decision boundary.

## 2. Overall Research Goal and Non-goals

Overall research goal: evaluate whether the LightRAG aquaculture QA evidence-constrained path can provide source-grounded, boundary-aware answers for aquaculture questions while avoiding unsupported operational recommendations, evidence-ID misuse, and semantic overreach.

Current non-goals:

- Do not claim production readiness or deployment validity.
- Do not claim full hold or frozen30 robustness.
- Do not claim baseline superiority.
- Do not treat automatic runner status as manual scoring.
- Do not treat dry-run or structural checks as API-quality validation.
- Do not continue semantic patching or enter a new implementation stage without an explicit route decision.

## 3. v3.1 Status Review

v3.1 30q targeted update after scoring was a regular-sample candidate-set closure step.

Observed status:

- The 30q candidate set contained sanity25 plus 5 newly added questions.
- Hold questions were not mixed into the 30q candidate set.
- Three initially below-threshold samples, `QV3_013`, `P30_NEW_04`, and `P30_NEW_05`, were handled by targeted rescore.
- Updated 30q manual scoring reported 30/30 pass, 0 below-threshold samples, and no blocking issue in that candidate set.
- Evidence-constrained path behavior showed good explanation closure on regular samples after targeted correction.

Boundary:

- v3.1 does not prove full hold stability.
- v3.1 does not prove frozen30 stability.
- v3.1 does not prove production or deployment readiness.
- v3.1 cannot be used as the final paper-level experiment conclusion by itself.

## 4. v3.2 Status Review

v3.2 moved from regular-sample closure to the smaller hold7 goal/core sample boundary.

Observed status:

- Initial hold7 automatic issue analysis showed 1/7 automatic pass and 6/7 fail.
- Evidence-control behavior was relatively stable: no broad invalid evidence-ID or hallucinated-ID blocking pattern was identified.
- The main unstable axis was semantic boundary behavior around recovery feeding, feeding-load adjustment, immediate action wording, and field-disposal wording.
- After-second-pass API rerun improved automatic status to 5/7 `pass_or_manual_review` and 2/7 `fail_requires_rewrite`.
- After-residual API rerun regressed to 2/7 `pass_or_manual_review` and 5/7 `fail_requires_rewrite`.
- The regression affected previously passing samples including `P30_NEW_01`, `QV3_013`, and `QV3_019`.

Boundary:

- v3.2 cannot be manually scored under the current boundary.
- v3.2 cannot be described as hold7 passed.
- v3.2 suggests evidence-control was stronger than semantic-boundary control, but it did not establish stability.

## 5. v3.3 Status Review

v3.3 tested boundary-aware canonicalization as a bounded negative or stress-test path.

Observed status:

- The core idea was post-generation canonicalization plus strict re-gating.
- Evidence-control remained stable across the bounded 3-run observation: 21/21 without invalid used IDs, evidence-ID hallucination, or blocked-ID prompt leakage.
- Semantic-boundary failures did not stabilize. The 3-run semantic fail totals were 4, 6, and 10, with `fail_requires_rewrite` counts of 2, 4, and 5.
- Rewrite attempts and accepted rewrites were 0/0/0 in the observed 3-run layer.
- The previously accepted rewrite behavior for `P30_NEW_03` did not reproduce.
- No unsafe action washing was observed, but canonicalization did not provide the needed boundary stability.

Boundary:

- v3.3 is best treated as a negative or stress-test result.
- Post-generation rewrite/canonicalization was insufficient for this problem shape.
- v3.3 does not authorize stability claims or manual scoring.

## 6. v3.4 Status Review

v3.4 is closed as a partial improvement and negative-stress observation, not as a successful stability phase.

Observed status:

- The conservative skeleton/template structure triggered for 7/7 hold7 samples in the bounded observations.
- Protected-sample guard triggering was 7/7.
- Corrected five-field skeleton structure was preserved in the FR6 observation at 7/7.
- FR6 evidence-control passed 7/7.
- FR6 reported no invalid evidence IDs, no evidence hallucination, no blocked IDs, no missing primary evidence, and no adjacent evidence substitution.
- FR3 neutral wording locally improved the original v3.4-F failed samples `P30_NEW_04`, `QV3_013`, and `P30_NEW_03`.
- Semantic-boundary status improved relative to v3.4-F but remained unstable: FR6 semantic-boundary result was 5/7 pass and 2/7 fail.
- FR6 failed samples were `P30_NEW_01` and `QV3_019`.
- `QV3_019` retained a P0 recovery-feeding failure and `P30_NEW_01` retained a P1 recovery-feeding failure.

Boundary:

- v3.4-G was not authorized.
- Manual scoring was not authorized.
- Full hold, frozen30, and baseline were not authorized.
- v3.4 cannot be described as passed, stable, or semantically solved.

## 7. Cross-stage Findings

Evidence-control:

- Across v3.2 to v3.4, evidence-ID control was the most stable part of the path.
- Invalid evidence IDs, hallucinated evidence IDs, blocked-ID leakage, and primary-evidence omissions were increasingly contained in later bounded observations.

Answer-structure:

- v3.4 conservative skeleton/template behavior was structurally effective.
- The five-field structure remained intact under the v3.4 bounded checks.
- Skeleton structure helps constrain answer organization, but it does not by itself solve semantic action-boundary wording.

Semantic-boundary:

- The persistent difficulty is not mainly retrieval or evidence-ID extraction.
- The persistent difficulty is generation-time wording around recovery feeding, immediate action, feeding-load adjustment, maintenance completion, and field-disposal implications.
- The failure pattern migrated across samples after narrow wording changes, which argues against continuing narrow semantic patch stacking in v3.4.

Stability:

- Regular 30q closure does not transfer automatically to hold7 core-boundary stability.
- Evidence-control stability is stronger than semantic-boundary stability.
- v3.3 and v3.4 both show that local fixes can improve some samples while leaving migration or regression risk.

## 8. Current Distance to Overall Goal

The experiment has made concrete progress toward source-grounded aquaculture QA:

- Regular-sample explanation closure was good in v3.1.
- Evidence-control became relatively strong by v3.3 and v3.4.
- v3.4 skeleton/template design improved structural consistency.

The remaining distance is concentrated in semantic-boundary reliability:

- The system still sometimes echoes or generates recovery/action wording that automatic gating treats as blocking.
- Narrow wording neutralization can improve original failures but does not yet prevent failure migration.
- The current state is not ready for broader stability, baseline comparison, or paper-level success claims.

## 9. Route Options After v3.4

Option A: `continue_to_v3_5_A_method_planning`

This route would start a planning-only stage for a different method-level approach after v3.4, rather than continuing narrow v3.4 patch stacking. It must remain planning-only until an explicit implementation instruction is given.

Option B: `stop_semantic_patch_and_enter_overall_summary_or_baseline_planning`

This route would stop local semantic patch attempts and organize the experiment as an overall summary, limitation analysis, and later baseline-planning discussion. It would not run baseline directly.

## 10. Recommendation

Recommendation: do not continue v3.4 semantic patching, do not directly implement v3.5, and do not directly run baseline, full hold, frozen30, API observation, or manual scoring.

The conservative recommendation is:

`recommend_post_v3_4_route_decision_before_any_new_experiment`

Rationale:

- v3.4 improved structure and evidence-control but did not solve semantic-boundary instability.
- v3.3 showed post-generation canonicalization was insufficient under bounded stress testing.
- v3.2 showed prompt-level residual tightening can cause regression.
- A route decision is needed before any new experiment or method implementation.

## 11. Explicit Non-claims

This review does not support the following conclusions:

- hold7 passed
- v3.4 stable
- semantic-boundary solved
- evidence-control stable under all future API conditions
- protected samples stable
- manual scoring allowed
- API observation newly completed in this phase
- v3.4-G authorized
- full hold allowed
- frozen30 allowed
- baseline allowed
- v3.5 implementation authorized
- production readiness
- final paper-level success claim

## 12. Recommended Next Step

Recommended next step:

`recommend_post_v3_4_route_decision_only`

The next step should choose between the post-v3.4 route options before any new experiment, implementation, baseline, manual scoring, full hold, or frozen30 activity.

## 13. Readiness Decision

Decision:

`ready_for_post_v3_4_route_decision_only`
