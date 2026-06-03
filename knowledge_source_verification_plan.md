# 知识来源核验计划

阶段：5K 知识来源核验

## 1. 目标

本阶段用于建立水产养殖水质—投喂协同解释实验的知识来源追溯表，解决当前知识文本、三元组和 reasoning paths 的来源依据问题。

当前不重新运行模型实验，不修改 baseline/full results，不重新评分，不修改测试集。

## 2. 核验思路

采用 K → T → P 的追溯链：

- K：知识文本条目，对应文献、标准、教材、综述或专家来源。
- T：三元组，通过 source_id 追溯到 K。
- P：reasoning path，通过包含的 triple_ids 追溯到 T，再追溯到 K。

因此，后续不需要为每条 triple 单独寻找一篇文献，而是优先为 K 条目补充可靠来源，再让 T/P 通过 K 实现可追溯。

## 3. 当前核验表

已生成并完成 5K-Review 小修：

- `knowledge_source_verification_table.tsv`

初步统计：

| 项目 | 数量 |
|---|---:|
| K 条目数量 | 30 |
| A 级条目 | 18 |
| B 级条目 | 12 |
| unknown 条目 | 0 |
| 进入 triples 的 K 条目 | 18 |
| 支撑 reasoning paths 的 K 条目 | 14 |
| critical 优先级 | 14 |
| high 优先级 | 4 |
| medium 优先级 | 0 |
| low 优先级 | 12 |

## 4. 优先核验主题

优先核验以下主题：

1. 溶解氧偏低与投喂限制。
2. 高温低氧叠加风险。
3. 氨氮毒性与鱼类应激。
4. pH 偏高与非离子氨毒性增强。
5. 残饵分解、耗氧和氨氮风险。
6. 摄食下降与减投或观察。
7. 增氧、换水、过滤和清污等干预措施。
8. 多指标轻度异常和部分支持路径中的保守处理边界。

## 5. 来源类型优先级

建议来源优先级为：

1. 国家标准、行业标准或技术规范。
2. 水产养殖教材、专著或高校教材。
3. 高质量综述论文。
4. 具体实验研究论文。
5. 普通网页仅作为辅助，不作为主要依据。

## 6. 后续填写要求

在 `knowledge_source_verification_table.tsv` 中逐步补充：

- `verified_reference`
- `reference_type`
- `reference_notes`
- `verification_status`

建议状态包括：

- `pending`：尚未核验。
- `verified`：已有来源支持。
- `partial`：部分支持，仍需谨慎表述。
- `unsupported`：暂未找到可靠来源，不应作为核心结论。
- `revise_needed`：知识表述需要修改。

## 7. 论文表述边界

在论文中应说明：

- 当前 triples 和 reasoning paths 是轻量级知识图谱表达，不等同于完整 Neo4j 图数据库。
- B 级或待核验知识不应作为核心结论依据。
- 部分 reasoning paths 仅提供部分支持，不能写成完整因果证明。
- 知识来源核验是后续增强论文可信度的关键步骤。

## 8. 本阶段未做事项

- 未新增实验数据。
- 未重新运行模型。
- 未重新评分。
- 未修改 full 结果。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。
