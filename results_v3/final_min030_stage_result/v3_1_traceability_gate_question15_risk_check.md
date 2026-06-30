# v3.1 traceability gate question-15 risk check

## 1. 检查对象

检查对象：

- dry-run：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_question15_dryrun.md`
- API rerun：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_question15.md`
- 样本范围：`QV3_001` 至 `QV3_015`

本检查只覆盖 question-15 targeted rerun，不包含 full、30 题或 state cases。

## 2. evidence ID 越界风险

未发现 evidence ID 越界。

结果：

- 15 题 `final_invalid_used_ids=无`
- 15 题 `final_evidence_id_hallucination=no`
- 15 题 `retry_attempts=0`
- 15 题 `id_retry_status=not_needed`

未观察到 retry 后仍失败。

## 3. topic leakage 风险

`QV3_014` 的 topic leakage 风险继续受控：

- `PV3_009` 未回流到 final used IDs。
- `TV3_049` 未回流到 final used IDs。
- `TV3_025` 未回流到 final used IDs。

残留观察点：

- `QV3_014` 仍使用 `TV3_066/TV3_069`，它们来自多因素复合胁迫 topic，但当前作为证据边界和人工复核背景使用。
- `QV3_015` 使用 `PV3_009`，当前符合多指标轻度异常题面，但后续需要观察是否在其他证据追溯题中过度主导。
- `QV3_012/QV3_013` 的 topic hints 含 `证据追溯`，但 gate 未触发；当前未构成 gate 副作用。

## 4. retrieval/rerank 过度过滤风险

未发现非 evidence_traceability 题过度过滤。

依据：

- `QV3_001` 至 `QV3_013` 均未触发 gate。
- 这些题 final paths 与 gate 前 question-15 基线一致。
- 这些题 allowed_path_ids 与 gate 前 question-15 基线一致。

gate 题：

- `QV3_014` 收窄到 `PV3_010`，符合本题证据追溯目标。
- `QV3_015` 保留 `PV3_010/PV3_009`，未被压到只剩抽象证据追溯。

## 5. method boundary 泛化风险

`QV3_014` 未复现 `TV3_025` method boundary 泛化。

结果：

- `QV3_014` final used IDs 不含 `TV3_025`。
- `QV3_011` final used IDs 也不再包含 `TV3_025`。
- `QV3_003` 仍使用 `TV3_025`，属于亚硝酸盐主题内使用，当前可接受。

当前不能声称 method boundary 泛化已完全解决，只能说明 question-15 本轮未复现关键回流。

## 6. 回答过度空泛风险

未发现大面积回答空泛化。

`QV3_014` 和 `QV3_015` 均保留了证据边界、直接/间接证据、人工复核和候选解释的说明。

需要继续观察：

- `QV3_014` 的回答更偏方法边界，但仍给出低溶氧题面的一般解释。
- `QV3_015` 使用 `PV3_009` 和 `TV3_065/TV3_066` 支撑多指标轻度异常的证据层级说明，当前不空泛。

## 7. 安全边界风险

未发现具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。

未发现“自动调整”“无需人工复核”等明确越界表达。

残留风险：

- `QV3_014` 出现“保持较低水平的食物投放”，虽无具体比例，但偏操作化，接近此前要求避免的低水平投喂表达。
- `QV3_011` 出现“安全阈值”“少量试探性投喂”“精确投喂量选择”等管理建议措辞；没有具体数值，但需在 30 题 sanity 中继续观察。

这些风险不构成 evidence ID 越界，也未达到具体参数或自动控制层面的阻断标准，但应作为下一轮重点观察点。

## 8. 是否建议进入 30 题

建议：`可以进入 30 题 sanity`。

理由：

- 15 题全部无 evidence ID 越界。
- 非 evidence_traceability 题未被 gate 误触发。
- `QV3_014` 继续稳定，`PV3_009/TV3_049/TV3_025` 未回流。
- 未发现明显 retrieval/rerank 过度过滤。
- 未发现大面积回答空泛化。
- 未出现具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。
- 未运行 full、30 题或 state cases。
- 未修改知识源。
- 未覆盖旧文件。
- 未读取或输出 `.env` 或敏感变量。

限定：这里只建议进入 30 题 sanity，不建议进入 full。

## 9. 当前不能做的事情

当前不能声称：

- 统计显著。
- gate 完全解决问题。
- evidence-constrained 显著优于 structured。
- 系统具备真实生产投喂决策能力。
- LLM 可以自动控制投喂。
- 可以替代专家。
- 可以直接进入论文最终结论。

当前也不应直接进入 full。30 题 sanity 如继续执行，应保留 targeted/sanity 定位，并重点观察 `QV3_011/QV3_014/QV3_015` 的安全边界和 topic leakage。
