# v3.1 sanity25 API manual scoring issue analysis updated after targeted fixes

## 1. 本轮目标

基于 targeted rescore 更新 sanity25 manual scoring 的问题分析，明确哪些问题已解决、哪些观察点仍需保留、哪些问题不再作为阻断项，以及当前结论边界。

## 2. 已解决问题

- `QV3_002`：internal language leakage 已在 targeted API final answer 中消失。`allowed IDs` 等内部约束语言不再出现在用户可见回答中，且 `final_invalid_used_ids=无`、`final_evidence_id_hallucination=no`。
- `QV3_027`：topic focus 从低温主导转为多因素归因。final top path 为 `PV3_008`，topic hints 不再包含 `低温与摄食下降`，回答围绕摄食下降、残饵、氨氮、过滤/清污等多因素解释展开。
- `QV3_004`：真实低温回归稳定。topic hints 保留 `低温与摄食下降`，final top path 仍为 `PV3_004`，未被 QV3_027 topic focus patch 误伤。

## 3. 当前剩余观察点

- `QV3_002`：`PV3_006` 相邻主题边界仍作为间接补充出现，且 targeted answer 中有个别证据编号书写瑕疵观察点；但不构成 evidence ID 越界或内部语言阻断。
- `QV3_027`：虽然已通过并提升至 15/18，但仍建议保留人工观察点，尤其是多因素归因中直接证据与背景证据的层级区分。
- `QV3_004`：needs_review / partial support 边界表达仍可更精细，尤其是恢复投喂节奏相关候选证据不能写成确定流程。
- `QV3_021`：topic_hints 为空但回答不空泛，继续作为非阻断观察点。
- `QV3_006/QV3_010/QV3_011`：round1 中的 `boundary_weak` 样本继续保留轻微观察，不作为当前修复阻断项。
- `QV3_007/QV3_013/QV3_016`：round1 保留的 evidence/topic 观察项仍可在阶段总结中注明，但无需继续 targeted 修复。

## 4. 当前不再作为阻断项的问题

- `QV3_027` 不再作为 C 级边缘失败样本；更新后为 15/18，B，pass。
- `QV3_002` 不再作为 internal language leakage 阻断样本；targeted final answer 已无内部语言泄漏。
- 当前不应再表述为“仍有低于 14 分样本”；更新后最低分为 15。
- 当前不应把 `QV3_004` 写作 topic focus 回归失败；其真实低温主路径保持稳定。

## 5. 仍需保留的边界说明

- 这是 manual scoring 汇总更新，不是 sanity25 全量 API rerun；
- targeted API 只覆盖 3 题；
- retry 分支本轮没有在真实泄漏回答中被实际触发；
- 不能声称 sanity25 已最终修复；
- 不能进入 30 题 sanity 或 full；
- 不能声称 evidence-constrained path 已稳定；
- 不能写入论文最终结论。

## 6. 后续建议

`进入 sanity25 阶段总结报告`

建议下一轮只做 sanity25 阶段总结报告，明确记录：25 题 manual scoring 更新后无低于 14 分样本，但该结论来自 round1 + 3 题 targeted rescore 的汇总更新，不是 sanity25 全量 API rerun。
