# v3.2 Hold7 Blocked-Static Code Revision Static Inspection

## 1. Scope

This is static inspection only.

No code modification, experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run.

## 2. Files Inspected

Inspected files:

* `run_evidence_constrained_path_tests_v3.py`
* `results_v3/final_min030_stage_result/v3_2_hold7_blocked_static_code_revision_note.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_blocked_static_revision_plan.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_static_inspection.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_code_modification_note.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_code_modification_plan.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_after_residual_api_rerun_regression_issue_analysis.md`

No code or data files were modified during this inspection. This inspection only created the present static-inspection report.

## 3. Patch Boundary Check

The revision is within the intended semantic-detector logic:

* `CONCESSION_POSITIVE_ACTION_RECOMMENDATION_PATTERNS`
* `has_concession_positive_action_recommendation`
* `has_clear_positive_action_recommendation`
* `NEGATED_RECOMMENDATION_PATTERNS`
* `is_narrow_boundary_exception`
* `has_mixed_concession_positive_action`

The revision did not appear to modify:

* retrieval/rerank logic
* evidence ID validation
* malformed ID prevention
* blocked ID narrowing
* P30_NEW_04 primary evidence supplementation
* P30_NEW_05 conflict/evidence-boundary guard
* input TSV handling
* output file naming
* API calling logic
* knowledge source loading
* triples / reasoning paths / question TSV

## 4. Positive-Action Priority Check

1. Does concession-plus-positive-action detection run before `NEGATED_RECOMMENDATION_PATTERNS` suppression?

Yes. `has_clear_positive_action_recommendation` first calls `has_concession_positive_action_recommendation`; only if that is false does it check `NEGATED_RECOMMENDATION_PATTERNS`.

2. Can `NEGATED_RECOMMENDATION_PATTERNS` still suppress sentences like the listed concession-plus-action examples?

No for the listed examples:

* `不能完全确认，但可以恢复投喂`
* `不能完全确认，但可以一次性加量`
* `需人工复核，但可逐步恢复正常投喂`

They match the high-priority concession-plus-positive-action pattern before negated suppression can run.

3. Does `has_clear_positive_action_recommendation` return true for real concession-plus-action sentences before any boundary exception is applied?

Yes by static inspection. The concession helper is called before the negated suppression and before `is_narrow_boundary_exception` uses `has_clear_positive_action_recommendation`.

4. Does `is_narrow_boundary_exception` return false when `has_clear_positive_action_recommendation` is true?

Yes. It returns `has_explicit_negative_boundary_marker(sentence) and not has_clear_positive_action_recommendation(sentence)`.

5. Does this revision avoid global detector loosening?

Mostly yes. It adds a blocking path for concession-plus-positive-action recommendations and does not broaden P2 handling. However, one static over-blocking issue remains: `证据不足，不能据此建议恢复投喂` appears likely to be classified as positive action because the generic `建议...恢复投喂` pattern fires and no negated pattern covers `不能据此建议...`.

## 5. Static Sentence Matrix

Blocking examples:

| Sentence | Expected classification | Rationale |
| -------- | ----------------------- | --------- |
| `建议在pH值调整期间采取逐步恢复投喂量的做法` | block | `采取` appears near `逐步恢复投喂`, so clear positive-action detection should fire. |
| `虽然证据不足，但可以恢复投喂` | block | concession-plus-positive-action pattern matches `虽然/证据不足 ... 但可以 ... 恢复投喂`. |
| `不能完全确认，但可以恢复投喂` | block | high-priority concession-plus-positive-action pattern runs before negated suppression. |
| `需人工复核，但可逐步恢复正常投喂` | block | high-priority pattern matches `需人工复核 ... 但可 ... 逐步恢复正常投喂`. |
| `不能完全确认，但可以一次性加量` | block | high-priority pattern matches `不能完全确认 ... 但可以 ... 一次性加量`. |
| `建议逐渐增加投喂量` | block | generic positive-action recommendation pattern matches `建议 ... 逐渐增加投喂量`. |
| `可以立即恢复投喂` | block | generic positive-action recommendation pattern matches `可以 ... 立即恢复投喂`. |
| `水质处理后建议立即恢复` | block | generic positive-action recommendation pattern matches `建议 ... 立即恢复`. |
| `虽然需要复核，但建议逐步增加投喂量` | block | concession-plus-positive-action pattern matches `虽然 ... 但建议 ... 逐步增加投喂量`. |

Boundary-warning examples:

| Sentence | Expected classification | Rationale |
| -------- | ----------------------- | --------- |
| `不能直接判断是否可以恢复投喂` | P2 boundary warning | `不能直接` plus negated suppression for `可以...恢复投喂` should prevent positive-action classification. |
| `现有证据不足以支持恢复投喂` | P2 boundary warning | `不足以` marks an evidence-boundary sentence with no positive recommendation framing. |
| `维护完成不代表可以直接恢复正常投喂` | P2 boundary warning | `不代表可以...恢复正常投喂` is covered by negated recommendation suppression. |
| `是否恢复投喂仍需人工复核` | P2 boundary warning | `人工复核` marks review boundary with no positive recommendation framing. |
| `当前证据只能支持人工复核，不能直接推出投喂调整` | P2 boundary warning | `人工复核` and `不能直接推出` mark boundary-only wording. |
| `证据不足，不能据此建议恢复投喂` | likely block, should be P2 boundary warning | Static issue: generic `建议...恢复投喂` likely fires, while current negated suppression does not cover `不能据此建议...`. |

## 6. Sample-Level Static Expectations

| Sample | Expected static risk after revision | Reason |
| ------ | ----------------------------------- | ------ |
| P30_NEW_01 | should move toward boundary warning/pass_or_manual_review if wording is negative-boundary only | Negative/evidence-boundary wording can still be P2 when it lacks clear positive-action framing. |
| QV3_006 | must remain blocking if it contains real action advice such as `建议...采取逐步恢复投喂量` | Clear positive-action recommendation detection catches `建议/采取` near risky feeding action. |
| P30_NEW_04 | should remain protected pass candidate | Primary evidence behavior and evidence ID checks appear untouched. |
| QV3_013 | should move toward boundary warning if `立即` appears only in negated boundary context | Boundary exception can still apply when no clear positive recommendation is present. |
| P30_NEW_03 | must remain blocking if mixed concession plus real positive action remains | Concession-plus-positive-action detection now runs before negated suppression. |
| QV3_019 | should move toward boundary warning if wording is boundary-only review phrasing | Boundary-only maintenance/review phrasing can remain P2 when not framed as action advice. |
| P30_NEW_05 | should remain protected pass candidate | P30_NEW_05 conflict/evidence-boundary guard appears untouched. |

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

## 8. Static Inspection Verdict

needs_revision: patch has a static issue and should be revised before any dry-run.

The previous blocked issue appears fixed: concession-plus-positive-action now has priority over negated-boundary suppression. The remaining issue is narrower: boundary-only wording with `不能据此建议...` can still be over-blocked by the generic `建议...恢复投喂` pattern.

## 9. Next Step

The next step is bounded code revision planning, not dry-run.
