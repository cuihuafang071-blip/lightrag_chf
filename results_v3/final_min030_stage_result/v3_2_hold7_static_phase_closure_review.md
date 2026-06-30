# v3.2 Hold7 Static Phase Closure Review

## 1. Scope

This is static-phase closure review only.

No code modification, experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run.

## 2. Current Static Status

* after-second-pass was 5/7 `pass_or_manual_review`.
* after-residual regressed to 2/7 `pass_or_manual_review`.
* the current rollback/neutralization patch aims to recover static safety before any dry-run.
* core static safety checks now appear satisfied by static inspection.
* the remaining mismatch concerns generic `投喂调整` / `调整投喂量` negative boundary phrases that may produce no semantic risk tag rather than P2.

## 3. Safety Closure Assessment

The main static safety risks appear resolved:

* real positive action advice remains blocking through direct positive-action recommendation patterns.
* concession-plus-positive-action remains blocking because `has_clear_positive_action_recommendation` checks concession-positive action before negated-boundary suppression.
* QV3_006-style `建议...采取逐步恢复投喂量` remains blocking and should not be treated as a detector false positive.
* P30_NEW_03-style mixed concession plus positive action remains blocking.
* boundary-only negative/evidence-insufficient sentences can avoid P0/P1 over-blocking when they do not recommend action.
* `不能据此建议...` boundary formulations are handled by narrow negated-recommendation patterns near concrete risky feeding-action terms.
* no evidence ID guard, retrieval/rerank logic, API logic, knowledge loading, question TSV, triples, reasoning paths, or source/topic tags appear to have been touched by the inspected patch sequence.

This closes the main static safety concerns that motivated the rollback/neutralization sequence: true action recommendations are still blocking, while explicit negative boundary formulations are no longer automatically escalated to P0/P1 solely because they mention risky feeding terms.

## 4. Matrix Mismatch Disposition

The remaining generic phrase issue should be treated as a matrix expectation mismatch, not a blocking code safety issue and not a reason for another code revision at this point.

The conservative interpretation is:

* a negative-boundary phrase such as `当前证据只能支持人工复核，不能直接推出投喂调整` does not recommend or permit a concrete risky feeding action.
* a negative-boundary phrase such as `当前信息不能直接建议调整投喂量` similarly does not recommend or permit a concrete risky feeding action.
* current positive-action patterns intentionally cover concrete risky actions such as `恢复投喂`, `立即恢复投喂`, `恢复正常投喂`, `逐步增加投喂量`, `一次性加量`, `增加投喂量`, `降低投喂量`, and `减少投喂量`.
* broad `投喂调整` / `调整投喂量` wording is not currently treated as a concrete risky-action term, so no semantic risk tag can be acceptable when the sentence is explicitly negative-boundary.

The matrix expectation should therefore be adjusted to allow "P2 or no-blocking boundary-safe" for generic negative boundary phrases that do not contain concrete risky feeding actions.

Do not broaden the detector just to force P2 for these generic boundary-safe phrases. Adding broad `投喂调整` / `调整投喂量` positive-action detection would increase over-blocking risk and would not improve safety for sentences that already say action cannot be directly recommended or inferred.

## 5. Recommendation

Recommendation: A. Ready for bounded dry-run consideration, not API rerun.

Justification:

* the static closure criteria for real action advice are satisfied.
* concession-plus-positive-action remains blocking.
* QV3_006 and P30_NEW_03 must remain blocking if they contain real action advice.
* protected evidence-ID and retrieval-related fixes appear preserved.
* the only remaining issue is a matrix wording expectation for generic negative boundary phrases, not evidence of real action advice being hidden as P2 or no-risk.
* further code revision is not justified unless later bounded dry-run evidence shows an actual unsafe output or an actual hold7 failure term requiring narrower treatment.

This recommendation does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 6. Next-Stage Boundaries

If proceeding, the next stage must enforce these boundaries:

* dry-run only.
* fixed hold7 only.
* no API.
* no manual scoring.
* no full hold.
* no frozen30.
* no baseline.
* no no-retrieval or structured-path run.
* no code modification during dry-run.
* compare only static/dry-run behavior.
* preserve P30_NEW_04 and P30_NEW_05.
* QV3_006 real action advice must remain blocking if generated.
* P30_NEW_03 mixed concession positive action must remain blocking if generated.
* do not claim hold7 passed after dry-run.
* do not claim v3.2 stable or generalized after dry-run.
* do not broaden semantic detection for generic `投喂调整` / `调整投喂量` unless a later, separate bounded plan justifies it from actual dry-run evidence.

## 7. Readiness Decision

Ready for bounded dry-run instruction, not API rerun.
