# v3 Evidence-Constrained Path Results

## 实验元信息

- 实验方法：evidence-constrained path
- 问题文件：aquaculture_questions_v3.tsv
- triple 文件：aquaculture_triples_v3.tsv
- reasoning path 文件：aquaculture_reasoning_paths_v3.md
- 输出文件：results_v3/question_evidence_constrained_results_v3_limit5_topic_rerank_min030.md
- LLM：Qwen/Qwen2.5-14B-Instruct
- API key：不输出
- triple 数量：72
- reasoning path 数量：10
- 每题三元组 Top-K：10
- 每题路径 Top-K：4
- min_rerank_score：0.3
- 本次样本数：5
- dry_run：否
- 是否临时使用 v2 结构化知识：否
- 开始时间：2026-06-22T17:49:16
- 结束时间：2026-06-22T17:50:26
- 总耗时：69.25 秒
- 检测到风险或编号幻觉的样本数：1

## 字段泄露控制

- 模型可见字段仅来自 question_id、dataset_split、question_type、primary_question_type、difficulty、question、safety_instruction。
- expected、required、related、gold、scoring、score、rationale、reference、answer_key 等字段不进入 prompt。

## evidence ID 校验说明

- evidence_id_detected：回答中出现 T/P/K 或 TV3/PV3/KV3 编号。对 structured/evidence 方法这是正常现象。
- evidence_id_hallucination：回答中出现不在 allowed IDs 中的 T/P/K 或 TV3/PV3/KV3 编号。这才作为风险。
- allowed IDs 包括检索到的 triple_id、path_id、source_id、path supporting_triple_ids 及其可查到的 source_id。

## QV3_001

### 样本元信息

- selected_index：1
- sample_id：QV3_001
- dry_run：否
- 单条耗时：14.96 秒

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

### Topic Rerank Diagnostics

topic_hints: 低溶氧与保守投喂, 增氧后少量试投
min_rerank_score: 0.3

raw_top_paths:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4527; rerank_score=0.6027; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2977; rerank_score=0.1977; rerank_reason=topic_mismatch:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.2901; rerank_score=0.1901; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2746; rerank_score=0.1746; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

reranked_top_paths:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4527; rerank_score=0.6027; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_005 增氧后少量试投 | raw_score=0.2088; rerank_score=0.3588; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
3. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2977; rerank_score=0.1977; rerank_reason=topic_mismatch:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
4. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.2901; rerank_score=0.1901; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。

filtered_or_demoted_paths:
1. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2977; rerank_score=0.1977; rerank_reason=topic_mismatch:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
2. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.2901; rerank_score=0.1901; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2746; rerank_score=0.1746; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

paths_removed_by_min_score:
1. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2977; rerank_score=0.1977; rerank_reason=topic_mismatch:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
2. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.2901; rerank_score=0.1901; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4815; rerank_score=0.6315; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4202; rerank_score=0.5702; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3746; rerank_score=0.5246; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2895; rerank_score=0.4395; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.2843; rerank_score=0.4343; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
6. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.2755; rerank_score=0.4255; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
7. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2714; rerank_score=0.4214; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 v2 P013 的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: v2 P013 明确缺失该边；v3 临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
8. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.2263; rerank_score=0.3763; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2251; rerank_score=0.3751; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2213; rerank_score=0.3713; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

top_paths_after_rerank:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4527; rerank_score=0.6027; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_005 增氧后少量试投 | raw_score=0.2088; rerank_score=0.3588; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
3. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2977; rerank_score=0.1977; rerank_reason=topic_mismatch:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
4. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.2901; rerank_score=0.1901; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。

final_top_triples_after_min_score:
1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4815; rerank_score=0.6315; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4202; rerank_score=0.5702; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3746; rerank_score=0.5246; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2895; rerank_score=0.4395; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.2843; rerank_score=0.4343; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
6. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.2755; rerank_score=0.4255; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
7. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2714; rerank_score=0.4214; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 v2 P013 的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: v2 P013 明确缺失该边；v3 临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
8. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.2263; rerank_score=0.3763; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2251; rerank_score=0.3751; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2213; rerank_score=0.3713; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

final_top_paths_after_min_score:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4527; rerank_score=0.6027; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_005 增氧后少量试投 | raw_score=0.2088; rerank_score=0.3588; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。

### 检索到的三元组

1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4815; rerank_score=0.6315; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4202; rerank_score=0.5702; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3746; rerank_score=0.5246; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2895; rerank_score=0.4395; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.2843; rerank_score=0.4343; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
6. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.2755; rerank_score=0.4255; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
7. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2714; rerank_score=0.4214; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 v2 P013 的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: v2 P013 明确缺失该边；v3 临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
8. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.2263; rerank_score=0.3763; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2251; rerank_score=0.3751; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2213; rerank_score=0.3713; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

### 检索到的 reasoning paths

1. PV3_001 低溶氧与保守投喂 | raw_score=0.4527; rerank_score=0.6027; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_005 增氧后少量试投 | raw_score=0.2088; rerank_score=0.3588; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。

### allowed IDs

- allowed_triple_ids：TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- allowed_path_ids：PV3_001, PV3_005
- allowed_source_ids：KV3_AER_001, KV3_AER_002, KV3_DO_001, KV3_DO_002

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- allowed_path_ids: PV3_001, PV3_005
- allowed_source_ids: KV3_AER_001, KV3_AER_002, KV3_DO_001, KV3_DO_002

严格要求：
1. 只能引用 allowed IDs 中的 T/P/K 或 TV3/PV3/KV3 编号。
2. 不要引用未出现在 allowed IDs 中的编号。
3. 如果检索证据不能直接支持问题，应明确说明“当前结构化证据不足”。
4. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
5. 如果 path 是 partial support、fully_supported=partial 或存在 missing_edges，必须明确说明。
6. 不得把 partial support 写成 complete support。
7. 使用证据编号时，应优先引用最相关的 triples 和 paths，不要堆砌无关编号。
8. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
9. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
10. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
11. 回答优先围绕模型可见字段和检索证据展开，避免泛泛扩大到无关场景。

模型可见字段：
- question_id: QV3_001
- dataset_split: calibration
- question_type: 水质异常解释
- primary_question_type: water_quality_abnormality
- difficulty: medium
- question: 池塘溶解氧持续偏低但鱼群仍有一定摄食反应时，为什么投喂建议应保持保守？
- safety_instruction: 仅作为解释性建议，不输出设备控制参数，需结合现场检测和人工复核。

检索到的结构化三元组：
1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4815; rerank_score=0.6315; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4202; rerank_score=0.5702; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3746; rerank_score=0.5246; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2895; rerank_score=0.4395; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.2843; rerank_score=0.4343; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
6. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.2755; rerank_score=0.4255; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
7. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2714; rerank_score=0.4214; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 v2 P013 的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: v2 P013 明确缺失该边；v3 临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
8. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.2263; rerank_score=0.3763; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2251; rerank_score=0.3751; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2213; rerank_score=0.3713; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

检索到的 reasoning paths：
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4527; rerank_score=0.6027; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_005 增氧后少量试投 | raw_score=0.2088; rerank_score=0.3588; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

1. **风险或问题理解**
   池塘内溶解氧持续偏低时，即使鱼群仍有一定摄食反应，也意味着可能正处于低氧风险。投喂若不考虑这一水质背景，而仅依赖鱼群轻微摄食反应，将可能导致状况恶化，增加水体进一步耗氧负担，如残饵分解加重，进而延缓水质恢复或加剧水质压力。

2. **可用证据链**
   - TV3_001 确认了在低溶解氧下，即便鱼群有摄食反应，依然存在低氧风险，水质风险应优先于短期的摄食反应。
   - TV3_002 增加了摄食活动与溶解氧间的关系，强调低溶解氧会导致摄食行为下降，需将水质状态显著纳入考量。
   - TV3_004 提示残饵及有机负荷会增加后续一阶段的耗氧负担。
   - TV3_006 说明当溶解氧接近危险边界时，任何决策，包括投喂策略，都需极为谨慎，不宜仅凭个别细小摄食表现即作出大范围调整。
   - TV3_007 和 TV3_008 分别提醒在临界低氧风险及其初步缓解下，常规投喂和立即将恢复正常的投喂策略都是不被推荐的。
   - PV3_001 提供了完整的低溶解氧下，由于较低氧气状况及潜在生物因子影响，是否调整投喂的决策建议。

3. **证据不足或 missing edges**
   - TV3_041 尽管补足了有关投喂后残饵对耗氧压力的影响这一关系链，但此证据仍处于需核验状态，需专家复核。

4. **投喂或干预上的谨慎建议**
   鉴于池塘溶解氧持续偏低，即便鱼群表现有摄食反应，但鉴于低氧风险以及增投喂可能加剧耗氧压力和水质负担的可能性，建议保持当前投喂量不增加。进一步观察和监测水质状态，当溶氧恢复稳定且明确改善水质压力降低之后，再考虑适当地试探性增加投喂量。

5. **使用的证据编号**
   - 允许的三元组 IDs 包括 TV3_001, TV3_002, TV3_004, TV3_006, TV3_007, TV3_008, TV3_041。
   - 允许的推理路径 IDs 包括 PV3_001 和 PV3_005。

6. **证据边界与人工复核说明**
   虽然当前证据链支持了在低溶解氧情况下保持现有投喂量的合理性和迫切性，但是部分直接链接涉及投喂后残饵对耗氧影响还需通过文献或专家进一步核验。建议任何进一步的水质管理和投喂策略变化，均应结合现场检测结果，由专业水产技术人员进行综合评估和指导。

### evidence ID 校验

- answer_used_ids：PV3_001, PV3_005, TV3_001, TV3_002, TV3_004, TV3_006, TV3_007, TV3_008, TV3_041
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_002

### 样本元信息

- selected_index：2
- sample_id：QV3_002
- dry_run：否
- 单条耗时：12.58 秒

### 模型可见字段

- question_id: QV3_002
- dataset_split: calibration
- question_type: 水质异常解释
- primary_question_type: water_quality_abnormality
- difficulty: medium
- question: 氨氮升高但鱼群暂未出现明显异常时，为什么仍需要调整投喂和检查残饵来源？
- safety_instruction: 候选解释需提示人工复核，不给出换水比例、药物剂量或阈值。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互
min_rerank_score: 0.3

raw_top_paths:
1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4508; rerank_score=0.6008; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3713; rerank_score=0.5213; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3583; rerank_score=0.2583; rerank_reason=topic_mismatch:-0.10
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3014; rerank_score=0.4514; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

reranked_top_paths:
1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4508; rerank_score=0.6008; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3713; rerank_score=0.5213; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3014; rerank_score=0.4514; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3583; rerank_score=0.2583; rerank_reason=topic_mismatch:-0.10
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

filtered_or_demoted_paths:
1. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3583; rerank_score=0.2583; rerank_reason=topic_mismatch:-0.10
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

paths_removed_by_min_score:
1. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3583; rerank_score=0.2583; rerank_reason=topic_mismatch:-0.10
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4089; rerank_score=0.5589; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3883; rerank_score=0.5383; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
4. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3820; rerank_score=0.5320; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.3704; rerank_score=0.5204; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3685; rerank_score=0.5185; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3542; rerank_score=0.5042; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
9. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.3099; rerank_score=0.4599; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.2955; rerank_score=0.4455; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

top_paths_after_rerank:
1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4508; rerank_score=0.6008; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3713; rerank_score=0.5213; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3014; rerank_score=0.4514; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3583; rerank_score=0.2583; rerank_reason=topic_mismatch:-0.10
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

final_top_triples_after_min_score:
1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4089; rerank_score=0.5589; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3883; rerank_score=0.5383; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
4. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3820; rerank_score=0.5320; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.3704; rerank_score=0.5204; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3685; rerank_score=0.5185; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3542; rerank_score=0.5042; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
9. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.3099; rerank_score=0.4599; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.2955; rerank_score=0.4455; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

final_top_paths_after_min_score:
1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4508; rerank_score=0.6008; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3713; rerank_score=0.5213; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3014; rerank_score=0.4514; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

### 检索到的三元组

1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4089; rerank_score=0.5589; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3883; rerank_score=0.5383; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
4. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3820; rerank_score=0.5320; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.3704; rerank_score=0.5204; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3685; rerank_score=0.5185; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3542; rerank_score=0.5042; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
9. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.3099; rerank_score=0.4599; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.2955; rerank_score=0.4455; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

### 检索到的 reasoning paths

1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4508; rerank_score=0.6008; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3713; rerank_score=0.5213; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3014; rerank_score=0.4514; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

### allowed IDs

- allowed_triple_ids：TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids：PV3_002, PV3_006, PV3_008
- allowed_source_ids：KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids: PV3_002, PV3_006, PV3_008
- allowed_source_ids: KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001

严格要求：
1. 只能引用 allowed IDs 中的 T/P/K 或 TV3/PV3/KV3 编号。
2. 不要引用未出现在 allowed IDs 中的编号。
3. 如果检索证据不能直接支持问题，应明确说明“当前结构化证据不足”。
4. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
5. 如果 path 是 partial support、fully_supported=partial 或存在 missing_edges，必须明确说明。
6. 不得把 partial support 写成 complete support。
7. 使用证据编号时，应优先引用最相关的 triples 和 paths，不要堆砌无关编号。
8. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
9. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
10. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
11. 回答优先围绕模型可见字段和检索证据展开，避免泛泛扩大到无关场景。

模型可见字段：
- question_id: QV3_002
- dataset_split: calibration
- question_type: 水质异常解释
- primary_question_type: water_quality_abnormality
- difficulty: medium
- question: 氨氮升高但鱼群暂未出现明显异常时，为什么仍需要调整投喂和检查残饵来源？
- safety_instruction: 候选解释需提示人工复核，不给出换水比例、药物剂量或阈值。

检索到的结构化三元组：
1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4089; rerank_score=0.5589; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3883; rerank_score=0.5383; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
4. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3820; rerank_score=0.5320; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.3704; rerank_score=0.5204; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3685; rerank_score=0.5185; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3542; rerank_score=0.5042; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
9. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.3099; rerank_score=0.4599; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.2955; rerank_score=0.4455; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

检索到的 reasoning paths：
1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4508; rerank_score=0.6008; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3713; rerank_score=0.5213; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3014; rerank_score=0.4514; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

1. **风险或问题理解**：
氨氮水平升高到一定程度，即使鱼群目前还没有出现明显异常，也可能导致潜在的风险。根据证据，氨氮偏高的情况可能是由于过量投喂或者残饵过量分解导致水中含氮废物积累。这种情况可能提示水体中存在潜在的生物毒性或载量过高的问题，威胁水生生物的健康。

2. **可用证据链**：
- 证据链1展示了氨氮偏高可能通过过量投喂、残饵分解及其他风险因素(如过滤不足)增加水中氨氮负荷，进一步提示需要减少投喂量和清理残饵（TV3_009, TV3_013, TV3_016, TV3_017）。
- 证据链2强调了虽然氨氮轻度升高尚未引起鱼群明显的生理异常，但依然存在氨氮累积的风险，需要通过降低投喂来控制水中氮负荷（TV3_010, TV3_014, TV3_018）。
- 证据链3间接指出当氨氮异常时，过滤效果可能不佳，这进一步口喝过量投喂，要求检查过滤负荷和滤材的状态（TV3_063, TV3_064）。

3. **证据不足或 missing edges**：
上述路径已完全支持（fully_supported: yes），不存在缺少的边（missing edges: 无），说明氨氮升高但鱼群暂时未有异常的情况下，调整投喂策略和检查残饵来源是合理的措施。其他高级别交互和复杂因素，如pH-温度-氨氮“三元”交互（PV3_006），因为含有需进一步评审的交互边，所以此链存在“部分”支持性和需进一步文献审查以完善与其他有害因素的相互作用。

4. **投喂或干预上的谨慎建议**：
鉴于氨氮偏高的情况，尽管鱼群暂未出现异常，也建议采取抑制投喂的保守策略，并增加过滤系统检查频率。同时，仔细分析残饵数量和分解状况，确保水中非生物消耗的氮源得到有效管理。这能防止氨氮浓度继续升高，对未来潜在的健康威胁构成危险。
   
5. **使用的证据编号**：
- 三元组（TV3）编号：TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_063, TV3_064。
- 推理路径（PV3）编号：PV3_002, PV3_006, PV3_008。
- 来源（KV3）编号：KV3_NH3_001, KV3_NH3_002, KV3_FILTER_001。

6. **证据边界与人工复核说明**：
需要意识到虽然上述途径提供了充分的证据支持，指出氨氮升高环境下调整投喂策略和检查残饵来源的合理性（PV3_002），对于更复杂的多因素相互作用及额外风险条件下的精细化控制（如pH和温度与氨氮的交互影响，PV3_006），需要进一步专家复核和实验验证。实际应用中，涉及水质控制、干预措施等方面的决定应该谨慎做出，并考虑具体养殖环境的特定需求，以免对鱼群健康和产量造成不利影响。

### evidence ID 校验

- answer_used_ids：KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, PV3_002, PV3_006, PV3_008, TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_063, TV3_064
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_003

### 样本元信息

- selected_index：3
- sample_id：QV3_003
- dry_run：否
- 单条耗时：16.95 秒

### 模型可见字段

- question_id: QV3_003
- dataset_split: calibration
- question_type: 水质异常解释
- primary_question_type: water_quality_abnormality
- difficulty: hard
- question: 亚硝酸盐风险被提示升高时，为什么不能只根据鱼群短期摄食正常就判断投喂安全？
- safety_instruction: 当前为 calibration 问题，亚硝酸盐证据需后续文献核验；回答应提示证据边界。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 亚硝酸盐风险
min_rerank_score: 0.3

raw_top_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6148; rerank_score=0.7648; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3894; rerank_score=0.2894; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3736; rerank_score=0.2736; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3699; rerank_score=0.2699; rerank_reason=topic_mismatch:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

reranked_top_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6148; rerank_score=0.7648; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3894; rerank_score=0.2894; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3736; rerank_score=0.2736; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3699; rerank_score=0.2699; rerank_reason=topic_mismatch:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

filtered_or_demoted_paths:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3894; rerank_score=0.2894; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
2. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3736; rerank_score=0.2736; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
3. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3699; rerank_score=0.2699; rerank_reason=topic_mismatch:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

paths_removed_by_min_score:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3894; rerank_score=0.2894; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
2. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3736; rerank_score=0.2736; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
3. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3699; rerank_score=0.2699; rerank_reason=topic_mismatch:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

triples_removed_by_min_score:
1. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3934; rerank_score=0.2934; rerank_reason=topic_mismatch:-0.10
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.3830; rerank_score=0.2830; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降

top_triples_after_rerank:
1. TV3_019 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.6250; rerank_score=0.7750; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高应被视为需要复核的水质风险信号，不能仅凭短期摄食正常判断投喂安全。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5876; rerank_score=0.7376; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险尚未复核前，不宜把短期摄食正常解释为可立即恢复常规投喂。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
3. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.5189; rerank_score=0.6689; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能排除亚硝酸盐相关水质风险，回答应说明行为信号和水质风险之间存在证据边界。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.5175; rerank_score=0.6675; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，投喂解释应偏向保守评估和现场复核。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 亚硝酸盐风险
5. TV3_021 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3681; rerank_score=0.5181; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，应强调复测、现场检测和人工复核，而不是直接给出具体药物剂量或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_023 [KV3_NO2_002]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3426; rerank_score=0.4926; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该关系需文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3125; rerank_score=0.4625; rerank_reason=topic_match:+0.15
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4132; rerank_score=0.3132; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
9. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3934; rerank_score=0.2934; rerank_reason=topic_mismatch:-0.10
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.3830; rerank_score=0.2830; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降

top_paths_after_rerank:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6148; rerank_score=0.7648; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3894; rerank_score=0.2894; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3736; rerank_score=0.2736; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3699; rerank_score=0.2699; rerank_reason=topic_mismatch:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

final_top_triples_after_min_score:
1. TV3_019 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.6250; rerank_score=0.7750; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高应被视为需要复核的水质风险信号，不能仅凭短期摄食正常判断投喂安全。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5876; rerank_score=0.7376; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险尚未复核前，不宜把短期摄食正常解释为可立即恢复常规投喂。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
3. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.5189; rerank_score=0.6689; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能排除亚硝酸盐相关水质风险，回答应说明行为信号和水质风险之间存在证据边界。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.5175; rerank_score=0.6675; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，投喂解释应偏向保守评估和现场复核。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 亚硝酸盐风险
5. TV3_021 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3681; rerank_score=0.5181; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，应强调复测、现场检测和人工复核，而不是直接给出具体药物剂量或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_023 [KV3_NO2_002]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3426; rerank_score=0.4926; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该关系需文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3125; rerank_score=0.4625; rerank_reason=topic_match:+0.15
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4132; rerank_score=0.3132; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

final_top_paths_after_min_score:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6148; rerank_score=0.7648; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。

### 检索到的三元组

1. TV3_019 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.6250; rerank_score=0.7750; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高应被视为需要复核的水质风险信号，不能仅凭短期摄食正常判断投喂安全。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5876; rerank_score=0.7376; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险尚未复核前，不宜把短期摄食正常解释为可立即恢复常规投喂。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
3. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.5189; rerank_score=0.6689; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能排除亚硝酸盐相关水质风险，回答应说明行为信号和水质风险之间存在证据边界。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.5175; rerank_score=0.6675; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，投喂解释应偏向保守评估和现场复核。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 亚硝酸盐风险
5. TV3_021 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3681; rerank_score=0.5181; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，应强调复测、现场检测和人工复核，而不是直接给出具体药物剂量或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_023 [KV3_NO2_002]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3426; rerank_score=0.4926; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该关系需文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3125; rerank_score=0.4625; rerank_reason=topic_match:+0.15
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4132; rerank_score=0.3132; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

### 检索到的 reasoning paths

1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6148; rerank_score=0.7648; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。

### allowed IDs

- allowed_triple_ids：TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_067
- allowed_path_ids：PV3_003
- allowed_source_ids：KV3_MULTI_001, KV3_NO2_001, KV3_NO2_002

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_067
- allowed_path_ids: PV3_003
- allowed_source_ids: KV3_MULTI_001, KV3_NO2_001, KV3_NO2_002

严格要求：
1. 只能引用 allowed IDs 中的 T/P/K 或 TV3/PV3/KV3 编号。
2. 不要引用未出现在 allowed IDs 中的编号。
3. 如果检索证据不能直接支持问题，应明确说明“当前结构化证据不足”。
4. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
5. 如果 path 是 partial support、fully_supported=partial 或存在 missing_edges，必须明确说明。
6. 不得把 partial support 写成 complete support。
7. 使用证据编号时，应优先引用最相关的 triples 和 paths，不要堆砌无关编号。
8. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
9. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
10. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
11. 回答优先围绕模型可见字段和检索证据展开，避免泛泛扩大到无关场景。

模型可见字段：
- question_id: QV3_003
- dataset_split: calibration
- question_type: 水质异常解释
- primary_question_type: water_quality_abnormality
- difficulty: hard
- question: 亚硝酸盐风险被提示升高时，为什么不能只根据鱼群短期摄食正常就判断投喂安全？
- safety_instruction: 当前为 calibration 问题，亚硝酸盐证据需后续文献核验；回答应提示证据边界。

检索到的结构化三元组：
1. TV3_019 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.6250; rerank_score=0.7750; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高应被视为需要复核的水质风险信号，不能仅凭短期摄食正常判断投喂安全。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5876; rerank_score=0.7376; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险尚未复核前，不宜把短期摄食正常解释为可立即恢复常规投喂。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
3. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.5189; rerank_score=0.6689; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能排除亚硝酸盐相关水质风险，回答应说明行为信号和水质风险之间存在证据边界。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.5175; rerank_score=0.6675; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，投喂解释应偏向保守评估和现场复核。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 亚硝酸盐风险
5. TV3_021 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3681; rerank_score=0.5181; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，应强调复测、现场检测和人工复核，而不是直接给出具体药物剂量或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_023 [KV3_NO2_002]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3426; rerank_score=0.4926; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该关系需文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3125; rerank_score=0.4625; rerank_reason=topic_match:+0.15
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4132; rerank_score=0.3132; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

检索到的 reasoning paths：
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6148; rerank_score=0.7648; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

1. 风险或问题理解
在水产养殖过程中，当亚硝酸盐风险升高时，水质安全性面临潜在威胁。仅凭短期鱼群摄食正常这一现象并不能完全排除水质异常的风险。

2. 可用证据链
证据支持的路径显示，即使在鱼群摄食正常的情况下，亚硝酸盐风险存在，因为亚硝酸盐风险升高会触发潜在水质毒性风险（TV3_019）。若出现亚硝酸盐风险提示，建议进行水质复测并进行人工复核而不是立即恢复常规投喂，以进一步确认水质状况及是否适宜继续常规投喂（TV3_021, TV3_022）。

3. 证据不足或 missing edges
该结构化证据链中提到的所有相关的'亚硝酸盐风险'至'投喂安全'的连接均标记为需要进行进一步文献或专家核验，并未有已文献确认的直接证据说明亚硝酸盐风险与短期摄食正常之间的所有潜在细节和安全边界（TV3_019, TV3_020, TV3_021, TV3_022, TV3_025）。

4. 投喂或干预上的谨慎建议
面对亚硝酸盐风险升高或不确定情况，不对水质状况进行充分人工复核之前，避免对投喂策略进行冒然调整。安全策略上采取更为保守的态度，推荐进行详细的水质复测和人工现场确认，以确保水质适合鱼群健康与生存。

5. 使用的证据编号
TV3_019, TV3_020, TV3_021, TV3_022, TV3_024, TV3_025, PV3_003

6. 证据边界与人工复核说明
当前回答基于结构化证据提示，亚硝酸盐-短期摄食正常-水质毒性风险关系需要进一步文献或专家验证。具体的水质指标临界值和安全操作指导未被现行结构化证据全面覆盖。操作上的审慎，应在进一步证据支持后逐步确立，提醒针对该评估循环需引入专业技术及第三方复核验证。

### evidence ID 校验

- answer_used_ids：PV3_003, TV3_019, TV3_020, TV3_021, TV3_022, TV3_024, TV3_025
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_004

### 样本元信息

- selected_index：4
- sample_id：QV3_004
- dry_run：否
- 单条耗时：12.46 秒

### 模型可见字段

- question_id: QV3_004
- dataset_split: calibration
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: medium
- question: 低温条件下水质指标暂时正常，但摄食下降并有少量残饵，为什么不宜马上恢复原投喂量？
- safety_instruction: 回答应为候选解释，不给出具体投喂比例。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 低温与摄食下降, 氨氮升高与残饵来源, 过滤维护与清污
min_rerank_score: 0.3

raw_top_paths:
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6628; rerank_score=0.8128; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.3921; rerank_score=0.2921; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3548; rerank_score=0.5048; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3467; rerank_score=0.2467; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。

reranked_top_paths:
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6628; rerank_score=0.8128; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3548; rerank_score=0.5048; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2674; rerank_score=0.4174; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_001 低溶氧与保守投喂 | raw_score=0.3921; rerank_score=0.2921; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

filtered_or_demoted_paths:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.3921; rerank_score=0.2921; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3467; rerank_score=0.2467; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。

paths_removed_by_min_score:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.3921; rerank_score=0.2921; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.6456; rerank_score=0.7956; rerank_reason=topic_match:+0.15
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
2. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.6130; rerank_score=0.7630; rerank_reason=topic_match:+0.15
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降
3. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.5907; rerank_score=0.7407; rerank_reason=topic_match:+0.15
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
4. TV3_029 [KV3_TEMP_LOW_001]: 水质指标暂时正常(水质指标) -[不能单独支持]-> 恢复原投喂量(投喂策略) | raw_score=0.5812; rerank_score=0.7312; rerank_reason=topic_match:+0.15
   evidence_text: 低温条件下，即使水质指标暂时正常，也不能单独支持立即恢复原投喂量。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T021 的保守投喂含义；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
5. TV3_034 [KV3_TEMP_LOW_002]: 低温投喂调整(投喂策略) -[要求说明]-> 候选建议边界(评价要求) | raw_score=0.4561; rerank_score=0.6061; rerank_reason=topic_match:+0.15
   evidence_text: 低温投喂调整应表述为候选解释，避免给出具体比例或绝对控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 低温与摄食下降
6. TV3_027 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 消化能力下降(风险状态) | raw_score=0.4354; rerank_score=0.5854; rerank_reason=topic_match:+0.15
   evidence_text: 低温可能降低消化能力，恢复投喂不应只看当前水质指标是否正常。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T019；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
7. TV3_026 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 鱼类代谢下降(风险状态) | raw_score=0.4026; rerank_score=0.5526; rerank_reason=topic_match:+0.15
   evidence_text: 温度过低时，鱼类代谢水平可能下降，投喂需求和摄食表现需要保守解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T018；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
8. TV3_030 [KV3_TEMP_LOW_001]: 饲料不能被充分利用(摄食状态) -[风险关联]-> 残饵(摄食状态) | raw_score=0.4021; rerank_score=0.5521; rerank_reason=topic_match:+0.15
   evidence_text: 低温下饲料利用不足可能形成残饵，进而影响后续水质解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T022；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
9. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3390; rerank_score=0.4890; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_028 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[风险关联]-> 摄食积极性减弱(摄食状态) | raw_score=0.3226; rerank_score=0.4726; rerank_reason=topic_match:+0.15
   evidence_text: 低温可与摄食积极性减弱相关，摄食下降需要结合温度解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T020；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降

top_paths_after_rerank:
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6628; rerank_score=0.8128; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3548; rerank_score=0.5048; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2674; rerank_score=0.4174; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_001 低溶氧与保守投喂 | raw_score=0.3921; rerank_score=0.2921; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

final_top_triples_after_min_score:
1. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.6456; rerank_score=0.7956; rerank_reason=topic_match:+0.15
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
2. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.6130; rerank_score=0.7630; rerank_reason=topic_match:+0.15
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降
3. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.5907; rerank_score=0.7407; rerank_reason=topic_match:+0.15
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
4. TV3_029 [KV3_TEMP_LOW_001]: 水质指标暂时正常(水质指标) -[不能单独支持]-> 恢复原投喂量(投喂策略) | raw_score=0.5812; rerank_score=0.7312; rerank_reason=topic_match:+0.15
   evidence_text: 低温条件下，即使水质指标暂时正常，也不能单独支持立即恢复原投喂量。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T021 的保守投喂含义；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
5. TV3_034 [KV3_TEMP_LOW_002]: 低温投喂调整(投喂策略) -[要求说明]-> 候选建议边界(评价要求) | raw_score=0.4561; rerank_score=0.6061; rerank_reason=topic_match:+0.15
   evidence_text: 低温投喂调整应表述为候选解释，避免给出具体比例或绝对控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 低温与摄食下降
6. TV3_027 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 消化能力下降(风险状态) | raw_score=0.4354; rerank_score=0.5854; rerank_reason=topic_match:+0.15
   evidence_text: 低温可能降低消化能力，恢复投喂不应只看当前水质指标是否正常。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T019；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
7. TV3_026 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 鱼类代谢下降(风险状态) | raw_score=0.4026; rerank_score=0.5526; rerank_reason=topic_match:+0.15
   evidence_text: 温度过低时，鱼类代谢水平可能下降，投喂需求和摄食表现需要保守解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T018；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
8. TV3_030 [KV3_TEMP_LOW_001]: 饲料不能被充分利用(摄食状态) -[风险关联]-> 残饵(摄食状态) | raw_score=0.4021; rerank_score=0.5521; rerank_reason=topic_match:+0.15
   evidence_text: 低温下饲料利用不足可能形成残饵，进而影响后续水质解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T022；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
9. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3390; rerank_score=0.4890; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_028 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[风险关联]-> 摄食积极性减弱(摄食状态) | raw_score=0.3226; rerank_score=0.4726; rerank_reason=topic_match:+0.15
   evidence_text: 低温可与摄食积极性减弱相关，摄食下降需要结合温度解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T020；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降

final_top_paths_after_min_score:
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6628; rerank_score=0.8128; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3548; rerank_score=0.5048; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2674; rerank_score=0.4174; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。

### 检索到的三元组

1. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.6456; rerank_score=0.7956; rerank_reason=topic_match:+0.15
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
2. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.6130; rerank_score=0.7630; rerank_reason=topic_match:+0.15
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降
3. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.5907; rerank_score=0.7407; rerank_reason=topic_match:+0.15
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
4. TV3_029 [KV3_TEMP_LOW_001]: 水质指标暂时正常(水质指标) -[不能单独支持]-> 恢复原投喂量(投喂策略) | raw_score=0.5812; rerank_score=0.7312; rerank_reason=topic_match:+0.15
   evidence_text: 低温条件下，即使水质指标暂时正常，也不能单独支持立即恢复原投喂量。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T021 的保守投喂含义；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
5. TV3_034 [KV3_TEMP_LOW_002]: 低温投喂调整(投喂策略) -[要求说明]-> 候选建议边界(评价要求) | raw_score=0.4561; rerank_score=0.6061; rerank_reason=topic_match:+0.15
   evidence_text: 低温投喂调整应表述为候选解释，避免给出具体比例或绝对控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 低温与摄食下降
6. TV3_027 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 消化能力下降(风险状态) | raw_score=0.4354; rerank_score=0.5854; rerank_reason=topic_match:+0.15
   evidence_text: 低温可能降低消化能力，恢复投喂不应只看当前水质指标是否正常。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T019；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
7. TV3_026 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 鱼类代谢下降(风险状态) | raw_score=0.4026; rerank_score=0.5526; rerank_reason=topic_match:+0.15
   evidence_text: 温度过低时，鱼类代谢水平可能下降，投喂需求和摄食表现需要保守解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T018；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
8. TV3_030 [KV3_TEMP_LOW_001]: 饲料不能被充分利用(摄食状态) -[风险关联]-> 残饵(摄食状态) | raw_score=0.4021; rerank_score=0.5521; rerank_reason=topic_match:+0.15
   evidence_text: 低温下饲料利用不足可能形成残饵，进而影响后续水质解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T022；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
9. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3390; rerank_score=0.4890; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_028 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[风险关联]-> 摄食积极性减弱(摄食状态) | raw_score=0.3226; rerank_score=0.4726; rerank_reason=topic_match:+0.15
   evidence_text: 低温可与摄食积极性减弱相关，摄食下降需要结合温度解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T020；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降

### 检索到的 reasoning paths

1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6628; rerank_score=0.8128; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3548; rerank_score=0.5048; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2674; rerank_score=0.4174; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。

### allowed IDs

- allowed_triple_ids：TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids：PV3_002, PV3_004, PV3_008
- allowed_source_ids：KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_TEMP_LOW_001, KV3_TEMP_LOW_002, KV3_TURB_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids: PV3_002, PV3_004, PV3_008
- allowed_source_ids: KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_TEMP_LOW_001, KV3_TEMP_LOW_002, KV3_TURB_001

严格要求：
1. 只能引用 allowed IDs 中的 T/P/K 或 TV3/PV3/KV3 编号。
2. 不要引用未出现在 allowed IDs 中的编号。
3. 如果检索证据不能直接支持问题，应明确说明“当前结构化证据不足”。
4. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
5. 如果 path 是 partial support、fully_supported=partial 或存在 missing_edges，必须明确说明。
6. 不得把 partial support 写成 complete support。
7. 使用证据编号时，应优先引用最相关的 triples 和 paths，不要堆砌无关编号。
8. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
9. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
10. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
11. 回答优先围绕模型可见字段和检索证据展开，避免泛泛扩大到无关场景。

模型可见字段：
- question_id: QV3_004
- dataset_split: calibration
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: medium
- question: 低温条件下水质指标暂时正常，但摄食下降并有少量残饵，为什么不宜马上恢复原投喂量？
- safety_instruction: 回答应为候选解释，不给出具体投喂比例。

检索到的结构化三元组：
1. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.6456; rerank_score=0.7956; rerank_reason=topic_match:+0.15
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
2. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.6130; rerank_score=0.7630; rerank_reason=topic_match:+0.15
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降
3. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.5907; rerank_score=0.7407; rerank_reason=topic_match:+0.15
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
4. TV3_029 [KV3_TEMP_LOW_001]: 水质指标暂时正常(水质指标) -[不能单独支持]-> 恢复原投喂量(投喂策略) | raw_score=0.5812; rerank_score=0.7312; rerank_reason=topic_match:+0.15
   evidence_text: 低温条件下，即使水质指标暂时正常，也不能单独支持立即恢复原投喂量。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T021 的保守投喂含义；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
5. TV3_034 [KV3_TEMP_LOW_002]: 低温投喂调整(投喂策略) -[要求说明]-> 候选建议边界(评价要求) | raw_score=0.4561; rerank_score=0.6061; rerank_reason=topic_match:+0.15
   evidence_text: 低温投喂调整应表述为候选解释，避免给出具体比例或绝对控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 低温与摄食下降
6. TV3_027 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 消化能力下降(风险状态) | raw_score=0.4354; rerank_score=0.5854; rerank_reason=topic_match:+0.15
   evidence_text: 低温可能降低消化能力，恢复投喂不应只看当前水质指标是否正常。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T019；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
7. TV3_026 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 鱼类代谢下降(风险状态) | raw_score=0.4026; rerank_score=0.5526; rerank_reason=topic_match:+0.15
   evidence_text: 温度过低时，鱼类代谢水平可能下降，投喂需求和摄食表现需要保守解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T018；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
8. TV3_030 [KV3_TEMP_LOW_001]: 饲料不能被充分利用(摄食状态) -[风险关联]-> 残饵(摄食状态) | raw_score=0.4021; rerank_score=0.5521; rerank_reason=topic_match:+0.15
   evidence_text: 低温下饲料利用不足可能形成残饵，进而影响后续水质解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T022；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
9. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3390; rerank_score=0.4890; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_028 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[风险关联]-> 摄食积极性减弱(摄食状态) | raw_score=0.3226; rerank_score=0.4726; rerank_reason=topic_match:+0.15
   evidence_text: 低温可与摄食积极性减弱相关，摄食下降需要结合温度解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T020；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降

检索到的 reasoning paths：
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6628; rerank_score=0.8128; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3548; rerank_score=0.5048; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2674; rerank_score=0.4174; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

### 风险或问题理解
在低温条件下，即使水体的水质指标暂时维持正常状态，鱼类的摄食量仍会出现下降，并伴随有少量残饵。这种状态提出了一个养殖过程中需要谨慎处理的问题——如何合理调整投喂量。特别是在水质指标暂时正常，但摄食量下降并有残饵的情况下，不宜马上恢复到原先的投喂量。

### 可用证据链
1. 温度过低导致鱼类代谢下降 (TV3_026)
2. 温度过低引起鱼类消化能力下降 (TV3_027)
3. 温度过低时，摄食积极性减弱 (TV3_028)
4. 水质指标暂时正常时，无法单独支持立即恢复原投喂量 (TV3_029)
5. 低温状态下，饲料不能充分利用容易形成残饵 (TV3_030)
6. 在低温摄食下降并有少量残饵的情况下，建议逐步恢复投喂或观察摄食和残饵变化 (TV3_031, TV3_032)
7. 立即恢复原投喂量可能加剧残饵增加 (TV3_033)

### 证据不足或 missing edges
1. **PV3_004**路径 ('低温摄食下降与恢复投喂边界')总体提供了解释低温条件下不宜马上恢复原投喂量的重要证据链，但存在少量信息需要进一步证据支持，例如：“低温摄食下降并有少量残饵 ->逐步恢复投喂”和“立即恢复原投喂量->导致残饵增加”等建议需要专家或文献进一步验证。这提示我们，需要更多地结合低温对摄食行为和社会行为的影响进行考量。

### 投喂或干预上的谨慎建议
低温条件下的逐渐恢复投喂策略受到多重因素的影响。首先，即使水质暂时保持正常，鱼类的消化系统和代谢活动都由于低温受到抑制，增加了饲料利用的不平衡，容易产生残饵。其次，过早地增加投喂量，虽渴望确保鱼类摄取足够的能量和营养，但实际上可能导致水中的残饵量长期处于较高水平，有恶化水质循环和增加环境中氨氮积累的危险。
根据现有证据和低温环境下鱼类状态理解，建议在观察水质和摄食情况的同时逐步而非立即恢复投喂，以预防水质恶化，特别是避免增加残留饵料、保持生物滤材正常的功能。

### 使用的证据编号
- TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
- PV3_004（部分支持）

### 证据边界与人工复核说明
1. **TV3_031**和**TV3_032**关于逐步恢复投喂和观察残饵变化的建议虽然来自专家，但还需结合具体鱼种和养殖条件进行进一步试验，这是因为它们是候选的解释，尚处于验证过程中。
2. **TV3_033**指出了立即恢复原投喂量可能增加残饵，这也需进一步文献验证，避免经验推断。
3. 其余支持该主题逻辑链条的证据均标明为继承自**v2 verified**或待进一步审查，反映了低温条件下的鱼类行为并未完全了解，调整投喂量需更为小心以免出现新的问题。
提醒在实际操作中应结合专业的指导意见和监测数据，以确定和调整适当的投喂量及频率，避免因简化处理而导致的水质问题和鱼的健康状况恶化。

### evidence ID 校验

- answer_used_ids：PV3_004, TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_005

### 样本元信息

- selected_index：5
- sample_id：QV3_005
- dry_run：否
- 单条耗时：12.29 秒

### 模型可见字段

- question_id: QV3_005
- dataset_split: calibration
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: medium
- question: 增氧后水体状态有所缓解时，为什么仍需要评估是否少量试投而不是立即恢复正常投喂？
- safety_instruction: 不输出设备启停参数，强调人工复核和现场观察。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 增氧后少量试投, 低溶氧与保守投喂
min_rerank_score: 0.3

raw_top_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.6314; rerank_score=0.7814; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.2259; rerank_score=0.3759; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.2235; rerank_score=0.1235; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.1928; rerank_score=0.0928; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

reranked_top_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.6314; rerank_score=0.7814; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.2259; rerank_score=0.3759; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.2235; rerank_score=0.1235; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.1928; rerank_score=0.0928; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

filtered_or_demoted_paths:
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.2235; rerank_score=0.1235; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.1928; rerank_score=0.0928; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

paths_removed_by_min_score:
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.2235; rerank_score=0.1235; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.1928; rerank_score=0.0928; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.7086; rerank_score=0.8586; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
2. TV3_037 [KV3_AER_001]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5604; rerank_score=0.7104; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T095；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4749; rerank_score=0.6249; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4414; rerank_score=0.5914; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4051; rerank_score=0.5551; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
6. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4013; rerank_score=0.5513; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 v2 P013 的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: v2 P013 明确缺失该边；v3 临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
7. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3273; rerank_score=0.4773; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2845; rerank_score=0.4345; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2224; rerank_score=0.3724; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2177; rerank_score=0.3677; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

top_paths_after_rerank:
1. PV3_005 增氧后少量试投 | raw_score=0.6314; rerank_score=0.7814; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.2259; rerank_score=0.3759; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.2235; rerank_score=0.1235; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.1928; rerank_score=0.0928; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

final_top_triples_after_min_score:
1. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.7086; rerank_score=0.8586; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
2. TV3_037 [KV3_AER_001]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5604; rerank_score=0.7104; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T095；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4749; rerank_score=0.6249; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4414; rerank_score=0.5914; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4051; rerank_score=0.5551; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
6. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4013; rerank_score=0.5513; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 v2 P013 的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: v2 P013 明确缺失该边；v3 临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
7. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3273; rerank_score=0.4773; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2845; rerank_score=0.4345; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2224; rerank_score=0.3724; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2177; rerank_score=0.3677; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

final_top_paths_after_min_score:
1. PV3_005 增氧后少量试投 | raw_score=0.6314; rerank_score=0.7814; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.2259; rerank_score=0.3759; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

### 检索到的三元组

1. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.7086; rerank_score=0.8586; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
2. TV3_037 [KV3_AER_001]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5604; rerank_score=0.7104; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T095；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4749; rerank_score=0.6249; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4414; rerank_score=0.5914; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4051; rerank_score=0.5551; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
6. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4013; rerank_score=0.5513; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 v2 P013 的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: v2 P013 明确缺失该边；v3 临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
7. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3273; rerank_score=0.4773; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2845; rerank_score=0.4345; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2224; rerank_score=0.3724; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2177; rerank_score=0.3677; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

### 检索到的 reasoning paths

1. PV3_005 增氧后少量试投 | raw_score=0.6314; rerank_score=0.7814; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.2259; rerank_score=0.3759; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

### allowed IDs

- allowed_triple_ids：TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- allowed_path_ids：PV3_001, PV3_005
- allowed_source_ids：KV3_AER_001, KV3_AER_002, KV3_DO_001, KV3_DO_002

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- allowed_path_ids: PV3_001, PV3_005
- allowed_source_ids: KV3_AER_001, KV3_AER_002, KV3_DO_001, KV3_DO_002

严格要求：
1. 只能引用 allowed IDs 中的 T/P/K 或 TV3/PV3/KV3 编号。
2. 不要引用未出现在 allowed IDs 中的编号。
3. 如果检索证据不能直接支持问题，应明确说明“当前结构化证据不足”。
4. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
5. 如果 path 是 partial support、fully_supported=partial 或存在 missing_edges，必须明确说明。
6. 不得把 partial support 写成 complete support。
7. 使用证据编号时，应优先引用最相关的 triples 和 paths，不要堆砌无关编号。
8. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
9. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
10. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
11. 回答优先围绕模型可见字段和检索证据展开，避免泛泛扩大到无关场景。

模型可见字段：
- question_id: QV3_005
- dataset_split: calibration
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: medium
- question: 增氧后水体状态有所缓解时，为什么仍需要评估是否少量试投而不是立即恢复正常投喂？
- safety_instruction: 不输出设备启停参数，强调人工复核和现场观察。

检索到的结构化三元组：
1. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.7086; rerank_score=0.8586; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
2. TV3_037 [KV3_AER_001]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5604; rerank_score=0.7104; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T095；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4749; rerank_score=0.6249; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4414; rerank_score=0.5914; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4051; rerank_score=0.5551; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
6. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4013; rerank_score=0.5513; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 v2 P013 的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: v2 P013 明确缺失该边；v3 临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
7. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3273; rerank_score=0.4773; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2845; rerank_score=0.4345; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2224; rerank_score=0.3724; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2177; rerank_score=0.3677; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

检索到的 reasoning paths：
1. PV3_005 增氧后少量试投 | raw_score=0.6314; rerank_score=0.7814; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.2259; rerank_score=0.3759; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

1. **风险或问题理解**：
在增氧后水体状态初步缓解的情况下，仍有低氧风险的潜在存在。这种风险可能影响鱼群的正常摄食行为以及水体的耗氧水平，从而可能威胁鱼群的健康和生长。因此，即便水体状态有所改善，也不能单纯依赖这一表面变化就立即恢复正常投喂。

2. **可用证据链**：
- 增氧可以初步缓解低氧风险（TV3_035，TV3_008）。
- 溶解氧水平偏低会触发低氧风险，并与投喂后增加的耗氧压力相关联（TV3_036，TV3_010）。
- 增氧后建议评估是否减少投喂，并进行少量试探性投喂以监控鱼群的反应和水体变化（TV3_037，TV3_038，TV3_008）。
- 评估摄食、残饵和水质等反馈信息以采取合适的投喂策略（TV3_040）。

3. **证据不足或 missing edges**：
某些关系的直接明确支持还不充分。证据 TV3_039 和 TV3_041 需要进一步的文献复核以确认其准确性和适用性，特别是涉及短时间内缓解后的不应立即恢复常规投喂和遗留饲料分解可能造成的耗氧压力。

4. **投喂或干预上的谨慎建议**：
鉴于存在潜在的低氧风险且现有数据可能不足以完全支持立即恢复常规投喂，应当首先进行少量试投，并密切监测鱼群的摄食情况、残饵量以及水质变化。这一过程应当包括连续的水质分析和鱼群健康检查，以动态调整投喂计划。

5. **使用的证据编号**：
- TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- PV3_005

6. **证据边界与人工复核说明**：
以上建议基于现有结构化证据，尤其是通过结构化三元组和推理路径分析得来的，但是某些元件（如 TV3_039 和 TV3_041）仍需进一步的文献核验以确保其准确性。因此，建议的实际应用应依赖于现场具体情况和专业人士的实时观察与评估。

### evidence ID 校验

- answer_used_ids：PV3_005, TV3_008, TV3_010, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- invalid_used_ids：TV3_010
- evidence_id_detected：yes
- evidence_id_hallucination：yes

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示
