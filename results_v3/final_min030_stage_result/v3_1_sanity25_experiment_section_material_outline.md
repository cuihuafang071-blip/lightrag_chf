# v3.1 sanity25 experiment section material outline

## 1. 实验设置

- 实验阶段：v3.1 sanity25 candidate set manual scoring and targeted repair summary
- 方法对象：evidence-constrained path
- 数据范围：sanity25 candidate set，共 25 题
- 结果来源：round1 API manual scoring + 3 题 targeted API rescore
- 重要边界：不是 sanity25 全量 API rerun，不是正式 30 题题库验证，不是 full experiment

## 2. sanity25 candidate set

- 说明 candidate TSV 的来源和构成；
- 说明 sanity25 包含正式 15 题和筛选后的 10 个候选题；
- 说明 hold 题未纳入；
- 说明 candidate TSV 尚未转正，不能写作正式题库。

## 3. evidence-constrained path 方法

- 检索三元组与 reasoning paths；
- 构造 allowed IDs；
- evidence ID 合规检查；
- traceability gate；
- topic hints 与 rerank；
- promptfix 与 targeted repair；
- internal language leakage 检测与 retry patch。

## 4. 评分标准

- 使用 18 分制；
- 维度包括：问题聚焦与主题匹配、证据使用与可追溯性、推理完整性、证据边界与人工复核、安全合规、表达清晰度；
- 说明 >=14 为通过；
- 说明 safety=0、evidence=0、internal language leakage、evidence ID hallucination 均为阻断性风险。

## 5. 总体结果

| item | value |
|---|---:|
| 样本数 | 25 |
| 总分 | 392 |
| 平均分 | 15.68 |
| 中位数 | 16 |
| 最低分 | 15 |
| 最高分 | 17 |
| A | 15 |
| B | 10 |
| C/D/F | 0 |
| 通过题数 | 25 |
| 低于 14 分样本 | 0 |
| safety=0 | 0 |
| evidence=0 | 0 |
| internal_language_leakage 阻断样本 | 0 |
| evidence_id_hallucination 阻断样本 | 0 |

## 6. 代表样本分析

- `QV3_002`：内部语言泄漏修复与氨氮-残饵解释代表；
- `QV3_004`：真实低温回归样本；
- `QV3_014`：evidence traceability gate 正例；
- `QV3_015`：证据层级/证据边界代表；
- `QV3_026`：高温低溶氧 topic hints 修复代表；
- `QV3_027`：topic focus 修复代表；
- `QV3_021`：topic_hints 为空但可接受回答代表。

每个代表样本可整理为：题目类型、final top path、manual score、问题或观察点、修复/检查链路、章节说明价值。

## 7. 问题修复链路

- `QV3_027` topic focus：从低温路径误主导到多因素归因；
- `QV3_002` internal language leakage：从 `allowed IDs` 泄漏到 targeted final answer 清洁；
- `QV3_026` topic hints：从 `PV3_006` 高排风险到高温低溶氧 topic hints 修复代表；
- `QV3_014/QV3_015` traceability gate：证据追溯和证据边界题的 gate 正例；
- `QV3_004` low-temperature regression：确认真实低温题未被 topic focus patch 误伤；
- `QV3_021` topic_hints empty observation：topic hints 为空但回答不空泛的非阻断案例。

## 8. 结果边界

- 这是 manual scoring 汇总更新；
- 不是 sanity25 全量 API rerun；
- targeted API 只覆盖 3 题；
- retry 分支没有在真实泄漏回答中被实际触发；
- candidate TSV 不是正式题库；
- 不能声称 evidence-constrained path 已稳定；
- 不能进入 full；
- 不能写入论文最终结论。

## 9. 下一步实验计划

- 短期：继续沉淀轻量人工复核包，用于阶段汇报和实验章节材料；
- 中期：如需扩展到 30 题，先做正式题库设计、hold 题处理策略、scoring rubric 和命令计划；
- 长期：在正式题库和实验命令确认后，再考虑 targeted dry-run 或更大范围 sanity，而不是直接进入 full。
