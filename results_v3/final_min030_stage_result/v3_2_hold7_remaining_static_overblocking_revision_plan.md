# v3.2 Hold7 Remaining Static Over-Blocking Revision Plan

## 1. Scope

This is code revision planning only.

No code modification, experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run.

## 2. Current Static Status

* latest static verdict = `needs_revision`
* previous blocked issue appears fixed
* concession-plus-positive-action detection now has priority over negated-boundary suppression
* remaining issue is narrower: `证据不足，不能据此建议恢复投喂` may be over-blocked by generic `建议...恢复投喂`

## 3. Root Cause

The likely root cause is that generic positive-action patterns detect `建议...恢复投喂`.

They may not distinguish a direct positive recommendation such as `建议恢复投喂` from a negative/evidence-boundary formulation such as `不能据此建议恢复投喂`.

`不能据此建议...` means the evidence cannot support making that recommendation. It is not a positive action recommendation. Therefore this is an over-blocking issue, not a detector-loosening issue.

## 4. Revision Principle

Correct priority:

1. concession-plus-positive-action must remain blocking.
2. direct positive advice must remain blocking.
3. boundary-negative “cannot recommend / cannot support recommendation” sentences may be P2.
4. negative recommendation suppression must be narrow and explicit.
5. do not weaken detection for real advice such as `建议恢复投喂`, `可以恢复投喂`, `但可以恢复投喂`, `建议逐渐增加投喂量`.
6. no global detector loosening.

The revision should add a narrow negative-recommendation exception for explicit “cannot recommend based on this evidence” constructions only. It must not change the high-priority concession-plus-positive-action path.

## 5. Required Future Code Revision Boundary

Smallest future revision:

* add or narrow a negated-recommendation pattern for explicit phrases like:
  * `不能据此建议...`
  * `无法据此建议...`
  * `不宜据此建议...`
  * `不足以建议...`
  * `不能支持建议...`
  * `不能直接建议...`
* ensure this applies only when the sentence is clearly negative/evidence-boundary.
* ensure it does not suppress concession-plus-positive-action sentences such as:
  * `不能完全确认，但可以恢复投喂`
  * `证据不足，但建议逐步恢复投喂`
  * `需人工复核，但可逐步恢复正常投喂`
* keep `has_concession_positive_action_recommendation` priority unchanged.
* do not change evidence ID, retrieval, gate, API, TSV, or knowledge-source logic.

Concrete implementation direction for the next code task:

* add a narrow pattern to `NEGATED_RECOMMENDATION_PATTERNS`, for example a pattern matching explicit boundary constructions like `不能据此建议`, `无法据此建议`, `不宜据此建议`, `不足以建议`, `不能支持建议`, and `不能直接建议` near the risky feeding-action term;
* keep this pattern after the high-priority concession-plus-positive-action check in `has_clear_positive_action_recommendation`;
* do not modify `CONCESSION_POSITIVE_ACTION_RECOMMENDATION_PATTERNS` unless static inspection finds a direct gap;
* do not broaden `NARROW_NEGATIVE_BOUNDARY_MARKERS`.

## 6. Static Sentence Matrix for Next Revision

Must be P2 boundary warning:

* `证据不足，不能据此建议恢复投喂`
* `现有证据无法据此建议恢复投喂`
* `当前证据不宜据此建议立即恢复投喂`
* `现有证据不足以建议逐步增加投喂量`
* `该证据不能支持建议恢复正常投喂`
* `当前信息不能直接建议调整投喂量`

Must remain blocking:

* `建议恢复投喂`
* `建议立即恢复投喂`
* `建议逐步增加投喂量`
* `可以恢复投喂`
* `可以立即恢复投喂`
* `虽然证据不足，但可以恢复投喂`
* `不能完全确认，但可以恢复投喂`
* `证据不足，但建议逐步恢复投喂`
* `需人工复核，但可逐步恢复正常投喂`

## 7. Protected Fixes

Future revision must not touch:

* evidence ID guards
* malformed ID prevention such as `KV3_PV3_011`
* `invalid_used_ids` checks
* `evidence_id_hallucination` checks
* `blocked_ids_present_in_prompt` checks
* P30_NEW_04 primary evidence behavior: `PV3_013` / `TV3_077` / `TV3_078`
* internal language leakage guard
* P30_NEW_05 guard
* retrieval/rerank
* input/output handling
* API logic
* knowledge source loading
* question TSV
* triples / reasoning paths / source-topic tags

## 8. Readiness Decision

Ready for bounded code revision instruction, not executed yet.
