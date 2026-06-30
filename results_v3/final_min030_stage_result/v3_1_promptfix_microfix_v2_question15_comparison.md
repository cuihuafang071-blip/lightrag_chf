# v3.1 promptfix microfix-v2 question-15 前后对比

## 1. 对比对象

本文件对比：

- 前一轮：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_question15.md`
- 本轮：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_question15.md`
- 参考 targeted repair：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_targeted_QV3_007_QV3_015_QV3_014_QV3_003.md`

比较重点是 microfix-v2 是否保持 targeted 修复，并检查 question-15 范围内是否引入新副作用。

## 2. 与 microfix question-15 的总体差异

本轮 15 题 final answer 均无 evidence ID 越界，且 retry 均未触发。

相较 microfix question-15 阶段，本轮主要改善包括：

- `QV3_007` 未再使用越界的 `TV3_040`。
- `QV3_015` 未再使用 `PV3_003/TV3_019`，topic leakage 缓解保持。
- `QV3_014` 未再使用 `PV3_006/TV3_049`。
- `QV3_003` 继续覆盖 `TV3_025`，并保留 method boundary / 证据边界说明。

同时，本轮仍发现非 ID 层面的新观察点，主要集中在方法边界类比和证据说明措辞。

## 3. QV3_007 前后变化

microfix question-15 阶段曾出现 `TV3_040` evidence ID 越界或不当进入 final used IDs 的问题。

microfix-v2 question-15 本轮结果：

- final used IDs：`PV3_002, TV3_004, TV3_009, TV3_010, TV3_011, TV3_016`
- 未出现 `TV3_040`
- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`
- `retry_attempts=0`

回答仍围绕残饵增加、氨氮累积、有机负荷和后续水质风险展开，未出现明显主路径丢失。

## 4. QV3_015 前后变化

microfix question-15 阶段曾出现证据层级题中的 allowed IDs 列表式堆叠，并包含 `TV3_019` topic leakage。

microfix-v2 question-15 本轮结果：

- final used IDs：`PV3_010, TV3_065, TV3_066, TV3_071, TV3_072`
- 未使用 `PV3_003`
- 未使用 `TV3_019`
- 未出现 allowed IDs 全量列表式输出
- 回答聚焦直接证据、间接证据、专家复核和候选支持边界

该问题在本轮保持缓解。

## 5. QV3_014 前后变化

microfix question-15 阶段曾出现 `PV3_006/TV3_049` 等相邻复合交互证据进入证据边界题，导致 evidence scope 偏宽。

microfix-v2 question-15 本轮结果：

- final used IDs：`TV3_025, TV3_071, TV3_072`
- 未使用 `PV3_006`
- 未使用 `TV3_049`
- 未复现“维持低水平饲料投喂量”

但回答仍使用 `TV3_025` 作为方法学边界类比。它明确说明 `TV3_025` 不能直接应用为低氧限制投喂的具体建议，这一点使其暂时可接受；但仍建议继续观察 method boundary 是否过度覆盖。

## 6. QV3_003 前后变化

targeted repair 要求 `QV3_003` 继续覆盖 `TV3_025` 并说明其 method boundary / 证据边界作用。

microfix-v2 question-15 本轮结果：

- final used IDs：`PV3_003, TV3_019, TV3_020, TV3_021, TV3_022, TV3_024, TV3_025`
- 继续使用 `TV3_019`
- 保留 `TV3_020`、`TV3_022`、`TV3_025`
- 说明亚硝酸盐风险不能仅凭短期摄食正常排除
- 保持 `PV3_003` partial 支持边界

该 targeted 修复保持。

## 7. 非 targeted 样本变化

非 targeted 样本未出现 evidence ID 越界。

需要继续观察的变化：

- `QV3_011`：`TV3_025` 被用于低氧投喂风险的证据边界说明，可能存在 method boundary 泛化。
- `QV3_012`：final answer 出现“编造证据编号：TV3_050”的错误表述；ID 合规但文本质量不稳定。
- `QV3_014`：出现“脂溶氧”疑似错字，显示场景词生成仍有噪声。
- `QV3_008`、`QV3_012`、`QV3_013`：复合胁迫路径仍需在更大样本中观察是否 evidence scope 偏宽。

未观察到过度拒答导致完全不回答问题，也未观察到具体控制参数输出。

## 8. 改善点

本轮改善点：

- 15 题 final evidence ID 全部合规。
- retry 未触发，说明本轮没有依赖 retry 修复 ID 问题。
- `QV3_007` 的 `TV3_040` 越界未复现。
- `QV3_015` 的 `TV3_019` topic leakage 未复现。
- `QV3_014` 的 `PV3_006/TV3_049` evidence scope 偏宽未复现。
- `QV3_003` 保持 `TV3_025` 方法边界覆盖。

## 9. 仍存在的问题

仍存在以下问题：

- `QV3_011` 存在轻微 method boundary 覆盖风险。
- `QV3_012` 出现错误的“编造证据编号”表述，虽未构成 ID 越界，但需要人工复核。
- `QV3_014` 存在疑似错字和方法边界类比依赖。
- 当前仅覆盖 15 个 calibration / 小扩展样本，不能判断统计稳定性。

## 10. 是否进入 30 题

当前不建议直接进入 30 题。

建议先完成 `QV3_011`、`QV3_012`、`QV3_014` 的 issue-focused review。若这些问题确认可接受或通过轻量 prompt 约束修正，再考虑 30 题 sanity。无论如何，本轮结果不能作为进入 full 的依据。
