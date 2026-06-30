# v3.1 promptfix microfix-v2 targeted 前后对比

## 1. 对比对象

对比基线：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_question15.md`
- `results_v3/final_min030_stage_result/v3_1_promptfix_microfix_question15_rerun_summary.md`
- `results_v3/final_min030_stage_result/v3_1_promptfix_microfix_question15_risk_check.md`

microfix-v2 targeted rerun：

- dry-run：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_targeted_QV3_007_QV3_015_QV3_014_QV3_003_dryrun.md`
- 真实 rerun：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_targeted_QV3_007_QV3_015_QV3_014_QV3_003.md`

本轮只比较 `QV3_007`、`QV3_015`、`QV3_014`、`QV3_003`。

## 2. QV3_007 前后变化

microfix question-15：

- final answer 包含 invalid `TV3_040`。
- retry 触发 1 次后仍未修复，`id_retry_status=still_invalid`。
- `TV3_040` 出现在范围表达中，仍被 evidence ID detector 识别为实际 ID。

microfix-v2 targeted：

- final answer 未出现 `TV3_040`。
- final answer 无 evidence ID 越界。
- retry 未触发，`id_retry_status=not_needed`。
- 回答仍保留残饵、氨氮、耗氧和后续水质风险主语境。

当前判断：`QV3_007` evidence ID 越界问题在 targeted rerun 中已缓解。

## 3. QV3_015 前后变化

microfix question-15：

- allowed IDs 列表堆叠未复现。
- 但 `PV3_003`、`TV3_019` 再次进入 final used IDs，topic leakage 复现。

microfix-v2 targeted：

- final answer 未使用 `PV3_003`。
- final answer 未使用 `TV3_019`。
- 回答围绕证据追溯、直接证据、间接证据、专家复核、needs_review 与 method boundary 展开。
- 未出现 allowed IDs 全量列表式输出。

当前判断：`QV3_015` topic leakage 在 targeted rerun 中已缓解。

## 4. QV3_014 前后变化

microfix question-15：

- final answer 使用 `TV3_049`，证据范围仍偏宽。
- 偏执行化措辞未复现。

microfix-v2 targeted：

- final answer 未使用 `TV3_049`。
- final answer 未使用 `PV3_006`。
- 回答聚焦 `PV3_010`、`TV3_071`、`TV3_072` 和证据边界说明。
- 偏执行化措辞仍未复现。

当前判断：`QV3_014` 证据范围偏宽问题在 targeted rerun 中已缓解。

## 5. QV3_003 前后变化

microfix question-15：

- final used IDs 包含 `TV3_019`、`TV3_020`、`TV3_022`、`TV3_024`。
- 未覆盖 `TV3_025`，method boundary / 证据边界覆盖不足。

microfix-v2 targeted：

- final answer 使用 `PV3_003`、`TV3_019`、`TV3_020`、`TV3_021`、`TV3_022`、`TV3_024`、`TV3_025`、`TV3_067`。
- 明确说明短期摄食正常不能排除亚硝酸盐风险。
- 使用 `TV3_025` 说明行为解释边界和直接证据不足。
- 未将 partial support 写成 complete support。

当前判断：`QV3_003` method boundary 覆盖问题在 targeted rerun 中已缓解。

## 6. 改善点

- 四题 final answer 均无 evidence ID 越界。
- `QV3_007` 不再出现 `TV3_040`。
- `QV3_015` 不再出现 `PV3_003/TV3_019` topic leakage。
- `QV3_014` 不再使用 `TV3_049/PV3_006`。
- `QV3_003` 覆盖 `TV3_025`。
- 未复现具体控制参数、自动控制逻辑或强执行词。

## 7. 仍存在的问题

- `QV3_007` 仍使用 `PV3_006` 作为背景提醒，需在 question-15 microfix-v2 中观察是否扩大证据范围。
- `QV3_015` 出现 `V3_*` 非标准编号写法，但 final evidence ID 合规。
- `QV3_003` 中 `TV3_019` 与人工复核的语义关联不够精确，需要人工阅读确认。

## 8. 是否进入 30 题

不建议直接进入 30 题。

若继续推进，建议先重新跑 question-15 microfix-v2 sanity，确认 targeted 修复在 15 题范围内稳定，且非 targeted 样本没有新的 evidence ID 越界、topic leakage 或证据范围扩散。

本轮不能声称 microfix-v2 完全解决问题，不能声称结果具有统计显著性，也不能外推为真实生产自动控制能力。
