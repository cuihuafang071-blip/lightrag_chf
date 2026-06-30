# v3.1 sanity25 dry-run preflight checklist

## 1. 输入文件检查

运行前必须确认：

- candidate TSV 存在：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- sample IDs 文件存在：`results_v3/final_min030_stage_result/v3_1_sanity25_candidate_sample_ids.txt`
- candidate TSV 总行数应为 header + 25 题。
- sample IDs 应与 candidate TSV 中的 25 个 `question_id` 一致。
- hold 题必须被排除：`QV3_017`, `QV3_018`, `QV3_020`, `QV3_028`, `QV3_029`。
- revise 三题必须为降级版本：`QV3_016`, `QV3_024`, `QV3_027`。
- 新增 10 题的 evidence ID 字段为空是有意保留，不得在运行前临时补写或编造。

## 2. sample IDs 检查

预期 sample IDs 只能是：

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030
```

不得包含：

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

不得把 sample IDs 改成连续编号，不得把 `QV3_030` 重编号为 `QV3_025`。

## 3. runner 参数检查

运行前必须确认 runner 参数仍包含：

- `--questions`
- `--dry-run`
- `--skip-dotenv`
- `--evidence-traceability-gate-v3-1`
- `--promptfix-targeted-v3-1`
- `--promptfix-micro-v3-1`
- `--promptfix-micro-v3-1-v2`
- `--promptfix-micro-v3-1-v3`
- `--retry-on-invalid-ids`
- `--max-id-retry`
- `--min-rerank-score`
- `--output`

若本地 shell 中 `python` 不可用，应先人工确认解释器路径；不要在未经确认时改写命令并执行。

## 4. output 文件检查

下一轮如果真正执行 dry-run，运行前必须检查：

```bash
test ! -e results_v3/question_evidence_constrained_results_v3_1_traceability_gate_sanity25_candidate_dryrun.md
```

如果该文件已存在，必须停止，不得覆盖、删除或重命名旧结果文件。

## 5. dry-run 后检查重点

如果后续执行 dry-run，必须重点检查：

1. `read_questions()` 是否能解析 candidate TSV。
2. 新增 10 题是否全部被读取。
3. 空 evidence ID 字段是否导致报错。
4. retrieval/rerank 是否正常生成 final paths。
5. allowed IDs 是否非空。
6. `QV3_014` 是否继续稳定。
7. gate 是否只在 evidence_traceability / 证据边界 / 方法解释类题触发。
8. hold 题是否未被运行。
9. 是否出现 evidence ID 越界。
10. 是否出现大面积 allowed IDs 为空。
11. 是否出现 topic leakage。
12. 是否出现偏操作化措辞风险。
13. `QV3_016`, `QV3_024`, `QV3_027` 是否保留降级改写后的题干。
14. 新增 10 题是否因为空 evidence ID 字段导致 allowed IDs 或报告字段异常。

## 6. 运行前必须停止的情况

出现以下任一情况，必须停止：

- candidate TSV 不存在或字段数不一致。
- sample IDs 文件不存在或包含 hold 题。
- sample IDs 被错误改成连续编号。
- dry-run 命令缺少 `--questions`。
- dry-run 命令缺少 `--dry-run`。
- dry-run 命令缺少 `--skip-dotenv`。
- dry-run 命令缺少 `--evidence-traceability-gate-v3-1`。
- output 文件已存在。
- 有人要求同时运行 API、30 题 sanity、full 或 state cases。
- 有人要求临时补写 evidence IDs。
- 需要读取或输出 `.env`、API key、base_url、token、secret 等敏感变量。

## 7. 当前不能做的事情

当前不能运行 dry-run，不能运行 API，不能运行 sanity25，不能运行 30 题 sanity，不能运行 full，不能修改 runner，不能修改正式题库，不能修改 candidate TSV，不能补写 evidence IDs，不能声称 candidate TSV 是正式题库。

## 8. 下一步建议

明确判断：`可以人工确认后执行 sanity25 dry-run`

该判断仅表示 dry-run 命令草案与执行前检查清单已准备好。执行前仍需人工确认命令、解释器路径、output 不存在，以及 candidate TSV 仍未被修改。
