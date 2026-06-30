# v3.1 30q dry-run command plan

## 1. 本轮不执行命令

本文件只记录 30q dry-run 命令计划。本轮不执行命令，不运行 runner，不运行 dry-run，不运行 API，不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. Question TSV

计划使用的 question TSV：

```text
results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft.tsv
```

该 TSV 是 30q candidate draft，不是正式题库。

## 3. 30 sample IDs

从 TSV 第一列读取的 30 个 sample IDs：

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

确认边界：

- 不包含 hold 原题 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`；
- 不包含 `P30_NEW_02`；
- 包含替换题 `P30_NEW_02R`；
- 包含改写后的 `P30_NEW_04`。

## 4. Suggested output files

| file_type | path | note |
|---|---|---|
| dry-run raw output | `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_dryrun.md` | 下一轮执行前必须确认不存在。 |
| dry-run check report | `results_v3/final_min030_stage_result/v3_1_30q_dryrun_check.md` | dry-run 之后另行生成检查报告。 |

## 5. Planned dry-run command template

以下只是计划模板，不得在本轮执行：

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft.tsv \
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
  --output results_v3/question_evidence_constrained_results_v3_1_30q_candidate_dryrun.md
```

## 6. Required command properties

| property | required | status_in_plan |
|---|---|---|
| uses 30q candidate draft TSV | yes | included |
| lists 30 sample IDs from TSV | yes | included |
| includes `--dry-run` | yes | included |
| includes `--skip-dotenv` | yes | included |
| uses min rerank score 0.30 | yes | included |
| uses retry-on-invalid-ids with max retry 1 | yes | included |
| uses v3.1 promptfix flags | yes | included |
| uses evidence traceability gate | yes | included |
| writes to 30q-specific output path | yes | included |
| contains API command | no | not included |

## 7. Next-stage boundary

下一轮如果执行，只能执行 dry-run，不能 API。API command 必须在 dry-run 通过并完成 dry-run check 后再另起阶段准备。本文件不表示 dry-run 已运行，也不表示 30 题 sanity 已通过。
