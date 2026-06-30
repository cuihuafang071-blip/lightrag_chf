# v3.1 full API command draft after dry-run pass

## 1. Current phase

Current phase name: `v3.1 full API command preparation after dry-run pass`.

This file is command preparation only. No API, runner, full API run, dry-run, state cases, manual scoring, Python command, or experimental command was executed in this step.

## 2. Dry-run basis

| item | state |
|---|---|
| dry-run structural check | passed |
| dry-run readiness decision | `Can proceed to full API command preparation, not API execution.` |
| frozen sample count | 30 |
| input TSV | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` |
| triples | `aquaculture_triples_v3.tsv` |
| reasoning paths | `aquaculture_reasoning_paths_v3.md` |

## 3. API output path suggestion

```text
results_v3/question_evidence_constrained_results_v3_1_full_api_after_dryrun_pass.md
```

This is a future output path suggestion only. No API output was generated in this step.

## 4. Full API command draft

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
  --output results_v3/question_evidence_constrained_results_v3_1_full_api_after_dryrun_pass.md
```

## 5. API environment boundary

The API command draft removes `--dry-run`.

The draft retains `--skip-dotenv`; therefore API key, provider/model configuration, and base URL must already be injected by the external runtime environment before execution. This injection method is not confirmed in this preparation step. No environment variable values are read or output here.

If the user instead wants `.env` loading, that must be a separate authorization decision and still must not expose secret values.

## 6. Boundary

This is only a command draft. API execution is not authorized, not run, and not passed. Full is not complete.
