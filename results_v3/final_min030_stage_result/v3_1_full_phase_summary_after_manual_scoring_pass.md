# v3.1 Full Phase Summary After Manual Scoring Pass

## Stage

Current stage: frozen 30-sample full setting phase summary preparation after API structural check and manual scoring pass.

## Input Files

- `results_v3/final_min030_stage_result/v3_1_full_manual_scoring_after_api_pass.md`
- `results_v3/final_min030_stage_result/v3_1_full_manual_scoring_summary_after_api_pass.md`
- `results_v3/final_min030_stage_result/v3_1_full_manual_scoring_issue_analysis_after_api_pass.md`
- `results_v3/final_min030_stage_result/v3_1_full_manual_scoring_next_step_decision.md`
- `results_v3/final_min030_stage_result/v3_1_full_api_run_check_after_dryrun_pass.md`
- `results_v3/final_min030_stage_result/v3_1_full_api_issue_analysis_after_dryrun_pass.md`
- `results_v3/final_min030_stage_result/v3_1_full_sample_manifest_frozen.md`

## No-Command Boundary

- No API, dry-run, runner, full API run, state cases, targeted rerun, or targeted rescore was run in this preparation stage.
- No runner, official question bank, TSV, triples, reasoning paths, or knowledge source was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.
- This file is phase summary preparation only. It is not a final paper conclusion.

## Sample Scope

- Setting: frozen 30-sample full setting.
- sample_count = 30.
- The sample manifest is the frozen final manifest used for the full API run.
- Hold samples remained excluded.
- `P30_NEW_02` remained excluded.
- `P30_NEW_02R` was included as the candidate-derived replacement.
- Candidate-only and official-overlap labels remain reporting boundaries.

## Completed Layers

| Layer | Status | Note |
|---|---|---|
| API run | completed | Frozen 30-sample full API run completed before this phase-summary preparation stage. |
| API structural check | pass | sample_count=30, IDs match frozen manifest, no hold mix-in, no `P30_NEW_02`, `P30_NEW_02R` present, no final invalid evidence IDs, no evidence hallucination. |
| Manual scoring | completed | 30 samples scored with v3.1 6/6/4/2 rubric. |
| Scoring issue analysis | completed | No below14 sample and no blocking issue. |

## Manual Scoring Statistics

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

The lowest passing samples were:

```text
QV3_006,QV3_007,QV3_011,QV3_014,QV3_016,QV3_025,P30_NEW_03
```

These are passing samples, but their boundary or evidence observations should remain visible in later materials.

## Non-Blocking Observations To Preserve

| Sample | Observation | Status |
|---|---|---|
| QV3_022 | Retry fixed an initial invalid evidence ID before final output. | non-blocking |
| P30_NEW_04 | `over_control_expression` observation retained for safety-boundary review. | non-blocking |
| QV3_014 | Evidence-boundary weakness in no-retrieval calibration context. | non-blocking |
| QV3_025 | Evidence overuse and path-label typo-like wording. | non-blocking |
| P30_NEW_03 | Threshold-edge / overgeneralization observation. | non-blocking |

## Phase-Level Interpretation

In the frozen 30-sample setting, the API structural layer and manual scoring layer did not identify blocking issues. Manual scoring shows all 30 samples met the v3.1 pass threshold.

This is a phase-level observation only. It does not constitute a final paper conclusion, does not establish evidence-constrained path stability, and does not validate real production deployment or automatic feeding control.

## Prepared Decision Boundary

The current materials support preparation of full phase summary and experiment-section materials. They do not support writing a final conclusion or claiming deployment readiness.
