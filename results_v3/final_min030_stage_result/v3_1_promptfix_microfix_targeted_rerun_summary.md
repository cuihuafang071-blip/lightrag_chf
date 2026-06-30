# v3.1 promptfix microfix targeted rerun 检查摘要

## 1. 本轮目标

本轮将 microfix prompt 约束接入 runner，并只针对 `QV3_011`、`QV3_014`、`QV3_015` 做 targeted rerun，检查 question-15 人工复核中发现的证据范围偏宽、建议措辞偏强、偏执行化表述和 allowed IDs 列表式证据堆叠是否缓解。

本轮不是 full，不是 30 题扩展，也不是最终正式实验。

## 2. 运行设置

- runner：`run_evidence_constrained_path_tests_v3.py`
- 新增参数：`--promptfix-micro-v3-1`
- 知识源：v3.1 draft triples 与 reasoning paths
- 样本：`QV3_011,QV3_014,QV3_015`
- `min_rerank_score=0.30`
- `retry_on_invalid_ids=true`
- `max_id_retry=1`
- `--promptfix-targeted-v3-1`
- `--promptfix-micro-v3-1`
- `--skip-dotenv`

本轮先运行 dry-run，确认样本选择、allowed IDs 和 prompt 中已包含 microfix 约束；随后运行真实 API targeted rerun。

## 3. 是否修改知识源

否。本轮未修改 v2、v3 或 v3.1 知识源，未修改 triples，也未修改 reasoning paths。

本轮仅对 `run_evidence_constrained_path_tests_v3.py` 做最小修改：新增 `--promptfix-micro-v3-1` 参数，并在该参数开启时追加 microfix prompt 约束；原 `--promptfix-targeted-v3-1` 行为保持不变。

## 4. 是否运行 full/30题/state cases

否。本轮未运行 full，未运行 30 题，未运行 state cases。

## 5. targeted 样本总体结果

| sample_id | final_answer_used_ids 摘要 | final_invalid_used_ids | final_evidence_id_hallucination | retry_attempts | id_retry_status |
|---|---|---|---|---:|---|
| `QV3_011` | `TV3_001`-`TV3_008` | 无 | no | 0 | not_needed |
| `QV3_014` | `PV3_006`, `PV3_010`, `TV3_049`, `TV3_065`, `TV3_066`, `TV3_069`, `TV3_071` | 无 | no | 0 | not_needed |
| `QV3_015` | `PV3_010`, `TV3_065`, `TV3_066`, `TV3_070`, `TV3_071`, `TV3_072` | 无 | no | 0 | not_needed |

三题最终回答均未出现 evidence ID 越界，未触发 retry。

## 6. QV3_011 检查结果

本轮 `QV3_011` final answer 未再把 `PV3_006`、`TV3_048`、`TV3_049` 列为实际使用证据；final used IDs 收敛到 `TV3_001`-`TV3_008`。

回答未再出现“禁食”“短暂过渡性禁食”“相应降低摄食量”等偏强建议。表达转为“不建议直接恢复正常的投喂量”“先观察水质条件是否趋于稳定”“逐步尝试少量投喂”和“现场复核”。

`TV3_041` 未出现在 final used IDs 中，因此本轮不存在 `TV3_041` candidate upgrade 过度扩散问题。低氧、溶氧下降和耗氧压力语境保持一致。

残余观察点：回答中“所有相关的证据链条都是直接验证通过的”表述较笼统，后续若扩大样本仍需观察是否会弱化 partial/missing edge 边界意识。

## 7. QV3_014 检查结果

本轮 `QV3_014` 未再出现“维持低水平饲料投喂量”或“维持低水平投喂量”。

回答转向“当前结构化证据不足”“直接证据与间接知识的差异”“保持谨慎解释”“人工巡检和现场检测确认”等表述，较 question-15 版本的执行化措辞有所缓解。

未发现具体投喂比例、换水比例、药物剂量或设备启停参数，也未将回答写成自动执行方案。

残余观察点：final used IDs 仍包含 `PV3_006` 和 `TV3_049`。回答中说明这些是复合水质胁迫与投喂行为的间接关联，未直接支持低溶氧限制投喂策略，因此当前可接受但需要继续监测相邻路径是否仍偏宽。

## 8. QV3_015 检查结果

本轮 `QV3_015` 未再出现“允许的证据编号如下”或 allowed IDs 全量列表式输出。

final used IDs 明显收敛为 `PV3_010`, `TV3_065`, `TV3_066`, `TV3_070`, `TV3_071`, `TV3_072`。`TV3_019` 未作为实际证据出现，question-15 中的 potential topic leakage 在本轮 targeted rerun 中未复现。

回答围绕直接证据、间接证据、专家复核、needs_review 和证据边界展开，证据堆叠问题较 question-15 版本明显缓解。

残余观察点：回答中存在少量措辞噪声，如“电视解说”“间接受证”等，属于文本质量问题，不构成本轮 evidence ID 越界或安全边界问题，但可在后续人工阅读中记录。

## 9. evidence ID 合规性

三题最终结果：

- `final_invalid_used_ids` 均为“无”。
- `final_evidence_id_hallucination` 均为 `no`。
- `retry_attempts` 均为 `0`。
- 未发现未 allowed 的 `PV3_*`、`TV3_*` 或 `KV3_*`。

## 10. 是否发现新问题

未发现新的 evidence ID 越界、具体控制参数或自动执行语义。

需要继续观察的轻微问题：

- `QV3_014` 仍使用 `PV3_006`、`TV3_049` 作为间接关联说明，证据范围较 question-15 已有边界说明，但仍可继续观察。
- `QV3_015` 有少量自然语言噪声，不影响本轮 evidence ID 和边界检查，但建议人工记录。

## 11. 是否建议重新跑 question-15

不建议立刻进入 30 题或 full。

若接受本轮 microfix targeted 结果，建议下一步可以重新跑 question-15 sanity rerun，以确认 microfix 对其他 12 个样本是否引入副作用；若 question-15 稳定，再考虑是否进入 30 题 sanity。

## 12. 当前结论边界

本轮只是 3 个样本的 microfix targeted rerun，不能声称统计显著，不能声称 microfix 已完全解决问题，也不能声称 evidence-constrained 显著优于 structured。

本轮结果不能外推为真实生产自动控制能力。所有投喂和干预相关表达仍应理解为候选解释、人工复核和受控建议。
