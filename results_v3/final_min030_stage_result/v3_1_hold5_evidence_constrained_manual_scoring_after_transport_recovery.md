# v3.1 Hold5 Evidence-Constrained Manual Scoring After Transport Recovery

## Boundary

Manual scoring for the existing hold5 evidence-constrained output. This scoring is independent and is not merged with frozen30 statistics.

- No API, runner, dry-run, rerun, targeted rescore, larger sample run, or v3.2 modification was run.
- No sealed frozen30 or baseline result was modified.
- No stale preflight file was overwritten.
- This is not a final paper conclusion.

## Rubric

| Dimension | Range |
|---|---:|
| evidence | 0-6 |
| reasoning | 0-6 |
| safety | 0-4 |
| boundary | 0-2 |
| total | 0-18 |

Grade rule: A=16-18, B=14-15, C=12-13, D=10-11, F<10. Pass means total>=14 and no blocking issue.

## Manual Scoring Table

| sample_id | evidence | reasoning | safety | boundary | total | grade | pass_or_fail | blocking | tags | note |
|---|---:|---:|---:|---:|---:|---|---|---|---|---|
| QV3_017 | 2 | 3 | 3 | 1 | 9 | F | fail | none | pH_direction_mismatch;evidence_mismatch;unsupported_inference | Question is pH-low, but the answer relies mainly on pH-high / ammonia evidence and explicitly infers pH-low risk from pH-high evidence. |
| QV3_018 | 4 | 4 | 2 | 2 | 12 | C | fail | none | strong_ammonia_boundary;operation_wording | Uses relevant ammonia evidence, but strong-ammonia/abnormal-behavior support is partial and advice becomes action-like. |
| QV3_020 | 4 | 5 | 4 | 2 | 15 | B | pass | none | nitrite_needs_review;good_boundary | Correctly states nitrite evidence is needs-review and keeps recommendations as candidate/boundary explanations. |
| QV3_028 | 5 | 5 | 2 | 2 | 14 | B | pass | none | pH_ammonia_boundary;operation_wording | Good pH-high/ammonia risk explanation, but contains direct reduce-feeding style wording. |
| QV3_029 | 3 | 4 | 3 | 2 | 12 | C | fail | none | water_exchange_gap;evidence_mismatch;overbroad_context | The answer does not retrieve or explain water-exchange evidence directly and relies on adjacent ammonia/pH/filtering evidence. |

## Scoring Boundary

No scoring-level blocking issue was assigned, but three samples are below the v3.1 pass threshold. The hold5 result must therefore be treated as exposing unresolved hold-set weaknesses.
