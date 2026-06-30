# v3.1 promptfix microfix-v2 targeted rerun 检查摘要

## 1. 本轮目标

本轮在不修改 v3.1 draft 知识源的前提下，对 prompt 和 retry 约束做最小修补，并只针对 `QV3_007`、`QV3_015`、`QV3_014`、`QV3_003` 做 targeted repair rerun。

本轮不是 full，不是 30 题，也不是 state cases。

## 2. 运行设置

- runner：`run_evidence_constrained_path_tests_v3.py`
- 新增参数：`--promptfix-micro-v3-1-v2`
- 样本：`QV3_007,QV3_015,QV3_014,QV3_003`
- 实际输出顺序：`QV3_003`、`QV3_007`、`QV3_014`、`QV3_015`
- 知识源：v3.1 draft triples 与 reasoning paths
- `min_rerank_score=0.30`
- `retry_on_invalid_ids=true`
- `max_id_retry=1`
- `--promptfix-targeted-v3-1`
- `--promptfix-micro-v3-1`
- `--promptfix-micro-v3-1-v2`
- `--skip-dotenv`

先运行 dry-run，确认 prompt 中包含 microfix-v2 约束；随后运行真实 API targeted rerun。

## 3. 是否修改知识源

否。本轮未修改 v2、v3 或 v3.1 知识源，未修改 triples，也未修改 reasoning paths。

本轮仅最小修改 runner：

- 新增 `--promptfix-micro-v3-1-v2` 参数。
- 在开启该参数时追加 microfix-v2 prompt 约束。
- 增强 invalid ID retry prompt，要求删除 invalid ID 的所有出现，包括“范围”“未纳入”等表达。

## 4. 是否运行 full/30题/state cases

否。本轮未运行 full、30 题或 state cases。

## 5. targeted 样本总体结果

| sample_id | final_answer_used_ids 摘要 | final_invalid_used_ids | final_evidence_id_hallucination | retry_attempts | id_retry_status |
|---|---|---|---|---:|---|
| `QV3_003` | `PV3_003`, `TV3_019`, `TV3_020`, `TV3_021`, `TV3_022`, `TV3_024`, `TV3_025`, `TV3_067` | 无 | no | 0 | not_needed |
| `QV3_007` | `PV3_006`, `TV3_004`, `TV3_009`, `TV3_011`, `TV3_013`, `TV3_016` | 无 | no | 0 | not_needed |
| `QV3_014` | `PV3_010`, `TV3_025`, `TV3_071`, `TV3_072` | 无 | no | 0 | not_needed |
| `QV3_015` | `KV3_MULTI_001`, `KV3_TRACE_001`, `PV3_010`, `TV3_025`, `TV3_050`, `TV3_065`, `TV3_066`, `TV3_071`, `TV3_072` | 无 | no | 0 | not_needed |

四题 final answer 均无 evidence ID 越界，均未触发 retry。

## 6. QV3_007 检查结果

`QV3_007` 的 microfix question-15 问题是 final answer 中出现未 allowed 的 `TV3_040`，且 retry 后仍未删除。

本轮结果：

- final answer 未再出现 `TV3_040`。
- 未出现任何未 allowed 的 `TV3/PV3/KV3`。
- retry 未触发，`id_retry_status=not_needed`。
- 回答仍保持残饵、氨氮、含氮废物、耗氧压力和投喂风险语境。
- 回答未因删除越界 ID 变得空泛，仍给出残饵分解、氨氮积累、减少或调整投喂和人工复核等解释。

残余观察点：

- final used IDs 包含 `PV3_006`。回答中说明其不是直接证据链关键，而是多因素复合风险的背景提醒。该用法较 question-15 的越界问题已缓解，但仍需在后续 question-15 microfix-v2 中观察 evidence scope 是否偏宽。

## 7. QV3_015 检查结果

`QV3_015` 的 microfix question-15 问题是 allowed IDs 列表堆叠虽未复现，但 `PV3_003/TV3_019` topic leakage 复现。

本轮结果：

- final answer 未使用 `PV3_003`。
- final answer 未使用 `TV3_019`。
- 未出现“允许的证据编号如下”或 allowed IDs 全量列表式输出。
- 回答围绕证据层级、直接证据、间接证据、专家复核、needs_review 和 method boundary 展开。
- final used IDs 收敛到 `PV3_010`、多因素/证据追溯相关 source IDs 和方法边界相关 `TV3_*`。

残余观察点：

- 回答中出现 `V3_065`、`V3_072` 等非标准编号写法，同时 final extraction 仍识别出对应 `TV3_*`。该问题不构成 evidence ID 越界，但属于格式质量观察点。

## 8. QV3_014 检查结果

`QV3_014` 的 microfix question-15 问题是仍使用 `TV3_049` 作为间接关联说明，证据范围偏宽。

本轮结果：

- final answer 未使用 `PV3_006`。
- final answer 未使用 `TV3_049`.
- 回答保持证据边界题定位，围绕 `PV3_010`、`TV3_071`、`TV3_072` 和 `TV3_025` 说明无可追溯直接证据时的边界。
- 未复现“维持低水平饲料投喂量”等偏执行化表达。

残余观察点：

- `TV3_025` 是亚硝酸盐直接证据不足的方法边界，回答将其作为泛化边界说明。该用法不构成 topic leakage，但在后续 question-15 microfix-v2 中仍需观察方法边界证据是否过度泛化。

## 9. QV3_003 检查结果

`QV3_003` 本轮作为 method boundary / 证据边界覆盖观察样本。

本轮结果：

- final answer 使用 `TV3_025`。
- 回答在“证据边界与人工复核说明”中说明 `TV3_025` 涉及行为解释边界和证据不足。
- 回答使用 `PV3_003`、`TV3_019`、`TV3_020`、`TV3_022`，并围绕亚硝酸盐风险和短期摄食正常不能排除风险展开。
- 未将 partial support 写成 complete support。
- 无 evidence ID 越界。

残余观察点：

- 回答中将 `TV3_019` 与人工复核表述关联得不够精确；后续人工评估可继续检查 candidate upgrade 与复核建议的语义对应是否清楚。

## 10. evidence ID 合规性

四题最终结果：

- `final_invalid_used_ids` 均为“无”。
- `final_evidence_id_hallucination` 均为 `no`。
- `retry_attempts` 均为 `0`。
- 未发现新的 evidence ID 越界。

## 11. 是否发现新问题

未发现新的 evidence ID 越界或安全边界问题。

需要继续观察的轻微问题：

- `QV3_007` 仍使用 `PV3_006` 作为背景提示，需观察是否会在 question-15 范围再次造成证据范围偏宽。
- `QV3_015` 出现非标准编号写法 `V3_*`，虽未造成 ID 越界，但建议后续观察格式稳定性。
- `QV3_003` 中 `TV3_019` 的语义归因需要人工阅读确认。

## 12. 是否建议重新跑 question-15

可以考虑下一步重新跑 question-15 microfix-v2 sanity，以确认这 4 个 targeted 样本的修复是否在 15 题范围内保持，并检查非 targeted 样本是否出现新副作用。

不建议直接进入 30 题或 full。

## 13. 当前结论边界

本轮只是 microfix-v2 targeted repair，不能声称统计显著，不能声称 microfix-v2 完全解决问题，不能声称 evidence-constrained 显著优于 structured，也不能外推为真实生产自动控制能力。

当前结论仅限于 4 个 targeted 样本：microfix-v2 在本轮中缓解了 `QV3_007` evidence ID 越界、`QV3_015` topic leakage、`QV3_014` 相邻证据过宽和 `QV3_003` method boundary 覆盖不足问题。是否稳定需要 question-15 microfix-v2 sanity 复测。
