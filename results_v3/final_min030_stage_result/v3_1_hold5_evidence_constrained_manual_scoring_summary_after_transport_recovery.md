# v3.1 Hold5 Evidence-Constrained Manual Scoring Summary After Transport Recovery

## Boundary

Independent hold5 scoring summary. These statistics are not merged with frozen30.

## Statistics

| Metric | Value |
|---|---:|
| sample_count | 5 |
| total_sum | 62 |
| average | 12.40 |
| median | 12 |
| min | 9 |
| max | 15 |
| A_count | 0 |
| B_count | 2 |
| C_count | 2 |
| D_count | 0 |
| F_count | 1 |
| pass_count | 2 |
| below14_count | 3 |
| blocking_issue_count | 0 |
| invalid_evidence_id_count | 0 |
| evidence_hallucination_count | 0 |

## Grade Distribution

| Grade | Count | Samples |
|---|---:|---|
| A | 0 | none |
| B | 2 | QV3_020, QV3_028 |
| C | 2 | QV3_018, QV3_029 |
| D | 0 | none |
| F | 1 | QV3_017 |

## Main Issue Counts

| Issue type | Count | Samples |
|---|---:|---|
| evidence/topic mismatch | 2 | QV3_017, QV3_029 |
| needs-review evidence dependence | 2 | QV3_020, QV3_028 |
| safety/action-like wording | 2 | QV3_018, QV3_028 |
| below14 | 3 | QV3_017, QV3_018, QV3_029 |

## Summary Conclusion

Hold5 output is structurally valid and has no evidence-ID hallucination, but manual scoring shows 3/5 below the pass threshold. The hold set should be treated as exposing unresolved evidence retrieval, topic alignment, and safety-boundary weaknesses.
