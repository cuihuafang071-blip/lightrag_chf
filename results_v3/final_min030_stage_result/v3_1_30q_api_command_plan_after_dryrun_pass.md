# v3.1 30q API command plan after dry-run pass

## 1. 本轮不执行 API

本文件只记录 30q API command plan。本轮不执行 API 命令，不运行 dry-run，不运行 runner，不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. Question TSV

API command plan 使用 runner-compatible question TSV：

```text
results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv
```

该 TSV 仍是 30q candidate draft，不是正式题库。

## 3. 30 sample IDs

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

这些 sample IDs 已在 dry-run after TSV fix 中结构层通过。

## 4. Suggested output files

| file_type | path | note |
|---|---|---|
| API raw output | `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_api_after_dryrun_pass.md` | API 执行前必须确认不存在。 |
| API check report | `results_v3/final_min030_stage_result/v3_1_30q_api_run_check_after_dryrun_pass.md` | API run 后必须先生成检查报告。 |

## 5. Planned API command template

以下只是计划模板，不得在本轮执行：

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv \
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
  --output results_v3/question_evidence_constrained_results_v3_1_30q_candidate_api_after_dryrun_pass.md
```

## 6. Required command properties

| property | required | status_in_plan |
|---|---|---|
| uses runner-compatible TSV | yes | included |
| uses 30 dry-run-passed sample IDs | yes | included |
| omits dry-run flag | yes | no `--dry-run` in template |
| includes `--skip-dotenv` | yes | included |
| uses min rerank score 0.30 | yes | included |
| uses retry-on-invalid-ids with max retry 1 | yes | included |
| uses v3.1 promptfix flags | yes | included |
| uses evidence traceability gate flag | yes | included |
| writes to 30q API-specific output path | yes | included |
| executes command this round | no | not executed |

## 7. API execution boundary

API execution requires user-local environment variables to be configured before the next round. This plan does not read `.env`, does not output sensitive variables, and does not execute API.

After API run, the next required step is API run check. Do not go directly to manual scoring. Manual scoring must be a separate later round after API run check passes.

## 8. Current conclusion

30q API command plan is prepared. This does not mean API has run, does not mean 30q API has passed, and does not authorize full.
