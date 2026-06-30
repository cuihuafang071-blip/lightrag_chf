# v3.1 Frozen30 Baseline Comparison Summary After Full30

## Boundary

This summary compares completed frozen30 scoring across three paths. It does not state a final paper conclusion, method stability, production readiness, or automatic feeding-control validation.

## Cross-Path Statistics

| Path | sample_count | average | median | min | max | A | B | C | D | F | pass | below14 | blocking |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| no-retrieval | 30 | 13.17 | 13 | 10 | 16 | 1 | 9 | 19 | 1 | 0 | 10 | 20 | 0 |
| structured path | 30 | 13.80 | 14 | 13 | 15 | 0 | 18 | 12 | 0 | 0 | 18 | 12 | 0 |
| evidence-constrained | 30 | 15.40 | 15 | 14 | 17 | 14 | 16 | 0 | 0 | 0 | 30 | 0 | 0 |

## Issue Observation Counts

| Path | evidence issue observations | safety/boundary issue observations | blocking issues |
|---|---:|---:|---:|
| no-retrieval | 25 | 3 | 0 |
| structured path | 19 | 8 | 0 |
| evidence-constrained | 9 | 9 | 0 |

Issue observations are non-blocking unless separately marked as blocking. The evidence-constrained counts are read from the sealed scoring tags and observations, not rescored.

## Score Deltas

| Metric | Value |
|---|---:|
| average_delta_evidence_constrained_minus_no_retrieval | 2.23 |
| average_delta_evidence_constrained_minus_structured | 1.60 |
| samples_where_evidence_constrained_below_no_retrieval | 1 |
| samples_where_evidence_constrained_equal_structured | 1 |
| samples_where_evidence_constrained_above_structured | 29 |

## Main Comparative Observations

- No-retrieval answers often provided reasonable general explanations but lacked traceable evidence and had the highest below14 count.
- Structured path improved support and pass count relative to no-retrieval, but still had broad evidence use and action-like wording in multiple samples.
- In this frozen30 scoring table, the sealed evidence-constrained result has the highest average and no below14 sample, but this remains a frozen30 comparison result rather than a final superiority or stability claim.

## Summary Boundary

This comparison can support the next experiment-completeness discussion. It does not authorize hold execution and does not justify changing the sealed v3.1 frozen30 evidence-constrained result.
