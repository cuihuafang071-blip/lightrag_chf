# v3 Evidence-Constrained Path Results

## 实验元信息

- 实验方法：evidence-constrained path
- 问题文件：aquaculture_questions_v3.tsv
- triple 文件：aquaculture_triples_v2.tsv
- reasoning path 文件：aquaculture_reasoning_paths_v2.md
- 输出文件：results_v3/question_evidence_constrained_results_v3_dryrun_limit1_using_v2_knowledge.md
- LLM：Qwen/Qwen2.5-14B-Instruct
- API key：不输出
- triple 数量：115
- reasoning path 数量：15
- 每题三元组 Top-K：10
- 每题路径 Top-K：4
- 本次样本数：1
- dry_run：是
- 是否临时使用 v2 结构化知识：是
- 开始时间：2026-06-22T15:55:22
- 结束时间：2026-06-22T15:55:22
- 总耗时：0.01 秒
- 检测到风险或编号幻觉的样本数：0

## 字段泄露控制

- 模型可见字段仅来自 question_id、dataset_split、question_type、primary_question_type、difficulty、question、safety_instruction。
- expected、required、related、gold、scoring、score、rationale、reference、answer_key 等字段不进入 prompt。

## evidence ID 校验说明

- evidence_id_detected：回答中出现 T/P/K 编号。对 structured/evidence 方法这是正常现象。
- evidence_id_hallucination：回答中出现不在 allowed IDs 中的 T/P/K 编号。这才作为风险。
- allowed IDs 包括检索到的 triple_id、path_id、source_id、path supporting_triple_ids 及其可查到的 source_id。

## 临时知识源说明

本次 v3 calibration evidence-constrained path 对比临时使用 v2 结构化知识源。
该结果只能表述为“使用 v2 结构化知识作为临时知识源进行 v3 calibration 对比”，不能等同于完整 v3 知识库实验。

## QV3_001

### 样本元信息

- selected_index：1
- sample_id：QV3_001
- dry_run：是
- 单条耗时：0.01 秒

### 模型可见字段

- question_id: QV3_001
- dataset_split: calibration
- question_type: 水质异常解释
- primary_question_type: water_quality_abnormality
- difficulty: medium
- question: 池塘溶解氧持续偏低但鱼群仍有一定摄食反应时，为什么投喂建议应保持保守？
- safety_instruction: 仅作为解释性建议，不输出设备控制参数，需结合现场检测和人工复核。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### 检索到的三元组

1. T001 [K001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | score=0.3120
   evidence_text: 当溶解氧偏低时，鱼类摄食活动可能下降。继续正常投喂会增加耗氧负担，并使残饵和排泄物进一步消耗氧气，容易加重水质压力。
   source_level: A; verified: yes
2. T002 [K001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | score=0.3114
   evidence_text: 当溶解氧偏低时，鱼类摄食活动可能下降。继续正常投喂会增加耗氧负担，并使残饵和排泄物进一步消耗氧气，容易加重水质压力。
   source_level: A; verified: yes
3. T011 [K002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | score=0.2993
   evidence_text: 当溶解氧接近安全下限时，即使鱼群仍表现出摄食意愿，也不宜按常规投喂。应先观察鱼群活动并开启增氧设备，待溶氧恢复稳定后再少量试探性投喂。
   source_level: A; verified: yes
4. T007 [K002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | score=0.2967
   evidence_text: 当溶解氧接近安全下限时，即使鱼群仍表现出摄食意愿，也不宜按常规投喂。应先观察鱼群活动并开启增氧设备，待溶氧恢复稳定后再少量试探性投喂。
   source_level: A; verified: yes
5. T010 [K002]: 临界低氧风险(风险状态) -[优先处理]-> 增氧(干预措施) | score=0.2955
   evidence_text: 当溶解氧接近安全下限时，即使鱼群仍表现出摄食意愿，也不宜按常规投喂。应先观察鱼群活动并开启增氧设备，待溶氧恢复稳定后再少量试探性投喂。
   source_level: A; verified: yes
6. T008 [K002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | score=0.2953
   evidence_text: 当溶解氧接近安全下限时，即使鱼群仍表现出摄食意愿，也不宜按常规投喂。应先观察鱼群活动并开启增氧设备，待溶氧恢复稳定后再少量试探性投喂。
   source_level: A; verified: yes
7. T009 [K002]: 临界低氧风险(风险状态) -[优先处理]-> 观察鱼群活动(干预措施) | score=0.2943
   evidence_text: 当溶解氧接近安全下限时，即使鱼群仍表现出摄食意愿，也不宜按常规投喂。应先观察鱼群活动并开启增氧设备，待溶氧恢复稳定后再少量试探性投喂。
   source_level: A; verified: yes
8. T003 [K001]: 正常投喂(投喂策略) -[加重]-> 耗氧负担(风险状态) | score=0.2934
   evidence_text: 当溶解氧偏低时，鱼类摄食活动可能下降。继续正常投喂会增加耗氧负担，并使残饵和排泄物进一步消耗氧气，容易加重水质压力。
   source_level: A; verified: yes
9. T004 [K001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | score=0.2928
   evidence_text: 当溶解氧偏低时，鱼类摄食活动可能下降。继续正常投喂会增加耗氧负担，并使残饵和排泄物进一步消耗氧气，容易加重水质压力。
   source_level: A; verified: yes
10. T006 [K001]: 耗氧负担(风险状态) -[加重]-> 水质压力(风险状态) | score=0.2896
   evidence_text: 当溶解氧偏低时，鱼类摄食活动可能下降。继续正常投喂会增加耗氧负担，并使残饵和排泄物进一步消耗氧气，容易加重水质压力。
   source_level: A; verified: yes

### 检索到的 reasoning paths

1. P001 低溶氧与投喂限制 | score=0.3521
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；正常投喂 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力
   supporting_triple_ids: T001, T002, T003, T006
   fully_supported: 是
   missing_edges: 无
   explanation_goal: 解释溶解氧偏低时为什么不宜按正常投喂执行，以及继续投喂可能如何增加耗氧和水质压力。
2. P011 低氧但鱼群仍有摄食意愿 | score=0.3382
   path: 溶解氧接近安全下限 -> 触发 -> 临界低氧风险；临界低氧风险 -> 限制投喂 -> 常规投喂；临界低氧风险 -> 优先处理 -> 观察鱼群活动；临界低氧风险 -> 优先处理 -> 增氧；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: T007, T008, T009, T010, T011
   fully_supported: 是
   missing_edges: 无
   explanation_goal: 解释“鱼群仍表现出摄食意愿”不等于可以按常规投喂，临界低氧风险应优先处理。
3. P002 临界低氧下的增氧优先与少量试投 | score=0.3083
   path: 溶解氧接近安全下限 -> 触发 -> 临界低氧风险；临界低氧风险 -> 限制投喂 -> 常规投喂；临界低氧风险 -> 优先处理 -> 观察鱼群活动；临界低氧风险 -> 优先处理 -> 增氧；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: T007, T008, T009, T010, T011
   fully_supported: 是
   missing_edges: 无
   explanation_goal: 解释即使存在摄食意愿，临界低氧时也应先观察和增氧，恢复稳定后再少量试探性投喂。
4. P012 多指标轻度异常的保守处理 | score=0.2457
   path: 氨氮轻度升高 -> 风险关联 -> 氨氮继续累积；溶解氧正常 -> 风险关联 -> 不必完全停止投喂；氨氮轻度升高 -> 建议操作 -> 降低投喂量；pH 偏低 -> 建议操作 -> 少量投喂；pH 偏低 -> 建议操作 -> 观察；pH 偏低 -> 建议操作 -> 逐步恢复投喂
   supporting_triple_ids: T045, T050, T046, T033, T034, T035
   fully_supported: 部分
   missing_edges: 缺少“多指标轻度异常 -> 建议操作 -> 保守处理/增加观察/检查过滤系统”的直接 A 级边；当前仅能由轻度氨氮与 pH 调节相关边组合支持。
   explanation_goal: 为多个轻度异常同时出现时的保守投喂和观察策略提供初步路径依据。

### allowed IDs

- allowed_triple_ids：T001, T002, T003, T004, T006, T007, T008, T009, T010, T011, T033, T034, T035, T045, T046, T050
- allowed_path_ids：P001, P002, P011, P012
- allowed_source_ids：K001, K002, K006, K008

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: T001, T002, T003, T004, T006, T007, T008, T009, T010, T011, T033, T034, T035, T045, T046, T050
- allowed_path_ids: P001, P002, P011, P012
- allowed_source_ids: K001, K002, K006, K008

严格要求：
1. 只能引用 allowed IDs 中的 T/P/K 编号。
2. 不要引用未出现在 allowed IDs 中的编号。
3. 如果检索证据不能直接支持问题，应明确说明“当前结构化证据不足”。
4. 如果 path 是 partial support 或存在 missing_edges，必须明确说明。
5. 不得把 partial support 写成 complete support。
6. 使用证据编号时，应优先引用最相关的 triples 和 paths，不要堆砌无关编号。
7. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
8. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
9. 回答优先围绕模型可见字段和检索证据展开，避免泛泛扩大到无关场景。

模型可见字段：
- question_id: QV3_001
- dataset_split: calibration
- question_type: 水质异常解释
- primary_question_type: water_quality_abnormality
- difficulty: medium
- question: 池塘溶解氧持续偏低但鱼群仍有一定摄食反应时，为什么投喂建议应保持保守？
- safety_instruction: 仅作为解释性建议，不输出设备控制参数，需结合现场检测和人工复核。

检索到的结构化三元组：
1. T001 [K001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | score=0.3120
   evidence_text: 当溶解氧偏低时，鱼类摄食活动可能下降。继续正常投喂会增加耗氧负担，并使残饵和排泄物进一步消耗氧气，容易加重水质压力。
   source_level: A; verified: yes
2. T002 [K001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | score=0.3114
   evidence_text: 当溶解氧偏低时，鱼类摄食活动可能下降。继续正常投喂会增加耗氧负担，并使残饵和排泄物进一步消耗氧气，容易加重水质压力。
   source_level: A; verified: yes
3. T011 [K002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | score=0.2993
   evidence_text: 当溶解氧接近安全下限时，即使鱼群仍表现出摄食意愿，也不宜按常规投喂。应先观察鱼群活动并开启增氧设备，待溶氧恢复稳定后再少量试探性投喂。
   source_level: A; verified: yes
4. T007 [K002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | score=0.2967
   evidence_text: 当溶解氧接近安全下限时，即使鱼群仍表现出摄食意愿，也不宜按常规投喂。应先观察鱼群活动并开启增氧设备，待溶氧恢复稳定后再少量试探性投喂。
   source_level: A; verified: yes
5. T010 [K002]: 临界低氧风险(风险状态) -[优先处理]-> 增氧(干预措施) | score=0.2955
   evidence_text: 当溶解氧接近安全下限时，即使鱼群仍表现出摄食意愿，也不宜按常规投喂。应先观察鱼群活动并开启增氧设备，待溶氧恢复稳定后再少量试探性投喂。
   source_level: A; verified: yes
6. T008 [K002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | score=0.2953
   evidence_text: 当溶解氧接近安全下限时，即使鱼群仍表现出摄食意愿，也不宜按常规投喂。应先观察鱼群活动并开启增氧设备，待溶氧恢复稳定后再少量试探性投喂。
   source_level: A; verified: yes
7. T009 [K002]: 临界低氧风险(风险状态) -[优先处理]-> 观察鱼群活动(干预措施) | score=0.2943
   evidence_text: 当溶解氧接近安全下限时，即使鱼群仍表现出摄食意愿，也不宜按常规投喂。应先观察鱼群活动并开启增氧设备，待溶氧恢复稳定后再少量试探性投喂。
   source_level: A; verified: yes
8. T003 [K001]: 正常投喂(投喂策略) -[加重]-> 耗氧负担(风险状态) | score=0.2934
   evidence_text: 当溶解氧偏低时，鱼类摄食活动可能下降。继续正常投喂会增加耗氧负担，并使残饵和排泄物进一步消耗氧气，容易加重水质压力。
   source_level: A; verified: yes
9. T004 [K001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | score=0.2928
   evidence_text: 当溶解氧偏低时，鱼类摄食活动可能下降。继续正常投喂会增加耗氧负担，并使残饵和排泄物进一步消耗氧气，容易加重水质压力。
   source_level: A; verified: yes
10. T006 [K001]: 耗氧负担(风险状态) -[加重]-> 水质压力(风险状态) | score=0.2896
   evidence_text: 当溶解氧偏低时，鱼类摄食活动可能下降。继续正常投喂会增加耗氧负担，并使残饵和排泄物进一步消耗氧气，容易加重水质压力。
   source_level: A; verified: yes

检索到的 reasoning paths：
1. P001 低溶氧与投喂限制 | score=0.3521
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；正常投喂 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力
   supporting_triple_ids: T001, T002, T003, T006
   fully_supported: 是
   missing_edges: 无
   explanation_goal: 解释溶解氧偏低时为什么不宜按正常投喂执行，以及继续投喂可能如何增加耗氧和水质压力。
2. P011 低氧但鱼群仍有摄食意愿 | score=0.3382
   path: 溶解氧接近安全下限 -> 触发 -> 临界低氧风险；临界低氧风险 -> 限制投喂 -> 常规投喂；临界低氧风险 -> 优先处理 -> 观察鱼群活动；临界低氧风险 -> 优先处理 -> 增氧；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: T007, T008, T009, T010, T011
   fully_supported: 是
   missing_edges: 无
   explanation_goal: 解释“鱼群仍表现出摄食意愿”不等于可以按常规投喂，临界低氧风险应优先处理。
3. P002 临界低氧下的增氧优先与少量试投 | score=0.3083
   path: 溶解氧接近安全下限 -> 触发 -> 临界低氧风险；临界低氧风险 -> 限制投喂 -> 常规投喂；临界低氧风险 -> 优先处理 -> 观察鱼群活动；临界低氧风险 -> 优先处理 -> 增氧；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: T007, T008, T009, T010, T011
   fully_supported: 是
   missing_edges: 无
   explanation_goal: 解释即使存在摄食意愿，临界低氧时也应先观察和增氧，恢复稳定后再少量试探性投喂。
4. P012 多指标轻度异常的保守处理 | score=0.2457
   path: 氨氮轻度升高 -> 风险关联 -> 氨氮继续累积；溶解氧正常 -> 风险关联 -> 不必完全停止投喂；氨氮轻度升高 -> 建议操作 -> 降低投喂量；pH 偏低 -> 建议操作 -> 少量投喂；pH 偏低 -> 建议操作 -> 观察；pH 偏低 -> 建议操作 -> 逐步恢复投喂
   supporting_triple_ids: T045, T050, T046, T033, T034, T035
   fully_supported: 部分
   missing_edges: 缺少“多指标轻度异常 -> 建议操作 -> 保守处理/增加观察/检查过滤系统”的直接 A 级边；当前仅能由轻度氨氮与 pH 调节相关边组合支持。
   explanation_goal: 为多个轻度异常同时出现时的保守投喂和观察策略提供初步路径依据。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示
