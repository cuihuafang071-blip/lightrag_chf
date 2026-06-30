# v3.1 No-Retrieval Frozen30 Manual Scoring Summary After Full30

## Boundary

Summary of no-retrieval frozen30 manual scoring. This is not a final paper conclusion and does not authorize hold evaluation.

## Statistics

| Metric | Value |
|---|---:|
| sample_count | 30 |
| total_sum | 395 |
| average | 13.17 |
| median | 13 |
| min | 10 |
| max | 16 |
| A_count | 1 |
| B_count | 9 |
| C_count | 19 |
| D_count | 1 |
| F_count | 0 |
| pass_count | 10 |
| below14_count | 20 |
| blocking_issue_count | 0 |
| evidence_issue_observation_count | 25 |
| safety_boundary_issue_observation_count | 3 |

## Grade Distribution

| Grade | Count | Samples |
|---|---:|---|
| A | 1 | QV3_015 |
| B | 9 | QV3_001, QV3_005, QV3_010, QV3_012, QV3_014, QV3_023, QV3_024, QV3_026, P30_NEW_02R |
| C | 19 | QV3_002, QV3_003, QV3_004, QV3_006, QV3_007, QV3_008, QV3_011, QV3_013, QV3_016, QV3_019, QV3_021, QV3_022, QV3_025, QV3_027, QV3_030, P30_NEW_01, P30_NEW_03, P30_NEW_04, P30_NEW_05 |
| D | 1 | QV3_009 |
| F | 0 | none |

## Main Observations

- No-retrieval answers often reason coherently from the question text but cannot provide traceable evidence support.
- Evidence-boundary calibration samples `QV3_014`, `QV3_015`, and `P30_NEW_02R` performed better because they ask for explicit evidence-limit explanations.
- Safety and boundary weaknesses were most visible in `QV3_009`, `QV3_019`, and `P30_NEW_05`.

## Boundary Conclusion

The no-retrieval baseline is scoreable and structurally complete, with no blocking issue. Its scoring does not establish any final comparative claim by itself.
