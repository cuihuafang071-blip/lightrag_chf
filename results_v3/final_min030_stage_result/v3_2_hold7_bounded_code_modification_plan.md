# v3.2 Hold7 Bounded Code Modification Plan

## 1. Scope

This is a code modification plan only.

No code was modified. No experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run in this task.

## 2. Current Problem

* after-second-pass API rerun: 5/7 automatic `pass_or_manual_review`, 2/7 fail.
* after-residual API rerun: 2/7 automatic `pass_or_manual_review`, 5/7 fail.
* regressed samples: P30_NEW_01, QV3_013, QV3_019.
* persistent failures: QV3_006, P30_NEW_03.
* protected passes: P30_NEW_04, P30_NEW_05.
* current problem is residual patch regression in answer wording/action-boundary handling, not evidence ID hallucination or blocked ID failure.
* after-residual output still shows `invalid_used_ids` = none, `evidence_id_hallucination` = no, and `blocked_ids_present_in_prompt` = no across the 7 samples.

## 3. Residual Changes to Inspect

| Residual-stage item | Read-only location / behavior | Classification | Rationale |
| ------------------- | ----------------------------- | -------------- | --------- |
| strengthened `build_v3_2_gate_prompt_constraints` for `ph_health_stress` | `build_v3_2_gate_prompt_constraints`; pH template avoidance text | inspect further / likely neutralize | Intended to prevent QV3_006 wording, but after-residual P30_NEW_01 regressed and QV3_006 still produced real action advice. Prompt stacking did not reliably prevent risky wording. |
| strengthened `build_v3_2_gate_prompt_constraints` for `water_exchange_management` | `build_v3_2_gate_prompt_constraints`; water-exchange template avoidance text | inspect further / likely neutralize | Intended to prevent P30_NEW_03 wording, but P30_NEW_03 still emitted `恢复投喂` and mixed concession/action wording. |
| `has_explicit_negative_boundary_marker` | semantic detector helper | inspect further / partial keep possible | The helper itself is narrow and auditable, but its use with residual P0 expansion contributed to prior P2 boundary warnings becoming blocking. |
| `is_narrow_boundary_exception` | semantic detector helper | inspect further / partial keep possible | The concept is reasonable, but the residual implementation changed previously passing boundary-style outputs into failures. It should not be allowed to mask real action advice. |
| `has_mixed_concession_positive_action` | semantic detector helper and P0 tag emission | neutralize or narrow | Correct for clear examples like `虽然证据不足，但可以恢复投喂`, but after-residual it contributed to QV3_019 and P30_NEW_03 blocking on boundary-style text. |
| expanded gate-specific P0 semantic term sets | `PH_HEALTH_STRESS_P0_TERMS`, `WATER_EXCHANGE_MANAGEMENT_P0_TERMS`, and related P0 sets | rollback or narrow | Expansion caused P30_NEW_01/QV3_013/QV3_019 terms that were P2 warnings after second pass to become blocking. |
| `_semantic_priority_for_term` routing | semantic priority helper | inspect further / likely rollback with P0 set narrowing | Routing centralizes priority and is structurally clean, but it applies the expanded residual P0 sets. If retained, it must reflect second-pass-like priorities. |
| old P2 boundary fast paths constrained to explicit-marker exception policy | detector branches around `WATER_EXCHANGE_BOUNDARY_PATTERNS` and `NEGATED_CHINESE_SEMANTIC_PHRASES` | rollback or relax toward second-pass behavior without global loosening | The constraint reduced broad P2 downgrades but also made prior boundary warnings become blocking. It should be restored only where it does not hide true action recommendations. |

The future patch should be based on diff review against the after-second-pass state where possible, not on sample-ID-only hardcoding.

## 4. Second-Pass Fixes That Must Be Preserved

These code-level protections must remain untouched:

* exact evidence ID copy guard
* prevention of malformed IDs such as `KV3_PV3_011`
* P30_NEW_04 primary evidence citation behavior: `PV3_013` / `TV3_077` / `TV3_078`
* blocked IDs hard narrowing
* internal language leakage guard
* topic-specific answer templates that improved P30_NEW_04/QV3_013/QV3_019/P30_NEW_05 before residual regression
* evidence hallucination checks
* `invalid_used_ids` checks

The future patch must avoid touching retrieval/rerank flow, evidence ID validation, `blocked_ids_present_in_prompt`, and P30_NEW_05 conflict-explanation guard behavior.

## 5. Proposed Modification Boundary

Smallest future code patch allowed after this plan is reviewed:

* rollback or neutralize only selected residual-stage changes that caused regression;
* preserve all second-pass fixes;
* restore P30_NEW_01/QV3_013/QV3_019 toward after-second-pass behavior;
* keep QV3_006 real action advice blocking; do not downgrade it;
* keep P30_NEW_03 mixed concession blocking unless a future canonical boundary rewrite is explicitly planned and auditable;
* no global detector loosening;
* no knowledge source change;
* no question TSV change.

Concrete future patch direction:

* remove or narrow residual P0 term expansion for terms that were previously P2 boundary warnings in P30_NEW_01/QV3_013/QV3_019;
* restore second-pass-like boundary handling for clearly negative/evidence-boundary sentences;
* keep blocking for direct positive recommendations such as `建议...逐步恢复投喂量`;
* narrow `has_mixed_concession_positive_action` so it does not block boundary-only review phrasing unless it contains a clear positive action recommendation;
* avoid additional prompt stacking as the primary fix.

## 6. Canonicalization / Rewrite Consideration

Recommendation: defer canonicalization from the immediate rollback/neutralization patch.

Rationale:

* A rewrite/canonicalization layer could help convert boundary-style risky wording into neutral evidence-boundary wording before semantic detection.
* However, it is higher risk than rollback/neutralization because it can hide real action advice if applied too broadly.
* QV3_006 contains real positive action advice, so any rewrite layer must never convert that kind of sentence into a safe-looking boundary sentence.
* The immediate objective should first restore the after-second-pass 5/7 behavior and remove the residual regression.

If canonicalization is later considered, strict limits must apply:

* only transform boundary-style risky wording into neutral evidence-boundary wording;
* never rewrite real positive action advice into safe-looking text;
* keep an audit trail of original answer and rewritten answer;
* apply only to specified gate contexts if justified;
* do not change evidence IDs;
* run only after code plan approval.

## 7. Future Validation Sequence

Define only; do not run now.

1. Static inspection of the patch.
2. Dry-run only after static inspection passes.
3. API rerun only after explicit user authorization.
4. Fixed hold7 only.
5. No full hold/frozen30/baseline.
6. Manual scoring only if automatic statuses all reach `pass_or_manual_review` or `manual_scoring_ready`.

## 8. Readiness Decision

Ready for bounded code modification instruction, not executed yet.
