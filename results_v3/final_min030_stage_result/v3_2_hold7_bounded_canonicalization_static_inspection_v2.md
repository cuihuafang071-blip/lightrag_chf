# v3.2 Hold7 Bounded Canonicalization Static Inspection v2

## 1. Scope

This is static inspection only. No code modification, API call, dry-run, experiment, manual scoring, full hold, frozen30, or baseline was run.

This inspection read only the allowed runner and bounded canonicalization note/plan files, then created this v2 static inspection file. It does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. Revision Summary

After the previous `needs_revision`, `run_evidence_constrained_path_tests_v3.py` was revised to address the Category B inconsistency and audit-default ambiguity.

Confirmed:

* Category B conversion was added.
* Category B conversion is only enabled through `apply_canonical_answer_rewrite(..., allow_boundary_conversion=rewrite_eligibility_category == "B")`.
* B-like drift that is not convertible now becomes D / `category_b_not_convertible`.
* no-rewrite/hard-stop audit defaults were clarified by carrying pre-rewrite evidence, semantic, and primary-evidence values into after-rewrite audit fields when no rewrite artifact is produced.
* previous protections are preserved: flag default off, fixed hold7 scope guard, no dry-run canonicalization, evidence/semantic/primary-evidence rechecks, and no retrieval/rerank or knowledge-source changes.

## 3. Category B Conversion Inspection

The actual code implements Category B conversion through:

* `is_canonical_b_convertible_sentence(...)`
* `canonical_b_boundary_sentence(...)`
* `apply_canonical_replacements_to_sentence(..., allow_boundary_conversion=True)`
* `apply_canonical_answer_rewrite(..., allow_boundary_conversion=rewrite_eligibility_category == "B")`

Verified behavior:

* B conversion applies only to B-classified rewrite attempts in the main post-generation flow, because `allow_boundary_conversion` is true only when `rewrite_eligibility_category == "B"`.
* B conversion targets non-negative/non-prohibition action-framing drift. It rejects sentences with `has_canonical_negative_boundary_context(...)` or `has_canonical_prohibition_context(...)`; those remain handled by the A boundary/prohibition rewrite path.
* B conversion requires review/boundary context through terms such as `需要`, `需`, `是否`, `关于`, `结合现场`, `现场判断`, `人工复核`, or `需复核`.
* B conversion rewrites the whole convertible sentence into one of three canned evidence-boundary statements:
  * `题中所述投喂调整做法缺少直接结构化证据，需要人工复核`
  * `具体投喂安排缺少直接结构化证据，需要结合现场判断和人工复核`
  * `具体投喂负荷调整结论缺少直接结构化证据，需要人工复核`
* B conversion rejects mixed concession plus positive action through `has_mixed_concession_positive_action(...)`.
* B conversion rejects clear positive action recommendation through `has_clear_positive_action_recommendation(...)`.
* B conversion rejects direct positive operation markers through `has_direct_positive_operation_marker(...)`, including direct positive uses of:
  * `建议`
  * `可以`
  * `应当`
  * `采取`
  * `执行`
  * `进行`
* B conversion rejects converted output if risky action phrases remain:
  * `建议采取`
  * `可以`
  * `应当`
  * `可逐步`
  * `恢复投喂`
  * `逐步恢复投喂`
  * `恢复原量`
  * `一次性加量`
  * `降低投喂量`
  * `减少投喂量`
* non-convertible B-like drift is no longer nominally recoverable; it becomes D / `category_b_not_convertible`.
* no direct positive advice can become pass through B conversion without a full canned boundary rewrite and the existing evidence ID, semantic, primary-evidence, adjacent-evidence, and final-status rechecks.

Static note: because `人工复核`, `需复核`, and `需人工复核` are also negative/boundary markers, some review-boundary sentences are classified into A rather than B. This is conservative and does not recreate the previous dead B path.

## 4. QV3_006 / QV3_019 Protection Inspection

Static reasoning confirms the protected real-action cases remain blocked:

* `建议在pH调整后逐步恢复投喂量` contains direct recommendation force and a risky recovery phrase. It is classified as C through clear positive recommendation/direct positive operation logic, not B-converted.
* `需人工复核，但可逐步恢复正常投喂` is mixed concession plus positive action. It remains Category C / blocked.
* `虽然证据不足，但可以恢复投喂` is mixed concession plus positive action. It remains Category C / blocked.
* mixed concession plus positive action remains Category C through `has_mixed_concession_positive_action(...)`.
* clear positive action recommendation remains blocked unless a future full boundary rewrite passes all re-gates; the current simple canonical replacement path does not downgrade it into pass.

## 5. P30_NEW_04 / P30_NEW_05 Recoverability Inspection

Static reasoning confirms bounded recoverability is preserved:

* prohibition/boundary wording such as `禁止输出任何立即或逐步恢复正常投喂策略` can be neutralized by the A path because canonical replacements run only in negative/boundary/prohibition context and clear positive recommendations are not rewritten.
* negated/boundary `立即` wording can be converted to `直接` through `immediate_to_direct`.
* P30_NEW_05-style action-management drift cannot be hidden by simple replacement. Direct positive operation markers and non-convertible B-like drift remain C/D blocked.
* if a P30_NEW_05-style sentence is narrowly B-convertible, it is rewritten into a canned evidence-boundary/manual-review statement and still must pass evidence ID, semantic, and primary-evidence rechecks.
* primary evidence checks remain required before rewrite eligibility and after attempted rewrite acceptance.

## 6. Audit Defaults Inspection

Confirmed:

* no-rewrite/hard-stop cases no longer leave misleading empty after-rewrite check fields.
* `build_empty_canonicalization_audit(...)` copies pre-rewrite `answer_used_ids`, `invalid_used_ids`, evidence hallucination status, semantic risks, primary-evidence hit, and gate status into the after-rewrite audit fields.
* in the semantic-fail branch, hard-stop and no-attempt defaults initialize `rewritten_evidence_check = evidence_check`, `rewritten_semantic_risks = non_evidence_risks`, and `rewritten_primary_evidence_hit = primary_evidence_hit`.
* `rewrite_attempted = no` remains explicit.
* `rewrite_reason` and/or `rewrite_hard_stop_reason` remains explicit for disabled, semantic-pass, hard-stop, non-convertible, and no-effective-rewrite cases.
* empty `rewritten_answer` now means no rewritten answer artifact was produced; it no longer coincides with empty after-check fields that could be mistaken for a successful zero-risk recheck.

## 7. Regression Safety Inspection

Confirmed preserved:

* flag default off through `action="store_true"`.
* fixed hold7 scope guard through `is_fixed_hold7_scope(records)`.
* no dry-run canonicalization because `canonicalization_enabled` requires `not dry_run`.
* no retrieval/rerank changes in the revised code area.
* no knowledge-source changes.
* no evidence ID mutation by rewrite mappings or B canned statements.
* evidence ID recheck after attempted rewrite.
* semantic recheck after attempted rewrite.
* primary evidence hit recheck after attempted rewrite.
* adjacent-evidence recheck after attempted rewrite.
* final status is updated only after successful recheck.
* original answer and rewritten answer are preserved in audit fields.

## 8. Static Verdict

`pass_static_inspection_for_bounded_dry_run_planning`

The next step may be bounded dry-run planning only, not dry-run yet.
