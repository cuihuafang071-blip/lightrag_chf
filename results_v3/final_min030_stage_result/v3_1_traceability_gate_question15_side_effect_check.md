# v3.1 traceability gate question-15 side effect check

## 1. 检查对象

检查对象：

- 本轮 dry-run：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_question15_dryrun.md`
- 本轮 API rerun：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_question15.md`
- 样本范围：`QV3_001` 至 `QV3_015`

本轮只检查新增 gate 的副作用，不运行 full、30 题或 state cases。

## 2. 对比基线

明确的 gate 前 question-15 evidence-constrained 基线使用：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_question15.md`

说明：

- 仓库中未发现 microfix-v3 的 question-15 文件。
- 因此本报告以 microfix-v2 question-15 作为最近一次完整 question-15 gate 前基线。
- microfix-v2 与本轮 promptfix flags 不完全一致，本轮还启用了 microfix-v3；所以 final answer 的 wording 和 used IDs 变化不能全部归因于 gate。
- retrieval/rerank 副作用判断优先看 `gate_applied`、`final_top_paths_after_min_score` 和 `allowed_path_ids`。

## 3. 逐题 retrieval/rerank 变化

| sample_id | gate_applied | final_paths_change | allowed_ids_change | main_used_ids_change | side_effect_risk | note |
|---|---|---|---|---|---|---|
| QV3_001 | 否 | 无变化：PV3_001, PV3_005 | allowed_path_ids 无变化 | used IDs 有自然波动 | 低 | 非 gate 题，retrieval 未变 |
| QV3_002 | 否 | 无变化：PV3_002, PV3_006, PV3_008 | allowed_path_ids 无变化 | used IDs 小幅收敛 | 低 | 非 gate 题，retrieval 未变 |
| QV3_003 | 否 | 无变化：PV3_003, PV3_006 | allowed_path_ids 无变化 | used IDs 小幅收敛，仍保留 TV3_025 | 低 | 主题内 method boundary 使用可接受 |
| QV3_004 | 否 | 无变化：PV3_004, PV3_008, PV3_002, PV3_003 | allowed_path_ids 无变化 | used IDs 小幅收敛 | 低 | 非 gate 题，retrieval 未变 |
| QV3_005 | 否 | 无变化：PV3_005, PV3_001 | allowed_path_ids 无变化 | used IDs 有自然波动 | 低 | 非 gate 题，retrieval 未变 |
| QV3_006 | 否 | 无变化：PV3_006 | allowed_path_ids 无变化 | used IDs 小幅收敛 | 低 | 非 gate 题，retrieval 未变 |
| QV3_007 | 否 | 无变化：PV3_001, PV3_002, PV3_006, PV3_008 | allowed_path_ids 无变化 | used IDs 增加 PV3_001 和部分低氧边 | 中 | 非 gate 题，变化更可能来自生成波动；需观察 evidence scope |
| QV3_008 | 否 | 无变化：PV3_008, PV3_002, PV3_006, PV3_001 | allowed_path_ids 无变化 | used IDs 明显收敛，未用 TV3_049/TV3_050 | 低 | 非 gate 题，未见 gate 误伤 |
| QV3_009 | 否 | 无变化：PV3_008, PV3_002, PV3_007 | allowed_path_ids 无变化 | used IDs 无变化 | 低 | 非 gate 题，稳定 |
| QV3_010 | 否 | 无变化：PV3_005, PV3_001 | allowed_path_ids 无变化 | used IDs 有自然波动 | 低 | 非 gate 题，retrieval 未变 |
| QV3_011 | 否 | 无变化：PV3_005, PV3_006, PV3_001, PV3_003 | allowed_path_ids 无变化 | TV3_025 不再进入 final used IDs | 中 | ID 改善但回答有轻度操作化措辞 |
| QV3_012 | 否 | 无变化：PV3_006, PV3_002, PV3_008, PV3_009 | allowed_path_ids 无变化 | used IDs 接近基线 | 低 | topic hints 含证据追溯但 gate 未误触发 |
| QV3_013 | 否 | 无变化：PV3_006, PV3_009, PV3_008, PV3_002 | allowed_path_ids 无变化 | used IDs 从 TV3_049/TV3_050 转向 PV3_006/PV3_009/TV3_065 | 中 | 非 gate 题；需观察复合胁迫证据范围 |
| QV3_014 | 是 | 收窄：PV3_010, PV3_009, PV3_006, PV3_003 -> PV3_010 | 收窄：只保留 PV3_010；allowed triples 收窄到 TV3_066/069/070/071/072 | TV3_025 移除；新增 PV3_010/TV3_066/TV3_069 | 低到中 | gate 达到目标，但回答有“较低水平”偏操作化措辞 |
| QV3_015 | 是 | 收窄：PV3_003, PV3_010, PV3_006, PV3_009 -> PV3_010, PV3_009 | 收窄：移除 PV3_003/PV3_006，保留 PV3_009/PV3_010 | 新增 PV3_009，保留 traceability 主线 | 低到中 | 变化符合多指标题语境，但需观察 PV3_009 是否过度主导 |

## 4. 过度过滤风险

未发现非 gate 题过度过滤。

`QV3_001` 至 `QV3_013` 的 final paths 和 allowed_path_ids 与 gate 前基线一致，说明 gate 没有误压普通水质机理题、投喂调整题、风险预警题或多因素综合分析题。

gate 题中：

- `QV3_014` 被强收窄到 `PV3_010`，这是预期行为。
- `QV3_015` 保留 `PV3_010` 和 `PV3_009`，没有被压到只剩抽象 traceability path，当前不过度空泛。

## 5. topic leakage 残留

`QV3_014`：

- `PV3_009` 未回流到 final used IDs。
- `TV3_049` 未回流到 final used IDs。
- `TV3_025` 未回流到 final used IDs。
- `TV3_066/TV3_069` 仍进入 final answer，作为证据边界和人工复核背景使用，当前可接受但需观察。

其他题：

- `QV3_012`、`QV3_013` 仍有 `多因素复合胁迫` 和 `证据追溯` topic hints，但 gate 未触发；它们仍按原多因素题 retrieval 范围运行。
- `QV3_015` 合理保留 `PV3_009`，因为题目本身是“多指标轻度异常”证据层级题。

## 6. 回答空泛化风险

未发现大面积空泛化。

`QV3_014` 和 `QV3_015` 均仍给出可读的证据边界说明。`QV3_014` 明确说明 `PV3_010` 是方法边界，不是低溶氧投喂机制的直接支持；`QV3_015` 区分了直接证据、间接证据和专家复核。

残留问题是部分回答仍偏建议化，而不是空泛化。

## 7. 非 evidence_traceability 题误伤风险

未发现非 evidence_traceability 题被 gate 明显误伤。

依据：

- `QV3_001` 至 `QV3_013` 均 `gate_applied=否`。
- 这些题的 final paths 与 gate 前基线一致。
- 这些题的 allowed_path_ids 与 gate 前基线一致。

部分 final used IDs 发生变化，但更可能来自 API 生成波动和 microfix-v3 prompt 影响，不是 retrieval/rerank gate 误触发。

## 8. 结论

question-15 范围内未发现 `--evidence-traceability-gate-v3-1` 对非 evidence_traceability 题造成明显 retrieval/rerank 副作用。

`QV3_014` 的证据范围继续受控，但 final answer 出现“保持较低水平的食物投放”这类偏操作化措辞，应在下一轮 sanity 中重点观察。

本结论不代表统计显著，不代表 gate 完全解决问题，也不能外推为真实生产自动控制能力。
