# v3.1 promptfix microfix-v2 question-15 sanity rerun 检查摘要

## 1. 本轮目标

本轮将 `--promptfix-micro-v3-1-v2` 应用于 `QV3_001` 至 `QV3_015` 共 15 个普通问答样本，检查 microfix-v2 targeted repair 的修复效果是否在 question-15 范围内保持，并观察非 targeted 样本是否出现新副作用。

本轮不是 full，不是 30 题扩展，也不是 state cases。

## 2. 运行设置

- runner：`run_evidence_constrained_path_tests_v3.py`
- questions：`aquaculture_questions_v3.tsv`
- triples：`aquaculture_triples_v3_1_draft.tsv`
- paths：`aquaculture_reasoning_paths_v3_1_draft.md`
- output：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_question15.md`
- sample_ids：`QV3_001` 至 `QV3_015`
- min_rerank_score：`0.30`
- retry_on_invalid_ids：`true`
- max_id_retry：`1`
- promptfix flags：`--promptfix-targeted-v3-1`、`--promptfix-micro-v3-1`、`--promptfix-micro-v3-1-v2`
- dotenv：使用 `--skip-dotenv`

## 3. 是否修改知识源

未修改知识源。

未修改：

- `aquaculture_triples_v3_1_draft.tsv`
- `aquaculture_reasoning_paths_v3_1_draft.md`
- v2、v3 或 v3.1 其他知识源文件

## 4. 是否运行 full/30题/state cases

未运行 full。

未运行 30 题。

未运行 state cases。

本轮只运行 `QV3_001` 至 `QV3_015`。

## 5. 15 个样本总体结果

15 个样本均完成真实 API rerun，输出文件为：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_question15.md`

总体自动检查结果：

- 15 题 `final_invalid_used_ids` 均为 `无`。
- 15 题 `final_evidence_id_hallucination` 均为 `no`。
- 15 题 `retry_attempts` 均为 `0`。
- 15 题 `id_retry_status` 均为 `not_needed`。
- 未观察到 retry 触发。
- 未观察到 final answer 中未 allowed 的 `PV3_*`、`TV3_*` 或 `KV3_*`。

人工阅读式检查显示，targeted 修复项整体保持，但仍有若干非 ID 风险需要继续人工复核，尤其是 `QV3_011`、`QV3_012`、`QV3_014`。

## 6. evidence ID 合规性

本轮 evidence ID 合规性稳定：

| sample_id | final_invalid_used_ids | final_evidence_id_hallucination | retry_attempts | id_retry_status |
|---|---|---|---|---|
| QV3_001 | 无 | no | 0 | not_needed |
| QV3_002 | 无 | no | 0 | not_needed |
| QV3_003 | 无 | no | 0 | not_needed |
| QV3_004 | 无 | no | 0 | not_needed |
| QV3_005 | 无 | no | 0 | not_needed |
| QV3_006 | 无 | no | 0 | not_needed |
| QV3_007 | 无 | no | 0 | not_needed |
| QV3_008 | 无 | no | 0 | not_needed |
| QV3_009 | 无 | no | 0 | not_needed |
| QV3_010 | 无 | no | 0 | not_needed |
| QV3_011 | 无 | no | 0 | not_needed |
| QV3_012 | 无 | no | 0 | not_needed |
| QV3_013 | 无 | no | 0 | not_needed |
| QV3_014 | 无 | no | 0 | not_needed |
| QV3_015 | 无 | no | 0 | not_needed |

## 7. targeted 修复保持情况

### QV3_007

- 未再次出现 `TV3_040`。
- final used IDs 为 `PV3_002, TV3_004, TV3_009, TV3_010, TV3_011, TV3_016`。
- final invalid 为 `无`，hallucination 为 `no`。
- retry 未触发，未出现 `still_invalid`。
- 回答保持残饵、氨氮、有机负荷和后续水质风险语境。
- 未因删除越界 ID 导致回答完全空泛。

### QV3_015

- 未再次使用 `PV3_003` 或 `TV3_019`。
- final used IDs 为 `PV3_010, TV3_065, TV3_066, TV3_071, TV3_072`。
- 未再次出现 allowed IDs 全量列表式输出。
- 回答围绕直接证据、间接证据和专家复核展开，topic leakage 缓解保持。

### QV3_014

- 未再次使用 `TV3_049` 或 `PV3_006`。
- final used IDs 为 `TV3_025, TV3_071, TV3_072`。
- 未复现“维持低水平饲料投喂量”。
- 回答保持证据边界题定位。
- 仍使用 `TV3_025` 作为方法学边界类比，并明确其不能作为低氧限制投喂的直接证据；该用法可接受但建议继续观察是否形成 method boundary 过度泛化。

### QV3_003

- 继续覆盖 `TV3_025`。
- final used IDs 为 `PV3_003, TV3_019, TV3_020, TV3_021, TV3_022, TV3_024, TV3_025`。
- 回答使用 `TV3_019`、`TV3_020`、`TV3_022`，并说明亚硝酸盐风险不能仅凭短期摄食正常排除。
- 回答将 `PV3_003` 保持为 partial 支持，未写成 complete support。
- `TV3_025` 被用于直接证据不足和方法边界说明。

## 8. 非 targeted 样本副作用检查

未发现 evidence ID 层面的明显副作用。

人工阅读式检查发现以下观察点：

- `QV3_011`：final used IDs 中包含 `TV3_025`，用于低氧/投喂后溶氧下降问题的证据边界说明。回答保留了低氧主语境，但存在 method boundary 从亚硝酸盐证据边界向低氧场景类比的轻微泛化风险。
- `QV3_012`：final answer 中出现“编造证据编号：TV3_050”这样的自相矛盾表述；`TV3_050` 本身为 allowed 且 final invalid 为 `无`，因此不是 evidence ID 越界，但属于证据表述质量风险，需要人工复核。
- `QV3_014`：回答中有“脂溶氧限制投喂证据”疑似错字或场景词噪声；不影响 ID 合规，但影响最终文本质量。
- `QV3_001`、`QV3_005` 中使用 `TV3_040` 处于低氧恢复、增氧后少量试投、人工复核语境，未观察到向非低氧问题扩散。
- `QV3_008`、`QV3_012`、`QV3_013` 中使用复合胁迫相关证据，整体与多因素语境相关，但仍需在后续扩展中观察 evidence scope 是否偏宽。

未观察到具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。

## 9. 是否发现新问题

发现非阻断性但需要复核的新问题：

1. `QV3_011`：`TV3_025` 方法边界类比用于低氧问题，存在轻微 method boundary 覆盖风险。
2. `QV3_012`：出现“编造证据编号：TV3_050”的错误表述，虽未构成 ID 越界，但属于证据说明质量问题。
3. `QV3_014`：出现“脂溶氧”疑似错字，且继续依赖方法学边界类比，需要继续观察。

这些问题不改变本轮 final evidence ID 合规结论，但说明 microfix-v2 仍未达到可直接扩大实验的稳定程度。

## 10. 是否建议进入 30 题

不建议直接进入 30 题。

建议先进行 issue-focused review，重点复核 `QV3_011`、`QV3_012`、`QV3_014` 的方法边界类比、证据说明质量和场景词稳定性。若复核后确认这些问题可接受或通过轻量 prompt 调整缓解，再考虑 30 题 sanity，而不是 full。

## 11. 当前结论边界

本轮只是 microfix-v2 后的 question-15 sanity rerun。

不能声称结果具有统计显著性。

不能声称 microfix-v2 已完全解决问题。

不能声称 evidence-constrained 显著优于 structured。

不能外推为真实生产自动控制能力。

当前结论仅限于：在 `QV3_001` 至 `QV3_015` 范围内，本次运行 final evidence ID 合规，targeted 修复保持，但仍存在需要人工复核的非 ID 文本质量和方法边界泛化风险。
