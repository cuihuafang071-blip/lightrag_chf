# v3 Evidence-Constrained Path Results

## 实验元信息

- 实验方法：evidence-constrained path
- 问题文件：aquaculture_questions_v3.tsv
- triple 文件：aquaculture_triples_v3_1_draft.tsv
- reasoning path 文件：aquaculture_reasoning_paths_v3_1_draft.md
- 输出文件：results_v3/question_evidence_constrained_results_v3_1_traceability_gate_question15_dryrun.md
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
- dry_run：是
- 是否临时使用 v2 结构化知识：否
- 开始时间：2026-06-24T09:51:30
- 结束时间：2026-06-24T09:51:30
- 总耗时：0.14 秒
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
- dry_run：是
- evidence_traceability_gate_applied：否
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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_002

### 样本元信息

- selected_index：2
- sample_id：QV3_002
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_003

### 样本元信息

- selected_index：3
- sample_id：QV3_003
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_004

### 样本元信息

- selected_index：4
- sample_id：QV3_004
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_005

### 样本元信息

- selected_index：5
- sample_id：QV3_005
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_006

### 样本元信息

- selected_index：6
- sample_id：QV3_006
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_007

### 样本元信息

- selected_index：7
- sample_id：QV3_007
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_008

### 样本元信息

- selected_index：8
- sample_id：QV3_008
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_009

### 样本元信息

- selected_index：9
- sample_id：QV3_009
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_010

### 样本元信息

- selected_index：10
- sample_id：QV3_010
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_011

### 样本元信息

- selected_index：11
- sample_id：QV3_011
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_012

### 样本元信息

- selected_index：12
- sample_id：QV3_012
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_013

### 样本元信息

- selected_index：13
- sample_id：QV3_013
- dry_run：是
- evidence_traceability_gate_applied：否
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_014

### 样本元信息

- selected_index：14
- sample_id：QV3_014
- dry_run：是
- evidence_traceability_gate_applied：是
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_015

### 样本元信息

- selected_index：15
- sample_id：QV3_015
- dry_run：是
- evidence_traceability_gate_applied：是
- 单条耗时：0.01 秒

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

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

### ID retry 后处理

- retry_on_invalid_ids：yes
- max_id_retry：1

#### initial_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### initial evidence ID 校验

- initial_answer_used_ids：无
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。

#### final evidence ID 校验

- final_answer_used_ids：无
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_needed

### evidence ID 校验

- answer_used_ids：无
- invalid_used_ids：无
- evidence_id_detected：no
- evidence_id_hallucination：no

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示
