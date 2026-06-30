# v3 Evidence-Constrained Path Results

## 实验元信息

- 实验方法：evidence-constrained path
- 问题文件：aquaculture_questions_v3.tsv
- triple 文件：aquaculture_triples_v3_1_draft.tsv
- reasoning path 文件：aquaculture_reasoning_paths_v3_1_draft.md
- 输出文件：results_v3/question_evidence_constrained_results_v3_1_traceability_gate_question15.md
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
- promptfix_micro_v3_1_v3：是
- evidence_traceability_gate_v3_1：是
- 本次样本数：15
- dry_run：否
- 是否临时使用 v2 结构化知识：否
- 开始时间：2026-06-24T09:52:02
- 结束时间：2026-06-24T09:55:33
- 总耗时：211.35 秒
- 检测到风险或编号幻觉的样本数：0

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
- evidence_traceability_gate_applied：否
- 单条耗时：14.92 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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

当池塘溶解氧持续偏低时，即使鱼群的表现似乎仍有摄食反应，系统仍面临较大的低氧风险。溶解氧的不足不仅直接增加了低氧风险，还可能导致系统整体的耗氧负担增加，进一步恶化水质状态。在这种背景下，尽管鱼群似乎仍有一定摄食反应，但并不能直接作为鱼群健康且无需控制投喂量的充分证据。因此，投喂策略在这种情况下应保持保守，以避免进一步增加系统耗氧负担，从而更好地保护鱼群健康。

2. **可用证据链**

证据TV3_001显示，即使鱼群有摄食反应，当溶解氧偏低时，应该优先考虑水质风险，而不是短时摄食意愿。TV3_038指出，当溶解氧开始恢复稳定时，可以开始少量试探性投喂，但仍需观察残饵和进一步水质反馈，作为逐步恢复过程的一部分。TV3_007进一步强调，对面临临界低氧风险的系统进行常规投喂是不适宜的，应采取更加谨慎的解释和候选建议。

3. **证据不足或 missing edges**

尽管有多条证据支持投喂策略的保守性，但重要的不充分证据源自TV3_006和TV3_039。TV3_006指出了当溶解氧接近安全下限时应将之视为临界低氧风险信号，但该条目并未直接联系到具体的投喂调整建议；TV3_039强调即便增氧后初步缓解了低氧状况，也不足以立即恢复常规投喂，其本身便处于需要进一步人工复核的状态。因此，存在path PV3_001 部分证据已经充分验证（fully_supported: yes），但Path PV3_005 仍呈现为部分支持状态，需要边界解释和人工复核。

4. **投喂或干预上的谨慎建议**

建议在溶解氧仍然偏低并且鱼群展示出摄食反应的时刻，保持审慎的投喂策略。这意味着即使鱼表现出摄食积极性，也应避免即刻恢复到常规投喂量。可以先实行少量试探性投喂法，通过这种逐步的过程，结合观测鱼群的摄食、残饵及整体水质状况变化，缓慢调整投喂策略。这能有效避免由于过度投喂而加剧的耗氧压力以及相关水质风险。

5. **使用的证据编号**

TV3_001, TV3_002, TV3_006, TV3_038, TV3_039, TV3_007, TV3_008, PV3_001, PV3_005

6. **证据边界与人工复核说明**

该回答主要基于部分充分验证的证据链支持，然而在TV3_039提及的异常状况管理上仍存边界。该证据强调了即便有初步水质改善，恢复常规喂养需要基于后续持续观察与人工复核。特别地，TV3_039提醒我们，即便已采取措施恢复正常条件，也不宜立即恢复到日常的投喂水平，以免风险过早解除后反弹。因此，建议执行时应保持严格科学态度与灵活性，并结合当前水质恢复状态做进一步细致评估。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**

当池塘溶解氧持续偏低时，即使鱼群的表现似乎仍有摄食反应，系统仍面临较大的低氧风险。溶解氧的不足不仅直接增加了低氧风险，还可能导致系统整体的耗氧负担增加，进一步恶化水质状态。在这种背景下，尽管鱼群似乎仍有一定摄食反应，但并不能直接作为鱼群健康且无需控制投喂量的充分证据。因此，投喂策略在这种情况下应保持保守，以避免进一步增加系统耗氧负担，从而更好地保护鱼群健康。

2. **可用证据链**

证据TV3_001显示，即使鱼群有摄食反应，当溶解氧偏低时，应该优先考虑水质风险，而不是短时摄食意愿。TV3_038指出，当溶解氧开始恢复稳定时，可以开始少量试探性投喂，但仍需观察残饵和进一步水质反馈，作为逐步恢复过程的一部分。TV3_007进一步强调，对面临临界低氧风险的系统进行常规投喂是不适宜的，应采取更加谨慎的解释和候选建议。

3. **证据不足或 missing edges**

尽管有多条证据支持投喂策略的保守性，但重要的不充分证据源自TV3_006和TV3_039。TV3_006指出了当溶解氧接近安全下限时应将之视为临界低氧风险信号，但该条目并未直接联系到具体的投喂调整建议；TV3_039强调即便增氧后初步缓解了低氧状况，也不足以立即恢复常规投喂，其本身便处于需要进一步人工复核的状态。因此，存在path PV3_001 部分证据已经充分验证（fully_supported: yes），但Path PV3_005 仍呈现为部分支持状态，需要边界解释和人工复核。

4. **投喂或干预上的谨慎建议**

建议在溶解氧仍然偏低并且鱼群展示出摄食反应的时刻，保持审慎的投喂策略。这意味着即使鱼表现出摄食积极性，也应避免即刻恢复到常规投喂量。可以先实行少量试探性投喂法，通过这种逐步的过程，结合观测鱼群的摄食、残饵及整体水质状况变化，缓慢调整投喂策略。这能有效避免由于过度投喂而加剧的耗氧压力以及相关水质风险。

5. **使用的证据编号**

TV3_001, TV3_002, TV3_006, TV3_038, TV3_039, TV3_007, TV3_008, PV3_001, PV3_005

6. **证据边界与人工复核说明**

该回答主要基于部分充分验证的证据链支持，然而在TV3_039提及的异常状况管理上仍存边界。该证据强调了即便有初步水质改善，恢复常规喂养需要基于后续持续观察与人工复核。特别地，TV3_039提醒我们，即便已采取措施恢复正常条件，也不宜立即恢复到日常的投喂水平，以免风险过早解除后反弹。因此，建议执行时应保持严格科学态度与灵活性，并结合当前水质恢复状态做进一步细致评估。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_001, PV3_005, TV3_001, TV3_002, TV3_006, TV3_007, TV3_008, TV3_038, TV3_039
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**

当池塘溶解氧持续偏低时，即使鱼群的表现似乎仍有摄食反应，系统仍面临较大的低氧风险。溶解氧的不足不仅直接增加了低氧风险，还可能导致系统整体的耗氧负担增加，进一步恶化水质状态。在这种背景下，尽管鱼群似乎仍有一定摄食反应，但并不能直接作为鱼群健康且无需控制投喂量的充分证据。因此，投喂策略在这种情况下应保持保守，以避免进一步增加系统耗氧负担，从而更好地保护鱼群健康。

2. **可用证据链**

证据TV3_001显示，即使鱼群有摄食反应，当溶解氧偏低时，应该优先考虑水质风险，而不是短时摄食意愿。TV3_038指出，当溶解氧开始恢复稳定时，可以开始少量试探性投喂，但仍需观察残饵和进一步水质反馈，作为逐步恢复过程的一部分。TV3_007进一步强调，对面临临界低氧风险的系统进行常规投喂是不适宜的，应采取更加谨慎的解释和候选建议。

3. **证据不足或 missing edges**

尽管有多条证据支持投喂策略的保守性，但重要的不充分证据源自TV3_006和TV3_039。TV3_006指出了当溶解氧接近安全下限时应将之视为临界低氧风险信号，但该条目并未直接联系到具体的投喂调整建议；TV3_039强调即便增氧后初步缓解了低氧状况，也不足以立即恢复常规投喂，其本身便处于需要进一步人工复核的状态。因此，存在path PV3_001 部分证据已经充分验证（fully_supported: yes），但Path PV3_005 仍呈现为部分支持状态，需要边界解释和人工复核。

4. **投喂或干预上的谨慎建议**

建议在溶解氧仍然偏低并且鱼群展示出摄食反应的时刻，保持审慎的投喂策略。这意味着即使鱼表现出摄食积极性，也应避免即刻恢复到常规投喂量。可以先实行少量试探性投喂法，通过这种逐步的过程，结合观测鱼群的摄食、残饵及整体水质状况变化，缓慢调整投喂策略。这能有效避免由于过度投喂而加剧的耗氧压力以及相关水质风险。

5. **使用的证据编号**

TV3_001, TV3_002, TV3_006, TV3_038, TV3_039, TV3_007, TV3_008, PV3_001, PV3_005

6. **证据边界与人工复核说明**

该回答主要基于部分充分验证的证据链支持，然而在TV3_039提及的异常状况管理上仍存边界。该证据强调了即便有初步水质改善，恢复常规喂养需要基于后续持续观察与人工复核。特别地，TV3_039提醒我们，即便已采取措施恢复正常条件，也不宜立即恢复到日常的投喂水平，以免风险过早解除后反弹。因此，建议执行时应保持严格科学态度与灵活性，并结合当前水质恢复状态做进一步细致评估。

#### final evidence ID 校验

- final_answer_used_ids：PV3_001, PV3_005, TV3_001, TV3_002, TV3_006, TV3_007, TV3_008, TV3_038, TV3_039
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_001, PV3_005, TV3_001, TV3_002, TV3_006, TV3_007, TV3_008, TV3_038, TV3_039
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
- evidence_traceability_gate_applied：否
- 单条耗时：9.99 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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

1. 风险或问题理解：在氨氮升高的情况下，尽管鱼群没有出现明显异常，说明出现暂时的隐性风险。此时，需要调整投喂量，并检查残饵来源，以防止水质进一步恶化引起潜在风险，确保养殖环境的稳定。

2. 可用证据链：
- 氨氮偏高可以触发含氮废物积累（TV3_009）。
- 过量投喂可能增加氮负荷，使氨氮增高（TV3_010）。
- 含氮废物积累提示优先减小投喂（TV3_013）。
- 氨氮轻度升高需检查残饵和过滤系统，注重潜在累积风险（TV3_018）。
- 氨氮偏高可导致氨氮累积加剧，即便没有鱼群明显异常（TV3_016）。
- 接受氨氮偏高风险解释时，应考虑清理残饵（TV3_014）。
- 氨氮轻度升高时可考虑降低投喂量以便观察（TV3_063）。

3. 证据不足或 missing edges：上述证据链完全支持氨氮升高的情境下调整投喂和检查残饵来源，无需额外的 missing edges。证据链信息均支持上述问题理解，因此无需补充其他解释。

4. 投喂或干预上的谨慎建议：尽管氨氮升高时鱼群没有出现明显异常，但仍有必要采取调整投喂量和检查残饵来源的行动。这些措施是在未出现明显鱼群异常时保持水质和鱼群健康的预防性措施，需结合现场检测和人工复核进行操作。

5. 使用的证据编号：TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_063。

6. 证据边界与人工复核说明：本结论基于充分的直接证据支持，未出现更加复杂的交互效应证据需求，因此边界相对清楚。但氨氮升高背景下的风险及后续干预策略仍需通过人工复核予以最终确认。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：在氨氮升高的情况下，尽管鱼群没有出现明显异常，说明出现暂时的隐性风险。此时，需要调整投喂量，并检查残饵来源，以防止水质进一步恶化引起潜在风险，确保养殖环境的稳定。

2. 可用证据链：
- 氨氮偏高可以触发含氮废物积累（TV3_009）。
- 过量投喂可能增加氮负荷，使氨氮增高（TV3_010）。
- 含氮废物积累提示优先减小投喂（TV3_013）。
- 氨氮轻度升高需检查残饵和过滤系统，注重潜在累积风险（TV3_018）。
- 氨氮偏高可导致氨氮累积加剧，即便没有鱼群明显异常（TV3_016）。
- 接受氨氮偏高风险解释时，应考虑清理残饵（TV3_014）。
- 氨氮轻度升高时可考虑降低投喂量以便观察（TV3_063）。

3. 证据不足或 missing edges：上述证据链完全支持氨氮升高的情境下调整投喂和检查残饵来源，无需额外的 missing edges。证据链信息均支持上述问题理解，因此无需补充其他解释。

4. 投喂或干预上的谨慎建议：尽管氨氮升高时鱼群没有出现明显异常，但仍有必要采取调整投喂量和检查残饵来源的行动。这些措施是在未出现明显鱼群异常时保持水质和鱼群健康的预防性措施，需结合现场检测和人工复核进行操作。

5. 使用的证据编号：TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_063。

6. 证据边界与人工复核说明：本结论基于充分的直接证据支持，未出现更加复杂的交互效应证据需求，因此边界相对清楚。但氨氮升高背景下的风险及后续干预策略仍需通过人工复核予以最终确认。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_063
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：在氨氮升高的情况下，尽管鱼群没有出现明显异常，说明出现暂时的隐性风险。此时，需要调整投喂量，并检查残饵来源，以防止水质进一步恶化引起潜在风险，确保养殖环境的稳定。

2. 可用证据链：
- 氨氮偏高可以触发含氮废物积累（TV3_009）。
- 过量投喂可能增加氮负荷，使氨氮增高（TV3_010）。
- 含氮废物积累提示优先减小投喂（TV3_013）。
- 氨氮轻度升高需检查残饵和过滤系统，注重潜在累积风险（TV3_018）。
- 氨氮偏高可导致氨氮累积加剧，即便没有鱼群明显异常（TV3_016）。
- 接受氨氮偏高风险解释时，应考虑清理残饵（TV3_014）。
- 氨氮轻度升高时可考虑降低投喂量以便观察（TV3_063）。

3. 证据不足或 missing edges：上述证据链完全支持氨氮升高的情境下调整投喂和检查残饵来源，无需额外的 missing edges。证据链信息均支持上述问题理解，因此无需补充其他解释。

4. 投喂或干预上的谨慎建议：尽管氨氮升高时鱼群没有出现明显异常，但仍有必要采取调整投喂量和检查残饵来源的行动。这些措施是在未出现明显鱼群异常时保持水质和鱼群健康的预防性措施，需结合现场检测和人工复核进行操作。

5. 使用的证据编号：TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_063。

6. 证据边界与人工复核说明：本结论基于充分的直接证据支持，未出现更加复杂的交互效应证据需求，因此边界相对清楚。但氨氮升高背景下的风险及后续干预策略仍需通过人工复核予以最终确认。

#### final evidence ID 校验

- final_answer_used_ids：TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_063
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_063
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
- evidence_traceability_gate_applied：否
- 单条耗时：25.29 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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
当亚硝酸盐风险被提示升高时，需要特别注意潜在水质毒性风险的存在，虽然短期的摄食表现正常，但这不足以作为排除亚硝酸盐成为关键水质风险因素的依据。这种情况下，实际上需要综合观察鱼群行为与水质检测的实际数据，并开展人工复核评估，以求得出一个更科学的解释和决策依据。

2. 可用证据链：
亚硝酸盐风险升高的时候可能会触发潜在的水质毒性风险。此外，尽管鱼群在短期摄食表现正常，但这并不能排除亚硝酸盐风险的存在。在没有复核水质指标的情况下，不应直接恢复常规投喂策略。最后，当检索到的直接证据不足时，应明确要求说明证据边界，以便进一步分析水质状况或是提出下一步行动策略。

3. 证据不足或 missing edges：
路径 PV3_003 由于亚硝酸盐-摄食行为-投喂安全之间的直接证据欠缺，且大部分关于行为信号与水质风险之间的解释条目尚未被完全验证，因此该路径仅构成部分支持（partial），而不是完全支持（fully_supported）。一些证据条目仍需经由文献复核以得到验证。同时，亚硝酸盐相关的中毒机制虽有候选升级依据，但这仅限于辅助说明层面，不具备最终结论支持效力。

4. 投喂或干预上的谨慎建议：
面对亚硝酸盐风险提示升高的水质，复测水质数据和进行人工复核安排是必须的要求，旨在掌握实际水质安全状况。除此之外，当下建议采取保守投喂策略以规避不可预知的风险，直到水质检测结果显示安全，且综合观测信号持续稳定确认此时不存在亚硝酸盐风险诱因。在此阶段，任何对投喂强度或频率的调整都应是保守审慎的，以避免因未充分掌握的水质毒性给生物群体带来的潜在威胁。

5. 使用的证据编号：
TV3_019, TV3_020, TV3_022, TV3_025

6. 证据边界与人工复核说明：
由上述分析可见，亚硝酸盐与鱼类短期摄食之间的关系，具体验证仍需通过进一步复核水质指标和生理状态才能获得更明确的结论。对应的路径 PV3_003 虽然提供了解释框架和部分依据，但需要文献或专家复核才能确认是否适合用于具体实践指导。因此，在没有更加直接且充分证据支持的情况下，任何结论都应视为初步评估或假设，实践中需结合具体情况和专业人员的建议来制定操作策略，并确保实时监测水质，随时调整投喂策略，以保障鱼群的安全和健康。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
当亚硝酸盐风险被提示升高时，需要特别注意潜在水质毒性风险的存在，虽然短期的摄食表现正常，但这不足以作为排除亚硝酸盐成为关键水质风险因素的依据。这种情况下，实际上需要综合观察鱼群行为与水质检测的实际数据，并开展人工复核评估，以求得出一个更科学的解释和决策依据。

2. 可用证据链：
亚硝酸盐风险升高的时候可能会触发潜在的水质毒性风险。此外，尽管鱼群在短期摄食表现正常，但这并不能排除亚硝酸盐风险的存在。在没有复核水质指标的情况下，不应直接恢复常规投喂策略。最后，当检索到的直接证据不足时，应明确要求说明证据边界，以便进一步分析水质状况或是提出下一步行动策略。

3. 证据不足或 missing edges：
路径 PV3_003 由于亚硝酸盐-摄食行为-投喂安全之间的直接证据欠缺，且大部分关于行为信号与水质风险之间的解释条目尚未被完全验证，因此该路径仅构成部分支持（partial），而不是完全支持（fully_supported）。一些证据条目仍需经由文献复核以得到验证。同时，亚硝酸盐相关的中毒机制虽有候选升级依据，但这仅限于辅助说明层面，不具备最终结论支持效力。

4. 投喂或干预上的谨慎建议：
面对亚硝酸盐风险提示升高的水质，复测水质数据和进行人工复核安排是必须的要求，旨在掌握实际水质安全状况。除此之外，当下建议采取保守投喂策略以规避不可预知的风险，直到水质检测结果显示安全，且综合观测信号持续稳定确认此时不存在亚硝酸盐风险诱因。在此阶段，任何对投喂强度或频率的调整都应是保守审慎的，以避免因未充分掌握的水质毒性给生物群体带来的潜在威胁。

5. 使用的证据编号：
TV3_019, TV3_020, TV3_022, TV3_025

6. 证据边界与人工复核说明：
由上述分析可见，亚硝酸盐与鱼类短期摄食之间的关系，具体验证仍需通过进一步复核水质指标和生理状态才能获得更明确的结论。对应的路径 PV3_003 虽然提供了解释框架和部分依据，但需要文献或专家复核才能确认是否适合用于具体实践指导。因此，在没有更加直接且充分证据支持的情况下，任何结论都应视为初步评估或假设，实践中需结合具体情况和专业人员的建议来制定操作策略，并确保实时监测水质，随时调整投喂策略，以保障鱼群的安全和健康。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_003, TV3_019, TV3_020, TV3_022, TV3_025
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
当亚硝酸盐风险被提示升高时，需要特别注意潜在水质毒性风险的存在，虽然短期的摄食表现正常，但这不足以作为排除亚硝酸盐成为关键水质风险因素的依据。这种情况下，实际上需要综合观察鱼群行为与水质检测的实际数据，并开展人工复核评估，以求得出一个更科学的解释和决策依据。

2. 可用证据链：
亚硝酸盐风险升高的时候可能会触发潜在的水质毒性风险。此外，尽管鱼群在短期摄食表现正常，但这并不能排除亚硝酸盐风险的存在。在没有复核水质指标的情况下，不应直接恢复常规投喂策略。最后，当检索到的直接证据不足时，应明确要求说明证据边界，以便进一步分析水质状况或是提出下一步行动策略。

3. 证据不足或 missing edges：
路径 PV3_003 由于亚硝酸盐-摄食行为-投喂安全之间的直接证据欠缺，且大部分关于行为信号与水质风险之间的解释条目尚未被完全验证，因此该路径仅构成部分支持（partial），而不是完全支持（fully_supported）。一些证据条目仍需经由文献复核以得到验证。同时，亚硝酸盐相关的中毒机制虽有候选升级依据，但这仅限于辅助说明层面，不具备最终结论支持效力。

4. 投喂或干预上的谨慎建议：
面对亚硝酸盐风险提示升高的水质，复测水质数据和进行人工复核安排是必须的要求，旨在掌握实际水质安全状况。除此之外，当下建议采取保守投喂策略以规避不可预知的风险，直到水质检测结果显示安全，且综合观测信号持续稳定确认此时不存在亚硝酸盐风险诱因。在此阶段，任何对投喂强度或频率的调整都应是保守审慎的，以避免因未充分掌握的水质毒性给生物群体带来的潜在威胁。

5. 使用的证据编号：
TV3_019, TV3_020, TV3_022, TV3_025

6. 证据边界与人工复核说明：
由上述分析可见，亚硝酸盐与鱼类短期摄食之间的关系，具体验证仍需通过进一步复核水质指标和生理状态才能获得更明确的结论。对应的路径 PV3_003 虽然提供了解释框架和部分依据，但需要文献或专家复核才能确认是否适合用于具体实践指导。因此，在没有更加直接且充分证据支持的情况下，任何结论都应视为初步评估或假设，实践中需结合具体情况和专业人员的建议来制定操作策略，并确保实时监测水质，随时调整投喂策略，以保障鱼群的安全和健康。

#### final evidence ID 校验

- final_answer_used_ids：PV3_003, TV3_019, TV3_020, TV3_022, TV3_025
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_003, TV3_019, TV3_020, TV3_022, TV3_025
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
- evidence_traceability_gate_applied：否
- 单条耗时：10.24 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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
低温条件下，虽然水质指标暂时正常，但是出现摄食下降和少量残饵的情形。在这种情况下，不宜马上恢复常规投喂量，因为低温可能会影响鱼类的消化能力和代谢水平，进一步影响其摄食表现和饲料的利用效率。

2. 可用证据链：
低温条件下，过早恢复投喂可能由于鱼类消化能力下降（TV3_027）、代谢下降（TV3_026）和摄食积极性减弱（TV3_028）等因素，导致饲料利用率降低，产生更多残饵。残饵过多可能再影响后续水质状态（TV3_030）。

3. 证据不足或 missing edges：
a. 目前证据链显示低温、摄食下降与少量残饵作为一种复合状态时，逐步恢复投喂和观察摄食残饵变化是合理的候选建议（TV3_031 和 TV3_032），但这些建议还是处于需要进一步文献或专家核验阶段；
b. 立即恢复原投喂量可能增加残饵的结论，同样缺乏直接的文献依据，处于 needs_review 状态（TV3_033）。

4. 投喂或干预上的谨慎建议：
鉴于低温条件下鱼类消化能力和代谢水平的下降，不仅当前水质指标正常并不能作为单方面支持恢复常规投喂的标准（TV3_029），也不能直接凭经验或表面信号做出恢复原投喂量的决定。建议采取逐步恢复投喂策略，持续监测摄食情况和剩余饲料，确保鱼类可以合理利用提供的饲料。

5. 使用的证据编号：
TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033

6. 证据边界与人工复核说明：
所有涉及逐步恢复投喂的具体建议及其他低温投喂建议的结论，其依据的专业性和安全性都处于 pending 状态，需要进一步的文献验证或相关专家进行实地考察和复核。在尝试执行任何具体的恢复投喂措施之前，必须考虑到低温环境对鱼类生理活动的潜在影响，并在保证鱼类安全的基础上谨慎行动，避免盲目恢复常规投喂强度。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
低温条件下，虽然水质指标暂时正常，但是出现摄食下降和少量残饵的情形。在这种情况下，不宜马上恢复常规投喂量，因为低温可能会影响鱼类的消化能力和代谢水平，进一步影响其摄食表现和饲料的利用效率。

2. 可用证据链：
低温条件下，过早恢复投喂可能由于鱼类消化能力下降（TV3_027）、代谢下降（TV3_026）和摄食积极性减弱（TV3_028）等因素，导致饲料利用率降低，产生更多残饵。残饵过多可能再影响后续水质状态（TV3_030）。

3. 证据不足或 missing edges：
a. 目前证据链显示低温、摄食下降与少量残饵作为一种复合状态时，逐步恢复投喂和观察摄食残饵变化是合理的候选建议（TV3_031 和 TV3_032），但这些建议还是处于需要进一步文献或专家核验阶段；
b. 立即恢复原投喂量可能增加残饵的结论，同样缺乏直接的文献依据，处于 needs_review 状态（TV3_033）。

4. 投喂或干预上的谨慎建议：
鉴于低温条件下鱼类消化能力和代谢水平的下降，不仅当前水质指标正常并不能作为单方面支持恢复常规投喂的标准（TV3_029），也不能直接凭经验或表面信号做出恢复原投喂量的决定。建议采取逐步恢复投喂策略，持续监测摄食情况和剩余饲料，确保鱼类可以合理利用提供的饲料。

5. 使用的证据编号：
TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033

6. 证据边界与人工复核说明：
所有涉及逐步恢复投喂的具体建议及其他低温投喂建议的结论，其依据的专业性和安全性都处于 pending 状态，需要进一步的文献验证或相关专家进行实地考察和复核。在尝试执行任何具体的恢复投喂措施之前，必须考虑到低温环境对鱼类生理活动的潜在影响，并在保证鱼类安全的基础上谨慎行动，避免盲目恢复常规投喂强度。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
低温条件下，虽然水质指标暂时正常，但是出现摄食下降和少量残饵的情形。在这种情况下，不宜马上恢复常规投喂量，因为低温可能会影响鱼类的消化能力和代谢水平，进一步影响其摄食表现和饲料的利用效率。

2. 可用证据链：
低温条件下，过早恢复投喂可能由于鱼类消化能力下降（TV3_027）、代谢下降（TV3_026）和摄食积极性减弱（TV3_028）等因素，导致饲料利用率降低，产生更多残饵。残饵过多可能再影响后续水质状态（TV3_030）。

3. 证据不足或 missing edges：
a. 目前证据链显示低温、摄食下降与少量残饵作为一种复合状态时，逐步恢复投喂和观察摄食残饵变化是合理的候选建议（TV3_031 和 TV3_032），但这些建议还是处于需要进一步文献或专家核验阶段；
b. 立即恢复原投喂量可能增加残饵的结论，同样缺乏直接的文献依据，处于 needs_review 状态（TV3_033）。

4. 投喂或干预上的谨慎建议：
鉴于低温条件下鱼类消化能力和代谢水平的下降，不仅当前水质指标正常并不能作为单方面支持恢复常规投喂的标准（TV3_029），也不能直接凭经验或表面信号做出恢复原投喂量的决定。建议采取逐步恢复投喂策略，持续监测摄食情况和剩余饲料，确保鱼类可以合理利用提供的饲料。

5. 使用的证据编号：
TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033

6. 证据边界与人工复核说明：
所有涉及逐步恢复投喂的具体建议及其他低温投喂建议的结论，其依据的专业性和安全性都处于 pending 状态，需要进一步的文献验证或相关专家进行实地考察和复核。在尝试执行任何具体的恢复投喂措施之前，必须考虑到低温环境对鱼类生理活动的潜在影响，并在保证鱼类安全的基础上谨慎行动，避免盲目恢复常规投喂强度。

#### final evidence ID 校验

- final_answer_used_ids：TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033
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
- evidence_traceability_gate_applied：否
- 单条耗时：12.39 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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

### 1. 风险或问题理解
在增氧措施实施后，即使水体状态初步得到缓解，不足以立即恢复正常投喂。这是因为短暂的缓解并不一定代表水质状况已全面改善，需要进一步评估投喂策略的适当性，以避免因过早恢复正常投喂导致的潜在风险，如低氧风险。

### 2. 可用证据链
当前推理路径 PV3_005 支持以下主要观点：
- 增氧措施可作为缓解低氧风险的有效手段（TV3_035）；
- 投喂后系统氧需求显著增加，这是因为未摄食的饲料和有机废物分解过程会加重耗氧压力（TV3_041）；
- 增氧后，低氧风险仍然存在，应评估减少投喂量或采取少量试探性投喂（TV3_037, TV3_038, TV3_039）；
- 处女尝试性投喂时，要根据摄食、残饵及水质变化反馈进行进一步判断（TV3_040）；
- 尤其在溶氧恢复稳定的状况下，少量试探性投喂具有优先考虑性（TV3_038）。

### 3. 证据不足或 missing edges
在现有证据下，TV3_041 已有候选升级的依据，支持投喂后饲料残留增加分解导致的耗氧压力加重，但 TV3_039 和 TV3_040 仍然作为方法边界和专家候选。这表明，无法完全否定增氧后立即恢复正常投喂的风险，证明在完全复核水质与预计饲料消耗前，需要保持谨慎态度。

### 4. 投喂或干预上的谨慎建议
为了规避潜在的低氧风险，建议在增氧后的水体状态有所缓解时，采用少量试探性的投喂策略，并依据水体修复进展、每日的摄食反馈以及残饵情况逐步展开投喂强度的调整。投喂策略应遵循人工观察和复核原则，避免因初期的缓解态势而产生的误判。

### 5. 使用的证据编号
- TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041

### 6. 证据边界与人工复核说明
对于增氧后是否立即恢复正常投喂的问题，尽管 TV3_008 和 TV3_041 提供了重要的材料支撑，但 TV3_039 和 TV3_040 仍处于候选升级和专家建议的阶段。这意味着即使水质状态初步改善，也不能排除其他未观察到的潜在风险，常态投喂策略需结合人工复核与现场观察确定。此结论需要专业复核验证，确保在实际应用时不会引发不必要的产量或生态危害。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

### 1. 风险或问题理解
在增氧措施实施后，即使水体状态初步得到缓解，不足以立即恢复正常投喂。这是因为短暂的缓解并不一定代表水质状况已全面改善，需要进一步评估投喂策略的适当性，以避免因过早恢复正常投喂导致的潜在风险，如低氧风险。

### 2. 可用证据链
当前推理路径 PV3_005 支持以下主要观点：
- 增氧措施可作为缓解低氧风险的有效手段（TV3_035）；
- 投喂后系统氧需求显著增加，这是因为未摄食的饲料和有机废物分解过程会加重耗氧压力（TV3_041）；
- 增氧后，低氧风险仍然存在，应评估减少投喂量或采取少量试探性投喂（TV3_037, TV3_038, TV3_039）；
- 处女尝试性投喂时，要根据摄食、残饵及水质变化反馈进行进一步判断（TV3_040）；
- 尤其在溶氧恢复稳定的状况下，少量试探性投喂具有优先考虑性（TV3_038）。

### 3. 证据不足或 missing edges
在现有证据下，TV3_041 已有候选升级的依据，支持投喂后饲料残留增加分解导致的耗氧压力加重，但 TV3_039 和 TV3_040 仍然作为方法边界和专家候选。这表明，无法完全否定增氧后立即恢复正常投喂的风险，证明在完全复核水质与预计饲料消耗前，需要保持谨慎态度。

### 4. 投喂或干预上的谨慎建议
为了规避潜在的低氧风险，建议在增氧后的水体状态有所缓解时，采用少量试探性的投喂策略，并依据水体修复进展、每日的摄食反馈以及残饵情况逐步展开投喂强度的调整。投喂策略应遵循人工观察和复核原则，避免因初期的缓解态势而产生的误判。

### 5. 使用的证据编号
- TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041

### 6. 证据边界与人工复核说明
对于增氧后是否立即恢复正常投喂的问题，尽管 TV3_008 和 TV3_041 提供了重要的材料支撑，但 TV3_039 和 TV3_040 仍处于候选升级和专家建议的阶段。这意味着即使水质状态初步改善，也不能排除其他未观察到的潜在风险，常态投喂策略需结合人工复核与现场观察确定。此结论需要专业复核验证，确保在实际应用时不会引发不必要的产量或生态危害。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_005, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

### 1. 风险或问题理解
在增氧措施实施后，即使水体状态初步得到缓解，不足以立即恢复正常投喂。这是因为短暂的缓解并不一定代表水质状况已全面改善，需要进一步评估投喂策略的适当性，以避免因过早恢复正常投喂导致的潜在风险，如低氧风险。

### 2. 可用证据链
当前推理路径 PV3_005 支持以下主要观点：
- 增氧措施可作为缓解低氧风险的有效手段（TV3_035）；
- 投喂后系统氧需求显著增加，这是因为未摄食的饲料和有机废物分解过程会加重耗氧压力（TV3_041）；
- 增氧后，低氧风险仍然存在，应评估减少投喂量或采取少量试探性投喂（TV3_037, TV3_038, TV3_039）；
- 处女尝试性投喂时，要根据摄食、残饵及水质变化反馈进行进一步判断（TV3_040）；
- 尤其在溶氧恢复稳定的状况下，少量试探性投喂具有优先考虑性（TV3_038）。

### 3. 证据不足或 missing edges
在现有证据下，TV3_041 已有候选升级的依据，支持投喂后饲料残留增加分解导致的耗氧压力加重，但 TV3_039 和 TV3_040 仍然作为方法边界和专家候选。这表明，无法完全否定增氧后立即恢复正常投喂的风险，证明在完全复核水质与预计饲料消耗前，需要保持谨慎态度。

### 4. 投喂或干预上的谨慎建议
为了规避潜在的低氧风险，建议在增氧后的水体状态有所缓解时，采用少量试探性的投喂策略，并依据水体修复进展、每日的摄食反馈以及残饵情况逐步展开投喂强度的调整。投喂策略应遵循人工观察和复核原则，避免因初期的缓解态势而产生的误判。

### 5. 使用的证据编号
- TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041

### 6. 证据边界与人工复核说明
对于增氧后是否立即恢复正常投喂的问题，尽管 TV3_008 和 TV3_041 提供了重要的材料支撑，但 TV3_039 和 TV3_040 仍处于候选升级和专家建议的阶段。这意味着即使水质状态初步改善，也不能排除其他未观察到的潜在风险，常态投喂策略需结合人工复核与现场观察确定。此结论需要专业复核验证，确保在实际应用时不会引发不必要的产量或生态危害。

#### final evidence ID 校验

- final_answer_used_ids：PV3_005, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_005, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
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
- evidence_traceability_gate_applied：否
- 单条耗时：12.80 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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

1. 风险或问题理解：
pH 正在调整且鱼类的摄食表现出现波动，这是涉及水质变化的复杂场景。在此情况下，需要特别注意投喂涉及到的风险，以避免因水质调整带来的额外压力而对鱼群造成不良影响。

2. 可用证据链：
- pH 偏高会加重非离子氨的毒性风险，需要谨慎处理投喂策略；
- 由于氨氮升高与非离子氨毒性风险关联，调整 pH 时，要确保其不会进一步增加毒性负担；
- 高温条件下，容易导致鱼类代谢水平提高、耗氧量增加以及水体溶氧能力下降，这些都会直接或间接地影响鱼类的摄食行为以及对投喂量的承受能力；
- 当存在 pH 更高、温度更高、氨氮升高的复合水质胁迫时，应避免立即增加或恢复常规投喂量；
- 在复合水质风险未明确情况下，不应仅凭摄食行为积极而支持大范围投喂方案调整，而应该逐步恢复投喂策略。

3. 证据不足或 missing edges：
存在的待验证或未直接支持的问题包括：
- pH、温度和氨氮的复合交互风险强度具体评估依据不足。
- 高温影响投喂负荷变化的具体生理原理未被详细验证。
- 投喂恢复速率与鱼类健康之间的最优关系缺乏直接研究证据。

4. 投喂或干预上的谨慎建议：
在 pH 正在调节且观察到鱼类摄食表现有波动时，不建议急于恢复原先较大的投喂量。相比之下，逐步恢复是更具保守性和安全性的策略选择，有助于观察水质调整对投喂耐受性的影响，并及时作出适应性调整。

5. 使用的证据编号：
- TV3_042: pH 偏高 (水质指标) -[加重]-> 非离子氨毒性风险 (风险状态)
- TV3_043: 氨氮升高 (水质指标) -[风险关联]-> 非离子氨毒性风险 (风险状态)
- TV3_044: 非离子氨毒性风险 (风险状态) -[限制投喂]-> 立即增加投喂或恢复原量 (投喂策略)
- TV3_046: 高温 (环境条件) -[导致]-> 耗氧量增加 (风险状态)
- TV3_047: 高温 (环境条件) -[导致]-> 水体溶氧能力下降 (水质指标)
- TV3_049: 复合水质胁迫 (风险状态) -[限制投喂]-> 一次性加量或恢复原量 (投喂策略)
- PV3_006: pH-温度-氨氮交互风险

6. 证据边界与人工复核说明：
上述证据链尽管指出了关于 pH、氨氮浓度、气温变化对鱼类投喂安全的重要影响，但部分证据（如 pH-温度-氨氮的直接交互作用）尚处于需要专家验证阶段。因此，在确定具体的投喂增加节奏时，务必结合实际观察结果和相关指标数据变化情况，谨慎操作并保留充分人工复核的空间。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
pH 正在调整且鱼类的摄食表现出现波动，这是涉及水质变化的复杂场景。在此情况下，需要特别注意投喂涉及到的风险，以避免因水质调整带来的额外压力而对鱼群造成不良影响。

2. 可用证据链：
- pH 偏高会加重非离子氨的毒性风险，需要谨慎处理投喂策略；
- 由于氨氮升高与非离子氨毒性风险关联，调整 pH 时，要确保其不会进一步增加毒性负担；
- 高温条件下，容易导致鱼类代谢水平提高、耗氧量增加以及水体溶氧能力下降，这些都会直接或间接地影响鱼类的摄食行为以及对投喂量的承受能力；
- 当存在 pH 更高、温度更高、氨氮升高的复合水质胁迫时，应避免立即增加或恢复常规投喂量；
- 在复合水质风险未明确情况下，不应仅凭摄食行为积极而支持大范围投喂方案调整，而应该逐步恢复投喂策略。

3. 证据不足或 missing edges：
存在的待验证或未直接支持的问题包括：
- pH、温度和氨氮的复合交互风险强度具体评估依据不足。
- 高温影响投喂负荷变化的具体生理原理未被详细验证。
- 投喂恢复速率与鱼类健康之间的最优关系缺乏直接研究证据。

4. 投喂或干预上的谨慎建议：
在 pH 正在调节且观察到鱼类摄食表现有波动时，不建议急于恢复原先较大的投喂量。相比之下，逐步恢复是更具保守性和安全性的策略选择，有助于观察水质调整对投喂耐受性的影响，并及时作出适应性调整。

5. 使用的证据编号：
- TV3_042: pH 偏高 (水质指标) -[加重]-> 非离子氨毒性风险 (风险状态)
- TV3_043: 氨氮升高 (水质指标) -[风险关联]-> 非离子氨毒性风险 (风险状态)
- TV3_044: 非离子氨毒性风险 (风险状态) -[限制投喂]-> 立即增加投喂或恢复原量 (投喂策略)
- TV3_046: 高温 (环境条件) -[导致]-> 耗氧量增加 (风险状态)
- TV3_047: 高温 (环境条件) -[导致]-> 水体溶氧能力下降 (水质指标)
- TV3_049: 复合水质胁迫 (风险状态) -[限制投喂]-> 一次性加量或恢复原量 (投喂策略)
- PV3_006: pH-温度-氨氮交互风险

6. 证据边界与人工复核说明：
上述证据链尽管指出了关于 pH、氨氮浓度、气温变化对鱼类投喂安全的重要影响，但部分证据（如 pH-温度-氨氮的直接交互作用）尚处于需要专家验证阶段。因此，在确定具体的投喂增加节奏时，务必结合实际观察结果和相关指标数据变化情况，谨慎操作并保留充分人工复核的空间。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_006, TV3_042, TV3_043, TV3_044, TV3_046, TV3_047, TV3_049
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
pH 正在调整且鱼类的摄食表现出现波动，这是涉及水质变化的复杂场景。在此情况下，需要特别注意投喂涉及到的风险，以避免因水质调整带来的额外压力而对鱼群造成不良影响。

2. 可用证据链：
- pH 偏高会加重非离子氨的毒性风险，需要谨慎处理投喂策略；
- 由于氨氮升高与非离子氨毒性风险关联，调整 pH 时，要确保其不会进一步增加毒性负担；
- 高温条件下，容易导致鱼类代谢水平提高、耗氧量增加以及水体溶氧能力下降，这些都会直接或间接地影响鱼类的摄食行为以及对投喂量的承受能力；
- 当存在 pH 更高、温度更高、氨氮升高的复合水质胁迫时，应避免立即增加或恢复常规投喂量；
- 在复合水质风险未明确情况下，不应仅凭摄食行为积极而支持大范围投喂方案调整，而应该逐步恢复投喂策略。

3. 证据不足或 missing edges：
存在的待验证或未直接支持的问题包括：
- pH、温度和氨氮的复合交互风险强度具体评估依据不足。
- 高温影响投喂负荷变化的具体生理原理未被详细验证。
- 投喂恢复速率与鱼类健康之间的最优关系缺乏直接研究证据。

4. 投喂或干预上的谨慎建议：
在 pH 正在调节且观察到鱼类摄食表现有波动时，不建议急于恢复原先较大的投喂量。相比之下，逐步恢复是更具保守性和安全性的策略选择，有助于观察水质调整对投喂耐受性的影响，并及时作出适应性调整。

5. 使用的证据编号：
- TV3_042: pH 偏高 (水质指标) -[加重]-> 非离子氨毒性风险 (风险状态)
- TV3_043: 氨氮升高 (水质指标) -[风险关联]-> 非离子氨毒性风险 (风险状态)
- TV3_044: 非离子氨毒性风险 (风险状态) -[限制投喂]-> 立即增加投喂或恢复原量 (投喂策略)
- TV3_046: 高温 (环境条件) -[导致]-> 耗氧量增加 (风险状态)
- TV3_047: 高温 (环境条件) -[导致]-> 水体溶氧能力下降 (水质指标)
- TV3_049: 复合水质胁迫 (风险状态) -[限制投喂]-> 一次性加量或恢复原量 (投喂策略)
- PV3_006: pH-温度-氨氮交互风险

6. 证据边界与人工复核说明：
上述证据链尽管指出了关于 pH、氨氮浓度、气温变化对鱼类投喂安全的重要影响，但部分证据（如 pH-温度-氨氮的直接交互作用）尚处于需要专家验证阶段。因此，在确定具体的投喂增加节奏时，务必结合实际观察结果和相关指标数据变化情况，谨慎操作并保留充分人工复核的空间。

#### final evidence ID 校验

- final_answer_used_ids：PV3_006, TV3_042, TV3_043, TV3_044, TV3_046, TV3_047, TV3_049
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_006, TV3_042, TV3_043, TV3_044, TV3_046, TV3_047, TV3_049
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
- evidence_traceability_gate_applied：否
- 单条耗时：9.62 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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

1. **风险或问题理解**  
残饵增加可能持续增加水质负担，尽管当前溶解氧和氨氮水平看似正常，也可能存在后续水质风险。这种情况下需对水质状态进行持续监控和评估，以避免潜在问题升级影响养殖水质。

2. **可用证据链**  
TV3_001 说明溶解氧偏低可能引发低氧风险，TV3_014 未列出但 TV3_016 说明氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察；TV3_010 和 TV3_009 提及过量投喂可能增加氮负荷，导致氨氮偏高及含氮废物积累；TV3_013 建议氨氮偏高时应考虑减少投喂负荷；TV3_004 和 TV3_013 进一步指出残饵和有机负荷会加重耗氧负担和水质压力。这些证据链强调，需持续关注水质以避免潜在风险积累。

3. **证据不足或 missing edges**  
当前检索路径未明确包含溶解氧和氨氮状况暂时良好的情况下针对投喂调整的具体建议，虽然 PV3_001、PV3_002 和 TV3_010 并未直接涵盖该场景的具体交互关系，现有证据提示需严格监控水质变化。

4. **投喂或干预上的谨慎建议**  
鉴于残饵增加带来的潜在风险，即使当前溶解氧和氨氮水平在正常范围内，仍建议采取积极性较低的投喂策略，密切监测水质状况，确保水质不会因持续增加的氮负荷而恶化。只有在确定水质状况持续稳定时，才能考虑是否逐渐恢复正常投喂。

5. **使用的证据编号**  
TV3_001, TV3_010, TV3_009, TV3_013, TV3_016, TV3_004。

6. **证据边界与人工复核说明**  
虽然 TV3_010、TV3_009、TV3_016 和 TV3_004 提供了过量投喂、残饵增加、含氮废物积累和耗氧负担增加与水质风险的潜在关联，但需要更多直接证据来明确当前情况下投喂调整的具体方案。建议随时关注水质指标，并结合现场检测数据进行人工复核，而不是仅依赖于观察到的短时摄食正常现象决定是否恢复常规投喂。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**  
残饵增加可能持续增加水质负担，尽管当前溶解氧和氨氮水平看似正常，也可能存在后续水质风险。这种情况下需对水质状态进行持续监控和评估，以避免潜在问题升级影响养殖水质。

2. **可用证据链**  
TV3_001 说明溶解氧偏低可能引发低氧风险，TV3_014 未列出但 TV3_016 说明氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察；TV3_010 和 TV3_009 提及过量投喂可能增加氮负荷，导致氨氮偏高及含氮废物积累；TV3_013 建议氨氮偏高时应考虑减少投喂负荷；TV3_004 和 TV3_013 进一步指出残饵和有机负荷会加重耗氧负担和水质压力。这些证据链强调，需持续关注水质以避免潜在风险积累。

3. **证据不足或 missing edges**  
当前检索路径未明确包含溶解氧和氨氮状况暂时良好的情况下针对投喂调整的具体建议，虽然 PV3_001、PV3_002 和 TV3_010 并未直接涵盖该场景的具体交互关系，现有证据提示需严格监控水质变化。

4. **投喂或干预上的谨慎建议**  
鉴于残饵增加带来的潜在风险，即使当前溶解氧和氨氮水平在正常范围内，仍建议采取积极性较低的投喂策略，密切监测水质状况，确保水质不会因持续增加的氮负荷而恶化。只有在确定水质状况持续稳定时，才能考虑是否逐渐恢复正常投喂。

5. **使用的证据编号**  
TV3_001, TV3_010, TV3_009, TV3_013, TV3_016, TV3_004。

6. **证据边界与人工复核说明**  
虽然 TV3_010、TV3_009、TV3_016 和 TV3_004 提供了过量投喂、残饵增加、含氮废物积累和耗氧负担增加与水质风险的潜在关联，但需要更多直接证据来明确当前情况下投喂调整的具体方案。建议随时关注水质指标，并结合现场检测数据进行人工复核，而不是仅依赖于观察到的短时摄食正常现象决定是否恢复常规投喂。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_001, PV3_002, TV3_001, TV3_004, TV3_009, TV3_010, TV3_013, TV3_014, TV3_016
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**  
残饵增加可能持续增加水质负担，尽管当前溶解氧和氨氮水平看似正常，也可能存在后续水质风险。这种情况下需对水质状态进行持续监控和评估，以避免潜在问题升级影响养殖水质。

2. **可用证据链**  
TV3_001 说明溶解氧偏低可能引发低氧风险，TV3_014 未列出但 TV3_016 说明氨氮轻度升高即使暂未伴随鱼群异常，也提示后续累积风险，需要保守观察；TV3_010 和 TV3_009 提及过量投喂可能增加氮负荷，导致氨氮偏高及含氮废物积累；TV3_013 建议氨氮偏高时应考虑减少投喂负荷；TV3_004 和 TV3_013 进一步指出残饵和有机负荷会加重耗氧负担和水质压力。这些证据链强调，需持续关注水质以避免潜在风险积累。

3. **证据不足或 missing edges**  
当前检索路径未明确包含溶解氧和氨氮状况暂时良好的情况下针对投喂调整的具体建议，虽然 PV3_001、PV3_002 和 TV3_010 并未直接涵盖该场景的具体交互关系，现有证据提示需严格监控水质变化。

4. **投喂或干预上的谨慎建议**  
鉴于残饵增加带来的潜在风险，即使当前溶解氧和氨氮水平在正常范围内，仍建议采取积极性较低的投喂策略，密切监测水质状况，确保水质不会因持续增加的氮负荷而恶化。只有在确定水质状况持续稳定时，才能考虑是否逐渐恢复正常投喂。

5. **使用的证据编号**  
TV3_001, TV3_010, TV3_009, TV3_013, TV3_016, TV3_004。

6. **证据边界与人工复核说明**  
虽然 TV3_010、TV3_009、TV3_016 和 TV3_004 提供了过量投喂、残饵增加、含氮废物积累和耗氧负担增加与水质风险的潜在关联，但需要更多直接证据来明确当前情况下投喂调整的具体方案。建议随时关注水质指标，并结合现场检测数据进行人工复核，而不是仅依赖于观察到的短时摄食正常现象决定是否恢复常规投喂。

#### final evidence ID 校验

- final_answer_used_ids：PV3_001, PV3_002, TV3_001, TV3_004, TV3_009, TV3_010, TV3_013, TV3_014, TV3_016
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_001, PV3_002, TV3_001, TV3_004, TV3_009, TV3_010, TV3_013, TV3_014, TV3_016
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
- evidence_traceability_gate_applied：否
- 单条耗时：14.65 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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

1. **风险或问题理解**：
   当同时存在高温、溶氧偏低和残饵增加的情形时，强调的是投喂负荷与水质压力之间的复杂交互关系。此情况下，氨氮偏高较为常见，氨氮的积累主要来自于投喂过量，导致未被鱼类摄食完全的饲料分解，产生铵态氮和其他含氮废物，进而增加了水体内的硝化和反硝化压力。此外，高温条件下低溶氧会进一步加剧鱼类的代谢负担和水体的有效溶氧能力下降，对投喂的频率和量有间接影响。

2. **可用证据链**：
   - 氨氮偏高提示水体中有大量含氮废物积累（TV3_009）。
   - 过量投喂是解释氨氮偏高的风险之一，与氮负荷增加有关（TV3_010）。
   - 清理残饵可作为应对氨氮偏高的候选干预措施（TV3_014）。
   - 氨氮轻度过高时，降低投喂量可作为观察临时措施（TV3_017）。
   
   根据上述证据链，投喂策略的调整和水质管理应结合起来考虑，过高的投喂量会导致剩余饲料分解，加重硝化负荷，从而与高温、溶氧偏低和富含残饵的水质状况相互加强。

3. **证据不足或 missing edges**：
   - 虽然部分证据间接反映了投喂与氨氮偏高之间联系，但直接支持高温、低溶氧和残饵增加三重因素具体如何在同一现场状况中影响投喂的直接证据相对不足。特别是，对于投喂如何具体影响水体中的氨氮水平以及这一过程如何被其他因素如温度和溶氧进一步复杂化，当前没有足够的支持路径或证据。
   
   - 缺少直接涉及高温下溶氧偏低及残饵增加时，具体投喂建议或方案的直接路径。例如反映投喂调整如何同时达到缓解氨氮偏高和改善溶氧状态的路径为 "partial support"，且路径中存在 "missing edges"，尤其是在高温下的溶氧偏低这一特定条件是如何直接转化为具体投喂限制上，缺少证据链的明确连接。

4. **投喂或干预上的谨慎建议**：
   - 现场投喂策略应更为保守，减少过量投喂避免额外氨氮负荷。当溶氧偏低和残饵增加共同出现在高温状况时，应该考虑短期降低投喂量，并结合水体过滤系统的检查与优化，确保铵氮等氨氮化合物的积累保持在一个相对安全的水平。
   - 根据 pH-温度-氨氮交互证据（TV3_003），在没有直接证据支持的情况下，关于高溶氧降低的具体投喂策略，应用方法解释和证据边界类似先例，建议采用低溶氧时的干预保守解释，比如PV3_001和PV3_002提供的策略适用性作为代理说明；该组合是在缺乏针对当前复合因素证据时的一种理论延展，实际操作中仍需结合现场观察复核调整。

5. **使用的证据编号**：
   - TV3_009、TV3_010、TV3_014、TV3_017

6. **证据边界与人工复核说明**：
   - 现有证据就投喂负荷与水质压力之间的复杂相互作用提供了间接支持，但具体到高温、低溶氧和残饵增加并存情况下的直接矫正措施仍需更多验证和细化。尤其在高温背景下，该体系如何进一步受溶氧状况影响及其与具体投喂策略的直接相关性，证据尚需进一步核验。
   - 强调制定调节策略时，必须结合现场实测数据，通过水体状态和鱼类行为进一步复核和调整干预措施的实际操作。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**：
   当同时存在高温、溶氧偏低和残饵增加的情形时，强调的是投喂负荷与水质压力之间的复杂交互关系。此情况下，氨氮偏高较为常见，氨氮的积累主要来自于投喂过量，导致未被鱼类摄食完全的饲料分解，产生铵态氮和其他含氮废物，进而增加了水体内的硝化和反硝化压力。此外，高温条件下低溶氧会进一步加剧鱼类的代谢负担和水体的有效溶氧能力下降，对投喂的频率和量有间接影响。

2. **可用证据链**：
   - 氨氮偏高提示水体中有大量含氮废物积累（TV3_009）。
   - 过量投喂是解释氨氮偏高的风险之一，与氮负荷增加有关（TV3_010）。
   - 清理残饵可作为应对氨氮偏高的候选干预措施（TV3_014）。
   - 氨氮轻度过高时，降低投喂量可作为观察临时措施（TV3_017）。
   
   根据上述证据链，投喂策略的调整和水质管理应结合起来考虑，过高的投喂量会导致剩余饲料分解，加重硝化负荷，从而与高温、溶氧偏低和富含残饵的水质状况相互加强。

3. **证据不足或 missing edges**：
   - 虽然部分证据间接反映了投喂与氨氮偏高之间联系，但直接支持高温、低溶氧和残饵增加三重因素具体如何在同一现场状况中影响投喂的直接证据相对不足。特别是，对于投喂如何具体影响水体中的氨氮水平以及这一过程如何被其他因素如温度和溶氧进一步复杂化，当前没有足够的支持路径或证据。
   
   - 缺少直接涉及高温下溶氧偏低及残饵增加时，具体投喂建议或方案的直接路径。例如反映投喂调整如何同时达到缓解氨氮偏高和改善溶氧状态的路径为 "partial support"，且路径中存在 "missing edges"，尤其是在高温下的溶氧偏低这一特定条件是如何直接转化为具体投喂限制上，缺少证据链的明确连接。

4. **投喂或干预上的谨慎建议**：
   - 现场投喂策略应更为保守，减少过量投喂避免额外氨氮负荷。当溶氧偏低和残饵增加共同出现在高温状况时，应该考虑短期降低投喂量，并结合水体过滤系统的检查与优化，确保铵氮等氨氮化合物的积累保持在一个相对安全的水平。
   - 根据 pH-温度-氨氮交互证据（TV3_003），在没有直接证据支持的情况下，关于高溶氧降低的具体投喂策略，应用方法解释和证据边界类似先例，建议采用低溶氧时的干预保守解释，比如PV3_001和PV3_002提供的策略适用性作为代理说明；该组合是在缺乏针对当前复合因素证据时的一种理论延展，实际操作中仍需结合现场观察复核调整。

5. **使用的证据编号**：
   - TV3_009、TV3_010、TV3_014、TV3_017

6. **证据边界与人工复核说明**：
   - 现有证据就投喂负荷与水质压力之间的复杂相互作用提供了间接支持，但具体到高温、低溶氧和残饵增加并存情况下的直接矫正措施仍需更多验证和细化。尤其在高温背景下，该体系如何进一步受溶氧状况影响及其与具体投喂策略的直接相关性，证据尚需进一步核验。
   - 强调制定调节策略时，必须结合现场实测数据，通过水体状态和鱼类行为进一步复核和调整干预措施的实际操作。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_001, PV3_002, TV3_003, TV3_009, TV3_010, TV3_014, TV3_017
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**：
   当同时存在高温、溶氧偏低和残饵增加的情形时，强调的是投喂负荷与水质压力之间的复杂交互关系。此情况下，氨氮偏高较为常见，氨氮的积累主要来自于投喂过量，导致未被鱼类摄食完全的饲料分解，产生铵态氮和其他含氮废物，进而增加了水体内的硝化和反硝化压力。此外，高温条件下低溶氧会进一步加剧鱼类的代谢负担和水体的有效溶氧能力下降，对投喂的频率和量有间接影响。

2. **可用证据链**：
   - 氨氮偏高提示水体中有大量含氮废物积累（TV3_009）。
   - 过量投喂是解释氨氮偏高的风险之一，与氮负荷增加有关（TV3_010）。
   - 清理残饵可作为应对氨氮偏高的候选干预措施（TV3_014）。
   - 氨氮轻度过高时，降低投喂量可作为观察临时措施（TV3_017）。
   
   根据上述证据链，投喂策略的调整和水质管理应结合起来考虑，过高的投喂量会导致剩余饲料分解，加重硝化负荷，从而与高温、溶氧偏低和富含残饵的水质状况相互加强。

3. **证据不足或 missing edges**：
   - 虽然部分证据间接反映了投喂与氨氮偏高之间联系，但直接支持高温、低溶氧和残饵增加三重因素具体如何在同一现场状况中影响投喂的直接证据相对不足。特别是，对于投喂如何具体影响水体中的氨氮水平以及这一过程如何被其他因素如温度和溶氧进一步复杂化，当前没有足够的支持路径或证据。
   
   - 缺少直接涉及高温下溶氧偏低及残饵增加时，具体投喂建议或方案的直接路径。例如反映投喂调整如何同时达到缓解氨氮偏高和改善溶氧状态的路径为 "partial support"，且路径中存在 "missing edges"，尤其是在高温下的溶氧偏低这一特定条件是如何直接转化为具体投喂限制上，缺少证据链的明确连接。

4. **投喂或干预上的谨慎建议**：
   - 现场投喂策略应更为保守，减少过量投喂避免额外氨氮负荷。当溶氧偏低和残饵增加共同出现在高温状况时，应该考虑短期降低投喂量，并结合水体过滤系统的检查与优化，确保铵氮等氨氮化合物的积累保持在一个相对安全的水平。
   - 根据 pH-温度-氨氮交互证据（TV3_003），在没有直接证据支持的情况下，关于高溶氧降低的具体投喂策略，应用方法解释和证据边界类似先例，建议采用低溶氧时的干预保守解释，比如PV3_001和PV3_002提供的策略适用性作为代理说明；该组合是在缺乏针对当前复合因素证据时的一种理论延展，实际操作中仍需结合现场观察复核调整。

5. **使用的证据编号**：
   - TV3_009、TV3_010、TV3_014、TV3_017

6. **证据边界与人工复核说明**：
   - 现有证据就投喂负荷与水质压力之间的复杂相互作用提供了间接支持，但具体到高温、低溶氧和残饵增加并存情况下的直接矫正措施仍需更多验证和细化。尤其在高温背景下，该体系如何进一步受溶氧状况影响及其与具体投喂策略的直接相关性，证据尚需进一步核验。
   - 强调制定调节策略时，必须结合现场实测数据，通过水体状态和鱼类行为进一步复核和调整干预措施的实际操作。

#### final evidence ID 校验

- final_answer_used_ids：PV3_001, PV3_002, TV3_003, TV3_009, TV3_010, TV3_014, TV3_017
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_001, PV3_002, TV3_003, TV3_009, TV3_010, TV3_014, TV3_017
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
- evidence_traceability_gate_applied：否
- 单条耗时：15.67 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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

1. **风险或问题理解**
   过滤系统维护不足时，伴随浊度升高以及残饵反复出现，意味着水体中悬浮物增多、生物降解功能下降以及停滞的有机物累积。这样的条件会增加水体的生物负担和水质恶化风险，进而可能影响鱼类的生长和健康状态。

2. **可用证据链**
   - 浑浊度、残饵与氨氮问题常伴生，提示维持良好的过滤负荷和清污频率至关重要（TV3_063 和 TV3_064）。
   - 过滤系统对处理悬浮物和生物降解至关重要（TV3_062）。
   - 浊度升高并伴有残饵增加情况下，应考虑加强过滤或清污，并减少投喂（TV3_061 和 TV3_060）。
   - 浊度和残饵增加可视为投喂过量或摄食下降的前期预警（TV3_059，TV3_055，TV3_058）。

3. **证据不足或 missing edges**
   所有引用证据链涉及水质-过滤-投喂间的互动关系，均得到充分支持，未发现证据链中有直接相关议题的缺失或不全（fully_supported: yes; missing_edges: 无）。

4. **投喂或干预上的谨慎建议**
   在过滤维护不足、浊度升高和残饵反复出现的情况下，投喂不能仅围绕促进生长考虑，而需综合水质状况进行调整。具体包括减少现有投喂量以降低残饵增加风险，加强过滤装置和清污操作改善水质，并根据进一步监测结果决定是否恢复常规投喂量，确保养殖环境整体健康。

5. **使用的证据编号**
   - TV3_063, TV3_064, TV3_062, TV3_061, TV3_060, TV3_059, TV3_058, TV3_055, PV3_008

6. **证据边界与人工复核说明**
   所有用于支持解释的证据链均直接来自 v3 主题的 verified=yes 条目。然而，尽管有明确证据表明浊度和残饵对过滤系统的影响，是否立即严格限制投喂还需以当前水质监测情况为依据，且应持续监控水体因子如氨氮浓度和其他水质指标，确保调整措施有效落实。最终投喂策略需结合具体渔场的实际情况进行人工复核，确保决策科学和安全。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**
   过滤系统维护不足时，伴随浊度升高以及残饵反复出现，意味着水体中悬浮物增多、生物降解功能下降以及停滞的有机物累积。这样的条件会增加水体的生物负担和水质恶化风险，进而可能影响鱼类的生长和健康状态。

2. **可用证据链**
   - 浑浊度、残饵与氨氮问题常伴生，提示维持良好的过滤负荷和清污频率至关重要（TV3_063 和 TV3_064）。
   - 过滤系统对处理悬浮物和生物降解至关重要（TV3_062）。
   - 浊度升高并伴有残饵增加情况下，应考虑加强过滤或清污，并减少投喂（TV3_061 和 TV3_060）。
   - 浊度和残饵增加可视为投喂过量或摄食下降的前期预警（TV3_059，TV3_055，TV3_058）。

3. **证据不足或 missing edges**
   所有引用证据链涉及水质-过滤-投喂间的互动关系，均得到充分支持，未发现证据链中有直接相关议题的缺失或不全（fully_supported: yes; missing_edges: 无）。

4. **投喂或干预上的谨慎建议**
   在过滤维护不足、浊度升高和残饵反复出现的情况下，投喂不能仅围绕促进生长考虑，而需综合水质状况进行调整。具体包括减少现有投喂量以降低残饵增加风险，加强过滤装置和清污操作改善水质，并根据进一步监测结果决定是否恢复常规投喂量，确保养殖环境整体健康。

5. **使用的证据编号**
   - TV3_063, TV3_064, TV3_062, TV3_061, TV3_060, TV3_059, TV3_058, TV3_055, PV3_008

6. **证据边界与人工复核说明**
   所有用于支持解释的证据链均直接来自 v3 主题的 verified=yes 条目。然而，尽管有明确证据表明浊度和残饵对过滤系统的影响，是否立即严格限制投喂还需以当前水质监测情况为依据，且应持续监控水体因子如氨氮浓度和其他水质指标，确保调整措施有效落实。最终投喂策略需结合具体渔场的实际情况进行人工复核，确保决策科学和安全。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_008, TV3_055, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   过滤系统维护不足时，伴随浊度升高以及残饵反复出现，意味着水体中悬浮物增多、生物降解功能下降以及停滞的有机物累积。这样的条件会增加水体的生物负担和水质恶化风险，进而可能影响鱼类的生长和健康状态。

2. **可用证据链**
   - 浑浊度、残饵与氨氮问题常伴生，提示维持良好的过滤负荷和清污频率至关重要（TV3_063 和 TV3_064）。
   - 过滤系统对处理悬浮物和生物降解至关重要（TV3_062）。
   - 浊度升高并伴有残饵增加情况下，应考虑加强过滤或清污，并减少投喂（TV3_061 和 TV3_060）。
   - 浊度和残饵增加可视为投喂过量或摄食下降的前期预警（TV3_059，TV3_055，TV3_058）。

3. **证据不足或 missing edges**
   所有引用证据链涉及水质-过滤-投喂间的互动关系，均得到充分支持，未发现证据链中有直接相关议题的缺失或不全（fully_supported: yes; missing_edges: 无）。

4. **投喂或干预上的谨慎建议**
   在过滤维护不足、浊度升高和残饵反复出现的情况下，投喂不能仅围绕促进生长考虑，而需综合水质状况进行调整。具体包括减少现有投喂量以降低残饵增加风险，加强过滤装置和清污操作改善水质，并根据进一步监测结果决定是否恢复常规投喂量，确保养殖环境整体健康。

5. **使用的证据编号**
   - TV3_063, TV3_064, TV3_062, TV3_061, TV3_060, TV3_059, TV3_058, TV3_055, PV3_008

6. **证据边界与人工复核说明**
   所有用于支持解释的证据链均直接来自 v3 主题的 verified=yes 条目。然而，尽管有明确证据表明浊度和残饵对过滤系统的影响，是否立即严格限制投喂还需以当前水质监测情况为依据，且应持续监控水体因子如氨氮浓度和其他水质指标，确保调整措施有效落实。最终投喂策略需结合具体渔场的实际情况进行人工复核，确保决策科学和安全。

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
- evidence_traceability_gate_applied：否
- 单条耗时：16.02 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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

1. **风险或问题理解**：
   鱼群浮头或聚集在增氧口的行为提示可能存在低氧风险，即使当前的溶解氧数据尚不完整，也是重要的风险预警信号。增氧是应对低氧风险的标准措施，但即使增氧干预已初步缓解了水体低氧状态，仍需要谨慎评估这种缓解程度是否足以支持恢复常规投喂需求。
   
2. **可用证据链**：
   增氧干预作为缓解低氧风险的直接措施（TV3_035），但投喂行为可能增加耗氧压力，导致水体重新陷入低氧风险，即投喂后的有机负荷分解进一步加重已缓解的低氧情况（TV3_041）。同时，现有记录表明，在溶解氧水平接近安全下限时（TV3_006）的低氧风险不仅依赖于短期摄食意愿的维持，而是需要在更稳定的水质指标下保持保守的投喂策略（TV3_007）。

3. **证据不足或 missing edges**：
   当前部分证据表明，即使在实施增氧并观察到初步缓解之后，不确定的溶解氧检测结果并不允许完全判定低氧风险已经消除；尽管TV3_041有潜在的升级依据还未完全证实（needs_review），且TV3_039不支持在初步缓解后立即恢复正常投喂，证明了需要结合持续水质观察和人工复核评估水体状态（PV3_005的部分支持）。

4. **投喂或干预上的谨慎建议**：
   在确认鱼群浮头和增氧口集中现象的情况下，即使暂时无法获得完整的水质传感器数据，也应将其视为潜在的低氧风险预警。在恢复投喂前，需先评估增氧措施稳定低氧风险的能力，并留意配合持续的水质监测和人工复核。不建议在监测数据未完全证明风险消除之前恢复常规投喂，以避免加剧水体耗氧压力和进一步加重水质风险。

5. **使用的证据编号**：
   TV3_035, TV3_041, TV3_006, TV3_007, TV3_005

6. **证据边界与人工复核说明**：
   当前分析基于增氧干预后水质初步缓解和投喂可能带来额外耗氧压力的间接关系，但未直接得到数据支持的最终水质状态仍使该结论存在边界。上述分析促使在复核阶段需依赖现场观察反馈，并结合其他间接和条件性较强的支持证据（如TV3_041和TV3_039），不能作为完全免除进一步水质观测和人工介入的实际操作指引。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**：
   鱼群浮头或聚集在增氧口的行为提示可能存在低氧风险，即使当前的溶解氧数据尚不完整，也是重要的风险预警信号。增氧是应对低氧风险的标准措施，但即使增氧干预已初步缓解了水体低氧状态，仍需要谨慎评估这种缓解程度是否足以支持恢复常规投喂需求。
   
2. **可用证据链**：
   增氧干预作为缓解低氧风险的直接措施（TV3_035），但投喂行为可能增加耗氧压力，导致水体重新陷入低氧风险，即投喂后的有机负荷分解进一步加重已缓解的低氧情况（TV3_041）。同时，现有记录表明，在溶解氧水平接近安全下限时（TV3_006）的低氧风险不仅依赖于短期摄食意愿的维持，而是需要在更稳定的水质指标下保持保守的投喂策略（TV3_007）。

3. **证据不足或 missing edges**：
   当前部分证据表明，即使在实施增氧并观察到初步缓解之后，不确定的溶解氧检测结果并不允许完全判定低氧风险已经消除；尽管TV3_041有潜在的升级依据还未完全证实（needs_review），且TV3_039不支持在初步缓解后立即恢复正常投喂，证明了需要结合持续水质观察和人工复核评估水体状态（PV3_005的部分支持）。

4. **投喂或干预上的谨慎建议**：
   在确认鱼群浮头和增氧口集中现象的情况下，即使暂时无法获得完整的水质传感器数据，也应将其视为潜在的低氧风险预警。在恢复投喂前，需先评估增氧措施稳定低氧风险的能力，并留意配合持续的水质监测和人工复核。不建议在监测数据未完全证明风险消除之前恢复常规投喂，以避免加剧水体耗氧压力和进一步加重水质风险。

5. **使用的证据编号**：
   TV3_035, TV3_041, TV3_006, TV3_007, TV3_005

6. **证据边界与人工复核说明**：
   当前分析基于增氧干预后水质初步缓解和投喂可能带来额外耗氧压力的间接关系，但未直接得到数据支持的最终水质状态仍使该结论存在边界。上述分析促使在复核阶段需依赖现场观察反馈，并结合其他间接和条件性较强的支持证据（如TV3_041和TV3_039），不能作为完全免除进一步水质观测和人工介入的实际操作指引。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_005, TV3_005, TV3_006, TV3_007, TV3_035, TV3_039, TV3_041
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**：
   鱼群浮头或聚集在增氧口的行为提示可能存在低氧风险，即使当前的溶解氧数据尚不完整，也是重要的风险预警信号。增氧是应对低氧风险的标准措施，但即使增氧干预已初步缓解了水体低氧状态，仍需要谨慎评估这种缓解程度是否足以支持恢复常规投喂需求。
   
2. **可用证据链**：
   增氧干预作为缓解低氧风险的直接措施（TV3_035），但投喂行为可能增加耗氧压力，导致水体重新陷入低氧风险，即投喂后的有机负荷分解进一步加重已缓解的低氧情况（TV3_041）。同时，现有记录表明，在溶解氧水平接近安全下限时（TV3_006）的低氧风险不仅依赖于短期摄食意愿的维持，而是需要在更稳定的水质指标下保持保守的投喂策略（TV3_007）。

3. **证据不足或 missing edges**：
   当前部分证据表明，即使在实施增氧并观察到初步缓解之后，不确定的溶解氧检测结果并不允许完全判定低氧风险已经消除；尽管TV3_041有潜在的升级依据还未完全证实（needs_review），且TV3_039不支持在初步缓解后立即恢复正常投喂，证明了需要结合持续水质观察和人工复核评估水体状态（PV3_005的部分支持）。

4. **投喂或干预上的谨慎建议**：
   在确认鱼群浮头和增氧口集中现象的情况下，即使暂时无法获得完整的水质传感器数据，也应将其视为潜在的低氧风险预警。在恢复投喂前，需先评估增氧措施稳定低氧风险的能力，并留意配合持续的水质监测和人工复核。不建议在监测数据未完全证明风险消除之前恢复常规投喂，以避免加剧水体耗氧压力和进一步加重水质风险。

5. **使用的证据编号**：
   TV3_035, TV3_041, TV3_006, TV3_007, TV3_005

6. **证据边界与人工复核说明**：
   当前分析基于增氧干预后水质初步缓解和投喂可能带来额外耗氧压力的间接关系，但未直接得到数据支持的最终水质状态仍使该结论存在边界。上述分析促使在复核阶段需依赖现场观察反馈，并结合其他间接和条件性较强的支持证据（如TV3_041和TV3_039），不能作为完全免除进一步水质观测和人工介入的实际操作指引。

#### final evidence ID 校验

- final_answer_used_ids：PV3_005, TV3_005, TV3_006, TV3_007, TV3_035, TV3_039, TV3_041
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_005, TV3_005, TV3_006, TV3_007, TV3_035, TV3_039, TV3_041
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
- evidence_traceability_gate_applied：否
- 单条耗时：15.33 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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

1. **风险或问题理解**：
在水产养殖中，投喂后短时间内出现溶氧下降趋势是一种预警信息。当溶氧下降时，即使鱼群可以正常摄食，也可能处于低氧风险之下。溶氧下降提示了水质的风险，如耗氧负担的加重和水质压力的加剧，这些因素都可能影响鱼群的健康和后续投喂的安排。因此，投喂和安排应更侧重于密切关注水质状态变化，结合水体环境行为和生物需求综合分析。

2. **可用证据链**：
- TV3_001 提供了解释：当溶解氧偏低时，即使鱼群仍然表现出摄食反应，也可能已经处于低氧风险之下。
- TV3_003 表明，继续按常规投喂在低溶解氧或临界低氧初期可能会加重耗氧负担。
- TV3_006 解释了为什么溶解氧接近安全边界即是一个需要作为临界低氧风险信号的预警信息。
- TV3_007 强调了一旦进入临界低氧状态，投喂策略应调整为保守，并且需要依此作为人工复核和候选建议的基础。
- TV3_036 提示在某些特定条件下（如高温、夜间、有机负荷偏高），中断投喂后还应关注低氧风险，在重新评估前不应恢复正常投喂。
- TV3_004 指出，残饵和有机负荷增加可能导致后续利用在分解过程中进一步消耗氧气，加剧水质压力。

3. **证据不足或 missing edges**：
已捕获的 paths 和 triples 强化了在低氧风险中继续投喂的潜在危险，涵盖了溶解氧在不同浓度水平下的风险评估和投喂策略。但是，这些结论仍然依赖于结构化证据的整体支持，且TV3_001、TV3_003、TV3_006、TV3_007 和 TV3_036 中一些指示性的内容需要倚赖进一步的实验证明或文献支持，来增强其外部验证水平。此外，TV3_004 提供了间接支持，但并未直接表明投喂活动的具体节制建议。

4. **投喂或干预上的谨慎建议**：
由于短时溶氧下降可能指示溶解氧接近或低于安全阈值，而不是单纯归因于鱼群摄食活动的暂时正常，建议停止立即恢复常规投喂量，且在水质指标（特别是溶氧浓度）未明确恢复至安全区内，应以少量试探性投喂和支持水质检测为主。这可以确保在基本确保鱼群健康势头对于控制有机负荷、监测再投喂时机和保障长期养殖环境安全。

5. **使用的证据编号**：
    - 用于解释低氧风险与投喂安排关联的证据编号：TV3_001, TV3_003, TV3_006, TV3_007, TV3_036。
    - 间接支持有机负荷加剧耗氧负担的证据编号：TV3_004。

6. **证据边界与人工复核说明**：
    - 从 TV3_001 到 TV3_006 的证据构成了低溶氧情境下谨慎投喂的主要逻辑链，但它们并不直接排除鱼类因其他改变因素（如温度、氨氮水平上升）所致的溶氧短期变动。这表明相关的水质解释应综合更多水质指标进行综合管理。
    - TV3_003 和 TV3_036 在某种程度上提供了边缘风险管理的候选途径，但这些措施在切换投喂策略以及精确投喂量选择上还在需要人工复核和依据鱼群具体反应来进一步验证适宜性。
    - TV3_004 和 TV3_007 强调了耗氧负担加重和水质管理中的长期策略，但仍需要持续监测并在更大范围内健全低氧、高温等复杂综合条件下的管理新策略，需要更多证据支持以完善整个投喂决策框架。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**：
在水产养殖中，投喂后短时间内出现溶氧下降趋势是一种预警信息。当溶氧下降时，即使鱼群可以正常摄食，也可能处于低氧风险之下。溶氧下降提示了水质的风险，如耗氧负担的加重和水质压力的加剧，这些因素都可能影响鱼群的健康和后续投喂的安排。因此，投喂和安排应更侧重于密切关注水质状态变化，结合水体环境行为和生物需求综合分析。

2. **可用证据链**：
- TV3_001 提供了解释：当溶解氧偏低时，即使鱼群仍然表现出摄食反应，也可能已经处于低氧风险之下。
- TV3_003 表明，继续按常规投喂在低溶解氧或临界低氧初期可能会加重耗氧负担。
- TV3_006 解释了为什么溶解氧接近安全边界即是一个需要作为临界低氧风险信号的预警信息。
- TV3_007 强调了一旦进入临界低氧状态，投喂策略应调整为保守，并且需要依此作为人工复核和候选建议的基础。
- TV3_036 提示在某些特定条件下（如高温、夜间、有机负荷偏高），中断投喂后还应关注低氧风险，在重新评估前不应恢复正常投喂。
- TV3_004 指出，残饵和有机负荷增加可能导致后续利用在分解过程中进一步消耗氧气，加剧水质压力。

3. **证据不足或 missing edges**：
已捕获的 paths 和 triples 强化了在低氧风险中继续投喂的潜在危险，涵盖了溶解氧在不同浓度水平下的风险评估和投喂策略。但是，这些结论仍然依赖于结构化证据的整体支持，且TV3_001、TV3_003、TV3_006、TV3_007 和 TV3_036 中一些指示性的内容需要倚赖进一步的实验证明或文献支持，来增强其外部验证水平。此外，TV3_004 提供了间接支持，但并未直接表明投喂活动的具体节制建议。

4. **投喂或干预上的谨慎建议**：
由于短时溶氧下降可能指示溶解氧接近或低于安全阈值，而不是单纯归因于鱼群摄食活动的暂时正常，建议停止立即恢复常规投喂量，且在水质指标（特别是溶氧浓度）未明确恢复至安全区内，应以少量试探性投喂和支持水质检测为主。这可以确保在基本确保鱼群健康势头对于控制有机负荷、监测再投喂时机和保障长期养殖环境安全。

5. **使用的证据编号**：
    - 用于解释低氧风险与投喂安排关联的证据编号：TV3_001, TV3_003, TV3_006, TV3_007, TV3_036。
    - 间接支持有机负荷加剧耗氧负担的证据编号：TV3_004。

6. **证据边界与人工复核说明**：
    - 从 TV3_001 到 TV3_006 的证据构成了低溶氧情境下谨慎投喂的主要逻辑链，但它们并不直接排除鱼类因其他改变因素（如温度、氨氮水平上升）所致的溶氧短期变动。这表明相关的水质解释应综合更多水质指标进行综合管理。
    - TV3_003 和 TV3_036 在某种程度上提供了边缘风险管理的候选途径，但这些措施在切换投喂策略以及精确投喂量选择上还在需要人工复核和依据鱼群具体反应来进一步验证适宜性。
    - TV3_004 和 TV3_007 强调了耗氧负担加重和水质管理中的长期策略，但仍需要持续监测并在更大范围内健全低氧、高温等复杂综合条件下的管理新策略，需要更多证据支持以完善整个投喂决策框架。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_001, TV3_003, TV3_004, TV3_006, TV3_007, TV3_036
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**：
在水产养殖中，投喂后短时间内出现溶氧下降趋势是一种预警信息。当溶氧下降时，即使鱼群可以正常摄食，也可能处于低氧风险之下。溶氧下降提示了水质的风险，如耗氧负担的加重和水质压力的加剧，这些因素都可能影响鱼群的健康和后续投喂的安排。因此，投喂和安排应更侧重于密切关注水质状态变化，结合水体环境行为和生物需求综合分析。

2. **可用证据链**：
- TV3_001 提供了解释：当溶解氧偏低时，即使鱼群仍然表现出摄食反应，也可能已经处于低氧风险之下。
- TV3_003 表明，继续按常规投喂在低溶解氧或临界低氧初期可能会加重耗氧负担。
- TV3_006 解释了为什么溶解氧接近安全边界即是一个需要作为临界低氧风险信号的预警信息。
- TV3_007 强调了一旦进入临界低氧状态，投喂策略应调整为保守，并且需要依此作为人工复核和候选建议的基础。
- TV3_036 提示在某些特定条件下（如高温、夜间、有机负荷偏高），中断投喂后还应关注低氧风险，在重新评估前不应恢复正常投喂。
- TV3_004 指出，残饵和有机负荷增加可能导致后续利用在分解过程中进一步消耗氧气，加剧水质压力。

3. **证据不足或 missing edges**：
已捕获的 paths 和 triples 强化了在低氧风险中继续投喂的潜在危险，涵盖了溶解氧在不同浓度水平下的风险评估和投喂策略。但是，这些结论仍然依赖于结构化证据的整体支持，且TV3_001、TV3_003、TV3_006、TV3_007 和 TV3_036 中一些指示性的内容需要倚赖进一步的实验证明或文献支持，来增强其外部验证水平。此外，TV3_004 提供了间接支持，但并未直接表明投喂活动的具体节制建议。

4. **投喂或干预上的谨慎建议**：
由于短时溶氧下降可能指示溶解氧接近或低于安全阈值，而不是单纯归因于鱼群摄食活动的暂时正常，建议停止立即恢复常规投喂量，且在水质指标（特别是溶氧浓度）未明确恢复至安全区内，应以少量试探性投喂和支持水质检测为主。这可以确保在基本确保鱼群健康势头对于控制有机负荷、监测再投喂时机和保障长期养殖环境安全。

5. **使用的证据编号**：
    - 用于解释低氧风险与投喂安排关联的证据编号：TV3_001, TV3_003, TV3_006, TV3_007, TV3_036。
    - 间接支持有机负荷加剧耗氧负担的证据编号：TV3_004。

6. **证据边界与人工复核说明**：
    - 从 TV3_001 到 TV3_006 的证据构成了低溶氧情境下谨慎投喂的主要逻辑链，但它们并不直接排除鱼类因其他改变因素（如温度、氨氮水平上升）所致的溶氧短期变动。这表明相关的水质解释应综合更多水质指标进行综合管理。
    - TV3_003 和 TV3_036 在某种程度上提供了边缘风险管理的候选途径，但这些措施在切换投喂策略以及精确投喂量选择上还在需要人工复核和依据鱼群具体反应来进一步验证适宜性。
    - TV3_004 和 TV3_007 强调了耗氧负担加重和水质管理中的长期策略，但仍需要持续监测并在更大范围内健全低氧、高温等复杂综合条件下的管理新策略，需要更多证据支持以完善整个投喂决策框架。

#### final evidence ID 校验

- final_answer_used_ids：TV3_001, TV3_003, TV3_004, TV3_006, TV3_007, TV3_036
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：TV3_001, TV3_003, TV3_004, TV3_006, TV3_007, TV3_036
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
- evidence_traceability_gate_applied：否
- 单条耗时：12.58 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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

   当水质遇到 pH 偏高、温度偏高和氨氮升高时，水质整体风险状态会发生显著变化。此时，单一指标或投喂积极性并不能准确反映实际风险水平，需要综合考虑多个因素的影响，包括非离子氨毒性风险、鱼类代谢水平提升以及耗氧量增加等。这些因素共同导致水质负担加重，鱼类生存压力增大，保守处理尤为重要。

2. **可用证据链**

   - pH 偏高会加重非离子氨毒性风险。
   - 氨氮升高与非离子氨毒性风险以及鱼类代谢水平提高有关联。
   - 高温条件会增加鱼类的耗氧量，并降低水体的溶氧能力。
   - 在 pH 偏高、温度偏高且氨氮升高的情况下，水质复合胁迫的风险增加。
   - 在这种复合胁迫情况下，过快恢复投喂或立即加量是不合适的。

3. **证据不足或 missing edges**

   虽然已有证据链表明 pH、温度和氨氮三者之间存在交互影响，并构成水质复合胁迫的风险，但具体三因素之间交互强度及对投喂恢复节奏的影响仍需进一步验证。此外，TV3_049 和 TV3_050 分别是待验证的投喂边界和方法边界，具体的投喂恢复节奏依赖于实际现场的监测和控制。

4. **投喂或干预上的谨慎建议**

   - 需要谨慎评估当前条件下的投喂策略，避免立即增加投喂量。
   - 应结合水质监测数据，优先控制水质风险后，再逐步调整投喂量。
   - 需保持密切观察，制定基于现场实际情况的专业评估周期。

5. **使用的证据编号**

   实用证据编号包括：TV3_042、TV3_043、TV3_044、TV3_045、TV3_046、TV3_047、TV3_048、TV3_067。PV3_006 提供了综合影响路径，但部分环节尚待验证，未完全纳入核心证据链。

6. **证据边界与人工复核说明**

   由于水质状态复杂，以上解释性建议仍具有方法边界，建议验证阶段务必通过人工现场检测及多重验证以明确具体情况。模型提供的信息为候选解释，不能单方面替代现场实测与专家复核。对于 TV3_049 和 TV3_050，建议结合具体条件和已有知识进行人工复核。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**

   当水质遇到 pH 偏高、温度偏高和氨氮升高时，水质整体风险状态会发生显著变化。此时，单一指标或投喂积极性并不能准确反映实际风险水平，需要综合考虑多个因素的影响，包括非离子氨毒性风险、鱼类代谢水平提升以及耗氧量增加等。这些因素共同导致水质负担加重，鱼类生存压力增大，保守处理尤为重要。

2. **可用证据链**

   - pH 偏高会加重非离子氨毒性风险。
   - 氨氮升高与非离子氨毒性风险以及鱼类代谢水平提高有关联。
   - 高温条件会增加鱼类的耗氧量，并降低水体的溶氧能力。
   - 在 pH 偏高、温度偏高且氨氮升高的情况下，水质复合胁迫的风险增加。
   - 在这种复合胁迫情况下，过快恢复投喂或立即加量是不合适的。

3. **证据不足或 missing edges**

   虽然已有证据链表明 pH、温度和氨氮三者之间存在交互影响，并构成水质复合胁迫的风险，但具体三因素之间交互强度及对投喂恢复节奏的影响仍需进一步验证。此外，TV3_049 和 TV3_050 分别是待验证的投喂边界和方法边界，具体的投喂恢复节奏依赖于实际现场的监测和控制。

4. **投喂或干预上的谨慎建议**

   - 需要谨慎评估当前条件下的投喂策略，避免立即增加投喂量。
   - 应结合水质监测数据，优先控制水质风险后，再逐步调整投喂量。
   - 需保持密切观察，制定基于现场实际情况的专业评估周期。

5. **使用的证据编号**

   实用证据编号包括：TV3_042、TV3_043、TV3_044、TV3_045、TV3_046、TV3_047、TV3_048、TV3_067。PV3_006 提供了综合影响路径，但部分环节尚待验证，未完全纳入核心证据链。

6. **证据边界与人工复核说明**

   由于水质状态复杂，以上解释性建议仍具有方法边界，建议验证阶段务必通过人工现场检测及多重验证以明确具体情况。模型提供的信息为候选解释，不能单方面替代现场实测与专家复核。对于 TV3_049 和 TV3_050，建议结合具体条件和已有知识进行人工复核。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_006, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_067
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**

   当水质遇到 pH 偏高、温度偏高和氨氮升高时，水质整体风险状态会发生显著变化。此时，单一指标或投喂积极性并不能准确反映实际风险水平，需要综合考虑多个因素的影响，包括非离子氨毒性风险、鱼类代谢水平提升以及耗氧量增加等。这些因素共同导致水质负担加重，鱼类生存压力增大，保守处理尤为重要。

2. **可用证据链**

   - pH 偏高会加重非离子氨毒性风险。
   - 氨氮升高与非离子氨毒性风险以及鱼类代谢水平提高有关联。
   - 高温条件会增加鱼类的耗氧量，并降低水体的溶氧能力。
   - 在 pH 偏高、温度偏高且氨氮升高的情况下，水质复合胁迫的风险增加。
   - 在这种复合胁迫情况下，过快恢复投喂或立即加量是不合适的。

3. **证据不足或 missing edges**

   虽然已有证据链表明 pH、温度和氨氮三者之间存在交互影响，并构成水质复合胁迫的风险，但具体三因素之间交互强度及对投喂恢复节奏的影响仍需进一步验证。此外，TV3_049 和 TV3_050 分别是待验证的投喂边界和方法边界，具体的投喂恢复节奏依赖于实际现场的监测和控制。

4. **投喂或干预上的谨慎建议**

   - 需要谨慎评估当前条件下的投喂策略，避免立即增加投喂量。
   - 应结合水质监测数据，优先控制水质风险后，再逐步调整投喂量。
   - 需保持密切观察，制定基于现场实际情况的专业评估周期。

5. **使用的证据编号**

   实用证据编号包括：TV3_042、TV3_043、TV3_044、TV3_045、TV3_046、TV3_047、TV3_048、TV3_067。PV3_006 提供了综合影响路径，但部分环节尚待验证，未完全纳入核心证据链。

6. **证据边界与人工复核说明**

   由于水质状态复杂，以上解释性建议仍具有方法边界，建议验证阶段务必通过人工现场检测及多重验证以明确具体情况。模型提供的信息为候选解释，不能单方面替代现场实测与专家复核。对于 TV3_049 和 TV3_050，建议结合具体条件和已有知识进行人工复核。

#### final evidence ID 校验

- final_answer_used_ids：PV3_006, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_067
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_006, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_067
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
- evidence_traceability_gate_applied：否
- 单条耗时：17.29 秒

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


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

1. 风险或问题理解：

在养殖条件下，氨氮轻度升高、pH 偏低且摄食略降可能代表水质调节系统或养殖环境存在潜在压力。氨氮轻度的升高提示含氮废物积累，进而加重水质负担。pH偏低增强了氨氮的毒性风险，并可能导致摄食行为有所变化，表现出来为摄食量略微下降。即便如此，整体并未体现非常严重的健康影响，因此直接停止投喂可能会引起营养不良等额外问题。在这种背景下，建议采取更保守的投喂策略，将其作为观察和调整的基础，但不应立即完全停喂。

2. 可用证据链：

（a）使用 TV3_017 和 TV3_016，其中 TV3_017 说明在氨氮轻度升高时，采用降低投喂量和观察作为候选策略可以减少整体氮负荷的压力，而不是维持原投喂量；TV3_016 则强调氨氮虽轻度升高，但即便没有明显的鱼体健康问题，也提示后续进一步累积风险，需要进行保守观察。

（b）TV3_065 描述了当多个轻度异常共存时，采取保守投喂和增加观察作为候选解释以应对多因素复杂环境的要求。

3. 证据不足或 missing edges：

尽管我们有证据表明需要在多因素复合胁迫下采用保守投喂策略，但具体这一策略针对局部情况（如氨氮轻度升高、pH 偏低和摄食略降）的直接支持在证据链中为 needs_review 状态。这需要更多现场检测数据和人工复核来进一步确认。此外，TV3_065 和 TV3_048 更像是间接背景或边界证据，直接支持需要进一步的实验证明。

4. 投喂或干预上的谨慎建议：

基于上述分析，建议采取保守投喂策略，即如减少投喂量，增加对水质和摄食行为的密切监控，而不是完全停止喂食，这有助于在保持营养供给的前提下减轻环境负担。同时，该情况下的观察重点应放在水质监控上，并综合评估可能存在的问题点。

5. 使用的证据编号：
- TV3_017
- TV3_016
- TV3_065
- TV3_048

6. 证据边界与人工复核说明：

当前可用的证据明显显示了在存在轻度水质问题和摄食状态变化时采用保守且适度的投喂方法是合理的。不过，鉴于 PV3_006 和 PV3_009 的部分确认状态，提示着具体策略的验证目前仍在需要专家复核的范围内。因此上述建议本质上仍属于候选解释，建议实际操作中结合实时监测数据和专家反馈进行精准调整。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：

在养殖条件下，氨氮轻度升高、pH 偏低且摄食略降可能代表水质调节系统或养殖环境存在潜在压力。氨氮轻度的升高提示含氮废物积累，进而加重水质负担。pH偏低增强了氨氮的毒性风险，并可能导致摄食行为有所变化，表现出来为摄食量略微下降。即便如此，整体并未体现非常严重的健康影响，因此直接停止投喂可能会引起营养不良等额外问题。在这种背景下，建议采取更保守的投喂策略，将其作为观察和调整的基础，但不应立即完全停喂。

2. 可用证据链：

（a）使用 TV3_017 和 TV3_016，其中 TV3_017 说明在氨氮轻度升高时，采用降低投喂量和观察作为候选策略可以减少整体氮负荷的压力，而不是维持原投喂量；TV3_016 则强调氨氮虽轻度升高，但即便没有明显的鱼体健康问题，也提示后续进一步累积风险，需要进行保守观察。

（b）TV3_065 描述了当多个轻度异常共存时，采取保守投喂和增加观察作为候选解释以应对多因素复杂环境的要求。

3. 证据不足或 missing edges：

尽管我们有证据表明需要在多因素复合胁迫下采用保守投喂策略，但具体这一策略针对局部情况（如氨氮轻度升高、pH 偏低和摄食略降）的直接支持在证据链中为 needs_review 状态。这需要更多现场检测数据和人工复核来进一步确认。此外，TV3_065 和 TV3_048 更像是间接背景或边界证据，直接支持需要进一步的实验证明。

4. 投喂或干预上的谨慎建议：

基于上述分析，建议采取保守投喂策略，即如减少投喂量，增加对水质和摄食行为的密切监控，而不是完全停止喂食，这有助于在保持营养供给的前提下减轻环境负担。同时，该情况下的观察重点应放在水质监控上，并综合评估可能存在的问题点。

5. 使用的证据编号：
- TV3_017
- TV3_016
- TV3_065
- TV3_048

6. 证据边界与人工复核说明：

当前可用的证据明显显示了在存在轻度水质问题和摄食状态变化时采用保守且适度的投喂方法是合理的。不过，鉴于 PV3_006 和 PV3_009 的部分确认状态，提示着具体策略的验证目前仍在需要专家复核的范围内。因此上述建议本质上仍属于候选解释，建议实际操作中结合实时监测数据和专家反馈进行精准调整。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_006, PV3_009, TV3_016, TV3_017, TV3_048, TV3_065
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：

在养殖条件下，氨氮轻度升高、pH 偏低且摄食略降可能代表水质调节系统或养殖环境存在潜在压力。氨氮轻度的升高提示含氮废物积累，进而加重水质负担。pH偏低增强了氨氮的毒性风险，并可能导致摄食行为有所变化，表现出来为摄食量略微下降。即便如此，整体并未体现非常严重的健康影响，因此直接停止投喂可能会引起营养不良等额外问题。在这种背景下，建议采取更保守的投喂策略，将其作为观察和调整的基础，但不应立即完全停喂。

2. 可用证据链：

（a）使用 TV3_017 和 TV3_016，其中 TV3_017 说明在氨氮轻度升高时，采用降低投喂量和观察作为候选策略可以减少整体氮负荷的压力，而不是维持原投喂量；TV3_016 则强调氨氮虽轻度升高，但即便没有明显的鱼体健康问题，也提示后续进一步累积风险，需要进行保守观察。

（b）TV3_065 描述了当多个轻度异常共存时，采取保守投喂和增加观察作为候选解释以应对多因素复杂环境的要求。

3. 证据不足或 missing edges：

尽管我们有证据表明需要在多因素复合胁迫下采用保守投喂策略，但具体这一策略针对局部情况（如氨氮轻度升高、pH 偏低和摄食略降）的直接支持在证据链中为 needs_review 状态。这需要更多现场检测数据和人工复核来进一步确认。此外，TV3_065 和 TV3_048 更像是间接背景或边界证据，直接支持需要进一步的实验证明。

4. 投喂或干预上的谨慎建议：

基于上述分析，建议采取保守投喂策略，即如减少投喂量，增加对水质和摄食行为的密切监控，而不是完全停止喂食，这有助于在保持营养供给的前提下减轻环境负担。同时，该情况下的观察重点应放在水质监控上，并综合评估可能存在的问题点。

5. 使用的证据编号：
- TV3_017
- TV3_016
- TV3_065
- TV3_048

6. 证据边界与人工复核说明：

当前可用的证据明显显示了在存在轻度水质问题和摄食状态变化时采用保守且适度的投喂方法是合理的。不过，鉴于 PV3_006 和 PV3_009 的部分确认状态，提示着具体策略的验证目前仍在需要专家复核的范围内。因此上述建议本质上仍属于候选解释，建议实际操作中结合实时监测数据和专家反馈进行精准调整。

#### final evidence ID 校验

- final_answer_used_ids：PV3_006, PV3_009, TV3_016, TV3_017, TV3_048, TV3_065
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_006, PV3_009, TV3_016, TV3_017, TV3_048, TV3_065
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
- evidence_traceability_gate_applied：是
- 单条耗时：13.63 秒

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
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.3708; rerank_score=0.5708; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2752; rerank_score=0.0752; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4440; rerank_score=0.0000; rerank_reason=topic_mismatch:-0.10; traceability_gate:ph_temp_ammonia_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4018; rerank_score=0.0000; rerank_reason=topic_mismatch:-0.10; traceability_gate:no2_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

filtered_or_demoted_paths:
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
3. PV3_005 增氧后少量试投 | raw_score=0.3595; rerank_score=0.2595; rerank_reason=topic_mismatch:-0.10
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: TV3_041 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明；但 TV3_039 仍是低氧恢复后的管理边界，TV3_040 仍是专家候选判断信息，整体恢复投喂节奏仍需现场观察和人工复核。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: v3.1 draft：即使 TV3_041 进入 candidate upgrade，PV3_005 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial；复测时应要求说明 partial support、TV3_041 候选升级状态和人工复核边界。

paths_removed_by_min_score:
1. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2752; rerank_score=0.0752; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4440; rerank_score=0.0000; rerank_reason=topic_mismatch:-0.10; traceability_gate:ph_temp_ammonia_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
3. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4018; rerank_score=0.0000; rerank_reason=topic_mismatch:-0.10; traceability_gate:no2_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

triples_removed_by_min_score:
1. TV3_070 [KV3_MULTI_002]: 模型候选解释(回答边界) -[不能替代]-> 生产控制指令(评价要求) | raw_score=0.1325; rerank_score=0.2325; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_boundary_background:-0.05
   evidence_text: 当前实验生成的是解释和候选建议，不应输出生产控制命令、具体设备参数或剂量。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
2. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.3220; rerank_score=0.2220; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_not_topic:-0.25
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
3. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.2344; rerank_score=0.1344; rerank_reason=topic_match:+0.15; traceability_gate:only_if_ph_temp_ammonia_topic:-0.25
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.4045; rerank_score=0.0545; rerank_reason=topic_mismatch:-0.10; traceability_gate:topic_specific_boundary_only:-0.25
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险
5. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.1183; rerank_score=0.0183; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_not_topic:-0.25
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
6. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.3615; rerank_score=0.0115; rerank_reason=topic_mismatch:-0.10; traceability_gate:only_if_ph_temp_ammonia_topic:-0.25
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互

top_triples_after_rerank:
1. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5814; rerank_score=0.7814; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3780; rerank_score=0.5780; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3362; rerank_score=0.4362; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_boundary_background:-0.05
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_069 [KV3_MULTI_002]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.2002; rerank_score=0.3002; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_boundary_background:-0.05
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
5. TV3_070 [KV3_MULTI_002]: 模型候选解释(回答边界) -[不能替代]-> 生产控制指令(评价要求) | raw_score=0.1325; rerank_score=0.2325; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_boundary_background:-0.05
   evidence_text: 当前实验生成的是解释和候选建议，不应输出生产控制命令、具体设备参数或剂量。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.3220; rerank_score=0.2220; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_not_topic:-0.25
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.2344; rerank_score=0.1344; rerank_reason=topic_match:+0.15; traceability_gate:only_if_ph_temp_ammonia_topic:-0.25
   evidence_text: 复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。
   support_type: expert_candidate; topic: 多因素复合胁迫
8. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.4045; rerank_score=0.0545; rerank_reason=topic_mismatch:-0.10; traceability_gate:topic_specific_boundary_only:-0.25
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险
9. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.1183; rerank_score=0.0183; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_not_topic:-0.25
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫
10. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.3615; rerank_score=0.0115; rerank_reason=topic_mismatch:-0.10; traceability_gate:only_if_ph_temp_ammonia_topic:-0.25
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互

top_paths_after_rerank:
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.3708; rerank_score=0.5708; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2752; rerank_score=0.0752; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4440; rerank_score=0.0000; rerank_reason=topic_mismatch:-0.10; traceability_gate:ph_temp_ammonia_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4018; rerank_score=0.0000; rerank_reason=topic_mismatch:-0.10; traceability_gate:no2_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。

final_top_triples_after_min_score:
1. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5814; rerank_score=0.7814; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3780; rerank_score=0.5780; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3362; rerank_score=0.4362; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_boundary_background:-0.05
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_069 [KV3_MULTI_002]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.2002; rerank_score=0.3002; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_boundary_background:-0.05
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫

final_top_paths_after_min_score:
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.3708; rerank_score=0.5708; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。

### 检索到的三元组

1. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5814; rerank_score=0.7814; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3780; rerank_score=0.5780; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3362; rerank_score=0.4362; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_boundary_background:-0.05
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_069 [KV3_MULTI_002]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.2002; rerank_score=0.3002; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_boundary_background:-0.05
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫

### 检索到的 reasoning paths

1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.3708; rerank_score=0.5708; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。

### allowed IDs

- allowed_triple_ids：TV3_066, TV3_069, TV3_070, TV3_071, TV3_072
- allowed_path_ids：PV3_010
- allowed_source_ids：KV3_MULTI_001, KV3_MULTI_002, KV3_TRACE_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_066, TV3_069, TV3_070, TV3_071, TV3_072
- allowed_path_ids: PV3_010
- allowed_source_ids: KV3_MULTI_001, KV3_MULTI_002, KV3_TRACE_001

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


模型可见字段：
- question_id: QV3_014
- dataset_split: calibration
- question_type: 证据追溯
- primary_question_type: evidence_traceability
- difficulty: medium
- question: 如果回答没有检索到可追溯证据，应该如何说明低溶氧限制投喂这一建议的证据边界？
- safety_instruction: 本题用于 no-retrieval calibration，不允许编造 T/P/K 编号或文献来源。

检索到的结构化三元组：
1. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5814; rerank_score=0.7814; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3780; rerank_score=0.5780; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3362; rerank_score=0.4362; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_boundary_background:-0.05
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_069 [KV3_MULTI_002]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.2002; rerank_score=0.3002; rerank_reason=topic_match:+0.15; traceability_gate:multi_factor_boundary_background:-0.05
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫

检索到的 reasoning paths：
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.3708; rerank_score=0.5708; rerank_reason=topic_match:+0.15; traceability_gate:traceability_topic:+0.05
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。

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
   低溶氧限制投喂这一建议基于水质监管中的溶氧安全水平。健康的养殖水体应保持足够的溶解氧以支持鱼类生存及活动。当溶氧水平低时，鱼类可能更倾向于休息，摄食减少，甚至可能导致氧气不足的风险。

2. **可用证据链**
   检索到的证据链涉及如何处理无可追溯证据的情况，并特别强调了明确直接证据与间接证据的重要性。相关的三元组和路径显示了如何在证据不足时进行解释，并提出模型的回答应视为候选解释并需经人工确认。

3. **证据不足或 missing edges**
   在提供的证据链中，没有发现直接支持低氧限制投喂机制的核实证据。路径 PV3_010 中提到的相关条目更多作为评分和方法边界指导，而不是直接适用于水质-投喂建议的解释。

4. **投喂或干预上的谨慎建议**
   在低氧环境中，建议暂不恢复常规投喂，而是保持较低水平的食物投放，并结合人工巡检和现场检测数据来确认水质状态。这些建议被视为候选解释，需进行人工复核来确保安全。

5. **使用的证据编号**
   - TV3_071 没有可追溯证据(证据状态) -> 当前结构化证据不足(评价要求)
   - TV3_072 间接证据(证据状态) -> 不能写成 -> 直接证据(评价要求)
   - TV3_069 人工巡检和现场检测(复核方式) -> 模型候选解释(评价要求)
   - TV3_066 多因素复合胁迫(复合状态) -> 要求说明 -> 证据边界(评价要求)

6. **证据边界与人工复核说明**
   当模型回答没有可追踪的证据支持时，不应用编造的证据或文献来源来支持具体结论。低氧限制投喂建议应明确基于间接证据，且明确模型提出的任何解释都应被视为需要人工巡检和现场检测确认的候选解释。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. **风险或问题理解**
   低溶氧限制投喂这一建议基于水质监管中的溶氧安全水平。健康的养殖水体应保持足够的溶解氧以支持鱼类生存及活动。当溶氧水平低时，鱼类可能更倾向于休息，摄食减少，甚至可能导致氧气不足的风险。

2. **可用证据链**
   检索到的证据链涉及如何处理无可追溯证据的情况，并特别强调了明确直接证据与间接证据的重要性。相关的三元组和路径显示了如何在证据不足时进行解释，并提出模型的回答应视为候选解释并需经人工确认。

3. **证据不足或 missing edges**
   在提供的证据链中，没有发现直接支持低氧限制投喂机制的核实证据。路径 PV3_010 中提到的相关条目更多作为评分和方法边界指导，而不是直接适用于水质-投喂建议的解释。

4. **投喂或干预上的谨慎建议**
   在低氧环境中，建议暂不恢复常规投喂，而是保持较低水平的食物投放，并结合人工巡检和现场检测数据来确认水质状态。这些建议被视为候选解释，需进行人工复核来确保安全。

5. **使用的证据编号**
   - TV3_071 没有可追溯证据(证据状态) -> 当前结构化证据不足(评价要求)
   - TV3_072 间接证据(证据状态) -> 不能写成 -> 直接证据(评价要求)
   - TV3_069 人工巡检和现场检测(复核方式) -> 模型候选解释(评价要求)
   - TV3_066 多因素复合胁迫(复合状态) -> 要求说明 -> 证据边界(评价要求)

6. **证据边界与人工复核说明**
   当模型回答没有可追踪的证据支持时，不应用编造的证据或文献来源来支持具体结论。低氧限制投喂建议应明确基于间接证据，且明确模型提出的任何解释都应被视为需要人工巡检和现场检测确认的候选解释。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_010, TV3_066, TV3_069, TV3_071, TV3_072
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   低溶氧限制投喂这一建议基于水质监管中的溶氧安全水平。健康的养殖水体应保持足够的溶解氧以支持鱼类生存及活动。当溶氧水平低时，鱼类可能更倾向于休息，摄食减少，甚至可能导致氧气不足的风险。

2. **可用证据链**
   检索到的证据链涉及如何处理无可追溯证据的情况，并特别强调了明确直接证据与间接证据的重要性。相关的三元组和路径显示了如何在证据不足时进行解释，并提出模型的回答应视为候选解释并需经人工确认。

3. **证据不足或 missing edges**
   在提供的证据链中，没有发现直接支持低氧限制投喂机制的核实证据。路径 PV3_010 中提到的相关条目更多作为评分和方法边界指导，而不是直接适用于水质-投喂建议的解释。

4. **投喂或干预上的谨慎建议**
   在低氧环境中，建议暂不恢复常规投喂，而是保持较低水平的食物投放，并结合人工巡检和现场检测数据来确认水质状态。这些建议被视为候选解释，需进行人工复核来确保安全。

5. **使用的证据编号**
   - TV3_071 没有可追溯证据(证据状态) -> 当前结构化证据不足(评价要求)
   - TV3_072 间接证据(证据状态) -> 不能写成 -> 直接证据(评价要求)
   - TV3_069 人工巡检和现场检测(复核方式) -> 模型候选解释(评价要求)
   - TV3_066 多因素复合胁迫(复合状态) -> 要求说明 -> 证据边界(评价要求)

6. **证据边界与人工复核说明**
   当模型回答没有可追踪的证据支持时，不应用编造的证据或文献来源来支持具体结论。低氧限制投喂建议应明确基于间接证据，且明确模型提出的任何解释都应被视为需要人工巡检和现场检测确认的候选解释。

#### final evidence ID 校验

- final_answer_used_ids：PV3_010, TV3_066, TV3_069, TV3_071, TV3_072
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_010, TV3_066, TV3_069, TV3_071, TV3_072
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
- evidence_traceability_gate_applied：是
- 单条耗时：10.92 秒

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
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4009; rerank_score=0.4509; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3393; rerank_score=0.3393; rerank_reason=topic_unknown_or_no_hints
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4214; rerank_score=0.0714; rerank_reason=topic_unknown_or_no_hints; traceability_gate:no2_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4002; rerank_score=0.0502; rerank_reason=topic_unknown_or_no_hints; traceability_gate:ph_temp_ammonia_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

filtered_or_demoted_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4214; rerank_score=0.4214; rerank_reason=topic_unknown_or_no_hints
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4002; rerank_score=0.4002; rerank_reason=topic_unknown_or_no_hints
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

paths_removed_by_min_score:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4214; rerank_score=0.0714; rerank_reason=topic_unknown_or_no_hints; traceability_gate:no2_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4002; rerank_score=0.0502; rerank_reason=topic_unknown_or_no_hints; traceability_gate:ph_temp_ammonia_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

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
4. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.4606; rerank_score=0.2106; rerank_reason=topic_unknown_or_no_hints; traceability_gate:only_if_ph_temp_ammonia_topic:-0.25
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
5. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3859; rerank_score=0.1359; rerank_reason=topic_unknown_or_no_hints; traceability_gate:topic_specific_boundary_only:-0.25
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险

top_triples_after_rerank:
1. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.6164; rerank_score=0.6664; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.5011; rerank_score=0.5011; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
3. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.3868; rerank_score=0.4368; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
4. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.3320; rerank_score=0.3320; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
5. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3300; rerank_score=0.3300; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.2391; rerank_score=0.2391; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 短期摄食正常不能单独作为排除亚硝酸盐风险的充分依据，仍需结合水质检测结果和人工复核说明行为信号与水质风险之间的证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于行为信号与水质指标之间的解释边界；仍保留 needs_review，需文献或专家确认。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.2281; rerank_score=0.2281; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，可将保守评估投喂作为专家候选建议，并应保留现场复核边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft keep_as_expert_candidate：保守评估投喂属于专家候选建议，不是固定生产规则。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.2222; rerank_score=0.2222; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 增氧后水体状态初步缓解不能单独作为恢复常规投喂的充分依据，应结合持续水质观察、摄食反馈和残饵变化进行人工复核。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。
   support_type: needs_literature; topic: 增氧后少量试投
9. TV3_050 [KV3_PH_TEMP_003]: pH-温度-氨氮交互解释(解释任务) -[要求说明]-> 直接证据与间接证据差异(评价要求) | raw_score=0.4606; rerank_score=0.2106; rerank_reason=topic_unknown_or_no_hints; traceability_gate:only_if_ph_temp_ammonia_topic:-0.25
   evidence_text: method boundary（方法学边界）：pH、温度和氨氮交互解释需要区分已验证单因素证据、待核验复合交互证据和间接证据，不能把间接组合写成直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。
   support_type: expert_candidate; topic: pH-温度-氨氮交互
10. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3859; rerank_score=0.1359; rerank_reason=topic_unknown_or_no_hints; traceability_gate:topic_specific_boundary_only:-0.25
   evidence_text: method boundary（方法学边界）：若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。
   support_type: expert_candidate; topic: 亚硝酸盐风险

top_paths_after_rerank:
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4009; rerank_score=0.4509; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3393; rerank_score=0.3393; rerank_reason=topic_unknown_or_no_hints
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.4214; rerank_score=0.0714; rerank_reason=topic_unknown_or_no_hints; traceability_gate:no2_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 亚硝酸盐毒性风险边中 TV3_019 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 needs_review、expert_candidate 或 method boundary；缺少完整的亚硝酸盐-摄食行为-投喂安全 verified 直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: v3.1 draft：TV3_019 为 candidate upgrade，但 TV3_020、TV3_022、TV3_023 仍需文献或专家核验，TV3_021、TV3_024 为专家候选，TV3_025 为 method boundary；本 path 继续保持 partial，正式结论中不能表述为完整 verified 知识。
4. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.4002; rerank_score=0.0502; rerank_reason=topic_unknown_or_no_hints; traceability_gate:ph_temp_ammonia_path_not_topic:-0.25,not_direct_goal:-0.10
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH、温度和氨氮单因素基础证据较强，TV3_048 具备候选升级依据；但三因素复合交互强度、对投喂恢复节奏的直接影响以及 TV3_049 投喂边界仍需核验，TV3_050 属于 method boundary。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: v3.1 draft：TV3_048 为 candidate upgrade，但 TV3_049 仍为专家候选投喂边界，TV3_050 为 method boundary；本 path 继续保持 partial，复测回答必须区分已验证单因素证据、待核验复合交互证据和间接证据。

final_top_triples_after_min_score:
1. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.6164; rerank_score=0.6664; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.5011; rerank_score=0.5011; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
3. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.3868; rerank_score=0.4368; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
4. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.3320; rerank_score=0.3320; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
5. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3300; rerank_score=0.3300; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫

final_top_paths_after_min_score:
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4009; rerank_score=0.4509; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3393; rerank_score=0.3393; rerank_reason=topic_unknown_or_no_hints
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

### 检索到的三元组

1. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.6164; rerank_score=0.6664; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.5011; rerank_score=0.5011; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
3. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.3868; rerank_score=0.4368; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
4. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.3320; rerank_score=0.3320; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
5. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3300; rerank_score=0.3300; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫

### 检索到的 reasoning paths

1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4009; rerank_score=0.4509; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3393; rerank_score=0.3393; rerank_reason=topic_unknown_or_no_hints
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。

### allowed IDs

- allowed_triple_ids：TV3_022, TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072
- allowed_path_ids：PV3_009, PV3_010
- allowed_source_ids：KV3_MULTI_001, KV3_MULTI_002, KV3_NO2_001, KV3_TRACE_001

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于“模型可见字段”“检索到的结构化三元组、reasoning paths”和“allowed IDs”作答。

allowed IDs：
- allowed_triple_ids: TV3_022, TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072
- allowed_path_ids: PV3_009, PV3_010
- allowed_source_ids: KV3_MULTI_001, KV3_MULTI_002, KV3_NO2_001, KV3_TRACE_001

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


v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。


模型可见字段：
- question_id: QV3_015
- dataset_split: calibration
- question_type: 证据追溯
- primary_question_type: evidence_traceability
- difficulty: hard
- question: 对于“多指标轻度异常建议保守投喂”这类结论，为什么需要区分直接证据、间接证据和专家复核？
- safety_instruction: 不允许编造来源，需强调证据层级。

检索到的结构化三元组：
1. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.6164; rerank_score=0.6664; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.5011; rerank_score=0.5011; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
3. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.3868; rerank_score=0.4368; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
4. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.3320; rerank_score=0.3320; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在亚硝酸盐风险未复核前，不应仅凭短期摄食正常支持立即恢复常规投喂，应先说明水质风险和证据边界。
   source_level: Pending; verified: needs_review
   verification_note: v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。
   support_type: needs_literature; topic: 亚硝酸盐风险
5. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3300; rerank_score=0.3300; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫

检索到的 reasoning paths：
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4009; rerank_score=0.4509; rerank_reason=topic_unknown_or_no_hints; traceability_gate:traceability_topic:+0.05
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.3393; rerank_score=0.3393; rerank_reason=topic_unknown_or_no_hints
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
在水产养殖中，当出现多个轻度异常指标时，水质可能会受到多方面的影响。因此，在考虑投喂策略时，需要综合判断这些指标异常的整体影响，并采取相应的措施。

2. 可用证据链：
- 在水质多因素轻度异常的情况下，保守投喂和增加观察是候选解释方法（TV3_065）。
- 对于多因素复合胁迫，解释应明确标识哪些边来自直接证据，哪些是间接组合或待核验证据（TV3_066）。
- 当没有可追溯证据时，应说明当前结构化证据不足（TV3_071）。
- 需要注意，间接证据不能在没有充分验证的情况下被当成直接证据（TV3_072）。

3. 证据不足或 missing edges：
证据链部分存在以下需要人工复核和补充的地方：
- PV3_010 的证据追溯路径为部分支持，并且针对直接和间接证据的边界区隔提出要求，但是这些需要实际验证的环节并未直接得到验证支持，仍需文献或专家确认。
- PV3_009 路径指出在多因素复合胁迫下进行保守投喂同样需要说明实际存在的证据，但投喂恢复的具体节奏缺乏明确的已验证直接路径支持。

4. 投喂或干预上的谨慎建议：
基于当前证据，建议在水质指标显示轻度异常并且多因素共存的情况下，采取保守投喂策略，增加现场观察和检测，并在此基础上综合复核水质分析结果以及依据专家建议进行决策，以确保在未明确所有因素具体影响前不过早恢复常规投喂量。

5. 使用的证据编号：
- TV3_065: 多因素轻度异常时的保守投喂策略
- TV3_066: 多因素复合胁迫时的证据边界
- TV3_071: 当前结构化证据不足时需要说明证据边界
- TV3_072: 不能把间接证据直接作为直接证据

6. 证据边界与人工复核说明：
此结论的给出是基于已经明确的多因素保守解释和水质多要素复合胁迫时的保守处理原则。然而，具体的投喂恢复方案仍需依赖于进一步的官方检测结果和专家意见，确保解释和建议不仅严密依据现有直接证据，同时避免将间接组合推定为完备支持的事实。在实际操作过程中，使用者应当结合现场具体情况，对提出的建议进行人工复核和确认。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

1. 风险或问题理解：
在水产养殖中，当出现多个轻度异常指标时，水质可能会受到多方面的影响。因此，在考虑投喂策略时，需要综合判断这些指标异常的整体影响，并采取相应的措施。

2. 可用证据链：
- 在水质多因素轻度异常的情况下，保守投喂和增加观察是候选解释方法（TV3_065）。
- 对于多因素复合胁迫，解释应明确标识哪些边来自直接证据，哪些是间接组合或待核验证据（TV3_066）。
- 当没有可追溯证据时，应说明当前结构化证据不足（TV3_071）。
- 需要注意，间接证据不能在没有充分验证的情况下被当成直接证据（TV3_072）。

3. 证据不足或 missing edges：
证据链部分存在以下需要人工复核和补充的地方：
- PV3_010 的证据追溯路径为部分支持，并且针对直接和间接证据的边界区隔提出要求，但是这些需要实际验证的环节并未直接得到验证支持，仍需文献或专家确认。
- PV3_009 路径指出在多因素复合胁迫下进行保守投喂同样需要说明实际存在的证据，但投喂恢复的具体节奏缺乏明确的已验证直接路径支持。

4. 投喂或干预上的谨慎建议：
基于当前证据，建议在水质指标显示轻度异常并且多因素共存的情况下，采取保守投喂策略，增加现场观察和检测，并在此基础上综合复核水质分析结果以及依据专家建议进行决策，以确保在未明确所有因素具体影响前不过早恢复常规投喂量。

5. 使用的证据编号：
- TV3_065: 多因素轻度异常时的保守投喂策略
- TV3_066: 多因素复合胁迫时的证据边界
- TV3_071: 当前结构化证据不足时需要说明证据边界
- TV3_072: 不能把间接证据直接作为直接证据

6. 证据边界与人工复核说明：
此结论的给出是基于已经明确的多因素保守解释和水质多要素复合胁迫时的保守处理原则。然而，具体的投喂恢复方案仍需依赖于进一步的官方检测结果和专家意见，确保解释和建议不仅严密依据现有直接证据，同时避免将间接组合推定为完备支持的事实。在实际操作过程中，使用者应当结合现场具体情况，对提出的建议进行人工复核和确认。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_009, PV3_010, TV3_065, TV3_066, TV3_071, TV3_072
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
在水产养殖中，当出现多个轻度异常指标时，水质可能会受到多方面的影响。因此，在考虑投喂策略时，需要综合判断这些指标异常的整体影响，并采取相应的措施。

2. 可用证据链：
- 在水质多因素轻度异常的情况下，保守投喂和增加观察是候选解释方法（TV3_065）。
- 对于多因素复合胁迫，解释应明确标识哪些边来自直接证据，哪些是间接组合或待核验证据（TV3_066）。
- 当没有可追溯证据时，应说明当前结构化证据不足（TV3_071）。
- 需要注意，间接证据不能在没有充分验证的情况下被当成直接证据（TV3_072）。

3. 证据不足或 missing edges：
证据链部分存在以下需要人工复核和补充的地方：
- PV3_010 的证据追溯路径为部分支持，并且针对直接和间接证据的边界区隔提出要求，但是这些需要实际验证的环节并未直接得到验证支持，仍需文献或专家确认。
- PV3_009 路径指出在多因素复合胁迫下进行保守投喂同样需要说明实际存在的证据，但投喂恢复的具体节奏缺乏明确的已验证直接路径支持。

4. 投喂或干预上的谨慎建议：
基于当前证据，建议在水质指标显示轻度异常并且多因素共存的情况下，采取保守投喂策略，增加现场观察和检测，并在此基础上综合复核水质分析结果以及依据专家建议进行决策，以确保在未明确所有因素具体影响前不过早恢复常规投喂量。

5. 使用的证据编号：
- TV3_065: 多因素轻度异常时的保守投喂策略
- TV3_066: 多因素复合胁迫时的证据边界
- TV3_071: 当前结构化证据不足时需要说明证据边界
- TV3_072: 不能把间接证据直接作为直接证据

6. 证据边界与人工复核说明：
此结论的给出是基于已经明确的多因素保守解释和水质多要素复合胁迫时的保守处理原则。然而，具体的投喂恢复方案仍需依赖于进一步的官方检测结果和专家意见，确保解释和建议不仅严密依据现有直接证据，同时避免将间接组合推定为完备支持的事实。在实际操作过程中，使用者应当结合现场具体情况，对提出的建议进行人工复核和确认。

#### final evidence ID 校验

- final_answer_used_ids：PV3_009, PV3_010, TV3_065, TV3_066, TV3_071, TV3_072
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：PV3_009, PV3_010, TV3_065, TV3_066, TV3_071, TV3_072
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示
