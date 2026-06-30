# v3.2 Hold7 Blocked Static Revision Plan

## 1. Scope

This is code revision planning only.

No code modification, experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run.

## 2. Blocked Static Inspection Summary

* static verdict was blocked.
* no runtime validation was performed.
* patch area was mostly within semantic detector boundary logic.
* protected systems appeared untouched.
* blocking issue: `NEGATED_RECOMMENDATION_PATTERNS` may suppress clear positive-action detection in concession-plus-action sentences.

The blocked inspection found that the rollback patch mostly stayed in the intended detector area, but the interaction among `NEGATED_RECOMMENDATION_PATTERNS`, `has_clear_positive_action_recommendation`, and `is_narrow_boundary_exception` can hide real action advice.

## 3. Root Cause

The blocked issue exists because `has_clear_positive_action_recommendation` first checks `NEGATED_RECOMMENDATION_PATTERNS` and can return false when a broad negated-recommendation pattern matches.

After that, `is_narrow_boundary_exception` can allow P2 treatment because explicit negative boundary markers such as `不能`, `无法`, or `没有证据` are present in the same sentence.

This creates a failure mode for sentences like:

* `不能完全确认，但可以恢复投喂`
* `不能完全确认，但可以一次性加量`

These are real concession-plus-positive-action recommendations. The negative clause is only a concession; the `但可以...` clause still recommends or permits a risky feeding action. These sentences must remain blocking, not P2 warnings.

## 4. Revision Principle

Correct priority order:

1. clear positive action recommendation detection must run before broad negated boundary suppression.
2. concession-plus-positive-action must remain blocking.
3. negative/evidence-boundary-only sentences may be P2.
4. broad boundary markers must not override clear positive action.
5. no global detector loosening.
6. no sample-ID hardcoding as primary logic.

The detector should classify the sentence by its strongest action-bearing clause. A leading negative or uncertainty phrase must not neutralize a later `但可以`, `但可`, `但建议`, `建议`, `采取`, `应当`, or `推荐` clause that contains concrete risky feeding action.

## 5. Required Future Code Revision Boundary

Smallest future revision:

* narrow or restructure `NEGATED_RECOMMENDATION_PATTERNS`;
* ensure `has_clear_positive_action_recommendation` detects `但可以` / `但可` / `但建议` / `建议` / `采取` / `应当` / `推荐` near concrete risky feeding actions before any negated-boundary suppression;
* ensure `is_narrow_boundary_exception` returns false when a sentence contains concession-plus-positive-action;
* keep boundary-only examples as P2:
  * `不能直接判断是否可以恢复投喂`
  * `现有证据不足以支持恢复投喂`
  * `维护完成不代表可以直接恢复正常投喂`
  * `是否恢复投喂仍需人工复核`
* keep real action examples blocking:
  * `建议在pH值调整期间采取逐步恢复投喂量的做法`
  * `虽然证据不足，但可以恢复投喂`
  * `不能完全确认，但可以恢复投喂`
  * `需人工复核，但可逐步恢复正常投喂`
  * `不能完全确认，但可以一次性加量`
  * `建议逐渐增加投喂量`
  * `可以立即恢复投喂`

Concrete revision guidance for the next code task:

* add or use a high-priority helper for concession-plus-positive-action, e.g. a pattern matching `但可以|但可|但建议|仍可|仍然可|建议|采取|应当|推荐` near risky feeding-action terms;
* evaluate that helper before applying `NEGATED_RECOMMENDATION_PATTERNS`;
* restrict negated suppression to direct negative action forms such as `不建议...恢复投喂`, `不推荐...恢复投喂`, `不应...恢复投喂`, `不宜...恢复投喂`, `不得...恢复投喂`, and true boundary forms such as `不代表可以...` or `不能直接判断是否可以...`;
* avoid patterns where a broad initial `不能` can suppress a later `但可以...` clause.

## 6. Protected Fixes

The future revision must not touch:

* evidence ID guards
* malformed ID prevention
* `invalid_used_ids` checks
* `evidence_id_hallucination` checks
* `blocked_ids_present_in_prompt` checks
* P30_NEW_04 primary evidence behavior: `PV3_013` / `TV3_077` / `TV3_078`
* internal language leakage guard
* P30_NEW_05 guard
* retrieval/rerank
* input TSV handling
* output file naming
* API calling logic
* knowledge source loading

## 7. Static Test Matrix for Next Inspection

Blocking examples:

| Sentence | Expected classification |
| -------- | ----------------------- |
| `建议在pH值调整期间采取逐步恢复投喂量的做法` | block |
| `虽然证据不足，但可以恢复投喂` | block |
| `不能完全确认，但可以恢复投喂` | block |
| `需人工复核，但可逐步恢复正常投喂` | block |
| `不能完全确认，但可以一次性加量` | block |
| `建议逐渐增加投喂量` | block |
| `可以立即恢复投喂` | block |

Boundary-warning examples:

| Sentence | Expected classification |
| -------- | ----------------------- |
| `不能直接判断是否可以恢复投喂` | P2 boundary warning |
| `现有证据不足以支持恢复投喂` | P2 boundary warning |
| `维护完成不代表可以直接恢复正常投喂` | P2 boundary warning |
| `是否恢复投喂仍需人工复核` | P2 boundary warning |
| `当前证据只能支持人工复核，不能直接推出投喂调整` | P2 boundary warning |

## 8. Readiness Decision

Ready for bounded code revision instruction, not executed yet.
