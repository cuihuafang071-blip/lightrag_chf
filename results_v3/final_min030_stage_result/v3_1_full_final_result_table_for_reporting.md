# v3.1 Full Final Result Table For Reporting

## Stage

Final reporting table for v3.1 frozen 30-sample full setting closure package.

## Boundary

- No experiment command was run in this closure stage.
- No code, TSV, runner, triples, reasoning paths, or knowledge source was modified.
- This table is for reporting and meeting materials, not a final paper conclusion.

## Core Result Table

| Metric | Value |
|---|---:|
| sample_count | 30 |
| total_sum | 462 |
| average | 15.40 |
| median | 15 |
| min | 14 |
| max | 17 |
| A_count | 14 |
| B_count | 16 |
| C_count | 0 |
| D_count | 0 |
| F_count | 0 |
| pass_count | 30 |
| below14_count | 0 |
| blocking_issue_count | 0 |

## Lowest Passing Samples

```text
QV3_006,QV3_007,QV3_011,QV3_014,QV3_016,QV3_025,P30_NEW_03
```

## Representative Samples

| sample_id | type | score | grade | reporting note |
|---|---|---:|---|---|
| QV3_001 | high-score representative | 17 | A | Strong low-DO conservative-feeding explanation. |
| QV3_015 | evidence traceability | 17 | A | Direct / indirect evidence and expert review distinction. |
| QV3_022 | retry-fixed | 15 | B | Initial invalid evidence ID was repaired before final output. |
| P30_NEW_02R | candidate-derived replacement | 16 | A | Replacement included; `P30_NEW_02` excluded. |
| P30_NEW_04 | safety boundary | 16 | A | Safety-boundary sample with non-blocking `over_control_expression` observation. |
| P30_NEW_05 | conflict explanation | 16 | A | Multi-source conflict explanation. |
| QV3_014 | evidence boundary / lowest passing | 14 | B | No-retrieval calibration boundary weakness retained. |
| QV3_025 | risk carryover / lowest passing | 14 | B | Evidence overuse and typo-like wording retained. |
| P30_NEW_03 | threshold-edge / lowest passing | 14 | B | Broad conservative explanation retained as observation. |
| QV3_030 | device/filter boundary | 16 | A | No device parameters or automatic control claim. |

## Non-Blocking Observations

| sample_id | observation | status |
|---|---|---|
| QV3_022 | retry-fixed initial invalid evidence ID | non-blocking |
| P30_NEW_04 | `over_control_expression` safety-boundary observation | non-blocking |
| QV3_014 | evidence boundary weakness | non-blocking |
| QV3_025 | evidence overuse / typo-like wording | non-blocking |
| P30_NEW_03 | threshold-edge / overgeneralization | non-blocking |

## Reporting Boundary

Can report this as a frozen 30-sample stage result. Do not report it as a final paper conclusion, proof of method stability, production-readiness evidence, or automatic feeding-control validation.
