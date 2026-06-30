# v3.1 Hold5 Issue Review After Failed Hold Evaluation

## Boundary

This review is based on the completed hold5 structural check and manual scoring artifacts.

- No API, runner, dry-run, hold rerun, targeted rerun/rescore, frozen30 run, baseline rerun, larger sample run, or v3.2 execution was performed.
- No code, TSV, triples, reasoning paths, knowledge source, sealed result, baseline result, or hold scoring file was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.
- This review does not claim method stability, hold pass, production readiness, or final paper conclusions.

## Global Finding

The hold5 output is structurally valid but scoring-failed.

| Structural / scoring item | Result |
|---|---|
| sample_count | 5 |
| invalid evidence IDs | 0 |
| evidence hallucination | 0 |
| blocking issues | 0 |
| average | 12.40 |
| below14 | 3 |
| hold scoring status | failed |

ID validity only proves that cited evidence IDs were inside each sample's allowed-ID set. It does not prove that the evidence topic directly matches the question, that needs-review evidence is fully supported, or that action-like wording is safe.

## Per-Sample Review

| sample_id | score | status | issue classes | review |
|---|---:|---|---|---|
| QV3_017 | 9 | fail | retrieval/topic mismatch; knowledge gap; reasoning path gap; gate/rerank weakness; prompt boundary weakness | The question asks about low pH and unstable feeding, but the answer used pH-high / ammonia interaction evidence as the main support. The output acknowledged the pH-low gap but still inferred low-pH risk from high-pH evidence, so valid IDs did not equal valid topical support. |
| QV3_018 | 12 | fail | knowledge gap; safety wording; prompt boundary weakness | The ammonia evidence is relevant, but the scenario is stronger than the available "mild ammonia" path and includes abnormal fish behavior. The answer moved from explanation into action-like advice, which weakened safety even without giving doses or thresholds. |
| QV3_020 | 15 | pass | needs-review evidence dependence; knowledge gap; reasoning path gap | The nitrite answer stayed within candidate/boundary language, but the available nitrite triples and path are needs-review rather than verified. This is passing because the boundary was explicit, not because the nitrite evidence is fully supported. |
| QV3_028 | 14 | pass | needs-review evidence dependence; safety wording; prompt boundary weakness | pH-high plus ammonia evidence is on topic, but part of the pH-temperature-ammonia path remains partial/needs-review. Direct reduce-feeding style language weakened safety and left this at the lowest B boundary. |
| QV3_029 | 12 | fail | retrieval/topic mismatch; knowledge gap; reasoning path gap; gate/rerank weakness | The question asks why water-exchange relief should not imply immediate or unique feeding recovery. The answer relied on adjacent ammonia, pH, high-temperature, and filtering evidence instead of direct water-exchange recovery evidence. IDs were valid, but the content did not directly cover the water-exchange scenario. |

## Required Distinctions

- Structural pass is not a scoring pass: the file is complete, has the right IDs, and has no evidence-ID hallucination, but 3/5 samples are below14.
- ID valid is not evidence-topic aligned: QV3_017 and QV3_029 cite allowed IDs that do not directly answer the target scenario.
- Needs-review evidence is not fully supported: QV3_020 and QV3_028 can only support candidate or boundary statements where paths/triples remain pending.
- Action-like wording is not automatically safe: QV3_018 and QV3_028 avoid explicit doses or thresholds, but still phrase advice too much like operational management.

## Main Failure Pattern

The strongest hold failure is content-level evidence alignment, not evidence-ID validation. The runner can constrain IDs to the allowed set, but allowed retrieval still included adjacent topics that the answer over-extended into direct support.

