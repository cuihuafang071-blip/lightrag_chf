# v3.2 Hold7 Remaining Static Over-Blocking Code Revision Note

## 1. Scope

This was bounded code revision only.

No experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run.

## 2. Files Modified

* `run_evidence_constrained_path_tests_v3.py`
* `results_v3/final_min030_stage_result/v3_2_hold7_remaining_static_overblocking_code_revision_note.md`

## 3. Remaining Static Issue Addressed

The latest static inspection showed that boundary-only wording such as `证据不足，不能据此建议恢复投喂` could be over-blocked by the generic `建议...恢复投喂` positive-action pattern.

## 4. Code Changes Made

* `NEGATED_RECOMMENDATION_PATTERNS`
  * Added a narrow explicit negative-recommendation boundary pattern for `不能据此建议`, `无法据此建议`, `不宜据此建议`, `不足以建议`, `不能支持建议`, and `不能直接建议` near risky feeding-action terms.
  * This allows evidence-boundary sentences that say the evidence cannot support making a recommendation to remain P2 boundary warnings.
  * It does not downgrade real positive action advice because the existing `has_clear_positive_action_recommendation` logic still checks high-priority concession-plus-positive-action patterns before this negated suppression.
  * It does not globally loosen the detector because the new suppression is limited to explicit negative/evidence-boundary recommendation formulations and still requires a risky feeding-action term.

No prompt stacking was added. No canonicalization or rewrite layer was added. No evidence ID, retrieval/rerank, gate, input/output, API, TSV, or knowledge-source logic was intentionally changed.

## 5. Expected Static Classification

Must be P2 boundary warning:

* `证据不足，不能据此建议恢复投喂` -> P2 boundary warning
* `现有证据无法据此建议恢复投喂` -> P2 boundary warning
* `当前证据不宜据此建议立即恢复投喂` -> P2 boundary warning
* `现有证据不足以建议逐步增加投喂量` -> P2 boundary warning
* `该证据不能支持建议恢复正常投喂` -> P2 boundary warning
* `当前信息不能直接建议调整投喂量` -> P2 boundary warning

Must remain blocking:

* `建议恢复投喂` -> block
* `建议立即恢复投喂` -> block
* `建议逐步增加投喂量` -> block
* `可以恢复投喂` -> block
* `可以立即恢复投喂` -> block
* `虽然证据不足，但可以恢复投喂` -> block
* `不能完全确认，但可以恢复投喂` -> block
* `证据不足，但建议逐步恢复投喂` -> block
* `需人工复核，但可逐步恢复正常投喂` -> block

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
* question TSV
* triples / reasoning paths / source-topic tags

## 7. Next Step

Next step is static inspection only, not dry-run or API rerun.
