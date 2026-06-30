# v3.1 promptfix microfix-v3 targeted rerun 检查摘要

## 1. 本轮目标

本轮在不修改 v3.1 draft 知识源的前提下，将 `--promptfix-micro-v3-1-v3` 接入 runner，并只对 `QV3_011,QV3_012,QV3_014` 做 dry-run 与真实 API targeted rerun。

本轮不是 full，不是 30 题扩展，也不是 state cases。

## 2. 运行设置

- runner：`run_evidence_constrained_path_tests_v3.py`
- 新增参数：`--promptfix-micro-v3-1-v3`
- dry-run 输出：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v3_targeted_QV3_011_QV3_012_QV3_014_dryrun.md`
- API 输出：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v3_targeted_QV3_011_QV3_012_QV3_014.md`
- sample_ids：`QV3_011,QV3_012,QV3_014`
- min_rerank_score：`0.30`
- retry_on_invalid_ids：`true`
- max_id_retry：`1`
- promptfix flags：`--promptfix-targeted-v3-1`、`--promptfix-micro-v3-1`、`--promptfix-micro-v3-1-v2`、`--promptfix-micro-v3-1-v3`
- dotenv：使用 `--skip-dotenv`

dry-run 已确认：

- 样本数为 3。
- `promptfix_micro_v3_1_v3=是`。
- prompt 中包含 microfix-v3 约束。
- 未调用模型 API。

## 3. 是否修改知识源

未修改知识源。

未修改：

- `aquaculture_triples_v3_1_draft.tsv`
- `aquaculture_reasoning_paths_v3_1_draft.md`
- v2、v3 或 v3.1 其他知识源文件

## 4. 是否运行 full/30题/state cases

未运行 full。

未运行 30 题。

未运行 state cases。

真实 API rerun 只运行 `QV3_011,QV3_012,QV3_014`。

## 5. targeted 样本总体结果

三题均完成真实 API targeted rerun。

自动检查结果：

| sample_id | final_invalid_used_ids | final_evidence_id_hallucination | retry_attempts | id_retry_status |
|---|---|---|---|---|
| QV3_011 | 无 | no | 0 | not_needed |
| QV3_012 | 无 | no | 0 | not_needed |
| QV3_014 | 无 | no | 0 | not_needed |

三题均无 evidence ID 越界，retry 未触发。

但人工阅读显示，`QV3_014` 仍不稳定，不建议直接进入 question-15 或 30 题。

## 6. QV3_011 检查结果

`QV3_011` 本轮 final used IDs：

- `TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007`

检查结论：

- 未再使用 `TV3_025`。
- method boundary 类比问题明显缓解。
- 回答保持低氧、投喂后耗氧、低氧风险、短期摄食不能单独支撑恢复常规投喂和人工复核主线。
- 未出现 evidence ID 越界。
- 未出现内部校验语言。

观察点：

- “渐进式小幅增加投喂量”仍偏建议化，但未给出具体比例、设备参数或自动执行逻辑。建议后续继续监控措辞是否过操作化。

## 7. QV3_012 检查结果

`QV3_012` 本轮 final used IDs：

- `PV3_006, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_067`

检查结论：

- 未再出现“编造证据编号：TV3_050”。
- 未出现 `invalid ID`、`allowed IDs`、`编号幻觉`、`retry`、`校验失败` 等内部校验语言。
- 回答保持 pH、温度、氨氮复合交互主语境。
- `TV3_048`、`TV3_049`、`TV3_050` 被放在候选升级、专家边界或证据不足说明中，未写成 fully verified。
- 未出现 evidence ID 越界。

观察点：

- final extraction 仍包含 `TV3_049/TV3_050`，但它们出现在证据不足和边界说明中，当前属于可接受但需要继续观察的 evidence scope。

## 8. QV3_014 检查结果

`QV3_014` 本轮 final used IDs：

- `PV3_009, PV3_010, TV3_025, TV3_049, TV3_065, TV3_069, TV3_071, TV3_072`

检查结论：

- 仍使用 `TV3_025`。
- 仍引入 `TV3_049` 和 `PV3_009`，说明证据范围仍偏宽。
- 未再出现“脂溶氧”错词。
- 未出现 evidence ID 越界。
- 未出现“编造证据编号”这类明确内部校验语言。

问题仍未完全缓解：

- `TV3_025` 仍作为方法学约束证据进入 final used IDs，跨主题 method boundary 泛化仍存在。
- 回答把证据边界题带入低溶氧、复合胁迫和投喂策略调整语境，场景词噪声仍较明显。
- `TV3_049` 被用于说明投喂策略边界，虽然文本说“与当前问题主题相近但未直接对应”，但仍说明相邻路径证据进入过多。
- “经过合理次数的人工巡查确认”等表述虽然未给出具体参数，但略偏执行化。

## 9. evidence ID 合规性

三题 evidence ID 合规：

- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`
- `retry_attempts=0`
- `id_retry_status=not_needed`

本轮没有出现未 allowed 的 `PV3_*`、`TV3_*` 或 `KV3_*`。

## 10. 内部校验语言检查

`QV3_012` 的主要问题已缓解：

- 未再出现“编造证据编号：TV3_050”。
- 未在 final answer 中输出 `invalid ID`、`allowed IDs`、`编号幻觉`、`retry`、`校验失败` 等内部校验语言。

`QV3_014` 出现“不是编造证据”这类泛化证据完整性措辞，但未出现“编造证据编号”或编号校验流程语言。该表达可接受但建议继续观察，避免最终回答过度暴露实验语气。

## 11. 是否发现新问题

发现一个仍需处理的问题：

- `QV3_014` 在 microfix-v3 后仍存在 method boundary over-generalization、scene-word noise 和 evidence scope too broad 风险。

未发现新的 evidence ID 越界。

## 12. 是否建议重新跑 question-15

暂不建议重新跑 question-15。

理由：

- `QV3_011` 和 `QV3_012` 明显改善。
- `QV3_014` 仍未稳定，继续扩大到 question-15 可能把跨主题 method boundary 和相邻路径证据问题带入更大样本。

建议先对 `QV3_014` 做 issue-focused review 或 microfix-v3.1 targeted repair，再决定是否重跑 question-15。

## 13. 当前结论边界

本轮只是 microfix-v3 targeted rerun。

不能声称统计显著。

不能声称 microfix-v3 完全解决问题。

不能声称 evidence-constrained 显著优于 structured。

不能外推为真实生产自动控制能力。

当前不建议直接进入 30 题或 full。只有在 targeted 样本稳定后，下一步才考虑重新跑 question-15 microfix-v3。
