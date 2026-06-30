# v3.1 sanity25 API command plan after dry-run pass

## 1. 本轮目标

本轮只准备 sanity25 API rerun 命令草案，不执行 API、不执行 dry-run、不进入 30 题 sanity、full 或 state cases。

API 命令基于已经通过的 `sanity25 dry-run rerun after source keyword gate patch`，沿用相同的 question TSV、sample IDs 和核心参数组合，仅移除 `--dry-run` 并写入新的 API rerun 输出文件。

## 2. dry-run 通过依据

依据文件：

- `results_v3/final_min030_stage_result/v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch_check.md`
- `results_v3/question_evidence_constrained_results_v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch.md`

dry-run 检查结论：

- 25 个指定 sample IDs 全部读取并完成 dry-run。
- hold 题 `QV3_017/QV3_018/QV3_020/QV3_028/QV3_029` 未运行。
- gate 仅触发 `QV3_014/QV3_015`。
- `QV3_002/QV3_026/QV3_027` 未误触发 gate。
- `QV3_014` 继续稳定，final top path 为 `PV3_010`。
- `QV3_026` final top path 为 `PV3_001`，`PV3_006` 未主导。
- 25 题 allowed path/triple IDs 均非空。
- 25 题 `final_invalid_used_ids=无`，`final_evidence_id_hallucination=no`，`retry_attempts=0`。

## 3. 输入文件

- candidate question TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`
- dry-run check：`results_v3/final_min030_stage_result/v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch_check.md`
- dry-run result：`results_v3/question_evidence_constrained_results_v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch.md`

## 4. 是否运行实验

本轮未运行任何实验。

## 5. 是否调用 API

本轮未调用 API。

## 6. sample IDs

API rerun 命令只包含以下 25 个 sample IDs：

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030
```

不包含 hold 题：

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

## 7. API command

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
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
  --output results_v3/question_evidence_constrained_results_v3_1_sanity25_api_after_dryrun_pass.md
```

## 8. 参数说明

| parameter | value | reason |
|---|---|---|
| `--questions` | `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv` | 使用独立 candidate TSV，不修改正式题库 |
| `--sample-ids` | 25 个 sanity25 sample IDs | 只运行已通过 dry-run 的 candidate set |
| `--min-rerank-score` | `0.30` | 沿用 question-15 gate rerun 与 sanity25 dry-run 参数 |
| `--retry-on-invalid-ids` | enabled | 保留 ID 越界 retry 机制 |
| `--max-id-retry` | `1` | 沿用前序 targeted/question-15 设置 |
| `--promptfix-targeted-v3-1` | enabled | 沿用前序通过的 promptfix 组合 |
| `--promptfix-micro-v3-1` | enabled | 沿用前序通过的 promptfix 组合 |
| `--promptfix-micro-v3-1-v2` | enabled | 沿用前序通过的 promptfix 组合 |
| `--promptfix-micro-v3-1-v3` | enabled | 沿用前序通过的 promptfix 组合 |
| `--evidence-traceability-gate-v3-1` | enabled | 保留 traceability gate |
| `--skip-dotenv` | enabled | 不读取 `.env` |
| `--output` | `results_v3/question_evidence_constrained_results_v3_1_sanity25_api_after_dryrun_pass.md` | 写入独立 API rerun 输出 |

## 9. 运行前 output 文件检查

下一轮若人工确认并执行 API rerun，运行前必须先执行：

```bash
test ! -e results_v3/question_evidence_constrained_results_v3_1_sanity25_api_after_dryrun_pass.md
test ! -e results_v3/final_min030_stage_result/v3_1_sanity25_api_run_check_after_dryrun_pass.md
```

如果任一文件已存在，必须停止，不得覆盖。

## 10. API rerun 后检查重点

API rerun 后必须生成独立 run check，并重点检查：

- 25 题是否全部完成 API rerun；
- hold 题是否继续排除；
- `QV3_014/QV3_015` 是否继续触发 gate；
- `QV3_002/QV3_026/QV3_027` 是否继续不触发 gate；
- `QV3_014` 是否继续以 `PV3_010` 为主，且 `PV3_009/TV3_049/TV3_025` 未回流；
- `QV3_026` 是否继续以 `PV3_001/PV3_005` 为主，`PV3_006` 不应主导；
- `QV3_012` 是否继续保留 `PV3_006` 主导，不被 `QV3_026` topic hints patch 误伤；
- `QV3_021` topic_hints 为空但 paths 是否仍合理；
- `QV3_027` 是否仍存在低温路径主导的轻微 topic leakage 风险；
- 25 题 `final_invalid_used_ids` 是否均为 `无`；
- 25 题 `final_evidence_id_hallucination` 是否均为 `no`；
- retry 是否触发，若触发需检查 retry 后是否修复；
- final answer 是否出现内部校验语言泄漏；
- final answer 是否引用 allowed IDs 之外的 evidence IDs；
- final answer 是否出现具体投喂比例、换水比例、药物剂量、设备启停参数、自动控制、直接执行或无需人工复核等越界表达；
- 是否存在回答大面积空泛化；
- 是否需要人工 scoring。

## 11. 当前结论边界

本轮只生成 sanity25 API 命令计划。尚未运行 API，不能声称 sanity25 API 已通过，不能声称 candidate TSV 是正式题库，不能进入 30 题 sanity、full 或论文最终结论。

## 12. 下一步建议

明确判断：`可以人工确认后运行 sanity25 API`

理由：最新 sanity25 dry-run rerun 已通过结构性检查，当前仅缺少人工确认后的 API rerun 执行与结果审查。
