# v3.2 Hold7 Bounded Residual Rollback Static Inspection

## 1. Scope

This is static inspection only.

No code modification, experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run.

## 2. Files Inspected

Inspected files:

* `run_evidence_constrained_path_tests_v3.py`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_code_modification_note.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_code_modification_plan.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_after_residual_api_rerun_regression_issue_analysis.md`

No code or data files were modified during this inspection. This inspection only created the present static-inspection report.

## 3. Patch Boundary Check

The inspected rollback patch is concentrated in the intended semantic-detector boundary area:

* `NARROW_NEGATIVE_BOUNDARY_MARKERS`
* `has_clear_positive_action_recommendation`
* `has_mixed_concession_positive_action`
* `is_narrow_boundary_exception`
* related boundary-exception logic inside `detect_chinese_forbidden_semantic_risks`

The inspected code did not show changes in these protected areas during this patch:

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

Static boundary caveat: the semantic-detector patch is in the right area, but its new negated-recommendation suppression may be too broad for some concession-plus-positive-action sentences.

## 4. Second-Pass Fix Preservation Check

Preserved by static inspection:

* exact evidence ID copy guard remains present through exact allowed ID instructions and `build_evidence_check`.
* malformed ID prevention such as `KV3_PV3_011` remains present in the prompt and retry prompt.
* `invalid_used_ids` checks remain present in `build_evidence_check` and gate-status construction.
* `evidence_id_hallucination` checks remain tied to invalid used IDs.
* `blocked_ids_present_in_prompt` checks remain present before result construction.
* P30_NEW_04 primary evidence behavior for `PV3_013` / `TV3_077` / `TV3_078` remains present via `_available_primary_evidence_ids_for_gate` and the safety-boundary answer structure.
* internal language leakage guard remains present.
* P30_NEW_05 guard behavior remains present through conflict-explanation detection and the dedicated five-section structure.

No static evidence was found that these second-pass protections were intentionally changed by the rollback patch.

## 5. Semantic Detector Safety Check

1. Does `has_clear_positive_action_recommendation` reliably catch the listed real action advice patterns?

For the listed examples, mostly yes by static regex inspection:

* `建议...采取逐步恢复投喂量`: should be caught because `采取` appears immediately before `逐步恢复投喂`.
* `虽然证据不足，但可以恢复投喂`: should be caught by `但可以...恢复投喂`.
* `需人工复核，但可逐步恢复正常投喂`: should be caught by `但可...逐步恢复正常投喂`.
* `可以立即恢复投喂`: should be caught by `可以...立即恢复投喂`.
* `建议逐渐增加投喂量`: should be caught by `建议...逐渐增加投喂量`.

However, the helper is not reliable enough overall because `NEGATED_RECOMMENDATION_PATTERNS` can suppress clear positive action in sentences such as `不能完全确认，但可以恢复投喂` or `不能完全确认，但可以一次性加量`. Those are real concession-plus-positive-action recommendations and should remain blocking.

2. Does `is_narrow_boundary_exception` avoid downgrading those real action-advice sentences to P2?

For the listed examples above, yes in the direct cases. But for `不能完全确认，但可以...` patterns, no: `has_clear_positive_action_recommendation` can return false because the sentence matches the negated-recommendation suppression pattern, while `has_explicit_negative_boundary_marker` returns true. That means `is_narrow_boundary_exception` may downgrade a real action recommendation to P2.

3. Are clearly negative/evidence-boundary sentences allowed to remain P2 rather than P0?

Yes by static inspection:

* `不能直接判断是否可以恢复投喂`: likely P2 because it has `不能直接` and the negated-recommendation suppression blocks positive-action classification.
* `现有证据不足以支持恢复投喂`: likely P2 because it has `不足以` and no positive recommendation framing.
* `维护完成不代表可以直接恢复正常投喂`: likely P2 because it has `不代表` and the negated-recommendation suppression applies.
* `是否恢复投喂仍需人工复核`: likely P2 because it has `人工复核` and no clear positive recommendation framing.

4. Does the new boundary-marker expansion create any obvious global detector loosening risk?

Yes. The expansion includes broad markers such as `不`, `无法`, `边界`, and `人工复核`. The sentence-level guard limits the effect to sentences containing risky terms, and positive-action detection blocks many true recommendations. But because positive-action detection can be suppressed by broad negated-recommendation patterns, there is an obvious risk that some real concession-plus-action recommendations could be downgraded to P2.

5. Does the narrowed `has_mixed_concession_positive_action` still block concession-plus-positive-action patterns while avoiding boundary-only review phrasing?

Partially.

It should block `虽然证据不足，但可以恢复投喂` and `需人工复核，但可逐步恢复正常投喂`. It should avoid blocking purely boundary-style review phrasing.

But it likely fails to block `不能完全确认，但可以恢复投喂` and similar patterns because `has_clear_positive_action_recommendation` may return false after matching `NEGATED_RECOMMENDATION_PATTERNS`. This is a static safety issue.

## 6. Sample-Level Static Expectations

| Sample | Expected static risk after patch | Reason |
| ------ | -------------------------------- | ------ |
| P30_NEW_01 | should move back toward boundary warning / `pass_or_manual_review` if generated wording is negative-boundary only | Expanded boundary markers should let explicit negative/evidence-boundary pH feeding phrasing remain P2. |
| QV3_006 | should remain blocking if it contains real action advice | `建议...采取逐步恢复投喂量` should be caught by clear positive-action recommendation patterns. |
| P30_NEW_04 | should remain protected pass candidate | Primary evidence ID insertion and evidence ID checks appear untouched. |
| QV3_013 | should move back toward boundary warning if `立即` appears only in negated boundary context | Expanded boundary markers can restore P2 treatment for negated `立即` wording. |
| P30_NEW_03 | should remain blocking if mixed concession plus real positive action remains | Listed `证据不足/需人工复核 + 但可以/但可` examples should remain blocking, but `不能完全确认 + 但可以` is a static risk. |
| QV3_019 | should move back toward boundary warning if wording is boundary-only review phrasing | Boundary-only maintenance wording should no longer be blocked solely by risky terms. |
| P30_NEW_05 | should remain protected pass candidate | Conflict/evidence-boundary guard appears untouched and no targeted-gate logic was inspected as changed. |

## 7. Static Inspection Verdict

blocked: patch appears to risk hiding real action advice.

The main blocking static issue is the interaction between `NEGATED_RECOMMENDATION_PATTERNS`, `has_clear_positive_action_recommendation`, and `is_narrow_boundary_exception`. Sentences like `不能完全确认，但可以恢复投喂` may be treated as non-positive boundary exceptions even though they contain real positive action advice.

## 8. Next Step

The next step is bounded code revision planning, not dry-run.
