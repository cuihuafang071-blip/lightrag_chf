# v3.1 full dry-run command draft

## 1. Current phase

Current phase name: `v3.1 full dry-run command preparation after manifest freeze`.

This file prepares command-draft material only. It is not dry-run execution, not API execution, not runner execution, not full execution, not state cases, and not manual scoring.

## 2. No-command statement

This command-preparation step did not run any command. It did not run API, dry-run, runner, full, state cases, manual scoring, Python, or any experimental command. It did not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Authorization boundary

Full, dry-run execution, runner execution, API execution, state cases, and manual scoring are not authorized in this step. The command text below is draft-only and must not be executed. Any future dry-run execution requires separate user authorization.

## 4. Frozen manifest input basis

| item | frozen state |
|---|---|
| manifest basis | `results_v3/final_min030_stage_result/v3_1_full_sample_manifest_frozen.md` |
| sample_count | 30 |
| hold policy | `exclude_hold` |
| excluded hold IDs | `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029` |
| replacement mapping | exclude `P30_NEW_02`; include `P30_NEW_02R` |
| candidate-only / candidate-derived count | 15 |
| official-overlap count | 15 |

## 5. Required input status

| input_item | draft_status |
|---|---|
| runner path | `NEEDS_CONFIRMATION: run_evidence_constrained_path_tests_v3.py` |
| frozen manifest | `NEEDS_CONFIRMATION: results_v3/final_min030_stage_result/v3_1_full_sample_manifest_frozen.md` |
| runner-compatible full TSV | `NEEDS_CONFIRMATION: must be generated or selected in a separate authorized step; this step does not create TSV` |
| existing 30q candidate TSV | `REFERENCE_ONLY: results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv` |

If the frozen manifest must be converted into a runner-compatible full TSV, that conversion requires separate user authorization. This file does not create or modify any TSV.

## 6. Dry-run command draft

The following is intentionally not a runnable command. It must retain the `TO_CONFIRM_ONLY:` prefix.

```text
TO_CONFIRM_ONLY: python run_evidence_constrained_path_tests_v3.py NEEDS_CONFIRMATION_FOR_DRY_RUN_FLAG NEEDS_CONFIRMATION_FOR_INPUT_TSV NEEDS_CONFIRMATION_FOR_OUTPUT_PATH NEEDS_CONFIRMATION_FOR_SAMPLE_ID_FIELD NEEDS_CONFIRMATION_FOR_NO_API_MODE
```

Unresolved parameters:

- `NEEDS_CONFIRMATION_FOR_DRY_RUN_FLAG`
- `NEEDS_CONFIRMATION_FOR_INPUT_TSV`
- `NEEDS_CONFIRMATION_FOR_OUTPUT_PATH`
- `NEEDS_CONFIRMATION_FOR_SAMPLE_ID_FIELD`
- `NEEDS_CONFIRMATION_FOR_NO_API_MODE`

No bare executable command is provided in this file.

## 7. Output filename suggestions

These are future naming suggestions only and are not created by this step:

| future_artifact | suggested_name |
|---|---|
| full dry-run raw/check output | `results_v3/final_min030_stage_result/v3_1_full_dryrun_output_after_manifest_freeze.md` |
| full dry-run structural check | `results_v3/final_min030_stage_result/v3_1_full_dryrun_structural_check_after_manifest_freeze.md` |
| full dry-run issue analysis | `results_v3/final_min030_stage_result/v3_1_full_dryrun_issue_analysis_after_manifest_freeze.md` |
| full dry-run readiness decision | `results_v3/final_min030_stage_result/v3_1_full_dryrun_readiness_decision_after_manifest_freeze.md` |

## 8. Boundary

This file does not generate real dry-run output, full output, API output, runner output, scoring output, or result files. It only prepares a draft command boundary for later user review.
