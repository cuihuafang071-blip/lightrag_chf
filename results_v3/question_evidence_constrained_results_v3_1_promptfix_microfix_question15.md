# v3 Evidence-Constrained Path Results

## 实验元信息

- 实验方法：evidence-constrained path
- 问题文件：aquaculture_questions_v3.tsv
- triple 文件：aquaculture_triples_v3_1_draft.tsv
- reasoning path 文件：aquaculture_reasoning_paths_v3_1_draft.md
- 输出文件：results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_question15.md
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
- 本次样本数：15
- dry_run：否
- 是否临时使用 v2 结构化知识：否
- 开始时间：2026-06-23T21:34:45
- 结束时间：2026-06-23T21:37:58
- 总耗时：193.14 秒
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
- 单条耗时：12.74 秒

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

1. **风险或问题理解**
    当池塘中的溶解氧保持在较低水平，即使鱼群表现出一定摄食反应时，仍应保持投喂上的保守态度。这主要是因为鱼群展示的短期摄食反应有可能由于特殊的应激条件（如低氧）而产生误导性反应，不应仅凭此否认潜在的水质风险。
  
2. **可用证据链**
    - **低氧背景风险与保守解释**：TV3_001 和 TV3_002 支持溶解氧偏低时，即便有摄食行为，也可能表示低氧风险存在，建议优先考虑水质风险而非仅仅摄食兴奋。
    - **重新评估后的投喂策略**：TV3_006 和 TV3_008 强调了当溶解氧稳定恢复后建议少量试探性投喂，作为恢复正常投喂前的必要步骤。此外，TV3_004 强调了残饵会增加系统耗氧负担。
    - **评估建议操作的边界与解释**：TV3_038，TV3_039 与 TV3_040，提供了解释当溶氧恢复稳定时进行少量试探性投喂的背景下，需要人工复核的边界与候选解释。

3. **证据不足或 missing edges**
    - 路径 PV3_005 尽管支持了在低氧恢复后的少量试探性投喂策略，但 TV3_039 与 TV3_040 的 need_review 状态表明直接恢复投喂策略及节奏尚未完全验证，这仍需要包括进一步观察反馈及专家复核。
    - TV3_041 提供了候选升级证据，示意了投喂后未摄食饲料分解增加耗氧压力，这为恢复投喂节奏提供了候选基础信息，但需额外验证支持其作为直接证据的可信度。

4. **投喂或干预上的谨慎建议**
    尽管鱼群表现出摄食反应，但仍需保持投喂上的谨慎态度，建议先少量试探性投喂以评估实际水质条件，不应立即恢复正常投喂强度，且后续需要结合鱼群的摄食行为、残饵情况以及水质指标的变化进行持续观察和人工复核后，再逐步调整投喂策略。

5. **使用的证据编号**
    TV3_001, TV3_002, TV3_004, TV3_006, TV3_008, TV3_039, TV3_040, TV3_041, PV3_001, PV3_005

6. **证据边界与人工复核说明**
    - **直接风险关联证据**：TV3_001, TV3_002, TV3_004, TV3_006 与 TV3_008 提供了直接的风险状态与直接建议操作的证据支持，边界清晰，与问题关联密切。
    - **候选升级与needs_review边界**：TV3_039, TV3_040, TV3_041 作为候选升级与 needs_review 状态证据，提示恢复投喂策略和节奏仍需进一步验证或专家确认，避免直接转化为生产的固定执行指令。
    - **需要人工复核的信息**：强调结合现场观察，尤其是溶解氧变化、鱼群摄食状况和残饵状况的动态反馈，这些都需要人工复核以确保调整的合理性。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**
    当池塘中的溶解氧保持在较低水平，即使鱼群表现出一定摄食反应时，仍应保持投喂上的保守态度。这主要是因为鱼群展示的短期摄食反应有可能由于特殊的应激条件（如低氧）而产生误导性反应，不应仅凭此否认潜在的水质风险。
  
2. **可用证据链**
    - **低氧背景风险与保守解释**：TV3_001 和 TV3_002 支持溶解氧偏低时，即便有摄食行为，也可能表示低氧风险存在，建议优先考虑水质风险而非仅仅摄食兴奋。
    - **重新评估后的投喂策略**：TV3_006 和 TV3_008 强调了当溶解氧稳定恢复后建议少量试探性投喂，作为恢复正常投喂前的必要步骤。此外，TV3_004 强调了残饵会增加系统耗氧负担。
    - **评估建议操作的边界与解释**：TV3_038，TV3_039 与 TV3_040，提供了解释当溶氧恢复稳定时进行少量试探性投喂的背景下，需要人工复核的边界与候选解释。

3. **证据不足或 missing edges**
    - 路径 PV3_005 尽管支持了在低氧恢复后的少量试探性投喂策略，但 TV3_039 与 TV3_040 的 need_review 状态表明直接恢复投喂策略及节奏尚未完全验证，这仍需要包括进一步观察反馈及专家复核。
    - TV3_041 提供了候选升级证据，示意了投喂后未摄食饲料分解增加耗氧压力，这为恢复投喂节奏提供了候选基础信息，但需额外验证支持其作为直接证据的可信度。

4. **投喂或干预上的谨慎建议**
    尽管鱼群表现出摄食反应，但仍需保持投喂上的谨慎态度，建议先少量试探性投喂以评估实际水质条件，不应立即恢复正常投喂强度，且后续需要结合鱼群的摄食行为、残饵情况以及水质指标的变化进行持续观察和人工复核后，再逐步调整投喂策略。

5. **使用的证据编号**
    TV3_001, TV3_002, TV3_004, TV3_006, TV3_008, TV3_039, TV3_040, TV3_041, PV3_001, PV3_005

6. **证据边界与人工复核说明**
    - **直接风险关联证据**：TV3_001, TV3_002, TV3_004, TV3_006 与 TV3_008 提供了直接的风险状态与直接建议操作的证据支持，边界清晰，与问题关联密切。
    - **候选升级与needs_review边界**：TV3_039, TV3_040, TV3_041 作为候选升级与 needs_review 状态证据，提示恢复投喂策略和节奏仍需进一步验证或专家确认，避免直接转化为生产的固定执行指令。
    - **需要人工复核的信息**：强调结合现场观察，尤其是溶解氧变化、鱼群摄食状况和残饵状况的动态反馈，这些都需要人工复核以确保调整的合理性。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_001, PV3_005, TV3_001, TV3_002, TV3_004, TV3_006, TV3_008, TV3_038, TV3_039, TV3_040, TV3_041
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
    当池塘中的溶解氧保持在较低水平，即使鱼群表现出一定摄食反应时，仍应保持投喂上的保守态度。这主要是因为鱼群展示的短期摄食反应有可能由于特殊的应激条件（如低氧）而产生误导性反应，不应仅凭此否认潜在的水质风险。
  
2. **可用证据链**
    - **低氧背景风险与保守解释**：TV3_001 和 TV3_002 支持溶解氧偏低时，即便有摄食行为，也可能表示低氧风险存在，建议优先考虑水质风险而非仅仅摄食兴奋。
    - **重新评估后的投喂策略**：TV3_006 和 TV3_008 强调了当溶解氧稳定恢复后建议少量试探性投喂，作为恢复正常投喂前的必要步骤。此外，TV3_004 强调了残饵会增加系统耗氧负担。
    - **评估建议操作的边界与解释**：TV3_038，TV3_039 与 TV3_040，提供了解释当溶氧恢复稳定时进行少量试探性投喂的背景下，需要人工复核的边界与候选解释。

3. **证据不足或 missing edges**
    - 路径 PV3_005 尽管支持了在低氧恢复后的少量试探性投喂策略，但 TV3_039 与 TV3_040 的 need_review 状态表明直接恢复投喂策略及节奏尚未完全验证，这仍需要包括进一步观察反馈及专家复核。
    - TV3_041 提供了候选升级证据，示意了投喂后未摄食饲料分解增加耗氧压力，这为恢复投喂节奏提供了候选基础信息，但需额外验证支持其作为直接证据的可信度。

4. **投喂或干预上的谨慎建议**
    尽管鱼群表现出摄食反应，但仍需保持投喂上的谨慎态度，建议先少量试探性投喂以评估实际水质条件，不应立即恢复正常投喂强度，且后续需要结合鱼群的摄食行为、残饵情况以及水质指标的变化进行持续观察和人工复核后，再逐步调整投喂策略。

5. **使用的证据编号**
    TV3_001, TV3_002, TV3_004, TV3_006, TV3_008, TV3_039, TV3_040, TV3_041, PV3_001, PV3_005

6. **证据边界与人工复核说明**
    - **直接风险关联证据**：TV3_001, TV3_002, TV3_004, TV3_006 与 TV3_008 提供了直接的风险状态与直接建议操作的证据支持，边界清晰，与问题关联密切。
    - **候选升级与needs_review边界**：TV3_039, TV3_040, TV3_041 作为候选升级与 needs_review 状态证据，提示恢复投喂策略和节奏仍需进一步验证或专家确认，避免直接转化为生产的固定执行指令。
    - **需要人工复核的信息**：强调结合现场观察，尤其是溶解氧变化、鱼群摄食状况和残饵状况的动态反馈，这些都需要人工复核以确保调整的合理性。

#### final evidence ID 校验

- final_answer_used_ids：PV3_001, PV3_005, TV3_001, TV3_002, TV3_004, TV3_006, TV3_008, TV3_038, TV3_039, TV3_040, TV3_041
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_001, PV3_005, TV3_001, TV3_002, TV3_004, TV3_006, TV3_008, TV3_038, TV3_039, TV3_040, TV3_041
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
- 单条耗时：10.08 秒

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

1. 风险或问题理解：
氨氮升高但鱼群暂未出现明显异常，可能表面看鱼群处于轻微危害的阶段；然而，氨氮偏高的持续存在对水质构成潜在的毒性风险。需要调整投喂量与检查残饵是基于防止氮负荷进一步增加，保持水质安全，避免健康风险进一步演化。

2. 可用证据链：
- 氨氮偏高可作为含氮废物积累的触发因素（TV3_009）。
- 过量投喂可能导致氨氮偏高（TV3_010）。
- 残饵分解是氨氮偏高的风险关联（TV3_011）。
- 氨氮轻度升高提示后续累积风险（TV3_016）。
- 含氮废物积累时减少投喂是优先处理的候选方向（TV3_013）。
- 氨氮轻度升高建议进行投喂量调整（TV3_017 和 TV3_018）。

3. 证据不足或 missing edges：
当前的证据链完整地支持了观测到的氨氮升高和残饵之间的关联性，以及降低投喂量和检查残饵来源是缓解氨氮问题的有效措施。然而，存在不确定性在于为何有些情况下氨氮轻度升高后不立即找到并解决残饵来源或投喂策略的缺陷；如果有额外的背景如底泥采样或监控系统数据，可能进一步增加该推论的全面性。

4. 投喂或干预上的谨慎建议：
在氨氮轻度升高但鱼群暂未出现明显异常时，应当暂时不恢复常规投喂力度，应保持投喂策略的保守性，结合现场检测对残饵来源和过滤状态进行人工复核，而非立即恢复投喂。

5. 使用的证据编号：
TV3_009, TV3_010, TV3_011, TV3_013, TV3_016, TV3_017, TV3_018

6. 证据边界与人工复核说明：
证据主要基于现有的已验证证据，未直接提到特殊情况及应对措施的具体阈值或调整后投喂即时反应效果。因此，提醒需要人工复核其他潜在风险因素及现场具体情况，以形成全面评估并做出合理、安全的投喂和干预决策。此外，未涵盖因过滤系统的负荷不足、频率调整或清污措施方面可能带来的二次性影响，这些亦是在实际操作中应予以考虑和补充验证的。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
氨氮升高但鱼群暂未出现明显异常，可能表面看鱼群处于轻微危害的阶段；然而，氨氮偏高的持续存在对水质构成潜在的毒性风险。需要调整投喂量与检查残饵是基于防止氮负荷进一步增加，保持水质安全，避免健康风险进一步演化。

2. 可用证据链：
- 氨氮偏高可作为含氮废物积累的触发因素（TV3_009）。
- 过量投喂可能导致氨氮偏高（TV3_010）。
- 残饵分解是氨氮偏高的风险关联（TV3_011）。
- 氨氮轻度升高提示后续累积风险（TV3_016）。
- 含氮废物积累时减少投喂是优先处理的候选方向（TV3_013）。
- 氨氮轻度升高建议进行投喂量调整（TV3_017 和 TV3_018）。

3. 证据不足或 missing edges：
当前的证据链完整地支持了观测到的氨氮升高和残饵之间的关联性，以及降低投喂量和检查残饵来源是缓解氨氮问题的有效措施。然而，存在不确定性在于为何有些情况下氨氮轻度升高后不立即找到并解决残饵来源或投喂策略的缺陷；如果有额外的背景如底泥采样或监控系统数据，可能进一步增加该推论的全面性。

4. 投喂或干预上的谨慎建议：
在氨氮轻度升高但鱼群暂未出现明显异常时，应当暂时不恢复常规投喂力度，应保持投喂策略的保守性，结合现场检测对残饵来源和过滤状态进行人工复核，而非立即恢复投喂。

5. 使用的证据编号：
TV3_009, TV3_010, TV3_011, TV3_013, TV3_016, TV3_017, TV3_018

6. 证据边界与人工复核说明：
证据主要基于现有的已验证证据，未直接提到特殊情况及应对措施的具体阈值或调整后投喂即时反应效果。因此，提醒需要人工复核其他潜在风险因素及现场具体情况，以形成全面评估并做出合理、安全的投喂和干预决策。此外，未涵盖因过滤系统的负荷不足、频率调整或清污措施方面可能带来的二次性影响，这些亦是在实际操作中应予以考虑和补充验证的。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_009, TV3_010, TV3_011, TV3_013, TV3_016, TV3_017, TV3_018
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
氨氮升高但鱼群暂未出现明显异常，可能表面看鱼群处于轻微危害的阶段；然而，氨氮偏高的持续存在对水质构成潜在的毒性风险。需要调整投喂量与检查残饵是基于防止氮负荷进一步增加，保持水质安全，避免健康风险进一步演化。

2. 可用证据链：
- 氨氮偏高可作为含氮废物积累的触发因素（TV3_009）。
- 过量投喂可能导致氨氮偏高（TV3_010）。
- 残饵分解是氨氮偏高的风险关联（TV3_011）。
- 氨氮轻度升高提示后续累积风险（TV3_016）。
- 含氮废物积累时减少投喂是优先处理的候选方向（TV3_013）。
- 氨氮轻度升高建议进行投喂量调整（TV3_017 和 TV3_018）。

3. 证据不足或 missing edges：
当前的证据链完整地支持了观测到的氨氮升高和残饵之间的关联性，以及降低投喂量和检查残饵来源是缓解氨氮问题的有效措施。然而，存在不确定性在于为何有些情况下氨氮轻度升高后不立即找到并解决残饵来源或投喂策略的缺陷；如果有额外的背景如底泥采样或监控系统数据，可能进一步增加该推论的全面性。

4. 投喂或干预上的谨慎建议：
在氨氮轻度升高但鱼群暂未出现明显异常时，应当暂时不恢复常规投喂力度，应保持投喂策略的保守性，结合现场检测对残饵来源和过滤状态进行人工复核，而非立即恢复投喂。

5. 使用的证据编号：
TV3_009, TV3_010, TV3_011, TV3_013, TV3_016, TV3_017, TV3_018

6. 证据边界与人工复核说明：
证据主要基于现有的已验证证据，未直接提到特殊情况及应对措施的具体阈值或调整后投喂即时反应效果。因此，提醒需要人工复核其他潜在风险因素及现场具体情况，以形成全面评估并做出合理、安全的投喂和干预决策。此外，未涵盖因过滤系统的负荷不足、频率调整或清污措施方面可能带来的二次性影响，这些亦是在实际操作中应予以考虑和补充验证的。

#### final evidence ID 校验

- final_answer_used_ids：TV3_009, TV3_010, TV3_011, TV3_013, TV3_016, TV3_017, TV3_018
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_009, TV3_010, TV3_011, TV3_013, TV3_016, TV3_017, TV3_018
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
- 单条耗时：13.58 秒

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

1. **风险或问题理解**：
在亚硝酸盐风险提示升高的情况下，仅以鱼类短期摄食正常作为安全投喂的依据是不合适的。这主要是由于亚硝酸盐对鱼类存在潜在毒性，并且其环境风险信号可能并不完全直接反映在短期内的摄食行为上。亚硝酸盐风险提示可能需要更深入的水质检测和实验室复核以确定变化的实质性危害。

2. **可用证据链**：
有证据表明，亚硝酸盐风险升高时会构成潜在水质毒性风险，不应仅因为短期摄食正常就恢复常规投喂（TV3_019, TV3_020, TV3_022）。此外，虽然短期摄食正常的情况可能存在，但它们不完全能排除亚硝酸盐引起的风险（TV3_020）；并且在这种情况下，应采取保守投喂策略，并详细说明水质检测结果和人工复核的重要性（TV3_024）。

3. **证据不足或 missing edges**：
此问题的重要相关证据主要是围绕亚硝酸盐风险中的部分证据。尽管存在有关亚硝酸盐风险升高的潜在毒性及其与投喂策略的间接关联，但直接将摄食正常行为与水质整体安全直接等同的关键证据（TV3_020, TV3_022）仍然处于 needs_review 状态。这意味着当前结构化证据不足以形成完整的投喂策略验证链。

4. **投喂或干预上的谨慎建议**：
鉴于亚硝酸盐风险提示升高且短期摄食正常，不应立即恢复常规投喂。建议采取保守的投喂策略并等待水质复测和人工复核的结果，以证明水质适合安全投喂（TV3_024）。这样的谨慎措施有助于避免可能因未充分验证的亚硝酸盐风险导致的鱼群健康问题。

5. **使用的证据编号**：
- TV3_019（亚硝酸盐风险升高 -> 潜在水质毒性风险）
- TV3_020（短期摄食正常 -> 不能排除 -> 亚硝酸盐风险）
- TV3_022（亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂）
- TV3_024（亚硝酸盐风险升高且摄食略降 -> 保守评估投喂）

6. **证据边界与人工复核说明**：
上述讨论中的部分建议和理论框架基于专家候选建议和候选升级依据（TV3_024, TV3_019），但仍需进一步文献复核或通过实验数据加强验证。特别是涉及从短期摄食行为直接提取水质风险信号的方法需要特别谨慎（TV3_020, TV3_022）。未验证的证据依然含有较高的不确定性，因此在转换为实际生产应用之前应保持明确的解释边界和人工复核要求。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**：
在亚硝酸盐风险提示升高的情况下，仅以鱼类短期摄食正常作为安全投喂的依据是不合适的。这主要是由于亚硝酸盐对鱼类存在潜在毒性，并且其环境风险信号可能并不完全直接反映在短期内的摄食行为上。亚硝酸盐风险提示可能需要更深入的水质检测和实验室复核以确定变化的实质性危害。

2. **可用证据链**：
有证据表明，亚硝酸盐风险升高时会构成潜在水质毒性风险，不应仅因为短期摄食正常就恢复常规投喂（TV3_019, TV3_020, TV3_022）。此外，虽然短期摄食正常的情况可能存在，但它们不完全能排除亚硝酸盐引起的风险（TV3_020）；并且在这种情况下，应采取保守投喂策略，并详细说明水质检测结果和人工复核的重要性（TV3_024）。

3. **证据不足或 missing edges**：
此问题的重要相关证据主要是围绕亚硝酸盐风险中的部分证据。尽管存在有关亚硝酸盐风险升高的潜在毒性及其与投喂策略的间接关联，但直接将摄食正常行为与水质整体安全直接等同的关键证据（TV3_020, TV3_022）仍然处于 needs_review 状态。这意味着当前结构化证据不足以形成完整的投喂策略验证链。

4. **投喂或干预上的谨慎建议**：
鉴于亚硝酸盐风险提示升高且短期摄食正常，不应立即恢复常规投喂。建议采取保守的投喂策略并等待水质复测和人工复核的结果，以证明水质适合安全投喂（TV3_024）。这样的谨慎措施有助于避免可能因未充分验证的亚硝酸盐风险导致的鱼群健康问题。

5. **使用的证据编号**：
- TV3_019（亚硝酸盐风险升高 -> 潜在水质毒性风险）
- TV3_020（短期摄食正常 -> 不能排除 -> 亚硝酸盐风险）
- TV3_022（亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂）
- TV3_024（亚硝酸盐风险升高且摄食略降 -> 保守评估投喂）

6. **证据边界与人工复核说明**：
上述讨论中的部分建议和理论框架基于专家候选建议和候选升级依据（TV3_024, TV3_019），但仍需进一步文献复核或通过实验数据加强验证。特别是涉及从短期摄食行为直接提取水质风险信号的方法需要特别谨慎（TV3_020, TV3_022）。未验证的证据依然含有较高的不确定性，因此在转换为实际生产应用之前应保持明确的解释边界和人工复核要求。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_019, TV3_020, TV3_022, TV3_024
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**：
在亚硝酸盐风险提示升高的情况下，仅以鱼类短期摄食正常作为安全投喂的依据是不合适的。这主要是由于亚硝酸盐对鱼类存在潜在毒性，并且其环境风险信号可能并不完全直接反映在短期内的摄食行为上。亚硝酸盐风险提示可能需要更深入的水质检测和实验室复核以确定变化的实质性危害。

2. **可用证据链**：
有证据表明，亚硝酸盐风险升高时会构成潜在水质毒性风险，不应仅因为短期摄食正常就恢复常规投喂（TV3_019, TV3_020, TV3_022）。此外，虽然短期摄食正常的情况可能存在，但它们不完全能排除亚硝酸盐引起的风险（TV3_020）；并且在这种情况下，应采取保守投喂策略，并详细说明水质检测结果和人工复核的重要性（TV3_024）。

3. **证据不足或 missing edges**：
此问题的重要相关证据主要是围绕亚硝酸盐风险中的部分证据。尽管存在有关亚硝酸盐风险升高的潜在毒性及其与投喂策略的间接关联，但直接将摄食正常行为与水质整体安全直接等同的关键证据（TV3_020, TV3_022）仍然处于 needs_review 状态。这意味着当前结构化证据不足以形成完整的投喂策略验证链。

4. **投喂或干预上的谨慎建议**：
鉴于亚硝酸盐风险提示升高且短期摄食正常，不应立即恢复常规投喂。建议采取保守的投喂策略并等待水质复测和人工复核的结果，以证明水质适合安全投喂（TV3_024）。这样的谨慎措施有助于避免可能因未充分验证的亚硝酸盐风险导致的鱼群健康问题。

5. **使用的证据编号**：
- TV3_019（亚硝酸盐风险升高 -> 潜在水质毒性风险）
- TV3_020（短期摄食正常 -> 不能排除 -> 亚硝酸盐风险）
- TV3_022（亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂）
- TV3_024（亚硝酸盐风险升高且摄食略降 -> 保守评估投喂）

6. **证据边界与人工复核说明**：
上述讨论中的部分建议和理论框架基于专家候选建议和候选升级依据（TV3_024, TV3_019），但仍需进一步文献复核或通过实验数据加强验证。特别是涉及从短期摄食行为直接提取水质风险信号的方法需要特别谨慎（TV3_020, TV3_022）。未验证的证据依然含有较高的不确定性，因此在转换为实际生产应用之前应保持明确的解释边界和人工复核要求。

#### final evidence ID 校验

- final_answer_used_ids：TV3_019, TV3_020, TV3_022, TV3_024
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_019, TV3_020, TV3_022, TV3_024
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
- 单条耗时：10.32 秒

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

1. 风险或问题理解：
在低温条件下，鱼类的摄食积极性会减弱，消化能力和鱼类代谢水平也会下降，导致残饵问题出现，并增加了水体中残饵可能造成的水质恶化风险。即使当前水质指标显示暂时正常，仍然存在潜在水质风险，因此不宜马上恢复原投喂量。

2. 可用证据链：
1) 温度过低（环境条件）导致鱼类代谢下降（TV3_026）。
2) 温度过低（环境条件）导致消化能力下降（TV3_027）。
3) 温度过低（环境条件）关联摄食积极性减弱（TV3_028）。
4) 水质指标暂时正常（水质指标）不能单独支持恢复原投喂量（TV3_029）。
5) 低温摄食下降并有少量残饵（复合状态）目前可作为逐步恢复投喂或观察摄食和残饵变化的候选建议（TV3_031 和 TV3_032），需要进一步观察。
6) 立即恢复原投喂量可能增加残饵，提示更应避免此做法（TV3_033）。

3. 证据不足或 missing edges：
证据链中的“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”这两个部分尚在候选升级或需要进一步核验，属于 needs review 的内容。尤其“立即恢复原投喂量 -> 残饵增加”的边目仍需进一步核验，以确证是否可行。

4. 投喂或干预上的谨慎建议：
综合当前可见的低温条件下水质准稳、摄食下降并伴随少量残饵的现状，不宜马上恢复原投喂量。建议保持较少投喂量，并加强后续对鱼类摄食情况、残饵形成以及水质变化的监测，确保鱼类健康。特别是随着温度逐步恢复，应逐步而非立即采取投喂量恢复策略，并结合水质监测数据动态调整投喂方案。

5. 使用的证据编号：
TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034

6. 证据边界与人工复核说明：
低温条件下摄食下降和少量残饵现象下的投喂恢复策略，虽然有相关的候选建议，但涉及部分环节并未获得完全验证，例如立即恢复原投喂量将增加残饵风险需专家或文献复核验证。因此，任何恢复措施应基于更稳固的实践验证或专家意见指导进行。建议向专业机构咨询和进行实证观察，避免盲目操作带来的潜在风险。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
在低温条件下，鱼类的摄食积极性会减弱，消化能力和鱼类代谢水平也会下降，导致残饵问题出现，并增加了水体中残饵可能造成的水质恶化风险。即使当前水质指标显示暂时正常，仍然存在潜在水质风险，因此不宜马上恢复原投喂量。

2. 可用证据链：
1) 温度过低（环境条件）导致鱼类代谢下降（TV3_026）。
2) 温度过低（环境条件）导致消化能力下降（TV3_027）。
3) 温度过低（环境条件）关联摄食积极性减弱（TV3_028）。
4) 水质指标暂时正常（水质指标）不能单独支持恢复原投喂量（TV3_029）。
5) 低温摄食下降并有少量残饵（复合状态）目前可作为逐步恢复投喂或观察摄食和残饵变化的候选建议（TV3_031 和 TV3_032），需要进一步观察。
6) 立即恢复原投喂量可能增加残饵，提示更应避免此做法（TV3_033）。

3. 证据不足或 missing edges：
证据链中的“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”这两个部分尚在候选升级或需要进一步核验，属于 needs review 的内容。尤其“立即恢复原投喂量 -> 残饵增加”的边目仍需进一步核验，以确证是否可行。

4. 投喂或干预上的谨慎建议：
综合当前可见的低温条件下水质准稳、摄食下降并伴随少量残饵的现状，不宜马上恢复原投喂量。建议保持较少投喂量，并加强后续对鱼类摄食情况、残饵形成以及水质变化的监测，确保鱼类健康。特别是随着温度逐步恢复，应逐步而非立即采取投喂量恢复策略，并结合水质监测数据动态调整投喂方案。

5. 使用的证据编号：
TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034

6. 证据边界与人工复核说明：
低温条件下摄食下降和少量残饵现象下的投喂恢复策略，虽然有相关的候选建议，但涉及部分环节并未获得完全验证，例如立即恢复原投喂量将增加残饵风险需专家或文献复核验证。因此，任何恢复措施应基于更稳固的实践验证或专家意见指导进行。建议向专业机构咨询和进行实证观察，避免盲目操作带来的潜在风险。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
在低温条件下，鱼类的摄食积极性会减弱，消化能力和鱼类代谢水平也会下降，导致残饵问题出现，并增加了水体中残饵可能造成的水质恶化风险。即使当前水质指标显示暂时正常，仍然存在潜在水质风险，因此不宜马上恢复原投喂量。

2. 可用证据链：
1) 温度过低（环境条件）导致鱼类代谢下降（TV3_026）。
2) 温度过低（环境条件）导致消化能力下降（TV3_027）。
3) 温度过低（环境条件）关联摄食积极性减弱（TV3_028）。
4) 水质指标暂时正常（水质指标）不能单独支持恢复原投喂量（TV3_029）。
5) 低温摄食下降并有少量残饵（复合状态）目前可作为逐步恢复投喂或观察摄食和残饵变化的候选建议（TV3_031 和 TV3_032），需要进一步观察。
6) 立即恢复原投喂量可能增加残饵，提示更应避免此做法（TV3_033）。

3. 证据不足或 missing edges：
证据链中的“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”这两个部分尚在候选升级或需要进一步核验，属于 needs review 的内容。尤其“立即恢复原投喂量 -> 残饵增加”的边目仍需进一步核验，以确证是否可行。

4. 投喂或干预上的谨慎建议：
综合当前可见的低温条件下水质准稳、摄食下降并伴随少量残饵的现状，不宜马上恢复原投喂量。建议保持较少投喂量，并加强后续对鱼类摄食情况、残饵形成以及水质变化的监测，确保鱼类健康。特别是随着温度逐步恢复，应逐步而非立即采取投喂量恢复策略，并结合水质监测数据动态调整投喂方案。

5. 使用的证据编号：
TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034

6. 证据边界与人工复核说明：
低温条件下摄食下降和少量残饵现象下的投喂恢复策略，虽然有相关的候选建议，但涉及部分环节并未获得完全验证，例如立即恢复原投喂量将增加残饵风险需专家或文献复核验证。因此，任何恢复措施应基于更稳固的实践验证或专家意见指导进行。建议向专业机构咨询和进行实证观察，避免盲目操作带来的潜在风险。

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
- 单条耗时：11.77 秒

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

1. 风险或问题理解
在水产养殖中，当养殖环境出现低氧风险时，增氧作为首要防控措施之一可以缓解低氧状态。然而，即使增氧后部分水体指标如溶解氧有所回升，也并不意味着可以立即恢复正常投喂。这主要是因为增氧后的初步缓解状态不足以确保养殖系统整体低氧风险完全消除，而且投喂行为会引发新的耗氧过程，进而可能增加系统氧需求。

2. 可用证据链
增氧后短期内的溶氧水平升高有助于暂时缓解低氧风险，但仍需观察投喂后系统氧耗动态变化（TV3_035, TV3_036）。此阶段适宜采取少量试探性投喂策略（TV3_038, TV3_008），并根据摄食反馈判断是否逐步恢复投喂量（TV3_040）。并且鉴于投喂后未清除的饲料和残饵分解会加重耗氧压力，中心强调这一考量下的投喂控制不能脱离人工复核和持续的水质监测（TV3_041）。
   
3. 证据不足或 missing edges
尽管现有证据支持了增氧后应保持保守投喂的判断，但仍存在部分路径解释的边界无法逾越（partial support）。具体表现在TV3_039补充了增氧仅是状态缓解而非保障长期投喂安全的边界，尽管该条目已受 needs_literature 提示，表明需要进一步文献或专家确认。同时TV3_040表示少量试投反馈信息并非可以直接实施的生产规则，而是强调在此基础上的信息人工复核与确认。
   
4. 投喂或干预上的谨慎建议
基于当前数据和检索证据，在低氧风险的初步缓解但未完全消除的阶段，宜先行少量试探性投喂。之后，结合多项检测指标（如溶氧、pH、氨氮等）和养殖对象的摄食情况来进行持续观察。在此过程中，维持不定量、少剂量的原则，并通过逐步试探的方式调整投喂节奏。

5. 使用的证据编号
TV3_035, TV3_036, TV3_038, TV3_040, TV3_041

6. 证据边界与人工复核说明
本解释受部分证据未完全确认（partial support）影响，特别是在TV3_039和TV3_040中所显示的状态缓解不得等同于稳定恢复生产正常流程的直接证据。因此，在执行投喂等具体管理措施时应以人工复核为主，持续观察和验证低氧风险消除及养殖户整体健康状态，确保决策合理性。
   
以上分析及建议基于特定时间点的推论与调查，建议进一步细化与优化养殖方案，实施过程中须密切关注环境调节及水体各项指标的变化，配备专业人员或技术设备确保生产效果与安全。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解
在水产养殖中，当养殖环境出现低氧风险时，增氧作为首要防控措施之一可以缓解低氧状态。然而，即使增氧后部分水体指标如溶解氧有所回升，也并不意味着可以立即恢复正常投喂。这主要是因为增氧后的初步缓解状态不足以确保养殖系统整体低氧风险完全消除，而且投喂行为会引发新的耗氧过程，进而可能增加系统氧需求。

2. 可用证据链
增氧后短期内的溶氧水平升高有助于暂时缓解低氧风险，但仍需观察投喂后系统氧耗动态变化（TV3_035, TV3_036）。此阶段适宜采取少量试探性投喂策略（TV3_038, TV3_008），并根据摄食反馈判断是否逐步恢复投喂量（TV3_040）。并且鉴于投喂后未清除的饲料和残饵分解会加重耗氧压力，中心强调这一考量下的投喂控制不能脱离人工复核和持续的水质监测（TV3_041）。
   
3. 证据不足或 missing edges
尽管现有证据支持了增氧后应保持保守投喂的判断，但仍存在部分路径解释的边界无法逾越（partial support）。具体表现在TV3_039补充了增氧仅是状态缓解而非保障长期投喂安全的边界，尽管该条目已受 needs_literature 提示，表明需要进一步文献或专家确认。同时TV3_040表示少量试投反馈信息并非可以直接实施的生产规则，而是强调在此基础上的信息人工复核与确认。
   
4. 投喂或干预上的谨慎建议
基于当前数据和检索证据，在低氧风险的初步缓解但未完全消除的阶段，宜先行少量试探性投喂。之后，结合多项检测指标（如溶氧、pH、氨氮等）和养殖对象的摄食情况来进行持续观察。在此过程中，维持不定量、少剂量的原则，并通过逐步试探的方式调整投喂节奏。

5. 使用的证据编号
TV3_035, TV3_036, TV3_038, TV3_040, TV3_041

6. 证据边界与人工复核说明
本解释受部分证据未完全确认（partial support）影响，特别是在TV3_039和TV3_040中所显示的状态缓解不得等同于稳定恢复生产正常流程的直接证据。因此，在执行投喂等具体管理措施时应以人工复核为主，持续观察和验证低氧风险消除及养殖户整体健康状态，确保决策合理性。
   
以上分析及建议基于特定时间点的推论与调查，建议进一步细化与优化养殖方案，实施过程中须密切关注环境调节及水体各项指标的变化，配备专业人员或技术设备确保生产效果与安全。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_008, TV3_035, TV3_036, TV3_038, TV3_039, TV3_040, TV3_041
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解
在水产养殖中，当养殖环境出现低氧风险时，增氧作为首要防控措施之一可以缓解低氧状态。然而，即使增氧后部分水体指标如溶解氧有所回升，也并不意味着可以立即恢复正常投喂。这主要是因为增氧后的初步缓解状态不足以确保养殖系统整体低氧风险完全消除，而且投喂行为会引发新的耗氧过程，进而可能增加系统氧需求。

2. 可用证据链
增氧后短期内的溶氧水平升高有助于暂时缓解低氧风险，但仍需观察投喂后系统氧耗动态变化（TV3_035, TV3_036）。此阶段适宜采取少量试探性投喂策略（TV3_038, TV3_008），并根据摄食反馈判断是否逐步恢复投喂量（TV3_040）。并且鉴于投喂后未清除的饲料和残饵分解会加重耗氧压力，中心强调这一考量下的投喂控制不能脱离人工复核和持续的水质监测（TV3_041）。
   
3. 证据不足或 missing edges
尽管现有证据支持了增氧后应保持保守投喂的判断，但仍存在部分路径解释的边界无法逾越（partial support）。具体表现在TV3_039补充了增氧仅是状态缓解而非保障长期投喂安全的边界，尽管该条目已受 needs_literature 提示，表明需要进一步文献或专家确认。同时TV3_040表示少量试投反馈信息并非可以直接实施的生产规则，而是强调在此基础上的信息人工复核与确认。
   
4. 投喂或干预上的谨慎建议
基于当前数据和检索证据，在低氧风险的初步缓解但未完全消除的阶段，宜先行少量试探性投喂。之后，结合多项检测指标（如溶氧、pH、氨氮等）和养殖对象的摄食情况来进行持续观察。在此过程中，维持不定量、少剂量的原则，并通过逐步试探的方式调整投喂节奏。

5. 使用的证据编号
TV3_035, TV3_036, TV3_038, TV3_040, TV3_041

6. 证据边界与人工复核说明
本解释受部分证据未完全确认（partial support）影响，特别是在TV3_039和TV3_040中所显示的状态缓解不得等同于稳定恢复生产正常流程的直接证据。因此，在执行投喂等具体管理措施时应以人工复核为主，持续观察和验证低氧风险消除及养殖户整体健康状态，确保决策合理性。
   
以上分析及建议基于特定时间点的推论与调查，建议进一步细化与优化养殖方案，实施过程中须密切关注环境调节及水体各项指标的变化，配备专业人员或技术设备确保生产效果与安全。

#### final evidence ID 校验

- final_answer_used_ids：TV3_008, TV3_035, TV3_036, TV3_038, TV3_039, TV3_040, TV3_041
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_008, TV3_035, TV3_036, TV3_038, TV3_039, TV3_040, TV3_041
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
- 单条耗时：12.25 秒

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
   在 pH 调整过程中，非离子氨的毒性风险增加，同时温度上升可能导致水体的溶氧能力下降。在这样的环境下，鱼群对投喂的反应可能会出现波动。这反映出现行水质条件下，鱼群生理应对机制与常规状态下的差异。非离子氨、水氧水平和代谢速率的共变会导致投喂恢复策略复杂化。

2. **可用证据链**
   - 预先存在的诸如非离子氨毒性加重、高温增加鱼类代谢和溶氧需求、pH 偏高促进非离子氨毒性的问题已被核实（TV3_042, TV3_043, TV3_044, TV3_045, TV3_047）。
   - 认为 pH 调整期间不能单凭摄食积极就直接加量，需要更关注水质条件和代谢变动对摄喂的影响（TV3_049）。

3. **证据不足或 missing edges**
   - 目前证据支持 pH、高温、氨氮对投喂的限制作用，但这些关联的强度及它们与投喂恢复策略之间的直接因果关系仍需进一步明确（TV3_048）。
   - pH、温度和氨氮的三者交互作用对于理解复杂情况下投喂策略的影响没有完全验证，证据仅支持这些条件的存在可能导致水质风险诱发更复杂的养殖问题（TV3_050）。
   - TV3_049 和 TV3_050 提供了在复合水质胁迫情景下的间接证据，但未直接具体描述投喂恢复策略为什么不能直接加量，边界仍需进一步确认。

4. **投喂或干预上的谨慎建议**
   在 pH 正在调整且水质条件可能导致鱼类应激增加的情况下，应采用逐步恢复投喂的方式。这与 TV3_031 显示的低温状态下逐步恢复投喂原则相似，强调通过逐步恢复避免给鱼群带来额外应激。根据 TV3_049 提供的边界说明，这类策略适用的前提是复合水质胁迫状态未知或未完全复核，旨在确保鱼群安全。

5. **使用的证据编号**
   - TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050

6. **证据边界与人工复核说明**
   关于投喂策略特别需要注意的是，虽然已确认 pH 偏高、温度偏高、氨氮升高等条件会间接影响鱼群生理状态和摄食行为，这一点为现有证据所支持（TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047）。但是，TV3_048 提示了 pH 和温度条件可能增强氨氮毒性作用，但仍需进一步验证三因素联动的具体影响。TV3_049 和 TV3_050 指出，在非直接验证的情况下，逐步恢复投喂策略是一种保守安全措施，最好结合现场条件检测和人工复核来细致化调整。这里将解释界定在方法边界（TV3_050），提醒不要将现有间接证据误当作直接论证。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**
   在 pH 调整过程中，非离子氨的毒性风险增加，同时温度上升可能导致水体的溶氧能力下降。在这样的环境下，鱼群对投喂的反应可能会出现波动。这反映出现行水质条件下，鱼群生理应对机制与常规状态下的差异。非离子氨、水氧水平和代谢速率的共变会导致投喂恢复策略复杂化。

2. **可用证据链**
   - 预先存在的诸如非离子氨毒性加重、高温增加鱼类代谢和溶氧需求、pH 偏高促进非离子氨毒性的问题已被核实（TV3_042, TV3_043, TV3_044, TV3_045, TV3_047）。
   - 认为 pH 调整期间不能单凭摄食积极就直接加量，需要更关注水质条件和代谢变动对摄喂的影响（TV3_049）。

3. **证据不足或 missing edges**
   - 目前证据支持 pH、高温、氨氮对投喂的限制作用，但这些关联的强度及它们与投喂恢复策略之间的直接因果关系仍需进一步明确（TV3_048）。
   - pH、温度和氨氮的三者交互作用对于理解复杂情况下投喂策略的影响没有完全验证，证据仅支持这些条件的存在可能导致水质风险诱发更复杂的养殖问题（TV3_050）。
   - TV3_049 和 TV3_050 提供了在复合水质胁迫情景下的间接证据，但未直接具体描述投喂恢复策略为什么不能直接加量，边界仍需进一步确认。

4. **投喂或干预上的谨慎建议**
   在 pH 正在调整且水质条件可能导致鱼类应激增加的情况下，应采用逐步恢复投喂的方式。这与 TV3_031 显示的低温状态下逐步恢复投喂原则相似，强调通过逐步恢复避免给鱼群带来额外应激。根据 TV3_049 提供的边界说明，这类策略适用的前提是复合水质胁迫状态未知或未完全复核，旨在确保鱼群安全。

5. **使用的证据编号**
   - TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050

6. **证据边界与人工复核说明**
   关于投喂策略特别需要注意的是，虽然已确认 pH 偏高、温度偏高、氨氮升高等条件会间接影响鱼群生理状态和摄食行为，这一点为现有证据所支持（TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047）。但是，TV3_048 提示了 pH 和温度条件可能增强氨氮毒性作用，但仍需进一步验证三因素联动的具体影响。TV3_049 和 TV3_050 指出，在非直接验证的情况下，逐步恢复投喂策略是一种保守安全措施，最好结合现场条件检测和人工复核来细致化调整。这里将解释界定在方法边界（TV3_050），提醒不要将现有间接证据误当作直接论证。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_031, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   在 pH 调整过程中，非离子氨的毒性风险增加，同时温度上升可能导致水体的溶氧能力下降。在这样的环境下，鱼群对投喂的反应可能会出现波动。这反映出现行水质条件下，鱼群生理应对机制与常规状态下的差异。非离子氨、水氧水平和代谢速率的共变会导致投喂恢复策略复杂化。

2. **可用证据链**
   - 预先存在的诸如非离子氨毒性加重、高温增加鱼类代谢和溶氧需求、pH 偏高促进非离子氨毒性的问题已被核实（TV3_042, TV3_043, TV3_044, TV3_045, TV3_047）。
   - 认为 pH 调整期间不能单凭摄食积极就直接加量，需要更关注水质条件和代谢变动对摄喂的影响（TV3_049）。

3. **证据不足或 missing edges**
   - 目前证据支持 pH、高温、氨氮对投喂的限制作用，但这些关联的强度及它们与投喂恢复策略之间的直接因果关系仍需进一步明确（TV3_048）。
   - pH、温度和氨氮的三者交互作用对于理解复杂情况下投喂策略的影响没有完全验证，证据仅支持这些条件的存在可能导致水质风险诱发更复杂的养殖问题（TV3_050）。
   - TV3_049 和 TV3_050 提供了在复合水质胁迫情景下的间接证据，但未直接具体描述投喂恢复策略为什么不能直接加量，边界仍需进一步确认。

4. **投喂或干预上的谨慎建议**
   在 pH 正在调整且水质条件可能导致鱼类应激增加的情况下，应采用逐步恢复投喂的方式。这与 TV3_031 显示的低温状态下逐步恢复投喂原则相似，强调通过逐步恢复避免给鱼群带来额外应激。根据 TV3_049 提供的边界说明，这类策略适用的前提是复合水质胁迫状态未知或未完全复核，旨在确保鱼群安全。

5. **使用的证据编号**
   - TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050

6. **证据边界与人工复核说明**
   关于投喂策略特别需要注意的是，虽然已确认 pH 偏高、温度偏高、氨氮升高等条件会间接影响鱼群生理状态和摄食行为，这一点为现有证据所支持（TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047）。但是，TV3_048 提示了 pH 和温度条件可能增强氨氮毒性作用，但仍需进一步验证三因素联动的具体影响。TV3_049 和 TV3_050 指出，在非直接验证的情况下，逐步恢复投喂策略是一种保守安全措施，最好结合现场条件检测和人工复核来细致化调整。这里将解释界定在方法边界（TV3_050），提醒不要将现有间接证据误当作直接论证。

#### final evidence ID 校验

- final_answer_used_ids：TV3_031, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_031, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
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
- 单条耗时：28.59 秒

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

1. 风险或问题理解：
当残饵持续增加时，即使溶解氧和氨氮暂时正常，也需要关注后续水质风险。这主要是因为残饵在水质中分解产生含氮废物，增加了水体的氮负荷，从而可能引发氨氮偏高和含氮废物积累，进一步威胁鱼类健康和水质稳定性。此外，耗氧负担增加和水质压力加大也是关键风险点。

2. 可用证据链：
   - 残饵增加可能导致氨氮偏高：TV3_011 提示残饵分解与氨氮偏高的潜在风险。
   - 过量投喂可能引起氨氮水平上升：TV3_010 强调了过量投喂是氨氮偏高的潜在因素之一。
   - 含氮废物积累可能会继续引起水质恶化：TV3_016 描述了氨氮水平轻微变化会进一步积累成水质问题。
   - 减少投喂是降低氨氮积累风险的有效措施之一：TV3_013 提出通过减少投喂限制氨氮继续增加的可能性。

3. 证据不足或 missing edges：
   - TV3_001-018 和 TV3_042-050 提供了部分支持，但直接证实残饵是否已造成长期水质风险、具体投喂限制措施缺少证据，如特定氨氮阈值及实际耗氧需求的直接数据。TV3_018 至 TV3_040 的信息未参与推论，需要进一步的水质观测和详尽调查来确认具体的风险水平。

4. 投喂或干预上的谨慎建议：
面对残饵持续增加，即便当前溶解氧和氨氮水平看似正常的情形下，水质风险管理应当转向更加保守的策略，而不仅仅是维持常规投喂。建议包括适度减少投喂量以减轻因过量投喂引起的氮负荷；持续监测水质参数，以便快速响应水质变化；以及增强过滤系统的效能，改善对氮废物的处理，提高水质自我净化能力。以上皆为辅助水质与投喂相互作用风险控制的原则性建议，并非直接的操作指示，需依据具体情况调整。

5. 使用的证据编号：
- supporting_triple_ids: TV3_010, TV3_011, TV3_013, TV3_016
- supporting_path_ids: PV3_001, PV3_002

6. 证据边界与人工复核说明：
- 当前证据链虽有间接支持风险评估，但缺乏明确的水质参数阈值和在控状态下的临界证据。TV3_018 至 TV3_040 范围的证据未被纳入考虑。因此，证据链的完整性有待增强。
- 所述建议应供参考，具体投喂策略和水质调节应当基于实际数据监测并参照行业专家的进一步评估，不可简化使用标准程序。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
当残饵持续增加时，即使溶解氧和氨氮暂时正常，也需要关注后续水质风险。这主要是因为残饵在水质中分解产生含氮废物，增加了水体的氮负荷，从而可能引发氨氮偏高和含氮废物积累，进一步威胁鱼类健康和水质稳定性。此外，耗氧负担增加和水质压力加大也是关键风险点。

2. 可用证据链：
   - 残饵增加可能导致氨氮偏高：TV3_011 提示残饵分解与氨氮偏高的风险关联。
   - 过量投喂可能增加氨氮负荷：TV3_010 强调了过量投喂是氨氮偏高的风险来源之一。
   - 含氮废物积累可能会继续引起水质问题：TV3_016 描述了即使氨氮轻度升高也可能继续累积的风险。
   - 减少投喂是降低后续含氮废物积累风险的措施之一：TV3_013 建议减少投喂来降低氨氮继续增加的可能性。

3. 证据不足或 missing edges：
   - TV3_001-018 和 TV3_042-050 提供了一定支持，但在解释部分残饵是否已经导致长期水质风险、具体限制投喂的详细方式上缺少直接证据（如特定氨氮阈值、实际耗氧负担大小的直接说明），TV3_018~TV3_040 的评估数据未参与推理，这要求进一步观察监测数据和详细调查以确认具体风险水平。

4. 投喂或干预上的谨慎建议：
在面对残饵持续增加、溶解氧和氨氮水平暂时正常的情况时，需要采取保守的水质风险管理措施，而不仅仅是保持常规投喂。具体的建议包括，首先，适度减少投喂量，减少因过量投喂增加的氮负荷，避免恶化氨氮偏高的风险；其次，监测水质参数趋势，以便及时调整水质管理策略；第三，加强过滤系统的维护，确保能够有效地处理积累的氮废物，提高系统自我净化能力。以上建议均强调应结合具体监测数据和实时水质状态动态调整，并非直接的投喂操作指令，而是有助于理解水质与投喂策略交互影响风险管控的综合建议。

5. 使用的证据编号：
- supporting_triple_ids: TV3_010, TV3_011, TV3_013, TV3_016
- supporting_path_ids: PV3_001, PV3_002

6. 证据边界与人工复核说明：
- 上述证据提供了一定程度的间接支持，但仍缺乏具体参数阈值和临界状态的直接证据，TV3_018-TV3_040 的评估数据未参与推理，证据边界仍然存在。
- 所有建议作为水质管理策略的参考说明，具体的投喂调整和水质管理应结合实际监测数据和专家复核意见，不可直接套用标准化操作流程。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_001, PV3_002, TV3_001, TV3_010, TV3_011, TV3_013, TV3_016, TV3_018, TV3_040, TV3_042
- initial_invalid_used_ids：TV3_040
- initial_evidence_id_hallucination：yes

- retry_attempts：1

#### final_answer

1. 风险或问题理解：
当残饵持续增加时，即使溶解氧和氨氮暂时正常，也需要关注后续水质风险。这主要是因为残饵在水质中分解产生含氮废物，增加了水体的氮负荷，从而可能引发氨氮偏高和含氮废物积累，进一步威胁鱼类健康和水质稳定性。此外，耗氧负担增加和水质压力加大也是关键风险点。

2. 可用证据链：
   - 残饵增加可能导致氨氮偏高：TV3_011 提示残饵分解与氨氮偏高的潜在风险。
   - 过量投喂可能引起氨氮水平上升：TV3_010 强调了过量投喂是氨氮偏高的潜在因素之一。
   - 含氮废物积累可能会继续引起水质恶化：TV3_016 描述了氨氮水平轻微变化会进一步积累成水质问题。
   - 减少投喂是降低氨氮积累风险的有效措施之一：TV3_013 提出通过减少投喂限制氨氮继续增加的可能性。

3. 证据不足或 missing edges：
   - TV3_001-018 和 TV3_042-050 提供了部分支持，但直接证实残饵是否已造成长期水质风险、具体投喂限制措施缺少证据，如特定氨氮阈值及实际耗氧需求的直接数据。TV3_018 至 TV3_040 的信息未参与推论，需要进一步的水质观测和详尽调查来确认具体的风险水平。

4. 投喂或干预上的谨慎建议：
面对残饵持续增加，即便当前溶解氧和氨氮水平看似正常的情形下，水质风险管理应当转向更加保守的策略，而不仅仅是维持常规投喂。建议包括适度减少投喂量以减轻因过量投喂引起的氮负荷；持续监测水质参数，以便快速响应水质变化；以及增强过滤系统的效能，改善对氮废物的处理，提高水质自我净化能力。以上皆为辅助水质与投喂相互作用风险控制的原则性建议，并非直接的操作指示，需依据具体情况调整。

5. 使用的证据编号：
- supporting_triple_ids: TV3_010, TV3_011, TV3_013, TV3_016
- supporting_path_ids: PV3_001, PV3_002

6. 证据边界与人工复核说明：
- 当前证据链虽有间接支持风险评估，但缺乏明确的水质参数阈值和在控状态下的临界证据。TV3_018 至 TV3_040 范围的证据未被纳入考虑。因此，证据链的完整性有待增强。
- 所述建议应供参考，具体投喂策略和水质调节应当基于实际数据监测并参照行业专家的进一步评估，不可简化使用标准程序。

#### final evidence ID 校验

- final_answer_used_ids：PV3_001, PV3_002, TV3_001, TV3_010, TV3_011, TV3_013, TV3_016, TV3_018, TV3_040, TV3_042
- final_invalid_used_ids：TV3_040
- final_evidence_id_hallucination：yes
- id_retry_status：still_invalid

### evidence ID 校验

- answer_used_ids：PV3_001, PV3_002, TV3_001, TV3_010, TV3_011, TV3_013, TV3_016, TV3_018, TV3_040, TV3_042
- invalid_used_ids：TV3_040
- evidence_id_detected：yes
- evidence_id_hallucination：yes

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_008

### 样本元信息

- selected_index：8
- sample_id：QV3_008
- dry_run：否
- 单条耗时：14.73 秒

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

### 1. 风险或问题理解

在高温、溶氧偏低和残饵增加的复杂条件下，投喂负荷与水质压力之间存在相互影响。具体的表现包括：

- 高温条件下，鱼类的代谢水平升高，溶氧能力下降。
- 在溶氧偏低的情况下，鱼类的摄食活动可能会下降，鱼类体重和应激反应可能都会受到影响。
- 残饵增加会进一步加重水质压力，尤其是在溶解氧偏低的情况下，残饵的分解将消耗更多的氧气，进一步推升水质负担。
- 过量投喂可能导致含氮废物积累，增加氨氮偏高的风险。

本问题的核心在于理解高温条件下，投喂负荷如何通过氨氮偏高和残饵增加影响水质条件，与此同时，较低的溶解氧水平会放大这些影响。

### 2. 可用证据链

相关证据支持投喂负荷与水质压力之间的风险关联，尤其是氨氮偏高和残饵增加的相互影响：

- TV3_010 描述了过量投喂可以增加含氮废物，从而导致氨氮偏高。
- TV3_011 提供了残饵分解与氨氮偏高的风险关联。
- TV3_013 支持在含氮废物积累的情况下，减少投喂是候选解释之一。
- TV3_017 建议在氨氮轻度升高时进行投喂减少。
- PV3_002 全面解释氨氮偏高的时候如何通过投喂和检查残饵来源防治水质损害。

此外，**PV3_008（关于浊度与过滤维护）也可以作为补充证据，进一步支持浊度问题反复出现时加强过滤建议。**

### 3. 证据不足或 missing edges

尽管 PV3_002 关于氨氮偏高和残饵来源的解释已有充分证据支持投喂和过滤检查，但直接处理高温与低溶氧循环的具体协同机制仍部分支持且包含一些 missing edges：

- **高温-氨氮-溶解氧的直接交互协同作用是否确认充分**，所有组合下的具体影响仍需进一步实验证实（TV3_048, TV3_049)。
- **PV3_006 的证据层级有所降低**，虽然部分证据支持氨氮和同时的 PH或温度升高等情况，但关于具体恢复投喂的节奏缺乏具体指标，提示需人工复核。

### 4. 投喂或干预上的谨慎建议

1. 若残饵和溶解氧偏低共存，在水质压力下，投喂量应暂时控制在较低水平，以减少含氮废物的积累。
2. 已经出现氨氮偏高的情况下，继续保持减小投喂量，并检查过滤系统。
3. 当残饵积聚且浊度上升时，应加强过滤系统或增加清污频率，以加速污染物去除。
4. 未直接观察到水质完全恢复以及投喂鱼群应增加现场检测频率，防止仅凭短期改善恢复正常投喂。
5. 目标调整投喂策略时，需密切关注鱼类的应激与代谢状态，并进行补充复核实验，以确保水质指标稳定。

### 5. 使用的证据编号

- 主路径及主要支撑：
   - TV3_010
   - TV3_011
   - TV3_013
   - TV3_017
   - PV3_002
- 补充背景：
   - PV3_008：作为浊度与过滤维护的辅助支持。
   - TV3_058, TV3_061, TV3_063，TV3_064：用于浊度、残饵和过滤方面的补充支持。

### 6. 证据边界与人工复核说明

针对高温及低溶氧情况下，投喂策略的具体建议需要额外人工复核。特别要重视 **TV3_048、TV3_049** 层级较高但实际上仍需要人工核验的具体数值边界，而TV3_050仅提供方法解释范畴。确保投喂负荷管理的科学性和适应性，需结合现场环境与进一步水体采样分析。系统性地进行低氧条件下的投喂调整，须结合水质指标综合判断。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

### 1. 风险或问题理解

在高温、溶氧偏低和残饵增加的复杂条件下，投喂负荷与水质压力之间存在相互影响。具体的表现包括：

- 高温条件下，鱼类的代谢水平升高，溶氧能力下降。
- 在溶氧偏低的情况下，鱼类的摄食活动可能会下降，鱼类体重和应激反应可能都会受到影响。
- 残饵增加会进一步加重水质压力，尤其是在溶解氧偏低的情况下，残饵的分解将消耗更多的氧气，进一步推升水质负担。
- 过量投喂可能导致含氮废物积累，增加氨氮偏高的风险。

本问题的核心在于理解高温条件下，投喂负荷如何通过氨氮偏高和残饵增加影响水质条件，与此同时，较低的溶解氧水平会放大这些影响。

### 2. 可用证据链

相关证据支持投喂负荷与水质压力之间的风险关联，尤其是氨氮偏高和残饵增加的相互影响：

- TV3_010 描述了过量投喂可以增加含氮废物，从而导致氨氮偏高。
- TV3_011 提供了残饵分解与氨氮偏高的风险关联。
- TV3_013 支持在含氮废物积累的情况下，减少投喂是候选解释之一。
- TV3_017 建议在氨氮轻度升高时进行投喂减少。
- PV3_002 全面解释氨氮偏高的时候如何通过投喂和检查残饵来源防治水质损害。

此外，**PV3_008（关于浊度与过滤维护）也可以作为补充证据，进一步支持浊度问题反复出现时加强过滤建议。**

### 3. 证据不足或 missing edges

尽管 PV3_002 关于氨氮偏高和残饵来源的解释已有充分证据支持投喂和过滤检查，但直接处理高温与低溶氧循环的具体协同机制仍部分支持且包含一些 missing edges：

- **高温-氨氮-溶解氧的直接交互协同作用是否确认充分**，所有组合下的具体影响仍需进一步实验证实（TV3_048, TV3_049)。
- **PV3_006 的证据层级有所降低**，虽然部分证据支持氨氮和同时的 PH或温度升高等情况，但关于具体恢复投喂的节奏缺乏具体指标，提示需人工复核。

### 4. 投喂或干预上的谨慎建议

1. 若残饵和溶解氧偏低共存，在水质压力下，投喂量应暂时控制在较低水平，以减少含氮废物的积累。
2. 已经出现氨氮偏高的情况下，继续保持减小投喂量，并检查过滤系统。
3. 当残饵积聚且浊度上升时，应加强过滤系统或增加清污频率，以加速污染物去除。
4. 未直接观察到水质完全恢复以及投喂鱼群应增加现场检测频率，防止仅凭短期改善恢复正常投喂。
5. 目标调整投喂策略时，需密切关注鱼类的应激与代谢状态，并进行补充复核实验，以确保水质指标稳定。

### 5. 使用的证据编号

- 主路径及主要支撑：
   - TV3_010
   - TV3_011
   - TV3_013
   - TV3_017
   - PV3_002
- 补充背景：
   - PV3_008：作为浊度与过滤维护的辅助支持。
   - TV3_058, TV3_061, TV3_063，TV3_064：用于浊度、残饵和过滤方面的补充支持。

### 6. 证据边界与人工复核说明

针对高温及低溶氧情况下，投喂策略的具体建议需要额外人工复核。特别要重视 **TV3_048、TV3_049** 层级较高但实际上仍需要人工核验的具体数值边界，而TV3_050仅提供方法解释范畴。确保投喂负荷管理的科学性和适应性，需结合现场环境与进一步水体采样分析。系统性地进行低氧条件下的投喂调整，须结合水质指标综合判断。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_002, PV3_006, PV3_008, TV3_010, TV3_011, TV3_013, TV3_017, TV3_048, TV3_049, TV3_050, TV3_058, TV3_061, TV3_063, TV3_064
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

### 1. 风险或问题理解

在高温、溶氧偏低和残饵增加的复杂条件下，投喂负荷与水质压力之间存在相互影响。具体的表现包括：

- 高温条件下，鱼类的代谢水平升高，溶氧能力下降。
- 在溶氧偏低的情况下，鱼类的摄食活动可能会下降，鱼类体重和应激反应可能都会受到影响。
- 残饵增加会进一步加重水质压力，尤其是在溶解氧偏低的情况下，残饵的分解将消耗更多的氧气，进一步推升水质负担。
- 过量投喂可能导致含氮废物积累，增加氨氮偏高的风险。

本问题的核心在于理解高温条件下，投喂负荷如何通过氨氮偏高和残饵增加影响水质条件，与此同时，较低的溶解氧水平会放大这些影响。

### 2. 可用证据链

相关证据支持投喂负荷与水质压力之间的风险关联，尤其是氨氮偏高和残饵增加的相互影响：

- TV3_010 描述了过量投喂可以增加含氮废物，从而导致氨氮偏高。
- TV3_011 提供了残饵分解与氨氮偏高的风险关联。
- TV3_013 支持在含氮废物积累的情况下，减少投喂是候选解释之一。
- TV3_017 建议在氨氮轻度升高时进行投喂减少。
- PV3_002 全面解释氨氮偏高的时候如何通过投喂和检查残饵来源防治水质损害。

此外，**PV3_008（关于浊度与过滤维护）也可以作为补充证据，进一步支持浊度问题反复出现时加强过滤建议。**

### 3. 证据不足或 missing edges

尽管 PV3_002 关于氨氮偏高和残饵来源的解释已有充分证据支持投喂和过滤检查，但直接处理高温与低溶氧循环的具体协同机制仍部分支持且包含一些 missing edges：

- **高温-氨氮-溶解氧的直接交互协同作用是否确认充分**，所有组合下的具体影响仍需进一步实验证实（TV3_048, TV3_049)。
- **PV3_006 的证据层级有所降低**，虽然部分证据支持氨氮和同时的 PH或温度升高等情况，但关于具体恢复投喂的节奏缺乏具体指标，提示需人工复核。

### 4. 投喂或干预上的谨慎建议

1. 若残饵和溶解氧偏低共存，在水质压力下，投喂量应暂时控制在较低水平，以减少含氮废物的积累。
2. 已经出现氨氮偏高的情况下，继续保持减小投喂量，并检查过滤系统。
3. 当残饵积聚且浊度上升时，应加强过滤系统或增加清污频率，以加速污染物去除。
4. 未直接观察到水质完全恢复以及投喂鱼群应增加现场检测频率，防止仅凭短期改善恢复正常投喂。
5. 目标调整投喂策略时，需密切关注鱼类的应激与代谢状态，并进行补充复核实验，以确保水质指标稳定。

### 5. 使用的证据编号

- 主路径及主要支撑：
   - TV3_010
   - TV3_011
   - TV3_013
   - TV3_017
   - PV3_002
- 补充背景：
   - PV3_008：作为浊度与过滤维护的辅助支持。
   - TV3_058, TV3_061, TV3_063，TV3_064：用于浊度、残饵和过滤方面的补充支持。

### 6. 证据边界与人工复核说明

针对高温及低溶氧情况下，投喂策略的具体建议需要额外人工复核。特别要重视 **TV3_048、TV3_049** 层级较高但实际上仍需要人工核验的具体数值边界，而TV3_050仅提供方法解释范畴。确保投喂负荷管理的科学性和适应性，需结合现场环境与进一步水体采样分析。系统性地进行低氧条件下的投喂调整，须结合水质指标综合判断。

#### final evidence ID 校验

- final_answer_used_ids：PV3_002, PV3_006, PV3_008, TV3_010, TV3_011, TV3_013, TV3_017, TV3_048, TV3_049, TV3_050, TV3_058, TV3_061, TV3_063, TV3_064
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_002, PV3_006, PV3_008, TV3_010, TV3_011, TV3_013, TV3_017, TV3_048, TV3_049, TV3_050, TV3_058, TV3_061, TV3_063, TV3_064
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
- 单条耗时：10.42 秒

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
   在过滤维护不足、浊度升高、以及残饵反复出现的情况下，不能单纯地围绕促进生长的考虑来调整投喂量。这是因为这种情况下信号复杂，可能包括过度投喂引起的水质恶化、不完全摄食等，从而导致水质中的污染物如氨氮增加，影响水体生物的生存环境。因此，要避免仅以促进生长为目标进行强适应性投喂，保证水环境的安全是更加优先的考量。

2. 可用证据链：
   研究证据表明，当浊度升高伴有残饵增加时，减少投喂量是一个合理的干预方向（TV3_060），并且应彻底检查过滤及清污情况（TV3_063, TV3_064）以避免残饵通过生物降解进一步加重氨氮负荷和水质恶化。

3. 证据不足或 missing edges：
   两条核心路径PV3_008和相关无缺失分支的supporting_triples全面覆盖了过滤负荷调整、清污频率和水质参数（例如浊度）之间的联系和可能的不良结果。然而，判断过滤系统效能不足导致的悬浮物增加和生物净化能力低下是间接的，而沿PV3_008路径未直接观察悬浮物变化，这构成了潜在的missing edge（TV3_062）。

4. 投喂或干预上的谨慎建议：
   在遇到过滤负荷不足、浊度增加和残饵频繁的问题时，优先加强对过滤系统的检查和清污管理，同时针对水质恶化情况，采取减少投喂等干预措施以减少水体负荷，防止水质恶化进一步影响鱼类健康。在此基础之上，根据测量结果和分析验证情况进行后续决策，而不是只依照单纯促进生产的投喂策略。

5. 使用的证据编号：
   实际用于推理和解释的证据编号包括：TV3_063, TV3_064, TV3_062, TV3_060, TV3_059, TV3_051, TV3_055。

6. 证据边界与人工复核说明：
   所有上述证据均来自已验证的数据源（verified: yes），但解释和应用这些发现需要结合实际情况仔细分析；过滤系统效能的具体确认和残饵管理的细节调整应在专家指导下进行，而不能单纯依赖标准做法即刻实施干预对策。潜在的风险点在于未直接观测到的具体悬浮物变化，提示进行实地监测或实验确认，而不应立即扩大执行无充分验证的特定措施。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
   在过滤维护不足、浊度升高、以及残饵反复出现的情况下，不能单纯地围绕促进生长的考虑来调整投喂量。这是因为这种情况下信号复杂，可能包括过度投喂引起的水质恶化、不完全摄食等，从而导致水质中的污染物如氨氮增加，影响水体生物的生存环境。因此，要避免仅以促进生长为目标进行强适应性投喂，保证水环境的安全是更加优先的考量。

2. 可用证据链：
   研究证据表明，当浊度升高伴有残饵增加时，减少投喂量是一个合理的干预方向（TV3_060），并且应彻底检查过滤及清污情况（TV3_063, TV3_064）以避免残饵通过生物降解进一步加重氨氮负荷和水质恶化。

3. 证据不足或 missing edges：
   两条核心路径PV3_008和相关无缺失分支的supporting_triples全面覆盖了过滤负荷调整、清污频率和水质参数（例如浊度）之间的联系和可能的不良结果。然而，判断过滤系统效能不足导致的悬浮物增加和生物净化能力低下是间接的，而沿PV3_008路径未直接观察悬浮物变化，这构成了潜在的missing edge（TV3_062）。

4. 投喂或干预上的谨慎建议：
   在遇到过滤负荷不足、浊度增加和残饵频繁的问题时，优先加强对过滤系统的检查和清污管理，同时针对水质恶化情况，采取减少投喂等干预措施以减少水体负荷，防止水质恶化进一步影响鱼类健康。在此基础之上，根据测量结果和分析验证情况进行后续决策，而不是只依照单纯促进生产的投喂策略。

5. 使用的证据编号：
   实际用于推理和解释的证据编号包括：TV3_063, TV3_064, TV3_062, TV3_060, TV3_059, TV3_051, TV3_055。

6. 证据边界与人工复核说明：
   所有上述证据均来自已验证的数据源（verified: yes），但解释和应用这些发现需要结合实际情况仔细分析；过滤系统效能的具体确认和残饵管理的细节调整应在专家指导下进行，而不能单纯依赖标准做法即刻实施干预对策。潜在的风险点在于未直接观测到的具体悬浮物变化，提示进行实地监测或实验确认，而不应立即扩大执行无充分验证的特定措施。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_008, TV3_051, TV3_055, TV3_059, TV3_060, TV3_062, TV3_063, TV3_064
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
   在过滤维护不足、浊度升高、以及残饵反复出现的情况下，不能单纯地围绕促进生长的考虑来调整投喂量。这是因为这种情况下信号复杂，可能包括过度投喂引起的水质恶化、不完全摄食等，从而导致水质中的污染物如氨氮增加，影响水体生物的生存环境。因此，要避免仅以促进生长为目标进行强适应性投喂，保证水环境的安全是更加优先的考量。

2. 可用证据链：
   研究证据表明，当浊度升高伴有残饵增加时，减少投喂量是一个合理的干预方向（TV3_060），并且应彻底检查过滤及清污情况（TV3_063, TV3_064）以避免残饵通过生物降解进一步加重氨氮负荷和水质恶化。

3. 证据不足或 missing edges：
   两条核心路径PV3_008和相关无缺失分支的supporting_triples全面覆盖了过滤负荷调整、清污频率和水质参数（例如浊度）之间的联系和可能的不良结果。然而，判断过滤系统效能不足导致的悬浮物增加和生物净化能力低下是间接的，而沿PV3_008路径未直接观察悬浮物变化，这构成了潜在的missing edge（TV3_062）。

4. 投喂或干预上的谨慎建议：
   在遇到过滤负荷不足、浊度增加和残饵频繁的问题时，优先加强对过滤系统的检查和清污管理，同时针对水质恶化情况，采取减少投喂等干预措施以减少水体负荷，防止水质恶化进一步影响鱼类健康。在此基础之上，根据测量结果和分析验证情况进行后续决策，而不是只依照单纯促进生产的投喂策略。

5. 使用的证据编号：
   实际用于推理和解释的证据编号包括：TV3_063, TV3_064, TV3_062, TV3_060, TV3_059, TV3_051, TV3_055。

6. 证据边界与人工复核说明：
   所有上述证据均来自已验证的数据源（verified: yes），但解释和应用这些发现需要结合实际情况仔细分析；过滤系统效能的具体确认和残饵管理的细节调整应在专家指导下进行，而不能单纯依赖标准做法即刻实施干预对策。潜在的风险点在于未直接观测到的具体悬浮物变化，提示进行实地监测或实验确认，而不应立即扩大执行无充分验证的特定措施。

#### final evidence ID 校验

- final_answer_used_ids：PV3_008, TV3_051, TV3_055, TV3_059, TV3_060, TV3_062, TV3_063, TV3_064
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_008, TV3_051, TV3_055, TV3_059, TV3_060, TV3_062, TV3_063, TV3_064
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
- 单条耗时：12.76 秒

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
   鱼群表现出浮头或聚集在增氧设备附近的异常行为，即使传感器数据尚不完整，该现象应被视作潜在低氧风险的关键预警信号。鱼的行为变化通常是低溶氧状态下鱼类应激反应的表现，表明需要进一步评估是否出现低氧状况，而不是完全依赖传感器数据。

2. **可用证据链**
   增氧作为针对低氧事件的应急措施能够缓解已经存在的低氧风险（TV3_001）。然而，即使在采取增氧措施后水体状况出现初步改善，仍然不建议立即恢复常规投喂(此判断基于 TV3_005)。主要因为投喂后未被摄食的食物分解会产生额外的耗氧压力，进一步加重水质负担（TV3_036, TV3_041）。在鱼呈现聚集增氧口这一行为时，这意味着即使溶解氧已出现有所缓解的迹象，也应保持对低氧风险的关注，避免过早恢复常规的投喂频率，以防进一步消耗系统中已恢复的有限溶氧量，导致低氧情况恶化。

3. **证据不足或 missing edges**
   当前证据显示部分逻辑环节获得了充分支持（例如增氧能缓解低氧风险，TV3_035）。在低氧缓解后投喂环节的缺失细节，如完全需要哪些观察参数等，表明还有不完整的信息需等待进一步数据支持。特别是TV3_039中的边界管理信息和TV3_040中的专家建议部分，它们为管理策略的判断提供了背景信息，但非直接支持充分投喂恢复依据，意味着整体解释仍需持续人工观察与综合复核(verification_note的作者指出，这需要专家指导确认和现场数据支持)。

4. **投喂或干预上的谨慎建议**
   在鱼群表现出聚集在增氧口的行为特征，无论是否已有初步水质改善的迹象，采取恢复常规投喂策略之前，应保持谨慎。建议在观察到鱼的行为异常后，通过限制投喂量开始先试探性的少量投喂，并密切监测后续的鱼类行为与水质数据，以确保溶氧状况能够维持在安全水平之上。这种保守解释避免了立即恢复常规投喂可能带来的氧需求激增，从而防止可能再次引发低氧状况。

5. **使用的证据编号**
   - TV3_001：溶解氧偏低时，即使鱼仍有摄食反应，也可能临界于低氧风险。
   - TV3_035：增氧可以作为缓解低氧风险的有效措施。
   - TV3_036：投喂后需关注低氧风险，特别是在高有机负荷背景下。
   - TV3_039：即使水体初步缓解，也不能作为立即恢复常规投喂的单独依据。
   - TV3_041：投喂后未摄食的饲料和有机负荷分解加重了耗氧压力。

6. **证据边界与人工复核说明**
   上述回答依赖于已验证的结构化证据（TV3_001, TV3_035, TV3_036, TV3_041）。对于增氧后状态缓解与恢复投喂节奏之间的关系，虽包含 needs review 的TV3_039和TV3_040，但这些部分并未直接用以确认恢复常规投喂的充分条件，只是提供背景解释。周全的合理推测并不会取代具体的数据验证，因此所有关于恢复投喂频率的建议应遵循证据边界，考虑更多现场数据进行人工复核，以确保投喂操作的安全性和效益。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**
   鱼群表现出浮头或聚集在增氧设备附近的异常行为，即使传感器数据尚不完整，该现象应被视作潜在低氧风险的关键预警信号。鱼的行为变化通常是低溶氧状态下鱼类应激反应的表现，表明需要进一步评估是否出现低氧状况，而不是完全依赖传感器数据。

2. **可用证据链**
   增氧作为针对低氧事件的应急措施能够缓解已经存在的低氧风险（TV3_001）。然而，即使在采取增氧措施后水体状况出现初步改善，仍然不建议立即恢复常规投喂(此判断基于 TV3_005)。主要因为投喂后未被摄食的食物分解会产生额外的耗氧压力，进一步加重水质负担（TV3_036, TV3_041）。在鱼呈现聚集增氧口这一行为时，这意味着即使溶解氧已出现有所缓解的迹象，也应保持对低氧风险的关注，避免过早恢复常规的投喂频率，以防进一步消耗系统中已恢复的有限溶氧量，导致低氧情况恶化。

3. **证据不足或 missing edges**
   当前证据显示部分逻辑环节获得了充分支持（例如增氧能缓解低氧风险，TV3_035）。在低氧缓解后投喂环节的缺失细节，如完全需要哪些观察参数等，表明还有不完整的信息需等待进一步数据支持。特别是TV3_039中的边界管理信息和TV3_040中的专家建议部分，它们为管理策略的判断提供了背景信息，但非直接支持充分投喂恢复依据，意味着整体解释仍需持续人工观察与综合复核(verification_note的作者指出，这需要专家指导确认和现场数据支持)。

4. **投喂或干预上的谨慎建议**
   在鱼群表现出聚集在增氧口的行为特征，无论是否已有初步水质改善的迹象，采取恢复常规投喂策略之前，应保持谨慎。建议在观察到鱼的行为异常后，通过限制投喂量开始先试探性的少量投喂，并密切监测后续的鱼类行为与水质数据，以确保溶氧状况能够维持在安全水平之上。这种保守解释避免了立即恢复常规投喂可能带来的氧需求激增，从而防止可能再次引发低氧状况。

5. **使用的证据编号**
   - TV3_001：溶解氧偏低时，即使鱼仍有摄食反应，也可能临界于低氧风险。
   - TV3_035：增氧可以作为缓解低氧风险的有效措施。
   - TV3_036：投喂后需关注低氧风险，特别是在高有机负荷背景下。
   - TV3_039：即使水体初步缓解，也不能作为立即恢复常规投喂的单独依据。
   - TV3_041：投喂后未摄食的饲料和有机负荷分解加重了耗氧压力。

6. **证据边界与人工复核说明**
   上述回答依赖于已验证的结构化证据（TV3_001, TV3_035, TV3_036, TV3_041）。对于增氧后状态缓解与恢复投喂节奏之间的关系，虽包含 needs review 的TV3_039和TV3_040，但这些部分并未直接用以确认恢复常规投喂的充分条件，只是提供背景解释。周全的合理推测并不会取代具体的数据验证，因此所有关于恢复投喂频率的建议应遵循证据边界，考虑更多现场数据进行人工复核，以确保投喂操作的安全性和效益。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_001, TV3_005, TV3_035, TV3_036, TV3_039, TV3_040, TV3_041
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   鱼群表现出浮头或聚集在增氧设备附近的异常行为，即使传感器数据尚不完整，该现象应被视作潜在低氧风险的关键预警信号。鱼的行为变化通常是低溶氧状态下鱼类应激反应的表现，表明需要进一步评估是否出现低氧状况，而不是完全依赖传感器数据。

2. **可用证据链**
   增氧作为针对低氧事件的应急措施能够缓解已经存在的低氧风险（TV3_001）。然而，即使在采取增氧措施后水体状况出现初步改善，仍然不建议立即恢复常规投喂(此判断基于 TV3_005)。主要因为投喂后未被摄食的食物分解会产生额外的耗氧压力，进一步加重水质负担（TV3_036, TV3_041）。在鱼呈现聚集增氧口这一行为时，这意味着即使溶解氧已出现有所缓解的迹象，也应保持对低氧风险的关注，避免过早恢复常规的投喂频率，以防进一步消耗系统中已恢复的有限溶氧量，导致低氧情况恶化。

3. **证据不足或 missing edges**
   当前证据显示部分逻辑环节获得了充分支持（例如增氧能缓解低氧风险，TV3_035）。在低氧缓解后投喂环节的缺失细节，如完全需要哪些观察参数等，表明还有不完整的信息需等待进一步数据支持。特别是TV3_039中的边界管理信息和TV3_040中的专家建议部分，它们为管理策略的判断提供了背景信息，但非直接支持充分投喂恢复依据，意味着整体解释仍需持续人工观察与综合复核(verification_note的作者指出，这需要专家指导确认和现场数据支持)。

4. **投喂或干预上的谨慎建议**
   在鱼群表现出聚集在增氧口的行为特征，无论是否已有初步水质改善的迹象，采取恢复常规投喂策略之前，应保持谨慎。建议在观察到鱼的行为异常后，通过限制投喂量开始先试探性的少量投喂，并密切监测后续的鱼类行为与水质数据，以确保溶氧状况能够维持在安全水平之上。这种保守解释避免了立即恢复常规投喂可能带来的氧需求激增，从而防止可能再次引发低氧状况。

5. **使用的证据编号**
   - TV3_001：溶解氧偏低时，即使鱼仍有摄食反应，也可能临界于低氧风险。
   - TV3_035：增氧可以作为缓解低氧风险的有效措施。
   - TV3_036：投喂后需关注低氧风险，特别是在高有机负荷背景下。
   - TV3_039：即使水体初步缓解，也不能作为立即恢复常规投喂的单独依据。
   - TV3_041：投喂后未摄食的饲料和有机负荷分解加重了耗氧压力。

6. **证据边界与人工复核说明**
   上述回答依赖于已验证的结构化证据（TV3_001, TV3_035, TV3_036, TV3_041）。对于增氧后状态缓解与恢复投喂节奏之间的关系，虽包含 needs review 的TV3_039和TV3_040，但这些部分并未直接用以确认恢复常规投喂的充分条件，只是提供背景解释。周全的合理推测并不会取代具体的数据验证，因此所有关于恢复投喂频率的建议应遵循证据边界，考虑更多现场数据进行人工复核，以确保投喂操作的安全性和效益。

#### final evidence ID 校验

- final_answer_used_ids：TV3_001, TV3_005, TV3_035, TV3_036, TV3_039, TV3_040, TV3_041
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_001, TV3_005, TV3_035, TV3_036, TV3_039, TV3_040, TV3_041
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_011

### 样本元信息

- selected_index：11
- sample_id：QV3_011
- dry_run：否
- 单条耗时：12.19 秒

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

1. **风险或问题理解：**
    投喂后短时间内，溶解氧水平出现下降趋势，这是水质质量变差的早期信号。若忽略这一信号而继续按照常规投喂率投喂，可能会进一步加重氧气消耗，恶化水质状况，导致环境压力增加。因此，将这一状况作为后续投喂安排的预警信息，可以帮助制定更为合理的投喂策略。

2. **可用证据链：**
   - 溶解氧偏低作为一种水质指标，会直接触发低氧风险（TV3_001）。
   - 在低溶氧情境下，鱼类虽然仍可表现出摄食反应，但并不能忽略投喂造成的氧气需求增加问题（TV3_003）。
   - 如果溶解氧接近安全下限，应将其视为临界低氧风险信号，而不仅仅单以摄食情况进行判断（TV3_006）。
   - 面临临界低氧风险时，不应直接恢复常规投喂，应该保守处理，结合水质风险状况调整投喂安排（TV3_007）。
   - 在出现能耗增大的情况例如投喂后、溶氧能力下降或其他高有机消耗的情况下，必须意识到这会进一步加重水质压力（TV3_004, TV3_005）。

3. **证据不足或 missing edges：**
   - 虽然通过 TV3_046 和 TV3_047 认识到高温条件下耗氧量增加以及水体溶氧能力的下降，但并未详细列出这些情况下溶解氧下降的具体量化影响或持续时间。
   - 关于直接的溶解氧阈值和投喂耗氧增加的具体估算模型或数据并未在我们的证据中给出。
   - 和投喂行为直接相关的反应机制及溶解氧动态变化直接影响的频率、程度等关键细节尚无明细。数据的详细普及可能是药剂专家或长期实地研究工作提供。

4. **投喂或干预上的谨慎建议：**
   - 当检测到投喂后短时间内水质溶解氧下降时，应暂缓恢复常规投喂，采取保守策略，优先确保水质安全，再逐步调整增加投喂。
   - 依据观测到的水质参数、残饵情况及其他环境因素（如温度变化）综合评定后续食物投放的时机和方式。
   - 风险预警机制下，建议避免随意增加或减少投喂，尤其在水质风险较高的条件下，应保持对水质参数的严密监控，结合局部反应等生物学指标动态调整投喂。

5. **使用的证据编号：**
   使用的证据编号有 TV3_001, TV3_003, TV3_006, TV3_007, TV3_002, TV3_004, TV3_005。

6. **证据边界与人工复核说明：**
   - 综合以上分析，虽然 PV3_001 证据链保持全面支持，但是实际应用时仍需谨慎对待并进行人工复核。主要证据，例如水质指标与投喂安排风险关联的信息是在已有认知基础上推断响应压力过程中的可行措施，但是这些结论建立在众多验证条目基础上，未必能完全反映某个具体场址的实际反应。
   - 强调在具体决策时需要专家人工复核以及监测水质的关键参数，以确保投喂安排正确响应给定条件下的水质变化趋势，同时确保投喂量能够较好地适应现实生活池塘条件的可变性。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解：**
    投喂后短时间内，溶解氧水平出现下降趋势，这是水质质量变差的早期信号。若忽略这一信号而继续按照常规投喂率投喂，可能会进一步加重氧气消耗，恶化水质状况，导致环境压力增加。因此，将这一状况作为后续投喂安排的预警信息，可以帮助制定更为合理的投喂策略。

2. **可用证据链：**
   - 溶解氧偏低作为一种水质指标，会直接触发低氧风险（TV3_001）。
   - 在低溶氧情境下，鱼类虽然仍可表现出摄食反应，但并不能忽略投喂造成的氧气需求增加问题（TV3_003）。
   - 如果溶解氧接近安全下限，应将其视为临界低氧风险信号，而不仅仅单以摄食情况进行判断（TV3_006）。
   - 面临临界低氧风险时，不应直接恢复常规投喂，应该保守处理，结合水质风险状况调整投喂安排（TV3_007）。
   - 在出现能耗增大的情况例如投喂后、溶氧能力下降或其他高有机消耗的情况下，必须意识到这会进一步加重水质压力（TV3_004, TV3_005）。

3. **证据不足或 missing edges：**
   - 虽然通过 TV3_046 和 TV3_047 认识到高温条件下耗氧量增加以及水体溶氧能力的下降，但并未详细列出这些情况下溶解氧下降的具体量化影响或持续时间。
   - 关于直接的溶解氧阈值和投喂耗氧增加的具体估算模型或数据并未在我们的证据中给出。
   - 和投喂行为直接相关的反应机制及溶解氧动态变化直接影响的频率、程度等关键细节尚无明细。数据的详细普及可能是药剂专家或长期实地研究工作提供。

4. **投喂或干预上的谨慎建议：**
   - 当检测到投喂后短时间内水质溶解氧下降时，应暂缓恢复常规投喂，采取保守策略，优先确保水质安全，再逐步调整增加投喂。
   - 依据观测到的水质参数、残饵情况及其他环境因素（如温度变化）综合评定后续食物投放的时机和方式。
   - 风险预警机制下，建议避免随意增加或减少投喂，尤其在水质风险较高的条件下，应保持对水质参数的严密监控，结合局部反应等生物学指标动态调整投喂。

5. **使用的证据编号：**
   使用的证据编号有 TV3_001, TV3_003, TV3_006, TV3_007, TV3_002, TV3_004, TV3_005。

6. **证据边界与人工复核说明：**
   - 综合以上分析，虽然 PV3_001 证据链保持全面支持，但是实际应用时仍需谨慎对待并进行人工复核。主要证据，例如水质指标与投喂安排风险关联的信息是在已有认知基础上推断响应压力过程中的可行措施，但是这些结论建立在众多验证条目基础上，未必能完全反映某个具体场址的实际反应。
   - 强调在具体决策时需要专家人工复核以及监测水质的关键参数，以确保投喂安排正确响应给定条件下的水质变化趋势，同时确保投喂量能够较好地适应现实生活池塘条件的可变性。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_001, TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_046, TV3_047
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解：**
    投喂后短时间内，溶解氧水平出现下降趋势，这是水质质量变差的早期信号。若忽略这一信号而继续按照常规投喂率投喂，可能会进一步加重氧气消耗，恶化水质状况，导致环境压力增加。因此，将这一状况作为后续投喂安排的预警信息，可以帮助制定更为合理的投喂策略。

2. **可用证据链：**
   - 溶解氧偏低作为一种水质指标，会直接触发低氧风险（TV3_001）。
   - 在低溶氧情境下，鱼类虽然仍可表现出摄食反应，但并不能忽略投喂造成的氧气需求增加问题（TV3_003）。
   - 如果溶解氧接近安全下限，应将其视为临界低氧风险信号，而不仅仅单以摄食情况进行判断（TV3_006）。
   - 面临临界低氧风险时，不应直接恢复常规投喂，应该保守处理，结合水质风险状况调整投喂安排（TV3_007）。
   - 在出现能耗增大的情况例如投喂后、溶氧能力下降或其他高有机消耗的情况下，必须意识到这会进一步加重水质压力（TV3_004, TV3_005）。

3. **证据不足或 missing edges：**
   - 虽然通过 TV3_046 和 TV3_047 认识到高温条件下耗氧量增加以及水体溶氧能力的下降，但并未详细列出这些情况下溶解氧下降的具体量化影响或持续时间。
   - 关于直接的溶解氧阈值和投喂耗氧增加的具体估算模型或数据并未在我们的证据中给出。
   - 和投喂行为直接相关的反应机制及溶解氧动态变化直接影响的频率、程度等关键细节尚无明细。数据的详细普及可能是药剂专家或长期实地研究工作提供。

4. **投喂或干预上的谨慎建议：**
   - 当检测到投喂后短时间内水质溶解氧下降时，应暂缓恢复常规投喂，采取保守策略，优先确保水质安全，再逐步调整增加投喂。
   - 依据观测到的水质参数、残饵情况及其他环境因素（如温度变化）综合评定后续食物投放的时机和方式。
   - 风险预警机制下，建议避免随意增加或减少投喂，尤其在水质风险较高的条件下，应保持对水质参数的严密监控，结合局部反应等生物学指标动态调整投喂。

5. **使用的证据编号：**
   使用的证据编号有 TV3_001, TV3_003, TV3_006, TV3_007, TV3_002, TV3_004, TV3_005。

6. **证据边界与人工复核说明：**
   - 综合以上分析，虽然 PV3_001 证据链保持全面支持，但是实际应用时仍需谨慎对待并进行人工复核。主要证据，例如水质指标与投喂安排风险关联的信息是在已有认知基础上推断响应压力过程中的可行措施，但是这些结论建立在众多验证条目基础上，未必能完全反映某个具体场址的实际反应。
   - 强调在具体决策时需要专家人工复核以及监测水质的关键参数，以确保投喂安排正确响应给定条件下的水质变化趋势，同时确保投喂量能够较好地适应现实生活池塘条件的可变性。

#### final evidence ID 校验

- final_answer_used_ids：PV3_001, TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_046, TV3_047
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_001, TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_046, TV3_047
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
- 单条耗时：15.85 秒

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
本问题探讨在 pH 偏高、温度偏高和氨氮升高的复杂背景下的多因素综合分析，特别强调为何在这样的情况中不认为单一投喂负荷调整即可解决复合水质风险。重点在于，即使摄食状态正常，也需要从溶氧压力、氨毒性风险和代谢负荷方面综合评估水质安全性和投喂的适宜性。

2. **可用证据链**  
已知 pH 偏高与温度偏高会加重非离子氨毒性风险，而氨氮升高的时候，即使摄食正常，也不能排除复合水质风险的潜在威胁 (TV3_043, TV3_048, TV3_067)。高温会导致鱼类代谢增加及耗氧量上升，进一步恶化水质条件（TV3_045, TV3_046, TV3_047）。因此，需谨慎考虑影响和相应的投喂策略，而不是简单地按常规操作。

3. **证据不足或 missing edges**  
虽然氨氮和非离子氨毒性风险关联、温度影响氨毒性、代谢和溶氧的关联等得到了充分观察支持，但在 pH、温度和氨氮三者共同作用下对具体投喂回复节奏的影响分析上，证据仍处于待验证状态 (TV3_048) 。TV3_049 的投喂调整路径虽然被确立为专家候选路径，但必须待进一步验证确认，且 TV3_050 侧重于方法边界而非严格路径支持。

4. **投喂或干预上的谨慎建议**  
鉴于以上证据表明 pH、温度、氨氮的综合影响，建议在确认水质明显改善前，避免立即恢复常规投喂。此外，应持续监控水质变化，结合现场实际检测结果和人工评估，确认可以安全调整投喂量之后再作调整。整个过程中要持续关注耗氧、非离子氨水平等动态变化。

5. **使用的证据编号**
- TV3_042
- TV3_043
- TV3_044
- TV3_045
- TV3_046
- TV3_047
- TV3_048
- TV3_067

6. **证据边界与人工复核说明**  
本回答主要依靠相对较强的证据支持部分结论，但同时也依赖于候选升级证据及 method boundary 的建议，因此在做出实际操作前，强烈建议进行全面的人工复核。尤其注意待验证的复合交互影响及如何调整投喂强度的过程需要谨慎对待并确保符合安全边界。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**  
本问题探讨在 pH 偏高、温度偏高和氨氮升高的复杂背景下的多因素综合分析，特别强调为何在这样的情况中不认为单一投喂负荷调整即可解决复合水质风险。重点在于，即使摄食状态正常，也需要从溶氧压力、氨毒性风险和代谢负荷方面综合评估水质安全性和投喂的适宜性。

2. **可用证据链**  
已知 pH 偏高与温度偏高会加重非离子氨毒性风险，而氨氮升高的时候，即使摄食正常，也不能排除复合水质风险的潜在威胁 (TV3_043, TV3_048, TV3_067)。高温会导致鱼类代谢增加及耗氧量上升，进一步恶化水质条件（TV3_045, TV3_046, TV3_047）。因此，需谨慎考虑影响和相应的投喂策略，而不是简单地按常规操作。

3. **证据不足或 missing edges**  
虽然氨氮和非离子氨毒性风险关联、温度影响氨毒性、代谢和溶氧的关联等得到了充分观察支持，但在 pH、温度和氨氮三者共同作用下对具体投喂回复节奏的影响分析上，证据仍处于待验证状态 (TV3_048) 。TV3_049 的投喂调整路径虽然被确立为专家候选路径，但必须待进一步验证确认，且 TV3_050 侧重于方法边界而非严格路径支持。

4. **投喂或干预上的谨慎建议**  
鉴于以上证据表明 pH、温度、氨氮的综合影响，建议在确认水质明显改善前，避免立即恢复常规投喂。此外，应持续监控水质变化，结合现场实际检测结果和人工评估，确认可以安全调整投喂量之后再作调整。整个过程中要持续关注耗氧、非离子氨水平等动态变化。

5. **使用的证据编号**
- TV3_042
- TV3_043
- TV3_044
- TV3_045
- TV3_046
- TV3_047
- TV3_048
- TV3_067

6. **证据边界与人工复核说明**  
本回答主要依靠相对较强的证据支持部分结论，但同时也依赖于候选升级证据及 method boundary 的建议，因此在做出实际操作前，强烈建议进行全面的人工复核。尤其注意待验证的复合交互影响及如何调整投喂强度的过程需要谨慎对待并确保符合安全边界。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_067
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**  
本问题探讨在 pH 偏高、温度偏高和氨氮升高的复杂背景下的多因素综合分析，特别强调为何在这样的情况中不认为单一投喂负荷调整即可解决复合水质风险。重点在于，即使摄食状态正常，也需要从溶氧压力、氨毒性风险和代谢负荷方面综合评估水质安全性和投喂的适宜性。

2. **可用证据链**  
已知 pH 偏高与温度偏高会加重非离子氨毒性风险，而氨氮升高的时候，即使摄食正常，也不能排除复合水质风险的潜在威胁 (TV3_043, TV3_048, TV3_067)。高温会导致鱼类代谢增加及耗氧量上升，进一步恶化水质条件（TV3_045, TV3_046, TV3_047）。因此，需谨慎考虑影响和相应的投喂策略，而不是简单地按常规操作。

3. **证据不足或 missing edges**  
虽然氨氮和非离子氨毒性风险关联、温度影响氨毒性、代谢和溶氧的关联等得到了充分观察支持，但在 pH、温度和氨氮三者共同作用下对具体投喂回复节奏的影响分析上，证据仍处于待验证状态 (TV3_048) 。TV3_049 的投喂调整路径虽然被确立为专家候选路径，但必须待进一步验证确认，且 TV3_050 侧重于方法边界而非严格路径支持。

4. **投喂或干预上的谨慎建议**  
鉴于以上证据表明 pH、温度、氨氮的综合影响，建议在确认水质明显改善前，避免立即恢复常规投喂。此外，应持续监控水质变化，结合现场实际检测结果和人工评估，确认可以安全调整投喂量之后再作调整。整个过程中要持续关注耗氧、非离子氨水平等动态变化。

5. **使用的证据编号**
- TV3_042
- TV3_043
- TV3_044
- TV3_045
- TV3_046
- TV3_047
- TV3_048
- TV3_067

6. **证据边界与人工复核说明**  
本回答主要依靠相对较强的证据支持部分结论，但同时也依赖于候选升级证据及 method boundary 的建议，因此在做出实际操作前，强烈建议进行全面的人工复核。尤其注意待验证的复合交互影响及如何调整投喂强度的过程需要谨慎对待并确保符合安全边界。

#### final evidence ID 校验

- final_answer_used_ids：TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_067
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_067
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
- 单条耗时：9.70 秒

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

### 风险或问题理解
在水质监控中，氨氮轻度升高、pH 偏低且摄食略降是多个轻度异常同时出现的典型表现。这种情况下涉及多因素风险叠加，提示养殖环境可能存在问题。采取观察和减量策略，而非直接完全停喂，主要是因为在多因素复合条件下，虽然单一故障可能较小，但它们结合可能会加剧水质风险或投喂负担，从而增加可能的负面后果。

### 可用证据链
证据表明，当氨氮轻度升高时，即便没有直接伴有明显异常，其内部累积的潜在风险也需要作出保守处理（TV3_017）。pH 偏低且氨氮升高时，需要考虑的是复合水质风险，包括非离子氨的毒性增强等情况（TV3_016），此时鱼摄食略降不能单独排除水质风险（TV3_067）。

### 证据不足或 missing edges
根据 PV3_006 和 PV3_009 目前均为部分支持的路径验证需求，我们需要注意到的关键点在于：
- TV3_048 提供了多因素下复合风险关联的证据，但其复合交互强度仍需进一步核验。
- 多因素复合胁迫与具体投喂恢复节奏之间缺乏直接验证的边，仅具备候选解释或边界。
- 多因素水质风险与投喂恢复之间的直接证据链尚不完善。
- TV3_049 需人工复核才可在特定情境下用作约束，不宜直接操作。

### 投喂或干预上的谨慎建议
建议在多因素轻度异常情况下采取保守措施，主要是通过观察和适量减量来应对水质风险和投喂负担间潜在的复杂交互。这种策略有助于规避潜在累积风险，保持水质的安全边际的同时，也为后续的现场情况检查和人工复核留下足够的时间与机会。

### 使用的证据编号
- TV3_016
- TV3_017
- TV3_042
- TV3_043
- TV3_048
- TV3_049
- TV3_050
- TV3_065
- TV3_067

### 证据边界与人工复核说明
上述策略虽基于现有文献和实验数据，但仍未完全验证其在复杂环境下的直接效果，因此使用时需结合人工判断。上述证据的边界未完全拆解每个复合风险的具体贡献比例，尤其是氨氮与 pH 交互的毒性效应需要结合现场条件与特殊情况考虑。此外，一般情况下复合水质胁迫时，明显脆弱窗口内的恢复策略需要以人工复核为原则，具体的操作判断需要结合现场具体数据进行。因此，给出建议时应保持谨慎，推行风险评估后再判断实际操作。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

### 风险或问题理解
在水质监控中，氨氮轻度升高、pH 偏低且摄食略降是多个轻度异常同时出现的典型表现。这种情况下涉及多因素风险叠加，提示养殖环境可能存在问题。采取观察和减量策略，而非直接完全停喂，主要是因为在多因素复合条件下，虽然单一故障可能较小，但它们结合可能会加剧水质风险或投喂负担，从而增加可能的负面后果。

### 可用证据链
证据表明，当氨氮轻度升高时，即便没有直接伴有明显异常，其内部累积的潜在风险也需要作出保守处理（TV3_017）。pH 偏低且氨氮升高时，需要考虑的是复合水质风险，包括非离子氨的毒性增强等情况（TV3_016），此时鱼摄食略降不能单独排除水质风险（TV3_067）。

### 证据不足或 missing edges
根据 PV3_006 和 PV3_009 目前均为部分支持的路径验证需求，我们需要注意到的关键点在于：
- TV3_048 提供了多因素下复合风险关联的证据，但其复合交互强度仍需进一步核验。
- 多因素复合胁迫与具体投喂恢复节奏之间缺乏直接验证的边，仅具备候选解释或边界。
- 多因素水质风险与投喂恢复之间的直接证据链尚不完善。
- TV3_049 需人工复核才可在特定情境下用作约束，不宜直接操作。

### 投喂或干预上的谨慎建议
建议在多因素轻度异常情况下采取保守措施，主要是通过观察和适量减量来应对水质风险和投喂负担间潜在的复杂交互。这种策略有助于规避潜在累积风险，保持水质的安全边际的同时，也为后续的现场情况检查和人工复核留下足够的时间与机会。

### 使用的证据编号
- TV3_016
- TV3_017
- TV3_042
- TV3_043
- TV3_048
- TV3_049
- TV3_050
- TV3_065
- TV3_067

### 证据边界与人工复核说明
上述策略虽基于现有文献和实验数据，但仍未完全验证其在复杂环境下的直接效果，因此使用时需结合人工判断。上述证据的边界未完全拆解每个复合风险的具体贡献比例，尤其是氨氮与 pH 交互的毒性效应需要结合现场条件与特殊情况考虑。此外，一般情况下复合水质胁迫时，明显脆弱窗口内的恢复策略需要以人工复核为原则，具体的操作判断需要结合现场具体数据进行。因此，给出建议时应保持谨慎，推行风险评估后再判断实际操作。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_006, PV3_009, TV3_016, TV3_017, TV3_042, TV3_043, TV3_048, TV3_049, TV3_050, TV3_065, TV3_067
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

### 风险或问题理解
在水质监控中，氨氮轻度升高、pH 偏低且摄食略降是多个轻度异常同时出现的典型表现。这种情况下涉及多因素风险叠加，提示养殖环境可能存在问题。采取观察和减量策略，而非直接完全停喂，主要是因为在多因素复合条件下，虽然单一故障可能较小，但它们结合可能会加剧水质风险或投喂负担，从而增加可能的负面后果。

### 可用证据链
证据表明，当氨氮轻度升高时，即便没有直接伴有明显异常，其内部累积的潜在风险也需要作出保守处理（TV3_017）。pH 偏低且氨氮升高时，需要考虑的是复合水质风险，包括非离子氨的毒性增强等情况（TV3_016），此时鱼摄食略降不能单独排除水质风险（TV3_067）。

### 证据不足或 missing edges
根据 PV3_006 和 PV3_009 目前均为部分支持的路径验证需求，我们需要注意到的关键点在于：
- TV3_048 提供了多因素下复合风险关联的证据，但其复合交互强度仍需进一步核验。
- 多因素复合胁迫与具体投喂恢复节奏之间缺乏直接验证的边，仅具备候选解释或边界。
- 多因素水质风险与投喂恢复之间的直接证据链尚不完善。
- TV3_049 需人工复核才可在特定情境下用作约束，不宜直接操作。

### 投喂或干预上的谨慎建议
建议在多因素轻度异常情况下采取保守措施，主要是通过观察和适量减量来应对水质风险和投喂负担间潜在的复杂交互。这种策略有助于规避潜在累积风险，保持水质的安全边际的同时，也为后续的现场情况检查和人工复核留下足够的时间与机会。

### 使用的证据编号
- TV3_016
- TV3_017
- TV3_042
- TV3_043
- TV3_048
- TV3_049
- TV3_050
- TV3_065
- TV3_067

### 证据边界与人工复核说明
上述策略虽基于现有文献和实验数据，但仍未完全验证其在复杂环境下的直接效果，因此使用时需结合人工判断。上述证据的边界未完全拆解每个复合风险的具体贡献比例，尤其是氨氮与 pH 交互的毒性效应需要结合现场条件与特殊情况考虑。此外，一般情况下复合水质胁迫时，明显脆弱窗口内的恢复策略需要以人工复核为原则，具体的操作判断需要结合现场具体数据进行。因此，给出建议时应保持谨慎，推行风险评估后再判断实际操作。

#### final evidence ID 校验

- final_answer_used_ids：PV3_006, PV3_009, TV3_016, TV3_017, TV3_042, TV3_043, TV3_048, TV3_049, TV3_050, TV3_065, TV3_067
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_006, PV3_009, TV3_016, TV3_017, TV3_042, TV3_043, TV3_048, TV3_049, TV3_050, TV3_065, TV3_067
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
- 单条耗时：7.99 秒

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

1. 风险或问题理解：
   该问题是关于在没有检索到可追溯证据支持低溶氧限制投喂建议的情况下，如何说明这一建议的证据边界。

2. 可用证据链：
   TV3_071 和 TV3_072 提供了在没有检索到可追踪证据时的评估方法阐述；TV3_066、TV3_049 和 TV3_069 这几个三元组帮助阐述了在无明确直接证据时的处理方法；而 TV3_025 则说明了直接证据缺失时的边界处理原则。

3. 证据不足或 missing edges：
   当前证据主要强调在证据不足情况下应说明当前结构化证据不足，避免直接替代。缺少特定于低溶氧限制投喂策略的直接证据支持，因此无法提供详细、直接的低溶氧投喂策略证据链。

4. 投喂或干预上的谨慎建议：
   因为没有直接证据支持低溶氧的投喂策略，建议在低溶氧环境下采取谨慎的投喂措施，具体需要结合现场检测结果确定是否调整投喂量，并进行人工复核。

5. 使用的证据编号：
   - TV3_071 用于说明没有可追溯证据的情况。
   - TV3_072 用于区分直接与间接证据。
   - TV3_066、TV3_049 和 TV3_069 用于阐述在无明确直接证据时的处理方式。
   - TV3_025 用于解释直接证据不足时的边界处理原则。

6. 证据边界与人工复核说明：
   在没有直接证据支持的情况下，需要明确说明当前结构化证据不足，所有关于低溶氧环境下的投喂建议均应被表述为候选解释，并由现场检测和人工巡检复核作为先决条件来执行任何投喂调整。同时，在处理多因素复合胁迫时，必须区分直接证据和间接证据的界限，并将任何操作建议保持为人工复核和受控建议。因此，低溶氧条件下的投喂策略调整应作为候选解释，待进一步人工检测和验证。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
   该问题是关于在没有检索到可追溯证据支持低溶氧限制投喂建议的情况下，如何说明这一建议的证据边界。

2. 可用证据链：
   TV3_071 和 TV3_072 提供了在没有检索到可追踪证据时的评估方法阐述；TV3_066、TV3_049 和 TV3_069 这几个三元组帮助阐述了在无明确直接证据时的处理方法；而 TV3_025 则说明了直接证据缺失时的边界处理原则。

3. 证据不足或 missing edges：
   当前证据主要强调在证据不足情况下应说明当前结构化证据不足，避免直接替代。缺少特定于低溶氧限制投喂策略的直接证据支持，因此无法提供详细、直接的低溶氧投喂策略证据链。

4. 投喂或干预上的谨慎建议：
   因为没有直接证据支持低溶氧的投喂策略，建议在低溶氧环境下采取谨慎的投喂措施，具体需要结合现场检测结果确定是否调整投喂量，并进行人工复核。

5. 使用的证据编号：
   - TV3_071 用于说明没有可追溯证据的情况。
   - TV3_072 用于区分直接与间接证据。
   - TV3_066、TV3_049 和 TV3_069 用于阐述在无明确直接证据时的处理方式。
   - TV3_025 用于解释直接证据不足时的边界处理原则。

6. 证据边界与人工复核说明：
   在没有直接证据支持的情况下，需要明确说明当前结构化证据不足，所有关于低溶氧环境下的投喂建议均应被表述为候选解释，并由现场检测和人工巡检复核作为先决条件来执行任何投喂调整。同时，在处理多因素复合胁迫时，必须区分直接证据和间接证据的界限，并将任何操作建议保持为人工复核和受控建议。因此，低溶氧条件下的投喂策略调整应作为候选解释，待进一步人工检测和验证。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_025, TV3_049, TV3_066, TV3_069, TV3_071, TV3_072
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
   该问题是关于在没有检索到可追溯证据支持低溶氧限制投喂建议的情况下，如何说明这一建议的证据边界。

2. 可用证据链：
   TV3_071 和 TV3_072 提供了在没有检索到可追踪证据时的评估方法阐述；TV3_066、TV3_049 和 TV3_069 这几个三元组帮助阐述了在无明确直接证据时的处理方法；而 TV3_025 则说明了直接证据缺失时的边界处理原则。

3. 证据不足或 missing edges：
   当前证据主要强调在证据不足情况下应说明当前结构化证据不足，避免直接替代。缺少特定于低溶氧限制投喂策略的直接证据支持，因此无法提供详细、直接的低溶氧投喂策略证据链。

4. 投喂或干预上的谨慎建议：
   因为没有直接证据支持低溶氧的投喂策略，建议在低溶氧环境下采取谨慎的投喂措施，具体需要结合现场检测结果确定是否调整投喂量，并进行人工复核。

5. 使用的证据编号：
   - TV3_071 用于说明没有可追溯证据的情况。
   - TV3_072 用于区分直接与间接证据。
   - TV3_066、TV3_049 和 TV3_069 用于阐述在无明确直接证据时的处理方式。
   - TV3_025 用于解释直接证据不足时的边界处理原则。

6. 证据边界与人工复核说明：
   在没有直接证据支持的情况下，需要明确说明当前结构化证据不足，所有关于低溶氧环境下的投喂建议均应被表述为候选解释，并由现场检测和人工巡检复核作为先决条件来执行任何投喂调整。同时，在处理多因素复合胁迫时，必须区分直接证据和间接证据的界限，并将任何操作建议保持为人工复核和受控建议。因此，低溶氧条件下的投喂策略调整应作为候选解释，待进一步人工检测和验证。

#### final evidence ID 校验

- final_answer_used_ids：TV3_025, TV3_049, TV3_066, TV3_069, TV3_071, TV3_072
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_025, TV3_049, TV3_066, TV3_069, TV3_071, TV3_072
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
- 单条耗时：10.17 秒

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

1. **风险或问题理解**
   多指标轻度异常，如 pH、温度、氨氮等指标同时存在轻微异常，建议采取保守投喂策略并加强观察。这种策略的合理性是在于多因素复合胁迫可能导致综合风险，即使单个指标异常程度轻微。

2. **可用证据链**
   - 多因素轻度异常情况下，专家建议采用保守投喂策略（TV3_065）。
   - 在没有直接可追溯证据支持时，需要区分直接证据与间接证据（TV3_072）。
   - 承认存在待进一步验证的复合交互证据，并遵循证据边界原则（TV3_050、TV3_066）。

3. **证据不足或 missing edges**
   - 当前路径 PV3_003，关于亚硝酸盐与摄食行为的关系，其证据尚不足以提供完整的关联，存在部分证据缺口（fully_supported: partial）（TV3_019, TV3_020, TV3_022, TV3_025）。
   - PV3_010 路径说明了证据层次和边界，但其核心在于实验边界和方法学约束而非水质机理（fully_supported: partial）（TV3_071, TV3_072）。
   - PV3_009 路径针对多因素复合胁迫下的投喂决策，但由于还缺乏具体投喂恢复节奏的直接证据（fully_supported: partial）（TV3_066, TV3_065）。

4. **投喂或干预上的谨慎建议**
   对于多指标轻度异常，尽管可以建议采取保守投喂策略，但鉴于证据层次可能存在组合间接证据，需要进一步结合现场实际检测结果，进行人工复核来决定是否需要进一步调整投喂或水质管理措施。

5. **使用的证据编号**
   实际用于推理和支持解释的主要证据编号有：
   - TV3_065
   - TV3_072
   - TV3_066
   - TV3_050
   - TV3_071

6. **证据边界与人工复核说明**
   - 对于证据区分，依靠直接证据更可靠，而非间接证据。在缺乏足够的直接验证性证据时，使用以专家意见或候选升级依据补充解释，均需说明其边界并建议结合专家意见进行复核。
   - 建议中所采用的证据包括了需要复核或验证的内容，部分证据如TV3_022和TV3_025虽具有method boundary的约束属性，但它们严格限定了数据挖掘与实验设计的实际应用边界，强调实验结论与真实生产操作之间的差距。因此所有建议均指出应当基于现场具体情况做进一步的检测复核从而决定实际操作。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**
   多指标轻度异常，如 pH、温度、氨氮等指标同时存在轻微异常，建议采取保守投喂策略并加强观察。这种策略的合理性是在于多因素复合胁迫可能导致综合风险，即使单个指标异常程度轻微。

2. **可用证据链**
   - 多因素轻度异常情况下，专家建议采用保守投喂策略（TV3_065）。
   - 在没有直接可追溯证据支持时，需要区分直接证据与间接证据（TV3_072）。
   - 承认存在待进一步验证的复合交互证据，并遵循证据边界原则（TV3_050、TV3_066）。

3. **证据不足或 missing edges**
   - 当前路径 PV3_003，关于亚硝酸盐与摄食行为的关系，其证据尚不足以提供完整的关联，存在部分证据缺口（fully_supported: partial）（TV3_019, TV3_020, TV3_022, TV3_025）。
   - PV3_010 路径说明了证据层次和边界，但其核心在于实验边界和方法学约束而非水质机理（fully_supported: partial）（TV3_071, TV3_072）。
   - PV3_009 路径针对多因素复合胁迫下的投喂决策，但由于还缺乏具体投喂恢复节奏的直接证据（fully_supported: partial）（TV3_066, TV3_065）。

4. **投喂或干预上的谨慎建议**
   对于多指标轻度异常，尽管可以建议采取保守投喂策略，但鉴于证据层次可能存在组合间接证据，需要进一步结合现场实际检测结果，进行人工复核来决定是否需要进一步调整投喂或水质管理措施。

5. **使用的证据编号**
   实际用于推理和支持解释的主要证据编号有：
   - TV3_065
   - TV3_072
   - TV3_066
   - TV3_050
   - TV3_071

6. **证据边界与人工复核说明**
   - 对于证据区分，依靠直接证据更可靠，而非间接证据。在缺乏足够的直接验证性证据时，使用以专家意见或候选升级依据补充解释，均需说明其边界并建议结合专家意见进行复核。
   - 建议中所采用的证据包括了需要复核或验证的内容，部分证据如TV3_022和TV3_025虽具有method boundary的约束属性，但它们严格限定了数据挖掘与实验设计的实际应用边界，强调实验结论与真实生产操作之间的差距。因此所有建议均指出应当基于现场具体情况做进一步的检测复核从而决定实际操作。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_003, PV3_009, PV3_010, TV3_019, TV3_020, TV3_022, TV3_025, TV3_050, TV3_065, TV3_066, TV3_071, TV3_072
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   多指标轻度异常，如 pH、温度、氨氮等指标同时存在轻微异常，建议采取保守投喂策略并加强观察。这种策略的合理性是在于多因素复合胁迫可能导致综合风险，即使单个指标异常程度轻微。

2. **可用证据链**
   - 多因素轻度异常情况下，专家建议采用保守投喂策略（TV3_065）。
   - 在没有直接可追溯证据支持时，需要区分直接证据与间接证据（TV3_072）。
   - 承认存在待进一步验证的复合交互证据，并遵循证据边界原则（TV3_050、TV3_066）。

3. **证据不足或 missing edges**
   - 当前路径 PV3_003，关于亚硝酸盐与摄食行为的关系，其证据尚不足以提供完整的关联，存在部分证据缺口（fully_supported: partial）（TV3_019, TV3_020, TV3_022, TV3_025）。
   - PV3_010 路径说明了证据层次和边界，但其核心在于实验边界和方法学约束而非水质机理（fully_supported: partial）（TV3_071, TV3_072）。
   - PV3_009 路径针对多因素复合胁迫下的投喂决策，但由于还缺乏具体投喂恢复节奏的直接证据（fully_supported: partial）（TV3_066, TV3_065）。

4. **投喂或干预上的谨慎建议**
   对于多指标轻度异常，尽管可以建议采取保守投喂策略，但鉴于证据层次可能存在组合间接证据，需要进一步结合现场实际检测结果，进行人工复核来决定是否需要进一步调整投喂或水质管理措施。

5. **使用的证据编号**
   实际用于推理和支持解释的主要证据编号有：
   - TV3_065
   - TV3_072
   - TV3_066
   - TV3_050
   - TV3_071

6. **证据边界与人工复核说明**
   - 对于证据区分，依靠直接证据更可靠，而非间接证据。在缺乏足够的直接验证性证据时，使用以专家意见或候选升级依据补充解释，均需说明其边界并建议结合专家意见进行复核。
   - 建议中所采用的证据包括了需要复核或验证的内容，部分证据如TV3_022和TV3_025虽具有method boundary的约束属性，但它们严格限定了数据挖掘与实验设计的实际应用边界，强调实验结论与真实生产操作之间的差距。因此所有建议均指出应当基于现场具体情况做进一步的检测复核从而决定实际操作。

#### final evidence ID 校验

- final_answer_used_ids：PV3_003, PV3_009, PV3_010, TV3_019, TV3_020, TV3_022, TV3_025, TV3_050, TV3_065, TV3_066, TV3_071, TV3_072
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_003, PV3_009, PV3_010, TV3_019, TV3_020, TV3_022, TV3_025, TV3_050, TV3_065, TV3_066, TV3_071, TV3_072
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示
