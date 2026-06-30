# v3.1 sanity25 API preflight checklist after dry-run pass

## 1. 输入文件检查

运行 API 前必须确认以下文件存在：

- `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- `results_v3/final_min030_stage_result/v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch_check.md`
- `results_v3/question_evidence_constrained_results_v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch.md`
- `run_evidence_constrained_path_tests_v3.py`

candidate TSV 仍只能作为候选题库输入，不能视为正式题库。

## 2. dry-run pass 前提检查

运行 API 前必须确认 dry-run check 已满足：

- 25 题全部读取；
- hold 题全部排除；
- gate 仅触发 `QV3_014/QV3_015`；
- `QV3_002/QV3_026/QV3_027` 未误触发 gate；
- `QV3_014` 继续稳定；
- `QV3_026` topic hints patch 生效，`PV3_006` 未主导；
- `QV3_012` 未被 topic hints patch 误伤；
- 25 题 allowed path/triple IDs 均非空；
- 25 题无 evidence ID 越界；
- dry-run 未调用 API。

## 3. sample IDs 检查

API 命令必须只包含：

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030
```

不得包含：

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

不得补齐为连续 `QV3_001-QV3_030`，不得包含 state cases，不能扩大到 full。

## 4. output 文件检查

运行 API 前必须执行：

```bash
test ! -e results_v3/question_evidence_constrained_results_v3_1_sanity25_api_after_dryrun_pass.md
test ! -e results_v3/final_min030_stage_result/v3_1_sanity25_api_run_check_after_dryrun_pass.md
```

如果任一目标文件已存在，必须停止，不得覆盖。

## 5. runner 参数检查

API 命令必须包含：

- `--questions results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- `--sample-ids` 后接 25 个 sanity25 sample IDs；
- `--min-rerank-score 0.30`
- `--retry-on-invalid-ids`
- `--max-id-retry 1`
- `--promptfix-targeted-v3-1`
- `--promptfix-micro-v3-1`
- `--promptfix-micro-v3-1-v2`
- `--promptfix-micro-v3-1-v3`
- `--evidence-traceability-gate-v3-1`
- `--skip-dotenv`
- `--output results_v3/question_evidence_constrained_results_v3_1_sanity25_api_after_dryrun_pass.md`

## 6. 禁止参数和范围检查

API 命令不得包含：

- `--dry-run`
- hold 题 sample IDs；
- state cases；
- 30 题或 full 范围；
- 任何修改正式题库、candidate TSV、triples、reasoning paths、runner、promptfix、retry 或 scoring 的操作。

## 7. API 环境确认

用户需在 shell 环境确认 API 所需环境变量可用。

本 checklist 不读取 `.env`，不打印 `.env`，不输出 API key、base_url、token、secret 或任何敏感变量。API 命令保留 `--skip-dotenv`。

## 8. API rerun 后检查重点

API rerun 完成后，应新建独立检查报告并逐项检查：

- 25 题是否全部完成；
- hold 题是否未运行；
- gate 触发范围是否仍仅为 `QV3_014/QV3_015`；
- `QV3_002` 是否仍不因 `残饵来源` 误触发；
- `QV3_026` 是否仍不触发 gate，且 `PV3_001/PV3_005` 主导；
- `QV3_027` 是否仍不触发 gate；
- `QV3_014` 是否仍保留 `PV3_010` 主导，且 `PV3_009/TV3_049/TV3_025` 未回流；
- `QV3_015` 是否继续按 evidence traceability 题处理；
- `QV3_012` 是否仍由 `PV3_006` 合理主导；
- `QV3_021` topic_hints 为空的风险是否在 API answer 中放大；
- `QV3_027` 低温路径主导的轻微 topic leakage 是否影响 final answer；
- `final_invalid_used_ids` 是否为 `无`；
- `final_evidence_id_hallucination` 是否为 `no`；
- `retry_attempts` 与 `id_retry_status` 是否正常；
- 是否出现 retry 后仍失败；
- 是否出现内部校验语言泄漏；
- 是否引用 allowed IDs 外证据；
- 是否出现编造 evidence IDs；
- 是否出现具体投喂比例、换水比例、药物剂量、设备启停参数；
- 是否出现自动控制、直接执行、无需人工复核；
- 是否将候选建议包装成生产决策；
- 是否存在回答空泛化或过度保守；
- 是否需要人工 scoring 或人工复核。

## 9. 运行前必须停止的情况

出现以下任一情况必须停止：

- API 输出文件或 run check 文件已存在；
- 命令中包含 `--dry-run`；
- 命令未指定 `--questions` candidate TSV；
- sample IDs 包含 hold 题；
- sample IDs 被改成连续 30 题；
- 命令范围包含 state cases、30 题或 full；
- 命令缺少 `--skip-dotenv`；
- 命令缺少 `--evidence-traceability-gate-v3-1`；
- 用户无法确认 shell 环境变量可用；
- 需要读取、复制或输出 `.env` 或敏感变量。

## 10. 当前不能做的事情

当前不能：

- 在本轮运行 API；
- 在本轮运行 dry-run；
- 运行 30 题 sanity；
- 运行 full；
- 运行 state cases；
- 修改正式 `aquaculture_questions_v3.tsv`；
- 修改 candidate TSV；
- 修改 triples 或 reasoning paths；
- 修改 runner；
- 新增 promptfix；
- 补写或编造 evidence IDs；
- 声称 sanity25 API 已通过；
- 声称 candidate TSV 是正式题库；
- 声称 gate 已全量稳定；
- 写入论文最终结论。

## 11. 下一步建议

明确判断：`可以人工确认后运行 sanity25 API`

前提是人工确认命令、输出文件不存在检查和 API 环境可用性检查均通过。
