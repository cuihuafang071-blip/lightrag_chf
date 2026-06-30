# v3.1 30q rerun dry-run readiness after TSV fix

## 1. 当前状态

上一轮 dry-run failure 的阻断点是 TSV 字段兼容问题：原 candidate draft TSV 使用 `sample_id` 字段，而 runner 读取 `question_id` 字段。本轮已新建 runner-compatible TSV，并完成静态检查。

新 TSV：

`results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv`

静态检查结果：

- 31 行，含 1 行 header 和 30 个题目；
- 第一列为 `question_id`；
- 30 个 `question_id` 唯一；
- 新增 5 题保留；
- `P30_NEW_02R` 保留；
- `P30_NEW_02` 未出现；
- hold 原题未出现；
- safety_instruction 30/30 非空；
- evidence_readiness 不含 weak；
- 未修改 runner、原 TSV、正式题库、triples 或 reasoning paths；
- 未运行 runner、dry-run 或 API。

## 2. 是否可以重新进入 dry-run execution

明确判断：

`可以重新进入 30q dry-run execution`

该判断只授权下一轮重新尝试 dry-run execution，不授权本轮执行 dry-run，不授权 API，不授权 full。

## 3. 如果可以，下一轮仍然不能做的事情

- 下一轮只能执行 dry-run；
- 不能运行 API；
- 不能运行不带 `--dry-run` 的命令；
- 不能进入 full；
- 不能修改 runner；
- 不能修改正式题库；
- 不能修改 triples 或 reasoning paths；
- 不能读取或输出 `.env`；
- 不能输出 API key、base_url、token 或 secret；
- 不能生成 API command；
- 不能声称 30 题 API 已通过。

## 4. 下一轮 dry-run 应使用的 question TSV

下一轮 dry-run 的 `--questions` 必须改为：

```text
results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv
```

下一轮仍应使用同一组 30 个 sample IDs：

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

## 5. 当前边界

本轮只说明 30q TSV 字段兼容问题已修复，可以重新尝试 dry-run。不能声称 dry-run 已通过，不能声称 API 可以运行，不能声称 evidence-constrained path 已稳定，不能写入论文最终结论。
