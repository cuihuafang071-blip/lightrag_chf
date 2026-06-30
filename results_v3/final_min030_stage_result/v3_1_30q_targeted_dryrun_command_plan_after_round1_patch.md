# v3.1 30q targeted dry-run command plan after round1 patch

## 1. 本轮说明

本文件只写 targeted dry-run command plan，不执行命令。本轮不运行 dry-run、不运行 API、不运行 runner、不进入 full，不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. 使用的 question TSV

```text
results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv
```

## 3. Targeted sample IDs

```text
QV3_013,P30_NEW_04,P30_NEW_05
```

## 4. 建议输出文件

Targeted dry-run raw output:

```text
results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_round1_patch.md
```

Targeted dry-run check report:

```text
results_v3/final_min030_stage_result/v3_1_30q_targeted_dryrun_check_after_round1_patch.md
```

## 5. 命令计划

注意：以下命令只作为下一轮 targeted dry-run 的计划模板写入本文档，本轮不得执行。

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
  --dry-run \
  --output results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_round1_patch.md
```

## 6. 执行边界

- 该命令必须包含 `--dry-run`。
- 该命令必须包含 `--skip-dotenv`。
- 该命令必须使用 patched TSV。
- 该命令只允许覆盖 targeted sample IDs: `QV3_013,P30_NEW_04,P30_NEW_05`。
- 该命令不得在本轮执行。
- 下一轮只有在用户明确授权时，才可准备并执行 targeted dry-run。
- Targeted dry-run check 通过后，才可考虑进入 targeted API rerun preparation。
- 不能跳过 targeted dry-run check 直接进入 API。
- 不能进入 full。
- 不能声称 round1 低分问题已修复。

## 7. 当前结论

Targeted dry-run command plan 已形成，但未执行。
