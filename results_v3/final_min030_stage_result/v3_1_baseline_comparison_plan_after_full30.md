# v3.1 Baseline Comparison Plan After Full30

## Stage Boundary

This is a plan only. It does not authorize or execute API calls, dry-runs, runner calls, manual scoring, targeted repair, code edits, TSV edits, triple edits, reasoning-path edits, or knowledge-source edits.

## Purpose

Prepare a frozen 30-sample baseline comparison against the already closed evidence-constrained path result.

The comparison is intended to support later analysis of whether the evidence-constrained path improves evidence traceability, explanation quality, safety-boundary behavior, and answer stability relative to baseline paths. It does not itself prove superiority until the baseline runs and separate scoring are completed.

## Compared Paths

| Path | Status before this plan | Role in comparison | Execution rule |
|---|---|---|---|
| no-retrieval baseline | not yet executed for this frozen30 comparison package | Tests answer behavior without retrieval context. | Execute only after explicit user authorization. |
| structured path baseline | not yet executed for this frozen30 comparison package | Tests structured retrieval without evidence-constrained allowed-ID enforcement. | Execute only after explicit user authorization. |
| evidence-constrained path | already completed and sealed for frozen30 | Existing closed result used as reference path. | Do not rerun and do not modify. |

## Sample Scope

Use the sealed runner-compatible frozen manifest TSV:

```text
results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv
```

The frozen30 scope contains 30 rows and must not be changed. It excludes the hold IDs and `P30_NEW_02`; it includes `P30_NEW_02R`.

## Exclusion Rules

- Do not mix hold IDs into frozen30 baseline comparison.
- Do not include `P30_NEW_02`.
- Do not remove `P30_NEW_02R`.
- Do not modify the frozen manifest TSV.
- Do not modify the closed evidence-constrained output or scoring.
- Do not describe candidate-derived rows as official question-bank rows.

## Existing Evidence-Constrained Reference Inputs

Use existing closed artifacts as reference inputs only:

```text
results_v3/question_evidence_constrained_results_v3_1_full_api_after_dryrun_pass.md
results_v3/final_min030_stage_result/v3_1_full_manual_scoring_after_api_pass.md
results_v3/final_min030_stage_result/v3_1_full_manual_scoring_summary_after_api_pass.md
results_v3/final_min030_stage_result/v3_1_full_final_result_table_for_reporting.md
```

These files should not be edited, rescored, or overwritten.

## Baseline Output Naming

Proposed API output files:

```text
results_v3/question_no_retrieval_results_v3_1_frozen30_baseline_after_full30.md
results_v3/question_structured_path_results_v3_1_frozen30_baseline_after_full30.md
```

Proposed structural-check notes after execution:

```text
results_v3/final_min030_stage_result/v3_1_no_retrieval_frozen30_api_structural_check_after_full30.md
results_v3/final_min030_stage_result/v3_1_structured_path_frozen30_api_structural_check_after_full30.md
```

Proposed scoring outputs after separate scoring authorization:

```text
results_v3/final_min030_stage_result/v3_1_no_retrieval_frozen30_manual_scoring_after_full30.md
results_v3/final_min030_stage_result/v3_1_no_retrieval_frozen30_manual_scoring_summary_after_full30.md
results_v3/final_min030_stage_result/v3_1_structured_path_frozen30_manual_scoring_after_full30.md
results_v3/final_min030_stage_result/v3_1_structured_path_frozen30_manual_scoring_summary_after_full30.md
```

Proposed comparison outputs after all scoring is complete:

```text
results_v3/final_min030_stage_result/v3_1_frozen30_cross_path_comparison_table_after_full30.md
results_v3/final_min030_stage_result/v3_1_frozen30_baseline_comparison_summary_after_full30.md
```

## Execution Order

1. User explicitly authorizes baseline execution only.
2. Run no-retrieval frozen30 baseline.
3. Run structured-path frozen30 baseline.
4. Perform structural checks on the two new baseline outputs.
5. Stop before manual scoring unless the user separately authorizes scoring.
6. Stop before independent hold evaluation unless the user separately authorizes hold execution.

## Plan Conclusion

Baseline comparison preparation is scoped to the frozen 30 IDs and is ready for user authorization of baseline execution first. It is not authorization to run hold evaluation or automatic scoring.
