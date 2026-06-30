# v3.1 30q targeted API rerun command plan after dry-run pass

## 1. 本轮说明

本文件只写 targeted API rerun command plan，不执行命令。本轮不运行 API、不运行 dry-run、不运行 runner、不进入 full，不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. 使用的 question TSV

```text
results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv
```

## 3. Targeted sample IDs

```text
QV3_013,P30_NEW_04,P30_NEW_05
```

本轮 command plan 不加入 observation samples。

Excluded observation samples:

```text
P30_NEW_03,QV3_030,QV3_014,QV3_011,QV3_021,QV3_008,QV3_027,QV3_025
```

## 4. 建议输出文件

Targeted API rerun raw output:

```text
results_v3/question_evidence_constrained_results_v3_1_30q_targeted_api_rerun_after_round1_patch.md
```

Targeted API rerun check report:

```text
results_v3/final_min030_stage_result/v3_1_30q_targeted_api_rerun_check_after_round1_patch.md
```

## 5. 命令计划

注意：以下命令只作为下一轮 targeted API rerun 的计划模板写入本文档，本轮不得执行。下一轮执行前必须由用户确认本地 shell 中必要 API 环境变量已配置；Codex 仍不得读取或输出 `.env` 与敏感变量。

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv \
  --sample-ids QV3_013,P30_NEW_04,P30_NEW_05 \
  --min-rerank-score 0.30 \
  --retry-on-invalid-ids \
  --max-id-retry 1 \
  --promptfix-targeted-v3-1 \
  --promptfix-micro-v3-1 \
  --promptfix-micro-v3-1-v2 \
  --promptfix-micro-v3-1-v3 \
  --evidence-traceability-gate-v3-1 \
  --skip-dotenv \
  --output results_v3/question_evidence_constrained_results_v3_1_30q_targeted_api_rerun_after_round1_patch.md
```

## 6. 执行边界

- 该命令必须使用 patched TSV。
- 该命令只允许覆盖 targeted sample IDs: `QV3_013,P30_NEW_04,P30_NEW_05`。
- 该命令必须保留 `--skip-dotenv`。
- 该命令不得在本轮执行。
- 下一轮只有在用户明确授权时，才可执行 targeted API rerun。
- Targeted API rerun 完成后必须先生成 API rerun check report。
- API rerun check 通过后，才可准备 targeted manual rescore。
- 不能直接进入 phase summary。
- 不能进入 full。
- 不能声称 round1 低分问题已修复或升分。

## 7. 当前结论

Targeted API rerun command plan 已形成，但未执行。
