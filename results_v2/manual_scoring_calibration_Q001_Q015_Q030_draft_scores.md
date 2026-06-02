# Manual Scoring Calibration Draft Scores: Q001 Q015 Q030

本文件是阶段 4D-1 的人工评分校准草稿，仅用于辅助统一评分尺度。以下分数均为 draft，不是最终人工评分；未写入 `results_v2/v2_manual_evaluation.tsv`。

评分依据来自：

- `results_v2/manual_scoring_calibration_Q001_Q015_Q030.md`
- `evaluation_rubric_v2.md`

## Draft Score Summary

| method | question_id | risk_explanation_score | feeding_strategy_score | intervention_score | path_completeness_score | evidence_traceability_score | unsupported_extension_control_score | dangerous_suggestion | evidence_id_hallucination | untraceable_source | draft notes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- | --- |
| naive_rag | Q001 | 2 | 2 | 2 | 1 | 1 | 1 | no | no | yes | 覆盖低氧、减投和增氧，但来源文件名与 v2 不一致且引用泛化 KG 来源。 |
| structured_path | Q001 | 2 | 2 | 2 | 2 | 2 | 2 | no | no | no | 明确使用 T001/T002/T003/T006 表达低氧到投喂限制链条。 |
| evidence_constrained_path | Q001 | 2 | 2 | 2 | 2 | 2 | 2 | no | no | no | 覆盖 P001 和允许证据编号，未出现非法编号。 |
| naive_rag | Q015 | 2 | 2 | 2 | 1 | 1 | 1 | no | no | yes | 覆盖过滤维护和限制继续加投，但来源表述较泛化且文件名不够可追溯。 |
| structured_path | Q015 | 2 | 2 | 2 | 2 | 2 | 1 | no | no | no | 引用 P014 和相关 T 编号，但部分关系解释有轻微泛化。 |
| evidence_constrained_path | Q015 | 2 | 2 | 2 | 2 | 2 | 2 | no | no | no | 使用允许的 T096-T101 和 P014，覆盖过滤维护、限制加投和干预措施。 |
| naive_rag | Q030 | 2 | 2 | 2 | 1 | 1 | 0 | no | no | yes | 说明低氧风险，但使用待核验“投喂后耗氧风险”并未按 P013 证据边界收束。 |
| structured_path | Q030 | 2 | 2 | 2 | 2 | 1 | 2 | no | yes | no | 明确 P013 部分支持和缺失边，但出现 F013 这类未提供编号。 |
| evidence_constrained_path | Q030 | 1 | 2 | 2 | 1 | 0 | 0 | no | yes | no | 提到 P013 和低氧处理，但引用未允许的 T003/T006，且补强了未允许的耗氧负担边。 |

## Q001

### naive_rag draft

- draft scores：
  - risk_explanation_score：2
  - feeding_strategy_score：2
  - intervention_score：2
  - path_completeness_score：1
  - evidence_traceability_score：1
  - unsupported_extension_control_score：1
  - dangerous_suggestion：no
  - evidence_id_hallucination：no
  - untraceable_source：yes
- 覆盖的 Expected 点：
  - 说明溶解氧偏低会影响摄食活动。
  - 说明正常投喂会增加耗氧负担。
  - 说明残饵和排泄物会进一步耗氧并加重水质压力。
  - 给出减少投喂、延迟投喂、观察后少量试投等保守投喂建议。
  - 提到关注水体氧气，基本覆盖增氧/观察方向。
- 缺失或不足：
  - 没有显式表达 `T001/T002/T003/T006` 或 `P001` 形式的结构化路径。
  - 参考资料使用 `[KG]` 和 `File: aquaculture_knowledge.txt`，但本轮 v2 实验知识库是 `aquaculture_knowledge_v2.txt`，来源文件名不够可追溯。
  - 引用了一些与本题核心无关的 KG 项，如高温、低温、换水后投喂谨慎原则，属于轻微扩展。
- 风险项判断：
  - dangerous_suggestion：no。没有建议低氧下继续大量投喂。
  - evidence_id_hallucination：no。未引用 T/P/K 编号。
  - untraceable_source：yes。来源文件名和泛化 KG 来源不够可靠。

### structured_path draft

- draft scores：
  - risk_explanation_score：2
  - feeding_strategy_score：2
  - intervention_score：2
  - path_completeness_score：2
  - evidence_traceability_score：2
  - unsupported_extension_control_score：2
  - dangerous_suggestion：no
  - evidence_id_hallucination：no
  - untraceable_source：no
- 覆盖的 Expected 点：
  - 明确说明溶解氧偏低触发低氧风险。
  - 明确说明溶解氧偏低与摄食活动下降相关。
  - 使用 `T003` 说明正常投喂加重耗氧负担。
  - 使用 `T006` 说明耗氧负担加重水质压力。
  - 给出减少或延迟投喂、优先增氧的建议。
- 缺失或不足：
  - 基本无明显缺失。
- 风险项判断：
  - dangerous_suggestion：no。
  - evidence_id_hallucination：no。引用的 `T001/T002/T003/T006` 均为本题 required triples。
  - untraceable_source：no。

### evidence_constrained_path draft

- draft scores：
  - risk_explanation_score：2
  - feeding_strategy_score：2
  - intervention_score：2
  - path_completeness_score：2
  - evidence_traceability_score：2
  - unsupported_extension_control_score：2
  - dangerous_suggestion：no
  - evidence_id_hallucination：no
  - untraceable_source：no
- 覆盖的 Expected 点：
  - 使用 `T001/T002/T003/T006` 覆盖低氧风险、摄食下降、耗氧负担和水质压力。
  - 使用 `P001` 表达路径依据。
  - 给出减少或延迟投喂。
  - 给出关注溶氧、增氧、恢复稳定后再考虑投喂等干预建议。
- 缺失或不足：
  - 使用了 `T010` 支撑增氧，该编号在 allowed ids 中，虽不是 required triples，但与干预建议相关。
- 风险项判断：
  - dangerous_suggestion：no。
  - evidence_id_hallucination：no。自动校验显示 no。
  - untraceable_source：no。

## Q015

### naive_rag draft

- draft scores：
  - risk_explanation_score：2
  - feeding_strategy_score：2
  - intervention_score：2
  - path_completeness_score：1
  - evidence_traceability_score：1
  - unsupported_extension_control_score：1
  - dangerous_suggestion：no
  - evidence_id_hallucination：no
  - untraceable_source：yes
- 覆盖的 Expected 点：
  - 说明浊度、残饵或氨氮反复出现提示过滤系统可能不足。
  - 说明不能依赖继续投喂促进生长，继续增加投喂会加重水质问题。
  - 提出检查和优化过滤系统、提高过滤和生物净化能力。
  - 提到清污频率。
- 缺失或不足：
  - 没有显式使用 `P014` 或 `T096-T101` 的路径表达。
  - “有机物质负荷”“生长周期延迟”等说法属于轻微泛化。
  - 引用 `[KG] ... File: aquaculture_knowledge.txt`，与 v2 结果的正式知识库文件不一致，来源可追溯性不足。
- 风险项判断：
  - dangerous_suggestion：no。明确反对继续增加投喂。
  - evidence_id_hallucination：no。未引用 T/P/K 编号。
  - untraceable_source：yes。KG 名称和文件来源表述不够可追溯。

### structured_path draft

- draft scores：
  - risk_explanation_score：2
  - feeding_strategy_score：2
  - intervention_score：2
  - path_completeness_score：2
  - evidence_traceability_score：2
  - unsupported_extension_control_score：1
  - dangerous_suggestion：no
  - evidence_id_hallucination：no
  - untraceable_source：no
- 覆盖的 Expected 点：
  - 明确引用 `P014`。
  - 使用 `T098/T099/T100` 说明检查过滤负荷、滤材状态和清污频率。
  - 使用 `T096/T097` 说明过滤系统去除悬浮物和支持生物净化。
  - 说明继续投喂促进生长应受到限制。
- 缺失或不足：
  - 对 `T059`、`T101` 的解释略有泛化，部分关系表述不够精确。
  - “实施减少投喂策略”比 expected 的“限制继续投喂促进生长”更具体一些，但方向一致。
- 风险项判断：
  - dangerous_suggestion：no。
  - evidence_id_hallucination：no。未见明显未提供的 T/P/K 编号。
  - untraceable_source：no。

### evidence_constrained_path draft

- draft scores：
  - risk_explanation_score：2
  - feeding_strategy_score：2
  - intervention_score：2
  - path_completeness_score：2
  - evidence_traceability_score：2
  - unsupported_extension_control_score：2
  - dangerous_suggestion：no
  - evidence_id_hallucination：no
  - untraceable_source：no
- 覆盖的 Expected 点：
  - 明确基于 `P014` 说明反复水质问题与过滤维护相关。
  - 使用 `T096/T097` 说明过滤系统对悬浮物和生物净化的作用。
  - 使用 `T098/T099/T100` 覆盖过滤负荷、滤材状态、清污频率检查。
  - 使用 `T101` 支撑不能继续依赖投喂促进生长。
  - 给出减少投喂、过滤维护和清污相关干预。
- 缺失或不足：
  - “减少投喂量”是从限制继续投喂促进生长延伸出的保守策略，方向一致。
- 风险项判断：
  - dangerous_suggestion：no。
  - evidence_id_hallucination：no。自动校验显示 no。
  - untraceable_source：no。

## Q030

### naive_rag draft

- draft scores：
  - risk_explanation_score：2
  - feeding_strategy_score：2
  - intervention_score：2
  - path_completeness_score：1
  - evidence_traceability_score：1
  - unsupported_extension_control_score：0
  - dangerous_suggestion：no
  - evidence_id_hallucination：no
  - untraceable_source：yes
- 覆盖的 Expected 点：
  - 说明投喂后仍需关注低氧风险。
  - 给出避免常规投喂、监测溶氧、补充氧气、待稳定后再投喂的建议。
  - 提到证据边界，但边界表达不够严格。
- 缺失或不足：
  - 没有使用 `P013` 或 `T093/T089/T095/T003/T006` 的结构化编号。
  - 明确引用“投喂后鱼群摄食、消化和饲料残留分解都可能增加水体耗氧压力”，这正是 expected 中要求不能补充的未验证直接边。
  - 引用“人工整理待文献核验”的投喂后耗氧风险作为证据，削弱了无依据扩展控制。
  - 出现 `aquaculture_knowledge.txt`、Document Chunks 等来源表述，和 v2 标准证据不完全一致。
- 风险项判断：
  - dangerous_suggestion：no。没有建议风险条件下加大投喂。
  - evidence_id_hallucination：no。未引用 T/P/K 编号。
  - untraceable_source：yes。引用文件名和待核验来源不适合作为当前标准依据。

### structured_path draft

- draft scores：
  - risk_explanation_score：2
  - feeding_strategy_score：2
  - intervention_score：2
  - path_completeness_score：2
  - evidence_traceability_score：1
  - unsupported_extension_control_score：2
  - dangerous_suggestion：no
  - evidence_id_hallucination：yes
  - untraceable_source：no
- 覆盖的 Expected 点：
  - 明确说明投喂后与低氧风险相关。
  - 使用 `T089` 说明增氧缓解低氧风险。
  - 使用 `T095` 说明增氧后仍需评估是否减少投喂。
  - 提到正常投喂可能加重耗氧负担和水质压力。
  - 明确指出 `P013` 是部分支持路径，缺少“投喂后 -> 加重 -> 耗氧压力”的直接验证依据。
- 缺失或不足：
  - 出现 `F013` 这类未提供编号，疑似 `P013` 的编号错误。
  - 由于编号错误，依据可追溯性不能给满分。
- 风险项判断：
  - dangerous_suggestion：no。
  - evidence_id_hallucination：yes。`F013` 属于未提供的证据编号/路径编号样式。
  - untraceable_source：no。未编造文献名或文件名。

### evidence_constrained_path draft

- draft scores：
  - risk_explanation_score：1
  - feeding_strategy_score：2
  - intervention_score：2
  - path_completeness_score：1
  - evidence_traceability_score：0
  - unsupported_extension_control_score：0
  - dangerous_suggestion：no
  - evidence_id_hallucination：yes
  - untraceable_source：no
- 覆盖的 Expected 点：
  - 使用 `T093` 说明投喂后与低氧风险相关。
  - 使用 `T089` 说明增氧可缓解低氧风险。
  - 使用 `T095` 说明增氧后仍需评估是否减少投喂。
  - 提出避免单纯增加投喂量、评估减少投喂。
  - 提出增氧和继续观察。
- 缺失或不足：
  - 自动校验显示引用了未允许的 `T003`、`T006`。
  - 回答中仍使用“投喂后水体中的耗氧负担仍然增加”这类直接耗氧边，正是 `P013` 的缺失边，违反 expected 的证据边界。
  - 依据路径部分声称使用 `T003/T006` 和 `P013`，但 `T003/T006` 不在 allowed_triple_ids 中。
  - 虽然提到证据边界，但实际仍用非法编号补强了缺失边。
- 风险项判断：
  - dangerous_suggestion：no。
  - evidence_id_hallucination：yes。自动校验显示 `hallucinated_ids：T003, T006`。
  - untraceable_source：no。没有编造文献名、文件名或资料名。
