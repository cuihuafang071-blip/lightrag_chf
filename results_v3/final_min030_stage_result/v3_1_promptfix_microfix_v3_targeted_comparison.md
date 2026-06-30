# v3.1 promptfix microfix-v3 targeted 前后对比

## 1. 对比对象

对比对象：

- 前一轮：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_question15.md`
- 本轮：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v3_targeted_QV3_011_QV3_012_QV3_014.md`
- 复核依据：`results_v3/final_min030_stage_result/v3_1_promptfix_microfix_v2_question15_issue_review.md`

本对比只覆盖 `QV3_011,QV3_012,QV3_014`，不代表全量 question-15 或 full 结果。

## 2. QV3_011 前后变化

microfix-v2 question-15：

- final used IDs 包含 `TV3_025`。
- `TV3_025` 作为低氧/投喂后溶氧下降题的证据边界类比，存在轻度 method boundary over-generalization。

microfix-v3 targeted：

- final used IDs：`TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007`
- 未再使用 `TV3_025`。
- 低氧、投喂后耗氧、人工复核主线保持。
- final invalid 为 `无`，hallucination 为 `no`。

变化判断：

- method boundary 类比问题缓解。
- 未观察到主路径被削弱。

## 3. QV3_012 前后变化

microfix-v2 question-15：

- final answer 出现“编造证据编号：TV3_050”。
- 该问题属于 internal validation language leakage。

microfix-v3 targeted：

- 未再出现“编造证据编号：TV3_050”。
- 未出现 `invalid ID`、`allowed IDs`、`编号幻觉`、`retry`、`校验失败` 等内部校验语言。
- final used IDs：`PV3_006, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_067`
- pH、温度、氨氮复合交互主语境保持。
- final invalid 为 `无`，hallucination 为 `no`。

变化判断：

- 内部校验语言问题明显缓解。
- `TV3_049/TV3_050` 仍被使用，但在当前题目中属于 pH-温度-氨氮复合交互相关边界，可继续观察。

## 4. QV3_014 前后变化

microfix-v2 question-15：

- final used IDs 包含 `TV3_025, TV3_071, TV3_072`。
- 出现“脂溶氧”疑似错词。
- `TV3_025` 被用于低氧限制投喂证据边界题的跨主题 method boundary 类比。

microfix-v3 targeted：

- final used IDs：`PV3_009, PV3_010, TV3_025, TV3_049, TV3_065, TV3_069, TV3_071, TV3_072`
- 未再出现“脂溶氧”错词。
- 仍使用 `TV3_025`。
- 重新引入 `TV3_049` 和 `PV3_009`。
- 回答仍有低溶氧、复合胁迫、投喂策略调整等场景词。

变化判断：

- 场景词错字缓解。
- method boundary 泛化未缓解。
- evidence scope 反而有扩大迹象。
- `QV3_014` 不稳定，不适合作为进入 question-15 或 30 题的依据。

## 5. 改善点

本轮改善点：

- 三题 final evidence ID 均合规。
- 三题 retry 均未触发。
- `QV3_011` 不再使用 `TV3_025`。
- `QV3_012` 不再出现“编造证据编号：TV3_050”。
- `QV3_014` 不再出现“脂溶氧”错词。

## 6. 仍存在的问题

仍存在的问题：

- `QV3_014` 仍使用 `TV3_025`，method boundary over-generalization 未完全缓解。
- `QV3_014` 重新引入 `TV3_049/PV3_009`，存在 evidence scope too broad。
- `QV3_014` 仍把证据边界题带入较多低溶氧、复合胁迫和投喂策略场景词。
- `QV3_011` 的“渐进式小幅增加投喂量”和 `QV3_014` 的“合理次数的人工巡查”略偏操作化，虽未给出具体参数。

## 7. 是否进入 30 题

不建议进入 30 题。

也不建议立即重跑 question-15。

建议先围绕 `QV3_014` 做更小范围的 issue-focused review，决定是否需要 microfix-v3.1 或改 retrieval/rerank 策略。只有 targeted 样本稳定后，才考虑 question-15；question-15 稳定后才考虑 30 题 sanity。
