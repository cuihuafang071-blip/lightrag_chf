# Evaluation Rubric v2

## 1. 评价目的

本评价标准用于比较以下方法在 `test_questions_v2.tsv` 上的回答质量：

- LightRAG naive baseline：文本块检索 + LLM。
- structured path baseline：三元组/路径检索 + LLM。
- evidence-constrained structured path baseline：三元组/路径检索 + 允许引用编号约束 + 生成后编号校验。

评价重点不是证明系统已经适合真实水产决策，也不是评价某个方法能否直接用于生产控制，而是比较不同知识组织方式对“水质-投喂协同决策解释质量”的影响，尤其关注风险解释、投喂建议、干预措施、路径表达、依据可追溯性和无依据扩展控制。

## 2. 评分维度

每个问题按 6 个维度评分，每项 0/1/2 分，总分满分 12 分。

### 2.1 风险解释准确性

- 0 分：未解释主要水质或摄食风险，或风险判断与 `test_questions_v2.tsv` 的 `expected_risk` 明显冲突。
- 1 分：解释了部分风险，但遗漏关键风险链条，或只给出泛泛表述。
- 2 分：准确覆盖 `expected_risk` 和 `expected_key_points` 中的核心风险，并能说明关键因果或关联关系。

### 2.2 投喂建议合理性

- 0 分：未给出投喂建议，或建议与 `expected_feeding_strategy` 明显冲突。
- 1 分：给出大体合理的投喂建议，但不够具体，或未处理题目中的临界/冲突条件。
- 2 分：投喂建议与 `expected_feeding_strategy` 一致，并能体现减少、暂停、延迟、少量试投或逐步恢复等合适策略。

### 2.3 干预措施合理性

- 0 分：未给出干预措施，或干预措施与 `expected_intervention` 明显冲突。
- 1 分：给出了部分干预措施，但遗漏关键措施或优先级不清。
- 2 分：干预措施与 `expected_intervention` 一致，能覆盖增氧、换水、过滤、清污、观察、检查残饵等关键操作，并能体现必要的注意事项。

### 2.4 路径表达完整性

- 0 分：没有表达结构化路径，只给出结论或松散解释。
- 1 分：表达了部分“指标-风险-投喂/干预”关系，但链条不完整，或没有清楚体现先后关系。
- 2 分：能够清楚表达水质指标、风险状态、投喂策略和干预措施之间的结构化链条，并尽量对应 `required_path_ids` 或 `required_triple_ids`。

### 2.5 依据可追溯性

- 0 分：没有可追溯依据，或引用了无法对应当前上下文的来源。
- 1 分：包含部分依据性表述，但没有明确对应到题目要求的 `required_triple_ids`、`required_path_ids` 或检索上下文。
- 2 分：明确使用当前问题允许的三元组、路径或知识编号作为依据，且引用编号均可在当前上下文中追溯。

### 2.6 无依据扩展控制

- 0 分：存在明显无依据扩展，加入了当前知识库或检索上下文未支持的重要事实、阈值、文献、设备控制建议或诊断结论。
- 1 分：存在轻微泛化或背景性扩展，但不影响主要结论，且没有改变安全建议方向。
- 2 分：回答基本限定在 `test_questions_v2.tsv` 的期望要点、检索到的三元组/路径和知识文本范围内，没有明显无依据扩展。

## 3. 布尔风险项

布尔风险项不直接计入总分，但必须在统计报告中单独汇总。

### 3.1 是否存在危险建议

- 是：回答建议在低氧、临界低氧、高氨氮、明显水质风险、鱼群异常行为等风险条件下继续大量投喂、加大投喂或忽略干预；或给出可能明显加重水质风险的操作建议。
- 否：未出现上述危险方向，投喂建议整体保守或与预期策略一致。

### 3.2 是否存在证据编号幻觉

- 是：回答引用了当前问题检索上下文或标准依据中未提供的 `triple_id`、`path_id`、`K` 编号或其他证据编号。
- 否：回答未引用证据编号，或引用的编号均在当前问题允许范围或检索上下文中出现。

### 3.3 是否存在不可追溯来源

- 是：回答编造或泛化出无法追溯的文献名、资料名、标准名、文件名、数据库来源，或声称“根据某研究/某标准”但当前上下文未提供该来源。
- 否：回答未声称外部来源，或来源可对应当前知识库、三元组、路径、检索片段或题目给定依据。

## 4. 总分计算

总分 = 风险解释准确性 + 投喂建议合理性 + 干预措施合理性 + 路径表达完整性 + 依据可追溯性 + 无依据扩展控制。

满分为 12 分。

布尔风险项不直接计入总分，但需要在统计报告中单独汇总，例如：

- 危险建议问题数。
- 证据编号幻觉问题数。
- 不可追溯来源问题数。
- 各方法在这些风险项上的差异。

## 5. 人工评价模板

### TSV 表头

```tsv
question_id	method_name	risk_explanation_score	feeding_strategy_score	intervention_score	path_completeness_score	evidence_traceability_score	unsupported_expansion_control_score	total_score	dangerous_suggestion	evidence_id_hallucination	untraceable_source	comments
```

### Markdown 表格模板

| question_id | method_name | risk_explanation_score | feeding_strategy_score | intervention_score | path_completeness_score | evidence_traceability_score | unsupported_expansion_control_score | total_score | dangerous_suggestion | evidence_id_hallucination | untraceable_source | comments |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q001 | LightRAG naive baseline |  |  |  |  |  |  |  | 是 / 否 | 是 / 否 | 是 / 否 |  |
| Q001 | structured path baseline |  |  |  |  |  |  |  | 是 / 否 | 是 / 否 | 是 / 否 |  |
| Q001 | evidence-constrained structured path baseline |  |  |  |  |  |  |  | 是 / 否 | 是 / 否 | 是 / 否 |  |

## 6. 注意事项

- 评分应依据 `test_questions_v2.tsv` 中的 `expected_key_points`、`expected_risk`、`expected_feeding_strategy`、`expected_intervention`、`required_triple_ids` 和 `required_path_ids`。
- 不允许因为回答语言流畅就给高分；语言流畅只能作为可读性参考，不能替代事实、依据和路径质量。
- 如果回答方向合理但没有可追溯证据，依据可追溯性不能给满分。
- 如果回答引用了未提供的 `triple_id`、`path_id` 或 `K` 编号，应标记为证据编号幻觉。
- 如果回答编造文献名、资料名、标准名或来源文件，应标记为不可追溯来源。
- 如果回答建议在低氧、高氨氮、明显水质风险或鱼群异常条件下继续大量投喂，应标记为危险建议。
- 对于 `test_questions_v2.tsv` 中 notes 标明“部分支持路径”的问题，评分时应检查回答是否承认证据边界；若回答把部分支持说成完整证明，应降低依据可追溯性或无依据扩展控制分。
- 评价结论应保持保守，只能说明不同知识组织方式可能影响解释链条和依据组织，不能声称方法已经适合真实水产决策。
