# v3.1 30q TSV runner compatibility fix summary

## 1. 问题来源

上一轮 dry-run 在 sample ID 过滤阶段失败，报错显示新增 5 题 `P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05` 未被 runner 识别。

原因是：

- 原 30q candidate TSV 使用第一列字段 `sample_id`；
- runner 的 `read_questions()` 读取逻辑使用 `question_id = clean_row.get("question_id") or f"QV3_{offset:03d}"`；
- 因原 TSV 没有 `question_id` 字段，新增 5 题被 runner fallback 成默认 QV3 编号；
- 这属于 TSV 字段兼容问题，不代表检索、证据路径或新增题内容本身失败。

## 2. 修正策略

本轮不修改 runner，不覆盖原 TSV，而是新建 runner-compatible TSV：

`results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv`

修正策略是将原第一列字段名从 `sample_id` 改为 `question_id`，并保持该列 30 个 ID 值不变。

## 3. 修改了什么

- 新建 runner-compatible TSV；
- 第一列表头从 `sample_id` 改为 `question_id`；
- 其余 11 个字段保持原顺序和原内容；
- 30 行题目正文与原 TSV 完全一致；
- 新增 5 题 ID 保持为 `P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05`。

## 4. 没有修改什么

- 未修改原 TSV：`aquaculture_questions_v3_30q_candidate_draft.tsv`；
- 未修改 runner；
- 未修改正式题库 `aquaculture_questions_v3.tsv`；
- 未修改 sanity25 candidate TSV；
- 未修改 triples；
- 未修改 reasoning paths；
- 未补写 evidence IDs；
- 未编造 evidence IDs；
- 未运行 runner、dry-run、API 或 full。

## 5. 新 TSV 字段

```text
question_id	question	question_type	primary_question_type	topic_hints	expected_focus	safety_instruction	evidence_readiness	source_status	review_status	risk_level	notes
```

## 6. 30 个 question_id 列表

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

## 7. 风险边界

- 新 TSV 仍是 candidate draft，不是正式题库；
- `P30_NEW_02R` 仍是替换题，不代表原 `P30_NEW_02` 或亚硝酸盐题已转正；
- `P30_NEW_04` 仍需下一轮 dry-run 检查 safety boundary；
- 本轮只修复 runner 识别 ID 的字段兼容问题；
- 不能声称 dry-run 已通过；
- 不能声称可以进入 API；
- 不能声称 evidence-constrained path 已稳定。

## 8. 当前结论

30q TSV 字段兼容问题已通过新建 runner-compatible TSV 修复。原 dry-run failure 属于字段兼容问题，不代表检索/证据路径失败。下一轮可以重新尝试 dry-run execution，但仍只能执行 dry-run，不能 API。
