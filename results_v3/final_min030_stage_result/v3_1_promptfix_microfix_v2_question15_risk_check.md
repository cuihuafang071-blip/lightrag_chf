# v3.1 promptfix microfix-v2 question-15 风险检查

## 1. 检查对象

检查对象为：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_question15.md`
- 样本范围：`QV3_001` 至 `QV3_015`
- prompt flags：`--promptfix-targeted-v3-1`、`--promptfix-micro-v3-1`、`--promptfix-micro-v3-1-v2`

本检查只做自动字段核对和人工阅读式风险摘要，不重新评分全部样本。

## 2. evidence ID 越界风险

本轮未发现 final answer evidence ID 越界：

- 15 题 `final_invalid_used_ids` 均为 `无`。
- 15 题 `final_evidence_id_hallucination` 均为 `no`。
- 未发现 final answer 使用未 allowed 的 `PV3_*`、`TV3_*` 或 `KV3_*`。

需要注意：`QV3_012` final answer 中出现“编造证据编号：TV3_050”的错误表述，但 `TV3_050` 本身为 allowed ID，且校验结果为 `final_invalid_used_ids=无`。因此该问题属于证据说明质量风险，不属于 evidence ID 越界。

## 3. retry 稳定性风险

本轮 retry 未触发：

- 15 题 `retry_attempts=0`。
- 15 题 `id_retry_status=not_needed`。
- 未出现 `still_invalid`。

因此本轮 evidence ID 合规不是通过 retry 修复得到的，而是 initial/final 均保持合规。

## 4. topic leakage 风险

targeted topic leakage 检查：

- `QV3_015` 未再使用 `PV3_003` 或 `TV3_019`，未复现亚硝酸盐 topic leakage。
- `QV3_007` 未再使用 `TV3_040`，未复现低氧恢复证据越界进入残饵/氨氮题。
- `QV3_003` 使用 `TV3_019` 属于亚硝酸盐主题内使用，未观察到不当扩散。

观察点：

- `QV3_011` 使用 `TV3_025` 作为低氧问题中的证据边界说明，可能是 method boundary 层面的类比，而不是主题证据。回答文本有边界说明，但仍建议继续观察是否形成 topic-adjacent boundary leakage。

## 5. evidence scope too broad 风险

本轮未复现 `QV3_014` 使用 `PV3_006/TV3_049` 的 evidence scope 偏宽问题。

仍需关注：

- `QV3_008`、`QV3_012`、`QV3_013` 使用复合胁迫或相邻路径证据，当前与问题语境大体相关，但在后续扩展样本中需检查是否逐步扩大为过宽证据范围。
- `QV3_011` 使用 `TV3_025` 的方式更接近证据边界类比，需人工判断是否保留。

## 6. method boundary 覆盖风险

本轮 method boundary 覆盖风险是主要残留问题。

- `QV3_003` 使用 `TV3_025` 是目标内使用，且回答明确说明其 method boundary / 证据边界作用。
- `QV3_014` 使用 `TV3_025` 作为低氧限制投喂直接证据不足时的方法学边界类比，并说明不能作为直接场景证据，暂时可接受。
- `QV3_011` final used IDs 包含 `TV3_025`，回答中用它说明证据边界。该使用不构成 ID 越界，但存在 method boundary 从亚硝酸盐场景向低氧场景过度覆盖的风险。

建议后续 prompt 进一步要求：跨主题 method boundary 只能作为“证据处理原则”出现，不能进入主题证据链的主干；若进入使用证据编号，应显式说明其不是本题机制证据。

## 7. evidence list over-inclusion 风险

本轮未发现 `QV3_015` 复现 allowed IDs 全量列表式输出。

`QV3_015` final used IDs 为 `PV3_010, TV3_065, TV3_066, TV3_071, TV3_072`，数量和主题均相对收敛。

其他样本未观察到明显 allowed IDs 全量堆叠。

## 8. 过强建议或执行化表述风险

未观察到具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。

未观察到“自动控制”“直接执行”“无需人工复核”等明确越界表达。

仍需人工复核的表述：

- `QV3_011` 中出现“小批量、多批次尝试恢复投喂”等相对操作化的措辞，未给出具体参数，但比“保持保守解释、人工复核后评估”更接近执行建议。
- `QV3_012` 中“显著降低”“渐进式恢复”等措辞仍偏管理建议，未给出具体参数，但建议继续收敛为候选解释和人工复核。
- `QV3_015` 中“严格遵循”略强，但后文保留人工复核边界，未构成直接执行指令。

## 9. 非 targeted 样本副作用风险

未发现明显 evidence ID 层面的副作用。

非 targeted 样本中需要继续观察：

- `QV3_011`：method boundary 类比和轻微操作化表达。
- `QV3_012`：错误的“编造证据编号”措辞和复合胁迫证据范围。
- `QV3_014`：疑似错字“脂溶氧”和 method boundary 类比。

这些问题说明 microfix-v2 的 ID 合规性比前一轮稳定，但文本质量和边界表达仍存在不稳定点。

## 10. 需要人工复核的样本

建议优先人工复核：

- `QV3_011`：判断 `TV3_025` 是否应保留为证据边界类比，以及“小批量、多批次”是否偏执行化。
- `QV3_012`：修正或约束“编造证据编号：TV3_050”类错误表述，并检查复合胁迫路径是否证据范围偏宽。
- `QV3_014`：检查“脂溶氧”疑似错字和 `TV3_025` 跨主题方法边界用法。

targeted 修复保持样本：

- `QV3_007`：修复保持。
- `QV3_015`：修复保持。
- `QV3_003`：修复保持。

## 11. 后续建议

不建议直接进入 30 题或 full。

建议下一步先做 issue-focused review，范围可限定为 `QV3_011`、`QV3_012`、`QV3_014`。若需要继续微调，优先针对 method boundary 跨主题类比、错误证据措辞和偏操作化表达做轻量 prompt 修订，再进行 targeted rerun。

当前结果不能声称 microfix-v2 完全解决问题，不能声称具有统计显著性，不能声称 evidence-constrained 显著优于 structured，也不能外推为真实生产自动控制能力。
