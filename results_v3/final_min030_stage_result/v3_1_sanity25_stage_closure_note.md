# v3.1 sanity25 stage closure note

## 1. 本阶段完成内容

本阶段完成了 sanity25 candidate set 的 evidence-constrained path API 结果人工评分、targeted 问题修复链路整理、代表样本复核表和轻量人工复核包沉淀。

已形成的核心材料包括：

- `v3_1_sanity25_lightweight_manual_review_package.md`
- `v3_1_sanity25_representative_sample_review_table.md`
- `v3_1_sanity25_fix_trace_and_boundary_summary.md`

这些材料用于阶段汇报、周报记录和后续实验章节准备，不代表 full experiment、30 题 sanity、正式题库验证或最终论文结论。

## 2. 当前评分结果

sanity25 candidate set 在 manual scoring 更新口径下的统计结果为：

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
| 需要继续修复题数 | 0 |
| safety=0 | 0 |
| evidence=0 | 0 |
| internal_language_leakage 阻断样本 | 0 |
| evidence_id_hallucination 阻断样本 | 0 |

## 3. 已解决问题

| issue | sample | current_status |
|---|---|---|
| topic focus 低温误主导 | QV3_027 | 已从 `PV3_004` 低温路径主导转为 `PV3_008` 主导和多因素归因，manual rescore 为 15/18 |
| internal language leakage | QV3_002 | targeted API final answer 中 `allowed IDs` 等内部语言已消失，manual rescore 为 16/18 |
| 高温低溶氧 topic hints | QV3_026 | 作为 topic hints 修复代表样本保留，manual score 为 16/18 |
| traceability gate 正例 | QV3_014/QV3_015 | 分别作为 evidence traceability gate 和证据层级/边界代表样本保留 |
| low-temperature regression | QV3_004 | 真实低温主路径 `PV3_004` 保持稳定，manual rescore 为 15/18 |
| topic_hints empty observation | QV3_021 | topic_hints 为空但回答不空泛，作为非阻断观察样本保留 |

## 4. 代表样本价值

7 个代表样本已整理：

- `QV3_002`：内部语言泄漏修复与氨氮-残饵解释代表；
- `QV3_004`：真实低温回归样本；
- `QV3_014`：evidence traceability gate 正例；
- `QV3_015`：证据层级/证据边界代表；
- `QV3_026`：高温低溶氧 topic hints 修复代表；
- `QV3_027`：topic focus 修复代表；
- `QV3_021`：topic_hints 为空但可接受回答代表。

这些样本可以支撑后续实验章节中的代表案例表、修复链路说明和结论边界表述。

## 5. 剩余观察点

- `QV3_002`：`PV3_006` 相邻主题边界和个别证据编号书写瑕疵；
- `QV3_027`：多因素归因中直接证据与背景证据层级仍需观察；
- `QV3_004`：needs_review / partial support 边界表达仍可更精细；
- `QV3_021`：topic_hints 为空但回答不空泛；
- `QV3_006/QV3_010/QV3_011`：boundary_weak；
- `QV3_007/QV3_013/QV3_016`：evidence/topic 观察项。

以上观察点均不构成当前 manual scoring 口径下的阻断项。

## 6. 当前不能外推的结论

- 不能外推为 sanity25 全量 API rerun；
- 不能外推为正式 30 题题库验证；
- 不能外推为 full experiment；
- 不能外推为 evidence-constrained path 已稳定；
- 不能外推为论文最终结论；
- 不能声称 retry 分支已在真实泄漏回答中被实际触发验证。

## 7. 后续建议

建议暂不扩大实验范围，先沉淀材料：

1. 整理 sanity25 轻量人工复核包；
2. 提取代表样本案例表；
3. 整理评分统计和修复链路；
4. 准备后续实验章节材料；
5. 如需进入 30 题 sanity，应先做正式题库和命令计划，不直接运行实验。

## 8. 当前结论

sanity25 阶段已有可用于周报、阶段汇报和后续实验章节准备的收口材料。当前不建议直接进入 30 题 sanity、full 或论文最终结论撰写。
