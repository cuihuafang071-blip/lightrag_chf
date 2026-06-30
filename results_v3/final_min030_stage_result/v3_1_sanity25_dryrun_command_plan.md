# v3.1 sanity25 dry-run command plan

## 1. 本轮目标

本轮只准备 `sanity25 candidate TSV` 的 dry-run 命令草案，供人工确认后在下一阶段使用。

本轮不运行 runner，不执行 dry-run，不调用 API，不运行 sanity25，不运行 30 题 sanity，不运行 full，不写入正式题库。

## 2. 输入文件

- `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- `results_v3/final_min030_stage_result/v3_1_sanity25_candidate_sample_ids.txt`
- `results_v3/final_min030_stage_result/v3_1_sanity25_runner_empty_evidence_compatibility_check.md`
- `results_v3/final_min030_stage_result/v3_1_sanity25_runner_minimal_patch_plan.md`
- `results_v3/final_min030_stage_result/v3_1_traceability_gate_question15_rerun_summary.md`

## 3. 是否运行实验

未运行任何实验。未运行 dry-run，未运行 API rerun，未运行 sanity25，未运行 30 题 sanity，未运行 full，未运行 state cases。

## 4. sample IDs

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030
```

不包含 hold 题：`QV3_017`, `QV3_018`, `QV3_020`, `QV3_028`, `QV3_029`。

## 5. dry-run command

```bash
python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv \
  --sample-ids QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030 \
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
  --output results_v3/question_evidence_constrained_results_v3_1_traceability_gate_sanity25_candidate_dryrun.md
```

## 6. 参数说明

| parameter | value | reason |
| --------- | ----- | ------ |
| runner | `run_evidence_constrained_path_tests_v3.py` | 沿用 v3.1 evidence-constrained runner。 |
| `--questions` | `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv` | 指定独立 candidate TSV，不读取正式题库作为本轮 25 题输入。 |
| `--sample-ids` | 25 个 sanity25 candidate IDs | 只运行已有 15 题和 10 个 sanity-ready candidate 题；不包含 hold 题，不补齐连续编号。 |
| `--min-rerank-score` | `0.30` | 沿用 question-15 traceability gate rerun 的核心参数组合。 |
| `--retry-on-invalid-ids` | enabled | 沿用 question-15 gate rerun，用于后续 dry-run 结构检查中的 retry 配置一致性。 |
| `--max-id-retry` | `1` | 沿用 question-15 gate rerun。 |
| promptfix flags | `--promptfix-targeted-v3-1`, `--promptfix-micro-v3-1`, `--promptfix-micro-v3-1-v2`, `--promptfix-micro-v3-1-v3` | 沿用 question-15 gate rerun 的 promptfix 组合；本轮不新增 promptfix。 |
| `--evidence-traceability-gate-v3-1` | enabled | 检查 traceability gate 在 sanity25 candidate 范围内的 dry-run 触发与检索影响。 |
| `--skip-dotenv` | enabled | 不读取 `.env`，符合本轮和后续 dry-run 前置约束。 |
| `--dry-run` | enabled | 只构造检索、allowed IDs、prompt 和报告，不调用模型 API。 |
| `--output` | `results_v3/question_evidence_constrained_results_v3_1_traceability_gate_sanity25_candidate_dryrun.md` | 建议 dry-run 输出路径；真正执行前必须确认不存在，避免覆盖。 |

## 7. output 文件

建议输出文件：

```text
results_v3/question_evidence_constrained_results_v3_1_traceability_gate_sanity25_candidate_dryrun.md
```

本轮按要求没有检查该 output 是否存在，也没有运行命令。下一轮若人工确认执行 dry-run，运行前必须先执行：

```bash
test ! -e results_v3/question_evidence_constrained_results_v3_1_traceability_gate_sanity25_candidate_dryrun.md
```

若文件已存在，必须停止，不得覆盖。

## 8. 当前结论边界

本文件只说明 sanity25 dry-run 命令草案已经准备好。它不表示已经运行 sanity25，不表示可以直接运行 API，不表示可以运行 30 题 sanity，不表示 candidate TSV 是正式题库，也不表示 evidence-constrained path 或 traceability gate 已稳定。
