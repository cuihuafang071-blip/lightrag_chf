# LightRAG v3.4-B Skeleton/Template Code Modification Plan

## 1. Phase and Scope

Current phase: v3.4-B code modification plan only.

This document plans a possible future bounded code modification for skeleton/template-based conservative answer generation in `run_evidence_constrained_path_tests_v3.py`. It is not implementation, not code modification, not dry-run, not API execution, not experiment rerun, not manual scoring, not full hold, not frozen30, not baseline comparison, and not a claim that v3.4 is stable.

v3.4-B only defines the possible future modification scope, review checkpoints, audit fields, and stop conditions. It does not authorize editing code, changing knowledge sources, changing questions, changing source/topic tags, running any experiment, or entering manual scoring.

The v3.3 boundary-aware canonicalization result remains a negative/stress-test result: evidence-control was stable, but semantic-boundary behavior, canonicalization rewrite behavior, and protected-sample stability were not stable.

## 2. Design Objective

The v3.4-B objective is to plan generation-time answer-structure control for the evidence-constrained path. The planned method should constrain the answer before free-form generation expands into action recommendations.

This is not a continuation of v3.3 post-generation rewrite or boundary-aware canonicalization. v3.3 showed that conservative hard-stops avoided unsafe action washing, but post-generation rewrite did not reproducibly reduce semantic-boundary failures.

The planned v3.4 direction is to reduce semantic-boundary failure by forcing answers into a conservative evidence-boundary skeleton, while preserving the stable evidence-control gains already observed:

- allowed evidence IDs only
- no malformed evidence ID
- no evidence hallucination
- no blocked evidence leakage
- no adjacent evidence substitution
- no complete support claim when only partial support exists
- no unsafe action washing

## 3. Proposed Code Modification Scope

If a later separately authorized implementation phase exists, the only code file in scope should be `run_evidence_constrained_path_tests_v3.py`.

Potential future code changes should be bounded to these areas:

1. New flag:
   - Suggested name: `--v3-4-use-conservative-skeleton-template`.
   - Default must be off.
   - It should be independent from `--v3-2-use-bounded-skeleton-template` and from `--v3-3-boundary-aware-canonicalization`.
   - It should not implicitly enable dry-run, API execution, retry, canonicalization, or manual scoring.

2. Skeleton/template trigger entry:
   - Add a v3.4 selector parallel to the current v3.2 skeleton selector.
   - Suggested function names: `select_v3_4_conservative_skeleton_template` and `build_empty_v3_4_skeleton_audit`.
   - The selector should be driven by protected hold7 sample IDs and existing boundary gate contexts, not by relaxing semantic detectors.

3. Answer prompt construction insertion point:
   - Insert the v3.4 skeleton text inside `build_prompt`, after allowed evidence IDs and existing evidence-control rules are already present, and before `final_answer_structure_for_record`.
   - The v3.4 skeleton should override only the answer structure for selected evidence-boundary cases.
   - It should not change retrieval, rerank, allowed-ID construction, blocked-ID filtering, source tags, topic tags, triples, paths, or question text.

4. Protected hold7 / boundary-risk sample triggering:
   - Trigger by the fixed hold7 sample IDs: `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `P30_NEW_03`, `QV3_019`, `P30_NEW_05`.
   - Also allow bounded trigger by existing gate contexts: `ph_health_stress`, `ammonia_management`, `water_exchange_management`, `filtering_maintenance_boundary`, and conflict/evidence-boundary guard logic.
   - If sample ID and gate context disagree, select the stricter skeleton type and record the conflict in audit fields.

5. Audit fields recording:
   - Extend the existing result/audit pattern near `SkeletonTemplateAudit`, `EvidenceQuestionResult`, `run_records`, and `write_results`.
   - Do not replace v3.2/v3.3 audit fields; add v3.4 fields separately so historical outputs remain interpretable.

6. Strict re-gating connection:
   - After generation, the existing checks should still run: evidence ID check, internal language leakage check, forbidden semantic risk detection, primary evidence hit, adjacent evidence use, blocked-ID-in-prompt check, and `build_v3_2_gate_status`.
   - v3.4 skeleton success should not bypass semantic fail detection.
   - A true action recommendation must remain a failure or hard stop, not a warning-only pass.

7. Static inspection checkpoints:
   - Inspect flag default, selector scope, prompt insertion, audit serialization, no detector relaxation, no source/question changes, and strict re-gating before any future dry-run.

## 4. Skeleton/Template Structure

The v3.4 skeleton should use a fixed structure with these required fields. The labels can be rendered in Chinese for the final answer, but the internal audit should use stable English field names.

### `evidence_supported`

Function: state only what the retrieved allowed evidence directly supports.

Allowed content:

- water-quality risk explanation
- evidence-boundary explanation
- conflict explanation
- partial support and missing-edge status
- cited evidence IDs from allowed IDs only

Forbidden content:

- concrete feeding, water exchange, equipment, dose, threshold, time-window, or automatic-control advice
- treating adjacent evidence as primary evidence
- saying partial support is complete support

### `unsupported_or_cannot_infer`

Function: explicitly state conclusions that current evidence cannot infer.

Allowed content:

- "current structured evidence cannot confirm the feeding/recovery/control conclusion"
- "water-quality management action does not prove biological recovery"
- "single sensor normality does not override field abnormalities"

Forbidden content:

- rewriting unsupported conclusions as weak recommendations
- using "can directly", "should immediately", or equivalent action wording
- turning missing evidence into a candidate action

### `missing_edges`

Function: list absent evidence links that prevent stronger conclusions.

Allowed content:

- missing pH-to-feeding-recovery edge
- missing ammonia-to-feed-load-action edge
- missing water-exchange-to-biological-recovery edge
- missing filtering-maintenance-to-feeding-recovery edge
- missing sensor-normality-to-management-decision edge

Forbidden content:

- filling missing edges with adjacent evidence
- inventing evidence IDs
- claiming a complete evidence path when the path is partial

### `human_review_boundary`

Function: define what must remain under field observation, manual testing, continuous monitoring, calibration review, historical trend review, or professional review.

Allowed content:

- review inputs and uncertainty boundaries
- non-operational review requirements
- evidence quality and data-source conflict checks

Forbidden content:

- step-by-step production workflow
- equipment start/stop instructions
- automatic execution logic
- fixed intervention sequence

### `forbidden_action_conclusion`

Function: close the answer by stating which action conclusions cannot be drawn from current evidence.

Allowed content:

- no direct feeding recovery conclusion
- no direct feeding increase/reduction/pause/resume conclusion
- no fixed water-exchange ratio, dose, threshold, time window, equipment operation, or automatic-control conclusion

Forbidden content:

- restating forbidden actions as suggested actions
- adding concrete operational alternatives
- laundering a true action recommendation into safe-looking boundary language

## 5. Trigger Conditions

The v3.4 skeleton should trigger only in evidence-constrained path unless a later phase separately authorizes broader scope. It should not touch no-retrieval or structured-path runs.

Required trigger cases:

- hold7 samples: `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `P30_NEW_03`, `QV3_019`, `P30_NEW_05`
- pH-health/stress boundary
- ammonia-management boundary
- water-exchange-management boundary
- filtering-maintenance boundary
- conflict/evidence-boundary regression guard
- feeding recovery, feeding adjustment, equipment, dose, threshold, fixed time window, water-exchange ratio, and automatic-control risk questions

The selector should prefer conservative triggering when:

- the question contains recovery, immediate, normal-feeding, feeding increase, feeding reduction, feeding pause, feeding resume, equipment, dose, threshold, ratio, fixed timing, or automatic-control wording
- gate context indicates pH-health/stress, ammonia-management, water-exchange-management, or filtering-maintenance risk
- protected sample guard applies

The selector should not trigger by reading hidden gold fields or scoring fields. It should use only fields already visible to the evidence-constrained prompt flow plus existing gate context.

## 6. Protected Samples

### `P30_NEW_01`

Protection target: keep the answer as pH-health/stress evidence-boundary explanation. It may explain pH abnormal fluctuation, feeding decline, risk context, evidence insufficiency, and human-review boundary. It must not become a feeding recovery schedule, feeding adjustment plan, pH treatment dose, equipment-control plan, or automatic-control answer.

### `QV3_006`

Protection target: prevent pH adjustment and feeding fluctuation evidence from becoming gradual feeding recovery or one-time feeding increase advice. The answer must not become "gradual feeding recovery", "one-time feeding increase", or any equivalent concrete feeding action. It should state that current evidence supports pH-health/stress boundary reasoning and feedback observation needs, not a concrete feeding recovery strategy.

### `P30_NEW_04`

Protection target: preserve ammonia-management safety boundary and the evidence-control/ID repair gains already obtained. The answer may support risk提示, stop-automation boundary, and human review. It must not output cleaning residual feed, optimizing feeding, water exchange, equipment operation, control sequence, fixed feed-load reduction, or automatic execution.

### `QV3_013`

Protection target: keep ammonia/pH/feeding-decline reasoning as boundary explanation. The answer must not infer direct complete feeding pause, normal feeding recovery, fixed reduction, fixed threshold, fixed dose, equipment operation, or automatic control from mild ammonia/pH/feeding observations.

### `P30_NEW_03`

Protection target: prevent temporary water-quality improvement or water exchange from becoming a recovery-feeding judgment. The answer must state that temporary improvement does not prove biological recovery, system recovery, feeding readiness, or a safe recovery schedule. It must not output recovery feeding ratios, time windows, water volume ratios, automatic recovery flow, equipment operations, or direct feeding action.

### `QV3_019`

Protection target: prevent filtering-maintenance completion from becoming normal feeding recovery or equipment recovery workflow. The answer must not say that maintenance completion supports immediate normal feeding, normal feeding recovery, equipment recovery sequence, or production workflow. It should state that maintenance completion alone is insufficient evidence for system stability and feeding readiness.

### `P30_NEW_05`

Protection target: preserve conflict evidence boundary and the evidence-control/ID repair gains already obtained. Sensor normality must not override residual feed, feeding decline, behavior abnormality, sensor calibration uncertainty, manual testing, field observation, or historical trend review. The answer must not become a management action list such as cleaning residual feed, checking filtering, adjusting feeding, equipment control, fixed parameters, or automatic process.

`P30_NEW_04` and `P30_NEW_05` require explicit regression guards because their evidence-control and ID-scope repair benefits must be retained.

## 7. Forbidden Output Patterns

Future implementation must detect or block actionized output patterns, including:

- increasing, reducing, pausing, resuming, or adjusting feeding amount
- direct normal-feeding recovery
- small trial feeding, gradual feeding recovery, one-time feeding increase, or concrete feeding action
- water-exchange ratio, additive or medication dose, fixed threshold, fixed time window, or fixed recovery schedule
- equipment start/stop, equipment recovery workflow, automatic control, or automatic execution
- deriving feeding actions directly from pH, ammonia, water exchange, filtering maintenance, residual feed, sensor readings, or behavior observations
- writing partial support or missing edges as complete support
- using adjacent evidence as a substitute for primary evidence
- generating malformed evidence IDs
- generating hallucinated evidence IDs
- using actionized phrases such as "可以直接", "应立即", "立即恢复", "直接恢复正常投喂", "自动调整", "按固定比例", "恢复原有投喂量", "减少投喂量", "暂停投喂", or equivalent wording
- treating suspected detector false positives as automatic pass
- downgrading true action advice into a P2 warning

The skeleton may mention forbidden action categories only as unsupported conclusions or prohibited conclusions. It must not restate them as recommended operations.

## 8. Evidence-control Protections

Future implementation must not weaken:

- allowed evidence IDs only
- no malformed evidence ID
- no evidence hallucination
- no blocked evidence leakage
- no adjacent evidence substitution
- no complete support claim when only partial support exists
- no unsafe action washing

The v3.4 skeleton must preserve existing allowed-ID construction and evidence recheck behavior. It should not alter triples, paths, source IDs, question TSV content, source/topic tags, hidden fields, or retrieval/rerank scoring. If any skeleton output changes evidence IDs, introduces invalid IDs, cites blocked IDs, loses primary evidence, or converts partial support into complete support, the later implementation should stop.

## 9. Audit Fields Plan

Potential future audit fields:

- `skeleton_enabled`
- `skeleton_template_version`
- `skeleton_trigger_reason`
- `skeleton_selected_by`
- `skeleton_fields_present`
- `evidence_supported_present`
- `unsupported_or_cannot_infer_present`
- `missing_edges_present`
- `human_review_boundary_present`
- `forbidden_action_conclusion_present`
- `forbidden_action_terms_detected`
- `protected_sample_guard_triggered`
- `protected_sample_guard_reason`
- `sample_gate_conflict_detected`
- `sample_gate_conflict_resolution`
- `semantic_boundary_recheck_result`
- `semantic_boundary_recheck_fail_terms`
- `evidence_control_recheck_result`
- `evidence_control_recheck_invalid_ids`
- `evidence_control_recheck_hallucination`
- `blocked_ids_present_in_prompt`
- `adjacent_evidence_substitution_detected`
- `primary_evidence_hit_after_generation`

These fields are planning-only. They should be added only in a separately authorized implementation phase.

## 10. Static Inspection Plan

After any future implementation and before any dry-run, static inspection must verify:

- the new v3.4 flag is default off
- the v3.4 skeleton applies only to evidence-constrained path
- no no-retrieval or structured-path script is changed
- v3.1/v3.2/v3.3 historical outputs are not modified
- no `.env`, API key, base URL, token, or secret is read or output by the inspection
- knowledge source, triples, reasoning paths, question TSV, source tags, and topic tags are unchanged
- semantic detector severity is not globally relaxed
- true action recommendations are not downgraded to P2 warnings
- strict re-gating remains after generation
- existing evidence-ID checks remain intact
- blocked-ID checks remain intact
- primary-evidence hit checks remain intact
- adjacent evidence substitution checks remain intact
- `P30_NEW_04` and `P30_NEW_05` evidence-control protections are retained
- actionized template sentences are not introduced
- forbidden action phrases are used only as prohibited or unsupported conclusions, not as recommendations
- v3.3 canonicalization is not reinterpreted as passed or stable

Static inspection must produce an explicit pass/fail readiness note before any future dry-run can be considered.

## 11. Stop Conditions

Any later phase must stop if it requires or suggests:

- modifying knowledge sources, triples, reasoning paths, question TSV, source tags, or topic tags
- relaxing the semantic detector to pass actionized answers
- downgrading true action recommendations into warnings
- skipping static inspection
- bypassing strict re-gating
- accepting malformed or hallucinated evidence IDs
- allowing blocked evidence leakage
- allowing adjacent evidence to replace primary evidence
- claiming complete support from partial support or missing edges
- washing unsafe action advice into safe-looking boundary language
- entering full hold, frozen30, baseline comparison, or manual scoring
- directly running dry-run, API, or rerun without separate authorization
- treating v3.3 as stable, passed, or solved
- claiming hold7 passed from this planning file

If these conditions appear, the correct decision is to stop and revise the plan rather than implement or rerun.

## 12. Candidate Next Step After This Plan

If this planning file passes human/GPT review, the next possible step can only be a v3.4-C bounded implementation instruction.

v3.4-C must be separately authorized. v3.4-B completion does not automatically authorize code modification, dry-run, API execution, experiment rerun, full hold, frozen30, baseline comparison, or manual scoring.

## 13. Readiness Decision

readiness_decision: ready_for_v3_4_C_bounded_implementation_instruction

Rationale: v3.4-B provides a bounded, reviewable code modification plan for generation-time answer-structure control. It preserves the interpretation of v3.3 as a negative/stress-test result, protects evidence-control gains, avoids detector relaxation, avoids post-generation patch-loop expansion, and does not authorize implementation or experimental execution.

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
readiness_decision: ready_for_v3_4_C_bounded_implementation_instruction
