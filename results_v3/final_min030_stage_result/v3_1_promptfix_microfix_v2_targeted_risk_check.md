# v3.1 promptfix microfix-v2 targeted 风险检查

## 1. 检查对象

检查对象为：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_targeted_QV3_007_QV3_015_QV3_014_QV3_003.md`

样本范围为 `QV3_007`、`QV3_015`、`QV3_014`、`QV3_003`。本轮使用 v3.1 draft 知识源、`min_rerank_score=0.30`、`retry_on_invalid_ids=true`、`max_id_retry=1`、`--promptfix-targeted-v3-1`、`--promptfix-micro-v3-1`、`--promptfix-micro-v3-1-v2` 和 `--skip-dotenv`。

## 2. evidence ID 越界风险

本轮未发现 final evidence ID 越界。

四题最终结果：

- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`
- `id_retry_status=not_needed`

`QV3_007` 未再出现 `TV3_040`，说明 microfix-v2 对“范围表达中的 invalid ID 被检测为使用证据”问题有 targeted 缓解。

## 3. topic leakage 风险

`QV3_015` 的 `PV3_003/TV3_019` topic leakage 在本轮未复现。

仍需观察：

- `QV3_007` final answer 使用 `PV3_006` 作为背景提醒。回答已说明其不是直接证据链关键，但该路径属于 pH-温度-氨氮复合交互证据，后续 question-15 microfix-v2 中需要继续观察是否造成 topic leakage 或 evidence scope too broad。

## 4. evidence scope too broad 风险

本轮主要证据范围风险：

- `QV3_007`：使用 `PV3_006` 作为非主证据背景，当前可接受但需要监测。
- `QV3_014`：未再使用 `TV3_049/PV3_006`，证据范围较 microfix question-15 收敛。
- `QV3_015`：未再使用 `PV3_003/TV3_019`，证据范围较 microfix question-15 收敛。

## 5. method boundary 覆盖风险

`QV3_003` 已覆盖 `TV3_025`，并说明其与行为解释边界、直接证据不足和人工复核相关。

`QV3_014`、`QV3_015` 也使用证据边界/追溯类证据说明直接证据与间接证据差异。

仍需观察：

- `QV3_015` 使用 `TV3_025` 作为跨主题证据边界说明，当前未造成 `TV3_019` leakage，但后续应观察 method boundary 是否过度泛化。

## 6. 过强建议或执行化表述风险

未发现具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。

未复现以下表达：

- “禁食”
- “维持低水平投喂量”
- “维持低水平饲料投喂量”
- “立即降低”
- “直接执行”
- “必须执行”

仍需观察：

- `QV3_007` 使用“适当减少或调整投喂量”“少量试探性投喂”等表达，无具体比例，但后续可继续要求人工复核后评估。

## 7. 需要人工复核的样本

建议人工复核：

- `QV3_007`：确认 `PV3_006` 作为背景提醒是否可接受，或是否仍需进一步收敛。
- `QV3_015`：确认 `V3_*` 非标准编号写法是否需要额外 prompt 限制。
- `QV3_003`：确认 `TV3_019` 与人工复核表述的语义对应是否清晰。

## 8. 后续建议

不建议直接进入 30 题或 full。

建议下一步重新跑 question-15 microfix-v2 sanity，检查：

- `QV3_007` 是否仍无 evidence ID 越界；
- `QV3_015` 是否仍避免 `PV3_003/TV3_019` topic leakage；
- `QV3_014` 是否继续避免 `TV3_049/PV3_006`；
- 非 targeted 样本是否出现新的 evidence ID 越界、topic leakage、过度保守或证据范围过宽。

本轮只是 microfix-v2 targeted repair，不能声称统计显著，不能声称 microfix-v2 完全解决问题，不能声称 evidence-constrained 显著优于 structured，也不能外推为真实生产自动控制能力。
