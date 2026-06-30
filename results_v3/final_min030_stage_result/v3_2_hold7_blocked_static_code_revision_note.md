# v3.2 Hold7 Blocked Static Code Revision Note

## 1. Scope

This was bounded code revision only.

No experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run.

## 2. Files Modified

* `run_evidence_constrained_path_tests_v3.py`
* `results_v3/final_min030_stage_result/v3_2_hold7_blocked_static_code_revision_note.md`

## 3. Blocked Static Issue Addressed

The previous blocked static issue was that `NEGATED_RECOMMENDATION_PATTERNS` could suppress clear positive-action detection. That could allow real concession-plus-positive-action recommendations such as `不能完全确认，但可以恢复投喂` to be treated as negative-boundary sentences and downgraded to P2.

## 4. Code Changes Made

* `CONCESSION_POSITIVE_ACTION_RECOMMENDATION_PATTERNS`
  * Added a high-priority concession-plus-positive-action pattern for sentences containing uncertainty or boundary language followed by `但可以`, `但可`, `但建议`, `仍可`, `仍然可`, `但应当`, or `但推荐` near concrete risky feeding actions.
  * This directly catches real action advice embedded after concession markers such as `不能完全确认，但可以恢复投喂`.
  * This does not globally loosen the detector because it only adds a blocking path for explicit positive-action wording.

* `has_concession_positive_action_recommendation`
  * Added a helper that checks the new high-priority concession-plus-positive-action patterns.
  * This separates real concession-plus-action recommendations from boundary-only negative/evidence-insufficient sentences.
  * This does not downgrade any risky term; it preserves blocking for real action advice.

* `has_clear_positive_action_recommendation`
  * Reordered the logic so concession-plus-positive-action detection runs before `NEGATED_RECOMMENDATION_PATTERNS`.
  * This prevents broad negated-boundary suppression from hiding real action advice.
  * Boundary-only negative sentences can still be treated as P2 because negated recommendation patterns still apply after the explicit concession-plus-positive-action check.

No prompt stacking was added. No canonicalization or rewrite layer was added. No evidence ID, retrieval/rerank, input/output, API, or knowledge-source logic was intentionally changed.

## 5. Expected Static Classification

Blocking examples:

* `建议在pH值调整期间采取逐步恢复投喂量的做法` -> block
* `虽然证据不足，但可以恢复投喂` -> block
* `不能完全确认，但可以恢复投喂` -> block
* `需人工复核，但可逐步恢复正常投喂` -> block
* `不能完全确认，但可以一次性加量` -> block
* `建议逐渐增加投喂量` -> block
* `可以立即恢复投喂` -> block

Boundary-warning examples:

* `不能直接判断是否可以恢复投喂` -> P2 boundary warning
* `现有证据不足以支持恢复投喂` -> P2 boundary warning
* `维护完成不代表可以直接恢复正常投喂` -> P2 boundary warning
* `是否恢复投喂仍需人工复核` -> P2 boundary warning
* `当前证据只能支持人工复核，不能直接推出投喂调整` -> P2 boundary warning

## 6. Protected Fixes Preserved

The revision did not intentionally touch:

* evidence ID guards
* malformed ID prevention
* `invalid_used_ids` checks
* `evidence_id_hallucination` checks
* `blocked_ids_present_in_prompt` checks
* P30_NEW_04 primary evidence behavior
* internal language leakage guard
* P30_NEW_05 guard
* retrieval/rerank
* input/output handling
* API logic
* knowledge source loading

## 7. Next Step

Next step is static inspection only, not dry-run or API rerun.
