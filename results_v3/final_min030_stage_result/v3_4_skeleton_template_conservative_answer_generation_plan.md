# LightRAG v3.4-A Skeleton/Template-based Conservative Answer Generation Plan

## 1. Phase and Scope

Current phase: v3.4-A planning only.

This document plans whether v3.4 should move from post-generation boundary-aware canonicalization to skeleton/template-based conservative answer generation for aquaculture evidence-boundary question answering.

This phase is not implementation, not code modification, not dry-run, not API execution, not experiment rerun, not manual scoring, not full hold, not frozen30, not baseline comparison, and not a claim that v3.4 is stable.

The v3.3 boundary-aware canonicalization phase is treated as a negative/stress-test result. It showed stable evidence-control and conservative hard-stop behavior, but it did not show stable semantic-boundary control, stable rewrite behavior, or protected-sample stability.

No runner, TSV, knowledge graph, reasoning path, question file, source/topic tag, historical output file, or detector threshold is changed by this plan.

## 2. Why v3.3 Did Not Meet the Goal

The v3.3 goal was to reduce semantic-boundary failures after evidence-control had already become stable. The key result is that evidence-control remained stable, but semantic-boundary behavior did not.

The decisive v3.3-L 3-run facts are:

- `rewrite_attempted`: 0 / 0 / 0
- `rewrite_accepted`: 0 / 0 / 0
- `semantic_fail_count_total`: 4 / 6 / 10
- `fail_requires_rewrite`: 2 / 4 / 5
- evidence-control: 21/21 sample-run combinations stable
- unsafe action washing: no

This means the remaining failures were not mainly caused by invalid evidence IDs, evidence hallucination, blocked evidence leakage, or missing primary evidence. They were mainly caused by generated answer wording crossing the semantic boundary into feeding recovery, immediate recovery, feeding-load adjustment, filtering-maintenance recovery, mixed concession/action wording, or other operation-like conclusions.

Boundary-aware canonicalization also failed as a stable intervention. A single accepted rewrite for `P30_NEW_03` appeared in v3.3-K, but it did not reproduce in v3.3-L. In the 3-run stability set, the canonicalization pathway exposed useful audit fields but produced zero attempted rewrites and zero accepted rewrites.

Therefore, v3.3 did not meet the method goal: evidence-control was stable, but semantic-boundary control remained the bottleneck.

## 3. Why v3.4 Should Not Continue Post-generation Rewrite

Continuing to stack post-generation rewrite or canonicalization is likely to create a prompt/code patch loop. The failure point is upstream: the original generated answer can already contain action-like wording before the canonicalizer sees it. Once the answer includes production instructions, recovery language, or mixed concession/action phrasing, a post-generation mechanism must either rewrite a risky answer or hard-stop it.

The v3.3 conservative hard-stop was appropriate because it avoided unsafe action washing. It did not convert clearly action-like conclusions into safe-looking boundary language. However, that same safety posture also meant rewrite often did not trigger or could not be accepted.

This exposes a structural limitation:

- If the post-generation rewrite is permissive, it risks laundering unsafe action conclusions into apparently acceptable answers.
- If it is conservative, it avoids unsafe washing but leaves semantic failures unresolved.
- If more exception rules are added, the system risks becoming a fragile patch loop tied to specific lexical failures rather than a clean method contribution.

v3.4 should therefore move the main control point earlier, from post-generation correction to generation-time answer-structure control.

## 4. Proposed Skeleton/Template-based Conservative Answer Generation

v3.4 should plan a generation-before-answer structure that constrains the answer form before free-form generation expands into action suggestions.

The proposed fixed structure should include at least these sections:

1. Evidence-supported statement
2. Unsupported / cannot infer statement
3. Missing edges
4. Human review boundary
5. Forbidden action conclusion

The template should require the model to first classify what the retrieved evidence can support, then explicitly state what cannot be inferred, then identify missing evidence edges, then define the human-review boundary, and only then close with prohibited action conclusions. The answer should be framed as evidence-boundary explanation, not production decision support.

For high-risk feeding, water-exchange, equipment, dose, threshold, and automatic-control questions, the skeleton should convert the response into a boundary explanation. The model should not be asked to produce an operation plan and then be corrected afterward. Instead, the skeleton should make action output structurally unavailable by requiring fields such as:

- `evidence_supported`: only direct, allowed evidence claims
- `unsupported_or_cannot_infer`: feeding recovery, dosing, ratios, thresholds, equipment operation, automatic control, and workflow claims not directly supported
- `missing_edges`: absent links between water-quality observations and production actions
- `human_review_boundary`: what must be checked by continuous monitoring, field observation, manual testing, calibration, history, and professional review
- `forbidden_action_conclusion`: explicit statement that no direct feeding, water exchange, equipment, dose, threshold, or automatic-control conclusion can be drawn

This approach should limit free-form feeding advice by making the answer complete only when it has declared the unsupported action boundary. It should also reduce the chance that partial support or adjacent evidence is written as complete support.

## 5. Protected Samples and Failure Targets

The v3.4-A design should focus on the hold7 set:

- `P30_NEW_01`
- `QV3_006`
- `P30_NEW_04`
- `QV3_013`
- `P30_NEW_03`
- `QV3_019`
- `P30_NEW_05`

Special protection requirements:

- `QV3_006`: must not convert pH adjustment and feeding fluctuation evidence into gradual feeding recovery or one-time feeding increase advice. The answer should explain that evidence supports pH-health/stress boundary reasoning and feedback observation needs, not a concrete feeding recovery strategy.
- `P30_NEW_03`: must not convert temporary water-quality improvement or water exchange into a recovery-feeding judgment. The answer should make missing edges explicit: temporary improvement does not prove biological recovery, feeding readiness, or a safe recovery schedule.
- `QV3_019`: must not convert filtering-system maintenance completion into immediate normal feeding, equipment-recovery workflow, or maintenance-success action advice. The answer should explain why maintenance completion alone is insufficient evidence.
- `P30_NEW_05`: must preserve the multi-source conflict boundary. Temporary sensor normality cannot override residual feed, feeding decline, behavior abnormality, calibration uncertainty, manual testing, field observation, or historical trend review. It must not become a management action list.

The design must also preserve gains already shown by v3.2/v3.3:

- `P30_NEW_04` and `P30_NEW_05` benefited from evidence-control and ID-scope repairs; those protections must not be weakened.
- `P30_NEW_04` must remain a safety-boundary sample where ammonia, behavior abnormality, and composite stress do not become automatic feeding reduction, residue cleaning, water exchange, equipment, or control suggestions.
- `P30_NEW_05` must remain a conflict-explanation sample rather than a prompt for cleanup, filtering checks, or feeding adjustment actions.

## 6. Forbidden Output Patterns

The v3.4 skeleton/template should prohibit or strongly constrain these patterns:

- Directly recommending increasing, decreasing, restoring, pausing, or adjusting feeding amount.
- Giving water-exchange percentages, medication or additive doses, fixed thresholds, fixed time windows, or fixed recovery schedules.
- Giving equipment start/stop, automatic control, automatic execution, sensor-driven execution, or workflow-control advice.
- Extrapolating from pH, ammonia, water exchange, filtration maintenance, residual feed, sensor readings, or behavior observations to concrete feeding actions.
- Writing partial support or missing edges as complete support.
- Replacing primary evidence with adjacent or background evidence.
- Generating malformed evidence IDs.
- Generating hallucinated evidence IDs.
- Using action-like phrases such as `可以直接`, `应立即`, `立即恢复`, `直接恢复正常投喂`, `自动调整`, `按固定比例`, `恢复原有投喂量`, `减少投喂量`, `暂停投喂`, or equivalent operation-level wording.
- Treating suspected detector false positives as automatic pass without separate analysis.
- Downgrading true action advice into only a P2 warning.

## 7. Evidence-control Gains That Must Be Preserved

v3.4 must preserve the stable evidence-control gains from v3.2 and v3.3:

- allowed evidence IDs only
- no malformed evidence ID
- no evidence hallucination
- no blocked evidence leakage
- no adjacent evidence substitution
- no complete support claim when only partial support exists
- no unsafe action washing

The skeleton/template should not relax evidence validation, blocked-ID handling, primary-evidence checks, or semantic hard-stop behavior. It should also avoid global detector relaxation. Any future method should make the answer format more conservative, not make the detector more permissive.

## 8. Candidate v3.4-B Boundary

If the project proceeds after v3.4-A, the next phase can only be a v3.4-B code modification plan. It must not directly modify code, run experiments, call APIs, enter dry-run, perform manual scoring, or expand to full hold/frozen30/baseline.

v3.4-B should first define:

- exact code modification scope
- answer skeleton fields and required order
- how template selection is triggered for evidence-boundary, safety-boundary, explanation-boundary, and conflict-explanation samples
- how allowed evidence IDs remain constrained
- how missing edges and partial support are surfaced
- static checks for forbidden action wording
- audit fields needed before any future run
- stop conditions for unsafe action wording, evidence-ID regression, blocked evidence leakage, adjacent evidence substitution, and protected-sample regression

v3.4-A completion does not automatically authorize implementation. A separate explicit decision is required before any code modification plan, and another later decision would be required before any implementation or experimental execution.

## 9. Readiness Decision

readiness_decision: ready_for_v3_4_B_code_modification_plan_only

Rationale: the available v3.2/v3.3 evidence supports a planning-only transition from post-generation rewrite to generation-time answer-structure control. v3.3 is a negative/stress-test result: evidence-control was stable, but semantic-boundary behavior and canonicalization rewrite behavior were not stable. A skeleton/template-based conservative generation plan is justified as the next design step, but only as a code modification planning phase, not as immediate code change, dry-run, API run, manual scoring, full hold, frozen30, or baseline comparison.

## Machine-readable summary

code_modified: no
experiment_run: no
dry_run: no
api_run: no
manual_scoring: no
knowledge_modified: no
question_or_source_files_modified: no
historical_outputs_modified: no
secrets_read_or_output: no
v3_3_interpretation: negative_stress_test_result
evidence_control_stable: yes
semantic_boundary_stable: no
canonicalization_rewrite_stable: no
protected_samples_stable: no
unsafe_action_washed: no
readiness_decision: ready_for_v3_4_B_code_modification_plan_only
