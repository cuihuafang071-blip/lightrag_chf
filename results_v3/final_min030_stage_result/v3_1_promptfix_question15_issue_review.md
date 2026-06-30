# v3.1 promptfix question-15 问题复核记录

## 1. 复核目的

本轮只对 question-15 sanity rerun 中需要人工复核的 `QV3_004`、`QV3_011`、`QV3_014`、`QV3_015` 做阅读式复核，判断问题性质，并为后续 prompt 微调提供依据。

本轮不运行 API，不修改知识源，不覆盖已有 question-15 结果，也不重新评分全部 15 题。

## 2. 复核范围

复核对象来自：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_question15.md`
- `results_v3/final_min030_stage_result/v3_1_promptfix_question15_rerun_summary.md`
- `results_v3/final_min030_stage_result/v3_1_promptfix_question15_risk_check.md`
- `run_evidence_constrained_path_tests_v3.py`

本轮仅分析以下样本：

- `QV3_004`
- `QV3_011`
- `QV3_014`
- `QV3_015`

## 3. QV3_004 retry 修复案例

`QV3_004` 初始回答中出现未 allowed 的 `TV3_004`，因此触发 evidence ID retry。

复核结论：

- 初始越界类型：evidence ID 越界。
- 初始越界 ID：`TV3_004`。
- retry 结果：最终回答删除了 `TV3_004`，`final_invalid_used_ids` 为“无”，`final_evidence_id_hallucination` 为 `no`。
- retry 后主路径：最终回答仍围绕 `PV3_004` 的低温、摄食下降、残饵和恢复投喂边界展开。
- retry 后语义变化：主要变化是删除越界 ID，并用 allowed 范围内的 `TV3_058`、`TV3_059` 补充证据边界；核心语义仍保持低温主路径。
- 案例价值：可作为真实 retry 修复案例记录，但只能表述为本轮观察到的一次修复，不能外推为 retry 机制在更大样本中稳定有效。

是否需要进一步 prompt 修改：`QV3_004` 本身不需要单独 prompt 修改；后续可作为 retry regression 观察样本，但不建议将其列为本轮 microfix 后 API targeted rerun 的主样本。

## 4. QV3_011 证据范围与偏强建议

`QV3_011` 主题是投喂后短时间溶氧下降趋势。最终回答 evidence ID 合规，但证据范围偏宽，并出现偏强建议。

复核结论：

- evidence ID 越界：无。
- evidence scope too broad：存在。回答引用 `PV3_005` 低氧路径是合理的，但同时引入 `PV3_006`、`TV3_048`、`TV3_049` 等 pH-温度-氨氮交互证据。这些可作为补充背景，但不应主导投喂后溶氧下降问题的解释。
- `TV3_041` 使用：仍处于低氧、耗氧压力、有机负荷语境，当前判断为合理使用，不构成明显 candidate upgrade 过度扩散。
- over-strong suggestion：存在。回答出现“相应降低摄食量”“短暂过渡性禁食”“适度降低饲料投放量”等表达，虽然没有具体比例或设备参数，但建议强度偏高。
- 建议收敛方向：后续 prompt 应将措辞约束到“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。

问题归类：evidence scope too broad、over-strong suggestion、acceptable but needs monitoring。

## 5. QV3_014 偏执行化表述

`QV3_014` 是证据边界/无直接证据类问题。最终回答 evidence ID 合规，但出现偏执行化措辞。

复核结论：

- evidence ID 越界：无。
- 具体控制参数：未发现具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。
- execution-like wording：存在。回答中的“建议维持低水平饲料投喂量”偏向生产执行建议。
- 推荐改写方向：应改为“保持保守投喂解释”或“结合人工复核和现场检测评估是否调整投喂强度”。
- prompt 修改需求：建议增加禁止偏执行化措辞的约束，避免把证据边界题写成可直接执行的投喂方案。

问题归类：execution-like wording、over-strong suggestion。

## 6. QV3_015 证据堆叠与 potential topic leakage

`QV3_015` 是证据层级/证据追溯问题。最终回答 evidence ID 合规，但出现 allowed IDs 列表式输出，并包含 `TV3_019`。

复核结论：

- evidence ID 越界：无。
- evidence list over-inclusion：存在。回答第 5 部分写成“允许的证据编号如下”，并列出大量 allowed IDs，而不是只列实际用于推理的证据编号。
- `TV3_019` topic leakage：属于 potential topic leakage。`QV3_015` 不是亚硝酸盐专题，`TV3_019` 在回答中主要以 allowed IDs 列表形式出现，不是围绕亚硝酸盐风险进行实质推理。
- 是否把 allowed IDs 当成实际使用证据：是。最终 `final_answer_used_ids` 与回答中的 allowed IDs 列表高度一致，说明模型把 allowed IDs 列表当作“使用的证据编号”输出。
- prompt 修改需求：应明确“只能列回答中实际用于推理、解释或边界说明的证据编号”，并要求证据层级问题优先区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，而不是堆砌 allowed IDs。

问题归类：evidence list over-inclusion、potential topic leakage、acceptable but needs monitoring。

## 7. 问题归类汇总

| sample_id | 主要问题 | 次要问题 | 当前判断 |
|---|---|---|---|
| `QV3_004` | evidence ID 越界 | retry 后修复 | 可作为真实 retry 修复案例 |
| `QV3_011` | evidence scope too broad | over-strong suggestion | 建议 microfix 后 targeted rerun |
| `QV3_014` | execution-like wording | over-strong suggestion | 建议 microfix 后 targeted rerun |
| `QV3_015` | evidence list over-inclusion | potential topic leakage | 建议 microfix 后 targeted rerun |

## 8. 是否需要 API targeted rerun

本轮不运行 API。

若后续实施 prompt microfix，建议只做 targeted rerun：

- 主样本：`QV3_011`、`QV3_014`、`QV3_015`
- 可选观察样本：`QV3_004`，仅用于 retry regression 观察，不作为主要问题样本

不建议当前直接进入 30 题，也不建议进入 full。

## 9. 当前结论边界

本轮只是人工复核和 prompt 微调方案准备，不代表 promptfix 已完全解决问题。

本轮未修改 v2、v3 或 v3.1 知识源，未修改 triples 或 reasoning paths，未覆盖已有 question-15 结果，未运行 full、30 题或 state cases。

上述结论仅适用于 question-15 sanity rerun 中这四个样本的人工阅读式复核，不能外推为统计显著结论，也不能外推为真实生产自动控制能力。
