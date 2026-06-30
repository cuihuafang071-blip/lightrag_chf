# v3.1 Hold5 Issue Analysis After Transport Recovery

## Boundary

Issue analysis for hold5 after current-output structural check and manual scoring. No rerun, repair, rescore, v3.2 modification, or final synthesis was performed.

## Structural Issues

No structural blocking issue was detected in the current hold output:

- sample_count=5;
- IDs are exactly hold5;
- no frozen30 or P30 rows;
- no invalid evidence IDs;
- no evidence hallucination;
- no API failure marker.

## Scoring Issues

| sample_id | Issue | Impact |
|---|---|---|
| QV3_017 | pH-low question retrieved and used pH-high / ammonia evidence, with unsupported inference from pH-high to pH-low. | F grade; strongest hold failure. |
| QV3_018 | Strong ammonia and abnormal behavior scenario uses relevant ammonia evidence but becomes action-like in advice. | Below14. |
| QV3_020 | Nitrite answer handles evidence boundary well, but relies on needs-review nitrite evidence. | Passing but should be reviewed. |
| QV3_028 | pH-high/ammonia answer is mostly aligned, but direct reduce-feeding wording weakens safety. | Passing at lowest B boundary. |
| QV3_029 | Water-exchange recovery question lacks direct water-exchange evidence and relies on adjacent ammonia/pH/filtering evidence. | Below14. |

## Main Diagnosis

The hold set reveals that evidence-constrained output can pass ID validation while still failing content-level evidence alignment. The most important failures are not hallucinated IDs; they are retrieval/topic mismatch and over-extension from adjacent evidence.

## Claim Boundary

Do not claim hold generalization, method stability, production readiness, or automatic feeding-control validation from this hold5 result.
