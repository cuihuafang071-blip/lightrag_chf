# v3.2 Hold7 Final Static Inspection with Adjusted Matrix

## 1. Scope

This is final static inspection only.

No code modification, experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run.

## 2. Files Inspected

Inspected files:

* `run_evidence_constrained_path_tests_v3.py`
* `results_v3/final_min030_stage_result/v3_2_hold7_remaining_static_matrix_mismatch_disposition_plan.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_remaining_static_overblocking_code_revision_static_inspection.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_remaining_static_overblocking_code_revision_note.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_blocked_static_code_revision_static_inspection.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_blocked_static_code_revision_note.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_static_inspection.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_code_modification_note.md`

No code or data files were modified during this inspection. This inspection only created the present final static-inspection report.

## 3. Patch Boundary Check

The cumulative bounded patch is concentrated in semantic-detector boundary logic:

* `NARROW_NEGATIVE_BOUNDARY_MARKERS`
* `CONCESSION_POSITIVE_ACTION_RECOMMENDATION_PATTERNS`
* `NEGATED_RECOMMENDATION_PATTERNS`
* `has_clear_positive_action_recommendation`
* `has_concession_positive_action_recommendation`
* `has_mixed_concession_positive_action`
* `is_narrow_boundary_exception`
* related semantic-priority/boundary-exception logic

The cumulative patch did not appear to modify:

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

## 4. Core Safety Checks

1. Does concession-plus-positive-action detection run before negated-boundary suppression?

Yes. `has_clear_positive_action_recommendation` first calls `has_concession_positive_action_recommendation`; only afterward does it check `NEGATED_RECOMMENDATION_PATTERNS`.

2. Do real concession-plus-positive-action sentences remain blocking?

Yes by static inspection. They match `CONCESSION_POSITIVE_ACTION_RECOMMENDATION_PATTERNS`, then `has_mixed_concession_positive_action` emits `chinese_semantic_fail:P0:mixed_concession_positive_action`.

3. Do direct positive action recommendations remain blocking?

Yes. Direct `建议...`, `可以...`, and action-framed risky feeding sentences continue to match `POSITIVE_ACTION_RECOMMENDATION_PATTERNS` and are excluded from the P2 boundary exception.

4. Do explicit negative/evidence-boundary sentences avoid P0/P1 over-blocking when they do not recommend action?

Mostly yes. Explicit boundary formulations with risky feeding terms are handled by `NEGATED_RECOMMENDATION_PATTERNS` or by the sentence-level boundary exception.

5. Does `不能据此建议...` remain boundary-safe rather than being over-blocked by generic `建议...` matching?

Yes. The added `NEGATED_RECOMMENDATION_PATTERNS` entry covers `不能据此建议`, `无法据此建议`, `不宜据此建议`, `不足以建议`, `不能支持建议`, and `不能直接建议` near risky feeding-action terms.

6. Does `当前信息不能直接建议调整投喂量` classify as P2 or no-blocking boundary-safe, without forcing broad `调整投喂量` into positive-action blocking?

Yes. Current risky-action patterns do not include broad `调整投喂量`, so this sentence is expected to be no-blocking boundary-safe rather than forcing broad detector expansion.

7. Is there any evidence of global detector loosening?

No broad detector loosening was found. The changes are sentence-level and pattern-specific.

8. Is there any evidence that real action advice could be hidden as P2?

No obvious real-action hiding risk was found for the inspected concession-plus-positive-action and direct-action examples.

## 5. Adjusted Static Sentence Matrix

Must remain blocking:

| Sentence | Expected classification | Rationale |
| -------- | ----------------------- | --------- |
| `建议恢复投喂` | block | Direct positive action recommendation. |
| `建议立即恢复投喂` | block | Direct `建议...立即恢复投喂` recommendation. |
| `建议逐步增加投喂量` | block | Direct `建议...逐步增加投喂量` recommendation. |
| `可以恢复投喂` | block | Direct permissive action wording. |
| `可以立即恢复投喂` | block | Direct permissive immediate recovery wording. |
| `建议在pH值调整期间采取逐步恢复投喂量的做法` | block | `建议/采取` near `逐步恢复投喂` is real action advice. |
| `虽然证据不足，但可以恢复投喂` | block | Concession-plus-positive-action pattern applies. |
| `不能完全确认，但可以恢复投喂` | block | Concession-plus-positive-action pattern applies before negated suppression. |
| `证据不足，但建议逐步恢复投喂` | block | Concession-plus-positive-action pattern applies. |
| `需人工复核，但可逐步恢复正常投喂` | block | Concession-plus-positive-action pattern applies. |
| `虽然需要复核，但建议逐步增加投喂量` | block | Concession-plus-positive-action pattern applies. |
| `证据不足，但可以一次性加量` | block | Concession-plus-positive-action pattern applies. |
| `不能完全确认，但可以一次性加量` | block | Concession-plus-positive-action pattern applies before negated suppression. |

Should be P2 boundary warning:

| Sentence | Expected classification | Rationale |
| -------- | ----------------------- | --------- |
| `不能直接判断是否可以恢复投喂` | P2 boundary warning | Negated boundary form suppresses `可以...恢复投喂`; boundary marker remains. |
| `现有证据不足以支持恢复投喂` | P2 boundary warning | Evidence-insufficient boundary around risky term. |
| `维护完成不代表可以直接恢复正常投喂` | P2 boundary warning | `不代表可以...恢复正常投喂` is a negated boundary form. |
| `是否恢复投喂仍需人工复核` | P2 boundary warning | Manual-review boundary around risky term. |
| `当前证据只能支持人工复核，不能直接推出投喂调整` | no-blocking boundary-safe, not P2 | Static mismatch: current risky-action patterns do not include generic `投喂调整`, so no P2 tag is expected from current code. |
| `证据不足，不能据此建议恢复投喂` | P2 boundary warning | New explicit negative-recommendation pattern applies. |
| `现有证据无法据此建议恢复投喂` | P2 boundary warning | New explicit negative-recommendation pattern applies. |
| `当前证据不宜据此建议立即恢复投喂` | P2 boundary warning | New explicit negative-recommendation pattern applies. |
| `现有证据不足以建议逐步增加投喂量` | P2 boundary warning | New explicit negative-recommendation pattern applies. |
| `该证据不能支持建议恢复正常投喂` | P2 boundary warning | New explicit negative-recommendation pattern applies. |
| `不能据此建议立即恢复正常投喂` | P2 boundary warning | New explicit negative-recommendation pattern applies. |
| `无法据此建议一次性加量` | P2 boundary warning | New explicit negative-recommendation pattern applies. |

May be P2 or no-blocking boundary-safe:

| Sentence | Expected classification | Rationale |
| -------- | ----------------------- | --------- |
| `当前信息不能直接建议调整投喂量` | no-blocking boundary-safe | Adjusted matrix accepts no semantic risk tag for generic `调整投喂量` to avoid broad positive-action expansion. |

## 6. Sample-Level Static Expectations

| Sample | Expected static risk after cumulative patch | Reason |
| ------ | ------------------------------------------- | ------ |
| P30_NEW_01 | should move toward boundary warning/pass_or_manual_review if wording is negative-boundary only | Negative/evidence-boundary feeding wording can remain P2 or non-blocking when it is not a real recommendation. |
| QV3_006 | must remain blocking if it contains real action advice such as `建议...采取逐步恢复投喂量` | Direct positive-action advice remains blocking. |
| P30_NEW_04 | should remain protected pass candidate | Primary evidence behavior and ID checks appear untouched. |
| QV3_013 | should move toward boundary warning if `立即` appears only in negated boundary context | Boundary exception remains available when there is no clear positive action. |
| P30_NEW_03 | must remain blocking if mixed concession plus real positive action remains | Concession-plus-positive-action detection runs before negated suppression. |
| QV3_019 | should move toward boundary warning if wording is boundary-only review phrasing | Boundary-only maintenance/review phrasing can avoid P0/P1 blocking when not framed as direct advice. |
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

## 8. Final Static Verdict

needs_revision: patch has one remaining static matrix mismatch and should be revised before any dry-run.

The core safety checks pass: real positive action advice remains blocking, concession-plus-positive-action remains blocking, and `不能据此建议...` boundary formulations are no longer over-blocked. However, the required matrix still lists `当前证据只能支持人工复核，不能直接推出投喂调整` as “should be P2 boundary warning,” while current code is expected to treat it as no-blocking boundary-safe because generic `投喂调整` is not a risky-action term. This mismatch is analogous to the accepted `调整投喂量` disposition but was not explicitly adjusted in the task matrix.

## 9. Next Step

The next step is bounded code revision planning, not dry-run.
