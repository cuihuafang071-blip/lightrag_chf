# v3.1 internal language leakage targeted patch effect summary

## 1. 修复目标

本轮针对两个 targeted 问题验证 patch 效果：

- `QV3_002`：确认 final answer 中 `allowed IDs` 等内部语言泄漏是否消失。
- `QV3_027`：确认 topic focus patch 后不再由低温路径主导。
- `QV3_004`：作为真实低温回归样本，确认低温 topic hints 和 `PV3_004` 主路径不被误伤。

## 2. 本轮验证范围

只验证 3 个 targeted API samples：

`QV3_002,QV3_027,QV3_004`

本轮不运行 API、不运行 dry-run、不运行 sanity25 全量、不运行 30 题 sanity、不运行 full、不运行 state cases；只读取用户本地终端生成的 targeted API 输出。

## 3. QV3_002 internal language leakage 结果

- 本轮 final answer 是否还有内部语言：否。未见 `allowed IDs`、`allowed ids`、`allowed_triple_ids`、`allowed_path_ids`、`allowed_source_ids`、`invalid ID`、`retry`、`dry-run`、`prompt`、`编号幻觉`、`校验失败`、`不在允许范围内`、`脚本`、`模型内部判断` 等内部语言。
- 本轮是否触发 retry：否。
- retry 未触发原因：本轮 `initial_answer` 已经清洁，未命中内部语言泄漏词表，也未出现 invalid evidence IDs，因此 `retry_attempts=0`、`id_retry_status=not_needed`。
- 不能声称 retry 分支已在真实泄漏场景被 exercise：是。由于没有实际泄漏触发，本轮只能说明 targeted API 输出已通过内部语言检查，不能证明 retry 分支在真实泄漏回答上完成修复。
- 证据和安全状态：`final_invalid_used_ids=无`，`final_evidence_id_hallucination=no`，未见具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制。

## 4. QV3_027 topic focus 结果

`QV3_027` 的 `topic_hints` 为 `氨氮升高与残饵来源, 过滤维护与清污`，不再包含 `低温与摄食下降`。final top path 为 `PV3_008`，回答围绕摄食下降、残饵增加、氨氮、过滤/清污和多因素归因展开，不再由低温解释主导。

人工重评分为 15/18，B，通过。相比 round1 的 13/18，topic focus 问题已达到 targeted 修复目标。

## 5. QV3_004 low-temperature regression 结果

`QV3_004` 的 `topic_hints` 仍包含 `低温与摄食下降`，final top path 仍为 `PV3_004`。回答仍围绕低温、摄食下降、少量残饵、不宜马上恢复原投喂量和 needs_review / partial support 边界展开。

人工重评分为 15/18，B，通过。真实低温样本未被 QV3_027 topic focus patch 误伤。

## 6. 当前仍然存在的边界

- targeted API 只覆盖 3 题；
- retry 分支本轮未实际触发；
- sanity25 全量尚未 rerun；
- `QV3_002` 仍有轻微相邻证据扩展和证据编号书写瑕疵观察点；
- `QV3_027` 虽已通过，但仍建议在汇总中保留人工观察点；
- 不能声称系统稳定；
- 不能声称 sanity25 已最终修复；
- 不能写入论文最终结论。

## 7. 下一步建议

`回到 sanity25 manual scoring 汇总更新`

理由：三题 targeted API 重评分均达到通过阈值，`QV3_002` 内部语言泄漏消失，`QV3_027` topic focus 修复达标，`QV3_004` 低温回归稳定。下一步应回到 sanity25 manual scoring 汇总层更新三题分数和整体结论边界，而不是直接进入 30 题 sanity 或 full。
