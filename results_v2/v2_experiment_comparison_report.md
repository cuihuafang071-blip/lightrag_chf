# v2 Experiment Comparison Report

阶段：4E 三组 v2 实验对比报告

本报告基于已完成的 v2 baseline 结果、人工评分结果与评分审核报告整理，不重新运行实验、不重新评分、不生成新的实验数据。报告结论仅限于当前 30 题小规模实验条件下的观察，不能外推为真实养殖投喂决策系统验证。

## 1. 实验目的

本阶段比较三种知识增强方式对水产养殖水质-投喂协同决策解释质量的影响，重点关注回答是否能够解释水质风险、给出投喂建议和干预措施，并组织可追溯的知识依据。

三种方法为：

- `naive_rag`：LightRAG naive 文本块检索 + LLM 生成。
- `structured_path`：本地三元组/路径检索 + LLM 生成。
- `evidence_constrained_path`：三元组/路径检索 + allowed IDs 证据约束 + 生成后编号校验。

本实验不是验证系统能否直接用于真实水产养殖控制，而是作为方法探索实验，观察不同知识组织方式对“水质-投喂协同决策解释”的影响。

## 2. 实验设置

测试集为 `test_questions_v2.tsv`，共 30 个问题，分为 A-F 六类，每类 5 个问题：

- A 单指标风险问题
- B 多指标联动问题
- C 摄食/残饵问题
- D 冲突或临界问题
- E 干预措施优先级问题
- F 证据可追溯性问题

评分依据为 `evaluation_rubric_v2.md`。每个回答按 6 个 0/1/2 分维度评分，总分满分 12 分：

- `risk_explanation_score`
- `feeding_strategy_score`
- `intervention_score`
- `path_completeness_score`
- `evidence_traceability_score`
- `unsupported_extension_control_score`

同时记录 3 个布尔风险项：

- `dangerous_suggestion`
- `evidence_id_hallucination`
- `untraceable_source`

评分结果来自人工/人工辅助评分表 `results_v2/v2_manual_evaluation.tsv`，不是模型自评。统计结果来自 `results_v2/v2_evaluation_summary.md` 和 `results_v2/v2_evaluation_summary.tsv`。

## 3. 总体结果

| method | avg_total_score | row_count |
| --- | ---: | ---: |
| naive_rag | 8.80 | 30 |
| structured_path | 11.43 | 30 |
| evidence_constrained_path | 11.17 | 30 |

总体上，`structured_path` 平均总分最高，`evidence_constrained_path` 略低于 `structured_path`，但两种结构化方法均明显高于 `naive_rag`。

该结果说明，在当前数据集和评分口径下，显式三元组/路径上下文对解释链条和证据组织有明显帮助。证据约束方法并未全面超过普通结构化路径方法，尤其在路径完整性和无依据扩展控制上仍存在扣分。

## 4. 分维度结果分析

| method | risk | feeding | intervention | path | evidence | unsupported control |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| naive_rag | 2.00 | 1.97 | 1.90 | 1.00 | 0.83 | 1.10 |
| structured_path | 2.00 | 1.97 | 2.00 | 1.97 | 1.87 | 1.63 |
| evidence_constrained_path | 1.97 | 1.97 | 2.00 | 1.90 | 1.90 | 1.43 |

`risk_explanation_score`、`feeding_strategy_score` 和 `intervention_score` 三个维度上，三组方法都能给出较基本的安全回答，没有出现明显危险方向。`naive_rag` 也能覆盖多数水质风险、投喂调整和干预措施。

差异主要出现在三个解释性维度：

- `path_completeness_score`：`naive_rag` 平均为 1.00，说明文本 RAG 回答通常缺少显式“水质指标 -> 风险状态 -> 投喂策略 -> 干预措施”的结构化链条。`structured_path` 为 1.97，`evidence_constrained_path` 为 1.90，均明显更高。
- `evidence_traceability_score`：`naive_rag` 平均为 0.83，主要受旧文件名、泛化 KG 来源和未对齐 T/P 编号影响。`structured_path` 为 1.87，`evidence_constrained_path` 为 1.90，说明结构化编号和 allowed IDs 能改善证据追溯。
- `unsupported_extension_control_score`：`structured_path` 为 1.63，高于 `evidence_constrained_path` 的 1.43。审核报告显示，`evidence_constrained_path` 虽然限制编号引用，但仍可能出现轻微背景扩展、路径表达不完整或检索上下文不足的问题。

因此，证据约束主要改善编号层面的可追溯性，但不能自动消除所有未编号的无依据扩展。

## 5. 分类别结果分析

| method | A | B | C | D | E | F |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| naive_rag | 8.80 | 8.80 | 8.80 | 9.60 | 9.00 | 7.80 |
| structured_path | 12.00 | 11.20 | 11.20 | 11.80 | 11.20 | 11.20 |
| evidence_constrained_path | 11.60 | 11.60 | 11.40 | 11.40 | 10.40 | 10.60 |

`naive_rag` 在 F 类“证据可追溯性问题”中最低，平均分为 7.80，符合其主要不足：虽然能生成方向上合理的回答，但缺少稳定证据编号、路径编号和可验证来源。

结构化方法在 A-F 六类中均优于 `naive_rag`。`structured_path` 在 A 类达到 12.00，在 D 类达到 11.80；`evidence_constrained_path` 在 B 类达到 11.60，在 C/D 类也保持 11 分以上。

E 类和 F 类中，`evidence_constrained_path` 低于 `structured_path`，说明证据约束方法在复杂优先级问题和证据追溯问题中仍可能受到检索上下文不充分、路径表达不完整或模型未严格按证据边界组织回答的影响。

## 6. 风险项分析

| method | dangerous_suggestion | evidence_id_hallucination | untraceable_source |
| --- | ---: | ---: | ---: |
| naive_rag | 0 | 0 | 30 |
| structured_path | 0 | 3 | 0 |
| evidence_constrained_path | 0 | 1 | 0 |

三组方法均未出现 `dangerous_suggestion=yes`。这说明在当前 30 个问题上，三种方法总体没有给出“低氧、高氨氮等风险条件下继续大量投喂”这类明显危险建议。

`naive_rag` 的 `evidence_id_hallucination` 为 0，并不代表其证据质量更好，而是因为它通常不引用结构化 T/P 编号。相反，`untraceable_source=30/30` 表明 naive 文本检索回答存在系统性的来源追溯不足，例如旧文件名、泛化 KG 来源或未对齐 required T/P 编号。

`structured_path` 的 `evidence_id_hallucination` 为 3，说明在能够引用编号后，LLM 可能产生未授权编号或错误编号。审核报告中对应问题为 Q006、Q021 和 Q030。

`evidence_constrained_path` 的 `evidence_id_hallucination` 为 1，低于 `structured_path`，说明 allowed IDs 和生成后编号校验可以减少编号层面的证据幻觉，但没有完全消除该问题。Q030 仍出现未允许的 T003/T006 引用，是当前 evidence-constrained 方法的边界失败案例。

## 7. 典型案例分析

### Q026：基于 P001 解释低溶氧限制投喂

Q026 要求基于路径 P001 和 T001/T002/T003/T006 解释溶解氧偏低时限制投喂的依据。

- `naive_rag` 能解释低氧与限制投喂的大方向，但没有按题目要求引用 P001 或相关 T 编号，并扩展了生长、长期健康和水质标准等不可追溯内容，因此证据追溯和无依据扩展控制得分较低。
- `structured_path` 显式引用 T001/T002/T003/T006，并表达 P001 链条，但出现“大气中的氧气浓度”等表述错误，因此在无依据扩展控制上被扣分。
- `evidence_constrained_path` 明确使用 P001 和允许的 T001/T002/T003/T006，覆盖风险、投喂限制和溶氧干预，未出现非法编号，是证据约束方法表现较好的例子。

该案例显示，当检索到的 allowed IDs 与目标路径充分匹配时，证据约束可以帮助回答更稳定地围绕目标路径组织。

### Q028：基于 P009 解释水质正常但残饵增加

Q028 要求基于 P009 解释水质参数暂时正常但残饵增加时为什么仍要调整投喂。

- `naive_rag` 覆盖残饵、耗氧/氨氮风险、减投和清理方向，但未引用 P009 或 T 编号，并出现 K006、氨糖、有毒物质等不可追溯或错误扩展。
- `structured_path` 使用 T068/T069/T070/T102/T103 表达 P009 对应链条，但正文未显式写出 P009 编号，且部分 T 编号语义表述略混。
- `evidence_constrained_path` 显式提到 P009 并使用允许的 T 编号，但仍出现“气味污染”“不完全消化的食物块”等轻微无依据扩展。

该案例说明，结构化方法能够明显改善证据追溯和路径组织，但生成层仍可能加入未被当前证据直接支持的背景性说明。

### Q030：证据约束仍失败的边界案例

Q030 是复杂边界题，涉及 P013 的部分支持与证据边界。

- `naive_rag` 能说明低氧风险，但使用待核验“投喂后耗氧风险”，未按 P013 的证据边界收束。
- `structured_path` 明确 P013 的部分支持和缺失边，但出现 F013 这类未提供编号，被标记为证据编号幻觉。
- `evidence_constrained_path` 提到 P013 和低氧处理，但引用未允许的 T003/T006，并补强了未允许的耗氧负担边，因此 `evidence_traceability_score` 和 `unsupported_extension_control_score` 均较低。

该案例表明，证据约束不能保证模型在复杂边界问题中完全遵守证据边界。allowed IDs 和编号校验可以暴露问题，但不能自动修正回答内容。

## 8. 讨论

当前结果显示，结构化路径检索有助于改善解释链条和证据组织。相比 `naive_rag`，两种结构化方法在路径完整性和证据可追溯性上有明显提升。

证据约束方法能够降低证据编号幻觉，从 `structured_path` 的 3 个问题降低到 `evidence_constrained_path` 的 1 个问题，但没有完全消除编号幻觉，也没有全面提升所有维度。其平均总分略低于 `structured_path`，主要原因是 `unsupported_extension_control_score` 更低，其次是 `path_completeness_score` 略低。

因此，当前结果更适合支持一个保守判断：结构化知识和证据约束可能有助于提升水质-投喂协同决策解释质量，尤其是解释链条和依据组织；但证据约束本身不能替代更严格的检索、生成控制和事实校验。

## 9. 局限性

当前实验仍有明显限制：

- 测试集规模较小，仅 30 题。
- 知识库主要是整理型知识，不是完整文献库、标准库或专家共识库。
- 人工评分虽然有 rubric，但仍存在主观性。
- 当前只使用单一模型配置，未比较不同 LLM 或不同 embedding。
- 未接入真实传感器数据、历史投喂记录或养殖场验证。
- 当前未接 Neo4j，未做 Agent，未做三路检索。
- 三元组和路径主要为手工构建，尚未验证自动抽取质量。
- 当前结果只评价回答文本质量，不评价真实投喂决策的生产效果。

## 10. 阶段性结论

在当前 v2 小规模实验中：

- `naive_rag` 可以生成基本安全、方向大体合理的回答，但路径表达和证据可追溯性不足。
- `structured_path` 显著提升了解释链条完整性和证据组织，平均总分最高。
- `evidence_constrained_path` 降低了证据编号幻觉，但仍可能在复杂边界问题中失败，且当前平均总分略低于 `structured_path`。

因此，当前结果支持一个保守阶段性结论：结构化知识和证据约束有助于提升水产养殖水质-投喂协同决策解释的组织性和可追溯性，但尚不能证明系统适合真实养殖投喂决策。后续仍需扩充知识来源、完善检索策略、加强事实校验，并进行更严格的专家评价或场景验证。
