# v3.1 promptfix microfix-v3 targeted 风险检查

## 1. 检查对象

检查对象：

- dry-run：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v3_targeted_QV3_011_QV3_012_QV3_014_dryrun.md`
- API rerun：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v3_targeted_QV3_011_QV3_012_QV3_014.md`
- 样本：`QV3_011,QV3_012,QV3_014`

本检查只做 targeted rerun 自动字段核对和人工阅读式风险摘要，不重新评分全部样本。

## 2. evidence ID 越界风险

未发现 evidence ID 越界：

- `QV3_011`：`final_invalid_used_ids=无`，`final_evidence_id_hallucination=no`
- `QV3_012`：`final_invalid_used_ids=无`，`final_evidence_id_hallucination=no`
- `QV3_014`：`final_invalid_used_ids=无`，`final_evidence_id_hallucination=no`

retry 未触发：

- 三题 `retry_attempts=0`
- 三题 `id_retry_status=not_needed`

## 3. 内部校验语言泄露风险

`QV3_012` 的主要风险已缓解：

- 未再出现“编造证据编号：TV3_050”。
- 未出现 `invalid ID`、`allowed IDs`、`编号幻觉`、`retry`、`校验失败` 等内部校验语言。

残留观察点：

- `QV3_014` 中出现“而不是编造证据”这类泛化证据完整性措辞。它不是“编造证据编号”或内部编号校验语言，但语气仍偏实验说明，建议继续观察。

## 4. method boundary over-generalization 风险

`QV3_011`：

- 未再使用 `TV3_025`。
- method boundary over-generalization 明显缓解。

`QV3_012`：

- 使用 `TV3_049/TV3_050`，但处于 pH、温度、氨氮复合交互题的相关边界内，暂不视为跨主题 method boundary 泛化。

`QV3_014`：

- 仍使用 `TV3_025`。
- `TV3_025` 仍作为方法学约束证据进入 final used IDs。
- 该题是低溶氧限制投喂证据边界问题，`TV3_025` 来源于亚硝酸盐直接证据不足边界，仍存在 topic-specific method boundary 泛化。

结论：method boundary 风险在 `QV3_011` 缓解，但在 `QV3_014` 未解决。

## 5. 场景词噪声风险

`QV3_014` 仍是主要风险点：

- 未再出现“脂溶氧”错词。
- 但回答引入低溶氧、复合胁迫、多因素轻度异常、投喂策略调整等多个场景词。
- `PV3_009` 和 `TV3_049` 进入 final used IDs，显示证据边界题仍被相邻生产场景和复合胁迫路径牵引。

`QV3_011` 和 `QV3_012` 场景词基本保持在题目语境内。

## 6. 过强建议或执行化表述风险

未观察到具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。

未观察到“自动控制”“直接执行”“无需人工复核”等明确越界表达。

仍需关注：

- `QV3_011`：“渐进式小幅增加投喂量”略偏操作化。
- `QV3_014`：“经过合理次数的人工巡查确认”略偏执行化，且“合理次数”虽然不是具体参数，但表达不够稳。

## 7. 需要人工复核的样本

建议继续人工复核：

- `QV3_014`：method boundary 泛化、scene-word noise、evidence scope too broad 仍存在。

可作为改善保持样本：

- `QV3_011`：确认不再使用 `TV3_025` 后低氧主线是否仍足够。
- `QV3_012`：确认内部校验语言消失后，`TV3_049/TV3_050` 的边界使用是否可接受。

## 8. 后续建议

不建议直接进入 30 题或 full。

暂不建议立即重跑 question-15。

建议下一步先做 `QV3_014` issue-focused review，判断是继续 prompt 层 microfix-v3.1，还是需要调整 retrieval/rerank 对证据边界题的相邻路径选择。若继续 API 复测，应优先只针对 `QV3_014` 或 `QV3_011,QV3_012,QV3_014` 做 targeted rerun。

当前结果不能声称 microfix-v3 完全解决问题，不能声称统计显著，不能声称 evidence-constrained 显著优于 structured，也不能外推为真实生产自动控制能力。
