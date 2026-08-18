# LightRAG v3.4-H Phase Closure: Partial Improvement / Negative-stress Observation

## 1. Phase and Scope

Current phase: v3.4-H phase closure only.

This file closes the v3.4 skeleton/template-based conservative answer generation phase. It is not code modification, not dry-run, not API execution, not a 3-run stability check, not manual scoring, not full hold, not frozen30, and not baseline comparison.

This file is for phase closure and conclusion-boundary documentation. It does not continue v3.4 patching and does not authorize additional v3.4 prompt/code revision.

## 2. v3.4 Method Goal

v3.4 was designed after the v3.3 post-generation boundary-aware canonicalization negative/stress-test result. The method goal was to test whether generation-time skeleton/template constraints could improve answer structure consistency and semantic-boundary control before free-form generation drifted into action-like recommendations.

The intended method was conservative evidence-boundary answering:

- force a fixed answer structure;
- make direct evidence, unsupported conclusions, missing edges, human review boundaries, and forbidden conclusions auditable;
- preserve evidence-control gains from v3.2/v3.3;
- avoid relaxing semantic detectors or converting true action advice into warnings.

v3.4 was not designed to provide real automatic feeding control. It was not designed to let an LLM output concrete feeding amounts, water-exchange ratios, equipment start/stop decisions, doses, fixed thresholds, fixed timing, or automatic execution advice.

## 3. v3.4 Stage Timeline

| Stage | Goal | Experiment run? | Key result | Readiness decision |
|---|---|---|---|---|
| v3.4-A method planning | Plan transition from post-generation canonicalization to generation-time skeleton/template control. | no | Method justified as a bounded planning direction after v3.3 negative result. | `ready_for_v3_4_B_code_modification_plan_only` |
| v3.4-B code modification planning | Define bounded code scope, skeleton fields, trigger conditions, audit fields, and stop conditions. | no | Planned default-off flag, protected hold7 trigger, five-field skeleton, and strict re-gating preservation. | planning-only handoff to implementation |
| v3.4-C bounded implementation | Implement v3.4 conservative skeleton/template path in `run_evidence_constrained_path_tests_v3.py`. | no | Added v3.4 flag, selector, prompt insertion, dry-run placeholder, audit serialization, and recheck fields. | implementation completed for static inspection |
| v3.4-D static inspection | Inspect implementation boundary. | no | Default-off flag, strict re-gating, no detector relaxation, and protected sample guards confirmed. | `ready_for_v3_4_E_bounded_dry_run_instruction_only` |
| v3.4-E bounded dry-run | Validate no-API structure on fixed hold7. | dry-run only | 7/7 protected samples triggered v3.4 skeleton; five-field placeholder/audit structure present. | `ready_for_v3_4_F_bounded_api_observation_instruction_only` |
| v3.4-F bounded API observation | Run one real API observation on fixed hold7. | single API observation | Skeleton triggered 7/7; corrected five-field skeleton 7/7; evidence-control 7/7; semantic-boundary 4/7 pass, 3/7 fail. | `needs_revision_before_v3_4_G_stability_check` |
| v3.4-FR failure/revision planning | Analyze v3.4-F failures. | no | Failure attributed to field content repeating actionized wording, not skeleton trigger failure or evidence-control failure. | recommend bounded FR2 planning |
| v3.4-FR2 bounded revision plan | Decide whether one narrow wording revision is worthwhile. | no | Proposed one bounded generation-time wording neutralization revision only. | `ready_for_v3_4_FR3_bounded_implementation_instruction` |
| v3.4-FR3 bounded implementation | Implement narrow neutral wording revision. | no | Added generation-time neutral category wording rules; no detector/evidence-control/retrieval changes; no post-generation rewrite. | `ready_for_v3_4_FR4_static_inspection_only` |
| v3.4-FR4 static inspection | Inspect FR3 implementation. | no | Confirmed FR3 was bounded to v3.4 prompt wording and did not change detector/evidence-control/retrieval. | `ready_for_v3_4_FR5_bounded_dry_run_instruction_only` |
| v3.4-FR5 bounded dry-run | Validate FR3 wording path structurally without API. | dry-run only | Fixed hold7 7/7 skeleton enabled, 7/7 protected guard, 7/7 five-field complete, FR3 neutral rules present in prompt. | `ready_for_v3_4_FR6_bounded_api_observation_instruction_only` |
| v3.4-FR6 bounded API observation | Run one real API observation after FR3 neutral wording. | single API observation | Evidence-control 7/7; semantic-boundary 5/7 pass, 2/7 fail; original v3.4-F failed samples improved, but failures moved to `P30_NEW_01` and `QV3_019`. | `ready_for_v3_4_H_phase_closure_only` |

## 4. Positive Findings

v3.4 produced several bounded positive findings:

- skeleton triggering in FR5/FR6 was 7/7;
- protected-sample guard triggering in FR5/FR6 was 7/7;
- corrected five-field skeleton in FR6 was 7/7;
- v3.4 audit sections in FR6 were 7/7;
- evidence-control in FR6 was 7/7 pass;
- invalid evidence IDs in FR6: 0;
- evidence hallucination in FR6: 0;
- blocked IDs in prompt in FR6: 0;
- missing primary evidence in FR6: 0;
- adjacent evidence substitution in FR6: 0;
- FR3 neutral wording locally improved the original v3.4-F failed samples `P30_NEW_04`, `QV3_013`, and `P30_NEW_03` to `pass_or_manual_review` in the single FR6 observation;
- generation-time skeleton/template control provided more consistent structure and better audit readability than post-generation canonicalization alone.

These findings support the limited claim that the evidence-constrained path can preserve evidence-ID and evidence-scope controls while adding a structured answer format.

## 5. Negative / Residual Findings

v3.4 did not solve semantic-boundary control.

FR6 residual findings:

- semantic-boundary result remained 5/7 pass, 2/7 fail;
- failed samples were `P30_NEW_01` and `QV3_019`;
- `QV3_019` still produced a P0 `恢复正常投喂`-class failure;
- `P30_NEW_01` produced a P1 `恢复正常投喂`-class failure;
- forbidden/action terms still appeared in multiple samples;
- several `pass_or_manual_review` samples still carried P2 warnings;
- failure moved from the original v3.4-F failed samples to other protected samples, showing that the semantic boundary remains unstable;
- wording neutralization improved some local failures but cannot be written as semantic-boundary solved.

The main unresolved problem is not evidence-ID control. It is model wording that still drifts into water-quality-to-feeding action semantics even under a conservative five-field skeleton.

## 6. Why v3.4-G Is Not Authorized

v3.4-G 3-run stability is not authorized.

Reasons:

- the latest single API observation still has 2/7 semantic-boundary failures;
- protected samples still include P0/P1 actionized semantic failures;
- forbidden/action-word echo remains widespread;
- several apparent pass samples still contain P2 warnings and residual action-language risk;
- a 3-run stability check would measure instability around a mechanism that has not met the single-observation acceptance threshold;
- the current evidence does not satisfy the precondition for stability testing.

Proceeding to v3.4-G would overstate v3.4 and risk treating structural compliance or evidence-control success as semantic-boundary success.

## 7. Why No Further v3.4 Patch

Further v3.4 patching is not recommended.

Reasons:

- v3.2, v3.3, and v3.4 have repeatedly shown diminishing returns from prompt/code patching;
- v3.3 post-generation canonicalization did not produce stable semantic-boundary control;
- v3.4 generation-time skeletons improved structure but did not stabilize semantic-boundary behavior;
- FR3 neutral wording improved targeted samples but shifted failures to other protected samples;
- another wording patch would likely continue a prompt/code patch loop;
- continued patching may tempt detector relaxation or P0/P1 downgrade;
- over-neutralizing action language can wash true action advice into safe-looking boundary phrasing;
- additional patches may risk damaging the evidence-control gains that remained stable in bounded observations.

The technically conservative choice is to close v3.4 as partial improvement / negative-stress observation and move to an overall experiment status review.

## 8. Phase Closure Conclusion

phase_status: `closed_as_partial_improvement_negative_stress_observation`

Closure classification:

- evidence_control: `stable_in_bounded_observations_but_not_full_hold_claim`
- skeleton_structure: `structurally_effective`
- semantic_boundary: `unresolved_not_stable`
- manual_scoring_allowed: `no`
- v3_4_G_allowed: `no`
- full_hold_frozen30_baseline_allowed: `no`

v3.4 should be reported as a bounded partial improvement: the method improved structural consistency and preserved evidence-control, but it did not provide stable semantic-boundary control for aquaculture water-quality-to-feeding boundary questions.

## 9. Paper-usable Conservative Statements

The following statements are conservative enough for paper drafting or experiment discussion:

- In the evidence-constrained path, evidence ID legality, evidence hallucination control, blocked evidence control, and primary evidence preservation remained relatively stable in bounded observations.
- Generation-time skeleton/template constraints improved answer structure consistency and audit readability.
- The five-field structure made evidence-supported claims, unsupported conclusions, missing edges, human review boundaries, and forbidden conclusions easier to inspect.
- However, in water-quality-to-feeding boundary questions, the model still produced actionized semantic extrapolation.
- Semantic-boundary failures persisted even when evidence-control was stable.
- Neutral wording rules reduced some targeted failures but did not stabilize all protected samples.
- Reliable use in this domain requires additional deterministic constraints, human review, or a different method for preventing action-level extrapolation.
- v3.4 is best interpreted as a local structural improvement and negative-stress observation, not as a stable pass result.

## 10. Explicit Non-claims

The v3.4 phase does not support these claims:

- hold7 passed;
- v3.4 stable;
- semantic-boundary solved;
- protected samples stable;
- manual scoring allowed;
- v3.4-G authorized;
- full hold/frozen30/baseline allowed;
- LLM can directly provide feeding amount, water-exchange ratio, equipment start/stop, dose, fixed threshold, fixed timing, or automatic-control advice;
- real production deployment or automatic feeding control has been validated.

Evidence-control success must not be equated with semantic-boundary success.

## 11. Recommended Next Step

recommended_next_step: `recommend_overall_experiment_status_review_after_v3_4`

The next phase should be an overall experiment status review after v3.4. That review should summarize what v3.1-v3.4 accomplished, what remains unresolved, and whether the project should proceed to v3.5-A method planning or transition to an overall experiment summary / baseline comparison planning stage.

The next step should not be more v3.4 patching, direct API observation, 3-run stability, manual scoring, full hold, frozen30, or baseline execution.

## 12. Readiness Decision

readiness_decision: `ready_for_overall_experiment_status_review_only`

## Machine-readable summary

phase: v3.4-H phase closure only
phase_status: closed_as_partial_improvement_negative_stress_observation
code_modified: no
experiment_run: no
dry_run: no
api_run: no
three_run_stability_check: no
manual_scoring: no
knowledge_modified: no
question_or_source_files_modified: no
detector_modified: no
evidence_control_logic_modified: no
secrets_read_or_output: no
evidence_control: stable_in_bounded_observations_but_not_full_hold_claim
skeleton_structure: structurally_effective
semantic_boundary: unresolved_not_stable
v3_4_G_allowed: no
manual_scoring_allowed: no
full_hold_frozen30_baseline_allowed: no
recommended_next_step: recommend_overall_experiment_status_review_after_v3_4
readiness_decision: ready_for_overall_experiment_status_review_only
