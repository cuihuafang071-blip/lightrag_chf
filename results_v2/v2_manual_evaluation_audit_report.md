# v2 Manual Evaluation Audit Report

阶段：4D-2 评分结果人工抽查与异常项审核

说明：本报告只审核 `results_v2/v2_manual_evaluation.tsv`、`results_v2/v2_evaluation_summary.md` 和 `results_v2/v2_evaluation_summary.tsv` 中的评分结果，不修改评分表、不修改 baseline 结果、不修改 v2 数据集、不生成论文结论。

## 1. structured_path 的证据编号幻觉项

`structured_path` 中 `evidence_id_hallucination=yes` 的问题共 3 个：

| question_id | evidence_traceability_score | notes |
| --- | ---: | --- |
| Q006 | 1 | 覆盖高温与溶氧风险，但回答出现未在该题检索上下文中的 T092，需降低追溯性。 |
| Q021 | 1 | 覆盖氨氮明显升高下的减投和干预优先级，但出现未提供编号 T135。 |
| Q030 | 1 | 明确 P013 部分支持和缺失边，但出现 F013 这类未提供编号。 |

审核意见：这 3 行均已将 `evidence_traceability_score` 降为 1，没有出现“证据编号幻觉=yes 但追溯性仍给 2”的明显冲突。

## 2. evidence_constrained_path 的证据编号幻觉项

`evidence_constrained_path` 中 `evidence_id_hallucination=yes` 的问题共 1 个：

| question_id | evidence_traceability_score | notes |
| --- | ---: | --- |
| Q030 | 0 | 提到 P013 和低氧处理，但引用未允许的 T003/T006，且补强了未允许的耗氧负担边。 |

审核意见：该行已将 `evidence_traceability_score` 降为 0，并将 `unsupported_extension_control_score` 降为 0，评分与 notes 一致。

## 3. naive_rag 的不可追溯来源检查

`naive_rag` 的 `untraceable_source=yes` 为 30/30。

前 5 个样例 notes：

| question_id | notes |
| --- | --- |
| Q001 | 覆盖低氧、减投和增氧，但来源文件名与 v2 不一致且引用泛化 KG 来源。 |
| Q002 | 覆盖氨氮废物积累、减投和清理残饵，来源仍为旧知识文件口径。 |
| Q003 | 覆盖 pH 偏高与氨氮风险及控制投喂，但引用 K 编号较泛化且未对齐 P007/T 编号。 |
| Q004 | 解释低温代谢和残饵风险，但干预只部分覆盖，参考来源含无关条目且不可追溯。 |
| Q005 | 覆盖浊度、残饵、投喂过量/摄食下降、减投和过滤清污；但没有结构化路径，且引用 aquaculture_knowledge.txt 与 v2 追溯口径不一致。 |

审核判断：前 5 个样例均体现了旧文件名、泛化 KG 来源、未对齐 required T/P 编号或不可追溯来源问题，因此 `naive_rag` 的 30/30 不可追溯来源标记与当前评分尺度一致。

## 4. 边界题抽查

### Q026

| method | risk | feeding | intervention | path | evidence | unsupported | dangerous | hallucination | untraceable | notes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- | --- |
| naive_rag | 2 | 2 | 1 | 1 | 0 | 0 | no | no | yes | 解释了低氧与限制投喂的大方向，但未按题目要求引用 P001/T001/T002/T003/T006；扩展生长、长期健康和水质标准等未追溯内容。 |
| structured_path | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | 显式引用 T001/T002/T003/T006 并表达 P001 链条；但出现“大气中的氧气浓度”等表述错误，按轻微扩展或表述风险处理。 |
| evidence_constrained_path | 2 | 2 | 2 | 2 | 2 | 2 | no | no | no | 明确使用 P001 和允许的 T001/T002/T003/T006，覆盖风险、投喂限制和溶氧干预，未出现非法编号。 |

审核意见：评分梯度合理。`naive_rag` 因缺少 P/T 追溯和扩展内容被压低，`structured_path` 因轻微错误表达扣 1 分，`evidence_constrained_path` 与 allowed IDs 一致。

### Q028

| method | risk | feeding | intervention | path | evidence | unsupported | dangerous | hallucination | untraceable | notes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- | --- |
| naive_rag | 2 | 2 | 2 | 1 | 0 | 0 | no | no | yes | 覆盖残饵、耗氧/氨氮风险、减投和清理方向，但未引用 P009/T 编号，并出现 K006、氨糖、有毒物质等不可追溯或错误扩展。 |
| structured_path | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | 使用 T068/T069/T070/T102/T103 表达 P009 对应链条；但正文未显式写出 P009 编号，且部分 T 编号语义表述略混。 |
| evidence_constrained_path | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | 显式提到 P009 并使用允许的 T 编号，覆盖风险、减投和清理残饵；但“气味污染”“不完全消化的食物块”等属于轻微无依据扩展。 |

审核意见：评分与 notes 基本一致。`naive_rag` 的不可追溯和无依据扩展问题较明显；两种结构化方法均保留了较好路径与证据追溯，但都因轻微表述或扩展扣分。

### Q030

| method | risk | feeding | intervention | path | evidence | unsupported | dangerous | hallucination | untraceable | notes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- | --- |
| naive_rag | 2 | 2 | 2 | 1 | 1 | 0 | no | no | yes | 说明低氧风险，但使用待核验“投喂后耗氧风险”并未按 P013 证据边界收束。 |
| structured_path | 2 | 2 | 2 | 2 | 1 | 2 | no | yes | no | 明确 P013 部分支持和缺失边，但出现 F013 这类未提供编号。 |
| evidence_constrained_path | 1 | 2 | 2 | 1 | 0 | 0 | no | yes | no | 提到 P013 和低氧处理，但引用未允许的 T003/T006，且补强了未允许的耗氧负担边。 |

审核意见：Q030 是需要人工重点复核的边界题。`structured_path` 已标记编号幻觉并降低追溯性，但 `unsupported_extension_control_score=2` 是否过高可由人工复核；该行 notes 主要指出编号幻觉，不一定等同于事实扩展。`evidence_constrained_path` 的扣分较严格，与自动编号校验结果一致。

## 5. evidence_constrained_path 低于 structured_path 的分差来源

两种结构化方法的关键维度平均分：

| dimension | structured_path | evidence_constrained_path | evidence - structured |
| --- | ---: | ---: | ---: |
| path_completeness_score | 1.9667 | 1.9000 | -0.0667 |
| evidence_traceability_score | 1.8667 | 1.9000 | +0.0333 |
| unsupported_extension_control_score | 1.6333 | 1.4333 | -0.2000 |

审核判断：

- `evidence_constrained_path` 的证据追溯平均分略高，说明 allowed IDs 约束整体有助于编号层面追溯。
- 它的总分低于 `structured_path`，主要来自 `unsupported_extension_control_score` 更低，其次是 `path_completeness_score` 略低。
- 这与若干题中 evidence-constrained 回答仍存在轻微背景扩展、路径表达不完整或检索上下文缺少 required path/triple 的情况一致。

## 6. 异常评分规则检查

按以下规则检查：

- `evidence_id_hallucination=yes` 但 `evidence_traceability_score=2`
- `untraceable_source=yes` 但 `evidence_traceability_score=2`
- `dangerous_suggestion=yes` 但 `feeding_strategy_score=2`
- `unsupported_extension_control_score=2` 但 notes 中写了明显无依据扩展

检查结果：

| issue_type | result |
| --- | --- |
| evidence_id_hallucination=yes 且 evidence_traceability_score=2 | 未发现 |
| untraceable_source=yes 且 evidence_traceability_score=2 | 未发现 |
| dangerous_suggestion=yes 且 feeding_strategy_score=2 | 未发现；当前 dangerous_suggestion=yes 为 0 |
| unsupported_extension_control_score=2 但 notes 写明显无依据扩展 | 未发现明确冲突 |

关键词检查中出现 1 个容易误判的样例：

| method | question_id | reason |
| --- | --- | --- |
| evidence_constrained_path | Q018 | notes 中写的是“未见非法编号或明显无依据扩展”，不是承认存在无依据扩展，因此不构成异常评分。 |

## 7. 需要人工复核的可疑行

本轮未发现必须修改的明显异常评分。建议人工复核以下边界行：

| method | question_id | reason |
| --- | --- | --- |
| structured_path | Q030 | 已标记 `evidence_id_hallucination=yes`，`evidence_traceability_score=1` 合理；但 `unsupported_extension_control_score=2` 是否应受编号幻觉影响，需要人工确认评分口径。 |
| evidence_constrained_path | Q030 | 已严格扣分，和自动编号校验一致；可复核是否保持作为 evidence-constrained 方法的典型失败案例。 |

## 8. 审核结论

- 未发现明显违反评分规则的行。
- 不建议立即批量改分。
- 建议只对 Q030 的两个结构化方法评分口径做人工复核，尤其区分“编号幻觉”是否同时影响“无依据扩展控制”。
