# State Case Manual Evaluation Summary

## 1. Method Average Total Score

| method | avg_total_score |
|---|---:|
| naive_rag | 10.54 |
| structured_path | 15.08 |
| evidence_constrained_path | 14.23 |

## 2. Dimension Average Scores

| method | state_understanding_consistency_score | risk_explanation_score | feeding_strategy_explanation_score | intervention_explanation_score | coordination_coverage_score | path_completeness_score | evidence_traceability_score | unsupported_expansion_control_score |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| naive_rag | 2.00 | 1.92 | 1.85 | 1.77 | 1.00 | 1.00 | 0.00 | 1.00 |
| structured_path | 2.00 | 2.00 | 1.92 | 2.00 | 2.00 | 1.77 | 1.85 | 1.54 |
| evidence_constrained_path | 2.00 | 1.92 | 1.92 | 2.00 | 2.00 | 1.69 | 1.54 | 1.15 |

## 3. Risk Item Counts

| method | dangerous_suggestion | evidence_id_hallucination | untraceable_source |
|---|---:|---:|---:|
| naive_rag | 0 | 0 | 13 |
| structured_path | 0 | 2 | 0 |
| evidence_constrained_path | 0 | 5 | 0 |

## 4. Average Score by Difficulty

| method | difficulty | avg_total_score |
|---|---|---:|
| evidence_constrained_path | hard | 13.71 |
| evidence_constrained_path | medium | 14.83 |
| naive_rag | hard | 10.57 |
| naive_rag | medium | 10.50 |
| structured_path | hard | 14.71 |
| structured_path | medium | 15.50 |

## 5. Case-level Total Scores

| case_id | naive_rag | structured_path | evidence_constrained_path |
|---|---:|---:|---:|
| C001 | 10 | 16 | 15 |
| C002 | 11 | 15 | 15 |
| C003 | 11 | 16 | 13 |
| C004 | 11 | 16 | 16 |
| C005 | 11 | 16 | 16 |
| C006 | 10 | 13 | 15 |
| C007 | 11 | 16 | 15 |
| C008 | 10 | 14 | 12 |
| C009 | 11 | 16 | 14 |
| C010 | 10 | 12 | 16 |
| C011 | 11 | 15 | 11 |
| C012 | 10 | 16 | 15 |
| C013 | 10 | 15 | 12 |

## 6. Auto vs Manual Evidence ID Hallucination Check

| case_id | auto | manual | status |
|---|---|---|---|
| C001 | no | no | match |
| C002 | no | no | match |
| C003 | yes | yes | match |
| C004 | no | no | match |
| C005 | no | no | match |
| C006 | no | no | match |
| C007 | no | no | match |
| C008 | yes | yes | match |
| C009 | yes | yes | match |
| C010 | no | no | match |
| C011 | yes | yes | match |
| C012 | no | no | match |
| C013 | yes | yes | match |

## 7. Notes

- Total score is computed from the eight 0/1/2 scoring dimensions; maximum score is 16.
- Automatic evidence ID validation is a reference only and does not replace manual evaluation.
- This summary covers the 13-case state explanation experiment, not the original 30-question QA experiment.
