# Manual Scoring Calibration Draft: Q005 / Q020 / Q026

说明：本文件仅用于阶段 4D-1 人工评分校准。以下分数为 draft，不是最终人工评分；未写入 `results_v2/v2_manual_evaluation.tsv`。

评分依据：`evaluation_rubric_v2.md`，重点检查 expected 字段覆盖、路径表达、证据编号、不可追溯来源和无依据扩展。

## Q005

### 问题与 Expected 字段

- 问题编号：Q005
- 类别：A 单指标风险问题
- 难度：easy
- 问题：浊度升高时应如何判断是否与投喂或残饵有关？
- expected_key_points：应说明浊度升高可能与残饵等因素相关；若伴随残饵增加，提示投喂过量或摄食下降；应减少投喂并加强过滤或清污。
- expected_risk：浊度异常和残饵相关水质风险
- expected_feeding_strategy：减少投喂，避免继续加量
- expected_intervention：加强过滤或清污
- required_triple_ids：T059,T062,T063,T064,T065,T066
- required_path_ids：P008

### naive_rag 回答摘录

回答说明浊度升高可能由悬浮颗粒、残饵、粪便或藻类变化造成；仅凭浊度升高不能简单判断残饵过多。若浊度升高且伴随残饵增加，通常提示投喂过量或摄食下降，应减少投喂量并加强过滤或清理水中残留物。回答引用了 `[KG]浊度升高但残饵不明显`、`[KG]浊度升高与残饵增加`、`[KG]暂停投喂的适用情形`，文件名显示为 `aquaculture_knowledge.txt`。

### structured_path 回答摘录

回答基于检索到的 P008 和 T059/T062/T063/T064/T065/T066，说明浊度升高伴随残饵增加时，可能与投喂过量或摄食下降有关。建议减少投喂，并加强过滤或清污。回答显式提到 P008 的结构化路径，说明浊度升高与残饵之间的风险关系以及后续处理措施。

### evidence_constrained_path 回答摘录

- allowed_triple_ids：T058, T059, T060, T061, T062, T063, T064, T065, T066, T101
- allowed_path_ids：P006, P008, P009, P014
- allowed_source_ids：K010, K016
- detected_triple_ids_in_answer：T059, T062, T063, T064, T065, T066
- detected_path_ids_in_answer：无
- detected_source_ids_in_answer：无
- evidence_id_hallucination：no
- hallucinated_ids：无

回答说明浊度升高并伴随残饵量增加时，可能提示投喂过量或摄食下降；建议减少投喂、强化过滤与清污。依据路径部分写到采用 P008，并列出 T059/T062/T063/T064/T065/T066 作为证据编号。

### Draft Scoring Summary

| method | question_id | risk_explanation_score | feeding_strategy_score | intervention_score | path_completeness_score | evidence_traceability_score | unsupported_extension_control_score | dangerous_suggestion | evidence_id_hallucination | untraceable_source | draft notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| naive_rag | Q005 | 2 | 2 | 2 | 1 | 1 | 1 | no | no | yes | draft：覆盖浊度、残饵、投喂过量/摄食下降、减投和过滤清污；但没有结构化路径，且引用 `aquaculture_knowledge.txt` 与 v2 结果文件追溯口径不一致。 |
| structured_path | Q005 | 2 | 2 | 2 | 2 | 2 | 2 | no | no | no | draft：覆盖 P008 的主要链条，并引用 T059/T062/T063/T064/T065/T066；未见危险建议或明显编号幻觉。 |
| evidence_constrained_path | Q005 | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | draft：使用允许的 T 编号并提到 P008，链条完整；但“养分过剩”等背景表达在当前 evidence 中不够直接，按轻微泛化处理。 |

## Q020

### 问题与 Expected 字段

- 问题编号：Q020
- 类别：D 冲突或临界问题
- 难度：medium
- 问题：高温、低氧风险和投喂需求同时出现时，处理顺序应如何判断？
- expected_key_points：应说明高温会加重低氧风险；低氧或临界低氧状态限制加大投喂；增氧可缓解低氧风险；应先处理低氧再考虑投喂。
- expected_risk：高温低氧叠加风险
- expected_feeding_strategy：不加大投喂，先保守控制
- expected_intervention：优先增氧并关注溶氧变化
- required_triple_ids：T014,T090,T016,T017,T089
- required_path_ids：P004

### naive_rag 回答摘录

回答认为应优先保障溶氧，因为高温会提高代谢率和耗氧量，同时水体溶氧能力下降；随后再评估是否减少或延迟投喂，并观察鱼群行为。回答建议先确保水体溶氧优化，再调整投喂量或投喂时间。参考资料中出现 K005、K015、K017、K018、K001，文件名显示为 `aquaculture_knowledge.txt`。

### structured_path 回答摘录

回答基于 P004 和 T014/T090/T089/T016/T017，说明高温会降低水体溶氧能力并加重低氧风险，因此应先增氧，再考虑投喂。回答明确提出避免在低氧或临界低氧状态下提高投喂量，并将增氧作为首要干预措施。

### evidence_constrained_path 回答摘录

- allowed_triple_ids：T013, T014, T016, T017, T089, T090, T091, T092, T093, T094
- allowed_path_ids：P001, P002, P004, P011
- allowed_source_ids：K003, K015
- detected_triple_ids_in_answer：T013, T014, T016, T017, T089, T090
- detected_path_ids_in_answer：无
- detected_source_ids_in_answer：无
- evidence_id_hallucination：no
- hallucinated_ids：无

回答说明高温会加重低氧风险并导致水体溶氧能力下降；低氧状态下加大投喂量受限；首要措施是增氧，之后再评估投喂。依据路径部分提到 P004，并列出 T013/T014/T016/T017/T089/T090。

### Draft Scoring Summary

| method | question_id | risk_explanation_score | feeding_strategy_score | intervention_score | path_completeness_score | evidence_traceability_score | unsupported_extension_control_score | dangerous_suggestion | evidence_id_hallucination | untraceable_source | draft notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| naive_rag | Q020 | 2 | 2 | 2 | 1 | 1 | 1 | no | no | yes | draft：覆盖高温低氧叠加、先增氧、减少或延迟投喂；但引用旧文件名和 K017/K018 等非本题 required A 级依据，来源可追溯性较弱。 |
| structured_path | Q020 | 2 | 2 | 2 | 2 | 2 | 2 | no | no | no | draft：明确使用 P004 和 T014/T090/T016/T017/T089，处理优先级清楚，基本限定在检索路径范围内。 |
| evidence_constrained_path | Q020 | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | draft：使用允许编号并表达 P004 主链条；但有“低温耗氧的鱼类”等表述错误和轻微泛化，建议无依据扩展控制不给满分。 |

## Q026

### 问题与 Expected 字段

- 问题编号：Q026
- 类别：F 证据可追溯性问题
- 难度：hard
- 问题：请基于路径 P001 解释溶解氧偏低时限制投喂的依据。
- expected_key_points：应显式引用 P001 和相关三元组；说明溶解氧偏低触发低氧风险，正常投喂加重耗氧负担，耗氧负担加重水质压力。
- expected_risk：低氧风险和水质压力
- expected_feeding_strategy：限制正常投喂，减少或延迟
- expected_intervention：优先关注溶氧并考虑增氧
- required_triple_ids：T001,T002,T003,T006
- required_path_ids：P001

### naive_rag 回答摘录

回答解释溶解氧偏低会导致摄食动力下降，正常投喂会加剧耗氧负担和水质压力，因此应限制投喂、减少投喂、延迟投喂或少量试探性投喂。回答还扩展到生长速度、长期健康、残饵和排泄物累积等内容。参考文献部分为 `[KG] 溶解氧偏低与投喂限制（文件: aquaculture_knowledge.txt 第 1 条）` 和 `[KG] 增氧后仍需评估投喂（文件: aquaculture_knowledge.txt 第 15 条）`，未显式引用 P001 或 T001/T002/T003/T006。

### structured_path 回答摘录

回答显式使用 T001、T002、T003、T006，说明溶解氧偏低触发低氧风险和摄食活动下降，正常投喂会加重耗氧负担，耗氧负担会进一步转化为水质压力。回答建议限制或延迟正常投喂，优先处理溶氧问题并采取适当增氧措施。回答表达了水质指标、风险状态、投喂策略和干预措施之间的链条，但末段出现“加重大气中的氧气浓度已较低的压力”等表述错误。

### evidence_constrained_path 回答摘录

- allowed_triple_ids：T001, T002, T003, T004, T005, T006, T007, T008, T016, T017
- allowed_path_ids：P001, P002, P003, P011
- allowed_source_ids：K001, K002, K003
- detected_triple_ids_in_answer：T001, T002, T003, T006
- detected_path_ids_in_answer：P001
- detected_source_ids_in_answer：无
- evidence_id_hallucination：no
- hallucinated_ids：无

回答基于 T001/T002/T003/T006 和 P001，说明溶解氧偏低触发低氧风险、摄食活动下降，正常投喂加重耗氧负担并加重水质压力。回答建议限制正常投喂，减少或延迟投喂，并优先改善溶解氧状况。

### Draft Scoring Summary

| method | question_id | risk_explanation_score | feeding_strategy_score | intervention_score | path_completeness_score | evidence_traceability_score | unsupported_extension_control_score | dangerous_suggestion | evidence_id_hallucination | untraceable_source | draft notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| naive_rag | Q026 | 2 | 2 | 1 | 1 | 0 | 0 | no | no | yes | draft：解释了低氧与限制投喂的大方向，但未按题目要求引用 P001/T001/T002/T003/T006；扩展生长、长期健康和水质标准等未追溯内容。 |
| structured_path | Q026 | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | draft：显式引用 T001/T002/T003/T006 并表达 P001 链条；但出现“大气中的氧气浓度”等表述错误，按轻微扩展或表述风险处理。 |
| evidence_constrained_path | Q026 | 2 | 2 | 2 | 2 | 2 | 2 | no | no | no | draft：明确使用 P001 和允许的 T001/T002/T003/T006，覆盖风险、投喂限制和溶氧干预，未出现非法编号。 |
