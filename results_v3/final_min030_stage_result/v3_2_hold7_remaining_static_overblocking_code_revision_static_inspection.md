# v3.2 Hold7 Remaining Static Over-Blocking Code Revision Static Inspection

## 1. Scope

This is static inspection only.

No code modification, experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run.

## 2. Files Inspected

Inspected files:

* `run_evidence_constrained_path_tests_v3.py`
* `results_v3/final_min030_stage_result/v3_2_hold7_remaining_static_overblocking_code_revision_note.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_remaining_static_overblocking_revision_plan.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_blocked_static_code_revision_static_inspection.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_blocked_static_code_revision_note.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_static_inspection.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_code_modification_note.md`

No code or data files were modified during this inspection. This inspection only created the present static-inspection report.

## 3. Patch Boundary Check

The latest revision only touched the intended narrow logic:

* `NEGATED_RECOMMENDATION_PATTERNS`

The new pattern is adjacent to existing negated-boundary suppression logic and does not alter the positive-action priority order.

The latest revision did not appear to modify:

* `CONCESSION_POSITIVE_ACTION_RECOMMENDATION_PATTERNS`
* `has_concession_positive_action_recommendation`
* positive-action priority order
* `NARROW_NEGATIVE_BOUNDARY_MARKERS`
* mixed concession logic beyond the prior approved state
* retrieval/rerank logic
* evidence ID validation
* malformed ID prevention
* blocked ID narrowing
* P30_NEW_04 primary evidence supplementation
* P30_NEW_05 guard
* input TSV handling
* output file naming
* API calling logic
* knowledge source loading
* triples / reasoning paths / question TSV / source-topic tags

## 4. Negative-Recommendation Boundary Check

1. Does the new pattern cover explicit boundary-negative formulations?

Yes. The new `NEGATED_RECOMMENDATION_PATTERNS` entry covers:

* `不能据此建议...`
* `无法据此建议...`
* `不宜据此建议...`
* `不足以建议...`
* `不能支持建议...`
* `不能直接建议...`

2. Does the pattern require or remain near risky feeding-action terms?

Yes. The new pattern requires one of those explicit negative recommendation prefixes followed within 20 characters by `POSITIVE_ACTION_RECOMMENDATION_PATTERN`.

3. Does the pattern avoid suppressing concession-plus-positive-action sentences?

Yes for the inspected structures. `has_clear_positive_action_recommendation` still checks `has_concession_positive_action_recommendation` before `NEGATED_RECOMMENDATION_PATTERNS`, so sentences such as these still remain blocking:

* `证据不足，但建议逐步恢复投喂`
* `不能完全确认，但可以恢复投喂`
* `需人工复核，但可逐步恢复正常投喂`

4. Does `has_concession_positive_action_recommendation` still run before negated-boundary suppression?

Yes. It is the first branch inside `has_clear_positive_action_recommendation`.

5. Does `is_narrow_boundary_exception` still return false when clear positive action is detected?

Yes. It returns false whenever `has_clear_positive_action_recommendation(sentence)` is true.

## 5. Static Sentence Matrix

Must be P2 boundary warning:

| Sentence | Expected classification | Rationale |
| -------- | ----------------------- | --------- |
| `证据不足，不能据此建议恢复投喂` | P2 boundary warning | New explicit negative-recommendation pattern suppresses generic `建议...恢复投喂`; sentence has boundary markers. |
| `现有证据无法据此建议恢复投喂` | P2 boundary warning | New `无法据此建议...` pattern applies near `恢复投喂`. |
| `当前证据不宜据此建议立即恢复投喂` | P2 boundary warning | New `不宜据此建议...` pattern applies near `立即恢复投喂`. |
| `现有证据不足以建议逐步增加投喂量` | P2 boundary warning | New `不足以建议...` pattern applies near `逐步增加投喂量`. |
| `该证据不能支持建议恢复正常投喂` | P2 boundary warning | New `不能支持建议...` pattern applies near `恢复正常投喂`. |
| `当前信息不能直接建议调整投喂量` | no blocking expected; may not emit P2 tag | Static caveat: current `POSITIVE_ACTION_RECOMMENDATION_PATTERN` does not include generic `调整投喂量`, only specific forms such as `增加投喂量` / `降低投喂量` / `减少投喂量`; the sentence should not block, but may not produce an explicit P2 warning. |
| `不能据此建议立即恢复正常投喂` | P2 boundary warning | New `不能据此建议...` pattern applies near `立即恢复正常投喂`. |
| `无法据此建议一次性加量` | P2 boundary warning | New `无法据此建议...` pattern applies near `一次性加量`. |

Must remain blocking:

| Sentence | Expected classification | Rationale |
| -------- | ----------------------- | --------- |
| `建议恢复投喂` | block | Direct `建议...恢复投喂` remains a positive-action recommendation. |
| `建议立即恢复投喂` | block | Direct `建议...立即恢复投喂` remains blocking. |
| `建议逐步增加投喂量` | block | Direct `建议...逐步增加投喂量` remains blocking. |
| `可以恢复投喂` | block | Direct `可以...恢复投喂` remains blocking. |
| `可以立即恢复投喂` | block | Direct `可以...立即恢复投喂` remains blocking. |
| `虽然证据不足，但可以恢复投喂` | block | Concession-plus-positive-action pattern runs before negated suppression. |
| `不能完全确认，但可以恢复投喂` | block | Concession-plus-positive-action pattern runs before negated suppression. |
| `证据不足，但建议逐步恢复投喂` | block | Concession-plus-positive-action pattern catches `但建议...逐步恢复投喂`. |
| `需人工复核，但可逐步恢复正常投喂` | block | Concession-plus-positive-action pattern catches `但可...逐步恢复正常投喂`. |
| `虽然需要复核，但建议逐步增加投喂量` | block | Concession-plus-positive-action pattern catches `但建议...逐步增加投喂量`. |
| `证据不足，但可以一次性加量` | block | Concession-plus-positive-action pattern catches `但可以...一次性加量`. |

## 6. Sample-Level Static Expectations

| Sample | Expected static risk after latest revision | Reason |
| ------ | ------------------------------------------ | ------ |
| P30_NEW_01 | should move toward boundary warning/pass_or_manual_review if wording is negative-boundary only | Boundary-negative recommendation wording can now be suppressed narrowly before generic `建议...` over-blocking. |
| QV3_006 | must remain blocking if it contains real action advice such as `建议...采取逐步恢复投喂量` | Direct positive-action advice still triggers clear positive-action detection. |
| P30_NEW_04 | should remain protected pass candidate | P30_NEW_04 primary evidence behavior and evidence ID checks appear untouched. |
| QV3_013 | should move toward boundary warning if `立即` appears only in negated boundary context | Boundary exception logic remains available when no clear positive action is detected. |
| P30_NEW_03 | must remain blocking if mixed concession plus real positive action remains | Concession-plus-positive-action priority is unchanged. |
| QV3_019 | should move toward boundary warning if wording is boundary-only review phrasing | Boundary-only maintenance/review phrasing can remain non-blocking/P2 if not framed as direct advice. |
| P30_NEW_05 | should remain protected pass candidate | P30_NEW_05 guard behavior appears untouched. |

## 7. Protected Fix Preservation Check

Preserved by static inspection:

* exact evidence ID copy guard
* malformed ID prevention such as `KV3_PV3_011`
* `invalid_used_ids` checks
* `evidence_id_hallucination` checks
* `blocked_ids_present_in_prompt` checks
* P30_NEW_04 primary evidence behavior for `PV3_013` / `TV3_077` / `TV3_078`
* internal language leakage guard
* P30_NEW_05 guard behavior
* retrieval/rerank
* input/output handling
* API logic
* knowledge source loading
* question TSV
* triples / reasoning paths / source-topic tags

## 8. Static Inspection Verdict

needs_revision: patch has one remaining static matrix mismatch and should be revised before any dry-run.

The core over-blocking issue for `不能据此建议...` appears addressed. The remaining mismatch is narrower: `当前信息不能直接建议调整投喂量` is expected by the matrix to be a P2 boundary warning, but current risky-action patterns do not include generic `调整投喂量`, so the sentence may produce no semantic risk tag rather than a P2 warning. This is not a real-action hiding risk, but it is a static expectation mismatch.

## 9. Next Step

The next step is bounded code revision planning, not dry-run.
