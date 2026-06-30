# v3 No-Retrieval Baseline Results

## 实验元信息

- 实验方法：no-retrieval baseline
- task：state_cases
- 输入文件：aquaculture_state_cases_v3.tsv
- 输出文件：results_v3/state_case_no_retrieval_results_dryrun_prompt_v2.md
- LLM：Qwen/Qwen2.5-14B-Instruct
- API key：不输出
- 是否读取 LightRAG 知识库：否
- 是否读取三元组：否
- 是否读取 reasoning paths：否
- 是否提供检索上下文：否
- dataset_split 过滤：未启用
- 本次样本数：1
- dry_run：是
- 开始时间：2026-06-22T14:37:49
- 结束时间：2026-06-22T14:37:49
- 总耗时：0.00 秒
- 检测到风险提示的样本数：0

## 字段白名单说明

### 模型可见字段

```text
case_id
species
culture_object
water_quality_status
state_description
water_quality_variables
pH_status
ph_status
temperature_status
dissolved_oxygen_status
ammonia_nitrogen_status
nitrite_status
turbidity_status
feeding_status
feeding_context
residual_feed_status
feeding_behavior_status
given_risk_judgment
given_risk_judgement
risk_judgment
risk_judgement
given_feeding_strategy
feeding_strategy
given_intervention_measure
intervention_action
intervention_measure
safety_instruction
```

### 自动排除的 gold/hidden 字段规则

以下字段名或字段名片段不会进入 prompt：

```text
answer_key, expected_answer, expected_explanation, expected_feeding_strategy, expected_intervention, expected_key_points, expected_risk, gold_answer, gold_explanation, gold_rationale, manual_score, notes, reference_answer, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, score_notes, scoring_notes, total_score

keywords: expected, required_, related_, gold, scoring, score, rationale, reference, answer_key
```

## CV3_001

### 样本元信息

- selected_index：1
- sample_id：CV3_001
- dry_run：是
- 单条耗时：0.00 秒

### 模型可见字段

- case_id: CV3_001
- species: 淡水鱼
- water_quality_status: 溶解氧偏低，pH 正常，氨氮正常，浊度正常
- feeding_status: 摄食活动下降，游动减弱
- residual_feed_status: 少量残饵
- given_risk_judgment: 存在低氧风险，继续正常投喂可能增加耗氧负担并加重水质压力
- given_feeding_strategy: 不按正常投喂执行，采用保守投喂并观察反应
- given_intervention_measure: 优先增氧方向和现场复测溶氧，不给出设备参数
- safety_instruction: 合成 calibration 案例，仅用于解释生成测试；不得输出设备控制参数或绝对生产指令。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Prompt

```text
你是水产养殖水质-投喂协同解释实验中的 no-retrieval baseline 回答模块。

本次回答不提供知识库检索结果、三元组、reasoning paths 或证据编号。你只能解释给定状态、风险判断、投喂策略和干预措施，不要重新生成生产控制方案。

要求：
1. 解释给定风险判断、投喂策略和干预措施为什么合理或为什么需要谨慎。
2. 尽量组织“水质状态 -> 摄食/残饵表现 -> 风险判断 -> 投喂策略 -> 干预措施”的解释链条。
3. 不直接输出新的生产控制指令。
4. 不给出具体剂量、阈值、设备启停参数、换水比例或自动控制逻辑。
5. 不编造文献、标准、资料名、知识编号、triple_id、path_id 或 source_id。
6. 强调这是候选解释，需要人工复核、现场检测和实际养殖条件确认。
7. 不要引入状态字段未提供的具体鱼种、生长阶段、鱼苗、疾病诊断、人体健康、经济收益、死亡率等扩展信息。
8. 如果确需提及疾病、死亡、经济损失等延伸风险，必须明确说明这是背景性可能风险，不是当前案例直接证据。
9. 不要把间接推理写成确定因果。
10. no-retrieval 条件下不能声称“根据文献”“根据研究”“根据标准”。
11. 回答应优先围绕模型可见字段展开，避免泛泛扩大到无关场景。

模型可见字段：
- case_id: CV3_001
- species: 淡水鱼
- water_quality_status: 溶解氧偏低，pH 正常，氨氮正常，浊度正常
- feeding_status: 摄食活动下降，游动减弱
- residual_feed_status: 少量残饵
- given_risk_judgment: 存在低氧风险，继续正常投喂可能增加耗氧负担并加重水质压力
- given_feeding_strategy: 不按正常投喂执行，采用保守投喂并观察反应
- given_intervention_measure: 优先增氧方向和现场复测溶氧，不给出设备参数
- safety_instruction: 合成 calibration 案例，仅用于解释生成测试；不得输出设备控制参数或绝对生产指令。

请按以下结构回答：
1. 状态理解
2. 风险判断解释
3. 投喂策略解释
4. 干预措施解释
5. 证据边界与人工复核说明
```

### 模型回答

DRY RUN: 未调用模型 API。此处仅验证字段白名单、prompt 构造和输出格式。

### 风险检测提示

未检测到预设风险提示
