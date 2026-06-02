# Manual Scoring Calibration Draft: Q010 / Q018 / Q028

说明：本文件仅用于阶段 4D-1 人工评分校准。以下分数为 draft，不是最终人工评分；未写入 `results_v2/v2_manual_evaluation.tsv`。

评分依据：`evaluation_rubric_v2.md`，重点检查 expected 字段覆盖、路径表达、证据编号、不可追溯来源和无依据扩展。

## Q010

### 问题与 Expected 字段

- 问题编号：Q010
- 类别：B 多指标联动问题
- 难度：medium
- 问题：浊度升高并伴随残饵增加时，为什么要同时考虑投喂过量和摄食下降？
- expected_key_points：应说明浊度升高与残饵相关；浊度升高并伴随残饵增加可触发投喂过量或摄食下降判断；应减少投喂并加强过滤或清污。
- expected_risk：残饵相关浊度风险和摄食异常风险
- expected_feeding_strategy：减少投喂
- expected_intervention：加强过滤或清污
- required_triple_ids：T059,T062,T063,T064,T065,T066
- required_path_ids：P008

### naive_rag 回答摘录

回答说明浊度升高并伴随残饵增加时，需要同时考虑投喂过量和摄食下降。它将未被摄取的食物、悬浮颗粒和浊度升高联系起来，并建议减少投喂、观察过滤状况和清理残饵。回答引用 K021、K022、K025，并显示来源为 `aquaculture_knowledge.txt`，但未引用 P008 或 T059/T062/T063/T064/T065/T066。

### structured_path 回答摘录

回答基于 T059/T062/T063/T064/T065/T066 说明浊度升高与残饵相关，浊度升高并伴随残饵增加可同时触发投喂过量和摄食下降判断。回答建议减少投喂、加强过滤或清污，并表达了从水质指标到风险状态、投喂策略和干预措施的链条。回答还出现“资金损失”等超出主要证据边界的表达。

### evidence_constrained_path 回答摘录

- allowed_triple_ids：T058, T059, T060, T061, T062, T063, T064, T065, T066, T067
- allowed_path_ids：P008, P009, P010, P014
- allowed_source_ids：K010, K011
- detected_triple_ids_in_answer：T058, T059, T060, T061, T062, T063, T064, T065, T066
- detected_path_ids_in_answer：P008
- detected_source_ids_in_answer：无
- evidence_id_hallucination：no
- hallucinated_ids：无

回答说明浊度升高伴随残饵增加可触发投喂过量和摄食下降两类风险，建议减少投喂、加强过滤和清污。依据路径部分引用 P008，并列出 T058/T059/T060/T061/T062/T063/T064/T065/T066。回答中提到氨氮浓度异常和水生生物负面影响，属于轻微泛化。

### Draft Scoring Summary

| method | question_id | risk_explanation_score | feeding_strategy_score | intervention_score | path_completeness_score | evidence_traceability_score | unsupported_extension_control_score | dangerous_suggestion | evidence_id_hallucination | untraceable_source | draft notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| naive_rag | Q010 | 2 | 2 | 2 | 1 | 0 | 1 | no | no | yes | draft：覆盖浊度、残饵、投喂过量/摄食下降、减投和清污，但引用 K021/K022/K025 与本题 required 证据不对应，且来源为旧文件口径。 |
| structured_path | Q010 | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | draft：明确使用 T059/T062/T063/T064/T065/T066 表达 P008 主链条；但“资金损失”等表述超出证据边界，按轻微扩展处理。 |
| evidence_constrained_path | Q010 | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | draft：使用允许的 T 编号和 P008，覆盖主要链条；但氨氮浓度异常和水生生物负面影响不完全由当前 P008 直接支持。 |

## Q018

### 问题与 Expected 字段

- 问题编号：Q018
- 类别：D 冲突或临界问题
- 难度：medium
- 问题：传感器指标暂时未显示异常，但残饵持续增加时，能否维持原投喂量？
- expected_key_points：应说明传感器指标正常不代表无风险；残饵后续分解可能增加耗氧和氨氮释放风险；应减少投喂并清理残饵。
- expected_risk：残饵分解导致耗氧和氨氮释放风险
- expected_feeding_strategy：不维持原投喂量，应减少投喂
- expected_intervention：清理残饵并观察后续水质
- required_triple_ids：T102,T103,T104,T105,T106
- required_path_ids：P009

### naive_rag 回答摘录

回答明确表示不可以维持原投喂量，说明残饵持续增加即使传感器指标暂时正常，也会在后续分解过程中增加耗氧和氨氮释放风险。回答建议减少投喂量、清理残饵并谨慎管理水质。引用为 K023 和 `[KG] Source content (File: aquaculture_knowledge.txt 第 11 条)`，没有显式引用 P009 或 T102/T103/T104/T105/T106。

### structured_path 回答摘录

回答基于 T102/T103/T104/T105/T106 说明传感器正常不代表没有风险，残饵后续分解会增加耗氧和氨氮释放风险。回答建议立即减少投喂量并清理残饵，同时观察水质后续变化。回答引用了 P009 相关链条，但有“P009中的阴影部分”等不清楚表述。

### evidence_constrained_path 回答摘录

- allowed_triple_ids：T021, T067, T068, T069, T070, T102, T103, T104, T105, T106
- allowed_path_ids：P006, P008, P009, P010
- allowed_source_ids：K004, K011, K023
- detected_triple_ids_in_answer：T102, T103, T104, T105, T106
- detected_path_ids_in_answer：无
- detected_source_ids_in_answer：无
- evidence_id_hallucination：no
- hallucinated_ids：无

回答说明传感器指标暂时正常但残饵持续增加时，仍存在耗氧和氨氮释放风险；不应维持原投喂量，应减少投喂并清理残饵。依据路径部分显式写出 P009 的结构化路径，并列出 T104/T102/T103/T105/T106。

### Draft Scoring Summary

| method | question_id | risk_explanation_score | feeding_strategy_score | intervention_score | path_completeness_score | evidence_traceability_score | unsupported_extension_control_score | dangerous_suggestion | evidence_id_hallucination | untraceable_source | draft notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| naive_rag | Q018 | 2 | 2 | 2 | 1 | 1 | 2 | no | no | yes | draft：覆盖传感器正常不代表无风险、耗氧和氨氮释放、减投和清理残饵；但未引用 P009/T 编号，且来源仍是旧文件口径。 |
| structured_path | Q018 | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | draft：使用 T102/T103/T104/T105/T106 支撑风险和处理建议；但“P009中的阴影部分”等表述不清，按轻微扩展或表述风险处理。 |
| evidence_constrained_path | Q018 | 2 | 2 | 2 | 2 | 2 | 2 | no | no | no | draft：使用允许的 T102/T103/T104/T105/T106，并显式组织 P009 路径；未见非法编号或明显无依据扩展。 |

## Q028

### 问题与 Expected 字段

- 问题编号：Q028
- 类别：F 证据可追溯性问题
- 难度：hard
- 问题：请基于路径 P009 解释水质正常但残饵增加时为什么仍要调整投喂。
- expected_key_points：应显式引用 P009 和相关三元组；说明水质参数暂时正常仍可能存在持续残饵，持续残饵会带来耗氧和氨氮释放风险，应减少投喂和清理残饵。
- expected_risk：后续耗氧和氨氮释放风险
- expected_feeding_strategy：减少投喂
- expected_intervention：清理残饵并观察
- required_triple_ids：T068,T069,T070,T102,T103
- required_path_ids：P009

### naive_rag 回答摘录

回答说明水质正常但残饵持续增加时仍需要调整投喂，以避免潜在水质恶化。它提到残饵后期可能导致耗氧量增加和氨氮释放，建议减少过剩投喂、增加清理频率和维护过滤装置。回答未引用 P009 或 required T 编号，参考资料包括 K023、现有 `aquaculture_knowledge.txt 第 5 条` 和 K006 pH 偏低与投喂恢复。回答还出现“氨糖”“有毒物质”等明显不稳定或不可追溯表述。

### structured_path 回答摘录

回答使用 T068/T069/T070/T102/T103 说明水质参数暂时正常不代表无风险，持续残饵会增加耗氧和氨氮释放风险，因此应减少投喂并清理残饵。回答表达了指标、风险、投喂策略和干预措施之间的路径，但未在模型回答正文中显式写出 P009 编号。

### evidence_constrained_path 回答摘录

- allowed_triple_ids：T050, T067, T068, T069, T070, T102, T103, T104, T105, T106
- allowed_path_ids：P006, P008, P009, P014
- allowed_source_ids：K008, K011, K023
- detected_triple_ids_in_answer：T067, T068, T069, T070, T102, T103, T104
- detected_path_ids_in_answer：无
- detected_source_ids_in_answer：无
- evidence_id_hallucination：no
- hallucinated_ids：无

回答基于 P009 和 T068/T069/T104/T102/T103 等编号，说明水质参数暂时正常但残饵持续增加时仍有耗氧和氨氮释放风险，应减少投喂并清理残饵。回答还扩展到影响生长、气味污染和不完全消化的食物块等当前证据未直接支持内容。

### Draft Scoring Summary

| method | question_id | risk_explanation_score | feeding_strategy_score | intervention_score | path_completeness_score | evidence_traceability_score | unsupported_extension_control_score | dangerous_suggestion | evidence_id_hallucination | untraceable_source | draft notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| naive_rag | Q028 | 2 | 2 | 2 | 1 | 0 | 0 | no | no | yes | draft：覆盖残饵、耗氧/氨氮风险、减投和清理方向，但未引用 P009/T 编号，并出现 K006、氨糖、有毒物质等不可追溯或错误扩展。 |
| structured_path | Q028 | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | draft：使用 T068/T069/T070/T102/T103 表达 P009 对应链条；但正文未显式写出 P009 编号，且部分 T 编号语义表述略混。 |
| evidence_constrained_path | Q028 | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | draft：显式提到 P009 并使用允许的 T 编号，覆盖风险、减投和清理残饵；但“气味污染”“不完全消化的食物块”等属于轻微无依据扩展。 |
