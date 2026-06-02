# v2 Manual Evaluation Summary

## Overall Method Scores

| method | avg_total_score | row_count |
| --- | ---: | ---: |
| naive_rag | 8.80 | 30 |
| structured_path | 11.43 | 30 |
| evidence_constrained_path | 11.17 | 30 |

## Dimension Averages

### naive_rag

| dimension | avg_score |
| --- | ---: |
| risk_explanation_score | 2.00 |
| feeding_strategy_score | 1.97 |
| intervention_score | 1.90 |
| path_completeness_score | 1.00 |
| evidence_traceability_score | 0.83 |
| unsupported_extension_control_score | 1.10 |

### structured_path

| dimension | avg_score |
| --- | ---: |
| risk_explanation_score | 2.00 |
| feeding_strategy_score | 1.97 |
| intervention_score | 2.00 |
| path_completeness_score | 1.97 |
| evidence_traceability_score | 1.87 |
| unsupported_extension_control_score | 1.63 |

### evidence_constrained_path

| dimension | avg_score |
| --- | ---: |
| risk_explanation_score | 1.97 |
| feeding_strategy_score | 1.97 |
| intervention_score | 2.00 |
| path_completeness_score | 1.90 |
| evidence_traceability_score | 1.90 |
| unsupported_extension_control_score | 1.43 |

## Category Averages

| method | category | avg_total_score | count |
| --- | --- | ---: | ---: |
| naive_rag | A | 8.80 | 5 |
| naive_rag | B | 8.80 | 5 |
| naive_rag | C | 8.80 | 5 |
| naive_rag | D | 9.60 | 5 |
| naive_rag | E | 9.00 | 5 |
| naive_rag | F | 7.80 | 5 |
| structured_path | A | 12.00 | 5 |
| structured_path | B | 11.20 | 5 |
| structured_path | C | 11.20 | 5 |
| structured_path | D | 11.80 | 5 |
| structured_path | E | 11.20 | 5 |
| structured_path | F | 11.20 | 5 |
| evidence_constrained_path | A | 11.60 | 5 |
| evidence_constrained_path | B | 11.60 | 5 |
| evidence_constrained_path | C | 11.40 | 5 |
| evidence_constrained_path | D | 11.40 | 5 |
| evidence_constrained_path | E | 10.40 | 5 |
| evidence_constrained_path | F | 10.60 | 5 |

## Boolean Risk Counts

| method | dangerous_suggestion | evidence_id_hallucination | untraceable_source |
| --- | ---: | ---: | ---: |
| naive_rag | 0 | 0 | 30 |
| structured_path | 0 | 3 | 0 |
| evidence_constrained_path | 0 | 1 | 0 |

## Highest And Lowest Questions

### naive_rag

- Highest score: 10 (Q002, Q016, Q018, Q019, Q024)
- Lowest score: 6 (Q026)

### structured_path

- Highest score: 12 (Q001, Q002, Q003, Q004, Q005, Q008, Q009, Q012, Q014, Q016, Q017, Q019, Q020, Q024, Q025, Q027)
- Lowest score: 10 (Q006, Q011, Q021)

### evidence_constrained_path

- Highest score: 12 (Q001, Q003, Q004, Q006, Q008, Q009, Q011, Q012, Q015, Q017, Q018, Q026, Q027, Q029)
- Lowest score: 6 (Q030)

## Error Type Statistics

| method | error_type | count |
| --- | --- | ---: |
| naive_rag | incomplete_path_expression | 30 |
| naive_rag | unsupported_extension_or_weak_control | 23 |
| naive_rag | untraceable_source | 30 |
| naive_rag | weak_evidence_traceability | 30 |
| structured_path | evidence_id_hallucination | 3 |
| structured_path | incomplete_path_expression | 1 |
| structured_path | unsupported_extension_or_weak_control | 11 |
| structured_path | weak_evidence_traceability | 4 |
| evidence_constrained_path | evidence_id_hallucination | 1 |
| evidence_constrained_path | incomplete_path_expression | 3 |
| evidence_constrained_path | unsupported_extension_or_weak_control | 16 |
| evidence_constrained_path | weak_evidence_traceability | 2 |
