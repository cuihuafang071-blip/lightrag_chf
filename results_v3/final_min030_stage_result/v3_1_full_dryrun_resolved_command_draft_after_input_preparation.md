# v3.1 full dry-run resolved command draft after input preparation

## 1. Scope

This file provides a resolved draft command for possible future full dry-run execution after frozen manifest input preparation. It is not an executed command and does not authorize execution.

## 2. No experimental command statement

No API, dry-run, runner, full, state cases, manual scoring, or Python runner command was executed. No code, official question bank, triples, reasoning paths, or knowledge source was modified. No `.env`, API key, base_url, token, secret, or sensitive variable was read or output.

## 3. Input basis

| item | value |
|---|---|
| frozen manifest | `results_v3/final_min030_stage_result/v3_1_full_sample_manifest_frozen.md` |
| runner-compatible full TSV | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` |
| sample_count | 30 |
| hold policy | `exclude_hold` |
| replacement mapping | exclude `P30_NEW_02`; include `P30_NEW_02R` |
| runner | `run_evidence_constrained_path_tests_v3.py` |
| triples | `aquaculture_triples_v3.tsv` |
| reasoning paths | `aquaculture_reasoning_paths_v3.md` |

## 4. Resolved command draft

The command below is a draft only. It must keep the `TO_CONFIRM_ONLY:` prefix and must not be copied as a bare executable command.

```text
TO_CONFIRM_ONLY: .venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv \
  --triples aquaculture_triples_v3.tsv \
  --paths aquaculture_reasoning_paths_v3.md \
  --sample-ids QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05 \
  --min-rerank-score 0.30 \
  --retry-on-invalid-ids \
  --max-id-retry 1 \
  --promptfix-targeted-v3-1 \
  --promptfix-micro-v3-1 \
  --promptfix-micro-v3-1-v2 \
  --promptfix-micro-v3-1-v3 \
  --evidence-traceability-gate-v3-1 \
  --skip-dotenv \
  --dry-run \
  --output results_v3/question_evidence_constrained_results_v3_1_full_dryrun_after_manifest_freeze.md
```

## 5. Resolved parameter checklist

| parameter_area | resolved_value |
|---|---|
| dry-run flag | `--dry-run` |
| no-API / dotenv boundary | `--dry-run` plus `--skip-dotenv` |
| input TSV | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` |
| sample ID field | `question_id` |
| explicit sample IDs | 30 frozen IDs listed through `--sample-ids` |
| output path | `results_v3/question_evidence_constrained_results_v3_1_full_dryrun_after_manifest_freeze.md` |
| triples path | `aquaculture_triples_v3.tsv` |
| paths path | `aquaculture_reasoning_paths_v3.md` |
| rerank threshold | `--min-rerank-score 0.30` |
| retry | `--retry-on-invalid-ids --max-id-retry 1` |
| promptfix | targeted + micro v1/v2/v3 flags included |
| traceability gate | `--evidence-traceability-gate-v3-1` |

## 6. Expected future companion check files

These files are not created by this command-preparation step:

| future_artifact | suggested_path |
|---|---|
| dry-run structural check | `results_v3/final_min030_stage_result/v3_1_full_dryrun_structural_check_after_manifest_freeze.md` |
| dry-run issue analysis | `results_v3/final_min030_stage_result/v3_1_full_dryrun_issue_analysis_after_manifest_freeze.md` |
| dry-run readiness decision | `results_v3/final_min030_stage_result/v3_1_full_dryrun_readiness_decision_after_manifest_freeze.md` |

## 7. Execution boundary

This command draft does not authorize execution. A future user authorization may authorize full dry-run execution only. It must not authorize API, full execution, state cases, or manual scoring.
