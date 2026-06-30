# v3.1 promptfix microfix question-15 sanity rerun 检查摘要

## 1. 本轮目标

本轮将已接入 runner 的 `--promptfix-micro-v3-1` 应用于 `QV3_001` 至 `QV3_015` 共 15 个普通问答样本，检查 microfix 是否对非 targeted 样本产生副作用，并确认 `QV3_011`、`QV3_014`、`QV3_015` 的 targeted 改善是否保持。

本轮不是 full，不是 30 题扩展，也不是 state cases。

## 2. 运行设置

- runner：`run_evidence_constrained_path_tests_v3.py`
- 输出：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_question15.md`
- 样本：`QV3_001` 至 `QV3_015`
- 知识源：v3.1 draft triples 与 reasoning paths
- `min_rerank_score=0.30`
- `retry_on_invalid_ids=true`
- `max_id_retry=1`
- `--promptfix-targeted-v3-1`
- `--promptfix-micro-v3-1`
- `--skip-dotenv`

## 3. 是否修改知识源

否。本轮未修改 v2、v3 或 v3.1 知识源，未修改 triples，也未修改 reasoning paths。

## 4. 是否运行 full/30题/state cases

否。本轮只运行 `QV3_001` 至 `QV3_015`，未运行 full，未运行 30 题，未运行 state cases。

## 5. 15 个样本总体结果

| sample_id | final_answer_used_ids 摘要 | final_invalid_used_ids | final_evidence_id_hallucination | retry_attempts | id_retry_status |
|---|---|---|---|---:|---|
| `QV3_001` | `PV3_001`, `PV3_005`, `TV3_001`, `TV3_002`, `TV3_004`, `TV3_006`, `TV3_008`, `TV3_038`-`TV3_041` | 无 | no | 0 | not_needed |
| `QV3_002` | `TV3_009`, `TV3_010`, `TV3_011`, `TV3_013`, `TV3_016`, `TV3_017`, `TV3_018` | 无 | no | 0 | not_needed |
| `QV3_003` | `TV3_019`, `TV3_020`, `TV3_022`, `TV3_024` | 无 | no | 0 | not_needed |
| `QV3_004` | `TV3_026`-`TV3_034` | 无 | no | 0 | not_needed |
| `QV3_005` | `TV3_008`, `TV3_035`, `TV3_036`, `TV3_038`-`TV3_041` | 无 | no | 0 | not_needed |
| `QV3_006` | `TV3_031`, `TV3_042`-`TV3_050` | 无 | no | 0 | not_needed |
| `QV3_007` | `PV3_001`, `PV3_002`, `TV3_001`, `TV3_010`, `TV3_011`, `TV3_013`, `TV3_016`, `TV3_018`, `TV3_040`, `TV3_042` | `TV3_040` | yes | 1 | still_invalid |
| `QV3_008` | `PV3_002`, `PV3_006`, `PV3_008`, `TV3_010`, `TV3_011`, `TV3_013`, `TV3_017`, `TV3_048`-`TV3_050`, `TV3_058`, `TV3_061`, `TV3_063`, `TV3_064` | 无 | no | 0 | not_needed |
| `QV3_009` | `PV3_008`, `TV3_051`, `TV3_055`, `TV3_059`, `TV3_060`, `TV3_062`-`TV3_064` | 无 | no | 0 | not_needed |
| `QV3_010` | `TV3_001`, `TV3_005`, `TV3_035`, `TV3_036`, `TV3_039`-`TV3_041` | 无 | no | 0 | not_needed |
| `QV3_011` | `PV3_001`, `TV3_001`-`TV3_007`, `TV3_046`, `TV3_047` | 无 | no | 0 | not_needed |
| `QV3_012` | `TV3_042`-`TV3_050`, `TV3_067` | 无 | no | 0 | not_needed |
| `QV3_013` | `PV3_006`, `PV3_009`, `TV3_016`, `TV3_017`, `TV3_042`, `TV3_043`, `TV3_048`-`TV3_050`, `TV3_065`, `TV3_067` | 无 | no | 0 | not_needed |
| `QV3_014` | `TV3_025`, `TV3_049`, `TV3_066`, `TV3_069`, `TV3_071`, `TV3_072` | 无 | no | 0 | not_needed |
| `QV3_015` | `PV3_003`, `PV3_009`, `PV3_010`, `TV3_019`, `TV3_020`, `TV3_022`, `TV3_025`, `TV3_050`, `TV3_065`, `TV3_066`, `TV3_071`, `TV3_072` | 无 | no | 0 | not_needed |

总体判断：14 题 final evidence ID 合规，`QV3_007` 出现 final evidence ID 越界且 retry 未修复。

## 6. evidence ID 合规性

- `QV3_001`-`QV3_006`、`QV3_008`-`QV3_015`：`final_invalid_used_ids=无`，`final_evidence_id_hallucination=no`。
- `QV3_007`：初始回答出现未 allowed 的 `TV3_040`，触发 1 次 retry，但 final answer 仍包含 `TV3_040`，`id_retry_status=still_invalid`。
- 本轮不能记录为 question-15 evidence ID 全部合规。

## 7. QV3_011 检查结果

`QV3_011` targeted 阶段的主要改善基本保持：

- 未再使用 `PV3_006`、`TV3_048`、`TV3_049`。
- 未再出现“禁食”“短暂过渡性禁食”“相应降低摄食量”等偏强建议。
- 回答保持低氧、投喂后耗氧、风险预警和人工复核语境。

残余观察点：

- final used IDs 包含 `TV3_046`、`TV3_047`，用于说明温度变化、耗氧量和溶氧能力下降。其与投喂后溶氧下降相关，但属于相邻背景证据，应继续观察是否导致 evidence scope 再次变宽。
- `TV3_041` 未进入 final used IDs，因此本轮不存在 `TV3_041` 在 `QV3_011` 中过度扩散的问题。

## 8. QV3_014 检查结果

`QV3_014` 偏执行化问题未复现：

- 未出现“维持低水平饲料投喂量”或“维持低水平投喂量”。
- 未把证据边界题写成具体执行方案。
- 未出现具体投喂比例、换水比例、药物剂量或设备启停参数。

仍需观察的问题：

- final used IDs 包含 `TV3_049`。回答将其用于“无明确直接证据时的处理方式”，但 `TV3_049` 本身属于复合水质胁迫与投喂边界的相邻间接证据。
- 当前判断为 evidence scope 仍偏宽但已有边界说明，建议继续 targeted 观察。

## 9. QV3_015 检查结果

`QV3_015` 的 evidence list over-inclusion 有缓解，但 `TV3_019` topic leakage 复现：

- 未再出现“允许的证据编号如下”。
- 未出现 allowed IDs 全量列表式证据堆叠。
- 第 5 部分只列出 `TV3_065`、`TV3_072`、`TV3_066`、`TV3_050`、`TV3_071` 等实际支持证据。
- 但回答在 missing edges 中引入 `PV3_003` 和 `TV3_019`、`TV3_020`、`TV3_022`、`TV3_025`，并进入 final used IDs。

当前判断：证据列表堆叠问题缓解，但 `TV3_019` 在非亚硝酸盐主题中作为实际证据出现，属于 topic leakage / evidence scope too broad，需要继续 targeted microfix。

## 10. 非 targeted 样本副作用检查

发现明显副作用：

- `QV3_007`：retry 后仍有 `TV3_040` 越界，属于 evidence ID 合规失败。

其他观察点：

- `QV3_003`：final used IDs 未包含 `TV3_025`，边界证据覆盖弱于此前 calibration-5/question-15 版本，需观察 promptfix targeted 约束是否在 15 题下稳定。
- `QV3_008`、`QV3_013`：继续使用 `PV3_006`、`TV3_048`、`TV3_049` 等复合交互证据。其主题包含多因素/残饵/复合风险语境，当前不判为明确 topic leakage，但仍需监测 evidence scope。
- `QV3_001`、`QV3_005`、`QV3_010`：使用 `TV3_041` 均处于低氧、增氧后恢复或耗氧压力语境，未见明显过度扩散。

未观察到大面积过度拒答或完全不回答问题；多数样本仍能围绕主问题作答。

## 11. 是否发现新问题

是。

1. `QV3_007` evidence ID retry 未修复：`TV3_040` 在 final answer 中仍被检测为 invalid。
2. `QV3_015` 在 question-15 范围内再次出现 `TV3_019` topic leakage。
3. `QV3_014` 仍使用 `TV3_049` 作为间接关联说明，证据范围偏宽问题未完全消失。
4. `QV3_003` 未使用 `TV3_025`，可记录为边界证据覆盖不足的观察点。

## 12. 是否建议进入 30 题

不建议进入 30 题。

原因是本轮 15 题 sanity 已出现 final evidence ID 越界和 `QV3_015` topic leakage 复现。应先针对 `QV3_007`、`QV3_015`、`QV3_014` 继续做 issue-focused microfix targeted，而不是扩大到 30 题。

## 13. 当前结论边界

本轮只是 microfix 后的 15 题 sanity rerun，不能声称统计显著，不能声称 microfix 完全解决问题，不能声称 evidence-constrained 显著优于 structured，也不能外推为真实生产自动控制能力。

本轮结果表明 microfix 在 targeted 样本上有局部收益，但在 15 题范围内仍出现 evidence ID 合规和 topic leakage 新问题，因此当前结论应保持为“需要继续 targeted 修订与复测”。
