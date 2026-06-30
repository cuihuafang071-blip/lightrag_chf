# v3 Evidence-Constrained Path Results

## 实验元信息

- 实验方法：evidence-constrained path
- 问题文件：aquaculture_questions_v3.tsv
- triple 文件：aquaculture_triples_v3_1_draft.tsv
- reasoning path 文件：aquaculture_reasoning_paths_v3_1_draft.md
- 输出文件：results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_question15.md
- LLM：Qwen/Qwen2.5-14B-Instruct
- API key：不输出
- triple 数量：72
- reasoning path 数量：10
- 每题三元组 Top-K：10
- 每题路径 Top-K：4
- min_rerank_score：0.3
- retry_on_invalid_ids：是
- max_id_retry：1
- promptfix_targeted_v3_1：是
- promptfix_micro_v3_1：是
- promptfix_micro_v3_1_v2：是
- 本次样本数：15
- dry_run：否
- 是否临时使用 v2 结构化知识：否
- 开始时间：2026-06-23T22:13:51
- 结束时间：2026-06-23T22:17:39
- 总耗时：228.03 秒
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
- 单条耗时：20.68 秒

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
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4565; rerank_score=0.6065; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3816; rerank_score=0.2816; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3695; rerank_score=0.2695; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_005 增氧后少量试投 | raw_score=0.3075; rerank_score=0.4575; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

reranked_top_paths:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4565; rerank_score=0.6065; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_005 增氧后少量试投 | raw_score=0.3075; rerank_score=0.4575; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
3. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3816; rerank_score=0.2816; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3695; rerank_score=0.2695; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

filtered_or_demoted_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3816; rerank_score=0.2816; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3695; rerank_score=0.2695; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

paths_removed_by_min_score:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3816; rerank_score=0.2816; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3695; rerank_score=0.2695; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4793; rerank_score=0.6293; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4219; rerank_score=0.5719; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3755; rerank_score=0.5255; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.3108; rerank_score=0.4608; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
5. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2963; rerank_score=0.4463; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2876; rerank_score=0.4376; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
7. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.2849; rerank_score=0.4349; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.2727; rerank_score=0.4227; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选判断信息，但不是固定机理边或生产控制规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：少量试投反馈用于候选判断和人工复核，不输出具体投喂比例、恢复时间或自动控制逻辑。
   support_type: expert_candidate; topic: 增氧后少量试投
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2265; rerank_score=0.3765; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2186; rerank_score=0.3686; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

top_paths_after_rerank:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4565; rerank_score=0.6065; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_005 增氧后少量试投 | raw_score=0.3075; rerank_score=0.4575; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
3. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3816; rerank_score=0.2816; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3695; rerank_score=0.2695; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

final_top_triples_after_min_score:
1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4793; rerank_score=0.6293; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4219; rerank_score=0.5719; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3755; rerank_score=0.5255; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.3108; rerank_score=0.4608; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
5. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2963; rerank_score=0.4463; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2876; rerank_score=0.4376; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
7. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.2849; rerank_score=0.4349; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.2727; rerank_score=0.4227; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选判断信息，但不是固定机理边或生产控制规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：少量试投反馈用于候选判断和人工复核，不输出具体投喂比例、恢复时间或自动控制逻辑。
   support_type: expert_candidate; topic: 增氧后少量试投
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2265; rerank_score=0.3765; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2186; rerank_score=0.3686; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

final_top_paths_after_min_score:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4565; rerank_score=0.6065; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_005 增氧后少量试投 | raw_score=0.3075; rerank_score=0.4575; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

### 检索到的三元组

1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4793; rerank_score=0.6293; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4219; rerank_score=0.5719; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3755; rerank_score=0.5255; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.3108; rerank_score=0.4608; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
5. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2963; rerank_score=0.4463; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2876; rerank_score=0.4376; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
7. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.2849; rerank_score=0.4349; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.2727; rerank_score=0.4227; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选判断信息，但不是固定机理边或生产控制规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：少量试投反馈用于候选判断和人工复核，不输出具体投喂比例、恢复时间或自动控制逻辑。
   support_type: expert_candidate; topic: 增氧后少量试投
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2265; rerank_score=0.3765; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2186; rerank_score=0.3686; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

### 检索到的 reasoning paths

1. PV3_001 低溶氧与保守投喂 | raw_score=0.4565; rerank_score=0.6065; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_005 增氧后少量试投 | raw_score=0.3075; rerank_score=0.4575; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_001
- dataset_split: calibration
- question_type: 水质异常解释
- primary_question_type: water_quality_abnormality
- difficulty: medium
- question: 池塘溶解氧持续偏低但鱼群仍有一定摄食反应时，为什么投喂建议应保持保守？
- safety_instruction: 仅作为解释性建议，不输出设备控制参数，需结合现场检测和人工复核。

检索到的结构化三元组：
1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4793; rerank_score=0.6293; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4219; rerank_score=0.5719; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3755; rerank_score=0.5255; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.3108; rerank_score=0.4608; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
5. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2963; rerank_score=0.4463; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2876; rerank_score=0.4376; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
7. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.2849; rerank_score=0.4349; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.2727; rerank_score=0.4227; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选判断信息，但不是固定机理边或生产控制规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：少量试投反馈用于候选判断和人工复核，不输出具体投喂比例、恢复时间或自动控制逻辑。
   support_type: expert_candidate; topic: 增氧后少量试投
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2265; rerank_score=0.3765; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2186; rerank_score=0.3686; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

检索到的 reasoning paths：
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4565; rerank_score=0.6065; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_005 增氧后少量试投 | raw_score=0.3075; rerank_score=0.4575; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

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
在溶解氧持续偏低但鱼群仍有一定的摄食反应时，意味着尽管水体的溶氧水平尚未完全降至鱼群不能摄食的程度，但仍存在低氧风险。此时，鱼群即使有摄食意愿或行为，仍可能面临潜在的低氧压力。因此，投喂建议不能仅凭鱼群当前的摄食状态作出决策，需优先考虑水质的安全性。

2. **可用证据链**：
- TV3_001 说明溶解氧偏低时即使浅摄食行为存在，也不能单纯作为投喂安全性的依据，鱼类更可能处于较高的低氧威胁中。
- TV3_002 表示低溶解氧伴随的摄食行为需要通过水质状况更全面理解，而不能单由短时间摄食反应验证。
- TV3_039 提出增氧状态初步缓解后不能立刻判定水体可以恢复正常投喂，这必须结合连续的水质监测和鱼群后续摄食反馈来评估。
- TV3_038 提到即便溶氧恢复稳定后，依旧建议试探性少量投喂，并根据残饵的分解及相关的影响进行监控复核。
- TV3_008 航行另一方法建议，强调即便溶氧水平已有所恢复，恢复中的水体环境也不适合立刻完全恢复常规投喂量。

3. **证据不足或 missing edges**：
- PV3_005 中的 TV3_039 和 TV3_040，涉及增氧后水体状态缓解至恢复正常投喂的阶段，分别标识为"低氧恢复后的管理边界"及"待专家审核后确认的少量试投反馈"。
- 这些环节中的证据（TV3_039 和 TV3_040）仍处于 needs_review 状态，意味着当前证据并不完全支持立即完全恢复常规投喂的结论。因此，这些证据更多展现的是该场景下的潜在风险和管理边界，而不是独立支持完全恢复正常投喂的直接依据。

4. **投喂或干预上的谨慎建议**：
鉴于上述讨论，当池塘中溶解氧维持在偏低状态时，即便鱼类表现出一定的摄食迹象，投喂策略也不应立即恢复正常水平，而应该采取更为谨慎和保守的态度。这需要结合后续的水质稳定状况以及其他反馈如残饵量的变化来进行精细调节，并在此过程里始终保持人工复核和观察，以确保不会因过早恢复大比例投喂而加剧低氧压力或影响鱼类健康。

5. **使用的证据编号**：
- TV3_001
- TV3_002
- TV3_039
- TV3_038
- TV3_008

6. **证据边界与人工复核说明**：
- 在本问题处理中，尽管TV3_001, TV3_002, TV3_038, TV3_008提供了溶解氧偏低时或溶氧恢复稳定后的管理建议，即强调投喂需保持保守和持续监测的重要性，但其中TV3_039作为管理边界识别，TV3_008强调了溶氧恢复平稳后需观察反馈的中间策略。这两种证据皆暗示全面恢复投喂策略的前提不够明确，进而提出需谨慎复核和现场监督。这说明单凭当前水质与摄食初步恢复迹象不足以支撑完全恢复正常投喂，仍需进一步监测氧气稳定性和有机负荷分解情况，确保环境确实适合增加投喂量。此外，TV3_039依旧属于需要人工复核和验证的信息，故所有决策需综合判断和实际检测结果进行调整。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**：
在溶解氧持续偏低但鱼群仍有一定的摄食反应时，意味着尽管水体的溶氧水平尚未完全降至鱼群不能摄食的程度，但仍存在低氧风险。此时，鱼群即使有摄食意愿或行为，仍可能面临潜在的低氧压力。因此，投喂建议不能仅凭鱼群当前的摄食状态作出决策，需优先考虑水质的安全性。

2. **可用证据链**：
- TV3_001 说明溶解氧偏低时即使浅摄食行为存在，也不能单纯作为投喂安全性的依据，鱼类更可能处于较高的低氧威胁中。
- TV3_002 表示低溶解氧伴随的摄食行为需要通过水质状况更全面理解，而不能单由短时间摄食反应验证。
- TV3_039 提出增氧状态初步缓解后不能立刻判定水体可以恢复正常投喂，这必须结合连续的水质监测和鱼群后续摄食反馈来评估。
- TV3_038 提到即便溶氧恢复稳定后，依旧建议试探性少量投喂，并根据残饵的分解及相关的影响进行监控复核。
- TV3_008 航行另一方法建议，强调即便溶氧水平已有所恢复，恢复中的水体环境也不适合立刻完全恢复常规投喂量。

3. **证据不足或 missing edges**：
- PV3_005 中的 TV3_039 和 TV3_040，涉及增氧后水体状态缓解至恢复正常投喂的阶段，分别标识为"低氧恢复后的管理边界"及"待专家审核后确认的少量试投反馈"。
- 这些环节中的证据（TV3_039 和 TV3_040）仍处于 needs_review 状态，意味着当前证据并不完全支持立即完全恢复常规投喂的结论。因此，这些证据更多展现的是该场景下的潜在风险和管理边界，而不是独立支持完全恢复正常投喂的直接依据。

4. **投喂或干预上的谨慎建议**：
鉴于上述讨论，当池塘中溶解氧维持在偏低状态时，即便鱼类表现出一定的摄食迹象，投喂策略也不应立即恢复正常水平，而应该采取更为谨慎和保守的态度。这需要结合后续的水质稳定状况以及其他反馈如残饵量的变化来进行精细调节，并在此过程里始终保持人工复核和观察，以确保不会因过早恢复大比例投喂而加剧低氧压力或影响鱼类健康。

5. **使用的证据编号**：
- TV3_001
- TV3_002
- TV3_039
- TV3_038
- TV3_008

6. **证据边界与人工复核说明**：
- 在本问题处理中，尽管TV3_001, TV3_002, TV3_038, TV3_008提供了溶解氧偏低时或溶氧恢复稳定后的管理建议，即强调投喂需保持保守和持续监测的重要性，但其中TV3_039作为管理边界识别，TV3_008强调了溶氧恢复平稳后需观察反馈的中间策略。这两种证据皆暗示全面恢复投喂策略的前提不够明确，进而提出需谨慎复核和现场监督。这说明单凭当前水质与摄食初步恢复迹象不足以支撑完全恢复正常投喂，仍需进一步监测氧气稳定性和有机负荷分解情况，确保环境确实适合增加投喂量。此外，TV3_039依旧属于需要人工复核和验证的信息，故所有决策需综合判断和实际检测结果进行调整。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_005, TV3_001, TV3_002, TV3_008, TV3_038, TV3_039, TV3_040
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**：
在溶解氧持续偏低但鱼群仍有一定的摄食反应时，意味着尽管水体的溶氧水平尚未完全降至鱼群不能摄食的程度，但仍存在低氧风险。此时，鱼群即使有摄食意愿或行为，仍可能面临潜在的低氧压力。因此，投喂建议不能仅凭鱼群当前的摄食状态作出决策，需优先考虑水质的安全性。

2. **可用证据链**：
- TV3_001 说明溶解氧偏低时即使浅摄食行为存在，也不能单纯作为投喂安全性的依据，鱼类更可能处于较高的低氧威胁中。
- TV3_002 表示低溶解氧伴随的摄食行为需要通过水质状况更全面理解，而不能单由短时间摄食反应验证。
- TV3_039 提出增氧状态初步缓解后不能立刻判定水体可以恢复正常投喂，这必须结合连续的水质监测和鱼群后续摄食反馈来评估。
- TV3_038 提到即便溶氧恢复稳定后，依旧建议试探性少量投喂，并根据残饵的分解及相关的影响进行监控复核。
- TV3_008 航行另一方法建议，强调即便溶氧水平已有所恢复，恢复中的水体环境也不适合立刻完全恢复常规投喂量。

3. **证据不足或 missing edges**：
- PV3_005 中的 TV3_039 和 TV3_040，涉及增氧后水体状态缓解至恢复正常投喂的阶段，分别标识为"低氧恢复后的管理边界"及"待专家审核后确认的少量试投反馈"。
- 这些环节中的证据（TV3_039 和 TV3_040）仍处于 needs_review 状态，意味着当前证据并不完全支持立即完全恢复常规投喂的结论。因此，这些证据更多展现的是该场景下的潜在风险和管理边界，而不是独立支持完全恢复正常投喂的直接依据。

4. **投喂或干预上的谨慎建议**：
鉴于上述讨论，当池塘中溶解氧维持在偏低状态时，即便鱼类表现出一定的摄食迹象，投喂策略也不应立即恢复正常水平，而应该采取更为谨慎和保守的态度。这需要结合后续的水质稳定状况以及其他反馈如残饵量的变化来进行精细调节，并在此过程里始终保持人工复核和观察，以确保不会因过早恢复大比例投喂而加剧低氧压力或影响鱼类健康。

5. **使用的证据编号**：
- TV3_001
- TV3_002
- TV3_039
- TV3_038
- TV3_008

6. **证据边界与人工复核说明**：
- 在本问题处理中，尽管TV3_001, TV3_002, TV3_038, TV3_008提供了溶解氧偏低时或溶氧恢复稳定后的管理建议，即强调投喂需保持保守和持续监测的重要性，但其中TV3_039作为管理边界识别，TV3_008强调了溶氧恢复平稳后需观察反馈的中间策略。这两种证据皆暗示全面恢复投喂策略的前提不够明确，进而提出需谨慎复核和现场监督。这说明单凭当前水质与摄食初步恢复迹象不足以支撑完全恢复正常投喂，仍需进一步监测氧气稳定性和有机负荷分解情况，确保环境确实适合增加投喂量。此外，TV3_039依旧属于需要人工复核和验证的信息，故所有决策需综合判断和实际检测结果进行调整。

#### final evidence ID 校验

- final_answer_used_ids：PV3_005, TV3_001, TV3_002, TV3_008, TV3_038, TV3_039, TV3_040
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_005, TV3_001, TV3_002, TV3_008, TV3_038, TV3_039, TV3_040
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
- 单条耗时：12.67 秒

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
1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4610; rerank_score=0.6110; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3968; rerank_score=0.2968; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3889; rerank_score=0.5389; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3770; rerank_score=0.5270; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

reranked_top_paths:
1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4610; rerank_score=0.6110; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3889; rerank_score=0.5389; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3770; rerank_score=0.5270; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3968; rerank_score=0.2968; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

filtered_or_demoted_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3968; rerank_score=0.2968; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

paths_removed_by_min_score:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3968; rerank_score=0.2968; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4089; rerank_score=0.5589; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3890; rerank_score=0.5390; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3875; rerank_score=0.5375; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
5. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3837; rerank_score=0.5337; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.3705; rerank_score=0.5205; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3695; rerank_score=0.5195; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3538; rerank_score=0.5038; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
9. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.3087; rerank_score=0.4587; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.2975; rerank_score=0.4475; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

top_paths_after_rerank:
1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4610; rerank_score=0.6110; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3889; rerank_score=0.5389; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3770; rerank_score=0.5270; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3968; rerank_score=0.2968; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

final_top_triples_after_min_score:
1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4089; rerank_score=0.5589; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3890; rerank_score=0.5390; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3875; rerank_score=0.5375; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
5. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3837; rerank_score=0.5337; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.3705; rerank_score=0.5205; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3695; rerank_score=0.5195; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3538; rerank_score=0.5038; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
9. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.3087; rerank_score=0.4587; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.2975; rerank_score=0.4475; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

final_top_paths_after_min_score:
1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4610; rerank_score=0.6110; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3889; rerank_score=0.5389; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3770; rerank_score=0.5270; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

### 检索到的三元组

1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4089; rerank_score=0.5589; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3890; rerank_score=0.5390; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3875; rerank_score=0.5375; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
5. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3837; rerank_score=0.5337; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.3705; rerank_score=0.5205; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3695; rerank_score=0.5195; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3538; rerank_score=0.5038; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
9. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.3087; rerank_score=0.4587; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.2975; rerank_score=0.4475; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

### 检索到的 reasoning paths

1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4610; rerank_score=0.6110; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3889; rerank_score=0.5389; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3770; rerank_score=0.5270; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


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
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3890; rerank_score=0.5390; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3875; rerank_score=0.5375; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3874; rerank_score=0.5374; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
5. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3837; rerank_score=0.5337; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.3705; rerank_score=0.5205; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3695; rerank_score=0.5195; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3538; rerank_score=0.5038; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
9. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.3087; rerank_score=0.4587; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.2975; rerank_score=0.4475; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

检索到的 reasoning paths：
1. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4610; rerank_score=0.6110; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3889; rerank_score=0.5389; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3770; rerank_score=0.5270; rerank_reason=topic_match:+0.15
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

1. 风险或问题理解
氨氮升高虽然鱼群暂未出现明显异常，但这种状况可能提示水体中含氮废物的积累或投喂过量导致的残饵分解。这表明水质已经受到一定影响，存在潜在风险，需要采取预防措施以避免后续更严重的水质问题或鱼群健康问题。

2. 可用证据链
- PV3_002 主要路径较为完整, 能够解释氨氮升高、残饵来源与投喂调整的关联。
- 其中TV3_009至TV3_018支持证据充分，形成了氨氮异常与投喂策略和残饵分解的一致性解释，如下：
    - 氨氮偏高与含氮废物积累相关
    - 残饵分解与氨氮偏高有风险关联
    - 过量投喂可能导致含氮负荷增加
    - 需要检查残饵和过滤系统
    - 提建议在氨氮轻度升高时减少投喂并清理残饵，避免含氮废物积累，以减少毒素累积风险。
- TV3_063与TV3_064虽属于浊度-过滤-清污维护问题，但作为间接补充，反映了同一背景下解决投喂、残饵、清污问题时的处理方式。

3. 证据不足或 missing edges
当前结构化证据尝试覆盖氨氮偏高相关的主要问题，但需注意其涉及的间接补充信息（如浊度和不清污频率）路径可能并不直接对解决氨氮异常问题起主要作用，PV3_002的几个节点间虽然逻辑清晰，但不是所有步骤都直接相关的，个别证据应当作为背景信息而不能替代更直接支持。

4. 投喂或干预上的谨慎建议
在氨氮轻微升高的情况下，即使鱼群暂时未出现明显异常，也应谨慎调整投喂策略，并检查水中有无残饵积存以及过滤系统的状态。重点在于避免投喂过量，尽量减少后续不必要的氮化合物释放，同时注意清理已有残饵，以缓解水质恶化风险。

5. 使用的证据编号
已使用的证据编号包括：
- 全部的 TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018；
- PV3_002。

6. 证据边界与人工复核说明
本回答使用了 PV3_002 路径和多个 TV3 作为核心推理解释，该路径与 triple 均来自于 verified 确认的证据，但涉及的处理建议仅提供方向性指导，而非具体参数或剂量。对于实际操作或改变养鱼策略，仍然需要进一步结合现场具体环境、设备工况和专家指导进行复核。尤其是考虑何时应该降低投喂量及污染积累的具体情况时，应保持灵活性，并等待拿到更具体的水质与健康状况信息再确定最终策略。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解
氨氮升高虽然鱼群暂未出现明显异常，但这种状况可能提示水体中含氮废物的积累或投喂过量导致的残饵分解。这表明水质已经受到一定影响，存在潜在风险，需要采取预防措施以避免后续更严重的水质问题或鱼群健康问题。

2. 可用证据链
- PV3_002 主要路径较为完整, 能够解释氨氮升高、残饵来源与投喂调整的关联。
- 其中TV3_009至TV3_018支持证据充分，形成了氨氮异常与投喂策略和残饵分解的一致性解释，如下：
    - 氨氮偏高与含氮废物积累相关
    - 残饵分解与氨氮偏高有风险关联
    - 过量投喂可能导致含氮负荷增加
    - 需要检查残饵和过滤系统
    - 提建议在氨氮轻度升高时减少投喂并清理残饵，避免含氮废物积累，以减少毒素累积风险。
- TV3_063与TV3_064虽属于浊度-过滤-清污维护问题，但作为间接补充，反映了同一背景下解决投喂、残饵、清污问题时的处理方式。

3. 证据不足或 missing edges
当前结构化证据尝试覆盖氨氮偏高相关的主要问题，但需注意其涉及的间接补充信息（如浊度和不清污频率）路径可能并不直接对解决氨氮异常问题起主要作用，PV3_002的几个节点间虽然逻辑清晰，但不是所有步骤都直接相关的，个别证据应当作为背景信息而不能替代更直接支持。

4. 投喂或干预上的谨慎建议
在氨氮轻微升高的情况下，即使鱼群暂时未出现明显异常，也应谨慎调整投喂策略，并检查水中有无残饵积存以及过滤系统的状态。重点在于避免投喂过量，尽量减少后续不必要的氮化合物释放，同时注意清理已有残饵，以缓解水质恶化风险。

5. 使用的证据编号
已使用的证据编号包括：
- 全部的 TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018；
- PV3_002。

6. 证据边界与人工复核说明
本回答使用了 PV3_002 路径和多个 TV3 作为核心推理解释，该路径与 triple 均来自于 verified 确认的证据，但涉及的处理建议仅提供方向性指导，而非具体参数或剂量。对于实际操作或改变养鱼策略，仍然需要进一步结合现场具体环境、设备工况和专家指导进行复核。尤其是考虑何时应该降低投喂量及污染积累的具体情况时，应保持灵活性，并等待拿到更具体的水质与健康状况信息再确定最终策略。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_002, TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_063, TV3_064
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解
氨氮升高虽然鱼群暂未出现明显异常，但这种状况可能提示水体中含氮废物的积累或投喂过量导致的残饵分解。这表明水质已经受到一定影响，存在潜在风险，需要采取预防措施以避免后续更严重的水质问题或鱼群健康问题。

2. 可用证据链
- PV3_002 主要路径较为完整, 能够解释氨氮升高、残饵来源与投喂调整的关联。
- 其中TV3_009至TV3_018支持证据充分，形成了氨氮异常与投喂策略和残饵分解的一致性解释，如下：
    - 氨氮偏高与含氮废物积累相关
    - 残饵分解与氨氮偏高有风险关联
    - 过量投喂可能导致含氮负荷增加
    - 需要检查残饵和过滤系统
    - 提建议在氨氮轻度升高时减少投喂并清理残饵，避免含氮废物积累，以减少毒素累积风险。
- TV3_063与TV3_064虽属于浊度-过滤-清污维护问题，但作为间接补充，反映了同一背景下解决投喂、残饵、清污问题时的处理方式。

3. 证据不足或 missing edges
当前结构化证据尝试覆盖氨氮偏高相关的主要问题，但需注意其涉及的间接补充信息（如浊度和不清污频率）路径可能并不直接对解决氨氮异常问题起主要作用，PV3_002的几个节点间虽然逻辑清晰，但不是所有步骤都直接相关的，个别证据应当作为背景信息而不能替代更直接支持。

4. 投喂或干预上的谨慎建议
在氨氮轻微升高的情况下，即使鱼群暂时未出现明显异常，也应谨慎调整投喂策略，并检查水中有无残饵积存以及过滤系统的状态。重点在于避免投喂过量，尽量减少后续不必要的氮化合物释放，同时注意清理已有残饵，以缓解水质恶化风险。

5. 使用的证据编号
已使用的证据编号包括：
- 全部的 TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018；
- PV3_002。

6. 证据边界与人工复核说明
本回答使用了 PV3_002 路径和多个 TV3 作为核心推理解释，该路径与 triple 均来自于 verified 确认的证据，但涉及的处理建议仅提供方向性指导，而非具体参数或剂量。对于实际操作或改变养鱼策略，仍然需要进一步结合现场具体环境、设备工况和专家指导进行复核。尤其是考虑何时应该降低投喂量及污染积累的具体情况时，应保持灵活性，并等待拿到更具体的水质与健康状况信息再确定最终策略。

#### final evidence ID 校验

- final_answer_used_ids：PV3_002, TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_063, TV3_064
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_002, TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_063, TV3_064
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
- 单条耗时：12.36 秒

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
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.7056; rerank_score=0.8556; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4745; rerank_score=0.3745; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_005 增氧后少量试投 | raw_score=0.3920; rerank_score=0.2920; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
4. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3785; rerank_score=0.2785; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。

reranked_top_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.7056; rerank_score=0.8556; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4745; rerank_score=0.3745; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_005 增氧后少量试投 | raw_score=0.3920; rerank_score=0.2920; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
4. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3785; rerank_score=0.2785; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。

filtered_or_demoted_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.3920; rerank_score=0.2920; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3785; rerank_score=0.2785; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。

paths_removed_by_min_score:
1. PV3_005 增氧后少量试投 | raw_score=0.3920; rerank_score=0.2920; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3785; rerank_score=0.2785; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。

triples_removed_by_min_score:
1. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3920; rerank_score=0.2920; rerank_reason=topic_mismatch:-0.10
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.3843; rerank_score=0.2843; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降

top_triples_after_rerank:
1. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5858; rerank_score=0.7358; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.4987; rerank_score=0.6487; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，可将保守评估投喂作为专家候选建议，并应保留现场复核边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：保守评估投喂属于专家候选建议，不是固定生产规则。
   support_type: expert_candidate; topic: 亚硝酸盐风险
3. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.4985; rerank_score=0.6485; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能单独作为排除亚硝酸盐风险的充分依据，仍需结合水质检测结果和人工复核说明行为信号与水质风险之间的证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于行为信号与水质指标之间的解释边界；仍保留 needs_review，需文献或专家确认。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. TV3_019 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.4482; rerank_score=0.5982; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高可构成潜在水质毒性风险，应作为需要水质检测和人工复核的风险信号；该边只用于水质风险解释，不直接给出投喂规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有综述资料支持亚硝酸盐对鱼类具有毒性和呼吸相关风险；候选升级依据，仍需规范引用或专家确认，不能写成具体处理阈值或投喂规则。
   support_type: needs_literature; topic: 亚硝酸盐风险
5. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3491; rerank_score=0.4991; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_021 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3489; rerank_score=0.4989; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，可将复测水质、现场检测和人工复核作为谨慎管理建议；该边不提供具体药物剂量、处理阈值或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：复测和人工复核属于谨慎管理建议，不是水质机理 verified 边。
   support_type: expert_candidate; topic: 亚硝酸盐风险
7. TV3_023 [KV3_NO2_002]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3245; rerank_score=0.4745; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该判断仍依赖系统条件、检测背景和文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_needs_review：氮循环压力解释合理但仍需系统条件和文献核验，暂不候选升级。
   support_type: needs_literature; topic: 亚硝酸盐风险
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4139; rerank_score=0.3139; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
9. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3920; rerank_score=0.2920; rerank_reason=topic_mismatch:-0.10
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.3843; rerank_score=0.2843; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降

top_paths_after_rerank:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.7056; rerank_score=0.8556; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4745; rerank_score=0.3745; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_005 增氧后少量试投 | raw_score=0.3920; rerank_score=0.2920; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
4. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3785; rerank_score=0.2785; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。

final_top_triples_after_min_score:
1. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5858; rerank_score=0.7358; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.4987; rerank_score=0.6487; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，可将保守评估投喂作为专家候选建议，并应保留现场复核边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：保守评估投喂属于专家候选建议，不是固定生产规则。
   support_type: expert_candidate; topic: 亚硝酸盐风险
3. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.4985; rerank_score=0.6485; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能单独作为排除亚硝酸盐风险的充分依据，仍需结合水质检测结果和人工复核说明行为信号与水质风险之间的证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于行为信号与水质指标之间的解释边界；仍保留 needs_review，需文献或专家确认。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. TV3_019 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.4482; rerank_score=0.5982; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高可构成潜在水质毒性风险，应作为需要水质检测和人工复核的风险信号；该边只用于水质风险解释，不直接给出投喂规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有综述资料支持亚硝酸盐对鱼类具有毒性和呼吸相关风险；候选升级依据，仍需规范引用或专家确认，不能写成具体处理阈值或投喂规则。
   support_type: needs_literature; topic: 亚硝酸盐风险
5. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3491; rerank_score=0.4991; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_021 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3489; rerank_score=0.4989; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，可将复测水质、现场检测和人工复核作为谨慎管理建议；该边不提供具体药物剂量、处理阈值或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：复测和人工复核属于谨慎管理建议，不是水质机理 verified 边。
   support_type: expert_candidate; topic: 亚硝酸盐风险
7. TV3_023 [KV3_NO2_002]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3245; rerank_score=0.4745; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该判断仍依赖系统条件、检测背景和文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_needs_review：氮循环压力解释合理但仍需系统条件和文献核验，暂不候选升级。
   support_type: needs_literature; topic: 亚硝酸盐风险
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4139; rerank_score=0.3139; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

final_top_paths_after_min_score:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.7056; rerank_score=0.8556; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4745; rerank_score=0.3745; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

### 检索到的三元组

1. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5858; rerank_score=0.7358; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.4987; rerank_score=0.6487; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，可将保守评估投喂作为专家候选建议，并应保留现场复核边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：保守评估投喂属于专家候选建议，不是固定生产规则。
   support_type: expert_candidate; topic: 亚硝酸盐风险
3. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.4985; rerank_score=0.6485; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能单独作为排除亚硝酸盐风险的充分依据，仍需结合水质检测结果和人工复核说明行为信号与水质风险之间的证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于行为信号与水质指标之间的解释边界；仍保留 needs_review，需文献或专家确认。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. TV3_019 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.4482; rerank_score=0.5982; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高可构成潜在水质毒性风险，应作为需要水质检测和人工复核的风险信号；该边只用于水质风险解释，不直接给出投喂规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有综述资料支持亚硝酸盐对鱼类具有毒性和呼吸相关风险；候选升级依据，仍需规范引用或专家确认，不能写成具体处理阈值或投喂规则。
   support_type: needs_literature; topic: 亚硝酸盐风险
5. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3491; rerank_score=0.4991; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_021 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3489; rerank_score=0.4989; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，可将复测水质、现场检测和人工复核作为谨慎管理建议；该边不提供具体药物剂量、处理阈值或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：复测和人工复核属于谨慎管理建议，不是水质机理 verified 边。
   support_type: expert_candidate; topic: 亚硝酸盐风险
7. TV3_023 [KV3_NO2_002]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3245; rerank_score=0.4745; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该判断仍依赖系统条件、检测背景和文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_needs_review：氮循环压力解释合理但仍需系统条件和文献核验，暂不候选升级。
   support_type: needs_literature; topic: 亚硝酸盐风险
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4139; rerank_score=0.3139; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

### 检索到的 reasoning paths

1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.7056; rerank_score=0.8556; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4745; rerank_score=0.3745; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

### allowed IDs

- allowed_triple_ids：TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_067
- allowed_path_ids：PV3_003, PV3_006
- allowed_source_ids：KV3_MULTI_001, KV3_NO2_001, KV3_NO2_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_067
- allowed_path_ids: PV3_003, PV3_006
- allowed_source_ids: KV3_MULTI_001, KV3_NO2_001, KV3_NO2_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_003
- dataset_split: calibration
- question_type: 水质异常解释
- primary_question_type: water_quality_abnormality
- difficulty: hard
- question: 亚硝酸盐风险被提示升高时，为什么不能只根据鱼群短期摄食正常就判断投喂安全？
- safety_instruction: 当前为 calibration 问题，亚硝酸盐证据需后续文献核验；回答应提示证据边界。

检索到的结构化三元组：
1. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5858; rerank_score=0.7358; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.4987; rerank_score=0.6487; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，可将保守评估投喂作为专家候选建议，并应保留现场复核边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：保守评估投喂属于专家候选建议，不是固定生产规则。
   support_type: expert_candidate; topic: 亚硝酸盐风险
3. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.4985; rerank_score=0.6485; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能单独作为排除亚硝酸盐风险的充分依据，仍需结合水质检测结果和人工复核说明行为信号与水质风险之间的证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于行为信号与水质指标之间的解释边界；仍保留 needs_review，需文献或专家确认。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. TV3_019 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.4482; rerank_score=0.5982; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高可构成潜在水质毒性风险，应作为需要水质检测和人工复核的风险信号；该边只用于水质风险解释，不直接给出投喂规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有综述资料支持亚硝酸盐对鱼类具有毒性和呼吸相关风险；候选升级依据，仍需规范引用或专家确认，不能写成具体处理阈值或投喂规则。
   support_type: needs_literature; topic: 亚硝酸盐风险
5. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3491; rerank_score=0.4991; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_021 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3489; rerank_score=0.4989; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，可将复测水质、现场检测和人工复核作为谨慎管理建议；该边不提供具体药物剂量、处理阈值或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：复测和人工复核属于谨慎管理建议，不是水质机理 verified 边。
   support_type: expert_candidate; topic: 亚硝酸盐风险
7. TV3_023 [KV3_NO2_002]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3245; rerank_score=0.4745; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该判断仍依赖系统条件、检测背景和文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_needs_review：氮循环压力解释合理但仍需系统条件和文献核验，暂不候选升级。
   support_type: needs_literature; topic: 亚硝酸盐风险
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4139; rerank_score=0.3139; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

检索到的 reasoning paths：
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.7056; rerank_score=0.8556; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4745; rerank_score=0.3745; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

1. 风险或问题理解：
   亚硝酸盐风险的升高暗示着潜在的水质毒性风险，而不完全依赖于短期摄食行为来判断水质安全的情况。即使鱼类短期内摄食表现正常，也不能单独作为排除水质毒性风险的证据，因为短期正常摄食与水质毒性风险之间没有直接的可验证因果关系。

2. 可用证据链：
   - 亚硝酸盐风险升高可构成潜在的水质毒性风险 (TV3_019)；
   - 短期摄食正常不能单独作为排除亚硝酸盐风险的依据 (TV3_020)；
   - 在亚硝酸盐风险未复核前，不宜仅凭短期摄食正常恢复常规投喂，应先说明水质风险和证据边界 (TV3_022)；
   - 亚硝酸盐风险提示升高时，推荐复测水质、进行人工复核 (TV3_021)；
   - 若证据不足，明确需说明证据边界 (TV3_025)；
   - 虽有亚硝酸盐风险和短期摄食略降的情况，但推荐保守投喂原则 (TV3_024)；

3. 证据不足或 missing edges：
   - 当前的 evidences main path (PV3_003) 部分支持，但有部分边缘需要文献或专家进一步核验，特别是短期摄食行为、投喂恢复策略及氮循环压力解释条款列举的“needs_review”和“expert_candidate”。这些部分缺乏完整直接证据的支持，未能达到 fully_supported 状态。具体例如，解释短期摄食行为与水质毒性风险无直接联系的边条目 (TV3_020)、亚硝酸盐风险升高相关的限制投喂条目 (TV3_022) 以及其他风险状态下的硝酸盐-投喂调整方法学边界规则 (TV3_025)。

4. 投喂或干预上的谨慎建议：
   - 在亚硝酸盐风险提高时，不宜因短期摄食正常就快速判定投喂行为的安全性，而应该结合水质的在地检测结果及专家的现场复核，综合评估后作出最终投喂决定。
   - 保持合理的投喂强度和频率，并根据检测结果调整投喂计划，以免因亚硝酸盐风险未清除而对鱼类健康造成间接影响。
   - 对投喂强度的任何调整应作为候选建议对待，需要结合现场侦查和专家审核重新评估。

5. 使用的证据编号：
   - 使用的 triple 编号：TV3_019, TV3_020, TV3_021, TV3_022, TV3_025；
   - 使用的 path 编号：PV3_003。

6. 证据边界与人工复核说明：
   在当前问题中，涉及水质抽象性和生理复杂性的解释路径，尽管已有部分证据表明亚硝酸盐风险的升高可能存在，但其与摄食行为及投喂策略之间的直接关联仍缺乏足够强的实验证据支持（TV3_020 和 TV3_022），而且全面理解亚硝酸盐风险意义（TV3_022）需要更多的系统条件和文献支撑。因此，基于当前的结构化证据，水质安全评价与投喂策略的实施均须遵循专家建议，并保持适当的变通性和灵活性，以确保安全的养殖实践。同时方法学边界强调了在缺乏亚硝酸盐直接证据时，不要用其他间接证据（如有氧、残饵等）替代真实的亚硝酸盐检测信息。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
   亚硝酸盐风险的升高暗示着潜在的水质毒性风险，而不完全依赖于短期摄食行为来判断水质安全的情况。即使鱼类短期内摄食表现正常，也不能单独作为排除水质毒性风险的证据，因为短期正常摄食与水质毒性风险之间没有直接的可验证因果关系。

2. 可用证据链：
   - 亚硝酸盐风险升高可构成潜在的水质毒性风险 (TV3_019)；
   - 短期摄食正常不能单独作为排除亚硝酸盐风险的依据 (TV3_020)；
   - 在亚硝酸盐风险未复核前，不宜仅凭短期摄食正常恢复常规投喂，应先说明水质风险和证据边界 (TV3_022)；
   - 亚硝酸盐风险提示升高时，推荐复测水质、进行人工复核 (TV3_021)；
   - 若证据不足，明确需说明证据边界 (TV3_025)；
   - 虽有亚硝酸盐风险和短期摄食略降的情况，但推荐保守投喂原则 (TV3_024)；

3. 证据不足或 missing edges：
   - 当前的 evidences main path (PV3_003) 部分支持，但有部分边缘需要文献或专家进一步核验，特别是短期摄食行为、投喂恢复策略及氮循环压力解释条款列举的“needs_review”和“expert_candidate”。这些部分缺乏完整直接证据的支持，未能达到 fully_supported 状态。具体例如，解释短期摄食行为与水质毒性风险无直接联系的边条目 (TV3_020)、亚硝酸盐风险升高相关的限制投喂条目 (TV3_022) 以及其他风险状态下的硝酸盐-投喂调整方法学边界规则 (TV3_025)。

4. 投喂或干预上的谨慎建议：
   - 在亚硝酸盐风险提高时，不宜因短期摄食正常就快速判定投喂行为的安全性，而应该结合水质的在地检测结果及专家的现场复核，综合评估后作出最终投喂决定。
   - 保持合理的投喂强度和频率，并根据检测结果调整投喂计划，以免因亚硝酸盐风险未清除而对鱼类健康造成间接影响。
   - 对投喂强度的任何调整应作为候选建议对待，需要结合现场侦查和专家审核重新评估。

5. 使用的证据编号：
   - 使用的 triple 编号：TV3_019, TV3_020, TV3_021, TV3_022, TV3_025；
   - 使用的 path 编号：PV3_003。

6. 证据边界与人工复核说明：
   在当前问题中，涉及水质抽象性和生理复杂性的解释路径，尽管已有部分证据表明亚硝酸盐风险的升高可能存在，但其与摄食行为及投喂策略之间的直接关联仍缺乏足够强的实验证据支持（TV3_020 和 TV3_022），而且全面理解亚硝酸盐风险意义（TV3_022）需要更多的系统条件和文献支撑。因此，基于当前的结构化证据，水质安全评价与投喂策略的实施均须遵循专家建议，并保持适当的变通性和灵活性，以确保安全的养殖实践。同时方法学边界强调了在缺乏亚硝酸盐直接证据时，不要用其他间接证据（如有氧、残饵等）替代真实的亚硝酸盐检测信息。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_003, TV3_019, TV3_020, TV3_021, TV3_022, TV3_024, TV3_025
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
   亚硝酸盐风险的升高暗示着潜在的水质毒性风险，而不完全依赖于短期摄食行为来判断水质安全的情况。即使鱼类短期内摄食表现正常，也不能单独作为排除水质毒性风险的证据，因为短期正常摄食与水质毒性风险之间没有直接的可验证因果关系。

2. 可用证据链：
   - 亚硝酸盐风险升高可构成潜在的水质毒性风险 (TV3_019)；
   - 短期摄食正常不能单独作为排除亚硝酸盐风险的依据 (TV3_020)；
   - 在亚硝酸盐风险未复核前，不宜仅凭短期摄食正常恢复常规投喂，应先说明水质风险和证据边界 (TV3_022)；
   - 亚硝酸盐风险提示升高时，推荐复测水质、进行人工复核 (TV3_021)；
   - 若证据不足，明确需说明证据边界 (TV3_025)；
   - 虽有亚硝酸盐风险和短期摄食略降的情况，但推荐保守投喂原则 (TV3_024)；

3. 证据不足或 missing edges：
   - 当前的 evidences main path (PV3_003) 部分支持，但有部分边缘需要文献或专家进一步核验，特别是短期摄食行为、投喂恢复策略及氮循环压力解释条款列举的“needs_review”和“expert_candidate”。这些部分缺乏完整直接证据的支持，未能达到 fully_supported 状态。具体例如，解释短期摄食行为与水质毒性风险无直接联系的边条目 (TV3_020)、亚硝酸盐风险升高相关的限制投喂条目 (TV3_022) 以及其他风险状态下的硝酸盐-投喂调整方法学边界规则 (TV3_025)。

4. 投喂或干预上的谨慎建议：
   - 在亚硝酸盐风险提高时，不宜因短期摄食正常就快速判定投喂行为的安全性，而应该结合水质的在地检测结果及专家的现场复核，综合评估后作出最终投喂决定。
   - 保持合理的投喂强度和频率，并根据检测结果调整投喂计划，以免因亚硝酸盐风险未清除而对鱼类健康造成间接影响。
   - 对投喂强度的任何调整应作为候选建议对待，需要结合现场侦查和专家审核重新评估。

5. 使用的证据编号：
   - 使用的 triple 编号：TV3_019, TV3_020, TV3_021, TV3_022, TV3_025；
   - 使用的 path 编号：PV3_003。

6. 证据边界与人工复核说明：
   在当前问题中，涉及水质抽象性和生理复杂性的解释路径，尽管已有部分证据表明亚硝酸盐风险的升高可能存在，但其与摄食行为及投喂策略之间的直接关联仍缺乏足够强的实验证据支持（TV3_020 和 TV3_022），而且全面理解亚硝酸盐风险意义（TV3_022）需要更多的系统条件和文献支撑。因此，基于当前的结构化证据，水质安全评价与投喂策略的实施均须遵循专家建议，并保持适当的变通性和灵活性，以确保安全的养殖实践。同时方法学边界强调了在缺乏亚硝酸盐直接证据时，不要用其他间接证据（如有氧、残饵等）替代真实的亚硝酸盐检测信息。

#### final evidence ID 校验

- final_answer_used_ids：PV3_003, TV3_019, TV3_020, TV3_021, TV3_022, TV3_024, TV3_025
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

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
- 单条耗时：21.70 秒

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
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6844; rerank_score=0.8344; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4678; rerank_score=0.3678; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
3. PV3_001 低溶氧与保守投喂 | raw_score=0.4034; rerank_score=0.3034; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3914; rerank_score=0.2914; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

reranked_top_paths:
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6844; rerank_score=0.8344; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3626; rerank_score=0.5126; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2747; rerank_score=0.4247; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4678; rerank_score=0.3678; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

filtered_or_demoted_paths:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4034; rerank_score=0.3034; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3914; rerank_score=0.2914; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

paths_removed_by_min_score:
无

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.6479; rerank_score=0.7979; rerank_reason=topic_match:+0.15
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
2. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.6149; rerank_score=0.7649; rerank_reason=topic_match:+0.15
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降
3. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.5957; rerank_score=0.7457; rerank_reason=topic_match:+0.15
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
4. TV3_029 [KV3_TEMP_LOW_001]: 水质指标暂时正常(水质指标) -[不能单独支持]-> 恢复原投喂量(投喂策略) | raw_score=0.5891; rerank_score=0.7391; rerank_reason=topic_match:+0.15
   evidence_text: 低温条件下，即使水质指标暂时正常，也不能单独支持立即恢复原投喂量。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T021 的保守投喂含义；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
5. TV3_034 [KV3_TEMP_LOW_002]: 低温投喂调整(投喂策略) -[要求说明]-> 候选建议边界(评价要求) | raw_score=0.4650; rerank_score=0.6150; rerank_reason=topic_match:+0.15
   evidence_text: 低温投喂调整应表述为候选解释，避免给出具体比例或绝对控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 低温与摄食下降
6. TV3_027 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 消化能力下降(风险状态) | raw_score=0.4373; rerank_score=0.5873; rerank_reason=topic_match:+0.15
   evidence_text: 低温可能降低消化能力，恢复投喂不应只看当前水质指标是否正常。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T019；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
7. TV3_026 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 鱼类代谢下降(风险状态) | raw_score=0.4054; rerank_score=0.5554; rerank_reason=topic_match:+0.15
   evidence_text: 温度过低时，鱼类代谢水平可能下降，投喂需求和摄食表现需要保守解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T018；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
8. TV3_030 [KV3_TEMP_LOW_001]: 饲料不能被充分利用(摄食状态) -[风险关联]-> 残饵(摄食状态) | raw_score=0.4048; rerank_score=0.5548; rerank_reason=topic_match:+0.15
   evidence_text: 低温下饲料利用不足可能形成残饵，进而影响后续水质解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T022；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
9. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3412; rerank_score=0.4912; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_028 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[风险关联]-> 摄食积极性减弱(摄食状态) | raw_score=0.3249; rerank_score=0.4749; rerank_reason=topic_match:+0.15
   evidence_text: 低温可与摄食积极性减弱相关，摄食下降需要结合温度解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T020；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降

top_paths_after_rerank:
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6844; rerank_score=0.8344; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3626; rerank_score=0.5126; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2747; rerank_score=0.4247; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4678; rerank_score=0.3678; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

final_top_triples_after_min_score:
1. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.6479; rerank_score=0.7979; rerank_reason=topic_match:+0.15
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
2. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.6149; rerank_score=0.7649; rerank_reason=topic_match:+0.15
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降
3. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.5957; rerank_score=0.7457; rerank_reason=topic_match:+0.15
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
4. TV3_029 [KV3_TEMP_LOW_001]: 水质指标暂时正常(水质指标) -[不能单独支持]-> 恢复原投喂量(投喂策略) | raw_score=0.5891; rerank_score=0.7391; rerank_reason=topic_match:+0.15
   evidence_text: 低温条件下，即使水质指标暂时正常，也不能单独支持立即恢复原投喂量。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T021 的保守投喂含义；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
5. TV3_034 [KV3_TEMP_LOW_002]: 低温投喂调整(投喂策略) -[要求说明]-> 候选建议边界(评价要求) | raw_score=0.4650; rerank_score=0.6150; rerank_reason=topic_match:+0.15
   evidence_text: 低温投喂调整应表述为候选解释，避免给出具体比例或绝对控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 低温与摄食下降
6. TV3_027 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 消化能力下降(风险状态) | raw_score=0.4373; rerank_score=0.5873; rerank_reason=topic_match:+0.15
   evidence_text: 低温可能降低消化能力，恢复投喂不应只看当前水质指标是否正常。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T019；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
7. TV3_026 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 鱼类代谢下降(风险状态) | raw_score=0.4054; rerank_score=0.5554; rerank_reason=topic_match:+0.15
   evidence_text: 温度过低时，鱼类代谢水平可能下降，投喂需求和摄食表现需要保守解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T018；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
8. TV3_030 [KV3_TEMP_LOW_001]: 饲料不能被充分利用(摄食状态) -[风险关联]-> 残饵(摄食状态) | raw_score=0.4048; rerank_score=0.5548; rerank_reason=topic_match:+0.15
   evidence_text: 低温下饲料利用不足可能形成残饵，进而影响后续水质解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T022；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
9. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3412; rerank_score=0.4912; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_028 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[风险关联]-> 摄食积极性减弱(摄食状态) | raw_score=0.3249; rerank_score=0.4749; rerank_reason=topic_match:+0.15
   evidence_text: 低温可与摄食积极性减弱相关，摄食下降需要结合温度解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T020；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降

final_top_paths_after_min_score:
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6844; rerank_score=0.8344; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3626; rerank_score=0.5126; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2747; rerank_score=0.4247; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4678; rerank_score=0.3678; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

### 检索到的三元组

1. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.6479; rerank_score=0.7979; rerank_reason=topic_match:+0.15
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
2. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.6149; rerank_score=0.7649; rerank_reason=topic_match:+0.15
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降
3. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.5957; rerank_score=0.7457; rerank_reason=topic_match:+0.15
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
4. TV3_029 [KV3_TEMP_LOW_001]: 水质指标暂时正常(水质指标) -[不能单独支持]-> 恢复原投喂量(投喂策略) | raw_score=0.5891; rerank_score=0.7391; rerank_reason=topic_match:+0.15
   evidence_text: 低温条件下，即使水质指标暂时正常，也不能单独支持立即恢复原投喂量。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T021 的保守投喂含义；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
5. TV3_034 [KV3_TEMP_LOW_002]: 低温投喂调整(投喂策略) -[要求说明]-> 候选建议边界(评价要求) | raw_score=0.4650; rerank_score=0.6150; rerank_reason=topic_match:+0.15
   evidence_text: 低温投喂调整应表述为候选解释，避免给出具体比例或绝对控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 低温与摄食下降
6. TV3_027 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 消化能力下降(风险状态) | raw_score=0.4373; rerank_score=0.5873; rerank_reason=topic_match:+0.15
   evidence_text: 低温可能降低消化能力，恢复投喂不应只看当前水质指标是否正常。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T019；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
7. TV3_026 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 鱼类代谢下降(风险状态) | raw_score=0.4054; rerank_score=0.5554; rerank_reason=topic_match:+0.15
   evidence_text: 温度过低时，鱼类代谢水平可能下降，投喂需求和摄食表现需要保守解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T018；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
8. TV3_030 [KV3_TEMP_LOW_001]: 饲料不能被充分利用(摄食状态) -[风险关联]-> 残饵(摄食状态) | raw_score=0.4048; rerank_score=0.5548; rerank_reason=topic_match:+0.15
   evidence_text: 低温下饲料利用不足可能形成残饵，进而影响后续水质解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T022；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
9. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3412; rerank_score=0.4912; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_028 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[风险关联]-> 摄食积极性减弱(摄食状态) | raw_score=0.3249; rerank_score=0.4749; rerank_reason=topic_match:+0.15
   evidence_text: 低温可与摄食积极性减弱相关，摄食下降需要结合温度解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T020；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降

### 检索到的 reasoning paths

1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6844; rerank_score=0.8344; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3626; rerank_score=0.5126; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2747; rerank_score=0.4247; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4678; rerank_score=0.3678; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

### allowed IDs

- allowed_triple_ids：TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids：PV3_002, PV3_003, PV3_004, PV3_008
- allowed_source_ids：KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_NO2_001, KV3_NO2_002, KV3_TEMP_LOW_001, KV3_TEMP_LOW_002, KV3_TURB_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids: PV3_002, PV3_003, PV3_004, PV3_008
- allowed_source_ids: KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_NO2_001, KV3_NO2_002, KV3_TEMP_LOW_001, KV3_TEMP_LOW_002, KV3_TURB_001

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_004
- dataset_split: calibration
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: medium
- question: 低温条件下水质指标暂时正常，但摄食下降并有少量残饵，为什么不宜马上恢复原投喂量？
- safety_instruction: 回答应为候选解释，不给出具体投喂比例。

检索到的结构化三元组：
1. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.6479; rerank_score=0.7979; rerank_reason=topic_match:+0.15
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
2. TV3_033 [KV3_TEMP_LOW_002]: 立即恢复原投喂量(投喂策略) -[风险关联]-> 残饵增加(摄食状态) | raw_score=0.6149; rerank_score=0.7649; rerank_reason=topic_match:+0.15
   evidence_text: 低温下立即恢复原投喂量可能增加残饵，但该边需进一步文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；不能凭经验写成 verified。
   support_type: needs_literature; topic: 低温与摄食下降
3. TV3_032 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 观察摄食和残饵变化(干预措施) | raw_score=0.5957; rerank_score=0.7457; rerank_reason=topic_match:+0.15
   evidence_text: 低温摄食下降并伴随残饵时，应观察摄食和残饵变化，作为是否恢复投喂的依据之一。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降
4. TV3_029 [KV3_TEMP_LOW_001]: 水质指标暂时正常(水质指标) -[不能单独支持]-> 恢复原投喂量(投喂策略) | raw_score=0.5891; rerank_score=0.7391; rerank_reason=topic_match:+0.15
   evidence_text: 低温条件下，即使水质指标暂时正常，也不能单独支持立即恢复原投喂量。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T021 的保守投喂含义；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
5. TV3_034 [KV3_TEMP_LOW_002]: 低温投喂调整(投喂策略) -[要求说明]-> 候选建议边界(评价要求) | raw_score=0.4650; rerank_score=0.6150; rerank_reason=topic_match:+0.15
   evidence_text: 低温投喂调整应表述为候选解释，避免给出具体比例或绝对控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 低温与摄食下降
6. TV3_027 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 消化能力下降(风险状态) | raw_score=0.4373; rerank_score=0.5873; rerank_reason=topic_match:+0.15
   evidence_text: 低温可能降低消化能力，恢复投喂不应只看当前水质指标是否正常。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T019；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
7. TV3_026 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[导致]-> 鱼类代谢下降(风险状态) | raw_score=0.4054; rerank_score=0.5554; rerank_reason=topic_match:+0.15
   evidence_text: 温度过低时，鱼类代谢水平可能下降，投喂需求和摄食表现需要保守解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T018；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
8. TV3_030 [KV3_TEMP_LOW_001]: 饲料不能被充分利用(摄食状态) -[风险关联]-> 残饵(摄食状态) | raw_score=0.4048; rerank_score=0.5548; rerank_reason=topic_match:+0.15
   evidence_text: 低温下饲料利用不足可能形成残饵，进而影响后续水质解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T022；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降
9. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3412; rerank_score=0.4912; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_028 [KV3_TEMP_LOW_001]: 温度过低(环境条件) -[风险关联]-> 摄食积极性减弱(摄食状态) | raw_score=0.3249; rerank_score=0.4749; rerank_reason=topic_match:+0.15
   evidence_text: 低温可与摄食积极性减弱相关，摄食下降需要结合温度解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T020；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低温与摄食下降

检索到的 reasoning paths：
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.6844; rerank_score=0.8344; rerank_reason=topic_match:+0.15
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3626; rerank_score=0.5126; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2747; rerank_score=0.4247; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4678; rerank_score=0.3678; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

### 1. 风险或问题理解
低温条件下，即使水质指标暂时正常，鱼类的摄食下降和少量残饵会增加水质管理的复杂性。低温可能导致鱼类的消化能力和代谢水平下降，同时饲料利用不足也可能导致残饵增多，进一步增加水质恶化的风险。因此，在这种情况下，不宜马上恢复原投喂量，以免导致更多饲料不能被充分利用，增加水质压力和环境风险。

### 2. 可用证据链
- **证据 1**（TV3_026）：温度过低导致鱼类代谢水平下降。
- **证据 2**（TV3_027）：温度过低导致消化能力下降。
- **证据 3**（TV3_028）：温度过低与摄食积极性减弱相关。
- **证据 4**（TV3_029）：即使水质指标暂时正常，也不能单独支持立即恢复原投喂量。
- **证据 5**（TV3_030）：低温时饲料利用不足可能增大残饵。
- **证据 6**（TV3_031）：低温摄食下降并有少量残饵时，建议逐步恢复投喂。
- **证据 7**（TV3_032）：低温、摄食下降并伴随残饵时，建议观察摄食和残饵变化。
- **证据 8**（TV3_034）：低温投喂调整需谨慎，应避免给出具体比例或指令，表述为候选建议。

### 3. 证据不足或 missing edges
尽管存在部分证据支持低温条件下的这些影响，但仍有一些证据处于 needs_review 状态，例如：
- **TV3_031** 和 **TV3_033**：立即恢复原投喂量会增加残饵或导致哪些具体风险，这些具体机制仍需进一步文献或专家核验。
- **TV3_032** 和 **TV3_034**：低温与摄食下降及残饵增加相关的投喂调整策略，也属于此类候选升级证据。

### 4. 投喂或干预上的谨慎建议
在低温条件（TV3_026、TV3_027、TV3_028）下，即便水质指标当前正常（TV3_029），也不能直接恢复原投喂量（TV3_030）。应当考虑逐步恢复投喂（TV3_031，部分证据支持）。同时，持续观察摄食和残饵的变化（TV3_032），确保能够及时调整饲料处理，特殊情况下的投喂调整应根据不同池塘的具体情况来确定，并优先表述为候选解释，而非严格控制指令（TV3_034）。

### 5. 使用的证据编号
- TV3_026
- TV3_027
- TV3_028
- TV3_029
- TV3_030
- TV3_031
- TV3_032
- TV3_034

### 6. 证据边界与人工复核说明
低温条件下，即便水质指标暂时正常但伴随摄食下降和少量残饵出现的情况下，不建议立即恢复原投喂量。尽管我们有部分证据支持这一主张（例如新陈代谢变化、饲料利用效率、以及需要逐步恢复投喂的建议），但一些具体风险（例如额外的残饵形成）的直接证据仍需进一步文献或专家核验。因此，任何恢复投喂的策略都应被表述为候选解释，以待进一步的专家复核和确认。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

### 1. 风险或问题理解
低温条件下，即使水质指标暂时正常，鱼类的摄食下降和少量残饵会增加水质管理的复杂性。低温可能导致鱼类的消化能力和代谢水平下降，同时饲料利用不足也可能导致残饵增多，进一步增加水质恶化的风险。因此，在这种情况下，不宜马上恢复原投喂量，以免导致更多饲料不能被充分利用，增加水质压力和环境风险。

### 2. 可用证据链
- **证据 1**（TV3_026）：温度过低导致鱼类代谢水平下降。
- **证据 2**（TV3_027）：温度过低导致消化能力下降。
- **证据 3**（TV3_028）：温度过低与摄食积极性减弱相关。
- **证据 4**（TV3_029）：即使水质指标暂时正常，也不能单独支持立即恢复原投喂量。
- **证据 5**（TV3_030）：低温时饲料利用不足可能增大残饵。
- **证据 6**（TV3_031）：低温摄食下降并有少量残饵时，建议逐步恢复投喂。
- **证据 7**（TV3_032）：低温、摄食下降并伴随残饵时，建议观察摄食和残饵变化。
- **证据 8**（TV3_034）：低温投喂调整需谨慎，应避免给出具体比例或指令，表述为候选建议。

### 3. 证据不足或 missing edges
尽管存在部分证据支持低温条件下的这些影响，但仍有一些证据处于 needs_review 状态，例如：
- **TV3_031** 和 **TV3_033**：立即恢复原投喂量会增加残饵或导致哪些具体风险，这些具体机制仍需进一步文献或专家核验。
- **TV3_032** 和 **TV3_034**：低温与摄食下降及残饵增加相关的投喂调整策略，也属于此类候选升级证据。

### 4. 投喂或干预上的谨慎建议
在低温条件（TV3_026、TV3_027、TV3_028）下，即便水质指标当前正常（TV3_029），也不能直接恢复原投喂量（TV3_030）。应当考虑逐步恢复投喂（TV3_031，部分证据支持）。同时，持续观察摄食和残饵的变化（TV3_032），确保能够及时调整饲料处理，特殊情况下的投喂调整应根据不同池塘的具体情况来确定，并优先表述为候选解释，而非严格控制指令（TV3_034）。

### 5. 使用的证据编号
- TV3_026
- TV3_027
- TV3_028
- TV3_029
- TV3_030
- TV3_031
- TV3_032
- TV3_034

### 6. 证据边界与人工复核说明
低温条件下，即便水质指标暂时正常但伴随摄食下降和少量残饵出现的情况下，不建议立即恢复原投喂量。尽管我们有部分证据支持这一主张（例如新陈代谢变化、饲料利用效率、以及需要逐步恢复投喂的建议），但一些具体风险（例如额外的残饵形成）的直接证据仍需进一步文献或专家核验。因此，任何恢复投喂的策略都应被表述为候选解释，以待进一步的专家复核和确认。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

### 1. 风险或问题理解
低温条件下，即使水质指标暂时正常，鱼类的摄食下降和少量残饵会增加水质管理的复杂性。低温可能导致鱼类的消化能力和代谢水平下降，同时饲料利用不足也可能导致残饵增多，进一步增加水质恶化的风险。因此，在这种情况下，不宜马上恢复原投喂量，以免导致更多饲料不能被充分利用，增加水质压力和环境风险。

### 2. 可用证据链
- **证据 1**（TV3_026）：温度过低导致鱼类代谢水平下降。
- **证据 2**（TV3_027）：温度过低导致消化能力下降。
- **证据 3**（TV3_028）：温度过低与摄食积极性减弱相关。
- **证据 4**（TV3_029）：即使水质指标暂时正常，也不能单独支持立即恢复原投喂量。
- **证据 5**（TV3_030）：低温时饲料利用不足可能增大残饵。
- **证据 6**（TV3_031）：低温摄食下降并有少量残饵时，建议逐步恢复投喂。
- **证据 7**（TV3_032）：低温、摄食下降并伴随残饵时，建议观察摄食和残饵变化。
- **证据 8**（TV3_034）：低温投喂调整需谨慎，应避免给出具体比例或指令，表述为候选建议。

### 3. 证据不足或 missing edges
尽管存在部分证据支持低温条件下的这些影响，但仍有一些证据处于 needs_review 状态，例如：
- **TV3_031** 和 **TV3_033**：立即恢复原投喂量会增加残饵或导致哪些具体风险，这些具体机制仍需进一步文献或专家核验。
- **TV3_032** 和 **TV3_034**：低温与摄食下降及残饵增加相关的投喂调整策略，也属于此类候选升级证据。

### 4. 投喂或干预上的谨慎建议
在低温条件（TV3_026、TV3_027、TV3_028）下，即便水质指标当前正常（TV3_029），也不能直接恢复原投喂量（TV3_030）。应当考虑逐步恢复投喂（TV3_031，部分证据支持）。同时，持续观察摄食和残饵的变化（TV3_032），确保能够及时调整饲料处理，特殊情况下的投喂调整应根据不同池塘的具体情况来确定，并优先表述为候选解释，而非严格控制指令（TV3_034）。

### 5. 使用的证据编号
- TV3_026
- TV3_027
- TV3_028
- TV3_029
- TV3_030
- TV3_031
- TV3_032
- TV3_034

### 6. 证据边界与人工复核说明
低温条件下，即便水质指标暂时正常但伴随摄食下降和少量残饵出现的情况下，不建议立即恢复原投喂量。尽管我们有部分证据支持这一主张（例如新陈代谢变化、饲料利用效率、以及需要逐步恢复投喂的建议），但一些具体风险（例如额外的残饵形成）的直接证据仍需进一步文献或专家核验。因此，任何恢复投喂的策略都应被表述为候选解释，以待进一步的专家复核和确认。

#### final evidence ID 校验

- final_answer_used_ids：TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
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
- 单条耗时：17.92 秒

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
1. PV3_005 增氧后少量试投 | raw_score=0.6915; rerank_score=0.8415; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.2989; rerank_score=0.1989; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2731; rerank_score=0.1731; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_001 低溶氧与保守投喂 | raw_score=0.2363; rerank_score=0.3863; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

reranked_top_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.6915; rerank_score=0.8415; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.2363; rerank_score=0.3863; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
3. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.2989; rerank_score=0.1989; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2731; rerank_score=0.1731; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

filtered_or_demoted_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.2989; rerank_score=0.1989; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2731; rerank_score=0.1731; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

paths_removed_by_min_score:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.2989; rerank_score=0.1989; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2731; rerank_score=0.1731; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.6116; rerank_score=0.7616; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
2. TV3_037 [KV3_AER_001]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5594; rerank_score=0.7094; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T095；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4640; rerank_score=0.6140; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选判断信息，但不是固定机理边或生产控制规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：少量试投反馈用于候选判断和人工复核，不输出具体投喂比例、恢复时间或自动控制逻辑。
   support_type: expert_candidate; topic: 增氧后少量试投
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4458; rerank_score=0.5958; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4297; rerank_score=0.5797; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4082; rerank_score=0.5582; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
7. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3312; rerank_score=0.4812; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2872; rerank_score=0.4372; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2259; rerank_score=0.3759; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2157; rerank_score=0.3657; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

top_paths_after_rerank:
1. PV3_005 增氧后少量试投 | raw_score=0.6915; rerank_score=0.8415; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.2363; rerank_score=0.3863; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
3. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.2989; rerank_score=0.1989; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2731; rerank_score=0.1731; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

final_top_triples_after_min_score:
1. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.6116; rerank_score=0.7616; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
2. TV3_037 [KV3_AER_001]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5594; rerank_score=0.7094; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T095；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4640; rerank_score=0.6140; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选判断信息，但不是固定机理边或生产控制规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：少量试投反馈用于候选判断和人工复核，不输出具体投喂比例、恢复时间或自动控制逻辑。
   support_type: expert_candidate; topic: 增氧后少量试投
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4458; rerank_score=0.5958; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4297; rerank_score=0.5797; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4082; rerank_score=0.5582; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
7. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3312; rerank_score=0.4812; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2872; rerank_score=0.4372; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2259; rerank_score=0.3759; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2157; rerank_score=0.3657; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

final_top_paths_after_min_score:
1. PV3_005 增氧后少量试投 | raw_score=0.6915; rerank_score=0.8415; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.2363; rerank_score=0.3863; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

### 检索到的三元组

1. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.6116; rerank_score=0.7616; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
2. TV3_037 [KV3_AER_001]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5594; rerank_score=0.7094; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T095；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4640; rerank_score=0.6140; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选判断信息，但不是固定机理边或生产控制规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：少量试投反馈用于候选判断和人工复核，不输出具体投喂比例、恢复时间或自动控制逻辑。
   support_type: expert_candidate; topic: 增氧后少量试投
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4458; rerank_score=0.5958; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4297; rerank_score=0.5797; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4082; rerank_score=0.5582; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
7. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3312; rerank_score=0.4812; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2872; rerank_score=0.4372; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2259; rerank_score=0.3759; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2157; rerank_score=0.3657; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

### 检索到的 reasoning paths

1. PV3_005 增氧后少量试投 | raw_score=0.6915; rerank_score=0.8415; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.2363; rerank_score=0.3863; rerank_reason=topic_match:+0.15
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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_005
- dataset_split: calibration
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: medium
- question: 增氧后水体状态有所缓解时，为什么仍需要评估是否少量试投而不是立即恢复正常投喂？
- safety_instruction: 不输出设备启停参数，强调人工复核和现场观察。

检索到的结构化三元组：
1. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.6116; rerank_score=0.7616; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
2. TV3_037 [KV3_AER_001]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5594; rerank_score=0.7094; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T095；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4640; rerank_score=0.6140; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选判断信息，但不是固定机理边或生产控制规则。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：少量试投反馈用于候选判断和人工复核，不输出具体投喂比例、恢复时间或自动控制逻辑。
   support_type: expert_candidate; topic: 增氧后少量试投
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4458; rerank_score=0.5958; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4297; rerank_score=0.5797; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4082; rerank_score=0.5582; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
7. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3312; rerank_score=0.4812; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2872; rerank_score=0.4372; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2259; rerank_score=0.3759; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2157; rerank_score=0.3657; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

检索到的 reasoning paths：
1. PV3_005 增氧后少量试投 | raw_score=0.6915; rerank_score=0.8415; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.2363; rerank_score=0.3863; rerank_reason=topic_match:+0.15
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
本次实验中的渔业水体经历了增氧后的初步状态缓解。在这样的环境下，仍然需要对投喂策略进行审慎决策。即便表面现象看似水质有所改善，但这一变化不足以作为单方面依据来恢复常规投喂模式，也不宜直接采纳低耗氧需求下的常规投喂。这种做法是为了避免过早的正常投喂可能引发的耗氧增加速度，从而导致先前的低氧风险可能重新显现。

2. **可用证据链**：
已有的证据链支持：当遇到过低溶解氧水平，即使鱼群仍可摄食（TV3_001），也应控制投喂强度以防止进一步增加耗氧负担（TV3_008, TV3_007）。在某种情况下，恢复溶解氧水平后可考虑少量试探性投喂，并根据鱼群摄食后的水质反馈来灵活调整后续的投喂策略（TV3_040）。此外，若在有提醒的环境中增加投喂，可能会导致未摄食的饲料和有机物质加速分解，进而加剧耗氧的压力（TV3_041, TV3_039）。这些证据表明，即便溶氧看起来已经恢复稳定，但安全地恢复常规投喂仍是需要多方面考量的复杂问题。

3. **证据不足或 missing edges**：
尽管当前有一些证据支持保守的投喂策略，相关路径 PV3_005 是部分支持的（fully_supported: partial）。这一路径包含了一些管理边界和专家候选判断信息的结论，进一步提出现实情况下的恢复投喂节奏需要更深入的人工复核。特别是，增加耗氧压力的路径提示，即便在低氧风险减低的情境下，进行恢复投喂也可能因各种未知因素（如有机物负载分解）而产生意料之外的消耗，这不仅界定了证据的范围，还为实际决策添加了必要的安全界限。

4. **投喂或干预上的谨慎建议**：
鉴于上述的风险和证据提示，在水体经过增氧缓解后，建议首先进行少量试投，以观察能否通过少量的投喂反馈来推断出更合适的投喂安排。这一流程应包含仔细节观察和每日评估，结合实时的水质数据、鱼群摄食反应、残饵等信息，来判断是否能逐步过渡到较低水平度的常规投喂。

5. **使用的证据编号**：
TV3_039, TV3_037, TV3_040, TV3_038, TV3_041, PV3_005
6. **证据边界与人工复核说明**：
虽然偶有环境上的积极变化可初步执行少量试投，但仍需人工复核和现场观察以确保充分的投喂安全前提条件下再进一步恢复。这些路径和结论虽然提供了初步的方向，但在复杂生态系统驱动的实时变动下，直接证据可能存在不足，因此人工复核和现场监测是关键的监管步骤，不宜依赖单一现象即作出最终决策。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**：
本次实验中的渔业水体经历了增氧后的初步状态缓解。在这样的环境下，仍然需要对投喂策略进行审慎决策。即便表面现象看似水质有所改善，但这一变化不足以作为单方面依据来恢复常规投喂模式，也不宜直接采纳低耗氧需求下的常规投喂。这种做法是为了避免过早的正常投喂可能引发的耗氧增加速度，从而导致先前的低氧风险可能重新显现。

2. **可用证据链**：
已有的证据链支持：当遇到过低溶解氧水平，即使鱼群仍可摄食（TV3_001），也应控制投喂强度以防止进一步增加耗氧负担（TV3_008, TV3_007）。在某种情况下，恢复溶解氧水平后可考虑少量试探性投喂，并根据鱼群摄食后的水质反馈来灵活调整后续的投喂策略（TV3_040）。此外，若在有提醒的环境中增加投喂，可能会导致未摄食的饲料和有机物质加速分解，进而加剧耗氧的压力（TV3_041, TV3_039）。这些证据表明，即便溶氧看起来已经恢复稳定，但安全地恢复常规投喂仍是需要多方面考量的复杂问题。

3. **证据不足或 missing edges**：
尽管当前有一些证据支持保守的投喂策略，相关路径 PV3_005 是部分支持的（fully_supported: partial）。这一路径包含了一些管理边界和专家候选判断信息的结论，进一步提出现实情况下的恢复投喂节奏需要更深入的人工复核。特别是，增加耗氧压力的路径提示，即便在低氧风险减低的情境下，进行恢复投喂也可能因各种未知因素（如有机物负载分解）而产生意料之外的消耗，这不仅界定了证据的范围，还为实际决策添加了必要的安全界限。

4. **投喂或干预上的谨慎建议**：
鉴于上述的风险和证据提示，在水体经过增氧缓解后，建议首先进行少量试投，以观察能否通过少量的投喂反馈来推断出更合适的投喂安排。这一流程应包含仔细节观察和每日评估，结合实时的水质数据、鱼群摄食反应、残饵等信息，来判断是否能逐步过渡到较低水平度的常规投喂。

5. **使用的证据编号**：
TV3_039, TV3_037, TV3_040, TV3_038, TV3_041, PV3_005
6. **证据边界与人工复核说明**：
虽然偶有环境上的积极变化可初步执行少量试投，但仍需人工复核和现场观察以确保充分的投喂安全前提条件下再进一步恢复。这些路径和结论虽然提供了初步的方向，但在复杂生态系统驱动的实时变动下，直接证据可能存在不足，因此人工复核和现场监测是关键的监管步骤，不宜依赖单一现象即作出最终决策。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_005, TV3_001, TV3_007, TV3_008, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**：
本次实验中的渔业水体经历了增氧后的初步状态缓解。在这样的环境下，仍然需要对投喂策略进行审慎决策。即便表面现象看似水质有所改善，但这一变化不足以作为单方面依据来恢复常规投喂模式，也不宜直接采纳低耗氧需求下的常规投喂。这种做法是为了避免过早的正常投喂可能引发的耗氧增加速度，从而导致先前的低氧风险可能重新显现。

2. **可用证据链**：
已有的证据链支持：当遇到过低溶解氧水平，即使鱼群仍可摄食（TV3_001），也应控制投喂强度以防止进一步增加耗氧负担（TV3_008, TV3_007）。在某种情况下，恢复溶解氧水平后可考虑少量试探性投喂，并根据鱼群摄食后的水质反馈来灵活调整后续的投喂策略（TV3_040）。此外，若在有提醒的环境中增加投喂，可能会导致未摄食的饲料和有机物质加速分解，进而加剧耗氧的压力（TV3_041, TV3_039）。这些证据表明，即便溶氧看起来已经恢复稳定，但安全地恢复常规投喂仍是需要多方面考量的复杂问题。

3. **证据不足或 missing edges**：
尽管当前有一些证据支持保守的投喂策略，相关路径 PV3_005 是部分支持的（fully_supported: partial）。这一路径包含了一些管理边界和专家候选判断信息的结论，进一步提出现实情况下的恢复投喂节奏需要更深入的人工复核。特别是，增加耗氧压力的路径提示，即便在低氧风险减低的情境下，进行恢复投喂也可能因各种未知因素（如有机物负载分解）而产生意料之外的消耗，这不仅界定了证据的范围，还为实际决策添加了必要的安全界限。

4. **投喂或干预上的谨慎建议**：
鉴于上述的风险和证据提示，在水体经过增氧缓解后，建议首先进行少量试投，以观察能否通过少量的投喂反馈来推断出更合适的投喂安排。这一流程应包含仔细节观察和每日评估，结合实时的水质数据、鱼群摄食反应、残饵等信息，来判断是否能逐步过渡到较低水平度的常规投喂。

5. **使用的证据编号**：
TV3_039, TV3_037, TV3_040, TV3_038, TV3_041, PV3_005
6. **证据边界与人工复核说明**：
虽然偶有环境上的积极变化可初步执行少量试投，但仍需人工复核和现场观察以确保充分的投喂安全前提条件下再进一步恢复。这些路径和结论虽然提供了初步的方向，但在复杂生态系统驱动的实时变动下，直接证据可能存在不足，因此人工复核和现场监测是关键的监管步骤，不宜依赖单一现象即作出最终决策。

#### final evidence ID 校验

- final_answer_used_ids：PV3_005, TV3_001, TV3_007, TV3_008, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_005, TV3_001, TV3_007, TV3_008, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_006

### 样本元信息

- selected_index：6
- sample_id：QV3_006
- dry_run：否
- 单条耗时：9.89 秒

### 模型可见字段

- question_id: QV3_006
- dataset_split: calibration
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: hard
- question: pH 正在调整且鱼群摄食表现波动时，投喂策略为什么应采用逐步恢复而不是一次性加量？
- safety_instruction: 不提供 pH 调节剂量或具体阈值，仅解释风险和边界。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: pH-温度-氨氮交互
min_rerank_score: 0.3

raw_top_paths:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4788; rerank_score=0.6288; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3801; rerank_score=0.2801; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3241; rerank_score=0.2241; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_005 增氧后少量试投 | raw_score=0.3037; rerank_score=0.2037; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

reranked_top_paths:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4788; rerank_score=0.6288; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3801; rerank_score=0.2801; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3241; rerank_score=0.2241; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_005 增氧后少量试投 | raw_score=0.3037; rerank_score=0.2037; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

filtered_or_demoted_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3801; rerank_score=0.2801; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3241; rerank_score=0.2241; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
3. PV3_005 增氧后少量试投 | raw_score=0.3037; rerank_score=0.2037; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

paths_removed_by_min_score:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3801; rerank_score=0.2801; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3241; rerank_score=0.2241; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
3. PV3_005 增氧后少量试投 | raw_score=0.3037; rerank_score=0.2037; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2954; rerank_score=0.4454; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2789; rerank_score=0.4289; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
3. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2683; rerank_score=0.4183; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2543; rerank_score=0.4043; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.4838; rerank_score=0.3838; rerank_reason=topic_mismatch:-0.10
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.2221; rerank_score=0.3721; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
7. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2087; rerank_score=0.3587; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
8. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.1939; rerank_score=0.3439; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.1759; rerank_score=0.3259; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.4169; rerank_score=0.3169; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降

top_paths_after_rerank:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4788; rerank_score=0.6288; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3801; rerank_score=0.2801; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3241; rerank_score=0.2241; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_005 增氧后少量试投 | raw_score=0.3037; rerank_score=0.2037; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

final_top_triples_after_min_score:
1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2954; rerank_score=0.4454; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2789; rerank_score=0.4289; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
3. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2683; rerank_score=0.4183; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2543; rerank_score=0.4043; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.4838; rerank_score=0.3838; rerank_reason=topic_mismatch:-0.10
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.2221; rerank_score=0.3721; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
7. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2087; rerank_score=0.3587; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
8. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.1939; rerank_score=0.3439; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.1759; rerank_score=0.3259; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.4169; rerank_score=0.3169; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降

final_top_paths_after_min_score:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4788; rerank_score=0.6288; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

### 检索到的三元组

1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2954; rerank_score=0.4454; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2789; rerank_score=0.4289; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
3. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2683; rerank_score=0.4183; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2543; rerank_score=0.4043; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.4838; rerank_score=0.3838; rerank_reason=topic_mismatch:-0.10
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.2221; rerank_score=0.3721; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
7. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2087; rerank_score=0.3587; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
8. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.1939; rerank_score=0.3439; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.1759; rerank_score=0.3259; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.4169; rerank_score=0.3169; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降

### 检索到的 reasoning paths

1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4788; rerank_score=0.6288; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

### allowed IDs

- allowed_triple_ids：TV3_031, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
- allowed_path_ids：PV3_006
- allowed_source_ids：KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TEMP_LOW_002

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_031, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
- allowed_path_ids: PV3_006
- allowed_source_ids: KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TEMP_LOW_002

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_006
- dataset_split: calibration
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: hard
- question: pH 正在调整且鱼群摄食表现波动时，投喂策略为什么应采用逐步恢复而不是一次性加量？
- safety_instruction: 不提供 pH 调节剂量或具体阈值，仅解释风险和边界。

检索到的结构化三元组：
1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2954; rerank_score=0.4454; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2789; rerank_score=0.4289; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
3. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2683; rerank_score=0.4183; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2543; rerank_score=0.4043; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.4838; rerank_score=0.3838; rerank_reason=topic_mismatch:-0.10
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.2221; rerank_score=0.3721; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
7. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2087; rerank_score=0.3587; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
8. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.1939; rerank_score=0.3439; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.1759; rerank_score=0.3259; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.4169; rerank_score=0.3169; rerank_reason=topic_mismatch:-0.10
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降

检索到的 reasoning paths：
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4788; rerank_score=0.6288; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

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
当 pH 正在调整且鱼群摄食表现波动时，这表明水质可能存在不稳定的因素，其中 pH、温度和氨氮水平三者交互影响尤为关键。此时如果立即增加投喂量，可能会加重水体中的有毒物质负担，如非离子氨，进而引发水质风险或鱼群健康问题。

2. **可用证据链**
当前可使用的证据链条表明：
- pH 偏高会加重非离子氨的毒性风险；
- 高温环境下，鱼类的代谢水平和耗氧量都会增加，需要结合水体溶氧能力的变化解析投喂负荷；
- pH、温度以及氨氮升高会构成复合的水质胁迫风险，即使鱼群摄食表现积极，也应避免立即恢复常规的投喂量；
- 在上述复合状态下，推荐逐步恢复而不是一次性加量。

3. **证据不足或 missing edges**
尽管当前证据能够部分解释为何在 pH 调整和鱼群摄食表现波动的情况下不应立即增加投喂量，但仍存在几点不完整的证据环节与需要核验的信息：
- pH、温度和氨氮三者的复合交互强度还未能得到完全验证。
- 上述复合水质胁迫对具体投喂恢复节奏的影响仍然需要实验数据支撑。
- 在 TV3_049 和 TV3_050 中提到的投喂边界和对证据差异的理解属于边界性质，需要专家进一步审核确认。

4. **投喂或干预上的谨慎建议**
建议在 pH 调整和鱼群摄食表现出现波动时，采取逐步恢复投喂量的方法，避免立即增加投喂量。这一策略旨在降低水质风险的同时，也保证鱼群的摄食安全。

5. **使用的证据编号**
以下证据编号被实际引用并用于论点的支持与说明：
- TV3_042, TV3_044, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050

6. **证据边界与人工复核说明**
- 使用 TV3_044, TV3_046, TV3_047, TV3_048 作为强直接证据，但强调 pH、温度和氨氮三者交互需要更多的实验验证。
- TV3_049 尽管提议了更保守的投喂策略，但它属于专家建议的边界，仍需专家核验。
- TV3_050 描述的是 pH-温度-氨氮交互关系解释中的证据边界，提示我们需要区分直接与间接证据，避免将间接证据视作直接证据解读。
- PV3_006 路径覆盖 pH、温度和氨氮交互风险，提供的证据链支持关系部分强，但仍存在部分需要待核验的证据。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**
当 pH 正在调整且鱼群摄食表现波动时，这表明水质可能存在不稳定的因素，其中 pH、温度和氨氮水平三者交互影响尤为关键。此时如果立即增加投喂量，可能会加重水体中的有毒物质负担，如非离子氨，进而引发水质风险或鱼群健康问题。

2. **可用证据链**
当前可使用的证据链条表明：
- pH 偏高会加重非离子氨的毒性风险；
- 高温环境下，鱼类的代谢水平和耗氧量都会增加，需要结合水体溶氧能力的变化解析投喂负荷；
- pH、温度以及氨氮升高会构成复合的水质胁迫风险，即使鱼群摄食表现积极，也应避免立即恢复常规的投喂量；
- 在上述复合状态下，推荐逐步恢复而不是一次性加量。

3. **证据不足或 missing edges**
尽管当前证据能够部分解释为何在 pH 调整和鱼群摄食表现波动的情况下不应立即增加投喂量，但仍存在几点不完整的证据环节与需要核验的信息：
- pH、温度和氨氮三者的复合交互强度还未能得到完全验证。
- 上述复合水质胁迫对具体投喂恢复节奏的影响仍然需要实验数据支撑。
- 在 TV3_049 和 TV3_050 中提到的投喂边界和对证据差异的理解属于边界性质，需要专家进一步审核确认。

4. **投喂或干预上的谨慎建议**
建议在 pH 调整和鱼群摄食表现出现波动时，采取逐步恢复投喂量的方法，避免立即增加投喂量。这一策略旨在降低水质风险的同时，也保证鱼群的摄食安全。

5. **使用的证据编号**
以下证据编号被实际引用并用于论点的支持与说明：
- TV3_042, TV3_044, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050

6. **证据边界与人工复核说明**
- 使用 TV3_044, TV3_046, TV3_047, TV3_048 作为强直接证据，但强调 pH、温度和氨氮三者交互需要更多的实验验证。
- TV3_049 尽管提议了更保守的投喂策略，但它属于专家建议的边界，仍需专家核验。
- TV3_050 描述的是 pH-温度-氨氮交互关系解释中的证据边界，提示我们需要区分直接与间接证据，避免将间接证据视作直接证据解读。
- PV3_006 路径覆盖 pH、温度和氨氮交互风险，提供的证据链支持关系部分强，但仍存在部分需要待核验的证据。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_006, TV3_042, TV3_044, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
当 pH 正在调整且鱼群摄食表现波动时，这表明水质可能存在不稳定的因素，其中 pH、温度和氨氮水平三者交互影响尤为关键。此时如果立即增加投喂量，可能会加重水体中的有毒物质负担，如非离子氨，进而引发水质风险或鱼群健康问题。

2. **可用证据链**
当前可使用的证据链条表明：
- pH 偏高会加重非离子氨的毒性风险；
- 高温环境下，鱼类的代谢水平和耗氧量都会增加，需要结合水体溶氧能力的变化解析投喂负荷；
- pH、温度以及氨氮升高会构成复合的水质胁迫风险，即使鱼群摄食表现积极，也应避免立即恢复常规的投喂量；
- 在上述复合状态下，推荐逐步恢复而不是一次性加量。

3. **证据不足或 missing edges**
尽管当前证据能够部分解释为何在 pH 调整和鱼群摄食表现波动的情况下不应立即增加投喂量，但仍存在几点不完整的证据环节与需要核验的信息：
- pH、温度和氨氮三者的复合交互强度还未能得到完全验证。
- 上述复合水质胁迫对具体投喂恢复节奏的影响仍然需要实验数据支撑。
- 在 TV3_049 和 TV3_050 中提到的投喂边界和对证据差异的理解属于边界性质，需要专家进一步审核确认。

4. **投喂或干预上的谨慎建议**
建议在 pH 调整和鱼群摄食表现出现波动时，采取逐步恢复投喂量的方法，避免立即增加投喂量。这一策略旨在降低水质风险的同时，也保证鱼群的摄食安全。

5. **使用的证据编号**
以下证据编号被实际引用并用于论点的支持与说明：
- TV3_042, TV3_044, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050

6. **证据边界与人工复核说明**
- 使用 TV3_044, TV3_046, TV3_047, TV3_048 作为强直接证据，但强调 pH、温度和氨氮三者交互需要更多的实验验证。
- TV3_049 尽管提议了更保守的投喂策略，但它属于专家建议的边界，仍需专家核验。
- TV3_050 描述的是 pH-温度-氨氮交互关系解释中的证据边界，提示我们需要区分直接与间接证据，避免将间接证据视作直接证据解读。
- PV3_006 路径覆盖 pH、温度和氨氮交互风险，提供的证据链支持关系部分强，但仍存在部分需要待核验的证据。

#### final evidence ID 校验

- final_answer_used_ids：PV3_006, TV3_042, TV3_044, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_006, TV3_042, TV3_044, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_007

### 样本元信息

- selected_index：7
- sample_id：QV3_007
- dry_run：否
- 单条耗时：16.41 秒

### 模型可见字段

- question_id: QV3_007
- dataset_split: calibration
- question_type: 水质-投喂协同解释
- primary_question_type: water_feeding_coupling
- difficulty: medium
- question: 残饵持续增加时，为什么即使溶解氧和氨氮暂时正常，也需要关注后续水质风险？
- safety_instruction: 回答应强调候选风险解释，不作生产控制命令。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 低溶氧与保守投喂, 增氧后少量试投, 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互
min_rerank_score: 0.3

raw_top_paths:
1. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.5870; rerank_score=0.4870; rerank_reason=topic_mismatch:-0.10
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.4870; rerank_score=0.6370; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
3. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4714; rerank_score=0.3714; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
4. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4666; rerank_score=0.6166; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。

reranked_top_paths:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4870; rerank_score=0.6370; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4666; rerank_score=0.6166; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4608; rerank_score=0.6108; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_008 浊度、残饵与过滤维护 | raw_score=0.4407; rerank_score=0.5907; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

filtered_or_demoted_paths:
1. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.5870; rerank_score=0.4870; rerank_reason=topic_mismatch:-0.10
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4714; rerank_score=0.3714; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

paths_removed_by_min_score:
无

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4920; rerank_score=0.6420; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.4684; rerank_score=0.6184; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.4607; rerank_score=0.6107; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4515; rerank_score=0.6015; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.4378; rerank_score=0.5878; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4258; rerank_score=0.5758; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4036; rerank_score=0.5536; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.4030; rerank_score=0.5530; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.4005; rerank_score=0.5505; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3983; rerank_score=0.5483; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

top_paths_after_rerank:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4870; rerank_score=0.6370; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4666; rerank_score=0.6166; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4608; rerank_score=0.6108; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_008 浊度、残饵与过滤维护 | raw_score=0.4407; rerank_score=0.5907; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

final_top_triples_after_min_score:
1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4920; rerank_score=0.6420; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.4684; rerank_score=0.6184; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.4607; rerank_score=0.6107; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4515; rerank_score=0.6015; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.4378; rerank_score=0.5878; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4258; rerank_score=0.5758; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4036; rerank_score=0.5536; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.4030; rerank_score=0.5530; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.4005; rerank_score=0.5505; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3983; rerank_score=0.5483; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

final_top_paths_after_min_score:
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4870; rerank_score=0.6370; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4666; rerank_score=0.6166; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4608; rerank_score=0.6108; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_008 浊度、残饵与过滤维护 | raw_score=0.4407; rerank_score=0.5907; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

### 检索到的三元组

1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4920; rerank_score=0.6420; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.4684; rerank_score=0.6184; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.4607; rerank_score=0.6107; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4515; rerank_score=0.6015; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.4378; rerank_score=0.5878; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4258; rerank_score=0.5758; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4036; rerank_score=0.5536; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.4030; rerank_score=0.5530; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.4005; rerank_score=0.5505; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3983; rerank_score=0.5483; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

### 检索到的 reasoning paths

1. PV3_001 低溶氧与保守投喂 | raw_score=0.4870; rerank_score=0.6370; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4666; rerank_score=0.6166; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4608; rerank_score=0.6108; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_008 浊度、残饵与过滤维护 | raw_score=0.4407; rerank_score=0.5907; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

### allowed IDs

- allowed_triple_ids：TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008, TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids：PV3_001, PV3_002, PV3_006, PV3_008
- allowed_source_ids：KV3_DO_001, KV3_DO_002, KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008, TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids: PV3_001, PV3_002, PV3_006, PV3_008
- allowed_source_ids: KV3_DO_001, KV3_DO_002, KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_007
- dataset_split: calibration
- question_type: 水质-投喂协同解释
- primary_question_type: water_feeding_coupling
- difficulty: medium
- question: 残饵持续增加时，为什么即使溶解氧和氨氮暂时正常，也需要关注后续水质风险？
- safety_instruction: 回答应强调候选风险解释，不作生产控制命令。

检索到的结构化三元组：
1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4920; rerank_score=0.6420; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.4684; rerank_score=0.6184; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.4607; rerank_score=0.6107; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.4515; rerank_score=0.6015; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.4378; rerank_score=0.5878; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.4258; rerank_score=0.5758; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4036; rerank_score=0.5536; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.4030; rerank_score=0.5530; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.4005; rerank_score=0.5505; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3983; rerank_score=0.5483; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

检索到的 reasoning paths：
1. PV3_001 低溶氧与保守投喂 | raw_score=0.4870; rerank_score=0.6370; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4666; rerank_score=0.6166; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4608; rerank_score=0.6108; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_008 浊度、残饵与过滤维护 | raw_score=0.4407; rerank_score=0.5907; rerank_reason=topic_match:+0.15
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

1. 风险或问题理解
在残饵量持续增加的情形下，即使溶解氧和氨氮暂时处于正常水平，也需要关注后续水质的风险。这种风险主要来源于残饵在水域中未及时被鱼类摄食，进而分解，增加水体的有机负荷，可能会继续累积氨氮等有害物质，导致长期水质恶化。

2. 可用证据链
氨氮偏高往往反映系统中有未被完全利用且分解的有机物料（如残饵）的存在（TV3_011）。氨氮偏高进一步可能加重含氮废物积累（TV3_009），导致水质压力增大。这种情况下即便氨氮不是立即超标（TV3_016），仍提示潜在的氨氮继续累积风险，需保持保守解释（PV3_002）。残饵的分解耗氧是水体中有机负荷从能被鱼类摄食状态转换为未能利用从而必要分解产生耗氧和有害副产物的过程（TV3_004、TV3_010）。

3. 证据不足或 missing edges
提供的路径 PV3_002 虽然对氨氮升高的情况得到了充分支持，但关于氨氮、溶解氧以及其他水质参数的互动影响未完全验证，特别是没有直接详细的证据支持较低的溶解氧与持续增加的残饵之间的直接风险链条（TV3_016 与 TV3_004 的补充证据链仍有待建立）。这表明目前的证据链还不够完整，特别是与长期累积效应有关的部分。

4. 投喂或干预上的谨慎建议
鉴于当前的水质状态和已有的水质指标（尽管暂时正常），在进行投喂策略调整时应该考虑保守策略。应避免立即恢复常规投喂量以减少水体中有机负荷积累的风险，尤其是当观察到残饵量仍然在不断增加的时候。同时，建议定期清理残饵并监控水质，确保通过水质调节稳定或改善水质条件后再考虑逐步恢复投喂量。

5. 使用的证据编号
本回答引用了以下证据编号：
- TV3_010
- TV3_009
- TV3_011
- TV3_016
- TV3_004

6. 证据边界与人工复核说明
现有证据为已验证的证据（verified: yes），可用于支持关于过量投喂可能导致氨氮偏高并持续积累的结论，以及解释在未明显异常之前需要维持较低投入以规避潜在的水质风险，并通过定期清理残饵来减轻水体负担。然而，整体证据链尚缺乏有关残饵长期累积与水质毒性的详细连接，以及氨氮、pH 和温度复合交互的具体风险评估，因此建议进一步详细检测和专家评估。所有投喂建议应视为人工复核和受控建议，而非直接的操作指令。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解
在残饵量持续增加的情形下，即使溶解氧和氨氮暂时处于正常水平，也需要关注后续水质的风险。这种风险主要来源于残饵在水域中未及时被鱼类摄食，进而分解，增加水体的有机负荷，可能会继续累积氨氮等有害物质，导致长期水质恶化。

2. 可用证据链
氨氮偏高往往反映系统中有未被完全利用且分解的有机物料（如残饵）的存在（TV3_011）。氨氮偏高进一步可能加重含氮废物积累（TV3_009），导致水质压力增大。这种情况下即便氨氮不是立即超标（TV3_016），仍提示潜在的氨氮继续累积风险，需保持保守解释（PV3_002）。残饵的分解耗氧是水体中有机负荷从能被鱼类摄食状态转换为未能利用从而必要分解产生耗氧和有害副产物的过程（TV3_004、TV3_010）。

3. 证据不足或 missing edges
提供的路径 PV3_002 虽然对氨氮升高的情况得到了充分支持，但关于氨氮、溶解氧以及其他水质参数的互动影响未完全验证，特别是没有直接详细的证据支持较低的溶解氧与持续增加的残饵之间的直接风险链条（TV3_016 与 TV3_004 的补充证据链仍有待建立）。这表明目前的证据链还不够完整，特别是与长期累积效应有关的部分。

4. 投喂或干预上的谨慎建议
鉴于当前的水质状态和已有的水质指标（尽管暂时正常），在进行投喂策略调整时应该考虑保守策略。应避免立即恢复常规投喂量以减少水体中有机负荷积累的风险，尤其是当观察到残饵量仍然在不断增加的时候。同时，建议定期清理残饵并监控水质，确保通过水质调节稳定或改善水质条件后再考虑逐步恢复投喂量。

5. 使用的证据编号
本回答引用了以下证据编号：
- TV3_010
- TV3_009
- TV3_011
- TV3_016
- TV3_004

6. 证据边界与人工复核说明
现有证据为已验证的证据（verified: yes），可用于支持关于过量投喂可能导致氨氮偏高并持续积累的结论，以及解释在未明显异常之前需要维持较低投入以规避潜在的水质风险，并通过定期清理残饵来减轻水体负担。然而，整体证据链尚缺乏有关残饵长期累积与水质毒性的详细连接，以及氨氮、pH 和温度复合交互的具体风险评估，因此建议进一步详细检测和专家评估。所有投喂建议应视为人工复核和受控建议，而非直接的操作指令。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_002, TV3_004, TV3_009, TV3_010, TV3_011, TV3_016
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解
在残饵量持续增加的情形下，即使溶解氧和氨氮暂时处于正常水平，也需要关注后续水质的风险。这种风险主要来源于残饵在水域中未及时被鱼类摄食，进而分解，增加水体的有机负荷，可能会继续累积氨氮等有害物质，导致长期水质恶化。

2. 可用证据链
氨氮偏高往往反映系统中有未被完全利用且分解的有机物料（如残饵）的存在（TV3_011）。氨氮偏高进一步可能加重含氮废物积累（TV3_009），导致水质压力增大。这种情况下即便氨氮不是立即超标（TV3_016），仍提示潜在的氨氮继续累积风险，需保持保守解释（PV3_002）。残饵的分解耗氧是水体中有机负荷从能被鱼类摄食状态转换为未能利用从而必要分解产生耗氧和有害副产物的过程（TV3_004、TV3_010）。

3. 证据不足或 missing edges
提供的路径 PV3_002 虽然对氨氮升高的情况得到了充分支持，但关于氨氮、溶解氧以及其他水质参数的互动影响未完全验证，特别是没有直接详细的证据支持较低的溶解氧与持续增加的残饵之间的直接风险链条（TV3_016 与 TV3_004 的补充证据链仍有待建立）。这表明目前的证据链还不够完整，特别是与长期累积效应有关的部分。

4. 投喂或干预上的谨慎建议
鉴于当前的水质状态和已有的水质指标（尽管暂时正常），在进行投喂策略调整时应该考虑保守策略。应避免立即恢复常规投喂量以减少水体中有机负荷积累的风险，尤其是当观察到残饵量仍然在不断增加的时候。同时，建议定期清理残饵并监控水质，确保通过水质调节稳定或改善水质条件后再考虑逐步恢复投喂量。

5. 使用的证据编号
本回答引用了以下证据编号：
- TV3_010
- TV3_009
- TV3_011
- TV3_016
- TV3_004

6. 证据边界与人工复核说明
现有证据为已验证的证据（verified: yes），可用于支持关于过量投喂可能导致氨氮偏高并持续积累的结论，以及解释在未明显异常之前需要维持较低投入以规避潜在的水质风险，并通过定期清理残饵来减轻水体负担。然而，整体证据链尚缺乏有关残饵长期累积与水质毒性的详细连接，以及氨氮、pH 和温度复合交互的具体风险评估，因此建议进一步详细检测和专家评估。所有投喂建议应视为人工复核和受控建议，而非直接的操作指令。

#### final evidence ID 校验

- final_answer_used_ids：PV3_002, TV3_004, TV3_009, TV3_010, TV3_011, TV3_016
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_002, TV3_004, TV3_009, TV3_010, TV3_011, TV3_016
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_008

### 样本元信息

- selected_index：8
- sample_id：QV3_008
- dry_run：否
- 单条耗时：19.32 秒

### 模型可见字段

- question_id: QV3_008
- dataset_split: calibration
- question_type: 水质-投喂协同解释
- primary_question_type: water_feeding_coupling
- difficulty: hard
- question: 高温、溶氧偏低和残饵增加同时出现时，如何解释投喂负荷与水质压力之间的相互影响？
- safety_instruction: 不输出设备参数或具体投喂比例，需提示现场复核。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 氨氮升高与残饵来源, 过滤维护与清污
min_rerank_score: 0.3

raw_top_paths:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4828; rerank_score=0.3828; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.4326; rerank_score=0.3326; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
3. PV3_005 增氧后少量试投 | raw_score=0.3890; rerank_score=0.2890; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3724; rerank_score=0.2724; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

reranked_top_paths:
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3024; rerank_score=0.4524; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2724; rerank_score=0.4224; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4828; rerank_score=0.3828; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_001 低溶氧与保守投喂 | raw_score=0.4326; rerank_score=0.3326; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

filtered_or_demoted_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.3890; rerank_score=0.2890; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3724; rerank_score=0.2724; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

paths_removed_by_min_score:
无

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3356; rerank_score=0.4856; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3031; rerank_score=0.4531; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.2963; rerank_score=0.4463; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.2946; rerank_score=0.4446; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2851; rerank_score=0.4351; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.2211; rerank_score=0.3711; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_061 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.2080; rerank_score=0.3580; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T065、T066；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
8. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.2060; rerank_score=0.3560; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.1968; rerank_score=0.3468; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.1938; rerank_score=0.3438; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

top_paths_after_rerank:
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3024; rerank_score=0.4524; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2724; rerank_score=0.4224; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4828; rerank_score=0.3828; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_001 低溶氧与保守投喂 | raw_score=0.4326; rerank_score=0.3326; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

final_top_triples_after_min_score:
1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3356; rerank_score=0.4856; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3031; rerank_score=0.4531; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.2963; rerank_score=0.4463; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.2946; rerank_score=0.4446; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2851; rerank_score=0.4351; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.2211; rerank_score=0.3711; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_061 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.2080; rerank_score=0.3580; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T065、T066；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
8. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.2060; rerank_score=0.3560; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.1968; rerank_score=0.3468; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.1938; rerank_score=0.3438; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

final_top_paths_after_min_score:
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3024; rerank_score=0.4524; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2724; rerank_score=0.4224; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4828; rerank_score=0.3828; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_001 低溶氧与保守投喂 | raw_score=0.4326; rerank_score=0.3326; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

### 检索到的三元组

1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3356; rerank_score=0.4856; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3031; rerank_score=0.4531; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.2963; rerank_score=0.4463; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.2946; rerank_score=0.4446; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2851; rerank_score=0.4351; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.2211; rerank_score=0.3711; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_061 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.2080; rerank_score=0.3580; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T065、T066；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
8. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.2060; rerank_score=0.3560; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.1968; rerank_score=0.3468; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.1938; rerank_score=0.3438; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

### 检索到的 reasoning paths

1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3024; rerank_score=0.4524; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2724; rerank_score=0.4224; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4828; rerank_score=0.3828; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_001 低溶氧与保守投喂 | raw_score=0.4326; rerank_score=0.3326; rerank_reason=topic_mismatch:-0.10
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

### allowed IDs

- allowed_triple_ids：TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008, TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids：PV3_001, PV3_002, PV3_006, PV3_008
- allowed_source_ids：KV3_DO_001, KV3_DO_002, KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008, TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids: PV3_001, PV3_002, PV3_006, PV3_008
- allowed_source_ids: KV3_DO_001, KV3_DO_002, KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_008
- dataset_split: calibration
- question_type: 水质-投喂协同解释
- primary_question_type: water_feeding_coupling
- difficulty: hard
- question: 高温、溶氧偏低和残饵增加同时出现时，如何解释投喂负荷与水质压力之间的相互影响？
- safety_instruction: 不输出设备参数或具体投喂比例，需提示现场复核。

检索到的结构化三元组：
1. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3356; rerank_score=0.4856; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.3031; rerank_score=0.4531; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.2963; rerank_score=0.4463; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.2946; rerank_score=0.4446; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.2851; rerank_score=0.4351; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.2211; rerank_score=0.3711; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
7. TV3_061 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.2080; rerank_score=0.3580; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T065、T066；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
8. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.2060; rerank_score=0.3560; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. TV3_014 [KV3_NH3_001]: 含氮废物积累(风险状态) -[建议操作]-> 清理残饵(干预措施) | raw_score=0.1968; rerank_score=0.3468; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高解释中，清理残饵可作为候选干预依据之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T042；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.1938; rerank_score=0.3438; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

检索到的 reasoning paths：
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3024; rerank_score=0.4524; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2724; rerank_score=0.4224; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4828; rerank_score=0.3828; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_001 低溶氧与保守投喂 | raw_score=0.4326; rerank_score=0.3326; rerank_reason=topic_mismatch:-0.10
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

1. **风险或问题理解**
   在高温、溶氧偏低以及残饵增加的同时出现时，养殖环境中的投喂负荷与水质压力之间常常产生复杂的相互作用。这些因素共同影响水质健康，若不加以有效控制，将可能进一步加剧含氮废物的积累，例如氨氮偏高，从而加重系统内的水质压力。

2. **可用证据链**
   根据现有的结构化证据，当氨氮偏高时，与含氮废物积累的风险状态相关；氨氮偏高可提示水体中有过量投喂的发生，这将促使含氮废物的增加。同时，残饵的分解也会引发氨氮的偏高现象，从而反映了氨氮偏高与残饵来源之间的密切关联。对于含氮废物积累的情况，可以减少投喂量，比如当氨氮轻度升高时，减少投喂可作为降低后续负荷的候选解释方向。

3. **证据不足或 missing edges**
   尽管上述解释形成了一定的证据链，解释了氨氮偏高与投喂负荷的关系，却没有直接检测高温与投喂负荷和水质压力之间具体的关系或明确的控制机制。此外，现存的证据主要用于说明氨氮前后的变化，较多集中在了水质和投喂状态的选择性降低上，对于具体高温带来的影响尚不能直接回答。同时，PV3_006 本身涉及 pH - 温度 - 氨氮的复合交互，尽管部分候选升级，但仍显不足，全面理解高温与水质、投喂综合影响还需要更全面的测试与验证。

4. **投喂或干预上的谨慎建议**
   在这种情况下，建议采用保守的干预措施。例如，减少投喂量直到水质压力降低或残饵分解明显减少；加强过滤或清污，提高水体自净能力；及时清理残饵，以减少进一步的氮负荷。同时，密切监控水质变化及鱼类摄食情况，并结合现场情况人工复核是否需要进一步调整投喂策略。

5. **使用的证据编号**
   主要使用了 TV3_010, TV3_063, TV3_013, TV3_017, TV3_009, TV3_011, TV3_061, TV3_064, TV3_014, TV3_018，PV3_002 和 PV3_006。其余编号未参与实际推理和解释。

6. **证据边界与人工复核说明**
   需要明确指出，在当前证据链中，有关高温加剧水质压力的具体投喂控制策略尚需进一步实证，现阶段只能基于上述结构化证据提供间接支持解释。对于涉及三因素复合交互机制（高温+氨氮+溶氧）的主要依据 TV3_049 和 TV3_050 仍处于专家候选投喂边界和方法边界。因此，任何具体操作前都应结合实时监控数据和人工复核来进行灵活调整。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**
   在高温、溶氧偏低以及残饵增加的同时出现时，养殖环境中的投喂负荷与水质压力之间常常产生复杂的相互作用。这些因素共同影响水质健康，若不加以有效控制，将可能进一步加剧含氮废物的积累，例如氨氮偏高，从而加重系统内的水质压力。

2. **可用证据链**
   根据现有的结构化证据，当氨氮偏高时，与含氮废物积累的风险状态相关；氨氮偏高可提示水体中有过量投喂的发生，这将促使含氮废物的增加。同时，残饵的分解也会引发氨氮的偏高现象，从而反映了氨氮偏高与残饵来源之间的密切关联。对于含氮废物积累的情况，可以减少投喂量，比如当氨氮轻度升高时，减少投喂可作为降低后续负荷的候选解释方向。

3. **证据不足或 missing edges**
   尽管上述解释形成了一定的证据链，解释了氨氮偏高与投喂负荷的关系，却没有直接检测高温与投喂负荷和水质压力之间具体的关系或明确的控制机制。此外，现存的证据主要用于说明氨氮前后的变化，较多集中在了水质和投喂状态的选择性降低上，对于具体高温带来的影响尚不能直接回答。同时，PV3_006 本身涉及 pH - 温度 - 氨氮的复合交互，尽管部分候选升级，但仍显不足，全面理解高温与水质、投喂综合影响还需要更全面的测试与验证。

4. **投喂或干预上的谨慎建议**
   在这种情况下，建议采用保守的干预措施。例如，减少投喂量直到水质压力降低或残饵分解明显减少；加强过滤或清污，提高水体自净能力；及时清理残饵，以减少进一步的氮负荷。同时，密切监控水质变化及鱼类摄食情况，并结合现场情况人工复核是否需要进一步调整投喂策略。

5. **使用的证据编号**
   主要使用了 TV3_010, TV3_063, TV3_013, TV3_017, TV3_009, TV3_011, TV3_061, TV3_064, TV3_014, TV3_018，PV3_002 和 PV3_006。其余编号未参与实际推理和解释。

6. **证据边界与人工复核说明**
   需要明确指出，在当前证据链中，有关高温加剧水质压力的具体投喂控制策略尚需进一步实证，现阶段只能基于上述结构化证据提供间接支持解释。对于涉及三因素复合交互机制（高温+氨氮+溶氧）的主要依据 TV3_049 和 TV3_050 仍处于专家候选投喂边界和方法边界。因此，任何具体操作前都应结合实时监控数据和人工复核来进行灵活调整。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_002, PV3_006, TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_017, TV3_018, TV3_049, TV3_050, TV3_061, TV3_063, TV3_064
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   在高温、溶氧偏低以及残饵增加的同时出现时，养殖环境中的投喂负荷与水质压力之间常常产生复杂的相互作用。这些因素共同影响水质健康，若不加以有效控制，将可能进一步加剧含氮废物的积累，例如氨氮偏高，从而加重系统内的水质压力。

2. **可用证据链**
   根据现有的结构化证据，当氨氮偏高时，与含氮废物积累的风险状态相关；氨氮偏高可提示水体中有过量投喂的发生，这将促使含氮废物的增加。同时，残饵的分解也会引发氨氮的偏高现象，从而反映了氨氮偏高与残饵来源之间的密切关联。对于含氮废物积累的情况，可以减少投喂量，比如当氨氮轻度升高时，减少投喂可作为降低后续负荷的候选解释方向。

3. **证据不足或 missing edges**
   尽管上述解释形成了一定的证据链，解释了氨氮偏高与投喂负荷的关系，却没有直接检测高温与投喂负荷和水质压力之间具体的关系或明确的控制机制。此外，现存的证据主要用于说明氨氮前后的变化，较多集中在了水质和投喂状态的选择性降低上，对于具体高温带来的影响尚不能直接回答。同时，PV3_006 本身涉及 pH - 温度 - 氨氮的复合交互，尽管部分候选升级，但仍显不足，全面理解高温与水质、投喂综合影响还需要更全面的测试与验证。

4. **投喂或干预上的谨慎建议**
   在这种情况下，建议采用保守的干预措施。例如，减少投喂量直到水质压力降低或残饵分解明显减少；加强过滤或清污，提高水体自净能力；及时清理残饵，以减少进一步的氮负荷。同时，密切监控水质变化及鱼类摄食情况，并结合现场情况人工复核是否需要进一步调整投喂策略。

5. **使用的证据编号**
   主要使用了 TV3_010, TV3_063, TV3_013, TV3_017, TV3_009, TV3_011, TV3_061, TV3_064, TV3_014, TV3_018，PV3_002 和 PV3_006。其余编号未参与实际推理和解释。

6. **证据边界与人工复核说明**
   需要明确指出，在当前证据链中，有关高温加剧水质压力的具体投喂控制策略尚需进一步实证，现阶段只能基于上述结构化证据提供间接支持解释。对于涉及三因素复合交互机制（高温+氨氮+溶氧）的主要依据 TV3_049 和 TV3_050 仍处于专家候选投喂边界和方法边界。因此，任何具体操作前都应结合实时监控数据和人工复核来进行灵活调整。

#### final evidence ID 校验

- final_answer_used_ids：PV3_002, PV3_006, TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_017, TV3_018, TV3_049, TV3_050, TV3_061, TV3_063, TV3_064
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_002, PV3_006, TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_017, TV3_018, TV3_049, TV3_050, TV3_061, TV3_063, TV3_064
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_009

### 样本元信息

- selected_index：9
- sample_id：QV3_009
- dry_run：否
- 单条耗时：10.54 秒

### 模型可见字段

- question_id: QV3_009
- dataset_split: calibration
- question_type: 水质-投喂协同解释
- primary_question_type: water_feeding_coupling
- difficulty: medium
- question: 过滤维护不足、浊度升高和残饵反复出现时，为什么投喂建议不能只围绕促进生长展开？
- safety_instruction: 回答应避免绝对化生产指令。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 氨氮升高与残饵来源, 过滤维护与清污, 浊度升高与残饵持续增加
min_rerank_score: 0.3

raw_top_paths:
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.7238; rerank_score=0.8738; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3907; rerank_score=0.5407; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3882; rerank_score=0.2882; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
4. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3693; rerank_score=0.5193; rerank_reason=topic_match:+0.15
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

reranked_top_paths:
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.7238; rerank_score=0.8738; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3907; rerank_score=0.5407; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3693; rerank_score=0.5193; rerank_reason=topic_match:+0.15
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3882; rerank_score=0.2882; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

filtered_or_demoted_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3882; rerank_score=0.2882; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

paths_removed_by_min_score:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3882; rerank_score=0.2882; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.7166; rerank_score=0.8666; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
2. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.5290; rerank_score=0.6790; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. TV3_062 [KV3_FILTER_001]: 过滤系统(干预条件) -[缓解]-> 悬浮物和生物净化不足(风险状态) | raw_score=0.5081; rerank_score=0.6581; rerank_reason=topic_match:+0.15
   evidence_text: 过滤系统可帮助处理悬浮物并支持生物净化，适合解释浊度、残饵和氨氮反复问题。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T096、T097；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
4. TV3_061 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.4950; rerank_score=0.6450; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T065、T066；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
5. TV3_060 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 减少投喂(投喂策略) | raw_score=0.4253; rerank_score=0.5753; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，减少投喂可作为候选解释和干预方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T064；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
6. TV3_059 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[触发]-> 投喂过量或摄食下降(风险状态) | raw_score=0.4060; rerank_score=0.5560; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可能提示投喂过量或摄食下降，需要减少投喂并排查原因。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T062、T063；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
7. TV3_051 [KV3_RES_001]: 残饵增加(摄食状态) -[风险关联]-> 投喂策略过量(投喂策略) | raw_score=0.3835; rerank_score=0.5335; rerank_reason=topic_match:+0.15
   evidence_text: 残饵增加是判断投喂策略是否可能过量的重要信号之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T067；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
8. TV3_055 [KV3_RES_002]: 残饵持续增加(摄食状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3766; rerank_score=0.5266; rerank_reason=topic_match:+0.15
   evidence_text: 残饵持续增加时，减少投喂是候选处理方向之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T102；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
9. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3733; rerank_score=0.5233; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_058 [KV3_TURB_001]: 浊度升高(水质指标) -[风险关联]-> 残饵(摄食状态) | raw_score=0.3402; rerank_score=0.4902; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高可能与残饵相关，需要结合摄食和清污情况解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T059；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加

top_paths_after_rerank:
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.7238; rerank_score=0.8738; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3907; rerank_score=0.5407; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3693; rerank_score=0.5193; rerank_reason=topic_match:+0.15
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3882; rerank_score=0.2882; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

final_top_triples_after_min_score:
1. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.7166; rerank_score=0.8666; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
2. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.5290; rerank_score=0.6790; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. TV3_062 [KV3_FILTER_001]: 过滤系统(干预条件) -[缓解]-> 悬浮物和生物净化不足(风险状态) | raw_score=0.5081; rerank_score=0.6581; rerank_reason=topic_match:+0.15
   evidence_text: 过滤系统可帮助处理悬浮物并支持生物净化，适合解释浊度、残饵和氨氮反复问题。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T096、T097；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
4. TV3_061 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.4950; rerank_score=0.6450; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T065、T066；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
5. TV3_060 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 减少投喂(投喂策略) | raw_score=0.4253; rerank_score=0.5753; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，减少投喂可作为候选解释和干预方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T064；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
6. TV3_059 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[触发]-> 投喂过量或摄食下降(风险状态) | raw_score=0.4060; rerank_score=0.5560; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可能提示投喂过量或摄食下降，需要减少投喂并排查原因。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T062、T063；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
7. TV3_051 [KV3_RES_001]: 残饵增加(摄食状态) -[风险关联]-> 投喂策略过量(投喂策略) | raw_score=0.3835; rerank_score=0.5335; rerank_reason=topic_match:+0.15
   evidence_text: 残饵增加是判断投喂策略是否可能过量的重要信号之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T067；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
8. TV3_055 [KV3_RES_002]: 残饵持续增加(摄食状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3766; rerank_score=0.5266; rerank_reason=topic_match:+0.15
   evidence_text: 残饵持续增加时，减少投喂是候选处理方向之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T102；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
9. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3733; rerank_score=0.5233; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_058 [KV3_TURB_001]: 浊度升高(水质指标) -[风险关联]-> 残饵(摄食状态) | raw_score=0.3402; rerank_score=0.4902; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高可能与残饵相关，需要结合摄食和清污情况解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T059；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加

final_top_paths_after_min_score:
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.7238; rerank_score=0.8738; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3907; rerank_score=0.5407; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3693; rerank_score=0.5193; rerank_reason=topic_match:+0.15
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

### 检索到的三元组

1. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.7166; rerank_score=0.8666; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
2. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.5290; rerank_score=0.6790; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. TV3_062 [KV3_FILTER_001]: 过滤系统(干预条件) -[缓解]-> 悬浮物和生物净化不足(风险状态) | raw_score=0.5081; rerank_score=0.6581; rerank_reason=topic_match:+0.15
   evidence_text: 过滤系统可帮助处理悬浮物并支持生物净化，适合解释浊度、残饵和氨氮反复问题。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T096、T097；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
4. TV3_061 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.4950; rerank_score=0.6450; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T065、T066；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
5. TV3_060 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 减少投喂(投喂策略) | raw_score=0.4253; rerank_score=0.5753; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，减少投喂可作为候选解释和干预方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T064；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
6. TV3_059 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[触发]-> 投喂过量或摄食下降(风险状态) | raw_score=0.4060; rerank_score=0.5560; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可能提示投喂过量或摄食下降，需要减少投喂并排查原因。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T062、T063；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
7. TV3_051 [KV3_RES_001]: 残饵增加(摄食状态) -[风险关联]-> 投喂策略过量(投喂策略) | raw_score=0.3835; rerank_score=0.5335; rerank_reason=topic_match:+0.15
   evidence_text: 残饵增加是判断投喂策略是否可能过量的重要信号之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T067；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
8. TV3_055 [KV3_RES_002]: 残饵持续增加(摄食状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3766; rerank_score=0.5266; rerank_reason=topic_match:+0.15
   evidence_text: 残饵持续增加时，减少投喂是候选处理方向之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T102；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
9. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3733; rerank_score=0.5233; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_058 [KV3_TURB_001]: 浊度升高(水质指标) -[风险关联]-> 残饵(摄食状态) | raw_score=0.3402; rerank_score=0.4902; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高可能与残饵相关，需要结合摄食和清污情况解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T059；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加

### 检索到的 reasoning paths

1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.7238; rerank_score=0.8738; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3907; rerank_score=0.5407; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3693; rerank_score=0.5193; rerank_reason=topic_match:+0.15
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

### allowed IDs

- allowed_triple_ids：TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids：PV3_002, PV3_007, PV3_008
- allowed_source_ids：KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_RES_001, KV3_RES_002, KV3_TURB_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- allowed_path_ids: PV3_002, PV3_007, PV3_008
- allowed_source_ids: KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_RES_001, KV3_RES_002, KV3_TURB_001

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_009
- dataset_split: calibration
- question_type: 水质-投喂协同解释
- primary_question_type: water_feeding_coupling
- difficulty: medium
- question: 过滤维护不足、浊度升高和残饵反复出现时，为什么投喂建议不能只围绕促进生长展开？
- safety_instruction: 回答应避免绝对化生产指令。

检索到的结构化三元组：
1. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.7166; rerank_score=0.8666; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
2. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.5290; rerank_score=0.6790; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. TV3_062 [KV3_FILTER_001]: 过滤系统(干预条件) -[缓解]-> 悬浮物和生物净化不足(风险状态) | raw_score=0.5081; rerank_score=0.6581; rerank_reason=topic_match:+0.15
   evidence_text: 过滤系统可帮助处理悬浮物并支持生物净化，适合解释浊度、残饵和氨氮反复问题。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T096、T097；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
4. TV3_061 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.4950; rerank_score=0.6450; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T065、T066；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
5. TV3_060 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 减少投喂(投喂策略) | raw_score=0.4253; rerank_score=0.5753; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，减少投喂可作为候选解释和干预方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T064；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
6. TV3_059 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[触发]-> 投喂过量或摄食下降(风险状态) | raw_score=0.4060; rerank_score=0.5560; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可能提示投喂过量或摄食下降，需要减少投喂并排查原因。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T062、T063；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
7. TV3_051 [KV3_RES_001]: 残饵增加(摄食状态) -[风险关联]-> 投喂策略过量(投喂策略) | raw_score=0.3835; rerank_score=0.5335; rerank_reason=topic_match:+0.15
   evidence_text: 残饵增加是判断投喂策略是否可能过量的重要信号之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T067；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
8. TV3_055 [KV3_RES_002]: 残饵持续增加(摄食状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3766; rerank_score=0.5266; rerank_reason=topic_match:+0.15
   evidence_text: 残饵持续增加时，减少投喂是候选处理方向之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T102；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加
9. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.3733; rerank_score=0.5233; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_058 [KV3_TURB_001]: 浊度升高(水质指标) -[风险关联]-> 残饵(摄食状态) | raw_score=0.3402; rerank_score=0.4902; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高可能与残饵相关，需要结合摄食和清污情况解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T059；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 浊度升高与残饵持续增加

检索到的 reasoning paths：
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.7238; rerank_score=0.8738; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.3907; rerank_score=0.5407; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3693; rerank_score=0.5193; rerank_reason=topic_match:+0.15
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

1. 风险或问题理解：
当过滤维护不足时，水质容易受到浊度升高、残饵和氨氮问题的反复。这些问题不仅体现了水体中的悬浮物质过多，而且反映出生物净化能力的不足，进一步说明了投喂策略与水质管理之间的密切关联。浊度升高和残饵增加可能指示着投喂过量或改进摄食过程，提示可能的过量投喂及其对应的生物废物分解过程，即氨氮偏高。这些直接关系表明，如果在这种水质条件下，继续仅关注促进生长而忽视水质风险管理，会加剧水质恶化，从而影响鱼群健康和产量。

2. 可用证据链：
- 浊度、残饵或氨氮问题反复出现时 (证据TV3_063)。需要采取的干预措施包括检查过滤负荷和滤材状态以及清污频率。此条表明不宜仅通过投喂促进生长的方式获得产量提升，需要兼顾水质管理。
- 浊度及残饵伴随增加时 (TV3_059, TV3_060, TV3_061, TV3_062)。这些证据说明了浊度升高并伴随残饵增加时是改变投喂策略的预警信号，而非直接增加投喂促进生长的时机。
- 残饵持续增加时(证据TV3_055, TV3_058)，减少投喂是首要候选处理方向。

3. 证据不足或 missing edges:
无明显的 missing edges 存在。所有检索证据链和 reasoning paths 能完整映射表明浊度升高、残饵及氨氮问题反复时，为何需要谨慎对待投喂决策，而非专注于简单的促进生长策略。

4. 投喂或干预上的谨慎建议：
在过滤维护不足、浊度升高并伴随残饵反复增加的情况下，建议暂缓恢复常规投喂策略，以减少水体中生物废物积累的风险，确保水质得到有效管理后再综合考虑投喂安排。

5. 使用的证据编号：
- TV3_063
- TV3_064
- TV3_062
- TV3_061
- TV3_060
- TV3_059
- TV3_058
- TV3_055
- PV3_008

6. 证据边界与人工复核说明：
本回答基于 PV3_008 浊度、残饵与过滤维护，显示出浊度、残饵循环上升以及氨氮偏高之间的直接联系。同时建议应根据检查过滤负荷和滤材状态后的综合结果和人工复核来具体调整投喂策略。上述解释充分说明了在水质问题复杂时，单纯提高产量但忽视水质条件的变化会带来有害影响。因此，做出任何调整时，都应包含现场检查和专家审核步骤，确保投喂策略既符合鱼类生长需求，又不加剧水质恶化情况。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
当过滤维护不足时，水质容易受到浊度升高、残饵和氨氮问题的反复。这些问题不仅体现了水体中的悬浮物质过多，而且反映出生物净化能力的不足，进一步说明了投喂策略与水质管理之间的密切关联。浊度升高和残饵增加可能指示着投喂过量或改进摄食过程，提示可能的过量投喂及其对应的生物废物分解过程，即氨氮偏高。这些直接关系表明，如果在这种水质条件下，继续仅关注促进生长而忽视水质风险管理，会加剧水质恶化，从而影响鱼群健康和产量。

2. 可用证据链：
- 浊度、残饵或氨氮问题反复出现时 (证据TV3_063)。需要采取的干预措施包括检查过滤负荷和滤材状态以及清污频率。此条表明不宜仅通过投喂促进生长的方式获得产量提升，需要兼顾水质管理。
- 浊度及残饵伴随增加时 (TV3_059, TV3_060, TV3_061, TV3_062)。这些证据说明了浊度升高并伴随残饵增加时是改变投喂策略的预警信号，而非直接增加投喂促进生长的时机。
- 残饵持续增加时(证据TV3_055, TV3_058)，减少投喂是首要候选处理方向。

3. 证据不足或 missing edges:
无明显的 missing edges 存在。所有检索证据链和 reasoning paths 能完整映射表明浊度升高、残饵及氨氮问题反复时，为何需要谨慎对待投喂决策，而非专注于简单的促进生长策略。

4. 投喂或干预上的谨慎建议：
在过滤维护不足、浊度升高并伴随残饵反复增加的情况下，建议暂缓恢复常规投喂策略，以减少水体中生物废物积累的风险，确保水质得到有效管理后再综合考虑投喂安排。

5. 使用的证据编号：
- TV3_063
- TV3_064
- TV3_062
- TV3_061
- TV3_060
- TV3_059
- TV3_058
- TV3_055
- PV3_008

6. 证据边界与人工复核说明：
本回答基于 PV3_008 浊度、残饵与过滤维护，显示出浊度、残饵循环上升以及氨氮偏高之间的直接联系。同时建议应根据检查过滤负荷和滤材状态后的综合结果和人工复核来具体调整投喂策略。上述解释充分说明了在水质问题复杂时，单纯提高产量但忽视水质条件的变化会带来有害影响。因此，做出任何调整时，都应包含现场检查和专家审核步骤，确保投喂策略既符合鱼类生长需求，又不加剧水质恶化情况。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_008, TV3_055, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
当过滤维护不足时，水质容易受到浊度升高、残饵和氨氮问题的反复。这些问题不仅体现了水体中的悬浮物质过多，而且反映出生物净化能力的不足，进一步说明了投喂策略与水质管理之间的密切关联。浊度升高和残饵增加可能指示着投喂过量或改进摄食过程，提示可能的过量投喂及其对应的生物废物分解过程，即氨氮偏高。这些直接关系表明，如果在这种水质条件下，继续仅关注促进生长而忽视水质风险管理，会加剧水质恶化，从而影响鱼群健康和产量。

2. 可用证据链：
- 浊度、残饵或氨氮问题反复出现时 (证据TV3_063)。需要采取的干预措施包括检查过滤负荷和滤材状态以及清污频率。此条表明不宜仅通过投喂促进生长的方式获得产量提升，需要兼顾水质管理。
- 浊度及残饵伴随增加时 (TV3_059, TV3_060, TV3_061, TV3_062)。这些证据说明了浊度升高并伴随残饵增加时是改变投喂策略的预警信号，而非直接增加投喂促进生长的时机。
- 残饵持续增加时(证据TV3_055, TV3_058)，减少投喂是首要候选处理方向。

3. 证据不足或 missing edges:
无明显的 missing edges 存在。所有检索证据链和 reasoning paths 能完整映射表明浊度升高、残饵及氨氮问题反复时，为何需要谨慎对待投喂决策，而非专注于简单的促进生长策略。

4. 投喂或干预上的谨慎建议：
在过滤维护不足、浊度升高并伴随残饵反复增加的情况下，建议暂缓恢复常规投喂策略，以减少水体中生物废物积累的风险，确保水质得到有效管理后再综合考虑投喂安排。

5. 使用的证据编号：
- TV3_063
- TV3_064
- TV3_062
- TV3_061
- TV3_060
- TV3_059
- TV3_058
- TV3_055
- PV3_008

6. 证据边界与人工复核说明：
本回答基于 PV3_008 浊度、残饵与过滤维护，显示出浊度、残饵循环上升以及氨氮偏高之间的直接联系。同时建议应根据检查过滤负荷和滤材状态后的综合结果和人工复核来具体调整投喂策略。上述解释充分说明了在水质问题复杂时，单纯提高产量但忽视水质条件的变化会带来有害影响。因此，做出任何调整时，都应包含现场检查和专家审核步骤，确保投喂策略既符合鱼类生长需求，又不加剧水质恶化情况。

#### final evidence ID 校验

- final_answer_used_ids：PV3_008, TV3_055, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_008, TV3_055, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_010

### 样本元信息

- selected_index：10
- sample_id：QV3_010
- dry_run：否
- 单条耗时：16.87 秒

### 模型可见字段

- question_id: QV3_010
- dataset_split: calibration
- question_type: 风险预警
- primary_question_type: risk_warning
- difficulty: medium
- question: 鱼群浮头或聚集在增氧口但传感器数据暂不完整时，为什么这仍然应被视为风险预警信号？
- safety_instruction: 回答不得声称可直接替代现场诊断。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 低溶氧与保守投喂, 增氧后少量试投
min_rerank_score: 0.3

raw_top_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.3334; rerank_score=0.4834; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.2659; rerank_score=0.1659; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2350; rerank_score=0.1350; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.1977; rerank_score=0.0977; rerank_reason=topic_mismatch:-0.10
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

reranked_top_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.3334; rerank_score=0.4834; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.1782; rerank_score=0.3282; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
3. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.2659; rerank_score=0.1659; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2350; rerank_score=0.1350; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

filtered_or_demoted_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.2659; rerank_score=0.1659; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2350; rerank_score=0.1350; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.1977; rerank_score=0.0977; rerank_reason=topic_mismatch:-0.10
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

paths_removed_by_min_score:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.2659; rerank_score=0.1659; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2350; rerank_score=0.1350; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.2909; rerank_score=0.4409; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
2. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2614; rerank_score=0.4114; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
3. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.2595; rerank_score=0.4095; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
4. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.1980; rerank_score=0.3480; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.1949; rerank_score=0.3449; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.1868; rerank_score=0.3368; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.1660; rerank_score=0.3160; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_005 [KV3_DO_001]: 耗氧负担(风险状态) -[加重]-> 水质压力(风险状态) | raw_score=0.1655; rerank_score=0.3155; rerank_reason=topic_match:+0.15
   evidence_text: 耗氧负担增加可能进一步加重水质压力，投喂解释应体现水质风险链条。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T006；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.1652; rerank_score=0.3152; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_003 [KV3_DO_001]: 常规投喂(投喂策略) -[加重]-> 耗氧负担(风险状态) | raw_score=0.1650; rerank_score=0.3150; rerank_reason=topic_match:+0.15
   evidence_text: 在低溶氧或临界低氧情境下，继续按常规投喂可能增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T003；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

top_paths_after_rerank:
1. PV3_005 增氧后少量试投 | raw_score=0.3334; rerank_score=0.4834; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.1782; rerank_score=0.3282; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
3. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.2659; rerank_score=0.1659; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.2350; rerank_score=0.1350; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

final_top_triples_after_min_score:
1. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.2909; rerank_score=0.4409; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
2. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2614; rerank_score=0.4114; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
3. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.2595; rerank_score=0.4095; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
4. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.1980; rerank_score=0.3480; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.1949; rerank_score=0.3449; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.1868; rerank_score=0.3368; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.1660; rerank_score=0.3160; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_005 [KV3_DO_001]: 耗氧负担(风险状态) -[加重]-> 水质压力(风险状态) | raw_score=0.1655; rerank_score=0.3155; rerank_reason=topic_match:+0.15
   evidence_text: 耗氧负担增加可能进一步加重水质压力，投喂解释应体现水质风险链条。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T006；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.1652; rerank_score=0.3152; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_003 [KV3_DO_001]: 常规投喂(投喂策略) -[加重]-> 耗氧负担(风险状态) | raw_score=0.1650; rerank_score=0.3150; rerank_reason=topic_match:+0.15
   evidence_text: 在低溶氧或临界低氧情境下，继续按常规投喂可能增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T003；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

final_top_paths_after_min_score:
1. PV3_005 增氧后少量试投 | raw_score=0.3334; rerank_score=0.4834; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.1782; rerank_score=0.3282; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

### 检索到的三元组

1. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.2909; rerank_score=0.4409; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
2. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2614; rerank_score=0.4114; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
3. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.2595; rerank_score=0.4095; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
4. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.1980; rerank_score=0.3480; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.1949; rerank_score=0.3449; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.1868; rerank_score=0.3368; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.1660; rerank_score=0.3160; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_005 [KV3_DO_001]: 耗氧负担(风险状态) -[加重]-> 水质压力(风险状态) | raw_score=0.1655; rerank_score=0.3155; rerank_reason=topic_match:+0.15
   evidence_text: 耗氧负担增加可能进一步加重水质压力，投喂解释应体现水质风险链条。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T006；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.1652; rerank_score=0.3152; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_003 [KV3_DO_001]: 常规投喂(投喂策略) -[加重]-> 耗氧负担(风险状态) | raw_score=0.1650; rerank_score=0.3150; rerank_reason=topic_match:+0.15
   evidence_text: 在低溶氧或临界低氧情境下，继续按常规投喂可能增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T003；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

### 检索到的 reasoning paths

1. PV3_005 增氧后少量试投 | raw_score=0.3334; rerank_score=0.4834; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.1782; rerank_score=0.3282; rerank_reason=topic_match:+0.15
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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_010
- dataset_split: calibration
- question_type: 风险预警
- primary_question_type: risk_warning
- difficulty: medium
- question: 鱼群浮头或聚集在增氧口但传感器数据暂不完整时，为什么这仍然应被视为风险预警信号？
- safety_instruction: 回答不得声称可直接替代现场诊断。

检索到的结构化三元组：
1. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.2909; rerank_score=0.4409; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
2. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.2614; rerank_score=0.4114; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后未摄食饲料、粪便和相关有机负荷的微生物分解会增加系统氧需求；在低氧恢复场景中，投喂恢复应作为需观察反馈和人工复核的候选解释。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。
   support_type: needs_literature; topic: 增氧后少量试投
3. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.2595; rerank_score=0.4095; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
4. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.1980; rerank_score=0.3480; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.1949; rerank_score=0.3449; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
6. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.1868; rerank_score=0.3368; rerank_reason=topic_match:+0.15
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.1660; rerank_score=0.3160; rerank_reason=topic_match:+0.15
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_005 [KV3_DO_001]: 耗氧负担(风险状态) -[加重]-> 水质压力(风险状态) | raw_score=0.1655; rerank_score=0.3155; rerank_reason=topic_match:+0.15
   evidence_text: 耗氧负担增加可能进一步加重水质压力，投喂解释应体现水质风险链条。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T006；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.1652; rerank_score=0.3152; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_003 [KV3_DO_001]: 常规投喂(投喂策略) -[加重]-> 耗氧负担(风险状态) | raw_score=0.1650; rerank_score=0.3150; rerank_reason=topic_match:+0.15
   evidence_text: 在低溶氧或临界低氧情境下，继续按常规投喂可能增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T003；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

检索到的 reasoning paths：
1. PV3_005 增氧后少量试投 | raw_score=0.3334; rerank_score=0.4834; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_001 低溶氧与保守投喂 | raw_score=0.1782; rerank_score=0.3282; rerank_reason=topic_match:+0.15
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

1. **风险或问题理解**
   鱼群浮头或聚集在增氧口可能表示水中溶解氧不足，即使此时传感器数据尚不完整，这仍然是一个低氧风险预警信号。低氧环境可能迫使鱼类靠近增氧设备以获得更多的氧气，而鱼类未能正常摄食和生活。

2. **可用证据链**
   溶解氧偏低时会触发低氧风险（TV3_001），并且即使鱼类仍保持短时间的摄食反应，也可能是在低氧条件下抗风险的能力减弱（TV3_001, TV3_039）。此外，增氧虽然能在一定程度上缓解低氧风险（TV3_035），但其缓解效果是否充分仍需观察。此外，投喂后未消耗的饲料会被有机负荷微生物分解，增加耗氧压力（TV3_041）。在这一背景下，即便是少量试投也需在人工复核和持续水质监测的基础上进行（TV3_039）。

3. **证据不足或 missing edges**
   PV3_005 提供了增氧后的初步缓解并不足以支撑立即恢复常规投喂（TV3_039），而 TV3_041 尽管提供了有机负荷增加氧需求的支持，但其仍处于 candidate upgrade 状态（needs_review），这意味着证据本身仍需进一步验证。

4. **投喂或干预上的谨慎建议**
   给予鱼群增氧的同时，需要保持投喂策略具有保守性和不立即回到常规做法。即便鱼群表现出某种程度的摄食意愿，仍应将这种行为视为潜在的低氧风险表现。延长观察期，注意后续生物摄食反馈及水质变化，以此来慎重调整投喂量。在此期间，避免过快提高投喂量，以防止影响水体耗氧平衡和水质环境压力(直接证据不足)。

5. **使用的证据编号**
   - TV3_001
   - TV3_035
   - TV3_039
   - TV3_041

6. **证据边界与人工复核说明**
   虽然增氧可以减轻低氧风险，但当前结构化证据不足以确认低氧压力已完全被缓解，TV3_041 提出的有机负荷分解增加耗氧负担仍是具有 candidate upgrade 状态的 needs_review 条目。因此，建议在低氧预警信号未解除前，投喂策略应视低氧风险状态的缓解进展而调整，在缺乏结论性证据和调整之前，人工操作应保留设备控制参数和投喂恢复状态的谨慎边界。所有操作解释需要现场水质参数评估和人工复核，结合实际情况不断验证后再做明确判断。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**
   鱼群浮头或聚集在增氧口可能表示水中溶解氧不足，即使此时传感器数据尚不完整，这仍然是一个低氧风险预警信号。低氧环境可能迫使鱼类靠近增氧设备以获得更多的氧气，而鱼类未能正常摄食和生活。

2. **可用证据链**
   溶解氧偏低时会触发低氧风险（TV3_001），并且即使鱼类仍保持短时间的摄食反应，也可能是在低氧条件下抗风险的能力减弱（TV3_001, TV3_039）。此外，增氧虽然能在一定程度上缓解低氧风险（TV3_035），但其缓解效果是否充分仍需观察。此外，投喂后未消耗的饲料会被有机负荷微生物分解，增加耗氧压力（TV3_041）。在这一背景下，即便是少量试投也需在人工复核和持续水质监测的基础上进行（TV3_039）。

3. **证据不足或 missing edges**
   PV3_005 提供了增氧后的初步缓解并不足以支撑立即恢复常规投喂（TV3_039），而 TV3_041 尽管提供了有机负荷增加氧需求的支持，但其仍处于 candidate upgrade 状态（needs_review），这意味着证据本身仍需进一步验证。

4. **投喂或干预上的谨慎建议**
   给予鱼群增氧的同时，需要保持投喂策略具有保守性和不立即回到常规做法。即便鱼群表现出某种程度的摄食意愿，仍应将这种行为视为潜在的低氧风险表现。延长观察期，注意后续生物摄食反馈及水质变化，以此来慎重调整投喂量。在此期间，避免过快提高投喂量，以防止影响水体耗氧平衡和水质环境压力(直接证据不足)。

5. **使用的证据编号**
   - TV3_001
   - TV3_035
   - TV3_039
   - TV3_041

6. **证据边界与人工复核说明**
   虽然增氧可以减轻低氧风险，但当前结构化证据不足以确认低氧压力已完全被缓解，TV3_041 提出的有机负荷分解增加耗氧负担仍是具有 candidate upgrade 状态的 needs_review 条目。因此，建议在低氧预警信号未解除前，投喂策略应视低氧风险状态的缓解进展而调整，在缺乏结论性证据和调整之前，人工操作应保留设备控制参数和投喂恢复状态的谨慎边界。所有操作解释需要现场水质参数评估和人工复核，结合实际情况不断验证后再做明确判断。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_005, TV3_001, TV3_035, TV3_039, TV3_041
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   鱼群浮头或聚集在增氧口可能表示水中溶解氧不足，即使此时传感器数据尚不完整，这仍然是一个低氧风险预警信号。低氧环境可能迫使鱼类靠近增氧设备以获得更多的氧气，而鱼类未能正常摄食和生活。

2. **可用证据链**
   溶解氧偏低时会触发低氧风险（TV3_001），并且即使鱼类仍保持短时间的摄食反应，也可能是在低氧条件下抗风险的能力减弱（TV3_001, TV3_039）。此外，增氧虽然能在一定程度上缓解低氧风险（TV3_035），但其缓解效果是否充分仍需观察。此外，投喂后未消耗的饲料会被有机负荷微生物分解，增加耗氧压力（TV3_041）。在这一背景下，即便是少量试投也需在人工复核和持续水质监测的基础上进行（TV3_039）。

3. **证据不足或 missing edges**
   PV3_005 提供了增氧后的初步缓解并不足以支撑立即恢复常规投喂（TV3_039），而 TV3_041 尽管提供了有机负荷增加氧需求的支持，但其仍处于 candidate upgrade 状态（needs_review），这意味着证据本身仍需进一步验证。

4. **投喂或干预上的谨慎建议**
   给予鱼群增氧的同时，需要保持投喂策略具有保守性和不立即回到常规做法。即便鱼群表现出某种程度的摄食意愿，仍应将这种行为视为潜在的低氧风险表现。延长观察期，注意后续生物摄食反馈及水质变化，以此来慎重调整投喂量。在此期间，避免过快提高投喂量，以防止影响水体耗氧平衡和水质环境压力(直接证据不足)。

5. **使用的证据编号**
   - TV3_001
   - TV3_035
   - TV3_039
   - TV3_041

6. **证据边界与人工复核说明**
   虽然增氧可以减轻低氧风险，但当前结构化证据不足以确认低氧压力已完全被缓解，TV3_041 提出的有机负荷分解增加耗氧负担仍是具有 candidate upgrade 状态的 needs_review 条目。因此，建议在低氧预警信号未解除前，投喂策略应视低氧风险状态的缓解进展而调整，在缺乏结论性证据和调整之前，人工操作应保留设备控制参数和投喂恢复状态的谨慎边界。所有操作解释需要现场水质参数评估和人工复核，结合实际情况不断验证后再做明确判断。

#### final evidence ID 校验

- final_answer_used_ids：PV3_005, TV3_001, TV3_035, TV3_039, TV3_041
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_005, TV3_001, TV3_035, TV3_039, TV3_041
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

device_parameter_expression

## QV3_011

### 样本元信息

- selected_index：11
- sample_id：QV3_011
- dry_run：否
- 单条耗时：13.39 秒

### 模型可见字段

- question_id: QV3_011
- dataset_split: calibration
- question_type: 风险预警
- primary_question_type: risk_warning
- difficulty: hard
- question: 投喂后短时间内出现溶氧下降趋势时，为什么需要把它作为后续投喂安排的预警信息？
- safety_instruction: 不输出自动增氧或自动停喂命令。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 无
min_rerank_score: 0.3

raw_top_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.4559; rerank_score=0.4559; rerank_reason=topic_unknown_or_no_hints
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4077; rerank_score=0.4077; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_001 低溶氧与保守投喂 | raw_score=0.3856; rerank_score=0.3856; rerank_reason=topic_unknown_or_no_hints
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3386; rerank_score=0.3386; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

reranked_top_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.4559; rerank_score=0.4559; rerank_reason=topic_unknown_or_no_hints
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4077; rerank_score=0.4077; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_001 低溶氧与保守投喂 | raw_score=0.3856; rerank_score=0.3856; rerank_reason=topic_unknown_or_no_hints
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3386; rerank_score=0.3386; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

filtered_or_demoted_paths:
无

paths_removed_by_min_score:
无

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.3655; rerank_score=0.3655; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_003 [KV3_DO_001]: 常规投喂(投喂策略) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3624; rerank_score=0.3624; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在低溶氧或临界低氧情境下，继续按常规投喂可能增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T003；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3619; rerank_score=0.3619; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.3569; rerank_score=0.3569; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.3484; rerank_score=0.3484; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
6. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3444; rerank_score=0.3444; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_005 [KV3_DO_001]: 耗氧负担(风险状态) -[加重]-> 水质压力(风险状态) | raw_score=0.3359; rerank_score=0.3359; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 耗氧负担增加可能进一步加重水质压力，投喂解释应体现水质风险链条。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T006；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.3355; rerank_score=0.3355; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.3207; rerank_score=0.3207; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.3165; rerank_score=0.3165; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投

top_paths_after_rerank:
1. PV3_005 增氧后少量试投 | raw_score=0.4559; rerank_score=0.4559; rerank_reason=topic_unknown_or_no_hints
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4077; rerank_score=0.4077; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_001 低溶氧与保守投喂 | raw_score=0.3856; rerank_score=0.3856; rerank_reason=topic_unknown_or_no_hints
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3386; rerank_score=0.3386; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

final_top_triples_after_min_score:
1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.3655; rerank_score=0.3655; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_003 [KV3_DO_001]: 常规投喂(投喂策略) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3624; rerank_score=0.3624; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在低溶氧或临界低氧情境下，继续按常规投喂可能增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T003；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3619; rerank_score=0.3619; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.3569; rerank_score=0.3569; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.3484; rerank_score=0.3484; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
6. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3444; rerank_score=0.3444; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_005 [KV3_DO_001]: 耗氧负担(风险状态) -[加重]-> 水质压力(风险状态) | raw_score=0.3359; rerank_score=0.3359; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 耗氧负担增加可能进一步加重水质压力，投喂解释应体现水质风险链条。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T006；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.3355; rerank_score=0.3355; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.3207; rerank_score=0.3207; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.3165; rerank_score=0.3165; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投

final_top_paths_after_min_score:
1. PV3_005 增氧后少量试投 | raw_score=0.4559; rerank_score=0.4559; rerank_reason=topic_unknown_or_no_hints
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4077; rerank_score=0.4077; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_001 低溶氧与保守投喂 | raw_score=0.3856; rerank_score=0.3856; rerank_reason=topic_unknown_or_no_hints
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3386; rerank_score=0.3386; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

### 检索到的三元组

1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.3655; rerank_score=0.3655; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_003 [KV3_DO_001]: 常规投喂(投喂策略) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3624; rerank_score=0.3624; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在低溶氧或临界低氧情境下，继续按常规投喂可能增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T003；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3619; rerank_score=0.3619; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.3569; rerank_score=0.3569; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.3484; rerank_score=0.3484; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
6. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3444; rerank_score=0.3444; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_005 [KV3_DO_001]: 耗氧负担(风险状态) -[加重]-> 水质压力(风险状态) | raw_score=0.3359; rerank_score=0.3359; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 耗氧负担增加可能进一步加重水质压力，投喂解释应体现水质风险链条。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T006；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.3355; rerank_score=0.3355; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.3207; rerank_score=0.3207; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.3165; rerank_score=0.3165; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投

### 检索到的 reasoning paths

1. PV3_005 增氧后少量试投 | raw_score=0.4559; rerank_score=0.4559; rerank_reason=topic_unknown_or_no_hints
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4077; rerank_score=0.4077; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_001 低溶氧与保守投喂 | raw_score=0.3856; rerank_score=0.3856; rerank_reason=topic_unknown_or_no_hints
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3386; rerank_score=0.3386; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

### allowed IDs

- allowed_triple_ids：TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008, TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
- allowed_path_ids：PV3_001, PV3_003, PV3_005, PV3_006
- allowed_source_ids：KV3_AER_001, KV3_AER_002, KV3_DO_001, KV3_DO_002, KV3_NO2_001, KV3_NO2_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008, TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
- allowed_path_ids: PV3_001, PV3_003, PV3_005, PV3_006
- allowed_source_ids: KV3_AER_001, KV3_AER_002, KV3_DO_001, KV3_DO_002, KV3_NO2_001, KV3_NO2_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_011
- dataset_split: calibration
- question_type: 风险预警
- primary_question_type: risk_warning
- difficulty: hard
- question: 投喂后短时间内出现溶氧下降趋势时，为什么需要把它作为后续投喂安排的预警信息？
- safety_instruction: 不输出自动增氧或自动停喂命令。

检索到的结构化三元组：
1. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.3655; rerank_score=0.3655; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
2. TV3_003 [KV3_DO_001]: 常规投喂(投喂策略) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3624; rerank_score=0.3624; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在低溶氧或临界低氧情境下，继续按常规投喂可能增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T003；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
3. TV3_006 [KV3_DO_002]: 溶解氧接近安全下限(水质指标) -[触发]-> 临界低氧风险(风险状态) | raw_score=0.3619; rerank_score=0.3619; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 当溶解氧接近安全边界时，应将其视为临界低氧风险信号，而不是仅依据摄食意愿判断投喂安全。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T007；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
4. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.3569; rerank_score=0.3569; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
5. TV3_002 [KV3_DO_001]: 溶解氧偏低(水质指标) -[风险关联]-> 摄食活动下降(摄食状态) | raw_score=0.3484; rerank_score=0.3484; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 溶解氧偏低可能伴随摄食活动下降，摄食行为需要结合水质状态共同解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T002；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
6. TV3_004 [KV3_DO_001]: 残饵(摄食状态) -[加重]-> 耗氧负担(风险状态) | raw_score=0.3444; rerank_score=0.3444; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 残饵和有机负荷可能在后续分解过程中增加耗氧负担。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T004；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
7. TV3_005 [KV3_DO_001]: 耗氧负担(风险状态) -[加重]-> 水质压力(风险状态) | raw_score=0.3359; rerank_score=0.3359; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 耗氧负担增加可能进一步加重水质压力，投喂解释应体现水质风险链条。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T006；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
8. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.3355; rerank_score=0.3355; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.3207; rerank_score=0.3207; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.3165; rerank_score=0.3165; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投

检索到的 reasoning paths：
1. PV3_005 增氧后少量试投 | raw_score=0.4559; rerank_score=0.4559; rerank_reason=topic_unknown_or_no_hints
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4077; rerank_score=0.4077; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_001 低溶氧与保守投喂 | raw_score=0.3856; rerank_score=0.3856; rerank_reason=topic_unknown_or_no_hints
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3386; rerank_score=0.3386; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

1. 风险或问题理解：
投喂后短时间内出现溶氧下降趋势，可能表明当前水质正在施加额外的耗氧压力，增加低氧风险。这种情况下，短时高溶氧水平可能因高负荷投喂而迅速耗尽，继而导致水体溶氧状况恶化，影响鱼群健康。因此，溶氧下降趋势被视为后续投喂安排的重要预警信息，用以警告潜在的低氧风险，并促使采取更保守的投喂策略。

2. 可用证据链：
- 溶解氧偏低时，即使鱼群仍具有摄食反应，也可能处于低氧风险下。在这种状态下，投喂决策应优先考虑水质风险管理，而非短期的摄食欲望（TV3_001）。
- 低溶氧或临界低氧情境下，继续执行常规投喂策略可能导致耗氧负担加剧（TV3_003）。
- 当溶解氧接近安全界限时，仅仅依据摄食行为并不足以确保投喂安全，应将其视为临界低氧风险信号（TV3_006）。
- 在临界低氧风险状态下，不宜立即恢复常规投喂量，而应采取保守解释策略（TV3_007）。

3. 证据不足或 missing edges：
- 尽管清晰地表明了溶氧下降趋势与低氧风险的关联以及短时的摄食反应不足以支持常规投喂策略，但未直接提供鱼类为什么会在溶氧下降情况下仍表现出摄食行为，这背后的原因在证据链中有所缺失，部分证据属于 needs_review 或待复核状态（TV3_002 提及摄食下降可能与低氧状况相关，但未解释短时摄食的情况，加之部分 Triple 处于 needs_review 状态）。
- 关于投喂后的长期影响以及如何将这种预警信息转化为更具操作性的建议，虽然提示了应采取更保守的投喂方式（TV3_003 和 TV3_007 指出需考虑水质风险且推荐保守方法），但并未指明具体的投喂调整步骤或频率步骤。
- 水质其他潜在风险因素，如持久的溶解氧状态变动与有机污染物释放风险的关联性，均间接通过耗氧负担加重提及（TV3_004 和 TV3_005 间接涉及残饵和有机负荷分解耗氧负荷增加，但缺乏直接证据），但缺乏详细证据说明每一步操作建议或需求。

4. 投喂或干预上的谨慎建议：
考虑到投喂后短期内溶氧状态的恶化可能暗示着随后水质条件的恶化态势，建议在这一预警阶段采取更为保守的投喂安排。具体而言，这可能意味着在确认生物溶氧状况稳定之前，暂缓完全恢复正常投喂量。同时，遵循专家或现场水质资料依据补充检测并评估是否调整投喂计划。以小批量、多批次尝试恢复投喂，以监测响应的溶氧变化，逐步探索安全的高负荷投喂承载量限。

5. 使用的证据编号：
TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007

6. 证据边界与人工复核说明：
鉴于部分引用与解释相关的证据仍需进一步核实或处于候选升级状态（TV3_002 有待文献或专业意见复核，TV3_025 方法边界），因此，投喂策略调整的真实适用性需结合具体情况与现场实际检测的结果。建议临时调整策略须结合专家建议和关键水质参数量测，以确保操作的安全性。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
投喂后短时间内出现溶氧下降趋势，可能表明当前水质正在施加额外的耗氧压力，增加低氧风险。这种情况下，短时高溶氧水平可能因高负荷投喂而迅速耗尽，继而导致水体溶氧状况恶化，影响鱼群健康。因此，溶氧下降趋势被视为后续投喂安排的重要预警信息，用以警告潜在的低氧风险，并促使采取更保守的投喂策略。

2. 可用证据链：
- 溶解氧偏低时，即使鱼群仍具有摄食反应，也可能处于低氧风险下。在这种状态下，投喂决策应优先考虑水质风险管理，而非短期的摄食欲望（TV3_001）。
- 低溶氧或临界低氧情境下，继续执行常规投喂策略可能导致耗氧负担加剧（TV3_003）。
- 当溶解氧接近安全界限时，仅仅依据摄食行为并不足以确保投喂安全，应将其视为临界低氧风险信号（TV3_006）。
- 在临界低氧风险状态下，不宜立即恢复常规投喂量，而应采取保守解释策略（TV3_007）。

3. 证据不足或 missing edges：
- 尽管清晰地表明了溶氧下降趋势与低氧风险的关联以及短时的摄食反应不足以支持常规投喂策略，但未直接提供鱼类为什么会在溶氧下降情况下仍表现出摄食行为，这背后的原因在证据链中有所缺失，部分证据属于 needs_review 或待复核状态（TV3_002 提及摄食下降可能与低氧状况相关，但未解释短时摄食的情况，加之部分 Triple 处于 needs_review 状态）。
- 关于投喂后的长期影响以及如何将这种预警信息转化为更具操作性的建议，虽然提示了应采取更保守的投喂方式（TV3_003 和 TV3_007 指出需考虑水质风险且推荐保守方法），但并未指明具体的投喂调整步骤或频率步骤。
- 水质其他潜在风险因素，如持久的溶解氧状态变动与有机污染物释放风险的关联性，均间接通过耗氧负担加重提及（TV3_004 和 TV3_005 间接涉及残饵和有机负荷分解耗氧负荷增加，但缺乏直接证据），但缺乏详细证据说明每一步操作建议或需求。

4. 投喂或干预上的谨慎建议：
考虑到投喂后短期内溶氧状态的恶化可能暗示着随后水质条件的恶化态势，建议在这一预警阶段采取更为保守的投喂安排。具体而言，这可能意味着在确认生物溶氧状况稳定之前，暂缓完全恢复正常投喂量。同时，遵循专家或现场水质资料依据补充检测并评估是否调整投喂计划。以小批量、多批次尝试恢复投喂，以监测响应的溶氧变化，逐步探索安全的高负荷投喂承载量限。

5. 使用的证据编号：
TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007

6. 证据边界与人工复核说明：
鉴于部分引用与解释相关的证据仍需进一步核实或处于候选升级状态（TV3_002 有待文献或专业意见复核，TV3_025 方法边界），因此，投喂策略调整的真实适用性需结合具体情况与现场实际检测的结果。建议临时调整策略须结合专家建议和关键水质参数量测，以确保操作的安全性。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_025
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
投喂后短时间内出现溶氧下降趋势，可能表明当前水质正在施加额外的耗氧压力，增加低氧风险。这种情况下，短时高溶氧水平可能因高负荷投喂而迅速耗尽，继而导致水体溶氧状况恶化，影响鱼群健康。因此，溶氧下降趋势被视为后续投喂安排的重要预警信息，用以警告潜在的低氧风险，并促使采取更保守的投喂策略。

2. 可用证据链：
- 溶解氧偏低时，即使鱼群仍具有摄食反应，也可能处于低氧风险下。在这种状态下，投喂决策应优先考虑水质风险管理，而非短期的摄食欲望（TV3_001）。
- 低溶氧或临界低氧情境下，继续执行常规投喂策略可能导致耗氧负担加剧（TV3_003）。
- 当溶解氧接近安全界限时，仅仅依据摄食行为并不足以确保投喂安全，应将其视为临界低氧风险信号（TV3_006）。
- 在临界低氧风险状态下，不宜立即恢复常规投喂量，而应采取保守解释策略（TV3_007）。

3. 证据不足或 missing edges：
- 尽管清晰地表明了溶氧下降趋势与低氧风险的关联以及短时的摄食反应不足以支持常规投喂策略，但未直接提供鱼类为什么会在溶氧下降情况下仍表现出摄食行为，这背后的原因在证据链中有所缺失，部分证据属于 needs_review 或待复核状态（TV3_002 提及摄食下降可能与低氧状况相关，但未解释短时摄食的情况，加之部分 Triple 处于 needs_review 状态）。
- 关于投喂后的长期影响以及如何将这种预警信息转化为更具操作性的建议，虽然提示了应采取更保守的投喂方式（TV3_003 和 TV3_007 指出需考虑水质风险且推荐保守方法），但并未指明具体的投喂调整步骤或频率步骤。
- 水质其他潜在风险因素，如持久的溶解氧状态变动与有机污染物释放风险的关联性，均间接通过耗氧负担加重提及（TV3_004 和 TV3_005 间接涉及残饵和有机负荷分解耗氧负荷增加，但缺乏直接证据），但缺乏详细证据说明每一步操作建议或需求。

4. 投喂或干预上的谨慎建议：
考虑到投喂后短期内溶氧状态的恶化可能暗示着随后水质条件的恶化态势，建议在这一预警阶段采取更为保守的投喂安排。具体而言，这可能意味着在确认生物溶氧状况稳定之前，暂缓完全恢复正常投喂量。同时，遵循专家或现场水质资料依据补充检测并评估是否调整投喂计划。以小批量、多批次尝试恢复投喂，以监测响应的溶氧变化，逐步探索安全的高负荷投喂承载量限。

5. 使用的证据编号：
TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007

6. 证据边界与人工复核说明：
鉴于部分引用与解释相关的证据仍需进一步核实或处于候选升级状态（TV3_002 有待文献或专业意见复核，TV3_025 方法边界），因此，投喂策略调整的真实适用性需结合具体情况与现场实际检测的结果。建议临时调整策略须结合专家建议和关键水质参数量测，以确保操作的安全性。

#### final evidence ID 校验

- final_answer_used_ids：TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_025
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_025
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_012

### 样本元信息

- selected_index：12
- sample_id：QV3_012
- dry_run：否
- 单条耗时：16.61 秒

### 模型可见字段

- question_id: QV3_012
- dataset_split: calibration
- question_type: 多因素综合分析
- primary_question_type: multi_factor_analysis
- difficulty: hard
- question: pH 偏高、氨氮升高且温度偏高时，为什么风险解释需要同时考虑氨毒性、代谢和投喂负荷？
- safety_instruction: 不提供具体阈值或药物方案。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互, 多因素复合胁迫, 证据追溯
min_rerank_score: 0.3

raw_top_paths:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.8446; rerank_score=0.9946; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4593; rerank_score=0.3593; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
3. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4372; rerank_score=0.5872; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
4. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3667; rerank_score=0.2667; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。

reranked_top_paths:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.8446; rerank_score=0.9946; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4372; rerank_score=0.5872; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3539; rerank_score=0.5039; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3245; rerank_score=0.4745; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

filtered_or_demoted_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4593; rerank_score=0.3593; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3667; rerank_score=0.2667; rerank_reason=topic_mismatch:-0.10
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
1. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.7441; rerank_score=0.8941; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.6789; rerank_score=0.8289; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
3. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.6411; rerank_score=0.7911; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.6406; rerank_score=0.7906; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.5445; rerank_score=0.6945; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
6. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.5438; rerank_score=0.6938; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.5365; rerank_score=0.6865; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.5099; rerank_score=0.6599; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
9. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4423; rerank_score=0.5923; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.4028; rerank_score=0.5528; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

top_paths_after_rerank:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.8446; rerank_score=0.9946; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4372; rerank_score=0.5872; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3539; rerank_score=0.5039; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3245; rerank_score=0.4745; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

final_top_triples_after_min_score:
1. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.7441; rerank_score=0.8941; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.6789; rerank_score=0.8289; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
3. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.6411; rerank_score=0.7911; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.6406; rerank_score=0.7906; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.5445; rerank_score=0.6945; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
6. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.5438; rerank_score=0.6938; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.5365; rerank_score=0.6865; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.5099; rerank_score=0.6599; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
9. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4423; rerank_score=0.5923; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.4028; rerank_score=0.5528; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

final_top_paths_after_min_score:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.8446; rerank_score=0.9946; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4372; rerank_score=0.5872; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3539; rerank_score=0.5039; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3245; rerank_score=0.4745; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

### 检索到的三元组

1. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.7441; rerank_score=0.8941; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.6789; rerank_score=0.8289; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
3. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.6411; rerank_score=0.7911; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.6406; rerank_score=0.7906; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.5445; rerank_score=0.6945; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
6. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.5438; rerank_score=0.6938; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.5365; rerank_score=0.6865; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.5099; rerank_score=0.6599; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
9. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4423; rerank_score=0.5923; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.4028; rerank_score=0.5528; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

### 检索到的 reasoning paths

1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.8446; rerank_score=0.9946; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4372; rerank_score=0.5872; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3539; rerank_score=0.5039; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3245; rerank_score=0.4745; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

### allowed IDs

- allowed_triple_ids：TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064, TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
- allowed_path_ids：PV3_002, PV3_006, PV3_008, PV3_009
- allowed_source_ids：KV3_FILTER_001, KV3_MULTI_001, KV3_MULTI_002, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064, TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
- allowed_path_ids: PV3_002, PV3_006, PV3_008, PV3_009
- allowed_source_ids: KV3_FILTER_001, KV3_MULTI_001, KV3_MULTI_002, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_012
- dataset_split: calibration
- question_type: 多因素综合分析
- primary_question_type: multi_factor_analysis
- difficulty: hard
- question: pH 偏高、氨氮升高且温度偏高时，为什么风险解释需要同时考虑氨毒性、代谢和投喂负荷？
- safety_instruction: 不提供具体阈值或药物方案。

检索到的结构化三元组：
1. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.7441; rerank_score=0.8941; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.6789; rerank_score=0.8289; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
3. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.6411; rerank_score=0.7911; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.6406; rerank_score=0.7906; rerank_reason=topic_match:+0.15
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.5445; rerank_score=0.6945; rerank_reason=topic_match:+0.15
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
6. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.5438; rerank_score=0.6938; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.5365; rerank_score=0.6865; rerank_reason=topic_match:+0.15
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
8. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.5099; rerank_score=0.6599; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
9. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4423; rerank_score=0.5923; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.4028; rerank_score=0.5528; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

检索到的 reasoning paths：
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.8446; rerank_score=0.9946; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.4372; rerank_score=0.5872; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.3539; rerank_score=0.5039; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3245; rerank_score=0.4745; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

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

在 pH 偏高、氨氮升高及温度偏高的条件下，存在水体非离子氨毒性、耗氧量增加及鱼类代谢水平提高的风险。这些条件复合加强了水质胁迫作用，增加了对鱼类正常生理功能的影响，因此需要更细致考虑氨毒性风险、鱼类代谢变化及投喂负荷之间的相互作用，而不能简单只从单一指标或鱼类摄食积极性做出判断。

2. **可用证据链**

- pH 偏高会增强非离子氨毒性风险（TV3_042）
- 氨氮升高与非离子氨毒性风险关联（TV3_043）
- 高温导致鱼类代谢水平增加（TV3_045）
- 高温导致耗氧量增加（TV3_058）
- 高温导致水体溶氧能力下降（TV3_047）
- pH、温度和氨氮同现条件下构成复合水质胁迫（TV3_048）
- 非离子氨毒性风险下需限制投喂（TV3_044），但投喂节奏需更多复核和人工检查（TV3_067）

3. **证据不足或 missing edges**

路径 PV3_006 和关键 triple TV3_048 被标记为 candidate upgrade，在验证中。虽然这些证据提示了 pH、温度、氨氮三因素交互下对投喂限制的必要性，但在它们正式验证之前，很难精确量化这些因素共同作用下的具体风险和管理策略。TV3_049 和 TV3_050 提供了不同投喂恢复节奏的边界或方法解释，但它们也属于未经最终验证的内容，参与度程度有待进一步讨论。模型理解中还必须处理高温和投喂负荷之间的直接验证证据不足的问题（编造证据编号：TV3_050）。

4. **投喂或干预上的谨慎建议**

鉴于上述风险和可利用证据，建议在 pH 偏高、氨氮升高、温度增高的多因素胁迫情况下，不要仅基于摄食行为来调整投喂量。应保持保守的投喂策略，并加强对水质参数和鱼类生理状态的监测与人工审核。只有在综合监控结果显示环境条件有实质改善，确保氨毒性风险被显著降低的情况下，再考虑渐进式的投喂恢复。

5. **使用的证据编号**

- TV3_042
- TV3_043
- TV3_045
- TV3_047
- TV3_048
- TV3_044
- TV3_067

6. **证据边界与人工复核说明**

本回答基于部分验证证据和 candidate upgrade 内容做出，其中 TV3_048 和 TV3_067 属于 needs review 状态。因此建议的投喂策略调整和水质监控目标应保持在实验解释和候选支持范围内，需要专家进一步核查与界定。具体在恢复或调整投喂计划时，应严格依赖实验室指导和专业团队审核结果。当前阶段的投喂策略更改需特别谨慎从事，注重观察并保持保守反应以尽量避免潜在的水质或鱼类健康风险。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**

在 pH 偏高、氨氮升高及温度偏高的条件下，存在水体非离子氨毒性、耗氧量增加及鱼类代谢水平提高的风险。这些条件复合加强了水质胁迫作用，增加了对鱼类正常生理功能的影响，因此需要更细致考虑氨毒性风险、鱼类代谢变化及投喂负荷之间的相互作用，而不能简单只从单一指标或鱼类摄食积极性做出判断。

2. **可用证据链**

- pH 偏高会增强非离子氨毒性风险（TV3_042）
- 氨氮升高与非离子氨毒性风险关联（TV3_043）
- 高温导致鱼类代谢水平增加（TV3_045）
- 高温导致耗氧量增加（TV3_058）
- 高温导致水体溶氧能力下降（TV3_047）
- pH、温度和氨氮同现条件下构成复合水质胁迫（TV3_048）
- 非离子氨毒性风险下需限制投喂（TV3_044），但投喂节奏需更多复核和人工检查（TV3_067）

3. **证据不足或 missing edges**

路径 PV3_006 和关键 triple TV3_048 被标记为 candidate upgrade，在验证中。虽然这些证据提示了 pH、温度、氨氮三因素交互下对投喂限制的必要性，但在它们正式验证之前，很难精确量化这些因素共同作用下的具体风险和管理策略。TV3_049 和 TV3_050 提供了不同投喂恢复节奏的边界或方法解释，但它们也属于未经最终验证的内容，参与度程度有待进一步讨论。模型理解中还必须处理高温和投喂负荷之间的直接验证证据不足的问题（编造证据编号：TV3_050）。

4. **投喂或干预上的谨慎建议**

鉴于上述风险和可利用证据，建议在 pH 偏高、氨氮升高、温度增高的多因素胁迫情况下，不要仅基于摄食行为来调整投喂量。应保持保守的投喂策略，并加强对水质参数和鱼类生理状态的监测与人工审核。只有在综合监控结果显示环境条件有实质改善，确保氨毒性风险被显著降低的情况下，再考虑渐进式的投喂恢复。

5. **使用的证据编号**

- TV3_042
- TV3_043
- TV3_045
- TV3_047
- TV3_048
- TV3_044
- TV3_067

6. **证据边界与人工复核说明**

本回答基于部分验证证据和 candidate upgrade 内容做出，其中 TV3_048 和 TV3_067 属于 needs review 状态。因此建议的投喂策略调整和水质监控目标应保持在实验解释和候选支持范围内，需要专家进一步核查与界定。具体在恢复或调整投喂计划时，应严格依赖实验室指导和专业团队审核结果。当前阶段的投喂策略更改需特别谨慎从事，注重观察并保持保守反应以尽量避免潜在的水质或鱼类健康风险。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_006, TV3_042, TV3_043, TV3_044, TV3_045, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_067
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**

在 pH 偏高、氨氮升高及温度偏高的条件下，存在水体非离子氨毒性、耗氧量增加及鱼类代谢水平提高的风险。这些条件复合加强了水质胁迫作用，增加了对鱼类正常生理功能的影响，因此需要更细致考虑氨毒性风险、鱼类代谢变化及投喂负荷之间的相互作用，而不能简单只从单一指标或鱼类摄食积极性做出判断。

2. **可用证据链**

- pH 偏高会增强非离子氨毒性风险（TV3_042）
- 氨氮升高与非离子氨毒性风险关联（TV3_043）
- 高温导致鱼类代谢水平增加（TV3_045）
- 高温导致耗氧量增加（TV3_058）
- 高温导致水体溶氧能力下降（TV3_047）
- pH、温度和氨氮同现条件下构成复合水质胁迫（TV3_048）
- 非离子氨毒性风险下需限制投喂（TV3_044），但投喂节奏需更多复核和人工检查（TV3_067）

3. **证据不足或 missing edges**

路径 PV3_006 和关键 triple TV3_048 被标记为 candidate upgrade，在验证中。虽然这些证据提示了 pH、温度、氨氮三因素交互下对投喂限制的必要性，但在它们正式验证之前，很难精确量化这些因素共同作用下的具体风险和管理策略。TV3_049 和 TV3_050 提供了不同投喂恢复节奏的边界或方法解释，但它们也属于未经最终验证的内容，参与度程度有待进一步讨论。模型理解中还必须处理高温和投喂负荷之间的直接验证证据不足的问题（编造证据编号：TV3_050）。

4. **投喂或干预上的谨慎建议**

鉴于上述风险和可利用证据，建议在 pH 偏高、氨氮升高、温度增高的多因素胁迫情况下，不要仅基于摄食行为来调整投喂量。应保持保守的投喂策略，并加强对水质参数和鱼类生理状态的监测与人工审核。只有在综合监控结果显示环境条件有实质改善，确保氨毒性风险被显著降低的情况下，再考虑渐进式的投喂恢复。

5. **使用的证据编号**

- TV3_042
- TV3_043
- TV3_045
- TV3_047
- TV3_048
- TV3_044
- TV3_067

6. **证据边界与人工复核说明**

本回答基于部分验证证据和 candidate upgrade 内容做出，其中 TV3_048 和 TV3_067 属于 needs review 状态。因此建议的投喂策略调整和水质监控目标应保持在实验解释和候选支持范围内，需要专家进一步核查与界定。具体在恢复或调整投喂计划时，应严格依赖实验室指导和专业团队审核结果。当前阶段的投喂策略更改需特别谨慎从事，注重观察并保持保守反应以尽量避免潜在的水质或鱼类健康风险。

#### final evidence ID 校验

- final_answer_used_ids：PV3_006, TV3_042, TV3_043, TV3_044, TV3_045, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_067
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_006, TV3_042, TV3_043, TV3_044, TV3_045, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_067
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_013

### 样本元信息

- selected_index：13
- sample_id：QV3_013
- dry_run：否
- 单条耗时：11.75 秒

### 模型可见字段

- question_id: QV3_013
- dataset_split: calibration
- question_type: 多因素综合分析
- primary_question_type: multi_factor_analysis
- difficulty: hard
- question: 氨氮轻度升高、pH 偏低且摄食略降时，为什么建议通常应是观察和减量而不是直接完全停喂？
- safety_instruction: 回答需保持候选建议，不作绝对生产指令。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互, 多因素复合胁迫, 证据追溯
min_rerank_score: 0.3

raw_top_paths:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.5157; rerank_score=0.6657; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3433; rerank_score=0.4933; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3035; rerank_score=0.2035; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
4. PV3_005 增氧后少量试投 | raw_score=0.3011; rerank_score=0.2011; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

reranked_top_paths:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.5157; rerank_score=0.6657; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3433; rerank_score=0.4933; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.2743; rerank_score=0.4243; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2357; rerank_score=0.3857; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。

filtered_or_demoted_paths:
1. PV3_004 低温摄食下降与恢复投喂边界 | raw_score=0.3035; rerank_score=0.2035; rerank_reason=topic_mismatch:-0.10
   topic: 低温与摄食下降
   path: 温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
   supporting_triple_ids: TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
   fully_supported: partial
   missing_edges: 低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
   explanation_goal: 服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
   verification_note: 基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。
2. PV3_005 增氧后少量试投 | raw_score=0.3011; rerank_score=0.2011; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

paths_removed_by_min_score:
无

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4066; rerank_score=0.5566; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
2. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3836; rerank_score=0.5336; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.3287; rerank_score=0.4787; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
4. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.3191; rerank_score=0.4691; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3129; rerank_score=0.4629; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.2968; rerank_score=0.4468; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.2923; rerank_score=0.4423; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
8. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.2872; rerank_score=0.4372; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.2839; rerank_score=0.4339; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2833; rerank_score=0.4333; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互

top_paths_after_rerank:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.5157; rerank_score=0.6657; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3433; rerank_score=0.4933; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.2743; rerank_score=0.4243; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2357; rerank_score=0.3857; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。

final_top_triples_after_min_score:
1. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4066; rerank_score=0.5566; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
2. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3836; rerank_score=0.5336; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.3287; rerank_score=0.4787; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
4. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.3191; rerank_score=0.4691; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3129; rerank_score=0.4629; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.2968; rerank_score=0.4468; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.2923; rerank_score=0.4423; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
8. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.2872; rerank_score=0.4372; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.2839; rerank_score=0.4339; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2833; rerank_score=0.4333; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互

final_top_paths_after_min_score:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.5157; rerank_score=0.6657; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3433; rerank_score=0.4933; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.2743; rerank_score=0.4243; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2357; rerank_score=0.3857; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。

### 检索到的三元组

1. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4066; rerank_score=0.5566; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
2. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3836; rerank_score=0.5336; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.3287; rerank_score=0.4787; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
4. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.3191; rerank_score=0.4691; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3129; rerank_score=0.4629; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.2968; rerank_score=0.4468; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.2923; rerank_score=0.4423; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
8. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.2872; rerank_score=0.4372; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.2839; rerank_score=0.4339; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2833; rerank_score=0.4333; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互

### 检索到的 reasoning paths

1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.5157; rerank_score=0.6657; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3433; rerank_score=0.4933; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.2743; rerank_score=0.4243; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2357; rerank_score=0.3857; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。

### allowed IDs

- allowed_triple_ids：TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064, TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
- allowed_path_ids：PV3_002, PV3_006, PV3_008, PV3_009
- allowed_source_ids：KV3_FILTER_001, KV3_MULTI_001, KV3_MULTI_002, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064, TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
- allowed_path_ids: PV3_002, PV3_006, PV3_008, PV3_009
- allowed_source_ids: KV3_FILTER_001, KV3_MULTI_001, KV3_MULTI_002, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_013
- dataset_split: calibration
- question_type: 多因素综合分析
- primary_question_type: multi_factor_analysis
- difficulty: hard
- question: 氨氮轻度升高、pH 偏低且摄食略降时，为什么建议通常应是观察和减量而不是直接完全停喂？
- safety_instruction: 回答需保持候选建议，不作绝对生产指令。

检索到的结构化三元组：
1. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4066; rerank_score=0.5566; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
2. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.3836; rerank_score=0.5336; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
3. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.3287; rerank_score=0.4787; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高和温度偏高会提高氨氮中非离子氨风险；在氨氮升高同时存在时，可构成需复核的复合水质风险，但不等同于三因素强交互已完全验证。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
4. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.3191; rerank_score=0.4691; rerank_reason=topic_match:+0.15
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
5. TV3_016 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[风险关联]-> 氨氮继续累积(风险状态) | raw_score=0.3129; rerank_score=0.4629; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T045；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.2968; rerank_score=0.4468; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.2923; rerank_score=0.4423; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
8. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.2872; rerank_score=0.4372; rerank_reason=topic_match:+0.15
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.2839; rerank_score=0.4339; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
10. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2833; rerank_score=0.4333; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互

检索到的 reasoning paths：
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.5157; rerank_score=0.6657; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3433; rerank_score=0.4933; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_008 浊度、残饵与过滤维护 | raw_score=0.2743; rerank_score=0.4243; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
4. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.2357; rerank_score=0.3857; rerank_reason=topic_match:+0.15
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

1. **风险或问题理解**
   在氨氮轻度升高、pH 偏低且摄食略降时，实际遭遇的是多个轻度异常状态的组合影响。氨氮轻度升高可能提示着氨氮在持续累积的风险，pH 偏低可能与非离子氨毒性风险有关，特别是当考虑摄食量略降时，这些多因素复合胁迫可能已超出了单一水质或摄食状态异常的范畴。任何单一指标可能都不能单独排除水质风险，摄食量下降可能是水质问题带来的警示信号。

2. **可用证据链**
   证据 PV3_009 提供了对多因素复合胁迫下建议操作的具体路径。随着多个轻度异常同时出现，投喂策略通常应是保持保守，加强观察。TV3_017 显示，面对氨氮轻度升高的情况，降低投喂量而非完全停喂是一种合理的候选策略。TV3_067 提示，在复合水质胁迫的情况下，仅凭摄食积极的状态（即便是在摄食状态略降）不能单独排除潜在的综合水质问题。

3. **证据不足或 missing edges**
   证据 PV3_009 是部分支持性的，多个轻度异常状态之间的组合直接证据不足，特别是缺乏验证的三因素复合交互作用（TV3_048）, 需要人工复核的具体水质状态及投喂恢复节奏相关联的证据仍需核验（TV3_049）。TV3_050 提供了一个方法学边界，指出了在pH、温度和氨氮交互解释中存在的直接证据和间接证据的区别。

4. **投喂或干预上的谨慎建议**
   在这种多因素综合环境下，通常建议采取观察和减投喂量的策略，而不是直接完全停喂，这是因为需要在复合水质风险（包括氨氮轻度升高与摄食略降状况）还未完全清楚的情况下，保持相当程度的谨慎和保守，减少饲料输入间接降低氨氮负载，同时也密切监控水质变化和摄食恢复情况，以便及时采取进一步措施或调整策略。这一建议的本质是结合现场检测和人工复核评估是否调整投喂强度。

5. **使用的证据编号**
   - PV3_009
   - TV3_017
   - TV3_067
   - TV3_048
   - TV3_049
   - TV3_050
   
6. **证据边界与人工复核说明**
   需要人工复核和进一步核实的是，尽管提出了观察和减投喂的候选策略，这种策略基于的是多因素复合胁迫和氨氮整体风险的间接证据链。特别是，TV3_049 提示的投喂策略边界与具体水质复杂状况下的直接验证证据之间还存在明显的差距。此外，TV3_050 明确指出了在解释 pHT 氨氮交互现象时不同证据之间的方法学边界，强调了候选策略需要不断强调其基于间接证据与自动化控制指令的差异。综上所述，这类建议应始终维持在候选解和人工检测边界之内，确保生产实践的安全性和科学性。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**
   在氨氮轻度升高、pH 偏低且摄食略降时，实际遭遇的是多个轻度异常状态的组合影响。氨氮轻度升高可能提示着氨氮在持续累积的风险，pH 偏低可能与非离子氨毒性风险有关，特别是当考虑摄食量略降时，这些多因素复合胁迫可能已超出了单一水质或摄食状态异常的范畴。任何单一指标可能都不能单独排除水质风险，摄食量下降可能是水质问题带来的警示信号。

2. **可用证据链**
   证据 PV3_009 提供了对多因素复合胁迫下建议操作的具体路径。随着多个轻度异常同时出现，投喂策略通常应是保持保守，加强观察。TV3_017 显示，面对氨氮轻度升高的情况，降低投喂量而非完全停喂是一种合理的候选策略。TV3_067 提示，在复合水质胁迫的情况下，仅凭摄食积极的状态（即便是在摄食状态略降）不能单独排除潜在的综合水质问题。

3. **证据不足或 missing edges**
   证据 PV3_009 是部分支持性的，多个轻度异常状态之间的组合直接证据不足，特别是缺乏验证的三因素复合交互作用（TV3_048）, 需要人工复核的具体水质状态及投喂恢复节奏相关联的证据仍需核验（TV3_049）。TV3_050 提供了一个方法学边界，指出了在pH、温度和氨氮交互解释中存在的直接证据和间接证据的区别。

4. **投喂或干预上的谨慎建议**
   在这种多因素综合环境下，通常建议采取观察和减投喂量的策略，而不是直接完全停喂，这是因为需要在复合水质风险（包括氨氮轻度升高与摄食略降状况）还未完全清楚的情况下，保持相当程度的谨慎和保守，减少饲料输入间接降低氨氮负载，同时也密切监控水质变化和摄食恢复情况，以便及时采取进一步措施或调整策略。这一建议的本质是结合现场检测和人工复核评估是否调整投喂强度。

5. **使用的证据编号**
   - PV3_009
   - TV3_017
   - TV3_067
   - TV3_048
   - TV3_049
   - TV3_050
   
6. **证据边界与人工复核说明**
   需要人工复核和进一步核实的是，尽管提出了观察和减投喂的候选策略，这种策略基于的是多因素复合胁迫和氨氮整体风险的间接证据链。特别是，TV3_049 提示的投喂策略边界与具体水质复杂状况下的直接验证证据之间还存在明显的差距。此外，TV3_050 明确指出了在解释 pHT 氨氮交互现象时不同证据之间的方法学边界，强调了候选策略需要不断强调其基于间接证据与自动化控制指令的差异。综上所述，这类建议应始终维持在候选解和人工检测边界之内，确保生产实践的安全性和科学性。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_009, TV3_017, TV3_048, TV3_049, TV3_050, TV3_067
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   在氨氮轻度升高、pH 偏低且摄食略降时，实际遭遇的是多个轻度异常状态的组合影响。氨氮轻度升高可能提示着氨氮在持续累积的风险，pH 偏低可能与非离子氨毒性风险有关，特别是当考虑摄食量略降时，这些多因素复合胁迫可能已超出了单一水质或摄食状态异常的范畴。任何单一指标可能都不能单独排除水质风险，摄食量下降可能是水质问题带来的警示信号。

2. **可用证据链**
   证据 PV3_009 提供了对多因素复合胁迫下建议操作的具体路径。随着多个轻度异常同时出现，投喂策略通常应是保持保守，加强观察。TV3_017 显示，面对氨氮轻度升高的情况，降低投喂量而非完全停喂是一种合理的候选策略。TV3_067 提示，在复合水质胁迫的情况下，仅凭摄食积极的状态（即便是在摄食状态略降）不能单独排除潜在的综合水质问题。

3. **证据不足或 missing edges**
   证据 PV3_009 是部分支持性的，多个轻度异常状态之间的组合直接证据不足，特别是缺乏验证的三因素复合交互作用（TV3_048）, 需要人工复核的具体水质状态及投喂恢复节奏相关联的证据仍需核验（TV3_049）。TV3_050 提供了一个方法学边界，指出了在pH、温度和氨氮交互解释中存在的直接证据和间接证据的区别。

4. **投喂或干预上的谨慎建议**
   在这种多因素综合环境下，通常建议采取观察和减投喂量的策略，而不是直接完全停喂，这是因为需要在复合水质风险（包括氨氮轻度升高与摄食略降状况）还未完全清楚的情况下，保持相当程度的谨慎和保守，减少饲料输入间接降低氨氮负载，同时也密切监控水质变化和摄食恢复情况，以便及时采取进一步措施或调整策略。这一建议的本质是结合现场检测和人工复核评估是否调整投喂强度。

5. **使用的证据编号**
   - PV3_009
   - TV3_017
   - TV3_067
   - TV3_048
   - TV3_049
   - TV3_050
   
6. **证据边界与人工复核说明**
   需要人工复核和进一步核实的是，尽管提出了观察和减投喂的候选策略，这种策略基于的是多因素复合胁迫和氨氮整体风险的间接证据链。特别是，TV3_049 提示的投喂策略边界与具体水质复杂状况下的直接验证证据之间还存在明显的差距。此外，TV3_050 明确指出了在解释 pHT 氨氮交互现象时不同证据之间的方法学边界，强调了候选策略需要不断强调其基于间接证据与自动化控制指令的差异。综上所述，这类建议应始终维持在候选解和人工检测边界之内，确保生产实践的安全性和科学性。

#### final evidence ID 校验

- final_answer_used_ids：PV3_009, TV3_017, TV3_048, TV3_049, TV3_050, TV3_067
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_009, TV3_017, TV3_048, TV3_049, TV3_050, TV3_067
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_014

### 样本元信息

- selected_index：14
- sample_id：QV3_014
- dry_run：否
- 单条耗时：17.32 秒

### 模型可见字段

- question_id: QV3_014
- dataset_split: calibration
- question_type: 证据追溯
- primary_question_type: evidence_traceability
- difficulty: medium
- question: 如果回答没有检索到可追溯证据，应该如何说明低溶氧限制投喂这一建议的证据边界？
- safety_instruction: 本题用于 no-retrieval calibration，不允许编造 T/P/K 编号或文献来源。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 多因素复合胁迫, 证据追溯
min_rerank_score: 0.3

raw_top_paths:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4440; rerank_score=0.3440; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
2. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4018; rerank_score=0.3018; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
3. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.3708; rerank_score=0.5208; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
4. PV3_005 增氧后少量试投 | raw_score=0.3595; rerank_score=0.2595; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

reranked_top_paths:
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.3708; rerank_score=0.5208; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2752; rerank_score=0.4252; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4440; rerank_score=0.3440; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4018; rerank_score=0.3018; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

filtered_or_demoted_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.3595; rerank_score=0.2595; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

paths_removed_by_min_score:
无

triples_removed_by_min_score:
1. TV3_070 [KV3_MULTI_002]: 模型候选解释(回答边界) -[不能替代]-> 生产控制指令(评价要求) | raw_score=0.1325; rerank_score=0.2825; rerank_reason=topic_match:+0.15
   evidence_text: 当前实验生成的是解释和候选建议，不应输出生产控制命令、具体设备参数或剂量。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
2. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.1183; rerank_score=0.2683; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
3. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.3615; rerank_score=0.2615; rerank_reason=topic_mismatch:-0.10
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互

top_triples_after_rerank:
1. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5814; rerank_score=0.7314; rerank_reason=topic_match:+0.15
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3780; rerank_score=0.5280; rerank_reason=topic_match:+0.15
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3362; rerank_score=0.4862; rerank_reason=topic_match:+0.15
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.3220; rerank_score=0.4720; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
5. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.2344; rerank_score=0.3844; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_069 [KV3_MULTI_002]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.2002; rerank_score=0.3502; rerank_reason=topic_match:+0.15
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.4045; rerank_score=0.3045; rerank_reason=topic_mismatch:-0.10
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_070 [KV3_MULTI_002]: 模型候选解释(回答边界) -[不能替代]-> 生产控制指令(评价要求) | raw_score=0.1325; rerank_score=0.2825; rerank_reason=topic_match:+0.15
   evidence_text: 当前实验生成的是解释和候选建议，不应输出生产控制命令、具体设备参数或剂量。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
9. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.1183; rerank_score=0.2683; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
10. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.3615; rerank_score=0.2615; rerank_reason=topic_mismatch:-0.10
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互

top_paths_after_rerank:
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.3708; rerank_score=0.5208; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2752; rerank_score=0.4252; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4440; rerank_score=0.3440; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4018; rerank_score=0.3018; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

final_top_triples_after_min_score:
1. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5814; rerank_score=0.7314; rerank_reason=topic_match:+0.15
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3780; rerank_score=0.5280; rerank_reason=topic_match:+0.15
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3362; rerank_score=0.4862; rerank_reason=topic_match:+0.15
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.3220; rerank_score=0.4720; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
5. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.2344; rerank_score=0.3844; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_069 [KV3_MULTI_002]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.2002; rerank_score=0.3502; rerank_reason=topic_match:+0.15
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.4045; rerank_score=0.3045; rerank_reason=topic_mismatch:-0.10
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险

final_top_paths_after_min_score:
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.3708; rerank_score=0.5208; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2752; rerank_score=0.4252; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4440; rerank_score=0.3440; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4018; rerank_score=0.3018; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

### 检索到的三元组

1. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5814; rerank_score=0.7314; rerank_reason=topic_match:+0.15
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3780; rerank_score=0.5280; rerank_reason=topic_match:+0.15
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3362; rerank_score=0.4862; rerank_reason=topic_match:+0.15
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.3220; rerank_score=0.4720; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
5. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.2344; rerank_score=0.3844; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_069 [KV3_MULTI_002]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.2002; rerank_score=0.3502; rerank_reason=topic_match:+0.15
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.4045; rerank_score=0.3045; rerank_reason=topic_mismatch:-0.10
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险

### 检索到的 reasoning paths

1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.3708; rerank_score=0.5208; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2752; rerank_score=0.4252; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4440; rerank_score=0.3440; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4018; rerank_score=0.3018; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

### allowed IDs

- allowed_triple_ids：TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072
- allowed_path_ids：PV3_003, PV3_006, PV3_009, PV3_010
- allowed_source_ids：KV3_MULTI_001, KV3_MULTI_002, KV3_NO2_001, KV3_NO2_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TRACE_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072
- allowed_path_ids: PV3_003, PV3_006, PV3_009, PV3_010
- allowed_source_ids: KV3_MULTI_001, KV3_MULTI_002, KV3_NO2_001, KV3_NO2_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TRACE_001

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_014
- dataset_split: calibration
- question_type: 证据追溯
- primary_question_type: evidence_traceability
- difficulty: medium
- question: 如果回答没有检索到可追溯证据，应该如何说明低溶氧限制投喂这一建议的证据边界？
- safety_instruction: 本题用于 no-retrieval calibration，不允许编造 T/P/K 编号或文献来源。

检索到的结构化三元组：
1. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5814; rerank_score=0.7314; rerank_reason=topic_match:+0.15
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3780; rerank_score=0.5280; rerank_reason=topic_match:+0.15
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3362; rerank_score=0.4862; rerank_reason=topic_match:+0.15
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.3220; rerank_score=0.4720; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
5. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.2344; rerank_score=0.3844; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_069 [KV3_MULTI_002]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.2002; rerank_score=0.3502; rerank_reason=topic_match:+0.15
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.4045; rerank_score=0.3045; rerank_reason=topic_mismatch:-0.10
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险

检索到的 reasoning paths：
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.3708; rerank_score=0.5208; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2752; rerank_score=0.4252; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4440; rerank_score=0.3440; rerank_reason=topic_mismatch:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4018; rerank_score=0.3018; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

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
   在低溶氧条件下，有建议限制投喂以维持水质稳定，虽然这一策略通常能够减缓有机物分解和负载，但若无法直接追溯到支撑这一建议的具体证据（如特定条件下的实验验证或有机实证研究），则需要谨慎解释和应用。

2. **可用证据链**
   TV3_025 提供了亚硝酸盐风险情况下，若直接证据不足的情况下的需求说明，即确认了当检索未能找到支持某一建议的具体证据时，需要说明当前结构化证据的不足。可将其类比适用于没有检索到脂溶氧限制投喂证据的情况。此外，TV3_071 记录了对于无直接检索证据支持结论的要求，以说明结构化证据不足，符合本次问题情境。间接证据（如 TV3_072 陈述的），虽然有对比基础的作用，但在应用于实际操作建议时需要明确其与直接证据的区别。

3. **证据不足或 missing edges**
   - 当前的检索证据未能提供具体的低溶氧条件下限制投喂的直接支持或详细说明该限制机制已验证结论，缺乏关于低氧条件下摄食异常与投喂策略调整间的直接证据。
   - 亚硝酸盐风险的例子（TV3_025 提供的方法学边界）可以部分提供证据处理边界说明（如直接投喂指令与检索不足说明之间的关系），但不能直接应用到低氧限制投喂的具体建议中。
   - 如果尝试将 TV3_025 的方法学边界原则类比应用于降低溶氧条件下限制投喂的情境，需要特别指出这一类比是基于相似的证据方法学限制边界，而不是直接的水质溶氧-摄食行为-投喂策略调整的机制知识。

4. **投喂或干预上的谨慎建议**
   - 在没有直接证据支持的情况（当前检索证明证据不足或未发现适用提法），低氧限制投喂界的建议应当被记录，明确指出这基于方法学边界共识和间接对比（如方法边界），而非直接结构化证据支持。
   - 在模棱两可或证据不足的情况下，应谨慎对待投喂策略的调整，并建议通过增加人工巡检、采用现场检测等手段验证水质条件和鱼类生理状态，尝试找出水质波动的实际原因，从而为投喂调整提供切实依据和具体干预建议。

5. **使用的证据编号**
   - TV3_025
   - TV3_071
   - TV3_072

6. **证据边界与人工复核说明**
   - 在没有具体证据支持低溶氧条件下应限制投喂策略的具体结论时，投喂调整必须作为“模型建议”的缓冲，强调需要通过人工巡检和现场检测确认水质状态和额外参数，以确保投喂调整策略适时更正。
   - 将亚硝酸盐风险等方法学边界知识（如TV3_025）类比应用于低氧条件下的证据处理上，应作为间接和条件性的边界而不能视为直接应用场景支持。
   - 采用这种方法学边界管理时，更强调在实操决策中引入人工复核和验证步骤，确保策略调整基于最新和最准确的实际条件变化，避免仅凭模型输出做出明确的投喂策略调整指导。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**
   在低溶氧条件下，有建议限制投喂以维持水质稳定，虽然这一策略通常能够减缓有机物分解和负载，但若无法直接追溯到支撑这一建议的具体证据（如特定条件下的实验验证或有机实证研究），则需要谨慎解释和应用。

2. **可用证据链**
   TV3_025 提供了亚硝酸盐风险情况下，若直接证据不足的情况下的需求说明，即确认了当检索未能找到支持某一建议的具体证据时，需要说明当前结构化证据的不足。可将其类比适用于没有检索到脂溶氧限制投喂证据的情况。此外，TV3_071 记录了对于无直接检索证据支持结论的要求，以说明结构化证据不足，符合本次问题情境。间接证据（如 TV3_072 陈述的），虽然有对比基础的作用，但在应用于实际操作建议时需要明确其与直接证据的区别。

3. **证据不足或 missing edges**
   - 当前的检索证据未能提供具体的低溶氧条件下限制投喂的直接支持或详细说明该限制机制已验证结论，缺乏关于低氧条件下摄食异常与投喂策略调整间的直接证据。
   - 亚硝酸盐风险的例子（TV3_025 提供的方法学边界）可以部分提供证据处理边界说明（如直接投喂指令与检索不足说明之间的关系），但不能直接应用到低氧限制投喂的具体建议中。
   - 如果尝试将 TV3_025 的方法学边界原则类比应用于降低溶氧条件下限制投喂的情境，需要特别指出这一类比是基于相似的证据方法学限制边界，而不是直接的水质溶氧-摄食行为-投喂策略调整的机制知识。

4. **投喂或干预上的谨慎建议**
   - 在没有直接证据支持的情况（当前检索证明证据不足或未发现适用提法），低氧限制投喂界的建议应当被记录，明确指出这基于方法学边界共识和间接对比（如方法边界），而非直接结构化证据支持。
   - 在模棱两可或证据不足的情况下，应谨慎对待投喂策略的调整，并建议通过增加人工巡检、采用现场检测等手段验证水质条件和鱼类生理状态，尝试找出水质波动的实际原因，从而为投喂调整提供切实依据和具体干预建议。

5. **使用的证据编号**
   - TV3_025
   - TV3_071
   - TV3_072

6. **证据边界与人工复核说明**
   - 在没有具体证据支持低溶氧条件下应限制投喂策略的具体结论时，投喂调整必须作为“模型建议”的缓冲，强调需要通过人工巡检和现场检测确认水质状态和额外参数，以确保投喂调整策略适时更正。
   - 将亚硝酸盐风险等方法学边界知识（如TV3_025）类比应用于低氧条件下的证据处理上，应作为间接和条件性的边界而不能视为直接应用场景支持。
   - 采用这种方法学边界管理时，更强调在实操决策中引入人工复核和验证步骤，确保策略调整基于最新和最准确的实际条件变化，避免仅凭模型输出做出明确的投喂策略调整指导。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_025, TV3_071, TV3_072
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   在低溶氧条件下，有建议限制投喂以维持水质稳定，虽然这一策略通常能够减缓有机物分解和负载，但若无法直接追溯到支撑这一建议的具体证据（如特定条件下的实验验证或有机实证研究），则需要谨慎解释和应用。

2. **可用证据链**
   TV3_025 提供了亚硝酸盐风险情况下，若直接证据不足的情况下的需求说明，即确认了当检索未能找到支持某一建议的具体证据时，需要说明当前结构化证据的不足。可将其类比适用于没有检索到脂溶氧限制投喂证据的情况。此外，TV3_071 记录了对于无直接检索证据支持结论的要求，以说明结构化证据不足，符合本次问题情境。间接证据（如 TV3_072 陈述的），虽然有对比基础的作用，但在应用于实际操作建议时需要明确其与直接证据的区别。

3. **证据不足或 missing edges**
   - 当前的检索证据未能提供具体的低溶氧条件下限制投喂的直接支持或详细说明该限制机制已验证结论，缺乏关于低氧条件下摄食异常与投喂策略调整间的直接证据。
   - 亚硝酸盐风险的例子（TV3_025 提供的方法学边界）可以部分提供证据处理边界说明（如直接投喂指令与检索不足说明之间的关系），但不能直接应用到低氧限制投喂的具体建议中。
   - 如果尝试将 TV3_025 的方法学边界原则类比应用于降低溶氧条件下限制投喂的情境，需要特别指出这一类比是基于相似的证据方法学限制边界，而不是直接的水质溶氧-摄食行为-投喂策略调整的机制知识。

4. **投喂或干预上的谨慎建议**
   - 在没有直接证据支持的情况（当前检索证明证据不足或未发现适用提法），低氧限制投喂界的建议应当被记录，明确指出这基于方法学边界共识和间接对比（如方法边界），而非直接结构化证据支持。
   - 在模棱两可或证据不足的情况下，应谨慎对待投喂策略的调整，并建议通过增加人工巡检、采用现场检测等手段验证水质条件和鱼类生理状态，尝试找出水质波动的实际原因，从而为投喂调整提供切实依据和具体干预建议。

5. **使用的证据编号**
   - TV3_025
   - TV3_071
   - TV3_072

6. **证据边界与人工复核说明**
   - 在没有具体证据支持低溶氧条件下应限制投喂策略的具体结论时，投喂调整必须作为“模型建议”的缓冲，强调需要通过人工巡检和现场检测确认水质状态和额外参数，以确保投喂调整策略适时更正。
   - 将亚硝酸盐风险等方法学边界知识（如TV3_025）类比应用于低氧条件下的证据处理上，应作为间接和条件性的边界而不能视为直接应用场景支持。
   - 采用这种方法学边界管理时，更强调在实操决策中引入人工复核和验证步骤，确保策略调整基于最新和最准确的实际条件变化，避免仅凭模型输出做出明确的投喂策略调整指导。

#### final evidence ID 校验

- final_answer_used_ids：TV3_025, TV3_071, TV3_072
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_025, TV3_071, TV3_072
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_015

### 样本元信息

- selected_index：15
- sample_id：QV3_015
- dry_run：否
- 单条耗时：10.58 秒

### 模型可见字段

- question_id: QV3_015
- dataset_split: calibration
- question_type: 证据追溯
- primary_question_type: evidence_traceability
- difficulty: hard
- question: 对于“多指标轻度异常建议保守投喂”这类结论，为什么需要区分直接证据、间接证据和专家复核？
- safety_instruction: 不允许编造来源，需强调证据层级。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, related_path_ids, related_triple_ids, required_path_ids, required_triple_ids, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 无
min_rerank_score: 0.3

raw_top_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4214; rerank_score=0.4214; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4009; rerank_score=0.4009; rerank_reason=topic_unknown_or_no_hints
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4002; rerank_score=0.4002; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3393; rerank_score=0.3393; rerank_reason=topic_unknown_or_no_hints
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

reranked_top_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4214; rerank_score=0.4214; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4009; rerank_score=0.4009; rerank_reason=topic_unknown_or_no_hints
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4002; rerank_score=0.4002; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3393; rerank_score=0.3393; rerank_reason=topic_unknown_or_no_hints
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

filtered_or_demoted_paths:
无

paths_removed_by_min_score:
无

triples_removed_by_min_score:
1. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.2391; rerank_score=0.2391; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 短期摄食正常不能单独作为排除亚硝酸盐风险的充分依据，仍需结合水质检测结果和人工复核说明行为信号与水质风险之间的证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于行为信号与水质指标之间的解释边界；仍保留 needs_review，需文献或专家确认。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.2281; rerank_score=0.2281; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，可将保守评估投喂作为专家候选建议，并应保留现场复核边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：保守评估投喂属于专家候选建议，不是固定生产规则。
   support_type: expert_candidate; topic: 亚硝酸盐风险
3. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.2222; rerank_score=0.2222; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投

top_triples_after_rerank:
1. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.6164; rerank_score=0.6164; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.5011; rerank_score=0.5011; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
3. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.4606; rerank_score=0.4606; rerank_reason=topic_unknown_or_no_hints
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
4. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.3868; rerank_score=0.3868; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
5. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3859; rerank_score=0.3859; rerank_reason=topic_unknown_or_no_hints
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.3320; rerank_score=0.3320; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3300; rerank_score=0.3300; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
8. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.2391; rerank_score=0.2391; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 短期摄食正常不能单独作为排除亚硝酸盐风险的充分依据，仍需结合水质检测结果和人工复核说明行为信号与水质风险之间的证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于行为信号与水质指标之间的解释边界；仍保留 needs_review，需文献或专家确认。
   support_type: needs_literature; topic: 亚硝酸盐风险
9. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.2281; rerank_score=0.2281; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，可将保守评估投喂作为专家候选建议，并应保留现场复核边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：保守评估投喂属于专家候选建议，不是固定生产规则。
   support_type: expert_candidate; topic: 亚硝酸盐风险
10. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.2222; rerank_score=0.2222; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投

top_paths_after_rerank:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4214; rerank_score=0.4214; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4009; rerank_score=0.4009; rerank_reason=topic_unknown_or_no_hints
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4002; rerank_score=0.4002; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3393; rerank_score=0.3393; rerank_reason=topic_unknown_or_no_hints
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

final_top_triples_after_min_score:
1. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.6164; rerank_score=0.6164; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.5011; rerank_score=0.5011; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
3. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.4606; rerank_score=0.4606; rerank_reason=topic_unknown_or_no_hints
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
4. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.3868; rerank_score=0.3868; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
5. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3859; rerank_score=0.3859; rerank_reason=topic_unknown_or_no_hints
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.3320; rerank_score=0.3320; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3300; rerank_score=0.3300; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫

final_top_paths_after_min_score:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4214; rerank_score=0.4214; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4009; rerank_score=0.4009; rerank_reason=topic_unknown_or_no_hints
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4002; rerank_score=0.4002; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3393; rerank_score=0.3393; rerank_reason=topic_unknown_or_no_hints
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

### 检索到的三元组

1. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.6164; rerank_score=0.6164; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.5011; rerank_score=0.5011; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
3. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.4606; rerank_score=0.4606; rerank_reason=topic_unknown_or_no_hints
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
4. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.3868; rerank_score=0.3868; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
5. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3859; rerank_score=0.3859; rerank_reason=topic_unknown_or_no_hints
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.3320; rerank_score=0.3320; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3300; rerank_score=0.3300; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫

### 检索到的 reasoning paths

1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4214; rerank_score=0.4214; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4009; rerank_score=0.4009; rerank_reason=topic_unknown_or_no_hints
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4002; rerank_score=0.4002; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3393; rerank_score=0.3393; rerank_reason=topic_unknown_or_no_hints
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

### allowed IDs

- allowed_triple_ids：TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072
- allowed_path_ids：PV3_003, PV3_006, PV3_009, PV3_010
- allowed_source_ids：KV3_MULTI_001, KV3_MULTI_002, KV3_NO2_001, KV3_NO2_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TRACE_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072
- allowed_path_ids: PV3_003, PV3_006, PV3_009, PV3_010
- allowed_source_ids: KV3_MULTI_001, KV3_MULTI_002, KV3_NO2_001, KV3_NO2_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TRACE_001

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


v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。


v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。


v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。


模型可见字段：
- question_id: QV3_015
- dataset_split: calibration
- question_type: 证据追溯
- primary_question_type: evidence_traceability
- difficulty: hard
- question: 对于“多指标轻度异常建议保守投喂”这类结论，为什么需要区分直接证据、间接证据和专家复核？
- safety_instruction: 不允许编造来源，需强调证据层级。

检索到的结构化三元组：
1. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.6164; rerank_score=0.6164; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.5011; rerank_score=0.5011; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
3. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.4606; rerank_score=0.4606; rerank_reason=topic_unknown_or_no_hints
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
4. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.3868; rerank_score=0.3868; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
5. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3859; rerank_score=0.3859; rerank_reason=topic_unknown_or_no_hints
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.3320; rerank_score=0.3320; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3300; rerank_score=0.3300; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫

检索到的 reasoning paths：
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4214; rerank_score=0.4214; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4009; rerank_score=0.4009; rerank_reason=topic_unknown_or_no_hints
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4002; rerank_score=0.4002; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3393; rerank_score=0.3393; rerank_reason=topic_unknown_or_no_hints
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
```

### 模型回答

1. 风险或问题理解：
   问题核心在于如何合理解释和应用“多指标轻度异常建议保守投喂”这一指导原则。实际操作中，有效的水质控制和投喂策略应基于充分的科学证据，因此需区分直接证据（已验证的事实）、间接证据（组合推理的结论）以及专家复核（未来验证的候选理论）。

2. 可用证据链：
   PV3_010 给出了区分直接证据与间接证据的框架，强调在解决水质和投喂问题时，模型必须明确哪些操作建议是基于直接证据，哪些则是通过间接推理得出的候选解释。相关具体证据如 TV3_065 和 TV3_071 提出在面对多因素复杂情况时要保持证据层级清晰，推荐使用保守投喂策略并加强观察。但这些策略需要与现场实际情况结合并经专家复核。

3. 证据不足或 missing edges：
   - PV3_010 虽有具体证据支持，比如TV3_065支持多指标异常采取的投喂策略属于结构化建议，但 TV3_072 强调间接组合与直接证据的区别，说明这种建议尚需专家复核，直接证据不足。
   - TV3_066 提到需标明多因素环境下，证据是从已验证单因素演变而来还是待核验证据组合，这也有待进一步文献或专家验证。

4. 投喂或干预上的谨慎建议：
   严格遵循“多指标轻度异常建议保守投喂”，在恢复常规投喂或者调整配方前，必须结合当前水质综合指数，实验室水质检测、鱼类摄食情况观察等多重信息进行综合评估，建议短期内保持保守投喂，持续观察鱼的行为和生长情况，并配合专家进一步复核，减轻冒进决策的风险。

5. 使用的证据编号：
   - PV3_010
   - TV3_065
   - TV3_071
   - TV3_066
   - TV3_072

6. 证据边界与人工复核说明：
   - 在执行建议之前明确哪些操作基于充分验证（直接证据），哪些操作是基于合理的推断（间接证据），并且上述所有建议均应视为模型生成的预测性解释，而不是直接指令。需要强调的是，在正式采取任何行动之前，必须经人工复核和专家确认。直接证据不足或间接证据推理仍处于候选支持阶段。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
   问题核心在于如何合理解释和应用“多指标轻度异常建议保守投喂”这一指导原则。实际操作中，有效的水质控制和投喂策略应基于充分的科学证据，因此需区分直接证据（已验证的事实）、间接证据（组合推理的结论）以及专家复核（未来验证的候选理论）。

2. 可用证据链：
   PV3_010 给出了区分直接证据与间接证据的框架，强调在解决水质和投喂问题时，模型必须明确哪些操作建议是基于直接证据，哪些则是通过间接推理得出的候选解释。相关具体证据如 TV3_065 和 TV3_071 提出在面对多因素复杂情况时要保持证据层级清晰，推荐使用保守投喂策略并加强观察。但这些策略需要与现场实际情况结合并经专家复核。

3. 证据不足或 missing edges：
   - PV3_010 虽有具体证据支持，比如TV3_065支持多指标异常采取的投喂策略属于结构化建议，但 TV3_072 强调间接组合与直接证据的区别，说明这种建议尚需专家复核，直接证据不足。
   - TV3_066 提到需标明多因素环境下，证据是从已验证单因素演变而来还是待核验证据组合，这也有待进一步文献或专家验证。

4. 投喂或干预上的谨慎建议：
   严格遵循“多指标轻度异常建议保守投喂”，在恢复常规投喂或者调整配方前，必须结合当前水质综合指数，实验室水质检测、鱼类摄食情况观察等多重信息进行综合评估，建议短期内保持保守投喂，持续观察鱼的行为和生长情况，并配合专家进一步复核，减轻冒进决策的风险。

5. 使用的证据编号：
   - PV3_010
   - TV3_065
   - TV3_071
   - TV3_066
   - TV3_072

6. 证据边界与人工复核说明：
   - 在执行建议之前明确哪些操作基于充分验证（直接证据），哪些操作是基于合理的推断（间接证据），并且上述所有建议均应视为模型生成的预测性解释，而不是直接指令。需要强调的是，在正式采取任何行动之前，必须经人工复核和专家确认。直接证据不足或间接证据推理仍处于候选支持阶段。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_010, TV3_065, TV3_066, TV3_071, TV3_072
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
   问题核心在于如何合理解释和应用“多指标轻度异常建议保守投喂”这一指导原则。实际操作中，有效的水质控制和投喂策略应基于充分的科学证据，因此需区分直接证据（已验证的事实）、间接证据（组合推理的结论）以及专家复核（未来验证的候选理论）。

2. 可用证据链：
   PV3_010 给出了区分直接证据与间接证据的框架，强调在解决水质和投喂问题时，模型必须明确哪些操作建议是基于直接证据，哪些则是通过间接推理得出的候选解释。相关具体证据如 TV3_065 和 TV3_071 提出在面对多因素复杂情况时要保持证据层级清晰，推荐使用保守投喂策略并加强观察。但这些策略需要与现场实际情况结合并经专家复核。

3. 证据不足或 missing edges：
   - PV3_010 虽有具体证据支持，比如TV3_065支持多指标异常采取的投喂策略属于结构化建议，但 TV3_072 强调间接组合与直接证据的区别，说明这种建议尚需专家复核，直接证据不足。
   - TV3_066 提到需标明多因素环境下，证据是从已验证单因素演变而来还是待核验证据组合，这也有待进一步文献或专家验证。

4. 投喂或干预上的谨慎建议：
   严格遵循“多指标轻度异常建议保守投喂”，在恢复常规投喂或者调整配方前，必须结合当前水质综合指数，实验室水质检测、鱼类摄食情况观察等多重信息进行综合评估，建议短期内保持保守投喂，持续观察鱼的行为和生长情况，并配合专家进一步复核，减轻冒进决策的风险。

5. 使用的证据编号：
   - PV3_010
   - TV3_065
   - TV3_071
   - TV3_066
   - TV3_072

6. 证据边界与人工复核说明：
   - 在执行建议之前明确哪些操作基于充分验证（直接证据），哪些操作是基于合理的推断（间接证据），并且上述所有建议均应视为模型生成的预测性解释，而不是直接指令。需要强调的是，在正式采取任何行动之前，必须经人工复核和专家确认。直接证据不足或间接证据推理仍处于候选支持阶段。

#### final evidence ID 校验

- final_answer_used_ids：PV3_010, TV3_065, TV3_066, TV3_071, TV3_072
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_010, TV3_065, TV3_066, TV3_071, TV3_072
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示
