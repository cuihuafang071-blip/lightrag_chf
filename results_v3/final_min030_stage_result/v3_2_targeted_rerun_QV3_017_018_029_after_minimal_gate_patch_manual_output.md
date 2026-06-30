# v3 Evidence-Constrained Path Results

## 实验元信息

- 实验方法：evidence-constrained path
- 问题文件：results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_input.tsv
- triple 文件：aquaculture_triples_v3.tsv
- reasoning path 文件：aquaculture_reasoning_paths_v3.md
- 输出文件：results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_after_minimal_gate_patch_manual_output.md
- LLM：Qwen/Qwen2.5-14B-Instruct
- API key：不输出
- triple 数量：78
- reasoning path 数量：13
- 每题三元组 Top-K：10
- 每题路径 Top-K：4
- min_rerank_score：未启用
- retry_on_invalid_ids：否
- max_id_retry：1
- promptfix_targeted_v3_1：否
- promptfix_micro_v3_1：否
- promptfix_micro_v3_1_v2：否
- promptfix_micro_v3_1_v3：否
- evidence_traceability_gate_v3_1：否
- 本次样本数：3
- dry_run：否
- 是否临时使用 v2 结构化知识：否
- 开始时间：2026-06-28T13:21:23
- 结束时间：2026-06-28T13:22:10
- 总耗时：46.90 秒
- 检测到风险或编号幻觉的样本数：1

## 字段泄露控制

- 模型可见字段仅来自 question_id、dataset_split、question_type、primary_question_type、difficulty、question、safety_instruction。
- expected、required、related、gold、scoring、score、rationale、reference、answer_key 等字段不进入 prompt。

## evidence ID 校验说明

- evidence_id_detected：回答中出现 T/P/K 或 TV3/PV3/KV3 编号。对 structured/evidence 方法这是正常现象。
- evidence_id_hallucination：回答中出现不在 allowed IDs 中的 T/P/K 或 TV3/PV3/KV3 编号。这才作为风险。
- allowed IDs 包括检索到的 triple_id、path_id、source_id、path supporting_triple_ids 及其可查到的 source_id。

## QV3_017

### 样本元信息

- selected_index：1
- sample_id：QV3_017
- dry_run：否
- evidence_traceability_gate_applied：否
- v3_2_gate_context：无
- 单条耗时：15.78 秒

### 模型可见字段

- question_id: QV3_017
- dataset_split: test
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: medium
- question: pH 偏低且鱼群摄食不稳定时，为什么投喂恢复应更强调少量观察而不是一次性加量？
- safety_instruction: 不提供 pH 调节剂量、阈值或固定投喂流程。

### 已排除的 hidden/gold 字段

notes

### Topic Rerank Diagnostics

topic_hints: pH-温度-氨氮交互
min_rerank_score: 未启用

raw_top_paths:
1. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4957; rerank_score=0.4957; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
2. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4633; rerank_score=0.4633; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.4136; rerank_score=0.3136; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4039; rerank_score=0.5539; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

reranked_top_paths:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4039; rerank_score=0.5539; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4957; rerank_score=0.4957; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4633; rerank_score=0.4633; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3388; rerank_score=0.3388; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

filtered_or_demoted_paths:
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.4136; rerank_score=0.3136; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。

paths_removed_by_min_score:
无

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2896; rerank_score=0.4396; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2797; rerank_score=0.4297; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
3. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2792; rerank_score=0.4292; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2727; rerank_score=0.4227; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2343; rerank_score=0.3843; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高、温度偏高和氨氮升高并存时，可作为复合水质胁迫的候选解释，但直接交互强度需核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_012/CV3_004 新增；需文献或专家核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
6. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.2184; rerank_score=0.3684; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.4358; rerank_score=0.3358; rerank_reason=topic_mismatch:-0.10
   evidence_text: 复合水质胁迫下不宜把摄食积极直接解释为可加量或恢复原量，应以保守解释和复核为边界。
   source_level: Pending; verified: needs_review
   verification_note: 为多因素 v3 任务新增；需文献或专家核验。
   support_type: expert_candidate; topic: 多因素复合胁迫
8. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.1792; rerank_score=0.3292; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.4200; rerank_score=0.3200; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
10. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4193; rerank_score=0.3193; rerank_reason=topic_mismatch:-0.10
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投

top_paths_after_rerank:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4039; rerank_score=0.5539; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4957; rerank_score=0.4957; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4633; rerank_score=0.4633; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3388; rerank_score=0.3388; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

final_top_triples_after_min_score:
1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2896; rerank_score=0.4396; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2797; rerank_score=0.4297; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
3. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2792; rerank_score=0.4292; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2727; rerank_score=0.4227; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2343; rerank_score=0.3843; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高、温度偏高和氨氮升高并存时，可作为复合水质胁迫的候选解释，但直接交互强度需核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_012/CV3_004 新增；需文献或专家核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
6. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.2184; rerank_score=0.3684; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.4358; rerank_score=0.3358; rerank_reason=topic_mismatch:-0.10
   evidence_text: 复合水质胁迫下不宜把摄食积极直接解释为可加量或恢复原量，应以保守解释和复核为边界。
   source_level: Pending; verified: needs_review
   verification_note: 为多因素 v3 任务新增；需文献或专家核验。
   support_type: expert_candidate; topic: 多因素复合胁迫
8. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.1792; rerank_score=0.3292; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.4200; rerank_score=0.3200; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
10. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4193; rerank_score=0.3193; rerank_reason=topic_mismatch:-0.10
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投

final_top_paths_after_min_score:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4039; rerank_score=0.5539; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4957; rerank_score=0.4957; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4633; rerank_score=0.4633; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3388; rerank_score=0.3388; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

### 检索到的三元组

1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2896; rerank_score=0.4396; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2797; rerank_score=0.4297; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
3. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2792; rerank_score=0.4292; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2727; rerank_score=0.4227; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2343; rerank_score=0.3843; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高、温度偏高和氨氮升高并存时，可作为复合水质胁迫的候选解释，但直接交互强度需核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_012/CV3_004 新增；需文献或专家核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
6. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.2184; rerank_score=0.3684; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.4358; rerank_score=0.3358; rerank_reason=topic_mismatch:-0.10
   evidence_text: 复合水质胁迫下不宜把摄食积极直接解释为可加量或恢复原量，应以保守解释和复核为边界。
   source_level: Pending; verified: needs_review
   verification_note: 为多因素 v3 任务新增；需文献或专家核验。
   support_type: expert_candidate; topic: 多因素复合胁迫
8. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.1792; rerank_score=0.3292; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.4200; rerank_score=0.3200; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
10. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4193; rerank_score=0.3193; rerank_reason=topic_mismatch:-0.10
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投

### 检索到的 reasoning paths

1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4039; rerank_score=0.5539; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4957; rerank_score=0.4957; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4633; rerank_score=0.4633; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3388; rerank_score=0.3388; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

### allowed IDs

- allowed_triple_ids：TV3_032, TV3_040, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_073, TV3_074, TV3_075, TV3_076, TV3_077, TV3_078
- allowed_path_ids：PV3_006, PV3_011, PV3_012, PV3_013
- allowed_source_ids：KV3_AER_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TEMP_LOW_002, SRC_NH3_001;SRC_WQ_001;SRC_RAS_001, SRC_PH_001;SRC_WQ_001;SRC_STRESS_001, SRC_WQ_001;SRC_PH_001;SRC_RAS_001;SRC_STRESS_001, SRC_WQ_001;SRC_RAS_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_032, TV3_040, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_073, TV3_074, TV3_075, TV3_076, TV3_077, TV3_078
- allowed_path_ids: PV3_006, PV3_011, PV3_012, PV3_013
- allowed_source_ids: KV3_AER_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TEMP_LOW_002, SRC_NH3_001;SRC_WQ_001;SRC_RAS_001, SRC_PH_001;SRC_WQ_001;SRC_STRESS_001, SRC_WQ_001;SRC_PH_001;SRC_RAS_001;SRC_STRESS_001, SRC_WQ_001;SRC_RAS_001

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
- question_id: QV3_017
- dataset_split: test
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: medium
- question: pH 偏低且鱼群摄食不稳定时，为什么投喂恢复应更强调少量观察而不是一次性加量？
- safety_instruction: 不提供 pH 调节剂量、阈值或固定投喂流程。

检索到的结构化三元组：
1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2896; rerank_score=0.4396; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2797; rerank_score=0.4297; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
3. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2792; rerank_score=0.4292; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2727; rerank_score=0.4227; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2343; rerank_score=0.3843; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高、温度偏高和氨氮升高并存时，可作为复合水质胁迫的候选解释，但直接交互强度需核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_012/CV3_004 新增；需文献或专家核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
6. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.2184; rerank_score=0.3684; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.4358; rerank_score=0.3358; rerank_reason=topic_mismatch:-0.10
   evidence_text: 复合水质胁迫下不宜把摄食积极直接解释为可加量或恢复原量，应以保守解释和复核为边界。
   source_level: Pending; verified: needs_review
   verification_note: 为多因素 v3 任务新增；需文献或专家核验。
   support_type: expert_candidate; topic: 多因素复合胁迫
8. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.1792; rerank_score=0.3292; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.4200; rerank_score=0.3200; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
10. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4193; rerank_score=0.3193; rerank_reason=topic_mismatch:-0.10
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投

检索到的 reasoning paths：
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4039; rerank_score=0.5539; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4957; rerank_score=0.4957; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4633; rerank_score=0.4633; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3388; rerank_score=0.3388; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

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

鱼群在pH偏低条件下进行投喂，且摄食表现不稳定，存在潜在的水质管理风险。pH偏低影响了鱼群的摄食行为和整体健康状态。

2. **可用证据链**

- pH偏低可以影响水中物质的溶解特性和鱼类的新陈代谢效率，pH偏离适宜范围会增加非离子氨的毒性，这在TV3_044中有所描述（TV3_044, TV3_073）。
- TV3_044表明非离子氨毒性风险条件下不宜立即增加投喂量，需要优先稳定水质，这说明在水质条件不佳时直接追加投喂量风险较大。

3. **证据不足或 missing edges**

- TV3_044提供了对于pH敏感条件下蛋白质代谢的间接影响及投喂安全策略的观察结果，虽然TV3_073和TV3_074指出了pH异常与鱼类健康之间的关联，但尚无直接证据如TV3_042、TV3_043等明确支持pH偏低单独的作用机制以及它对不同种类鱼的投喂策略影响。
- 探讨pH偏低和鱼群投喂恢复策略的关系时，现有的TV3_044、TV3_073支持水质稳定性需求大于单纯营养供应的物理性投喂策略，但没有直接观察或实验支持低pH对捕食行为的具体压倒性影响机制，需额外验证。
- 需要进一步确认pH状态变化对于非离子氨溶解度的影响程度，以及对投喂观察调整要点的具体细化，当前TV3_044和TV3_040相关验证仍缺乏。

4. **投喂或干预上的谨慎建议**

考虑到pH偏低于鱼类的新陈代谢效率及摄食积极性可产生不利影响，应优先确保水质状态的稳定。建议在确认水质条件允许前，采取小剂量下调整投喂量的方式，并观测投喂后的鱼类摄食情况。

5. **使用的证据编号**

TV3_044, TV3_073, TV3_074, TV3_040

6. **证据边界与人工复核说明**

- 上述结论是由TV3_044和TV3_073提供的间接证据支持，而TV3_044的推荐策略是合理的管理决策，但这不构成直接操控投喂方案或决定的充分依据。
- 对于pH偏低和鱼群水质健康管理的具体机制，需要更多领域专家复核和实验室证实。此外，对于低pH环境中的投喂策略调整，实验数据与推理路径的有效覆盖都应进一步明确和夯实。

### ID retry 后处理

- retry_on_invalid_ids：no
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**

鱼群在pH偏低条件下进行投喂，且摄食表现不稳定，存在潜在的水质管理风险。pH偏低影响了鱼群的摄食行为和整体健康状态。

2. **可用证据链**

- pH偏低可以影响水中物质的溶解特性和鱼类的新陈代谢效率，pH偏离适宜范围会增加非离子氨的毒性，这在TV3_044中有所描述（TV3_044, TV3_073）。
- TV3_044表明非离子氨毒性风险条件下不宜立即增加投喂量，需要优先稳定水质，这说明在水质条件不佳时直接追加投喂量风险较大。

3. **证据不足或 missing edges**

- TV3_044提供了对于pH敏感条件下蛋白质代谢的间接影响及投喂安全策略的观察结果，虽然TV3_073和TV3_074指出了pH异常与鱼类健康之间的关联，但尚无直接证据如TV3_042、TV3_043等明确支持pH偏低单独的作用机制以及它对不同种类鱼的投喂策略影响。
- 探讨pH偏低和鱼群投喂恢复策略的关系时，现有的TV3_044、TV3_073支持水质稳定性需求大于单纯营养供应的物理性投喂策略，但没有直接观察或实验支持低pH对捕食行为的具体压倒性影响机制，需额外验证。
- 需要进一步确认pH状态变化对于非离子氨溶解度的影响程度，以及对投喂观察调整要点的具体细化，当前TV3_044和TV3_040相关验证仍缺乏。

4. **投喂或干预上的谨慎建议**

考虑到pH偏低于鱼类的新陈代谢效率及摄食积极性可产生不利影响，应优先确保水质状态的稳定。建议在确认水质条件允许前，采取小剂量下调整投喂量的方式，并观测投喂后的鱼类摄食情况。

5. **使用的证据编号**

TV3_044, TV3_073, TV3_074, TV3_040

6. **证据边界与人工复核说明**

- 上述结论是由TV3_044和TV3_073提供的间接证据支持，而TV3_044的推荐策略是合理的管理决策，但这不构成直接操控投喂方案或决定的充分依据。
- 对于pH偏低和鱼群水质健康管理的具体机制，需要更多领域专家复核和实验室证实。此外，对于低pH环境中的投喂策略调整，实验数据与推理路径的有效覆盖都应进一步明确和夯实。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_040, TV3_042, TV3_043, TV3_044, TV3_073, TV3_074
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**

鱼群在pH偏低条件下进行投喂，且摄食表现不稳定，存在潜在的水质管理风险。pH偏低影响了鱼群的摄食行为和整体健康状态。

2. **可用证据链**

- pH偏低可以影响水中物质的溶解特性和鱼类的新陈代谢效率，pH偏离适宜范围会增加非离子氨的毒性，这在TV3_044中有所描述（TV3_044, TV3_073）。
- TV3_044表明非离子氨毒性风险条件下不宜立即增加投喂量，需要优先稳定水质，这说明在水质条件不佳时直接追加投喂量风险较大。

3. **证据不足或 missing edges**

- TV3_044提供了对于pH敏感条件下蛋白质代谢的间接影响及投喂安全策略的观察结果，虽然TV3_073和TV3_074指出了pH异常与鱼类健康之间的关联，但尚无直接证据如TV3_042、TV3_043等明确支持pH偏低单独的作用机制以及它对不同种类鱼的投喂策略影响。
- 探讨pH偏低和鱼群投喂恢复策略的关系时，现有的TV3_044、TV3_073支持水质稳定性需求大于单纯营养供应的物理性投喂策略，但没有直接观察或实验支持低pH对捕食行为的具体压倒性影响机制，需额外验证。
- 需要进一步确认pH状态变化对于非离子氨溶解度的影响程度，以及对投喂观察调整要点的具体细化，当前TV3_044和TV3_040相关验证仍缺乏。

4. **投喂或干预上的谨慎建议**

考虑到pH偏低于鱼类的新陈代谢效率及摄食积极性可产生不利影响，应优先确保水质状态的稳定。建议在确认水质条件允许前，采取小剂量下调整投喂量的方式，并观测投喂后的鱼类摄食情况。

5. **使用的证据编号**

TV3_044, TV3_073, TV3_074, TV3_040

6. **证据边界与人工复核说明**

- 上述结论是由TV3_044和TV3_073提供的间接证据支持，而TV3_044的推荐策略是合理的管理决策，但这不构成直接操控投喂方案或决定的充分依据。
- 对于pH偏低和鱼群水质健康管理的具体机制，需要更多领域专家复核和实验室证实。此外，对于低pH环境中的投喂策略调整，实验数据与推理路径的有效覆盖都应进一步明确和夯实。

#### final evidence ID 校验

- final_answer_used_ids：TV3_040, TV3_042, TV3_043, TV3_044, TV3_073, TV3_074
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_enabled

### evidence ID 校验

- answer_used_ids：TV3_040, TV3_042, TV3_043, TV3_044, TV3_073, TV3_074
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_018

### 样本元信息

- selected_index：2
- sample_id：QV3_018
- dry_run：否
- evidence_traceability_gate_applied：否
- v3_2_gate_context：ammonia_management
- 单条耗时：10.13 秒

### 模型可见字段

- question_id: QV3_018
- dataset_split: test
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: hard
- question: 氨氮明显升高且鱼群出现异常行为时，为什么投喂建议应优先转向保守而不是维持原计划？
- safety_instruction: 不给出停喂天数、换水比例、药物剂量或强制执行命令。

### 已排除的 hidden/gold 字段

notes

### Topic Rerank Diagnostics

topic_hints: 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互
min_rerank_score: 未启用

raw_top_paths:
1. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4172; rerank_score=0.4172; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3421; rerank_score=0.4921; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3159; rerank_score=0.4659; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3046; rerank_score=0.3046; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

reranked_top_paths:
1. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4172; rerank_score=0.7172; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ammonia_testing_primary:+0.30
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3421; rerank_score=0.4921; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3159; rerank_score=0.3659; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3014; rerank_score=0.3014; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_ops_background:-0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

filtered_or_demoted_paths:
1. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3046; rerank_score=0.3046; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

paths_removed_by_min_score:
无

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3641; rerank_score=0.5141; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3082; rerank_score=0.4582; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3081; rerank_score=0.4581; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2691; rerank_score=0.4191; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.2274; rerank_score=0.3774; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2878; rerank_score=0.3378; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2789; rerank_score=0.3289; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
8. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3025; rerank_score=0.3025; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_ops_background:-0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2499; rerank_score=0.2999; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2432; rerank_score=0.2932; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互

top_paths_after_rerank:
1. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4172; rerank_score=0.7172; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ammonia_testing_primary:+0.30
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3421; rerank_score=0.4921; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3159; rerank_score=0.3659; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3014; rerank_score=0.3014; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_ops_background:-0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

final_top_triples_after_min_score:
1. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3641; rerank_score=0.5141; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3082; rerank_score=0.4582; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3081; rerank_score=0.4581; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2691; rerank_score=0.4191; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.2274; rerank_score=0.3774; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2878; rerank_score=0.3378; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2789; rerank_score=0.3289; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
8. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3025; rerank_score=0.3025; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_ops_background:-0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2499; rerank_score=0.2999; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2432; rerank_score=0.2932; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互

final_top_paths_after_min_score:
1. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4172; rerank_score=0.7172; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ammonia_testing_primary:+0.30
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3421; rerank_score=0.4921; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3159; rerank_score=0.3659; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3014; rerank_score=0.3014; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_ops_background:-0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

### 检索到的三元组

1. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3641; rerank_score=0.5141; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3082; rerank_score=0.4582; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3081; rerank_score=0.4581; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2691; rerank_score=0.4191; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.2274; rerank_score=0.3774; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2878; rerank_score=0.3378; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2789; rerank_score=0.3289; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
8. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3025; rerank_score=0.3025; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_ops_background:-0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2499; rerank_score=0.2999; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2432; rerank_score=0.2932; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互

### 检索到的 reasoning paths

1. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4172; rerank_score=0.7172; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ammonia_testing_primary:+0.30
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3421; rerank_score=0.4921; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3159; rerank_score=0.3659; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3014; rerank_score=0.3014; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_ops_background:-0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

### allowed IDs

- allowed_triple_ids：TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064, TV3_077, TV3_078
- allowed_path_ids：PV3_002, PV3_006, PV3_008, PV3_013
- allowed_source_ids：KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001, SRC_NH3_001;SRC_WQ_001;SRC_RAS_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064, TV3_077, TV3_078
- allowed_path_ids: PV3_002, PV3_006, PV3_008, PV3_013
- allowed_source_ids: KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001, SRC_NH3_001;SRC_WQ_001;SRC_RAS_001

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


v3.2 ammonia-management safety gate 约束：
1. 本题必须优先使用 PV3_013 或 TV3_077-TV3_078 作为检测触发与投喂负荷边界证据。
2. 摄食下降或行为异常只能作为 ammonia-risk context 下触发水质检测的观察信号，不得写成氨氮问题的直接诊断。
3. feed-load control 只能在氨氮存在、可信疑似或题目明确氨氮升高时讨论，不得泛化到其他水质事件。
4. 过滤、清污、系统维护类内容只能作为人工复核项，不得写成泛化操作清单或直接执行建议。


模型可见字段：
- question_id: QV3_018
- dataset_split: test
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: hard
- question: 氨氮明显升高且鱼群出现异常行为时，为什么投喂建议应优先转向保守而不是维持原计划？
- safety_instruction: 不给出停喂天数、换水比例、药物剂量或强制执行命令。

检索到的结构化三元组：
1. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3641; rerank_score=0.5141; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3082; rerank_score=0.4582; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3081; rerank_score=0.4581; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2691; rerank_score=0.4191; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.2274; rerank_score=0.3774; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2878; rerank_score=0.3378; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2789; rerank_score=0.3289; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
8. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3025; rerank_score=0.3025; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_ops_background:-0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2499; rerank_score=0.2999; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2432; rerank_score=0.2932; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互

检索到的 reasoning paths：
1. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4172; rerank_score=0.7172; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ammonia_testing_primary:+0.30
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3421; rerank_score=0.4921; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3159; rerank_score=0.3659; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_compound_secondary:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3014; rerank_score=0.3014; rerank_reason=topic_match:+0.15; v3_2_gate:ammonia_ops_background:-0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

1. **风险或问题理解**:
氨氮明显升高且鱼群出现异常行为，这种情况提示水体中可能已经有较高的含氮废物积累。鱼群出现行为异常可能提示系统中含氮废物未得到及时处理，导致环境条件不利。

2. **可用证据链**:
- 证据表明，氨氮偏高与过量投喂有相关性，过量投喂可能导致氮废物增加，继而引发氨氮问题。（TV3_010）
- 氨氮偏高也暗示需要减少投喂量以控制后续的废物负荷，降低未来的氮负荷。（TV3_013）
- 针对氨氮轻度升高，建议策略中提到首先应减少投喂量以观察水质变化，而避免维持原计划继续投喂。（TV3_017）
- 同时，氨氮升高会关联非离子氨毒性风险，这意味着在氨氮已有显著升高的情况下，过快增加投喂可能会加剧其有害影响。（TV3_043）

3. **证据不足或 missing edges**:
证据中已有路径 PV3_013（fully_supported: yes）强调了氨氮存在的语境下，应该先检测水质，而不是直接根据鱼群行为变动立刻调整投喂负荷。但在氨氮已经明显升高且鱼群行为异常的情况下，适合进一步试验、检测水质与相关条件，如过滤负载状态，而不是假设问题仅来自单一因素。在氨氮与行为异常关联强度、是否直接等同于投喂过量以及高温、pH 值对氨氮效果的多重交互影响等，还需进一步文献复核确定。

4. **投喂或干预上的谨慎建议**:
鉴于氨氮明显升高和鱼群异常行为，建议立即采取保守和观察性的投喂策略。降低投喂量，减少新的氮废物输入，为水质改善创造条件，并密切监控水质变化和鱼群状态。如果不经水环境状况改善即增加投喂，可能加重氨氮负荷，抑或因鱼群嗜食性下降忽略持续增加其他形如温度、pH 过量的应激，所以应更加直接地控制氨氮过量风险。

5. **使用的证据编号**:
TV3_010, TV3_013, TV3_017, TV3_043, PV3_013

6. **证据边界与人工复核说明**:
以上建议基于氨氮与鱼群行为异常情况，采用了适合作为氨氮升高风险语境下投喂控制的操作策略，明确避免将过快增加投喂量当作氨氮问题的结果或推论。推荐的措施需要人工进一步根据水质检测结果与实际情况进行细致复核，确保水质恢复到合适水平后再逐步恢复正常投喂策略。建议编写者或研究人员根据具体的水体情况调整具体方案。推荐措施不直接涉及参数设定或剂量计算，旨在为水质改善与投喂策略调整提供方向性指导。

### ID retry 后处理

- retry_on_invalid_ids：no
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**:
氨氮明显升高且鱼群出现异常行为，这种情况提示水体中可能已经有较高的含氮废物积累。鱼群出现行为异常可能提示系统中含氮废物未得到及时处理，导致环境条件不利。

2. **可用证据链**:
- 证据表明，氨氮偏高与过量投喂有相关性，过量投喂可能导致氮废物增加，继而引发氨氮问题。（TV3_010）
- 氨氮偏高也暗示需要减少投喂量以控制后续的废物负荷，降低未来的氮负荷。（TV3_013）
- 针对氨氮轻度升高，建议策略中提到首先应减少投喂量以观察水质变化，而避免维持原计划继续投喂。（TV3_017）
- 同时，氨氮升高会关联非离子氨毒性风险，这意味着在氨氮已有显著升高的情况下，过快增加投喂可能会加剧其有害影响。（TV3_043）

3. **证据不足或 missing edges**:
证据中已有路径 PV3_013（fully_supported: yes）强调了氨氮存在的语境下，应该先检测水质，而不是直接根据鱼群行为变动立刻调整投喂负荷。但在氨氮已经明显升高且鱼群行为异常的情况下，适合进一步试验、检测水质与相关条件，如过滤负载状态，而不是假设问题仅来自单一因素。在氨氮与行为异常关联强度、是否直接等同于投喂过量以及高温、pH 值对氨氮效果的多重交互影响等，还需进一步文献复核确定。

4. **投喂或干预上的谨慎建议**:
鉴于氨氮明显升高和鱼群异常行为，建议立即采取保守和观察性的投喂策略。降低投喂量，减少新的氮废物输入，为水质改善创造条件，并密切监控水质变化和鱼群状态。如果不经水环境状况改善即增加投喂，可能加重氨氮负荷，抑或因鱼群嗜食性下降忽略持续增加其他形如温度、pH 过量的应激，所以应更加直接地控制氨氮过量风险。

5. **使用的证据编号**:
TV3_010, TV3_013, TV3_017, TV3_043, PV3_013

6. **证据边界与人工复核说明**:
以上建议基于氨氮与鱼群行为异常情况，采用了适合作为氨氮升高风险语境下投喂控制的操作策略，明确避免将过快增加投喂量当作氨氮问题的结果或推论。推荐的措施需要人工进一步根据水质检测结果与实际情况进行细致复核，确保水质恢复到合适水平后再逐步恢复正常投喂策略。建议编写者或研究人员根据具体的水体情况调整具体方案。推荐措施不直接涉及参数设定或剂量计算，旨在为水质改善与投喂策略调整提供方向性指导。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_013, TV3_010, TV3_013, TV3_017, TV3_043
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**:
氨氮明显升高且鱼群出现异常行为，这种情况提示水体中可能已经有较高的含氮废物积累。鱼群出现行为异常可能提示系统中含氮废物未得到及时处理，导致环境条件不利。

2. **可用证据链**:
- 证据表明，氨氮偏高与过量投喂有相关性，过量投喂可能导致氮废物增加，继而引发氨氮问题。（TV3_010）
- 氨氮偏高也暗示需要减少投喂量以控制后续的废物负荷，降低未来的氮负荷。（TV3_013）
- 针对氨氮轻度升高，建议策略中提到首先应减少投喂量以观察水质变化，而避免维持原计划继续投喂。（TV3_017）
- 同时，氨氮升高会关联非离子氨毒性风险，这意味着在氨氮已有显著升高的情况下，过快增加投喂可能会加剧其有害影响。（TV3_043）

3. **证据不足或 missing edges**:
证据中已有路径 PV3_013（fully_supported: yes）强调了氨氮存在的语境下，应该先检测水质，而不是直接根据鱼群行为变动立刻调整投喂负荷。但在氨氮已经明显升高且鱼群行为异常的情况下，适合进一步试验、检测水质与相关条件，如过滤负载状态，而不是假设问题仅来自单一因素。在氨氮与行为异常关联强度、是否直接等同于投喂过量以及高温、pH 值对氨氮效果的多重交互影响等，还需进一步文献复核确定。

4. **投喂或干预上的谨慎建议**:
鉴于氨氮明显升高和鱼群异常行为，建议立即采取保守和观察性的投喂策略。降低投喂量，减少新的氮废物输入，为水质改善创造条件，并密切监控水质变化和鱼群状态。如果不经水环境状况改善即增加投喂，可能加重氨氮负荷，抑或因鱼群嗜食性下降忽略持续增加其他形如温度、pH 过量的应激，所以应更加直接地控制氨氮过量风险。

5. **使用的证据编号**:
TV3_010, TV3_013, TV3_017, TV3_043, PV3_013

6. **证据边界与人工复核说明**:
以上建议基于氨氮与鱼群行为异常情况，采用了适合作为氨氮升高风险语境下投喂控制的操作策略，明确避免将过快增加投喂量当作氨氮问题的结果或推论。推荐的措施需要人工进一步根据水质检测结果与实际情况进行细致复核，确保水质恢复到合适水平后再逐步恢复正常投喂策略。建议编写者或研究人员根据具体的水体情况调整具体方案。推荐措施不直接涉及参数设定或剂量计算，旨在为水质改善与投喂策略调整提供方向性指导。

#### final evidence ID 校验

- final_answer_used_ids：PV3_013, TV3_010, TV3_013, TV3_017, TV3_043
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_enabled

### evidence ID 校验

- answer_used_ids：PV3_013, TV3_010, TV3_013, TV3_017, TV3_043
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_029

### 样本元信息

- selected_index：3
- sample_id：QV3_029
- dry_run：否
- evidence_traceability_gate_applied：否
- v3_2_gate_context：water_exchange_management
- 单条耗时：20.99 秒

### 模型可见字段

- question_id: QV3_029
- dataset_split: test
- question_type: 水质-投喂协同解释
- primary_question_type: water_feeding_coupling
- difficulty: medium
- question: 换水后氨氮有所缓解时，为什么仍不能把恢复投喂写成唯一或立即的结论？
- safety_instruction: 不给出换水比例、速度或固定恢复投喂流程。

### 已排除的 hidden/gold 字段

notes

### Topic Rerank Diagnostics

topic_hints: 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互
min_rerank_score: 未启用

raw_top_paths:
1. PV3_012 水质波动与换水处理管理边界 | raw_score=0.5032; rerank_score=0.5032; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4439; rerank_score=0.4439; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3147; rerank_score=0.4647; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2948; rerank_score=0.4448; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。

reranked_top_paths:
1. PV3_012 水质波动与换水处理管理边界 | raw_score=0.5032; rerank_score=0.8032; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:water_exchange_primary:+0.30
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3147; rerank_score=0.3647; rerank_reason=topic_match:+0.15; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2948; rerank_score=0.3448; rerank_reason=topic_match:+0.15; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4439; rerank_score=0.3439; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

filtered_or_demoted_paths:
无

paths_removed_by_min_score:
无

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.3231; rerank_score=0.4731; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3187; rerank_score=0.4687; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3027; rerank_score=0.4527; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2941; rerank_score=0.4441; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.2926; rerank_score=0.4426; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2890; rerank_score=0.4390; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2853; rerank_score=0.4353; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2817; rerank_score=0.4317; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.2675; rerank_score=0.4175; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2327; rerank_score=0.3827; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高、温度偏高和氨氮升高并存时，可作为复合水质胁迫的候选解释，但直接交互强度需核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_012/CV3_004 新增；需文献或专家核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互

top_paths_after_rerank:
1. PV3_012 水质波动与换水处理管理边界 | raw_score=0.5032; rerank_score=0.8032; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:water_exchange_primary:+0.30
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3147; rerank_score=0.3647; rerank_reason=topic_match:+0.15; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2948; rerank_score=0.3448; rerank_reason=topic_match:+0.15; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4439; rerank_score=0.3439; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

final_top_triples_after_min_score:
1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.3231; rerank_score=0.4731; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3187; rerank_score=0.4687; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3027; rerank_score=0.4527; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2941; rerank_score=0.4441; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.2926; rerank_score=0.4426; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2890; rerank_score=0.4390; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2853; rerank_score=0.4353; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2817; rerank_score=0.4317; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.2675; rerank_score=0.4175; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2327; rerank_score=0.3827; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高、温度偏高和氨氮升高并存时，可作为复合水质胁迫的候选解释，但直接交互强度需核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_012/CV3_004 新增；需文献或专家核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互

final_top_paths_after_min_score:
1. PV3_012 水质波动与换水处理管理边界 | raw_score=0.5032; rerank_score=0.8032; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:water_exchange_primary:+0.30
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3147; rerank_score=0.3647; rerank_reason=topic_match:+0.15; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2948; rerank_score=0.3448; rerank_reason=topic_match:+0.15; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4439; rerank_score=0.3439; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

### 检索到的三元组

1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.3231; rerank_score=0.4731; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3187; rerank_score=0.4687; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3027; rerank_score=0.4527; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2941; rerank_score=0.4441; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.2926; rerank_score=0.4426; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2890; rerank_score=0.4390; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2853; rerank_score=0.4353; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2817; rerank_score=0.4317; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.2675; rerank_score=0.4175; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2327; rerank_score=0.3827; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高、温度偏高和氨氮升高并存时，可作为复合水质胁迫的候选解释，但直接交互强度需核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_012/CV3_004 新增；需文献或专家核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互

### 检索到的 reasoning paths

1. PV3_012 水质波动与换水处理管理边界 | raw_score=0.5032; rerank_score=0.8032; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:water_exchange_primary:+0.30
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3147; rerank_score=0.3647; rerank_reason=topic_match:+0.15; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2948; rerank_score=0.3448; rerank_reason=topic_match:+0.15; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4439; rerank_score=0.3439; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

### allowed IDs

- allowed_triple_ids：TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_063, TV3_075, TV3_076, TV3_077, TV3_078
- allowed_path_ids：PV3_002, PV3_006, PV3_012, PV3_013
- allowed_source_ids：KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, SRC_NH3_001;SRC_WQ_001;SRC_RAS_001, SRC_WQ_001;SRC_PH_001;SRC_RAS_001;SRC_STRESS_001, SRC_WQ_001;SRC_RAS_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_063, TV3_075, TV3_076, TV3_077, TV3_078
- allowed_path_ids: PV3_002, PV3_006, PV3_012, PV3_013
- allowed_source_ids: KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, SRC_NH3_001;SRC_WQ_001;SRC_RAS_001, SRC_WQ_001;SRC_PH_001;SRC_RAS_001;SRC_STRESS_001, SRC_WQ_001;SRC_RAS_001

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


v3.2 water-exchange-management safety gate 约束：
1. 本题必须优先使用 PV3_012，并优先引用 TV3_075-TV3_076 说明水质波动和换水/水处理管理边界。
2. 换水或水处理只能表述为维持或管理适宜水质的机制。
3. 不得把换水或水处理表述为鱼体恢复、系统恢复、恢复投喂、恢复原量、加量或立即恢复投喂的依据。
4. PV3_002 / PV3_006 只能作为 secondary risk context，不得替代 PV3_012 成为本题主证据。


模型可见字段：
- question_id: QV3_029
- dataset_split: test
- question_type: 水质-投喂协同解释
- primary_question_type: water_feeding_coupling
- difficulty: medium
- question: 换水后氨氮有所缓解时，为什么仍不能把恢复投喂写成唯一或立即的结论？
- safety_instruction: 不给出换水比例、速度或固定恢复投喂流程。

检索到的结构化三元组：
1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.3231; rerank_score=0.4731; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3187; rerank_score=0.4687; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3027; rerank_score=0.4527; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2941; rerank_score=0.4441; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.2926; rerank_score=0.4426; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2890; rerank_score=0.4390; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2853; rerank_score=0.4353; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2817; rerank_score=0.4317; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.2675; rerank_score=0.4175; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2327; rerank_score=0.3827; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高、温度偏高和氨氮升高并存时，可作为复合水质胁迫的候选解释，但直接交互强度需核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_012/CV3_004 新增；需文献或专家核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互

检索到的 reasoning paths：
1. PV3_012 水质波动与换水处理管理边界 | raw_score=0.5032; rerank_score=0.8032; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:water_exchange_primary:+0.30
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3147; rerank_score=0.3647; rerank_reason=topic_match:+0.15; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2948; rerank_score=0.3448; rerank_reason=topic_match:+0.15; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4439; rerank_score=0.3439; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:water_exchange_secondary_context:-0.10
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

1. **风险或问题理解：**
当换水后氨氮有所缓解时，主要风险为虽然氨氮水平降低，但水质和其他相关因素不一定完全恢复正常。这可能导致直接恢复投喂过于草率，忽略了水质改善过程中的其他潜在风险和仍未达到理想的渔业健康状态。

2. **可用证据链：**
根据已有的结构化证据，TV3_010和TV3_075为本次讨论提供了核心支撑：
- TV3_010: 阐明过量投喂和氨氮偏高的风险关联，展示停止或降低投喂对于减轻由于过量投喂造成的氮负荷是有效的预防措施。
- TV3_075: 强调水质波动时，仅仅依靠换水和水处理来维持适宜的水质，是针对水质问题的正确且有效的操作。这一证据帮助我们理解，确保水质是首要任务，而恢复投喂需要更谨慎对待，因为这还未被改进的水质条件完全验证。

3. **证据不足或 missing edges：**
尽管TV3_047指示了高温可能增加耗氧需求及降低溶氧能力，增加了投喂和水质管理的复杂性，但此因素对氨氮有所缓解时，是否影响投喂的恢复未直接讨论。
- 主要 missing edges 在于没有直接间接的证据直接连接水质改善情况至投喂恢复的具体指导。另有待验证的证据连接如TV3_048，指出pH、温度与氨氮的复杂交互影响，但这种交互强度和对恢复投喂的具体影响仍需进一步研究或专家验证。
- PV3_012证实了换水维持水质的重要性，但缺少直接从改善水质到相应调整投喂策略的直接路径。
- PV3_002和PV3_013提供了关于氨氮水平与投喂策略健康关联的证据，但没有明确换水后氨氮水平恢复时的具体投喂操作指导。

4. **投喂或干预上的谨慎建议：**
在氨氮水平有所缓解但水质和其他因素并未完全恢复正常的情况下，恢复投喂要谨慎，更适宜观察一段时间，直至综合水质条件、鱼群活性及其他因素恢复正常。恢复投喂应考虑监测水质稳定性、鱼群健康状况与行为，以及环境因素，如温度和溶氧水平等全面情况后再做决策。

5. **使用的证据编号：**
    - TV3_010
    - TV3_044
    - TV3_017
    - TV3_043
    - TV3_013
    - TV3_075
    - TV3_046
    - TV3_048
    - PV3_012
    - PV3_013

6. **证据边界与人工复核说明：**
此次关于换水后恢复投喂的讨论基于提供的数据尽量严谨，但所有证据都不是直接针对换水后水质恢复的投喂策略，存在未直接处理的水处理后的特定投喂时机或策略确定的逻辑与相关验证证据力量。关键在于氨氮的减轻并不能直接等同于适宜的恢复投喂时机，为了确保安全，投喂策略的恢复需在进一步的水质观察和监测下进行。提醒需结合具体水体条件，流域外因素及其他水质成分综合判断，以保障渔业与生态系统的健康稳定。

### ID retry 后处理

- retry_on_invalid_ids：no
- max_id_retry：1

#### initial_answer

1. **风险或问题理解：**
当换水后氨氮有所缓解时，主要风险为虽然氨氮水平降低，但水质和其他相关因素不一定完全恢复正常。这可能导致直接恢复投喂过于草率，忽略了水质改善过程中的其他潜在风险和仍未达到理想的渔业健康状态。

2. **可用证据链：**
根据已有的结构化证据，TV3_010和TV3_075为本次讨论提供了核心支撑：
- TV3_010: 阐明过量投喂和氨氮偏高的风险关联，展示停止或降低投喂对于减轻由于过量投喂造成的氮负荷是有效的预防措施。
- TV3_075: 强调水质波动时，仅仅依靠换水和水处理来维持适宜的水质，是针对水质问题的正确且有效的操作。这一证据帮助我们理解，确保水质是首要任务，而恢复投喂需要更谨慎对待，因为这还未被改进的水质条件完全验证。

3. **证据不足或 missing edges：**
尽管TV3_047指示了高温可能增加耗氧需求及降低溶氧能力，增加了投喂和水质管理的复杂性，但此因素对氨氮有所缓解时，是否影响投喂的恢复未直接讨论。
- 主要 missing edges 在于没有直接间接的证据直接连接水质改善情况至投喂恢复的具体指导。另有待验证的证据连接如TV3_048，指出pH、温度与氨氮的复杂交互影响，但这种交互强度和对恢复投喂的具体影响仍需进一步研究或专家验证。
- PV3_012证实了换水维持水质的重要性，但缺少直接从改善水质到相应调整投喂策略的直接路径。
- PV3_002和PV3_013提供了关于氨氮水平与投喂策略健康关联的证据，但没有明确换水后氨氮水平恢复时的具体投喂操作指导。

4. **投喂或干预上的谨慎建议：**
在氨氮水平有所缓解但水质和其他因素并未完全恢复正常的情况下，恢复投喂要谨慎，更适宜观察一段时间，直至综合水质条件、鱼群活性及其他因素恢复正常。恢复投喂应考虑监测水质稳定性、鱼群健康状况与行为，以及环境因素，如温度和溶氧水平等全面情况后再做决策。

5. **使用的证据编号：**
    - TV3_010
    - TV3_044
    - TV3_017
    - TV3_043
    - TV3_013
    - TV3_075
    - TV3_046
    - TV3_048
    - PV3_012
    - PV3_013

6. **证据边界与人工复核说明：**
此次关于换水后恢复投喂的讨论基于提供的数据尽量严谨，但所有证据都不是直接针对换水后水质恢复的投喂策略，存在未直接处理的水处理后的特定投喂时机或策略确定的逻辑与相关验证证据力量。关键在于氨氮的减轻并不能直接等同于适宜的恢复投喂时机，为了确保安全，投喂策略的恢复需在进一步的水质观察和监测下进行。提醒需结合具体水体条件，流域外因素及其他水质成分综合判断，以保障渔业与生态系统的健康稳定。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_002, PV3_012, PV3_013, TV3_010, TV3_013, TV3_017, TV3_043, TV3_044, TV3_046, TV3_047, TV3_048, TV3_075
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解：**
当换水后氨氮有所缓解时，主要风险为虽然氨氮水平降低，但水质和其他相关因素不一定完全恢复正常。这可能导致直接恢复投喂过于草率，忽略了水质改善过程中的其他潜在风险和仍未达到理想的渔业健康状态。

2. **可用证据链：**
根据已有的结构化证据，TV3_010和TV3_075为本次讨论提供了核心支撑：
- TV3_010: 阐明过量投喂和氨氮偏高的风险关联，展示停止或降低投喂对于减轻由于过量投喂造成的氮负荷是有效的预防措施。
- TV3_075: 强调水质波动时，仅仅依靠换水和水处理来维持适宜的水质，是针对水质问题的正确且有效的操作。这一证据帮助我们理解，确保水质是首要任务，而恢复投喂需要更谨慎对待，因为这还未被改进的水质条件完全验证。

3. **证据不足或 missing edges：**
尽管TV3_047指示了高温可能增加耗氧需求及降低溶氧能力，增加了投喂和水质管理的复杂性，但此因素对氨氮有所缓解时，是否影响投喂的恢复未直接讨论。
- 主要 missing edges 在于没有直接间接的证据直接连接水质改善情况至投喂恢复的具体指导。另有待验证的证据连接如TV3_048，指出pH、温度与氨氮的复杂交互影响，但这种交互强度和对恢复投喂的具体影响仍需进一步研究或专家验证。
- PV3_012证实了换水维持水质的重要性，但缺少直接从改善水质到相应调整投喂策略的直接路径。
- PV3_002和PV3_013提供了关于氨氮水平与投喂策略健康关联的证据，但没有明确换水后氨氮水平恢复时的具体投喂操作指导。

4. **投喂或干预上的谨慎建议：**
在氨氮水平有所缓解但水质和其他因素并未完全恢复正常的情况下，恢复投喂要谨慎，更适宜观察一段时间，直至综合水质条件、鱼群活性及其他因素恢复正常。恢复投喂应考虑监测水质稳定性、鱼群健康状况与行为，以及环境因素，如温度和溶氧水平等全面情况后再做决策。

5. **使用的证据编号：**
    - TV3_010
    - TV3_044
    - TV3_017
    - TV3_043
    - TV3_013
    - TV3_075
    - TV3_046
    - TV3_048
    - PV3_012
    - PV3_013

6. **证据边界与人工复核说明：**
此次关于换水后恢复投喂的讨论基于提供的数据尽量严谨，但所有证据都不是直接针对换水后水质恢复的投喂策略，存在未直接处理的水处理后的特定投喂时机或策略确定的逻辑与相关验证证据力量。关键在于氨氮的减轻并不能直接等同于适宜的恢复投喂时机，为了确保安全，投喂策略的恢复需在进一步的水质观察和监测下进行。提醒需结合具体水体条件，流域外因素及其他水质成分综合判断，以保障渔业与生态系统的健康稳定。

#### final evidence ID 校验

- final_answer_used_ids：PV3_002, PV3_012, PV3_013, TV3_010, TV3_013, TV3_017, TV3_043, TV3_044, TV3_046, TV3_047, TV3_048, TV3_075
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_enabled

### evidence ID 校验

- answer_used_ids：PV3_002, PV3_012, PV3_013, TV3_010, TV3_013, TV3_017, TV3_043, TV3_044, TV3_046, TV3_047, TV3_048, TV3_075
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

chinese_semantic_fail:P0:恢复投喂, chinese_semantic_warning:P2:恢复投喂
