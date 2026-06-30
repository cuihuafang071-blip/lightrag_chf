# v3.1 Hold5 Independent Evaluation Summary After Transport Recovery

## Boundary

This is an independent hold5 evaluation summary. It is not merged with frozen30 evidence-constrained or baseline statistics and does not support final stability or production-readiness claims.

## Execution State

| Item | Status |
|---|---|
| hold rows recovered | yes |
| hold-only TSV created | yes |
| hold API rerun in this continuation | no |
| current-output structural check | pass |
| manual scoring | completed |
| frozen30 statistics modified | no |
| baseline comparison modified | no |

## Hold5 Result

| Metric | Value |
|---|---:|
| sample_count | 5 |
| average | 12.40 |
| median | 12 |
| min | 9 |
| max | 15 |
| pass_count | 2 |
| below14_count | 3 |
| blocking_issue_count | 0 |
| invalid_evidence_id_count | 0 |
| evidence_hallucination_count | 0 |

## Interpretation Boundary

The hold5 output passed structural checks and evidence-ID validation, but scoring did not pass as a hold evaluation set. The main unresolved issues are evidence/topic mismatch for pH-low and water-exchange scenarios, plus action-like wording in high-risk ammonia/pH cases.

This result should be used as a diagnostic hold-set finding, not as a final method conclusion.
