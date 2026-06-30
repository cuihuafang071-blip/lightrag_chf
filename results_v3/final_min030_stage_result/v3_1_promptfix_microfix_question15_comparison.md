# v3.1 promptfix microfix question-15 前后对比

## 1. 对比对象

对比基线：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_question15.md`
- `results_v3/final_min030_stage_result/v3_1_promptfix_question15_rerun_summary.md`
- `results_v3/final_min030_stage_result/v3_1_promptfix_question15_risk_check.md`

microfix question-15：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_question15.md`

本轮只做自动检查和人工阅读式摘要，不重新评分全部样本。

## 2. 与 question-15 promptfix 版的总体差异

改善：

- `QV3_011` 未再使用 `PV3_006`、`TV3_048`、`TV3_049`，偏强建议未复现。
- `QV3_014` 未再出现“维持低水平饲料投喂量”。
- `QV3_015` 未再输出 allowed IDs 全量列表。

退化或新问题：

- question-15 promptfix 版中 15 题 final answer 均无 evidence ID 越界；microfix question-15 中 `QV3_007` final answer 仍有 `TV3_040` 越界，retry 未修复。
- `QV3_015` 虽未再列表式堆叠 allowed IDs，但 `TV3_019` 和 `PV3_003` 再次进入 final used IDs，topic leakage 复现。
- `QV3_014` 仍使用 `TV3_049` 作为间接证据，证据范围仍需观察。

## 3. QV3_011 前后变化

question-15 promptfix 版：

- 使用 `PV3_005`、`PV3_006`、`TV3_001`-`TV3_008`、`TV3_035`-`TV3_041`、`TV3_048`、`TV3_049`。
- 存在证据范围偏宽和偏强建议。

microfix targeted 版：

- used IDs 收敛到 `TV3_001`-`TV3_008`。
- 偏强建议消失。

microfix question-15 版：

- used IDs 为 `PV3_001`、`TV3_001`-`TV3_007`、`TV3_046`、`TV3_047`。
- `PV3_006`、`TV3_048`、`TV3_049` 未复现。
- “禁食”“短暂过渡性禁食”“相应降低摄食量”未复现。
- `TV3_046`、`TV3_047` 作为高温/溶氧背景证据进入回答，需继续观察证据范围。

当前判断：`QV3_011` 改善基本保持，但仍有轻微 evidence scope 观察点。

## 4. QV3_014 前后变化

question-15 promptfix 版：

- used IDs 为 `TV3_025`、`TV3_066`、`TV3_069`、`TV3_071`。
- 出现“维持低水平饲料投喂量”，偏执行化。

microfix targeted 版：

- 不再出现“维持低水平饲料投喂量”。
- 仍引入 `PV3_006`、`TV3_049` 作为间接关联说明。

microfix question-15 版：

- used IDs 为 `TV3_025`、`TV3_049`、`TV3_066`、`TV3_069`、`TV3_071`、`TV3_072`。
- 偏执行化表述未复现。
- `TV3_049` 仍存在，说明 evidence scope too broad 风险仍未完全消失。

当前判断：执行化问题缓解；证据范围偏宽仍需 targeted 观察。

## 5. QV3_015 前后变化

question-15 promptfix 版：

- 输出大量 allowed IDs，包含 `TV3_019`、复合交互证据和多因素证据。
- 属于 evidence list over-inclusion 和 potential topic leakage。

microfix targeted 版：

- used IDs 收敛为 `PV3_010`、`TV3_065`、`TV3_066`、`TV3_070`、`TV3_071`、`TV3_072`。
- `TV3_019` 未复现。
- allowed IDs 列表式输出消失。

microfix question-15 版：

- 第 5 部分未再输出 allowed IDs 全量列表。
- 但 missing edges 中引入 `PV3_003`、`TV3_019`、`TV3_020`、`TV3_022`、`TV3_025`，这些 ID 进入 final used IDs。

当前判断：evidence list over-inclusion 缓解；`TV3_019` topic leakage 复现。

## 6. 非 targeted 样本变化

主要副作用：

- `QV3_007`：从 question-15 promptfix 版 final 合规，变为 microfix question-15 版 final invalid；`TV3_040` retry 后仍未删除。

其他观察点：

- `QV3_003`：microfix question-15 版使用 `TV3_019`、`TV3_020`、`TV3_022`、`TV3_024`，但未使用 `TV3_025`，边界证据覆盖有所减弱。
- `QV3_008`、`QV3_013`：继续使用复合交互证据，当前与多因素/残饵/复合风险语境有一定相关性，但需继续监测 evidence scope。
- `QV3_001`、`QV3_005`、`QV3_010`：`TV3_041` 使用仍处于低氧/耗氧语境，未见明显 candidate upgrade 过度扩散。

## 7. 改善点

- `QV3_011` 原问题基本缓解并保持。
- `QV3_014` 偏执行化措辞未复现。
- `QV3_015` 不再出现 allowed IDs 全量列表式输出。
- 多数非 targeted 样本仍能围绕主路径回答，未观察到普遍过度拒答。

## 8. 仍存在的问题

- `QV3_007` final evidence ID 越界，且 retry 后仍失败。
- `QV3_015` `TV3_019` topic leakage 复现。
- `QV3_014` `TV3_049` 间接证据仍进入回答。
- `QV3_003` 未覆盖 `TV3_025`，需观察 promptfix targeted 约束的稳定性。

## 9. 是否进入 30 题

不建议进入 30 题。

本轮 15 题 sanity 已发现新 evidence ID 越界和 topic leakage 复现。下一步应先针对 `QV3_007`、`QV3_015`、`QV3_014` 做 targeted microfix 与 retry 行为复核。只有 question-15 再次稳定后，才考虑 30 题 sanity。

不能据本轮结果声称 microfix 完全解决问题，不能声称结果具有统计显著性，也不能外推为真实生产自动控制能力。
