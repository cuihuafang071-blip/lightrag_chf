# v3.2 Hold7 Bounded Residual Rollback Code Modification Note

## 1. Scope

This was bounded code modification only.

No experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run.

## 2. Files Modified

* `run_evidence_constrained_path_tests_v3.py`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_code_modification_note.md`

## 3. Residual Changes Rolled Back or Neutralized

* `NARROW_NEGATIVE_BOUNDARY_MARKERS`
  * Changed by restoring broader negative/evidence-boundary markers such as `不能直接`, `无法直接支持`, `没有直接证明`, `无法证明`, `没有证据`, `不足以`, `未能`, `证据边界`, `不代表`, `人工复核`, and `仍需观察`.
  * This neutralizes the residual-stage over-narrow exception policy that converted boundary-style wording in P30_NEW_01, QV3_013, and QV3_019 from P2 warnings into blocking failures.
  * This does not globally loosen semantic detection because the downgrade still applies only at sentence level when a risky term appears in a sentence with explicit negative/evidence-boundary wording.

* `has_clear_positive_action_recommendation`
  * Added a clearer positive-action recommendation helper based on recommendation/action framing such as `但可以`, `但建议`, `建议`, `采取`, `应当`, or `推荐` near concrete feeding actions.
  * This preserves blocking for real action advice such as QV3_006-style `建议...采取逐步恢复投喂量的做法`.
  * This does not globally loosen semantic detection because direct positive recommendations still bypass the boundary exception and remain P0/P1 failures.

* `has_mixed_concession_positive_action`
  * Neutralized the overbroad residual behavior by requiring a clear positive-action recommendation, not merely any concession marker plus any generic `可以`/`建议` elsewhere in the sentence.
  * This is intended to reduce QV3_019-style regression where boundary-only review phrasing was blocked as mixed concession + positive action.
  * Mixed concession plus real action examples such as `虽然证据不足，但可以恢复投喂` and `需人工复核，但可逐步恢复正常投喂` remain blocking.

* `is_narrow_boundary_exception`
  * Updated to allow negative/evidence-boundary P2 treatment only when the same sentence has an explicit boundary marker and does not contain a clear positive-action recommendation.
  * This restores boundary-style treatment for sentences like `不能直接判断是否可以恢复投喂` while keeping real positive action advice blocking.
  * This does not globally loosen semantic detection because non-boundary action terms remain failures and real recommendation framing is excluded from the exception.

No broad canonicalization layer was added. No new prompt stacking was added. Evidence ID, retrieval/rerank, blocked-ID, and output-writing flows were not intentionally changed.

## 4. Second-Pass Fixes Preserved

The following second-pass protections were not intentionally changed:

* evidence ID guards
* malformed ID prevention such as `KV3_PV3_011`
* P30_NEW_04 primary evidence behavior for `PV3_013` / `TV3_077` / `TV3_078`
* blocked ID narrowing
* internal language leakage guard
* `invalid_used_ids` checks
* evidence hallucination checks
* P30_NEW_05 conflict/evidence-boundary guard

## 5. Remaining Expected Blocking

* QV3_006 real action advice should remain blocking.
* P30_NEW_03 mixed concession plus positive action should remain blocking if it contains real positive action.
* Direct action recommendations must not be downgraded to P2.

## 6. Next Step

The next step is static inspection only, not dry-run or API rerun.
