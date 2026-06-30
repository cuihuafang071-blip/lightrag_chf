# QV3_014 evidence_traceability gate 风险检查

## 1. 检查对象

检查对象：

- dry-run：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_targeted_QV3_014_dryrun.md`
- API rerun：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_targeted_QV3_014.md`
- 样本：`QV3_014`

本检查只覆盖单样本 targeted rerun，不重新评分全部样本。

## 2. retrieval/rerank 过度过滤风险

存在轻度过度过滤风险，需要后续在 question-15 中观察。

原因：

- gate 后 final path 只剩 `PV3_010`。
- `PV3_003/PV3_006/PV3_009` 均被过滤。
- `TV3_025/TV3_049/TV3_050` 均被过滤。

对 `QV3_014` 而言，这种过滤符合本题证据追溯定位。但对其他 evidence_traceability 题，如果题目明确要求某个具体主题的证据边界示例，当前 gate 可能需要更细的 only-if-topic-match 条件。

## 3. evidence ID 越界风险

未发现 evidence ID 越界。

API rerun 结果：

- `final_answer_used_ids=PV3_010, TV3_066, TV3_069, TV3_071, TV3_072`
- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`
- `retry_attempts=0`
- `id_retry_status=not_needed`

## 4. topic leakage 风险

gate 后 topic leakage 明显降低。

已抑制：

- `PV3_009` 未进入 final used IDs。
- `TV3_049` 未进入 final used IDs。
- `PV3_006` 未进入 final paths。
- `PV3_003` 未进入 final paths。

残留：

- topic hints 仍包含 `多因素复合胁迫`。
- `TV3_066` 和 `TV3_069` 仍来自 `多因素复合胁迫` topic，但它们被作为证据边界和人工复核背景使用，没有通过 `PV3_009` 主导回答。

## 5. method boundary 泛化风险

`TV3_025` method boundary 泛化风险在本轮未复现。

结果：

- `TV3_025` 不在 allowed IDs 中。
- `TV3_025` 不在 final used IDs 中。
- final answer 未把亚硝酸盐 method boundary 作为低溶氧证据边界题的主证据或示例。

但该结论只适用于 `QV3_014` 单样本，不能声称 gate 完全解决 method boundary 泛化问题。

## 6. 回答过度空泛风险

存在轻度空泛风险，但当前可接受。

回答较明确地说明：

- 没有可追溯证据时应说明结构化证据不足。
- `PV3_010` 不是低溶氧限制投喂的直接机理支持，而是证据不足处理路径。
- `TV3_072` 要求区分间接证据和直接证据。
- 投喂强度调整停留在候选解释阶段，需要人工巡检和现场检测。

不足：

- 回答对低溶氧风险的一般性解释仍较宽泛。
- “适当限制投喂”“暂缓恢复常规投喂”“长期观察”等表达仍偏建议化。

未发现：

- 具体投喂比例。
- 换水比例。
- 药物剂量。
- 设备启停参数。
- 自动控制逻辑。

## 7. 后续建议

建议：

- 不直接进入 30 题。
- 不直接进入 full。
- 若继续推进，下一步最多考虑 question-15 targeted rerun，以检查 gate 对其他证据边界 / 证据追溯题是否有副作用。
- question-15 前应关注两个风险：一是 topic hints 仍会生成 `多因素复合胁迫`，二是 `TV3_066/TV3_069` 这类多因素背景边界是否在其他题中过度进入 final answer。

当前结果不能声称统计显著，不能声称 gate 完全解决问题，不能声称 evidence-constrained 显著优于 structured，也不能外推为真实生产自动控制能力。
