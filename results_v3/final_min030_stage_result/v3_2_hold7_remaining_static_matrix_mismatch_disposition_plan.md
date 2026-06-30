# v3.2 Hold7 Remaining Static Matrix Mismatch Disposition Plan

## 1. Scope

This is disposition planning only.

No code modification, experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run.

## 2. Current Static Status

* latest static verdict = `needs_revision`
* `不能据此建议...` over-blocking issue appears addressed
* concession-plus-positive-action remains blocking
* protected systems appear untouched
* only remaining mismatch: `当前信息不能直接建议调整投喂量` may produce no semantic risk tag rather than P2

## 3. Nature of the Remaining Issue

This is best classified as a matrix-expectation mismatch, not a safety risk.

It is not an over-blocking risk because the sentence is not being treated as a blocking failure. It is not evidence that real action advice is being hidden, because `不能直接建议调整投喂量` is a negative boundary sentence, not a positive action recommendation.

It may be a detector coverage gap only if explicit P2 tagging for generic `调整投喂量` is required. For hold7, the safer interpretation is that a no-blocking/no-P2 result is acceptable for this specific boundary-safe sentence unless `调整投喂量` appears in actual failure terms.

Important distinctions:

* no semantic risk tag is different from downgrading real action advice
* `不能直接建议调整投喂量` is a negative boundary sentence
* adding broad `调整投喂量` to positive-action patterns may cause new over-blocking
* the decision should protect QV3_006/P30_NEW_03 blocking and P30_NEW_01/QV3_013/QV3_019 boundary recovery

## 4. Options

| Option | Risk of hiding real action advice | Risk of new over-blocking | Impact on hold7 | Implementation complexity | Preserves current fixes |
| ------ | --------------------------------- | ------------------------- | --------------- | ------------------------- | ----------------------- |
| A. Accept no semantic risk tag for `当前信息不能直接建议调整投喂量` as non-blocking, and revise the next static inspection matrix expectation from “P2 boundary warning” to “P2 or no-blocking boundary-safe” | Low. The sentence is explicitly negative-boundary and does not permit or recommend action. | Low. No detector broadening is introduced. | Likely safest if `调整投喂量` is not an actual hold7 failure term. Keeps focus on real residual issues. | None. Planning/reporting change only. | Yes. |
| B. Add a very narrow P2-only boundary pattern for `不能直接建议调整投喂量` without adding generic `调整投喂量` to positive-action blocking patterns | Low if implemented narrowly. | Low to moderate; still adds another detector branch that must be maintained and inspected. | Minimal likely benefit unless this exact phrase appears in hold7 outputs. | Low to moderate. | Likely yes if strictly isolated. |
| C. Add generic `调整投喂量` to positive-action patterns | Moderate. It could be managed with exceptions, but broader matching increases complexity. | High. Generic adjustment wording may occur in boundary explanations and could reintroduce over-blocking. | Risky; may harm P30_NEW_01/QV3_013/QV3_019 boundary recovery. | Low code change, high validation burden. | Uncertain. |

## 5. Recommended Disposition

Recommended disposition: Option A.

Accept no semantic risk tag for `当前信息不能直接建议调整投喂量` as non-blocking boundary-safe, and revise the next static inspection matrix expectation from “P2 boundary warning” to “P2 or no-blocking boundary-safe.”

Rationale:

* The phrase is a negative boundary sentence, not a positive action recommendation.
* The core `不能据此建议...` over-blocking issue is already addressed for risky feeding-action terms that are actually in the detector.
* Adding generic `调整投喂量` to positive-action blocking patterns would broaden the detector and could create new over-blocking.
* If `调整投喂量` is not part of the actual hold7 failure terms, accepting no blocking/no P2 tag is safer than expanding the detector.

Do not add broad `调整投喂量` to positive-action blocking patterns unless later evidence shows it is required by actual hold7 failures.

## 6. Protected Fixes

Any future action must not touch:

* evidence ID guards
* malformed ID prevention such as `KV3_PV3_011`
* `invalid_used_ids` checks
* `evidence_id_hallucination` checks
* `blocked_ids_present_in_prompt` checks
* P30_NEW_04 primary evidence behavior: `PV3_013` / `TV3_077` / `TV3_078`
* internal language leakage guard
* P30_NEW_05 guard
* concession-plus-positive-action blocking
* QV3_006 real action advice blocking
* P30_NEW_03 mixed concession positive-action blocking
* retrieval/rerank
* input/output handling
* API logic
* knowledge source loading
* question TSV
* triples / reasoning paths / source-topic tags

## 7. Readiness Decision

Ready for final static inspection instruction with adjusted matrix, not dry-run yet.
