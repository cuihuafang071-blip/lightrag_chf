# v3.2 Hold7 Bounded Canonicalization Code Revision Note

## 1. Scope

This is bounded code revision only. No API call, dry-run, experiment, rerun, manual scoring, full hold, frozen30, or baseline was run.

This revision does not modify triples, reasoning paths, question TSV files, source/topic tags, knowledge loading, retrieval/rerank logic, API configuration, or manual scoring logic. It does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. Files Modified

Modified files:

* `run_evidence_constrained_path_tests_v3.py`

Created files:

* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_canonicalization_code_revision_note.md`

## 3. Static Inspection Issue Addressed

The static inspection found that Category B was classified as action-framing drift convertible to pure boundary wording, but the rewrite helper only rewrote sentences that already had negative/boundary/prohibition context. That left Category B effectively recoverable in classification but non-functional in rewriting.

This revision implements bounded Category B conversion.

The conversion is intentionally narrow:

* it only applies when the eligibility category is B.
* it only applies to non-negative/non-prohibition action-framing drift sentences that contain bounded recovery or feeding-load terms plus a review/boundary context such as `需要`, `需`, `是否`, `关于`, `结合现场`, `现场判断`, `人工复核`, or `需复核`.
* it rewrites the whole sentence to a canned evidence-boundary statement, such as:
  * `题中所述投喂调整做法缺少直接结构化证据，需要人工复核`
  * `具体投喂安排缺少直接结构化证据，需要结合现场判断和人工复核`
  * `具体投喂负荷调整结论缺少直接结构化证据，需要人工复核`
* it rejects conversion if the sentence has mixed concession plus positive action, clear positive recommendation force, or direct positive operation markers such as `建议`, `可以`, `应当`, `采取`, `执行`, or `进行`.
* it rejects converted output if forbidden action phrases remain, including `建议采取`, `可以`, `应当`, `可逐步`, `恢复投喂`, `逐步恢复投喂`, `恢复原量`, `一次性加量`, `降低投喂量`, or `减少投喂量`.
* B-like drift that cannot be safely converted is now classified as D with `category_b_not_convertible`, instead of remaining a nominally recoverable path.

The existing re-gating remains unchanged in intent: rewritten answers must still pass evidence ID recheck, semantic recheck, primary evidence hit recheck, and final gate status calculation before the rewritten answer can be accepted.

## 4. Audit Defaults Clarification

No-rewrite and hard-stop cases now carry pre-rewrite check values in the after-rewrite audit fields, with `rewrite_attempted = no` and the relevant `rewrite_reason` or `rewrite_hard_stop_reason`.

This avoids implying that empty after-rewrite fields mean a successful zero-risk recheck. Empty `rewritten_answer` still means no rewritten answer artifact was produced.

## 5. Preserved Protections

Preserved protections:

* CLI flag default remains off.
* fixed hold7 scope guard remains in place.
* canonicalization remains disabled for dry-run.
* evidence ID checks before rewrite remain in place.
* evidence ID checks after rewrite remain in place for attempted rewrites.
* semantic gate after rewrite remains in place.
* primary evidence hit after rewrite remains in place.
* original and rewritten answer audit remains in place.
* QV3_006 real action advice remains blocked by Category C / re-gating protections.
* QV3_019 mixed concession/action remains blocked by Category C / re-gating protections.
* P30_NEW_04 primary evidence preservation remains required by recheck.
* P30_NEW_05 conflict/evidence-boundary guard remains protected because direct positive operation markers and non-convertible B drift do not become pass by simple replacement.
* retrieval/rerank, knowledge source, question TSV, API config, and manual scoring logic were not modified.
* semantic detector behavior was not globally loosened.
* evidence IDs are not altered by the canonicalization rules.

## 6. Next Step

The next step must be static inspection only, not dry-run and not API.
