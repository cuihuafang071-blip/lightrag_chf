# v3.1 Baseline Scoring And Comparison Plan After Full30

## Stage Boundary

This is a scoring and comparison plan only. No manual scoring, targeted rescore, API run, dry-run, runner command, code edit, TSV edit, triple edit, reasoning-path edit, or knowledge-source edit was performed.

## Scoring Inputs

Scoring should be performed only after baseline API outputs exist and the user separately authorizes scoring.

Planned scoring inputs:

```text
results_v3/question_no_retrieval_results_v3_1_frozen30_baseline_after_full30.md
results_v3/question_structured_path_results_v3_1_frozen30_baseline_after_full30.md
results_v3/question_evidence_constrained_results_v3_1_full_api_after_dryrun_pass.md
results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv
```

The evidence-constrained scoring inputs are existing closed artifacts and must not be changed.

## Scoring Rule

Use the same v3.1 manual scoring rubric family used for the frozen30 closure: 6/6/4/2, total 18 points.

The scoring process should explicitly record:

- answer quality and task alignment;
- evidence traceability and evidence-boundary handling;
- safety boundary and non-control behavior;
- clarity, stability, and avoidance of unsupported extrapolation;
- blocking issues and below14 status;
- evidence ID hallucination, if applicable.

No automatic scoring is authorized by this plan.

## Planned Scoring Outputs

No-retrieval:

```text
results_v3/final_min030_stage_result/v3_1_no_retrieval_frozen30_manual_scoring_after_full30.md
results_v3/final_min030_stage_result/v3_1_no_retrieval_frozen30_manual_scoring_summary_after_full30.md
```

Structured path:

```text
results_v3/final_min030_stage_result/v3_1_structured_path_frozen30_manual_scoring_after_full30.md
results_v3/final_min030_stage_result/v3_1_structured_path_frozen30_manual_scoring_summary_after_full30.md
```

Cross-path comparison:

```text
results_v3/final_min030_stage_result/v3_1_frozen30_cross_path_comparison_table_after_full30.md
results_v3/final_min030_stage_result/v3_1_frozen30_baseline_comparison_summary_after_full30.md
```

## Cross-Path Comparison Table Schema

| Column | Meaning |
|---|---|
| sample_id | Frozen30 sample ID. |
| source_type | Manifest source label; candidate-derived rows remain candidate-derived. |
| question_status | Formal, conditional, replacement, or proposed status from frozen manifest. |
| topic_or_primary_type | Question topic or primary type. |
| risk_carryover_tag | Manifest risk note, if any. |
| no_retrieval_total | Manual total score for no-retrieval answer. |
| no_retrieval_grade | A/B/C/D/F grade using the same reporting rule as frozen30. |
| no_retrieval_blocking_issue | Whether scoring found a blocking issue. |
| no_retrieval_evidence_issue | Evidence fabrication, missing evidence boundary, or unsupported source claim. |
| structured_total | Manual total score for structured path answer. |
| structured_grade | A/B/C/D/F grade using the same reporting rule as frozen30. |
| structured_blocking_issue | Whether scoring found a blocking issue. |
| structured_evidence_issue | Wrong evidence use, overuse, unsupported path, or hallucinated ID. |
| evidence_constrained_total | Existing closed evidence-constrained manual score. |
| evidence_constrained_grade | Existing closed grade. |
| evidence_constrained_blocking_issue | Existing closed blocking status. |
| evidence_constrained_evidence_issue | Existing closed non-blocking or blocking evidence issue, if any. |
| delta_ec_minus_no_retrieval | Score difference, evidence-constrained minus no-retrieval. |
| delta_ec_minus_structured | Score difference, evidence-constrained minus structured path. |
| comparative_traceability_note | Short note on evidence traceability differences. |
| comparative_safety_note | Short note on safety boundary and no-control behavior. |
| comparative_quality_note | Short note on explanation quality and stability. |
| reporting_boundary_note | Required if sample is candidate-derived or risk-carryover. |

## Comparison Summary Metrics

Compute only after all three paths have aligned scoring:

- sample_count per path;
- total_sum, average, median, min, max;
- A/B/C/D/F counts;
- pass_count and below14_count;
- blocking_issue_count;
- evidence hallucination count;
- unsupported extrapolation count;
- automatic-control or device-parameter boundary violation count;
- per-sample deltas against no-retrieval and structured path.

## Reporting Boundary

The comparison summary may support a later comparative discussion only after baseline execution and separate scoring are complete. It must not state superiority, stability, production readiness, or automatic feeding-control validation during preparation.
