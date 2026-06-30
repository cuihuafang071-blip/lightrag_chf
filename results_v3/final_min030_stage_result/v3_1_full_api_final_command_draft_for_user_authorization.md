# v3.1 full API final command draft for user authorization

## 1. Current phase

Current phase name: `v3.1 full API execution readiness finalization`.

This file freezes the final API command draft for possible user authorization. It is not execution.

## 2. No-execution statement

No API, runner, full API run, dry-run, state cases, manual scoring, Python, or experimental command was executed. No code, runner, official question bank, runner-compatible TSV, triples, reasoning paths, or knowledge source was modified. No `.env`, API key, base_url, token, secret, or sensitive variable was read or output.

## 3. Final command draft

The command below is a draft only. It must keep the `TO_CONFIRM_ONLY:` prefix. No bare command is provided.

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
  --output results_v3/question_evidence_constrained_results_v3_1_full_api_after_dryrun_pass.md
```

## 4. Command properties

| property | state |
|---|---|
| `--dry-run` | removed |
| `--skip-dotenv` | retained |
| sample IDs | 30 frozen IDs |
| input TSV | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` |
| output path | `results_v3/question_evidence_constrained_results_v3_1_full_api_after_dryrun_pass.md` |
| retry policy | `--retry-on-invalid-ids --max-id-retry 1` |
| extra automatic rerun | not allowed |

## 5. Authorization boundary

This is waiting for user authorization for API execution. It is not API execution, not full completion, and not manual scoring.
