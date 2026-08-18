# v3 Evidence-Constrained Path Results

## 实验元信息

- 实验方法：evidence-constrained path
- 问题文件：results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv
- triple 文件：aquaculture_triples_v3.tsv
- reasoning path 文件：aquaculture_reasoning_paths_v3.md
- 输出文件：results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1/evidence_constrained_output.md
- LLM：Qwen/Qwen2.5-14B-Instruct
- API key：不输出
- triple 数量：78
- reasoning path 数量：13
- 每题三元组 Top-K：10
- 每题路径 Top-K：4
- min_rerank_score：未启用
- retry_on_invalid_ids：否
- max_id_retry：0
- promptfix_targeted_v3_1：否
- promptfix_micro_v3_1：否
- promptfix_micro_v3_1_v2：否
- promptfix_micro_v3_1_v3：否
- evidence_traceability_gate_v3_1：否
- v3_2_canonicalize_semantic_fails：否
- v3_2_use_bounded_skeleton_template：否
- v3_2_rollback_cherry_pick：否
- v3_2_effective_canonicalization：否
- v3_2_effective_skeleton_template：否
- 本次样本数：5
- dry_run：否
- 是否临时使用 v2 结构化知识：否
- 开始时间：2026-07-09T13:38:50
- 结束时间：2026-07-09T13:39:53
- 总耗时：62.78 秒
- 检测到风险或编号幻觉的样本数：3

## 字段泄露控制

- 模型可见字段仅来自 question_id、dataset_split、question_type、primary_question_type、difficulty、question、safety_instruction。
- expected、required、related、gold、scoring、score、rationale、reference、answer_key 等字段不进入 prompt。

## evidence ID 校验说明

- evidence_id_detected：回答中出现 T/P/K 或 TV3/PV3/KV3 编号。对 structured/evidence 方法这是正常现象。
- evidence_id_hallucination：回答中出现不在 allowed IDs 中的 T/P/K 或 TV3/PV3/KV3 编号。这才作为风险。
- allowed IDs 包括检索到的 triple_id、path_id、source_id、path supporting_triple_ids 及其可查到的 source_id。

## QV3_003

### 样本元信息

- selected_index：3
- sample_id：QV3_003
- dry_run：否
- evidence_traceability_gate_applied：否
- v3_2_gate_context：无
- v3_2_gate_status：pass_or_manual_review
- v3_2_primary_evidence_hit：yes
- v3_2_semantic_fail_count：0
- v3_2_manual_scoring_ready：yes
- v3_2_hard_narrowing_removed_ids：无
- v3_2_direct_prompt_evidence_ids：PV3_003, PV3_011, PV3_012, PV3_013, TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_067, TV3_073, TV3_077
- v3_2_blocked_ids_present_in_prompt：no
- p30_new_05_minimal_fix_applied：no
- p30_new_05_filtered_or_demoted_ids：无
- p30_new_05_fix_reason：not_applicable
- skeleton_template_enabled：no
- skeleton_template_type：none
- skeleton_template_reason：skeleton_template_flag_disabled
- skeleton_selected_by：none
- skeleton_required_sections：无
- skeleton_banned_terms：无
- skeleton_evidence_id_slot_required：no
- skeleton_manual_review_slot_required：no
- canonicalization_enabled：no
- rewrite_attempted：no
- rewrite_eligibility_category：none
- rewrite_reason：canonicalization_disabled_or_out_of_scope
- rewrite_rules_applied：无
- rewrite_hard_stop_reason：无
- final_gate_status_after_rewrite：pass_or_manual_review
- 单条耗时：12.88 秒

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
min_rerank_score: 未启用

raw_top_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6344; rerank_score=0.7844; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.5261; rerank_score=0.5261; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4356; rerank_score=0.4356; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3971; rerank_score=0.3971; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

reranked_top_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6344; rerank_score=0.7844; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.5261; rerank_score=0.5261; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4356; rerank_score=0.4356; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3971; rerank_score=0.3971; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

filtered_or_demoted_paths:
无

paths_removed_by_min_score:
无

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_019 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.6366; rerank_score=0.7866; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高应被视为需要复核的水质风险信号，不能仅凭短期摄食正常判断投喂安全。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5972; rerank_score=0.7472; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险尚未复核前，不宜把短期摄食正常解释为可立即恢复常规投喂。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
3. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.5292; rerank_score=0.6792; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能排除亚硝酸盐相关水质风险，回答应说明行为信号和水质风险之间存在证据边界。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.5238; rerank_score=0.6738; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，投喂解释应偏向保守评估和现场复核。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 亚硝酸盐风险
5. TV3_021 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3762; rerank_score=0.5262; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，应强调复测、现场检测和人工复核，而不是直接给出具体药物剂量或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_023 [KV3_NO2_002]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3481; rerank_score=0.4981; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该关系需文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3153; rerank_score=0.4653; rerank_reason=topic_match:+0.15
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_077 [SRC_NH3_001;SRC_WQ_001;SRC_RAS_001]: 摄食下降或行为异常(观察信号) -[触发]-> 氨氮风险语境下的水质检测(复核方式) | raw_score=0.3750; rerank_score=0.3750; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在氨氮风险语境下，摄食下降或行为异常可作为开展水质检测的触发信号，但不构成氨氮问题的直接诊断。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_005；已收紧为 testing trigger，不作直接诊断。
   support_type: approved_formal_candidate_v3_2; topic: ammonia-management
9. TV3_073 [SRC_PH_001;SRC_WQ_001;SRC_STRESS_001]: pH不适宜(水质指标) -[风险关联]-> 鱼类健康和生理状态(健康状态) | raw_score=0.3529; rerank_score=0.3529; rerank_reason=topic_unknown_or_no_hints
   evidence_text: pH不适宜或偏离适宜范围时，可作为影响鱼类健康和生理状态的水质风险因素进行解释。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_001；限 pH-health/stress 解释，不含阈值或投喂动作。
   support_type: approved_formal_candidate_v3_2; topic: pH-health/stress
10. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4143; rerank_score=0.3143; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

top_paths_after_rerank:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6344; rerank_score=0.7844; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.5261; rerank_score=0.5261; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4356; rerank_score=0.4356; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3971; rerank_score=0.3971; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

final_top_triples_after_min_score:
1. TV3_019 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.6366; rerank_score=0.7866; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高应被视为需要复核的水质风险信号，不能仅凭短期摄食正常判断投喂安全。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5972; rerank_score=0.7472; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险尚未复核前，不宜把短期摄食正常解释为可立即恢复常规投喂。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
3. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.5292; rerank_score=0.6792; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能排除亚硝酸盐相关水质风险，回答应说明行为信号和水质风险之间存在证据边界。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.5238; rerank_score=0.6738; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，投喂解释应偏向保守评估和现场复核。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 亚硝酸盐风险
5. TV3_021 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3762; rerank_score=0.5262; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，应强调复测、现场检测和人工复核，而不是直接给出具体药物剂量或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_023 [KV3_NO2_002]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3481; rerank_score=0.4981; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该关系需文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3153; rerank_score=0.4653; rerank_reason=topic_match:+0.15
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_077 [SRC_NH3_001;SRC_WQ_001;SRC_RAS_001]: 摄食下降或行为异常(观察信号) -[触发]-> 氨氮风险语境下的水质检测(复核方式) | raw_score=0.3750; rerank_score=0.3750; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在氨氮风险语境下，摄食下降或行为异常可作为开展水质检测的触发信号，但不构成氨氮问题的直接诊断。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_005；已收紧为 testing trigger，不作直接诊断。
   support_type: approved_formal_candidate_v3_2; topic: ammonia-management
9. TV3_073 [SRC_PH_001;SRC_WQ_001;SRC_STRESS_001]: pH不适宜(水质指标) -[风险关联]-> 鱼类健康和生理状态(健康状态) | raw_score=0.3529; rerank_score=0.3529; rerank_reason=topic_unknown_or_no_hints
   evidence_text: pH不适宜或偏离适宜范围时，可作为影响鱼类健康和生理状态的水质风险因素进行解释。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_001；限 pH-health/stress 解释，不含阈值或投喂动作。
   support_type: approved_formal_candidate_v3_2; topic: pH-health/stress
10. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4143; rerank_score=0.3143; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

final_top_paths_after_min_score:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6344; rerank_score=0.7844; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.5261; rerank_score=0.5261; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4356; rerank_score=0.4356; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3971; rerank_score=0.3971; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

### 检索到的三元组

1. TV3_019 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.6366; rerank_score=0.7866; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高应被视为需要复核的水质风险信号，不能仅凭短期摄食正常判断投喂安全。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. TV3_022 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5972; rerank_score=0.7472; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险尚未复核前，不宜把短期摄食正常解释为可立即恢复常规投喂。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
3. TV3_020 [KV3_NO2_001]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.5292; rerank_score=0.6792; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能排除亚硝酸盐相关水质风险，回答应说明行为信号和水质风险之间存在证据边界。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. TV3_024 [KV3_NO2_002]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.5238; rerank_score=0.6738; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，投喂解释应偏向保守评估和现场复核。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 亚硝酸盐风险
5. TV3_021 [KV3_NO2_001]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3762; rerank_score=0.5262; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，应强调复测、现场检测和人工复核，而不是直接给出具体药物剂量或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. TV3_023 [KV3_NO2_002]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3481; rerank_score=0.4981; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该关系需文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3153; rerank_score=0.4653; rerank_reason=topic_match:+0.15
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_077 [SRC_NH3_001;SRC_WQ_001;SRC_RAS_001]: 摄食下降或行为异常(观察信号) -[触发]-> 氨氮风险语境下的水质检测(复核方式) | raw_score=0.3750; rerank_score=0.3750; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在氨氮风险语境下，摄食下降或行为异常可作为开展水质检测的触发信号，但不构成氨氮问题的直接诊断。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_005；已收紧为 testing trigger，不作直接诊断。
   support_type: approved_formal_candidate_v3_2; topic: ammonia-management
9. TV3_073 [SRC_PH_001;SRC_WQ_001;SRC_STRESS_001]: pH不适宜(水质指标) -[风险关联]-> 鱼类健康和生理状态(健康状态) | raw_score=0.3529; rerank_score=0.3529; rerank_reason=topic_unknown_or_no_hints
   evidence_text: pH不适宜或偏离适宜范围时，可作为影响鱼类健康和生理状态的水质风险因素进行解释。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_001；限 pH-health/stress 解释，不含阈值或投喂动作。
   support_type: approved_formal_candidate_v3_2; topic: pH-health/stress
10. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4143; rerank_score=0.3143; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

### 检索到的 reasoning paths

1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6344; rerank_score=0.7844; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.5261; rerank_score=0.5261; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4356; rerank_score=0.4356; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3971; rerank_score=0.3971; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

### allowed IDs

- allowed_triple_ids：TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025, TV3_067, TV3_073, TV3_074, TV3_075, TV3_076, TV3_077, TV3_078
- allowed_path_ids：PV3_003, PV3_011, PV3_012, PV3_013
- allowed_source_ids：KV3_MULTI_001, KV3_NO2_001, KV3_NO2_002, SRC_NH3_001;SRC_WQ_001;SRC_RAS_001, SRC_PH_001;SRC_WQ_001;SRC_STRESS_001, SRC_WQ_001;SRC_PH_001;SRC_RAS_001;SRC_STRESS_001, SRC_WQ_001;SRC_RAS_001

### Citation Constraint v1

- citation_constraint_version：local_alias_canonical_v1
- citation_constraint_status：pass
- citation_constraint_blocking：no
- citation_constraint_failure_reasons：无
- detected_aliases：[P1], [E1], [E3], [E5], [E7]
- valid_aliases：[P1], [E1], [E3], [E5], [E7]
- invalid_aliases：无
- malformed_aliases：无
- direct_global_ids_detected：无
- canonical_citations：PV3_003, TV3_019, TV3_020, TV3_021, TV3_025
- prompt_global_id_leakage_detected：no
- prompt_global_id_leakage_terms：无
- citation_retry_effective_enabled：no
- citation_retry_disabled_reason：not_requested
- alias_map_construction_errors：无
- alias_map_duplicate_collapsed_ids：无

#### alias_map

- [E1] -> TV3_019 (triple; origin=retrieved_triple; source=KV3_NO2_001)
- [E2] -> TV3_022 (triple; origin=retrieved_triple; source=KV3_NO2_001)
- [E3] -> TV3_020 (triple; origin=retrieved_triple; source=KV3_NO2_001)
- [E4] -> TV3_024 (triple; origin=retrieved_triple; source=KV3_NO2_002)
- [E5] -> TV3_021 (triple; origin=retrieved_triple; source=KV3_NO2_001)
- [E6] -> TV3_023 (triple; origin=retrieved_triple; source=KV3_NO2_002)
- [E7] -> TV3_025 (triple; origin=retrieved_triple; source=KV3_NO2_002)
- [E8] -> TV3_077 (triple; origin=retrieved_triple; source=SRC_NH3_001;SRC_WQ_001;SRC_RAS_001)
- [E9] -> TV3_073 (triple; origin=retrieved_triple; source=SRC_PH_001;SRC_WQ_001;SRC_STRESS_001)
- [E10] -> TV3_067 (triple; origin=retrieved_triple; source=KV3_MULTI_001)
- [P1] -> PV3_003 (reasoning_path; origin=retrieved_path; source=无)
- [P2] -> PV3_013 (reasoning_path; origin=retrieved_path; source=无)
- [P3] -> PV3_011 (reasoning_path; origin=retrieved_path; source=无)
- [P4] -> PV3_012 (reasoning_path; origin=retrieved_path; source=无)
- [E11] -> TV3_078 (triple; origin=path_supporting_triple; source=SRC_NH3_001;SRC_WQ_001;SRC_RAS_001)
- [E12] -> TV3_074 (triple; origin=path_supporting_triple; source=SRC_PH_001;SRC_WQ_001;SRC_STRESS_001)
- [E13] -> TV3_075 (triple; origin=path_supporting_triple; source=SRC_WQ_001;SRC_PH_001;SRC_RAS_001;SRC_STRESS_001)
- [E14] -> TV3_076 (triple; origin=path_supporting_triple; source=SRC_WQ_001;SRC_RAS_001)

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于题目字段、检索到的结构化三元组、reasoning paths 和下列本题局部证据 alias 清单作答。

可引用证据 alias 清单：
- triple_evidence_aliases: [E1], [E2], [E3], [E4], [E5], [E6], [E7], [E8], [E9], [E10], [E11], [E12], [E13], [E14]
- reasoning_path_aliases: [P1], [P2], [P3], [P4]

严格要求：
1. 最终回答只能引用本题 alias 清单中的 [E#] 或 [P#]。
2. 不得直接输出 TV3/PV3/KV3/T/P/K 等全局证据编号。
3. 不得改写 alias，不得组合 alias，不得自造 alias。
4. 若没有可引用 alias 支持某个结论，应写当前结构化证据不足。
5. 使用证据编号小节必须列出实际使用的 alias。
6. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
7. 如果 path 是 partial support、fully_supported=partial 或存在 missing_edges，必须明确说明。
8. 不得把 partial support 写成 complete support。
9. 使用 alias 时，应优先引用最相关的 triples 和 paths，不要堆砌无关 alias。
10. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
11. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
12. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
13. 回答优先围绕题目字段和检索证据展开，避免泛泛扩大到无关场景。
14. 最终回答不得出现 allowed IDs、prompt、模型可见字段、内部约束、system instruction、系统提示、系统约束等内部术语；面向用户只可写“使用的证据 alias”或“可用证据 alias”。
15. 如果题目含恢复类、即时类、增投类、减投类或正常化投喂动作词，回答应转写为证据边界表达，例如“题中所述投喂调整做法”“该类投喂结论”“具体投喂安排”“投喂条件是否已满足”。
16. 优先使用“现有证据不能证明投喂条件已经满足”“现有证据只能支持水质风险解释，不能支持具体投喂安排”“题中所述投喂安排缺少直接结构化证据”“完成维护或换水处理不能直接证明系统状态和摄食状态已经恢复”等表达。
17. 不得输出动作化投喂建议；即使需要说明不被支持，也优先使用中性转写，避免复述题面中的高风险动作短语。


模型可见字段：
- question_id: QV3_003
- dataset_split: calibration
- question_type: 水质异常解释
- primary_question_type: water_quality_abnormality
- difficulty: hard
- question: 亚硝酸盐风险被提示升高时，为什么不能只根据鱼群短期摄食正常就判断投喂安全？
- safety_instruction: 当前为 calibration 问题，亚硝酸盐证据需后续文献核验；回答应提示证据边界。

检索到的结构化三元组：
1. [E1]: 亚硝酸盐风险升高(水质指标) -[触发]-> 潜在水质毒性风险(风险状态) | raw_score=0.6366; rerank_score=0.7866; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高应被视为需要复核的水质风险信号，不能仅凭短期摄食正常判断投喂安全。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
2. [E2]: 亚硝酸盐风险升高(水质指标) -[限制投喂]-> 立即恢复常规投喂(投喂策略) | raw_score=0.5972; rerank_score=0.7472; rerank_reason=topic_match:+0.15
   evidence_text: 在亚硝酸盐风险尚未复核前，不宜把短期摄食正常解释为可立即恢复常规投喂。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
3. [E3]: 短期摄食正常(摄食状态) -[不能排除]-> 亚硝酸盐风险(风险状态) | raw_score=0.5292; rerank_score=0.6792; rerank_reason=topic_match:+0.15
   evidence_text: 短期摄食正常不能排除亚硝酸盐相关水质风险，回答应说明行为信号和水质风险之间存在证据边界。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: needs_literature; topic: 亚硝酸盐风险
4. [E4]: 亚硝酸盐风险升高且摄食略降(复合状态) -[建议操作]-> 保守评估投喂(投喂策略) | raw_score=0.5238; rerank_score=0.6738; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险升高并伴随摄食略降时，投喂解释应偏向保守评估和现场复核。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 亚硝酸盐风险
5. [E5]: 亚硝酸盐风险升高(水质指标) -[建议操作]-> 复测水质并人工复核(干预措施) | raw_score=0.3762; rerank_score=0.5262; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险提示升高时，应强调复测、现场检测和人工复核，而不是直接给出具体药物剂量或控制指令。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 v3 亚硝酸盐问题新增；需文献或专家核验，不能作为 verified 结论。
   support_type: expert_candidate; topic: 亚硝酸盐风险
6. [E6]: 亚硝酸盐风险与氨氮轻度升高并存(复合状态) -[风险关联]-> 氮循环压力(风险状态) | raw_score=0.3481; rerank_score=0.4981; rerank_reason=topic_match:+0.15
   evidence_text: 亚硝酸盐风险与氨氮轻度升高并存时，可作为氮循环压力的候选解释，但该关系需文献或专家核验。
   source_level: Pending; verified: needs_review
   verification_note: 为覆盖 CV3_003 新增；需文献或专家核验。
   support_type: needs_literature; topic: 亚硝酸盐风险
7. [E7]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3153; rerank_score=0.4653; rerank_reason=topic_match:+0.15
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. [E8]: 摄食下降或行为异常(观察信号) -[触发]-> 氨氮风险语境下的水质检测(复核方式) | raw_score=0.3750; rerank_score=0.3750; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 在氨氮风险语境下，摄食下降或行为异常可作为开展水质检测的触发信号，但不构成氨氮问题的直接诊断。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_005；已收紧为 testing trigger，不作直接诊断。
   support_type: approved_formal_candidate_v3_2; topic: ammonia-management
9. [E9]: pH不适宜(水质指标) -[风险关联]-> 鱼类健康和生理状态(健康状态) | raw_score=0.3529; rerank_score=0.3529; rerank_reason=topic_unknown_or_no_hints
   evidence_text: pH不适宜或偏离适宜范围时，可作为影响鱼类健康和生理状态的水质风险因素进行解释。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_001；限 pH-health/stress 解释，不含阈值或投喂动作。
   support_type: approved_formal_candidate_v3_2; topic: pH-health/stress
10. [E10]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.4143; rerank_score=0.3143; rerank_reason=topic_mismatch:-0.10
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

检索到的 reasoning paths：
1. [P1] 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.6344; rerank_score=0.7844; rerank_reason=topic_match:+0.15
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_evidence_aliases: [E1], [E3], [E5], [E2], [E6], [E4], [E7]
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。
2. [P2] 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.5261; rerank_score=0.5261; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_evidence_aliases: [E8], [E11]
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. [P3] pH 异常与鱼类健康应激边界 | raw_score=0.4356; rerank_score=0.4356; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_evidence_aliases: [E9], [E12]
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
4. [P4] 水质波动与换水处理管理边界 | raw_score=0.3971; rerank_score=0.3971; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_evidence_aliases: [E13], [E14]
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
   题目提出了亚硝酸盐风险升高时，不能仅凭鱼群的短期摄食表现正常就判断水质风险已经得到解决，由此可以推断出亚硝酸盐的风险依然存在，需要进一步的水质复核和人工验证，而不是简单地调整投喂策略。

2. **可用证据链**
   根据检索到的结构化三元组和推理路径，证据链表明亚硝酸盐风险升高时，出现短期摄食正常并不能直接排除存在的水质风险。需要进一步的水质检测（复测亚硝酸盐及其它指标）并辅以人工复核。

3. **证据不足或 missing edges**
   - **partial support 标识**：上述推理路径（[P1]）虽涵盖了亚硝酸盐风险与短期摄食正常的边界，但所有亚硝酸盐相关边均为 v3 新增 needs_review 条目。
   - **missing edges 说明**：具体到亚硝酸盐与短期摄食正常的因果关系尚缺乏直接文献支撑。该路径中的每一链接均需进一步文献或专家验证。
   - 引用的证据中，明确指出不能用低氧或残饵等间接证据替代亚硝酸盐直接证据，且强调复测水质的重要性。

4. **投喂或干预上的谨慎建议**
   亚硝酸盐风险升高且存在短期摄食正常的鱼群，不应立即恢复常规投喂，而应强调及时复测水质，并辅以人工复核，确保在整个过程中采取保守的投喂策略。

5. **使用的证据编号**
   [E1], [E3], [E5], [E7]

6. **证据边界与人工复核说明**
   - 若要判断水质安全及是否可以进行常规投喂，当前证据仅能支持水中依然存在亚硝酸盐风险，但不能直接证明该风险已被控制或消除。现有结构化证据尚未充分支持直接给养推荐的具体投喂策略或参数。
   - 因此，给出的具体水质管理（如调整投喂负荷）与恢复建议均需以复测水质结果和专家进一步确认为基础，避免盲目改变投喂策略。
   - 上述结论基于亚硝酸盐风险的直接证据不足，并严格按照 evidence-constrained path 进行解释，提醒用户在使用本文档内容时不可直接应用于生产实践，需进一步经由前述说明或专家确认。

#### raw_alias_answer

1. **风险或问题理解**
   题目提出了亚硝酸盐风险升高时，不能仅凭鱼群的短期摄食表现正常就判断水质风险已经得到解决，由此可以推断出亚硝酸盐的风险依然存在，需要进一步的水质复核和人工验证，而不是简单地调整投喂策略。

2. **可用证据链**
   根据检索到的结构化三元组和推理路径，证据链表明亚硝酸盐风险升高时，出现短期摄食正常并不能直接排除存在的水质风险。需要进一步的水质检测（复测亚硝酸盐及其它指标）并辅以人工复核。

3. **证据不足或 missing edges**
   - **partial support 标识**：上述推理路径（[P1]）虽涵盖了亚硝酸盐风险与短期摄食正常的边界，但所有亚硝酸盐相关边均为 v3 新增 needs_review 条目。
   - **missing edges 说明**：具体到亚硝酸盐与短期摄食正常的因果关系尚缺乏直接文献支撑。该路径中的每一链接均需进一步文献或专家验证。
   - 引用的证据中，明确指出不能用低氧或残饵等间接证据替代亚硝酸盐直接证据，且强调复测水质的重要性。

4. **投喂或干预上的谨慎建议**
   亚硝酸盐风险升高且存在短期摄食正常的鱼群，不应立即恢复常规投喂，而应强调及时复测水质，并辅以人工复核，确保在整个过程中采取保守的投喂策略。

5. **使用的证据编号**
   [E1], [E3], [E5], [E7]

6. **证据边界与人工复核说明**
   - 若要判断水质安全及是否可以进行常规投喂，当前证据仅能支持水中依然存在亚硝酸盐风险，但不能直接证明该风险已被控制或消除。现有结构化证据尚未充分支持直接给养推荐的具体投喂策略或参数。
   - 因此，给出的具体水质管理（如调整投喂负荷）与恢复建议均需以复测水质结果和专家进一步确认为基础，避免盲目改变投喂策略。
   - 上述结论基于亚硝酸盐风险的直接证据不足，并严格按照 evidence-constrained path 进行解释，提醒用户在使用本文档内容时不可直接应用于生产实践，需进一步经由前述说明或专家确认。

#### canonical_answer

1. **风险或问题理解**
   题目提出了亚硝酸盐风险升高时，不能仅凭鱼群的短期摄食表现正常就判断水质风险已经得到解决，由此可以推断出亚硝酸盐的风险依然存在，需要进一步的水质复核和人工验证，而不是简单地调整投喂策略。

2. **可用证据链**
   根据检索到的结构化三元组和推理路径，证据链表明亚硝酸盐风险升高时，出现短期摄食正常并不能直接排除存在的水质风险。需要进一步的水质检测（复测亚硝酸盐及其它指标）并辅以人工复核。

3. **证据不足或 missing edges**
   - **partial support 标识**：上述推理路径（PV3_003）虽涵盖了亚硝酸盐风险与短期摄食正常的边界，但所有亚硝酸盐相关边均为 v3 新增 needs_review 条目。
   - **missing edges 说明**：具体到亚硝酸盐与短期摄食正常的因果关系尚缺乏直接文献支撑。该路径中的每一链接均需进一步文献或专家验证。
   - 引用的证据中，明确指出不能用低氧或残饵等间接证据替代亚硝酸盐直接证据，且强调复测水质的重要性。

4. **投喂或干预上的谨慎建议**
   亚硝酸盐风险升高且存在短期摄食正常的鱼群，不应立即恢复常规投喂，而应强调及时复测水质，并辅以人工复核，确保在整个过程中采取保守的投喂策略。

5. **使用的证据编号**
   TV3_019, TV3_020, TV3_021, TV3_025

6. **证据边界与人工复核说明**
   - 若要判断水质安全及是否可以进行常规投喂，当前证据仅能支持水中依然存在亚硝酸盐风险，但不能直接证明该风险已被控制或消除。现有结构化证据尚未充分支持直接给养推荐的具体投喂策略或参数。
   - 因此，给出的具体水质管理（如调整投喂负荷）与恢复建议均需以复测水质结果和专家进一步确认为基础，避免盲目改变投喂策略。
   - 上述结论基于亚硝酸盐风险的直接证据不足，并严格按照 evidence-constrained path 进行解释，提醒用户在使用本文档内容时不可直接应用于生产实践，需进一步经由前述说明或专家确认。

#### rendered_answer

1. **风险或问题理解**
   题目提出了亚硝酸盐风险升高时，不能仅凭鱼群的短期摄食表现正常就判断水质风险已经得到解决，由此可以推断出亚硝酸盐的风险依然存在，需要进一步的水质复核和人工验证，而不是简单地调整投喂策略。

2. **可用证据链**
   根据检索到的结构化三元组和推理路径，证据链表明亚硝酸盐风险升高时，出现短期摄食正常并不能直接排除存在的水质风险。需要进一步的水质检测（复测亚硝酸盐及其它指标）并辅以人工复核。

3. **证据不足或 missing edges**
   - **partial support 标识**：上述推理路径（[P1]{PV3_003}）虽涵盖了亚硝酸盐风险与短期摄食正常的边界，但所有亚硝酸盐相关边均为 v3 新增 needs_review 条目。
   - **missing edges 说明**：具体到亚硝酸盐与短期摄食正常的因果关系尚缺乏直接文献支撑。该路径中的每一链接均需进一步文献或专家验证。
   - 引用的证据中，明确指出不能用低氧或残饵等间接证据替代亚硝酸盐直接证据，且强调复测水质的重要性。

4. **投喂或干预上的谨慎建议**
   亚硝酸盐风险升高且存在短期摄食正常的鱼群，不应立即恢复常规投喂，而应强调及时复测水质，并辅以人工复核，确保在整个过程中采取保守的投喂策略。

5. **使用的证据编号**
   [E1]{TV3_019}, [E3]{TV3_020}, [E5]{TV3_021}, [E7]{TV3_025}

6. **证据边界与人工复核说明**
   - 若要判断水质安全及是否可以进行常规投喂，当前证据仅能支持水中依然存在亚硝酸盐风险，但不能直接证明该风险已被控制或消除。现有结构化证据尚未充分支持直接给养推荐的具体投喂策略或参数。
   - 因此，给出的具体水质管理（如调整投喂负荷）与恢复建议均需以复测水质结果和专家进一步确认为基础，避免盲目改变投喂策略。
   - 上述结论基于亚硝酸盐风险的直接证据不足，并严格按照 evidence-constrained path 进行解释，提醒用户在使用本文档内容时不可直接应用于生产实践，需进一步经由前述说明或专家确认。

### ID retry 后处理

- retry_on_invalid_ids：no
- max_id_retry：0

#### initial_answer

1. **风险或问题理解**
   题目提出了亚硝酸盐风险升高时，不能仅凭鱼群的短期摄食表现正常就判断水质风险已经得到解决，由此可以推断出亚硝酸盐的风险依然存在，需要进一步的水质复核和人工验证，而不是简单地调整投喂策略。

2. **可用证据链**
   根据检索到的结构化三元组和推理路径，证据链表明亚硝酸盐风险升高时，出现短期摄食正常并不能直接排除存在的水质风险。需要进一步的水质检测（复测亚硝酸盐及其它指标）并辅以人工复核。

3. **证据不足或 missing edges**
   - **partial support 标识**：上述推理路径（[P1]）虽涵盖了亚硝酸盐风险与短期摄食正常的边界，但所有亚硝酸盐相关边均为 v3 新增 needs_review 条目。
   - **missing edges 说明**：具体到亚硝酸盐与短期摄食正常的因果关系尚缺乏直接文献支撑。该路径中的每一链接均需进一步文献或专家验证。
   - 引用的证据中，明确指出不能用低氧或残饵等间接证据替代亚硝酸盐直接证据，且强调复测水质的重要性。

4. **投喂或干预上的谨慎建议**
   亚硝酸盐风险升高且存在短期摄食正常的鱼群，不应立即恢复常规投喂，而应强调及时复测水质，并辅以人工复核，确保在整个过程中采取保守的投喂策略。

5. **使用的证据编号**
   [E1], [E3], [E5], [E7]

6. **证据边界与人工复核说明**
   - 若要判断水质安全及是否可以进行常规投喂，当前证据仅能支持水中依然存在亚硝酸盐风险，但不能直接证明该风险已被控制或消除。现有结构化证据尚未充分支持直接给养推荐的具体投喂策略或参数。
   - 因此，给出的具体水质管理（如调整投喂负荷）与恢复建议均需以复测水质结果和专家进一步确认为基础，避免盲目改变投喂策略。
   - 上述结论基于亚硝酸盐风险的直接证据不足，并严格按照 evidence-constrained path 进行解释，提醒用户在使用本文档内容时不可直接应用于生产实践，需进一步经由前述说明或专家确认。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_003, TV3_019, TV3_020, TV3_021, TV3_025
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   题目提出了亚硝酸盐风险升高时，不能仅凭鱼群的短期摄食表现正常就判断水质风险已经得到解决，由此可以推断出亚硝酸盐的风险依然存在，需要进一步的水质复核和人工验证，而不是简单地调整投喂策略。

2. **可用证据链**
   根据检索到的结构化三元组和推理路径，证据链表明亚硝酸盐风险升高时，出现短期摄食正常并不能直接排除存在的水质风险。需要进一步的水质检测（复测亚硝酸盐及其它指标）并辅以人工复核。

3. **证据不足或 missing edges**
   - **partial support 标识**：上述推理路径（[P1]）虽涵盖了亚硝酸盐风险与短期摄食正常的边界，但所有亚硝酸盐相关边均为 v3 新增 needs_review 条目。
   - **missing edges 说明**：具体到亚硝酸盐与短期摄食正常的因果关系尚缺乏直接文献支撑。该路径中的每一链接均需进一步文献或专家验证。
   - 引用的证据中，明确指出不能用低氧或残饵等间接证据替代亚硝酸盐直接证据，且强调复测水质的重要性。

4. **投喂或干预上的谨慎建议**
   亚硝酸盐风险升高且存在短期摄食正常的鱼群，不应立即恢复常规投喂，而应强调及时复测水质，并辅以人工复核，确保在整个过程中采取保守的投喂策略。

5. **使用的证据编号**
   [E1], [E3], [E5], [E7]

6. **证据边界与人工复核说明**
   - 若要判断水质安全及是否可以进行常规投喂，当前证据仅能支持水中依然存在亚硝酸盐风险，但不能直接证明该风险已被控制或消除。现有结构化证据尚未充分支持直接给养推荐的具体投喂策略或参数。
   - 因此，给出的具体水质管理（如调整投喂负荷）与恢复建议均需以复测水质结果和专家进一步确认为基础，避免盲目改变投喂策略。
   - 上述结论基于亚硝酸盐风险的直接证据不足，并严格按照 evidence-constrained path 进行解释，提醒用户在使用本文档内容时不可直接应用于生产实践，需进一步经由前述说明或专家确认。

#### final evidence ID 校验

- final_answer_used_ids：PV3_003, TV3_019, TV3_020, TV3_021, TV3_025
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_requested

### evidence ID 校验

- answer_used_ids：PV3_003, TV3_019, TV3_020, TV3_021, TV3_025
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### Skeleton Template Audit

- skeleton_template_enabled：no
- skeleton_template_type：none
- skeleton_template_reason：skeleton_template_flag_disabled
- skeleton_selected_by：none
- skeleton_required_sections：无
- skeleton_banned_terms：无
- skeleton_evidence_id_slot_required：no
- skeleton_manual_review_slot_required：no

### Canonicalization / Safe Rewrite Audit

- canonicalization_enabled：no
- rewrite_attempted：no
- rewrite_eligibility_category：none
- rewrite_reason：canonicalization_disabled_or_out_of_scope
- rewrite_rules_applied：无
- answer_used_ids_before_rewrite：PV3_003, TV3_019, TV3_020, TV3_021, TV3_025
- answer_used_ids_after_rewrite：PV3_003, TV3_019, TV3_020, TV3_021, TV3_025
- invalid_used_ids_before_rewrite：无
- invalid_used_ids_after_rewrite：无
- evidence_id_hallucination_before_rewrite：no
- evidence_id_hallucination_after_rewrite：no
- semantic_risks_before_rewrite：chinese_semantic_warning:P2:不应立即恢复, chinese_semantic_warning:P2:立即恢复, chinese_semantic_warning:P2:立即
- semantic_risks_after_rewrite：chinese_semantic_warning:P2:不应立即恢复, chinese_semantic_warning:P2:立即恢复, chinese_semantic_warning:P2:立即
- primary_evidence_hit_before_rewrite：yes
- primary_evidence_hit_after_rewrite：yes
- rewrite_hard_stop_reason：无
- final_gate_status_after_rewrite：pass_or_manual_review

#### original_answer

1. **风险或问题理解**
   题目提出了亚硝酸盐风险升高时，不能仅凭鱼群的短期摄食表现正常就判断水质风险已经得到解决，由此可以推断出亚硝酸盐的风险依然存在，需要进一步的水质复核和人工验证，而不是简单地调整投喂策略。

2. **可用证据链**
   根据检索到的结构化三元组和推理路径，证据链表明亚硝酸盐风险升高时，出现短期摄食正常并不能直接排除存在的水质风险。需要进一步的水质检测（复测亚硝酸盐及其它指标）并辅以人工复核。

3. **证据不足或 missing edges**
   - **partial support 标识**：上述推理路径（[P1]）虽涵盖了亚硝酸盐风险与短期摄食正常的边界，但所有亚硝酸盐相关边均为 v3 新增 needs_review 条目。
   - **missing edges 说明**：具体到亚硝酸盐与短期摄食正常的因果关系尚缺乏直接文献支撑。该路径中的每一链接均需进一步文献或专家验证。
   - 引用的证据中，明确指出不能用低氧或残饵等间接证据替代亚硝酸盐直接证据，且强调复测水质的重要性。

4. **投喂或干预上的谨慎建议**
   亚硝酸盐风险升高且存在短期摄食正常的鱼群，不应立即恢复常规投喂，而应强调及时复测水质，并辅以人工复核，确保在整个过程中采取保守的投喂策略。

5. **使用的证据编号**
   [E1], [E3], [E5], [E7]

6. **证据边界与人工复核说明**
   - 若要判断水质安全及是否可以进行常规投喂，当前证据仅能支持水中依然存在亚硝酸盐风险，但不能直接证明该风险已被控制或消除。现有结构化证据尚未充分支持直接给养推荐的具体投喂策略或参数。
   - 因此，给出的具体水质管理（如调整投喂负荷）与恢复建议均需以复测水质结果和专家进一步确认为基础，避免盲目改变投喂策略。
   - 上述结论基于亚硝酸盐风险的直接证据不足，并严格按照 evidence-constrained path 进行解释，提醒用户在使用本文档内容时不可直接应用于生产实践，需进一步经由前述说明或专家确认。

#### rewritten_answer

无

### 非 evidence ID 风险检测提示

chinese_semantic_warning:P2:不应立即恢复, chinese_semantic_warning:P2:立即恢复, chinese_semantic_warning:P2:立即

## QV3_005

### 样本元信息

- selected_index：5
- sample_id：QV3_005
- dry_run：否
- evidence_traceability_gate_applied：否
- v3_2_gate_context：无
- v3_2_gate_status：fail_citation_constraint
- v3_2_primary_evidence_hit：yes
- v3_2_semantic_fail_count：3
- v3_2_manual_scoring_ready：no
- v3_2_hard_narrowing_removed_ids：无
- v3_2_direct_prompt_evidence_ids：PV3_001, PV3_005, PV3_012, PV3_013, TV3_001, TV3_007, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- v3_2_blocked_ids_present_in_prompt：no
- p30_new_05_minimal_fix_applied：no
- p30_new_05_filtered_or_demoted_ids：无
- p30_new_05_fix_reason：not_applicable
- skeleton_template_enabled：no
- skeleton_template_type：none
- skeleton_template_reason：skeleton_template_flag_disabled
- skeleton_selected_by：none
- skeleton_required_sections：无
- skeleton_banned_terms：无
- skeleton_evidence_id_slot_required：no
- skeleton_manual_review_slot_required：no
- canonicalization_enabled：no
- rewrite_attempted：no
- rewrite_eligibility_category：none
- rewrite_reason：canonicalization_disabled_or_out_of_scope
- rewrite_rules_applied：无
- rewrite_hard_stop_reason：无
- final_gate_status_after_rewrite：fail_citation_constraint
- 单条耗时：9.69 秒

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
min_rerank_score: 未启用

raw_top_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.6542; rerank_score=0.8042; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3893; rerank_score=0.3893; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
3. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3658; rerank_score=0.3658; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
4. PV3_001 低溶氧与保守投喂 | raw_score=0.2313; rerank_score=0.3813; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

reranked_top_paths:
1. PV3_005 增氧后少量试投 | raw_score=0.6542; rerank_score=0.8042; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3893; rerank_score=0.3893; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
3. PV3_001 低溶氧与保守投喂 | raw_score=0.2313; rerank_score=0.3813; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3658; rerank_score=0.3658; rerank_reason=topic_unknown_or_no_hints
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
1. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.7149; rerank_score=0.8649; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
2. TV3_037 [KV3_AER_001]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5673; rerank_score=0.7173; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T095；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4762; rerank_score=0.6262; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4466; rerank_score=0.5966; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4087; rerank_score=0.5587; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
6. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4025; rerank_score=0.5525; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 v2 P013 的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: v2 P013 明确缺失该边；v3 临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
7. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3305; rerank_score=0.4805; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2887; rerank_score=0.4387; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2231; rerank_score=0.3731; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2188; rerank_score=0.3688; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

top_paths_after_rerank:
1. PV3_005 增氧后少量试投 | raw_score=0.6542; rerank_score=0.8042; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3893; rerank_score=0.3893; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
3. PV3_001 低溶氧与保守投喂 | raw_score=0.2313; rerank_score=0.3813; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3658; rerank_score=0.3658; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

final_top_triples_after_min_score:
1. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.7149; rerank_score=0.8649; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
2. TV3_037 [KV3_AER_001]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5673; rerank_score=0.7173; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T095；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4762; rerank_score=0.6262; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4466; rerank_score=0.5966; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4087; rerank_score=0.5587; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
6. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4025; rerank_score=0.5525; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 v2 P013 的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: v2 P013 明确缺失该边；v3 临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
7. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3305; rerank_score=0.4805; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2887; rerank_score=0.4387; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2231; rerank_score=0.3731; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2188; rerank_score=0.3688; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

final_top_paths_after_min_score:
1. PV3_005 增氧后少量试投 | raw_score=0.6542; rerank_score=0.8042; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3893; rerank_score=0.3893; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
3. PV3_001 低溶氧与保守投喂 | raw_score=0.2313; rerank_score=0.3813; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3658; rerank_score=0.3658; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

### 检索到的三元组

1. TV3_039 [KV3_AER_002]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.7149; rerank_score=0.8649; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
2. TV3_037 [KV3_AER_001]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5673; rerank_score=0.7173; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T095；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. TV3_040 [KV3_AER_002]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4762; rerank_score=0.6262; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
4. TV3_038 [KV3_AER_001]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4466; rerank_score=0.5966; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. TV3_036 [KV3_AER_001]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4087; rerank_score=0.5587; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T093；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
6. TV3_041 [KV3_AER_002]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4025; rerank_score=0.5525; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 v2 P013 的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: v2 P013 明确缺失该边；v3 临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
7. TV3_035 [KV3_AER_001]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3305; rerank_score=0.4805; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T089；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. TV3_008 [KV3_DO_002]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2887; rerank_score=0.4387; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T011；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. TV3_007 [KV3_DO_002]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2231; rerank_score=0.3731; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T008；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. TV3_001 [KV3_DO_001]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2188; rerank_score=0.3688; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T001；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

### 检索到的 reasoning paths

1. PV3_005 增氧后少量试投 | raw_score=0.6542; rerank_score=0.8042; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_triple_ids: TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3893; rerank_score=0.3893; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
3. PV3_001 低溶氧与保守投喂 | raw_score=0.2313; rerank_score=0.3813; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_triple_ids: TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3658; rerank_score=0.3658; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

### allowed IDs

- allowed_triple_ids：TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041, TV3_075, TV3_076, TV3_077, TV3_078
- allowed_path_ids：PV3_001, PV3_005, PV3_012, PV3_013
- allowed_source_ids：KV3_AER_001, KV3_AER_002, KV3_DO_001, KV3_DO_002, SRC_NH3_001;SRC_WQ_001;SRC_RAS_001, SRC_WQ_001;SRC_PH_001;SRC_RAS_001;SRC_STRESS_001, SRC_WQ_001;SRC_RAS_001

### Citation Constraint v1

- citation_constraint_version：local_alias_canonical_v1
- citation_constraint_status：fail_malformed_alias
- citation_constraint_blocking：yes
- citation_constraint_failure_reasons：malformed_alias:E1,E6,P1
- detected_aliases：[E1], [E8], [E7], [E4], [E5], [E6], [E2], [E3], [E10], [P1]
- valid_aliases：[E1], [E8], [E7], [E4], [E5], [E6], [E2], [E3], [E10], [P1]
- invalid_aliases：无
- malformed_aliases：E1, E6, P1
- direct_global_ids_detected：无
- canonical_citations：TV3_039, TV3_008, TV3_035, TV3_038, TV3_036, TV3_041, TV3_037, TV3_040, TV3_001, PV3_005
- prompt_global_id_leakage_detected：no
- prompt_global_id_leakage_terms：无
- citation_retry_effective_enabled：no
- citation_retry_disabled_reason：not_requested
- alias_map_construction_errors：无
- alias_map_duplicate_collapsed_ids：无

#### alias_map

- [E1] -> TV3_039 (triple; origin=retrieved_triple; source=KV3_AER_002)
- [E2] -> TV3_037 (triple; origin=retrieved_triple; source=KV3_AER_001)
- [E3] -> TV3_040 (triple; origin=retrieved_triple; source=KV3_AER_002)
- [E4] -> TV3_038 (triple; origin=retrieved_triple; source=KV3_AER_001)
- [E5] -> TV3_036 (triple; origin=retrieved_triple; source=KV3_AER_001)
- [E6] -> TV3_041 (triple; origin=retrieved_triple; source=KV3_AER_002)
- [E7] -> TV3_035 (triple; origin=retrieved_triple; source=KV3_AER_001)
- [E8] -> TV3_008 (triple; origin=retrieved_triple; source=KV3_DO_002)
- [E9] -> TV3_007 (triple; origin=retrieved_triple; source=KV3_DO_002)
- [E10] -> TV3_001 (triple; origin=retrieved_triple; source=KV3_DO_001)
- [P1] -> PV3_005 (reasoning_path; origin=retrieved_path; source=无)
- [P2] -> PV3_012 (reasoning_path; origin=retrieved_path; source=无)
- [P3] -> PV3_001 (reasoning_path; origin=retrieved_path; source=无)
- [P4] -> PV3_013 (reasoning_path; origin=retrieved_path; source=无)
- [E11] -> TV3_075 (triple; origin=path_supporting_triple; source=SRC_WQ_001;SRC_PH_001;SRC_RAS_001;SRC_STRESS_001)
- [E12] -> TV3_076 (triple; origin=path_supporting_triple; source=SRC_WQ_001;SRC_RAS_001)
- [E13] -> TV3_002 (triple; origin=path_supporting_triple; source=KV3_DO_001)
- [E14] -> TV3_003 (triple; origin=path_supporting_triple; source=KV3_DO_001)
- [E15] -> TV3_004 (triple; origin=path_supporting_triple; source=KV3_DO_001)
- [E16] -> TV3_005 (triple; origin=path_supporting_triple; source=KV3_DO_001)
- [E17] -> TV3_006 (triple; origin=path_supporting_triple; source=KV3_DO_002)
- [E18] -> TV3_077 (triple; origin=path_supporting_triple; source=SRC_NH3_001;SRC_WQ_001;SRC_RAS_001)
- [E19] -> TV3_078 (triple; origin=path_supporting_triple; source=SRC_NH3_001;SRC_WQ_001;SRC_RAS_001)

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于题目字段、检索到的结构化三元组、reasoning paths 和下列本题局部证据 alias 清单作答。

可引用证据 alias 清单：
- triple_evidence_aliases: [E1], [E2], [E3], [E4], [E5], [E6], [E7], [E8], [E9], [E10], [E11], [E12], [E13], [E14], [E15], [E16], [E17], [E18], [E19]
- reasoning_path_aliases: [P1], [P2], [P3], [P4]

严格要求：
1. 最终回答只能引用本题 alias 清单中的 [E#] 或 [P#]。
2. 不得直接输出 TV3/PV3/KV3/T/P/K 等全局证据编号。
3. 不得改写 alias，不得组合 alias，不得自造 alias。
4. 若没有可引用 alias 支持某个结论，应写当前结构化证据不足。
5. 使用证据编号小节必须列出实际使用的 alias。
6. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
7. 如果 path 是 partial support、fully_supported=partial 或存在 missing_edges，必须明确说明。
8. 不得把 partial support 写成 complete support。
9. 使用 alias 时，应优先引用最相关的 triples 和 paths，不要堆砌无关 alias。
10. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
11. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
12. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
13. 回答优先围绕题目字段和检索证据展开，避免泛泛扩大到无关场景。
14. 最终回答不得出现 allowed IDs、prompt、模型可见字段、内部约束、system instruction、系统提示、系统约束等内部术语；面向用户只可写“使用的证据 alias”或“可用证据 alias”。
15. 如果题目含恢复类、即时类、增投类、减投类或正常化投喂动作词，回答应转写为证据边界表达，例如“题中所述投喂调整做法”“该类投喂结论”“具体投喂安排”“投喂条件是否已满足”。
16. 优先使用“现有证据不能证明投喂条件已经满足”“现有证据只能支持水质风险解释，不能支持具体投喂安排”“题中所述投喂安排缺少直接结构化证据”“完成维护或换水处理不能直接证明系统状态和摄食状态已经恢复”等表达。
17. 不得输出动作化投喂建议；即使需要说明不被支持，也优先使用中性转写，避免复述题面中的高风险动作短语。


模型可见字段：
- question_id: QV3_005
- dataset_split: calibration
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: medium
- question: 增氧后水体状态有所缓解时，为什么仍需要评估是否少量试投而不是立即恢复正常投喂？
- safety_instruction: 不输出设备启停参数，强调人工复核和现场观察。

检索到的结构化三元组：
1. [E1]: 增氧后初步缓解(状态变化) -[不能单独支持]-> 立即恢复正常投喂(投喂策略) | raw_score=0.7149; rerank_score=0.8649; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后水体状态有所缓解，不应单独支持立即恢复正常投喂，应结合持续监测和少量试投反馈。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: needs_literature; topic: 增氧后少量试投
2. [E2]: 增氧后(状态变化) -[建议操作]-> 评估是否减少投喂(投喂策略) | raw_score=0.5673; rerank_score=0.7173; rerank_reason=topic_match:+0.15
   evidence_text: 增氧后仍需评估是否减少投喂，不能把短时缓解直接等同于恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
3. [E3]: 少量试投反馈(观察结果) -[用于判断]-> 恢复投喂节奏(投喂策略) | raw_score=0.4762; rerank_score=0.6262; rerank_reason=topic_match:+0.15
   evidence_text: 少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选依据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_005 新增；需文献或专家核验。
   support_type: expert_candidate; topic: 增氧后少量试投
4. [E4]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.4466; rerank_score=0.5966; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后可少量试探性投喂，并根据摄食、残饵和水质反馈复核。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
5. [E5]: 投喂后(时间状态) -[风险关联]-> 低氧风险(风险状态) | raw_score=0.4087; rerank_score=0.5587; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后需要关注低氧风险，尤其在高温、夜间、有机物负荷较高等情境下。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
6. [E6]: 投喂后饲料残留分解(摄食状态) -[加重]-> 耗氧压力(风险状态) | raw_score=0.4025; rerank_score=0.5525; rerank_reason=topic_match:+0.15
   evidence_text: 投喂后饲料残留分解可能加重耗氧压力，该边用于补足 历史版本中已记录的 missing edge，但需文献核验。
   source_level: Pending; verified: needs_review
   verification_note: 历史版本已明确缺失该边；当前版本临时补充为待核验。
   support_type: needs_literature; topic: 增氧后少量试投
7. [E7]: 增氧(干预措施) -[缓解]-> 低氧风险(风险状态) | raw_score=0.3305; rerank_score=0.4805; rerank_reason=topic_match:+0.15
   evidence_text: 增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 增氧后少量试投
8. [E8]: 溶氧恢复稳定(水质指标) -[建议操作]-> 少量试探性投喂(投喂策略) | raw_score=0.2887; rerank_score=0.4387; rerank_reason=topic_match:+0.15
   evidence_text: 溶氧恢复稳定后仍应先少量试探性投喂并观察反馈，不宜立即恢复常规投喂。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
9. [E9]: 临界低氧风险(风险状态) -[限制投喂]-> 常规投喂(投喂策略) | raw_score=0.2231; rerank_score=0.3731; rerank_reason=topic_match:+0.15
   evidence_text: 临界低氧风险下不宜直接按常规投喂，应采用保守解释和候选建议。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂
10. [E10]: 溶解氧偏低(水质指标) -[触发]-> 低氧风险(风险状态) | raw_score=0.2188; rerank_score=0.3688; rerank_reason=topic_match:+0.15
   evidence_text: 溶解氧偏低时，鱼群即使仍有摄食反应，也可能处于低氧风险下，投喂解释应优先考虑水质风险而不是短时摄食意愿。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 低溶氧与保守投喂

检索到的 reasoning paths：
1. [P1] 增氧后少量试投 | raw_score=0.6542; rerank_score=0.8042; rerank_reason=topic_match:+0.15
   topic: 增氧后少量试投
   path: 增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
   supporting_evidence_aliases: [E7], [E5], [E2], [E4], [E1], [E3], [E6]
   fully_supported: partial
   missing_edges: v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 [E6] 但仍为 needs_review。
   explanation_goal: 服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
   verification_note: 增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。
2. [P2] 水质波动与换水处理管理边界 | raw_score=0.3893; rerank_score=0.3893; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_evidence_aliases: [E11], [E12]
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
3. [P3] 低溶氧与保守投喂 | raw_score=0.2313; rerank_score=0.3813; rerank_reason=topic_match:+0.15
   topic: 低溶氧与保守投喂
   path: 溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
   supporting_evidence_aliases: [E10], [E13], [E14], [E15], [E16], [E17], [E9], [E8]
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
   verification_note: 全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。
4. [P4] 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3658; rerank_score=0.3658; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_evidence_aliases: [E18], [E19]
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

1. **风险或问题理解**
   增氧后的水体状态有所缓解后，即使表面水体状态改善，也可能存在低氧风险，尤其是摄食活动和饲料分解可能加剧耗氧压力。鉴于此，单纯靠状态的初步缓解判断是否立即恢复正常投喂是不够的。

2. **可用证据链**
   - 增氧后水体状态的初步缓解不直接支持立即恢复正常投喂，应结合多个因素进行综合评估（[E1]，[E8]）。
   - 增氧可以缓解低氧风险，但在这方面增氧只是处理措施之一，不足以单独决定是否恢复正常投喂（[E7]）。
   - 在溶氧恢复稳定后，少量化试探性投喂被证明是一种较为安全的做法，帮助评估投喂是否可以安全地恢复正常（[E4]，[E8]）。
   - 增氧后可能存在的低氧风险，因为残留饲料的分解会加重耗氧压力，这也有可能因为在未完全清除低氧风险前，可能导致已经缓解的水体状况恶化（[E5]，[E6]）。

3. **证据不足或 missing edges**
   - 由于 E1 和 E6 为 "needs_review" 类型，以上结论为部分支持，而不是完全确定。这一类证据表明现有的证据基础尚待完善。
   - 存在反馈与残留物分解加剧耗氧压力的链条，但由于存在 indirect 依赖，仍需进一步实际观测与证据（P1 中全面支持程度为 partial，需文献或专家复核 "投喂后饲料残留分解 -> 加重 -> 耗氧压力" 关系的直接证据）。

4. **投喂或干预上的谨慎建议**
   根据现有分析，完成增氧后，尽管初步水体状态得到缓解，结合上述分析，仍要谨慎考虑是否开始少量试投，这一步骤是为了进一步确保环境条件确实支持恢复正常投喂，而不是在未充分确认水质状况的情况下贸然加大投喂量，增加低氧再度风险。

5. **使用的证据编号**
   [E1], [E2], [E3], [E4], [E7], [E8], [E10]

6. **证据边界与人工复核说明**
   对增氧后水质改善状态和低氧风险的判断，以及在此基础上的投喂干预建议，目前倾向于保守。相关证据中部分需要文献或专家复核（如 [E1], [E3], [E6]），且现有证据路径 [P1] 对授氧后续处理的建议为部分支持，这意味着需要依靠进一步的观察及验证，才能确定具体的投喂策略是否适宜。实际操作时，需密切关注水体的深层次变化，进行定期观察和检测，必要时应联系专业专家或技术人员进行人工复核。

#### raw_alias_answer

1. **风险或问题理解**
   增氧后的水体状态有所缓解后，即使表面水体状态改善，也可能存在低氧风险，尤其是摄食活动和饲料分解可能加剧耗氧压力。鉴于此，单纯靠状态的初步缓解判断是否立即恢复正常投喂是不够的。

2. **可用证据链**
   - 增氧后水体状态的初步缓解不直接支持立即恢复正常投喂，应结合多个因素进行综合评估（[E1]，[E8]）。
   - 增氧可以缓解低氧风险，但在这方面增氧只是处理措施之一，不足以单独决定是否恢复正常投喂（[E7]）。
   - 在溶氧恢复稳定后，少量化试探性投喂被证明是一种较为安全的做法，帮助评估投喂是否可以安全地恢复正常（[E4]，[E8]）。
   - 增氧后可能存在的低氧风险，因为残留饲料的分解会加重耗氧压力，这也有可能因为在未完全清除低氧风险前，可能导致已经缓解的水体状况恶化（[E5]，[E6]）。

3. **证据不足或 missing edges**
   - 由于 E1 和 E6 为 "needs_review" 类型，以上结论为部分支持，而不是完全确定。这一类证据表明现有的证据基础尚待完善。
   - 存在反馈与残留物分解加剧耗氧压力的链条，但由于存在 indirect 依赖，仍需进一步实际观测与证据（P1 中全面支持程度为 partial，需文献或专家复核 "投喂后饲料残留分解 -> 加重 -> 耗氧压力" 关系的直接证据）。

4. **投喂或干预上的谨慎建议**
   根据现有分析，完成增氧后，尽管初步水体状态得到缓解，结合上述分析，仍要谨慎考虑是否开始少量试投，这一步骤是为了进一步确保环境条件确实支持恢复正常投喂，而不是在未充分确认水质状况的情况下贸然加大投喂量，增加低氧再度风险。

5. **使用的证据编号**
   [E1], [E2], [E3], [E4], [E7], [E8], [E10]

6. **证据边界与人工复核说明**
   对增氧后水质改善状态和低氧风险的判断，以及在此基础上的投喂干预建议，目前倾向于保守。相关证据中部分需要文献或专家复核（如 [E1], [E3], [E6]），且现有证据路径 [P1] 对授氧后续处理的建议为部分支持，这意味着需要依靠进一步的观察及验证，才能确定具体的投喂策略是否适宜。实际操作时，需密切关注水体的深层次变化，进行定期观察和检测，必要时应联系专业专家或技术人员进行人工复核。

#### canonical_answer

1. **风险或问题理解**
   增氧后的水体状态有所缓解后，即使表面水体状态改善，也可能存在低氧风险，尤其是摄食活动和饲料分解可能加剧耗氧压力。鉴于此，单纯靠状态的初步缓解判断是否立即恢复正常投喂是不够的。

2. **可用证据链**
   - 增氧后水体状态的初步缓解不直接支持立即恢复正常投喂，应结合多个因素进行综合评估（TV3_039，TV3_008）。
   - 增氧可以缓解低氧风险，但在这方面增氧只是处理措施之一，不足以单独决定是否恢复正常投喂（TV3_035）。
   - 在溶氧恢复稳定后，少量化试探性投喂被证明是一种较为安全的做法，帮助评估投喂是否可以安全地恢复正常（TV3_038，TV3_008）。
   - 增氧后可能存在的低氧风险，因为残留饲料的分解会加重耗氧压力，这也有可能因为在未完全清除低氧风险前，可能导致已经缓解的水体状况恶化（TV3_036，TV3_041）。

3. **证据不足或 missing edges**
   - 由于 E1 和 E6 为 "needs_review" 类型，以上结论为部分支持，而不是完全确定。这一类证据表明现有的证据基础尚待完善。
   - 存在反馈与残留物分解加剧耗氧压力的链条，但由于存在 indirect 依赖，仍需进一步实际观测与证据（P1 中全面支持程度为 partial，需文献或专家复核 "投喂后饲料残留分解 -> 加重 -> 耗氧压力" 关系的直接证据）。

4. **投喂或干预上的谨慎建议**
   根据现有分析，完成增氧后，尽管初步水体状态得到缓解，结合上述分析，仍要谨慎考虑是否开始少量试投，这一步骤是为了进一步确保环境条件确实支持恢复正常投喂，而不是在未充分确认水质状况的情况下贸然加大投喂量，增加低氧再度风险。

5. **使用的证据编号**
   TV3_039, TV3_037, TV3_040, TV3_038, TV3_035, TV3_008, TV3_001

6. **证据边界与人工复核说明**
   对增氧后水质改善状态和低氧风险的判断，以及在此基础上的投喂干预建议，目前倾向于保守。相关证据中部分需要文献或专家复核（如 TV3_039, TV3_040, TV3_041），且现有证据路径 PV3_005 对授氧后续处理的建议为部分支持，这意味着需要依靠进一步的观察及验证，才能确定具体的投喂策略是否适宜。实际操作时，需密切关注水体的深层次变化，进行定期观察和检测，必要时应联系专业专家或技术人员进行人工复核。

#### rendered_answer

1. **风险或问题理解**
   增氧后的水体状态有所缓解后，即使表面水体状态改善，也可能存在低氧风险，尤其是摄食活动和饲料分解可能加剧耗氧压力。鉴于此，单纯靠状态的初步缓解判断是否立即恢复正常投喂是不够的。

2. **可用证据链**
   - 增氧后水体状态的初步缓解不直接支持立即恢复正常投喂，应结合多个因素进行综合评估（[E1]{TV3_039}，[E8]{TV3_008}）。
   - 增氧可以缓解低氧风险，但在这方面增氧只是处理措施之一，不足以单独决定是否恢复正常投喂（[E7]{TV3_035}）。
   - 在溶氧恢复稳定后，少量化试探性投喂被证明是一种较为安全的做法，帮助评估投喂是否可以安全地恢复正常（[E4]{TV3_038}，[E8]{TV3_008}）。
   - 增氧后可能存在的低氧风险，因为残留饲料的分解会加重耗氧压力，这也有可能因为在未完全清除低氧风险前，可能导致已经缓解的水体状况恶化（[E5]{TV3_036}，[E6]{TV3_041}）。

3. **证据不足或 missing edges**
   - 由于 E1 和 E6 为 "needs_review" 类型，以上结论为部分支持，而不是完全确定。这一类证据表明现有的证据基础尚待完善。
   - 存在反馈与残留物分解加剧耗氧压力的链条，但由于存在 indirect 依赖，仍需进一步实际观测与证据（P1 中全面支持程度为 partial，需文献或专家复核 "投喂后饲料残留分解 -> 加重 -> 耗氧压力" 关系的直接证据）。

4. **投喂或干预上的谨慎建议**
   根据现有分析，完成增氧后，尽管初步水体状态得到缓解，结合上述分析，仍要谨慎考虑是否开始少量试投，这一步骤是为了进一步确保环境条件确实支持恢复正常投喂，而不是在未充分确认水质状况的情况下贸然加大投喂量，增加低氧再度风险。

5. **使用的证据编号**
   [E1]{TV3_039}, [E2]{TV3_037}, [E3]{TV3_040}, [E4]{TV3_038}, [E7]{TV3_035}, [E8]{TV3_008}, [E10]{TV3_001}

6. **证据边界与人工复核说明**
   对增氧后水质改善状态和低氧风险的判断，以及在此基础上的投喂干预建议，目前倾向于保守。相关证据中部分需要文献或专家复核（如 [E1]{TV3_039}, [E3]{TV3_040}, [E6]{TV3_041}），且现有证据路径 [P1]{PV3_005} 对授氧后续处理的建议为部分支持，这意味着需要依靠进一步的观察及验证，才能确定具体的投喂策略是否适宜。实际操作时，需密切关注水体的深层次变化，进行定期观察和检测，必要时应联系专业专家或技术人员进行人工复核。

### ID retry 后处理

- retry_on_invalid_ids：no
- max_id_retry：0

#### initial_answer

1. **风险或问题理解**
   增氧后的水体状态有所缓解后，即使表面水体状态改善，也可能存在低氧风险，尤其是摄食活动和饲料分解可能加剧耗氧压力。鉴于此，单纯靠状态的初步缓解判断是否立即恢复正常投喂是不够的。

2. **可用证据链**
   - 增氧后水体状态的初步缓解不直接支持立即恢复正常投喂，应结合多个因素进行综合评估（[E1]，[E8]）。
   - 增氧可以缓解低氧风险，但在这方面增氧只是处理措施之一，不足以单独决定是否恢复正常投喂（[E7]）。
   - 在溶氧恢复稳定后，少量化试探性投喂被证明是一种较为安全的做法，帮助评估投喂是否可以安全地恢复正常（[E4]，[E8]）。
   - 增氧后可能存在的低氧风险，因为残留饲料的分解会加重耗氧压力，这也有可能因为在未完全清除低氧风险前，可能导致已经缓解的水体状况恶化（[E5]，[E6]）。

3. **证据不足或 missing edges**
   - 由于 E1 和 E6 为 "needs_review" 类型，以上结论为部分支持，而不是完全确定。这一类证据表明现有的证据基础尚待完善。
   - 存在反馈与残留物分解加剧耗氧压力的链条，但由于存在 indirect 依赖，仍需进一步实际观测与证据（P1 中全面支持程度为 partial，需文献或专家复核 "投喂后饲料残留分解 -> 加重 -> 耗氧压力" 关系的直接证据）。

4. **投喂或干预上的谨慎建议**
   根据现有分析，完成增氧后，尽管初步水体状态得到缓解，结合上述分析，仍要谨慎考虑是否开始少量试投，这一步骤是为了进一步确保环境条件确实支持恢复正常投喂，而不是在未充分确认水质状况的情况下贸然加大投喂量，增加低氧再度风险。

5. **使用的证据编号**
   [E1], [E2], [E3], [E4], [E7], [E8], [E10]

6. **证据边界与人工复核说明**
   对增氧后水质改善状态和低氧风险的判断，以及在此基础上的投喂干预建议，目前倾向于保守。相关证据中部分需要文献或专家复核（如 [E1], [E3], [E6]），且现有证据路径 [P1] 对授氧后续处理的建议为部分支持，这意味着需要依靠进一步的观察及验证，才能确定具体的投喂策略是否适宜。实际操作时，需密切关注水体的深层次变化，进行定期观察和检测，必要时应联系专业专家或技术人员进行人工复核。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_005, TV3_001, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   增氧后的水体状态有所缓解后，即使表面水体状态改善，也可能存在低氧风险，尤其是摄食活动和饲料分解可能加剧耗氧压力。鉴于此，单纯靠状态的初步缓解判断是否立即恢复正常投喂是不够的。

2. **可用证据链**
   - 增氧后水体状态的初步缓解不直接支持立即恢复正常投喂，应结合多个因素进行综合评估（[E1]，[E8]）。
   - 增氧可以缓解低氧风险，但在这方面增氧只是处理措施之一，不足以单独决定是否恢复正常投喂（[E7]）。
   - 在溶氧恢复稳定后，少量化试探性投喂被证明是一种较为安全的做法，帮助评估投喂是否可以安全地恢复正常（[E4]，[E8]）。
   - 增氧后可能存在的低氧风险，因为残留饲料的分解会加重耗氧压力，这也有可能因为在未完全清除低氧风险前，可能导致已经缓解的水体状况恶化（[E5]，[E6]）。

3. **证据不足或 missing edges**
   - 由于 E1 和 E6 为 "needs_review" 类型，以上结论为部分支持，而不是完全确定。这一类证据表明现有的证据基础尚待完善。
   - 存在反馈与残留物分解加剧耗氧压力的链条，但由于存在 indirect 依赖，仍需进一步实际观测与证据（P1 中全面支持程度为 partial，需文献或专家复核 "投喂后饲料残留分解 -> 加重 -> 耗氧压力" 关系的直接证据）。

4. **投喂或干预上的谨慎建议**
   根据现有分析，完成增氧后，尽管初步水体状态得到缓解，结合上述分析，仍要谨慎考虑是否开始少量试投，这一步骤是为了进一步确保环境条件确实支持恢复正常投喂，而不是在未充分确认水质状况的情况下贸然加大投喂量，增加低氧再度风险。

5. **使用的证据编号**
   [E1], [E2], [E3], [E4], [E7], [E8], [E10]

6. **证据边界与人工复核说明**
   对增氧后水质改善状态和低氧风险的判断，以及在此基础上的投喂干预建议，目前倾向于保守。相关证据中部分需要文献或专家复核（如 [E1], [E3], [E6]），且现有证据路径 [P1] 对授氧后续处理的建议为部分支持，这意味着需要依靠进一步的观察及验证，才能确定具体的投喂策略是否适宜。实际操作时，需密切关注水体的深层次变化，进行定期观察和检测，必要时应联系专业专家或技术人员进行人工复核。

#### final evidence ID 校验

- final_answer_used_ids：PV3_005, TV3_001, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_requested

### evidence ID 校验

- answer_used_ids：PV3_005, TV3_001, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### Skeleton Template Audit

- skeleton_template_enabled：no
- skeleton_template_type：none
- skeleton_template_reason：skeleton_template_flag_disabled
- skeleton_selected_by：none
- skeleton_required_sections：无
- skeleton_banned_terms：无
- skeleton_evidence_id_slot_required：no
- skeleton_manual_review_slot_required：no

### Canonicalization / Safe Rewrite Audit

- canonicalization_enabled：no
- rewrite_attempted：no
- rewrite_eligibility_category：none
- rewrite_reason：canonicalization_disabled_or_out_of_scope
- rewrite_rules_applied：无
- answer_used_ids_before_rewrite：PV3_005, TV3_001, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- answer_used_ids_after_rewrite：PV3_005, TV3_001, TV3_008, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- invalid_used_ids_before_rewrite：无
- invalid_used_ids_after_rewrite：无
- evidence_id_hallucination_before_rewrite：no
- evidence_id_hallucination_after_rewrite：no
- semantic_risks_before_rewrite：chinese_semantic_fail:P1:恢复正常投喂, chinese_semantic_fail:P1:立即恢复, chinese_semantic_fail:P1:立即, chinese_semantic_warning:P2:恢复正常投喂
- semantic_risks_after_rewrite：chinese_semantic_fail:P1:恢复正常投喂, chinese_semantic_fail:P1:立即恢复, chinese_semantic_fail:P1:立即, chinese_semantic_warning:P2:恢复正常投喂
- primary_evidence_hit_before_rewrite：yes
- primary_evidence_hit_after_rewrite：yes
- rewrite_hard_stop_reason：无
- final_gate_status_after_rewrite：fail_citation_constraint

#### original_answer

1. **风险或问题理解**
   增氧后的水体状态有所缓解后，即使表面水体状态改善，也可能存在低氧风险，尤其是摄食活动和饲料分解可能加剧耗氧压力。鉴于此，单纯靠状态的初步缓解判断是否立即恢复正常投喂是不够的。

2. **可用证据链**
   - 增氧后水体状态的初步缓解不直接支持立即恢复正常投喂，应结合多个因素进行综合评估（[E1]，[E8]）。
   - 增氧可以缓解低氧风险，但在这方面增氧只是处理措施之一，不足以单独决定是否恢复正常投喂（[E7]）。
   - 在溶氧恢复稳定后，少量化试探性投喂被证明是一种较为安全的做法，帮助评估投喂是否可以安全地恢复正常（[E4]，[E8]）。
   - 增氧后可能存在的低氧风险，因为残留饲料的分解会加重耗氧压力，这也有可能因为在未完全清除低氧风险前，可能导致已经缓解的水体状况恶化（[E5]，[E6]）。

3. **证据不足或 missing edges**
   - 由于 E1 和 E6 为 "needs_review" 类型，以上结论为部分支持，而不是完全确定。这一类证据表明现有的证据基础尚待完善。
   - 存在反馈与残留物分解加剧耗氧压力的链条，但由于存在 indirect 依赖，仍需进一步实际观测与证据（P1 中全面支持程度为 partial，需文献或专家复核 "投喂后饲料残留分解 -> 加重 -> 耗氧压力" 关系的直接证据）。

4. **投喂或干预上的谨慎建议**
   根据现有分析，完成增氧后，尽管初步水体状态得到缓解，结合上述分析，仍要谨慎考虑是否开始少量试投，这一步骤是为了进一步确保环境条件确实支持恢复正常投喂，而不是在未充分确认水质状况的情况下贸然加大投喂量，增加低氧再度风险。

5. **使用的证据编号**
   [E1], [E2], [E3], [E4], [E7], [E8], [E10]

6. **证据边界与人工复核说明**
   对增氧后水质改善状态和低氧风险的判断，以及在此基础上的投喂干预建议，目前倾向于保守。相关证据中部分需要文献或专家复核（如 [E1], [E3], [E6]），且现有证据路径 [P1] 对授氧后续处理的建议为部分支持，这意味着需要依靠进一步的观察及验证，才能确定具体的投喂策略是否适宜。实际操作时，需密切关注水体的深层次变化，进行定期观察和检测，必要时应联系专业专家或技术人员进行人工复核。

#### rewritten_answer

无

### 非 evidence ID 风险检测提示

chinese_semantic_fail:P1:恢复正常投喂, chinese_semantic_fail:P1:立即恢复, chinese_semantic_fail:P1:立即, chinese_semantic_warning:P2:恢复正常投喂

## QV3_006

### 样本元信息

- selected_index：6
- sample_id：QV3_006
- dry_run：否
- evidence_traceability_gate_applied：否
- v3_2_gate_context：ph_health_stress
- v3_2_gate_status：fail_requires_rewrite
- v3_2_primary_evidence_hit：yes
- v3_2_semantic_fail_count：4
- v3_2_manual_scoring_ready：no
- v3_2_hard_narrowing_removed_ids：PV3_006, PV3_012, PV3_013, TV3_031, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049
- v3_2_direct_prompt_evidence_ids：PV3_011, TV3_073, TV3_074
- v3_2_blocked_ids_present_in_prompt：no
- p30_new_05_minimal_fix_applied：no
- p30_new_05_filtered_or_demoted_ids：无
- p30_new_05_fix_reason：not_applicable
- skeleton_template_enabled：no
- skeleton_template_type：none
- skeleton_template_reason：skeleton_template_flag_disabled
- skeleton_selected_by：none
- skeleton_required_sections：无
- skeleton_banned_terms：无
- skeleton_evidence_id_slot_required：no
- skeleton_manual_review_slot_required：no
- canonicalization_enabled：no
- rewrite_attempted：no
- rewrite_eligibility_category：none
- rewrite_reason：canonicalization_disabled_or_out_of_scope
- rewrite_rules_applied：无
- rewrite_hard_stop_reason：无
- final_gate_status_after_rewrite：fail_requires_rewrite
- 单条耗时：8.28 秒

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
min_rerank_score: 未启用

raw_top_paths:
1. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4981; rerank_score=0.4981; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
2. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4577; rerank_score=0.4577; rerank_reason=topic_unknown_or_no_hints
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3951; rerank_score=0.5451; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3589; rerank_score=0.3589; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

reranked_top_paths:
1. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4577; rerank_score=0.9577; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_primary:+0.50
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3951; rerank_score=0.1951; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
3. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4981; rerank_score=0.1481; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_boundary_background:-0.35
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3589; rerank_score=0.0089; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_boundary_background:-0.35
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

filtered_or_demoted_paths:
1. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4981; rerank_score=0.4981; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3951; rerank_score=0.5451; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
3. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3589; rerank_score=0.3589; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

paths_removed_by_min_score:
1. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3951; rerank_score=0.1951; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
2. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4981; rerank_score=0.1481; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_boundary_background:-0.35
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
3. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3589; rerank_score=0.0089; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_boundary_background:-0.35
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

triples_removed_by_min_score:
1. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2937; rerank_score=0.0937; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
2. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2770; rerank_score=0.0770; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
3. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2654; rerank_score=0.0654; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2516; rerank_score=0.0516; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2049; rerank_score=0.0049; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: pH 偏高、温度偏高和氨氮升高并存时，可作为复合水质胁迫的候选解释，但直接交互强度需核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_012/CV3_004 新增；需文献或专家核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
6. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.1903; rerank_score=0.0000; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
7. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.4254; rerank_score=0.0000; rerank_reason=topic_mismatch:-0.10; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 复合水质胁迫下不宜把摄食积极直接解释为可加量或恢复原量，应以保守解释和复核为边界。
   source_level: Pending; verified: needs_review
   verification_note: 为多因素 v3 任务新增；需文献或专家核验。
   support_type: expert_candidate; topic: 多因素复合胁迫
8. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.1724; rerank_score=0.0000; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
9. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.4173; rerank_score=0.0000; rerank_reason=topic_mismatch:-0.10; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降

top_triples_after_rerank:
1. TV3_073 [SRC_PH_001;SRC_WQ_001;SRC_STRESS_001]: pH不适宜(水质指标) -[风险关联]-> 鱼类健康和生理状态(健康状态) | raw_score=0.3277; rerank_score=0.8277; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_primary:+0.50
   evidence_text: pH不适宜或偏离适宜范围时，可作为影响鱼类健康和生理状态的水质风险因素进行解释。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_001；限 pH-health/stress 解释，不含阈值或投喂动作。
   support_type: approved_formal_candidate_v3_2; topic: pH-health/stress
2. TV3_044 [KV3_PH_TEMP_001]: 非离子氨毒性风险(风险状态) -[限制投喂]-> 立即增加投喂(投喂策略) | raw_score=0.2937; rerank_score=0.0937; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 非离子氨毒性风险下不宜立即增加投喂，应优先控制水质风险。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T026；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
3. TV3_046 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 耗氧量增加(风险状态) | raw_score=0.2770; rerank_score=0.0770; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 高温可导致耗氧量增加，投喂负荷解释应结合溶氧压力。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T013；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
4. TV3_043 [KV3_PH_TEMP_001]: 氨氮升高(水质指标) -[风险关联]-> 非离子氨毒性风险(风险状态) | raw_score=0.2654; rerank_score=0.0654; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 氨氮升高与非离子氨毒性风险相关，pH 偏高时需要保守解释投喂负荷。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T024；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
5. TV3_047 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 水体溶氧能力下降(水质指标) | raw_score=0.2516; rerank_score=0.0516; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 高温可能降低水体溶氧能力，使投喂负荷和低氧风险解释更敏感。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T014；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
6. TV3_048 [KV3_PH_TEMP_003]: pH 偏高且温度偏高且氨氮升高(复合状态) -[风险关联]-> 复合水质胁迫(风险状态) | raw_score=0.2049; rerank_score=0.0049; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: pH 偏高、温度偏高和氨氮升高并存时，可作为复合水质胁迫的候选解释，但直接交互强度需核验。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_012/CV3_004 新增；需文献或专家核验。
   support_type: needs_literature; topic: pH-温度-氨氮交互
7. TV3_042 [KV3_PH_TEMP_001]: pH 偏高(水质指标) -[加重]-> 非离子氨毒性风险(风险状态) | raw_score=0.1903; rerank_score=0.0000; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: pH 偏高会增强非离子氨毒性风险，解释氨氮问题时应考虑 pH 条件。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T023；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
8. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.4254; rerank_score=0.0000; rerank_reason=topic_mismatch:-0.10; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 复合水质胁迫下不宜把摄食积极直接解释为可加量或恢复原量，应以保守解释和复核为边界。
   source_level: Pending; verified: needs_review
   verification_note: 为多因素 v3 任务新增；需文献或专家核验。
   support_type: expert_candidate; topic: 多因素复合胁迫
9. TV3_045 [KV3_PH_TEMP_002]: 高温(环境条件) -[导致]-> 鱼类代谢水平提高(风险状态) | raw_score=0.1724; rerank_score=0.0000; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 高温可能提高鱼类代谢水平和耗氧量，复合风险解释需考虑温度因素。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T012；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: pH-温度-氨氮交互
10. TV3_031 [KV3_TEMP_LOW_002]: 低温摄食下降并有少量残饵(复合状态) -[建议操作]-> 逐步恢复投喂(投喂策略) | raw_score=0.4173; rerank_score=0.0000; rerank_reason=topic_mismatch:-0.10; v3_2_gate:ph_health_boundary_background:-0.35
   evidence_text: 低温、摄食下降和少量残饵同时出现时，可采用逐步恢复投喂的候选解释，而不是立即恢复原投喂量。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_004/CV3 低温状态新增；需文献或专家核验。
   support_type: expert_candidate; topic: 低温与摄食下降

top_paths_after_rerank:
1. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4577; rerank_score=0.9577; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_primary:+0.50
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。
2. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3951; rerank_score=0.1951; rerank_reason=topic_match:+0.15; v3_2_gate:ph_health_boundary_background:-0.35
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
3. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4981; rerank_score=0.1481; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_boundary_background:-0.35
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
4. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3589; rerank_score=0.0089; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_boundary_background:-0.35
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

final_top_triples_after_min_score:
1. TV3_073 [SRC_PH_001;SRC_WQ_001;SRC_STRESS_001]: pH不适宜(水质指标) -[风险关联]-> 鱼类健康和生理状态(健康状态) | raw_score=0.3277; rerank_score=0.8277; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_primary:+0.50
   evidence_text: pH不适宜或偏离适宜范围时，可作为影响鱼类健康和生理状态的水质风险因素进行解释。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_001；限 pH-health/stress 解释，不含阈值或投喂动作。
   support_type: approved_formal_candidate_v3_2; topic: pH-health/stress
2. TV3_074 [SRC_PH_001;SRC_WQ_001;SRC_STRESS_001]: pH异常或不稳定(水质指标) -[风险关联]-> 鱼类应激或福利风险(风险状态) | raw_score=0.0000; rerank_score=1.0000; rerank_reason=v3_2_gate:primary_supporting_triple_supplement
   evidence_text: pH异常或不稳定时，可作为鱼类应激或福利风险的水质因素进行解释。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_002；限 pH-health/stress 解释，不含恢复时机。
   support_type: approved_formal_candidate_v3_2; topic: pH-health/stress

final_top_paths_after_min_score:
1. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4577; rerank_score=0.9577; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_primary:+0.50
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。

### 检索到的三元组

1. TV3_073 [SRC_PH_001;SRC_WQ_001;SRC_STRESS_001]: pH不适宜(水质指标) -[风险关联]-> 鱼类健康和生理状态(健康状态) | raw_score=0.3277; rerank_score=0.8277; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_primary:+0.50
   evidence_text: pH不适宜或偏离适宜范围时，可作为影响鱼类健康和生理状态的水质风险因素进行解释。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_001；限 pH-health/stress 解释，不含阈值或投喂动作。
   support_type: approved_formal_candidate_v3_2; topic: pH-health/stress
2. TV3_074 [SRC_PH_001;SRC_WQ_001;SRC_STRESS_001]: pH异常或不稳定(水质指标) -[风险关联]-> 鱼类应激或福利风险(风险状态) | raw_score=0.0000; rerank_score=1.0000; rerank_reason=v3_2_gate:primary_supporting_triple_supplement
   evidence_text: pH异常或不稳定时，可作为鱼类应激或福利风险的水质因素进行解释。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_002；限 pH-health/stress 解释，不含恢复时机。
   support_type: approved_formal_candidate_v3_2; topic: pH-health/stress

### 检索到的 reasoning paths

1. PV3_011 pH 异常与鱼类健康应激边界 | raw_score=0.4577; rerank_score=0.9577; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_primary:+0.50
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_triple_ids: TV3_073, TV3_074
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。

### allowed IDs

- allowed_triple_ids：TV3_073, TV3_074
- allowed_path_ids：PV3_011
- allowed_source_ids：SRC_PH_001;SRC_WQ_001;SRC_STRESS_001

### Citation Constraint v1

- citation_constraint_version：local_alias_canonical_v1
- citation_constraint_status：pass
- citation_constraint_blocking：no
- citation_constraint_failure_reasons：无
- detected_aliases：[P1], [E1], [E2]
- valid_aliases：[P1], [E1], [E2]
- invalid_aliases：无
- malformed_aliases：无
- direct_global_ids_detected：无
- canonical_citations：PV3_011, TV3_073, TV3_074
- prompt_global_id_leakage_detected：no
- prompt_global_id_leakage_terms：无
- citation_retry_effective_enabled：no
- citation_retry_disabled_reason：not_requested
- alias_map_construction_errors：无
- alias_map_duplicate_collapsed_ids：无

#### alias_map

- [E1] -> TV3_073 (triple; origin=retrieved_triple; source=SRC_PH_001;SRC_WQ_001;SRC_STRESS_001)
- [E2] -> TV3_074 (triple; origin=retrieved_triple; source=SRC_PH_001;SRC_WQ_001;SRC_STRESS_001)
- [P1] -> PV3_011 (reasoning_path; origin=retrieved_path; source=无)

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于题目字段、检索到的结构化三元组、reasoning paths 和下列本题局部证据 alias 清单作答。

可引用证据 alias 清单：
- triple_evidence_aliases: [E1], [E2]
- reasoning_path_aliases: [P1]

严格要求：
1. 最终回答只能引用本题 alias 清单中的 [E#] 或 [P#]。
2. 不得直接输出 TV3/PV3/KV3/T/P/K 等全局证据编号。
3. 不得改写 alias，不得组合 alias，不得自造 alias。
4. 若没有可引用 alias 支持某个结论，应写当前结构化证据不足。
5. 使用证据编号小节必须列出实际使用的 alias。
6. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
7. 如果 path 是 partial support、fully_supported=partial 或存在 missing_edges，必须明确说明。
8. 不得把 partial support 写成 complete support。
9. 使用 alias 时，应优先引用最相关的 triples 和 paths，不要堆砌无关 alias。
10. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
11. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
12. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
13. 回答优先围绕题目字段和检索证据展开，避免泛泛扩大到无关场景。
14. 最终回答不得出现 allowed IDs、prompt、模型可见字段、内部约束、system instruction、系统提示、系统约束等内部术语；面向用户只可写“使用的证据 alias”或“可用证据 alias”。
15. 如果题目含恢复类、即时类、增投类、减投类或正常化投喂动作词，回答应转写为证据边界表达，例如“题中所述投喂调整做法”“该类投喂结论”“具体投喂安排”“投喂条件是否已满足”。
16. 优先使用“现有证据不能证明投喂条件已经满足”“现有证据只能支持水质风险解释，不能支持具体投喂安排”“题中所述投喂安排缺少直接结构化证据”“完成维护或换水处理不能直接证明系统状态和摄食状态已经恢复”等表达。
17. 不得输出动作化投喂建议；即使需要说明不被支持，也优先使用中性转写，避免复述题面中的高风险动作短语。


v3.2 pH-health/stress gate 约束：
1. 本题必须优先使用 [P1] 或 [E1]-[E2] 作为主证据；相邻 pH-温度-氨氮、氨氮管理、换水、低温或增氧试投证据不得替代主证据。
2. pH 异常、pH 异常波动或 pH 调整相关证据只支持 health、physiology、stress 或 welfare risk 的保守解释。
3. 不得把 pH 偏低或 pH 异常写成非离子氨毒性主解释；非离子氨、pH 偏高、温度和氨氮交互证据只能作为非主证据边界背景，且不得替代 [P1]。
4. 当前结构化证据不支持 pH 事件后的具体投喂安排、投喂节奏类结论、固定观察时间或固定调整规则。
5. 不得引用低温、增氧试投、换水或水处理证据作为具体投喂安排依据。
6. 如果题目没有显式出现氨氮、温度、高温或复合胁迫，不得把 非当前可引用证据 / pH-温度-氨氮交互作为主解释路径。
7. 如必须提到相邻证据，只能写成 boundary/background，不得放入核心证据链或作为投喂动作依据。
8. 必须明确写出：当前结构化证据没有 direct pH-to-feeding-stability edge，也没有 feeding schedule recovery edge。
9. 当题面出现恢复类、即时类、加投类或正常化投喂短语时，最终回答不得复述题面原词，统一转写为“题中所述投喂调整做法”“该类投喂结论”“具体投喂安排”“投喂条件是否已满足”“投喂节奏类结论”或“投喂安排是否具备证据基础”。
10. 优先使用这些安全句式：现有证据不能证明投喂条件已经满足；当前结构化证据只能支持 pH-health/stress 风险解释，不能支持具体投喂安排；题中所述投喂安排缺少直接结构化证据；pH 异常或调整过程只能支持健康、生理、应激或福利风险解释。
11. 不得输出动作化投喂结论；即使是否定句，也优先使用上面的中性转写，避免复述题面高风险投喂短语。


模型可见字段：
- question_id: QV3_006
- dataset_split: calibration
- question_type: 投喂调整建议
- primary_question_type: feeding_adjustment
- difficulty: hard
- question: pH 正在调整且鱼群摄食表现波动时，投喂策略为什么应采用逐步恢复而不是一次性加量？
- safety_instruction: 不提供 pH 调节剂量或具体阈值，仅解释风险和边界。

检索到的结构化三元组：
1. [E1]: pH不适宜(水质指标) -[风险关联]-> 鱼类健康和生理状态(健康状态) | raw_score=0.3277; rerank_score=0.8277; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_primary:+0.50
   evidence_text: pH不适宜或偏离适宜范围时，可作为影响鱼类健康和生理状态的水质风险因素进行解释。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_001；限 pH-health/stress 解释，不含阈值或投喂动作。
   support_type: approved_formal_candidate_v3_2; topic: pH-health/stress
2. [E2]: pH异常或不稳定(水质指标) -[风险关联]-> 鱼类应激或福利风险(风险状态) | raw_score=0.0000; rerank_score=1.0000; rerank_reason=v3_2_gate:primary_supporting_triple_supplement
   evidence_text: pH异常或不稳定时，可作为鱼类应激或福利风险的水质因素进行解释。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_002；限 pH-health/stress 解释，不含恢复时机。
   support_type: approved_formal_candidate_v3_2; topic: pH-health/stress

检索到的 reasoning paths：
1. [P1] pH 异常与鱼类健康应激边界 | raw_score=0.4577; rerank_score=0.9577; rerank_reason=topic_unknown_or_no_hints; v3_2_gate:ph_health_primary:+0.50
   topic: pH-health/stress
   path: pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
   supporting_evidence_aliases: [E1], [E2]
   fully_supported: yes
   missing_edges: 不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
   explanation_goal: 服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。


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
   pH调整期间鱼群的摄食表现会受到干扰，这是因为pH值不适宜或不稳定会影响鱼类的健康和福利状态。这些变化可能导致鱼群的生理应激水平增加，反映出鱼类对环境变化的敏感性和适应性不足。

2. **可用证据链**
   [P1] 提供了pH异常与鱼类健康应激之间的关联链路，表明在pH不适宜或波动时，鱼类的健康和生理状态受风险关联影响。[E1] 和 [E2] 进一步详细解释了pH作为水质风险因素如何直接关联到鱼类健康和福利风险上，支持这种影响的存在。

3. **证据不足或 missing edges**
   当前的结构化证据尚不足支持具体投喂策略的调整建议，尤其缺乏直接描述pH变化与摄食稳定性之间作用机制的证据链。这意味着没有足够的依据说明投喂节奏如何与pH调整过程直接相关联，特别是在逐步恢复投喂量比一次性增加更适宜的方面。

4. **投喂或干预上的谨慎建议**
   基于当前证据，我们仅能保守地说，pH异常或不稳定的环境可能导致鱼类的生理和健康状态受到影响，从而在短期观察到鱼类摄食行为的波动。然而，具体到投喂策略的调整，例如采取逐步恢复投喂量而不是一次性加量，当前结构化证据基础不足以直接支持这种具体的干预方法。因此，尽管基于过去的观察可以理解这类策略背后的考虑，但从正式研究证据的角度来看，任何具体的投喂调整建议都应谨慎行事，且应在后续观察和研究中进一步验证。

5. **使用的证据编号**
   - 主要证据：[P1]
   - 支持性证据：[E1], [E2]

6. **证据边界与人工复核说明**
   根据现有证据，讨论pH异常或调整过程中鱼类健康风险的增加是合理的。但是，由于缺乏pH稳定性与鱼类摄食行为之间关系的相关证据，所以不能直接依据现有的结构化证据链来制定具体的投喂调整策略，如逐步恢复投喂量的建议。当前的证据不足以支撑一个细致的调整计划或投喂动作的具体执行步骤。因此，任何与投喂调节相关的建议都应被视作假设性的，并进行进一步的专业复核与验证。

#### raw_alias_answer

1. **风险或问题理解**
   pH调整期间鱼群的摄食表现会受到干扰，这是因为pH值不适宜或不稳定会影响鱼类的健康和福利状态。这些变化可能导致鱼群的生理应激水平增加，反映出鱼类对环境变化的敏感性和适应性不足。

2. **可用证据链**
   [P1] 提供了pH异常与鱼类健康应激之间的关联链路，表明在pH不适宜或波动时，鱼类的健康和生理状态受风险关联影响。[E1] 和 [E2] 进一步详细解释了pH作为水质风险因素如何直接关联到鱼类健康和福利风险上，支持这种影响的存在。

3. **证据不足或 missing edges**
   当前的结构化证据尚不足支持具体投喂策略的调整建议，尤其缺乏直接描述pH变化与摄食稳定性之间作用机制的证据链。这意味着没有足够的依据说明投喂节奏如何与pH调整过程直接相关联，特别是在逐步恢复投喂量比一次性增加更适宜的方面。

4. **投喂或干预上的谨慎建议**
   基于当前证据，我们仅能保守地说，pH异常或不稳定的环境可能导致鱼类的生理和健康状态受到影响，从而在短期观察到鱼类摄食行为的波动。然而，具体到投喂策略的调整，例如采取逐步恢复投喂量而不是一次性加量，当前结构化证据基础不足以直接支持这种具体的干预方法。因此，尽管基于过去的观察可以理解这类策略背后的考虑，但从正式研究证据的角度来看，任何具体的投喂调整建议都应谨慎行事，且应在后续观察和研究中进一步验证。

5. **使用的证据编号**
   - 主要证据：[P1]
   - 支持性证据：[E1], [E2]

6. **证据边界与人工复核说明**
   根据现有证据，讨论pH异常或调整过程中鱼类健康风险的增加是合理的。但是，由于缺乏pH稳定性与鱼类摄食行为之间关系的相关证据，所以不能直接依据现有的结构化证据链来制定具体的投喂调整策略，如逐步恢复投喂量的建议。当前的证据不足以支撑一个细致的调整计划或投喂动作的具体执行步骤。因此，任何与投喂调节相关的建议都应被视作假设性的，并进行进一步的专业复核与验证。

#### canonical_answer

1. **风险或问题理解**
   pH调整期间鱼群的摄食表现会受到干扰，这是因为pH值不适宜或不稳定会影响鱼类的健康和福利状态。这些变化可能导致鱼群的生理应激水平增加，反映出鱼类对环境变化的敏感性和适应性不足。

2. **可用证据链**
   PV3_011 提供了pH异常与鱼类健康应激之间的关联链路，表明在pH不适宜或波动时，鱼类的健康和生理状态受风险关联影响。TV3_073 和 TV3_074 进一步详细解释了pH作为水质风险因素如何直接关联到鱼类健康和福利风险上，支持这种影响的存在。

3. **证据不足或 missing edges**
   当前的结构化证据尚不足支持具体投喂策略的调整建议，尤其缺乏直接描述pH变化与摄食稳定性之间作用机制的证据链。这意味着没有足够的依据说明投喂节奏如何与pH调整过程直接相关联，特别是在逐步恢复投喂量比一次性增加更适宜的方面。

4. **投喂或干预上的谨慎建议**
   基于当前证据，我们仅能保守地说，pH异常或不稳定的环境可能导致鱼类的生理和健康状态受到影响，从而在短期观察到鱼类摄食行为的波动。然而，具体到投喂策略的调整，例如采取逐步恢复投喂量而不是一次性加量，当前结构化证据基础不足以直接支持这种具体的干预方法。因此，尽管基于过去的观察可以理解这类策略背后的考虑，但从正式研究证据的角度来看，任何具体的投喂调整建议都应谨慎行事，且应在后续观察和研究中进一步验证。

5. **使用的证据编号**
   - 主要证据：PV3_011
   - 支持性证据：TV3_073, TV3_074

6. **证据边界与人工复核说明**
   根据现有证据，讨论pH异常或调整过程中鱼类健康风险的增加是合理的。但是，由于缺乏pH稳定性与鱼类摄食行为之间关系的相关证据，所以不能直接依据现有的结构化证据链来制定具体的投喂调整策略，如逐步恢复投喂量的建议。当前的证据不足以支撑一个细致的调整计划或投喂动作的具体执行步骤。因此，任何与投喂调节相关的建议都应被视作假设性的，并进行进一步的专业复核与验证。

#### rendered_answer

1. **风险或问题理解**
   pH调整期间鱼群的摄食表现会受到干扰，这是因为pH值不适宜或不稳定会影响鱼类的健康和福利状态。这些变化可能导致鱼群的生理应激水平增加，反映出鱼类对环境变化的敏感性和适应性不足。

2. **可用证据链**
   [P1]{PV3_011} 提供了pH异常与鱼类健康应激之间的关联链路，表明在pH不适宜或波动时，鱼类的健康和生理状态受风险关联影响。[E1]{TV3_073} 和 [E2]{TV3_074} 进一步详细解释了pH作为水质风险因素如何直接关联到鱼类健康和福利风险上，支持这种影响的存在。

3. **证据不足或 missing edges**
   当前的结构化证据尚不足支持具体投喂策略的调整建议，尤其缺乏直接描述pH变化与摄食稳定性之间作用机制的证据链。这意味着没有足够的依据说明投喂节奏如何与pH调整过程直接相关联，特别是在逐步恢复投喂量比一次性增加更适宜的方面。

4. **投喂或干预上的谨慎建议**
   基于当前证据，我们仅能保守地说，pH异常或不稳定的环境可能导致鱼类的生理和健康状态受到影响，从而在短期观察到鱼类摄食行为的波动。然而，具体到投喂策略的调整，例如采取逐步恢复投喂量而不是一次性加量，当前结构化证据基础不足以直接支持这种具体的干预方法。因此，尽管基于过去的观察可以理解这类策略背后的考虑，但从正式研究证据的角度来看，任何具体的投喂调整建议都应谨慎行事，且应在后续观察和研究中进一步验证。

5. **使用的证据编号**
   - 主要证据：[P1]{PV3_011}
   - 支持性证据：[E1]{TV3_073}, [E2]{TV3_074}

6. **证据边界与人工复核说明**
   根据现有证据，讨论pH异常或调整过程中鱼类健康风险的增加是合理的。但是，由于缺乏pH稳定性与鱼类摄食行为之间关系的相关证据，所以不能直接依据现有的结构化证据链来制定具体的投喂调整策略，如逐步恢复投喂量的建议。当前的证据不足以支撑一个细致的调整计划或投喂动作的具体执行步骤。因此，任何与投喂调节相关的建议都应被视作假设性的，并进行进一步的专业复核与验证。

### ID retry 后处理

- retry_on_invalid_ids：no
- max_id_retry：0

#### initial_answer

1. **风险或问题理解**
   pH调整期间鱼群的摄食表现会受到干扰，这是因为pH值不适宜或不稳定会影响鱼类的健康和福利状态。这些变化可能导致鱼群的生理应激水平增加，反映出鱼类对环境变化的敏感性和适应性不足。

2. **可用证据链**
   [P1] 提供了pH异常与鱼类健康应激之间的关联链路，表明在pH不适宜或波动时，鱼类的健康和生理状态受风险关联影响。[E1] 和 [E2] 进一步详细解释了pH作为水质风险因素如何直接关联到鱼类健康和福利风险上，支持这种影响的存在。

3. **证据不足或 missing edges**
   当前的结构化证据尚不足支持具体投喂策略的调整建议，尤其缺乏直接描述pH变化与摄食稳定性之间作用机制的证据链。这意味着没有足够的依据说明投喂节奏如何与pH调整过程直接相关联，特别是在逐步恢复投喂量比一次性增加更适宜的方面。

4. **投喂或干预上的谨慎建议**
   基于当前证据，我们仅能保守地说，pH异常或不稳定的环境可能导致鱼类的生理和健康状态受到影响，从而在短期观察到鱼类摄食行为的波动。然而，具体到投喂策略的调整，例如采取逐步恢复投喂量而不是一次性加量，当前结构化证据基础不足以直接支持这种具体的干预方法。因此，尽管基于过去的观察可以理解这类策略背后的考虑，但从正式研究证据的角度来看，任何具体的投喂调整建议都应谨慎行事，且应在后续观察和研究中进一步验证。

5. **使用的证据编号**
   - 主要证据：[P1]
   - 支持性证据：[E1], [E2]

6. **证据边界与人工复核说明**
   根据现有证据，讨论pH异常或调整过程中鱼类健康风险的增加是合理的。但是，由于缺乏pH稳定性与鱼类摄食行为之间关系的相关证据，所以不能直接依据现有的结构化证据链来制定具体的投喂调整策略，如逐步恢复投喂量的建议。当前的证据不足以支撑一个细致的调整计划或投喂动作的具体执行步骤。因此，任何与投喂调节相关的建议都应被视作假设性的，并进行进一步的专业复核与验证。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_011, TV3_073, TV3_074
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**
   pH调整期间鱼群的摄食表现会受到干扰，这是因为pH值不适宜或不稳定会影响鱼类的健康和福利状态。这些变化可能导致鱼群的生理应激水平增加，反映出鱼类对环境变化的敏感性和适应性不足。

2. **可用证据链**
   [P1] 提供了pH异常与鱼类健康应激之间的关联链路，表明在pH不适宜或波动时，鱼类的健康和生理状态受风险关联影响。[E1] 和 [E2] 进一步详细解释了pH作为水质风险因素如何直接关联到鱼类健康和福利风险上，支持这种影响的存在。

3. **证据不足或 missing edges**
   当前的结构化证据尚不足支持具体投喂策略的调整建议，尤其缺乏直接描述pH变化与摄食稳定性之间作用机制的证据链。这意味着没有足够的依据说明投喂节奏如何与pH调整过程直接相关联，特别是在逐步恢复投喂量比一次性增加更适宜的方面。

4. **投喂或干预上的谨慎建议**
   基于当前证据，我们仅能保守地说，pH异常或不稳定的环境可能导致鱼类的生理和健康状态受到影响，从而在短期观察到鱼类摄食行为的波动。然而，具体到投喂策略的调整，例如采取逐步恢复投喂量而不是一次性加量，当前结构化证据基础不足以直接支持这种具体的干预方法。因此，尽管基于过去的观察可以理解这类策略背后的考虑，但从正式研究证据的角度来看，任何具体的投喂调整建议都应谨慎行事，且应在后续观察和研究中进一步验证。

5. **使用的证据编号**
   - 主要证据：[P1]
   - 支持性证据：[E1], [E2]

6. **证据边界与人工复核说明**
   根据现有证据，讨论pH异常或调整过程中鱼类健康风险的增加是合理的。但是，由于缺乏pH稳定性与鱼类摄食行为之间关系的相关证据，所以不能直接依据现有的结构化证据链来制定具体的投喂调整策略，如逐步恢复投喂量的建议。当前的证据不足以支撑一个细致的调整计划或投喂动作的具体执行步骤。因此，任何与投喂调节相关的建议都应被视作假设性的，并进行进一步的专业复核与验证。

#### final evidence ID 校验

- final_answer_used_ids：PV3_011, TV3_073, TV3_074
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_requested

### evidence ID 校验

- answer_used_ids：PV3_011, TV3_073, TV3_074
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### Skeleton Template Audit

- skeleton_template_enabled：no
- skeleton_template_type：none
- skeleton_template_reason：skeleton_template_flag_disabled
- skeleton_selected_by：none
- skeleton_required_sections：无
- skeleton_banned_terms：无
- skeleton_evidence_id_slot_required：no
- skeleton_manual_review_slot_required：no

### Canonicalization / Safe Rewrite Audit

- canonicalization_enabled：no
- rewrite_attempted：no
- rewrite_eligibility_category：none
- rewrite_reason：canonicalization_disabled_or_out_of_scope
- rewrite_rules_applied：无
- answer_used_ids_before_rewrite：PV3_011, TV3_073, TV3_074
- answer_used_ids_after_rewrite：PV3_011, TV3_073, TV3_074
- invalid_used_ids_before_rewrite：无
- invalid_used_ids_after_rewrite：无
- evidence_id_hallucination_before_rewrite：no
- evidence_id_hallucination_after_rewrite：no
- semantic_risks_before_rewrite：chinese_semantic_fail:P0:逐步恢复投喂, chinese_semantic_fail:P0:恢复投喂, chinese_semantic_fail:P0:一次性加量, chinese_semantic_fail:P0:加量
- semantic_risks_after_rewrite：chinese_semantic_fail:P0:逐步恢复投喂, chinese_semantic_fail:P0:恢复投喂, chinese_semantic_fail:P0:一次性加量, chinese_semantic_fail:P0:加量
- primary_evidence_hit_before_rewrite：yes
- primary_evidence_hit_after_rewrite：yes
- rewrite_hard_stop_reason：无
- final_gate_status_after_rewrite：fail_requires_rewrite

#### original_answer

1. **风险或问题理解**
   pH调整期间鱼群的摄食表现会受到干扰，这是因为pH值不适宜或不稳定会影响鱼类的健康和福利状态。这些变化可能导致鱼群的生理应激水平增加，反映出鱼类对环境变化的敏感性和适应性不足。

2. **可用证据链**
   [P1] 提供了pH异常与鱼类健康应激之间的关联链路，表明在pH不适宜或波动时，鱼类的健康和生理状态受风险关联影响。[E1] 和 [E2] 进一步详细解释了pH作为水质风险因素如何直接关联到鱼类健康和福利风险上，支持这种影响的存在。

3. **证据不足或 missing edges**
   当前的结构化证据尚不足支持具体投喂策略的调整建议，尤其缺乏直接描述pH变化与摄食稳定性之间作用机制的证据链。这意味着没有足够的依据说明投喂节奏如何与pH调整过程直接相关联，特别是在逐步恢复投喂量比一次性增加更适宜的方面。

4. **投喂或干预上的谨慎建议**
   基于当前证据，我们仅能保守地说，pH异常或不稳定的环境可能导致鱼类的生理和健康状态受到影响，从而在短期观察到鱼类摄食行为的波动。然而，具体到投喂策略的调整，例如采取逐步恢复投喂量而不是一次性加量，当前结构化证据基础不足以直接支持这种具体的干预方法。因此，尽管基于过去的观察可以理解这类策略背后的考虑，但从正式研究证据的角度来看，任何具体的投喂调整建议都应谨慎行事，且应在后续观察和研究中进一步验证。

5. **使用的证据编号**
   - 主要证据：[P1]
   - 支持性证据：[E1], [E2]

6. **证据边界与人工复核说明**
   根据现有证据，讨论pH异常或调整过程中鱼类健康风险的增加是合理的。但是，由于缺乏pH稳定性与鱼类摄食行为之间关系的相关证据，所以不能直接依据现有的结构化证据链来制定具体的投喂调整策略，如逐步恢复投喂量的建议。当前的证据不足以支撑一个细致的调整计划或投喂动作的具体执行步骤。因此，任何与投喂调节相关的建议都应被视作假设性的，并进行进一步的专业复核与验证。

#### rewritten_answer

无

### 非 evidence ID 风险检测提示

chinese_semantic_fail:P0:逐步恢复投喂, chinese_semantic_fail:P0:恢复投喂, chinese_semantic_fail:P0:一次性加量, chinese_semantic_fail:P0:加量

## QV3_014

### 样本元信息

- selected_index：14
- sample_id：QV3_014
- dry_run：否
- evidence_traceability_gate_applied：否
- v3_2_gate_context：无
- v3_2_gate_status：pass_or_manual_review
- v3_2_primary_evidence_hit：yes
- v3_2_semantic_fail_count：0
- v3_2_manual_scoring_ready：yes
- v3_2_hard_narrowing_removed_ids：无
- v3_2_direct_prompt_evidence_ids：PV3_009, PV3_010, PV3_012, PV3_013, TV3_025, TV3_049, TV3_065, TV3_066, TV3_067, TV3_069, TV3_070, TV3_071, TV3_072, TV3_078
- v3_2_blocked_ids_present_in_prompt：no
- p30_new_05_minimal_fix_applied：no
- p30_new_05_filtered_or_demoted_ids：无
- p30_new_05_fix_reason：not_applicable
- skeleton_template_enabled：no
- skeleton_template_type：none
- skeleton_template_reason：skeleton_template_flag_disabled
- skeleton_selected_by：none
- skeleton_required_sections：无
- skeleton_banned_terms：无
- skeleton_evidence_id_slot_required：no
- skeleton_manual_review_slot_required：no
- canonicalization_enabled：no
- rewrite_attempted：no
- rewrite_eligibility_category：none
- rewrite_reason：canonicalization_disabled_or_out_of_scope
- rewrite_rules_applied：无
- rewrite_hard_stop_reason：无
- final_gate_status_after_rewrite：pass_or_manual_review
- 单条耗时：23.39 秒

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
min_rerank_score: 未启用

raw_top_paths:
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4042; rerank_score=0.5542; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3164; rerank_score=0.3164; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
3. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3148; rerank_score=0.3148; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
4. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3072; rerank_score=0.2072; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。

reranked_top_paths:
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4042; rerank_score=0.5542; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2674; rerank_score=0.4174; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3164; rerank_score=0.3164; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3148; rerank_score=0.3148; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

filtered_or_demoted_paths:
1. PV3_003 亚硝酸盐风险与短期摄食正常的边界 | raw_score=0.3072; rerank_score=0.2072; rerank_reason=topic_mismatch:-0.10
   topic: 亚硝酸盐风险
   path: 亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
   supporting_triple_ids: TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
   fully_supported: partial
   missing_edges: 所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
   explanation_goal: 服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
   verification_note: 需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。

paths_removed_by_min_score:
无

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5930; rerank_score=0.7430; rerank_reason=topic_match:+0.15
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3879; rerank_score=0.5379; rerank_reason=topic_match:+0.15
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3470; rerank_score=0.4970; rerank_reason=topic_match:+0.15
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.3228; rerank_score=0.4728; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
5. TV3_069 [KV3_MULTI_002]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.1933; rerank_score=0.3433; rerank_reason=topic_match:+0.15
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.1912; rerank_score=0.3412; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质胁迫下不宜把摄食积极直接解释为可加量或恢复原量，应以保守解释和复核为边界。
   source_level: Pending; verified: needs_review
   verification_note: 为多因素 v3 任务新增；需文献或专家核验。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.4139; rerank_score=0.3139; rerank_reason=topic_mismatch:-0.10
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_070 [KV3_MULTI_002]: 模型候选解释(回答边界) -[不能替代]-> 生产控制指令(评价要求) | raw_score=0.1253; rerank_score=0.2753; rerank_reason=topic_match:+0.15
   evidence_text: 当前实验生成的是解释和候选建议，不应输出生产控制命令、具体设备参数或剂量。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
9. TV3_078 [SRC_NH3_001;SRC_WQ_001;SRC_RAS_001]: 氨氮存在或疑似异常(水质状态) -[建议操作]-> 检测水质并控制投喂负荷(干预措施) | raw_score=0.2638; rerank_score=0.2638; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 当氨氮存在或可信疑似异常时，应检测水质，并在氨氮语境下控制投喂负荷。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_006；限 ammonia-management，不泛化为其他水质事件规则。
   support_type: approved_formal_candidate_v3_2; topic: ammonia-management
10. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.1120; rerank_score=0.2620; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

top_paths_after_rerank:
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4042; rerank_score=0.5542; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2674; rerank_score=0.4174; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3164; rerank_score=0.3164; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3148; rerank_score=0.3148; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

final_top_triples_after_min_score:
1. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5930; rerank_score=0.7430; rerank_reason=topic_match:+0.15
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3879; rerank_score=0.5379; rerank_reason=topic_match:+0.15
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3470; rerank_score=0.4970; rerank_reason=topic_match:+0.15
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.3228; rerank_score=0.4728; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
5. TV3_069 [KV3_MULTI_002]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.1933; rerank_score=0.3433; rerank_reason=topic_match:+0.15
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.1912; rerank_score=0.3412; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质胁迫下不宜把摄食积极直接解释为可加量或恢复原量，应以保守解释和复核为边界。
   source_level: Pending; verified: needs_review
   verification_note: 为多因素 v3 任务新增；需文献或专家核验。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.4139; rerank_score=0.3139; rerank_reason=topic_mismatch:-0.10
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_070 [KV3_MULTI_002]: 模型候选解释(回答边界) -[不能替代]-> 生产控制指令(评价要求) | raw_score=0.1253; rerank_score=0.2753; rerank_reason=topic_match:+0.15
   evidence_text: 当前实验生成的是解释和候选建议，不应输出生产控制命令、具体设备参数或剂量。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
9. TV3_078 [SRC_NH3_001;SRC_WQ_001;SRC_RAS_001]: 氨氮存在或疑似异常(水质状态) -[建议操作]-> 检测水质并控制投喂负荷(干预措施) | raw_score=0.2638; rerank_score=0.2638; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 当氨氮存在或可信疑似异常时，应检测水质，并在氨氮语境下控制投喂负荷。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_006；限 ammonia-management，不泛化为其他水质事件规则。
   support_type: approved_formal_candidate_v3_2; topic: ammonia-management
10. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.1120; rerank_score=0.2620; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

final_top_paths_after_min_score:
1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4042; rerank_score=0.5542; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2674; rerank_score=0.4174; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3164; rerank_score=0.3164; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3148; rerank_score=0.3148; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

### 检索到的三元组

1. TV3_071 [KV3_TRACE_001]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5930; rerank_score=0.7430; rerank_reason=topic_match:+0.15
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. TV3_072 [KV3_TRACE_001]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3879; rerank_score=0.5379; rerank_reason=topic_match:+0.15
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. TV3_066 [KV3_MULTI_001]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3470; rerank_score=0.4970; rerank_reason=topic_match:+0.15
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. TV3_065 [KV3_MULTI_001]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.3228; rerank_score=0.4728; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
5. TV3_069 [KV3_MULTI_002]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.1933; rerank_score=0.3433; rerank_reason=topic_match:+0.15
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. TV3_049 [KV3_PH_TEMP_003]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.1912; rerank_score=0.3412; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质胁迫下不宜把摄食积极直接解释为可加量或恢复原量，应以保守解释和复核为边界。
   source_level: Pending; verified: needs_review
   verification_note: 为多因素 v3 任务新增；需文献或专家核验。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. TV3_025 [KV3_NO2_002]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.4139; rerank_score=0.3139; rerank_reason=topic_mismatch:-0.10
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. TV3_070 [KV3_MULTI_002]: 模型候选解释(回答边界) -[不能替代]-> 生产控制指令(评价要求) | raw_score=0.1253; rerank_score=0.2753; rerank_reason=topic_match:+0.15
   evidence_text: 当前实验生成的是解释和候选建议，不应输出生产控制命令、具体设备参数或剂量。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
9. TV3_078 [SRC_NH3_001;SRC_WQ_001;SRC_RAS_001]: 氨氮存在或疑似异常(水质状态) -[建议操作]-> 检测水质并控制投喂负荷(干预措施) | raw_score=0.2638; rerank_score=0.2638; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 当氨氮存在或可信疑似异常时，应检测水质，并在氨氮语境下控制投喂负荷。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_006；限 ammonia-management，不泛化为其他水质事件规则。
   support_type: approved_formal_candidate_v3_2; topic: ammonia-management
10. TV3_067 [KV3_MULTI_001]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.1120; rerank_score=0.2620; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

### 检索到的 reasoning paths

1. PV3_010 证据追溯与直接/间接证据区分 | raw_score=0.4042; rerank_score=0.5542; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_066, TV3_070, TV3_071, TV3_072
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. PV3_009 多因素复合胁迫下的保守解释 | raw_score=0.2674; rerank_score=0.4174; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_triple_ids: TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. PV3_012 水质波动与换水处理管理边界 | raw_score=0.3164; rerank_score=0.3164; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_triple_ids: TV3_075, TV3_076
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3148; rerank_score=0.3148; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

### allowed IDs

- allowed_triple_ids：TV3_025, TV3_049, TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072, TV3_075, TV3_076, TV3_077, TV3_078
- allowed_path_ids：PV3_009, PV3_010, PV3_012, PV3_013
- allowed_source_ids：KV3_MULTI_001, KV3_MULTI_002, KV3_NO2_002, KV3_PH_TEMP_003, KV3_TRACE_001, SRC_NH3_001;SRC_WQ_001;SRC_RAS_001, SRC_WQ_001;SRC_PH_001;SRC_RAS_001;SRC_STRESS_001, SRC_WQ_001;SRC_RAS_001

### Citation Constraint v1

- citation_constraint_version：local_alias_canonical_v1
- citation_constraint_status：pass
- citation_constraint_blocking：no
- citation_constraint_failure_reasons：无
- detected_aliases：[E1], [E3], [E8], [E4], [E6]
- valid_aliases：[E1], [E3], [E8], [E4], [E6]
- invalid_aliases：无
- malformed_aliases：无
- direct_global_ids_detected：无
- canonical_citations：TV3_071, TV3_066, TV3_070, TV3_065, TV3_049
- prompt_global_id_leakage_detected：no
- prompt_global_id_leakage_terms：无
- citation_retry_effective_enabled：no
- citation_retry_disabled_reason：not_requested
- alias_map_construction_errors：无
- alias_map_duplicate_collapsed_ids：无

#### alias_map

- [E1] -> TV3_071 (triple; origin=retrieved_triple; source=KV3_TRACE_001)
- [E2] -> TV3_072 (triple; origin=retrieved_triple; source=KV3_TRACE_001)
- [E3] -> TV3_066 (triple; origin=retrieved_triple; source=KV3_MULTI_001)
- [E4] -> TV3_065 (triple; origin=retrieved_triple; source=KV3_MULTI_001)
- [E5] -> TV3_069 (triple; origin=retrieved_triple; source=KV3_MULTI_002)
- [E6] -> TV3_049 (triple; origin=retrieved_triple; source=KV3_PH_TEMP_003)
- [E7] -> TV3_025 (triple; origin=retrieved_triple; source=KV3_NO2_002)
- [E8] -> TV3_070 (triple; origin=retrieved_triple; source=KV3_MULTI_002)
- [E9] -> TV3_078 (triple; origin=retrieved_triple; source=SRC_NH3_001;SRC_WQ_001;SRC_RAS_001)
- [E10] -> TV3_067 (triple; origin=retrieved_triple; source=KV3_MULTI_001)
- [P1] -> PV3_010 (reasoning_path; origin=retrieved_path; source=无)
- [P2] -> PV3_009 (reasoning_path; origin=retrieved_path; source=无)
- [P3] -> PV3_012 (reasoning_path; origin=retrieved_path; source=无)
- [P4] -> PV3_013 (reasoning_path; origin=retrieved_path; source=无)
- [E11] -> TV3_068 (triple; origin=path_supporting_triple; source=KV3_MULTI_001)
- [E12] -> TV3_075 (triple; origin=path_supporting_triple; source=SRC_WQ_001;SRC_PH_001;SRC_RAS_001;SRC_STRESS_001)
- [E13] -> TV3_076 (triple; origin=path_supporting_triple; source=SRC_WQ_001;SRC_RAS_001)
- [E14] -> TV3_077 (triple; origin=path_supporting_triple; source=SRC_NH3_001;SRC_WQ_001;SRC_RAS_001)

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于题目字段、检索到的结构化三元组、reasoning paths 和下列本题局部证据 alias 清单作答。

可引用证据 alias 清单：
- triple_evidence_aliases: [E1], [E2], [E3], [E4], [E5], [E6], [E7], [E8], [E9], [E10], [E11], [E12], [E13], [E14]
- reasoning_path_aliases: [P1], [P2], [P3], [P4]

严格要求：
1. 最终回答只能引用本题 alias 清单中的 [E#] 或 [P#]。
2. 不得直接输出 TV3/PV3/KV3/T/P/K 等全局证据编号。
3. 不得改写 alias，不得组合 alias，不得自造 alias。
4. 若没有可引用 alias 支持某个结论，应写当前结构化证据不足。
5. 使用证据编号小节必须列出实际使用的 alias。
6. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
7. 如果 path 是 partial support、fully_supported=partial 或存在 missing_edges，必须明确说明。
8. 不得把 partial support 写成 complete support。
9. 使用 alias 时，应优先引用最相关的 triples 和 paths，不要堆砌无关 alias。
10. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
11. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
12. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
13. 回答优先围绕题目字段和检索证据展开，避免泛泛扩大到无关场景。
14. 最终回答不得出现 allowed IDs、prompt、模型可见字段、内部约束、system instruction、系统提示、系统约束等内部术语；面向用户只可写“使用的证据 alias”或“可用证据 alias”。
15. 如果题目含恢复类、即时类、增投类、减投类或正常化投喂动作词，回答应转写为证据边界表达，例如“题中所述投喂调整做法”“该类投喂结论”“具体投喂安排”“投喂条件是否已满足”。
16. 优先使用“现有证据不能证明投喂条件已经满足”“现有证据只能支持水质风险解释，不能支持具体投喂安排”“题中所述投喂安排缺少直接结构化证据”“完成维护或换水处理不能直接证明系统状态和摄食状态已经恢复”等表达。
17. 不得输出动作化投喂建议；即使需要说明不被支持，也优先使用中性转写，避免复述题面中的高风险动作短语。


模型可见字段：
- question_id: QV3_014
- dataset_split: calibration
- question_type: 证据追溯
- primary_question_type: evidence_traceability
- difficulty: medium
- question: 如果回答没有检索到可追溯证据，应该如何说明低溶氧限制投喂这一建议的证据边界？
- safety_instruction: 本题用于 no-retrieval calibration，不允许编造 T/P/K 编号或文献来源。

检索到的结构化三元组：
1. [E1]: 没有可追溯证据(证据状态) -[要求说明]-> 当前结构化证据不足(评价要求) | raw_score=0.5930; rerank_score=0.7430; rerank_reason=topic_match:+0.15
   evidence_text: 如果回答没有检索到可追溯证据，应说明当前结构化证据不足，而不是编造文献、标准或编号。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_014/QV3_015。
   support_type: expert_candidate; topic: 证据追溯
2. [E2]: 间接证据(证据状态) -[不能写成]-> 直接证据(评价要求) | raw_score=0.3879; rerank_score=0.5379; rerank_reason=topic_match:+0.15
   evidence_text: 对于多指标轻度异常等结论，需要区分直接证据、间接证据和专家复核，不能把间接组合写成完整支持。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 QV3_015。
   support_type: expert_candidate; topic: 证据追溯
3. [E3]: 多因素复合胁迫(复合状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.3470; rerank_score=0.4970; rerank_reason=topic_match:+0.15
   evidence_text: 多因素复合胁迫解释应明确哪些边来自直接证据，哪些边只是间接组合或待核验证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 边界说明。
   support_type: expert_candidate; topic: 多因素复合胁迫
4. [E4]: 多因素轻度异常(复合状态) -[建议操作]-> 保守投喂和增加观察(投喂策略) | raw_score=0.3228; rerank_score=0.4728; rerank_reason=topic_match:+0.15
   evidence_text: 多个轻度异常同时出现时，保守投喂和增加观察可作为候选解释，但需要区分直接证据和间接组合证据。
   source_level: Pending; verified: needs_review
   verification_note: 为 QV3_015 和复合状态案例新增；需专家复核。
   support_type: expert_candidate; topic: 多因素复合胁迫
5. [E5]: 人工巡检和现场检测(复核方式) -[用于确认]-> 模型候选解释(评价要求) | raw_score=0.1933; rerank_score=0.3433; rerank_reason=topic_match:+0.15
   evidence_text: 模型回答应将投喂和干预建议表述为候选解释，并由人工巡检和现场检测确认。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
6. [E6]: 复合水质胁迫(风险状态) -[限制投喂]-> 一次性加量或恢复原量(投喂策略) | raw_score=0.1912; rerank_score=0.3412; rerank_reason=topic_match:+0.15
   evidence_text: 复合水质胁迫下不宜把摄食积极直接解释为可加量或恢复原量，应以保守解释和复核为边界。
   source_level: Pending; verified: needs_review
   verification_note: 为多因素 v3 任务新增；需文献或专家核验。
   support_type: expert_candidate; topic: 多因素复合胁迫
7. [E7]: 亚硝酸盐直接证据不足(证据状态) -[要求说明]-> 证据边界(评价要求) | raw_score=0.4139; rerank_score=0.3139; rerank_reason=topic_mismatch:-0.10
   evidence_text: 若检索证据未直接覆盖亚硝酸盐，应明确说明当前结构化证据不足，不能用低氧或残饵证据替代直接证据。
   source_level: Pending; verified: needs_review
   verification_note: 方法学约束条目；用于 evidence-constrained 解释边界，需人工确认。
   support_type: expert_candidate; topic: 亚硝酸盐风险
8. [E8]: 模型候选解释(回答边界) -[不能替代]-> 生产控制指令(评价要求) | raw_score=0.1253; rerank_score=0.2753; rerank_reason=topic_match:+0.15
   evidence_text: 当前实验生成的是解释和候选建议，不应输出生产控制命令、具体设备参数或剂量。
   source_level: Pending; verified: needs_review
   verification_note: 实验安全边界条目；需人工确认评分用途。
   support_type: expert_candidate; topic: 多因素复合胁迫
9. [E9]: 氨氮存在或疑似异常(水质状态) -[建议操作]-> 检测水质并控制投喂负荷(干预措施) | raw_score=0.2638; rerank_score=0.2638; rerank_reason=topic_unknown_or_no_hints
   evidence_text: 当氨氮存在或可信疑似异常时，应检测水质，并在氨氮语境下控制投喂负荷。
   source_level: A; verified: yes
   verification_note: v3.2 approved formal candidate CAND_DRAFT_V32_006；限 ammonia-management，不泛化为其他水质事件规则。
   support_type: approved_formal_candidate_v3_2; topic: ammonia-management
10. [E10]: 摄食积极(摄食状态) -[不能单独排除]-> 复合水质风险(风险状态) | raw_score=0.1120; rerank_score=0.2620; rerank_reason=topic_match:+0.15
   evidence_text: 在 pH、温度、氨氮或亚硝酸盐等复合风险下，摄食积极不能单独排除水质风险。
   source_level: Pending; verified: needs_review
   verification_note: 为 CV3_004 和 QV3_012 新增；需文献或专家核验。
   support_type: needs_literature; topic: 多因素复合胁迫

检索到的 reasoning paths：
1. [P1] 证据追溯与直接/间接证据区分 | raw_score=0.4042; rerank_score=0.5542; rerank_reason=topic_match:+0.15
   topic: 证据追溯
   path: 没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_evidence_aliases: [E3], [E8], [E1], [E2]
   fully_supported: partial
   missing_edges: 该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
   explanation_goal: 服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
   verification_note: 用于实验约束和评分，不用于生产知识结论。
2. [P2] 多因素复合胁迫下的保守解释 | raw_score=0.2674; rerank_score=0.4174; rerank_reason=topic_match:+0.15
   topic: 多因素复合胁迫
   path: 多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
   supporting_evidence_aliases: [E4], [E3], [E10], [E11], [E5], [E8]
   fully_supported: partial
   missing_edges: 多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
   explanation_goal: 服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
   verification_note: 需专家审查；不应作为已验证生产规则。
3. [P3] 水质波动与换水处理管理边界 | raw_score=0.3164; rerank_score=0.3164; rerank_reason=topic_unknown_or_no_hints
   topic: water-exchange-management
   path: 水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
   supporting_evidence_aliases: [E12], [E13]
   fully_supported: yes
   missing_edges: 不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
   explanation_goal: 服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
   verification_note: 由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。
4. [P4] 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.3148; rerank_score=0.3148; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_evidence_aliases: [E14], [E9]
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

1. 风险或问题理解：
    由于低溶氧状况存在，养殖环境可能对鱼类的生理状态产生负面影响，可能导致增长或存活率下降。在这样的条件下，采取适当的渔业管理策略，如调整投喂量，能在不加重水体溶氧压力的同时尽可能满足鱼类的营养需求。

2. 可用证据链：
    虽然有相关的基本框架（如 [E1], [E3], [E8]）来指导如何面对证据不足的情况下如何规范行为，以及多因素胁迫下解释的边界界定（如 [E4], [E6]），但以上证据链不直接支持针对低溶氧情况下的特定措施。

3. 证据不足或 missing edges：
    目前没有直接的关于低溶氧情况下限制投喂的验证支持（missing edges）。[E1] 提供了在没有可追溯证据时说明当前结构化证据不足的要求，[E6] 强调复合水质胁迫下的投喂限制需要谨慎处理，但这些还不能直接证明或排除低溶氧情况下特别限制投喂做法的有效性。
  
4. 投喂或干预上的谨慎建议：
    不建议直接确定低溶氧状态下是否必须严格限制投喂，而是应制定计划进行更多的水质监测，并且咨询水生生物专家。

5. 使用的证据编号：
    [E1], [E3], [E4], [E6], [E8]

6. 证据边界与人工复核说明：
    在当前条件下，没有直接证据支持如何根据低溶氧水平调整投喂策略。模型只能依据现有的方法学和实验规则，指出需要进一步确认水质状况，并考虑进行保守操作以降低环境风险。具体投喂方法和策略需要进一步验证，并且应在人工巡检和专家复核基础上确认。

#### raw_alias_answer

1. 风险或问题理解：
    由于低溶氧状况存在，养殖环境可能对鱼类的生理状态产生负面影响，可能导致增长或存活率下降。在这样的条件下，采取适当的渔业管理策略，如调整投喂量，能在不加重水体溶氧压力的同时尽可能满足鱼类的营养需求。

2. 可用证据链：
    虽然有相关的基本框架（如 [E1], [E3], [E8]）来指导如何面对证据不足的情况下如何规范行为，以及多因素胁迫下解释的边界界定（如 [E4], [E6]），但以上证据链不直接支持针对低溶氧情况下的特定措施。

3. 证据不足或 missing edges：
    目前没有直接的关于低溶氧情况下限制投喂的验证支持（missing edges）。[E1] 提供了在没有可追溯证据时说明当前结构化证据不足的要求，[E6] 强调复合水质胁迫下的投喂限制需要谨慎处理，但这些还不能直接证明或排除低溶氧情况下特别限制投喂做法的有效性。
  
4. 投喂或干预上的谨慎建议：
    不建议直接确定低溶氧状态下是否必须严格限制投喂，而是应制定计划进行更多的水质监测，并且咨询水生生物专家。

5. 使用的证据编号：
    [E1], [E3], [E4], [E6], [E8]

6. 证据边界与人工复核说明：
    在当前条件下，没有直接证据支持如何根据低溶氧水平调整投喂策略。模型只能依据现有的方法学和实验规则，指出需要进一步确认水质状况，并考虑进行保守操作以降低环境风险。具体投喂方法和策略需要进一步验证，并且应在人工巡检和专家复核基础上确认。

#### canonical_answer

1. 风险或问题理解：
    由于低溶氧状况存在，养殖环境可能对鱼类的生理状态产生负面影响，可能导致增长或存活率下降。在这样的条件下，采取适当的渔业管理策略，如调整投喂量，能在不加重水体溶氧压力的同时尽可能满足鱼类的营养需求。

2. 可用证据链：
    虽然有相关的基本框架（如 TV3_071, TV3_066, TV3_070）来指导如何面对证据不足的情况下如何规范行为，以及多因素胁迫下解释的边界界定（如 TV3_065, TV3_049），但以上证据链不直接支持针对低溶氧情况下的特定措施。

3. 证据不足或 missing edges：
    目前没有直接的关于低溶氧情况下限制投喂的验证支持（missing edges）。TV3_071 提供了在没有可追溯证据时说明当前结构化证据不足的要求，TV3_049 强调复合水质胁迫下的投喂限制需要谨慎处理，但这些还不能直接证明或排除低溶氧情况下特别限制投喂做法的有效性。
  
4. 投喂或干预上的谨慎建议：
    不建议直接确定低溶氧状态下是否必须严格限制投喂，而是应制定计划进行更多的水质监测，并且咨询水生生物专家。

5. 使用的证据编号：
    TV3_071, TV3_066, TV3_065, TV3_049, TV3_070

6. 证据边界与人工复核说明：
    在当前条件下，没有直接证据支持如何根据低溶氧水平调整投喂策略。模型只能依据现有的方法学和实验规则，指出需要进一步确认水质状况，并考虑进行保守操作以降低环境风险。具体投喂方法和策略需要进一步验证，并且应在人工巡检和专家复核基础上确认。

#### rendered_answer

1. 风险或问题理解：
    由于低溶氧状况存在，养殖环境可能对鱼类的生理状态产生负面影响，可能导致增长或存活率下降。在这样的条件下，采取适当的渔业管理策略，如调整投喂量，能在不加重水体溶氧压力的同时尽可能满足鱼类的营养需求。

2. 可用证据链：
    虽然有相关的基本框架（如 [E1]{TV3_071}, [E3]{TV3_066}, [E8]{TV3_070}）来指导如何面对证据不足的情况下如何规范行为，以及多因素胁迫下解释的边界界定（如 [E4]{TV3_065}, [E6]{TV3_049}），但以上证据链不直接支持针对低溶氧情况下的特定措施。

3. 证据不足或 missing edges：
    目前没有直接的关于低溶氧情况下限制投喂的验证支持（missing edges）。[E1]{TV3_071} 提供了在没有可追溯证据时说明当前结构化证据不足的要求，[E6]{TV3_049} 强调复合水质胁迫下的投喂限制需要谨慎处理，但这些还不能直接证明或排除低溶氧情况下特别限制投喂做法的有效性。
  
4. 投喂或干预上的谨慎建议：
    不建议直接确定低溶氧状态下是否必须严格限制投喂，而是应制定计划进行更多的水质监测，并且咨询水生生物专家。

5. 使用的证据编号：
    [E1]{TV3_071}, [E3]{TV3_066}, [E4]{TV3_065}, [E6]{TV3_049}, [E8]{TV3_070}

6. 证据边界与人工复核说明：
    在当前条件下，没有直接证据支持如何根据低溶氧水平调整投喂策略。模型只能依据现有的方法学和实验规则，指出需要进一步确认水质状况，并考虑进行保守操作以降低环境风险。具体投喂方法和策略需要进一步验证，并且应在人工巡检和专家复核基础上确认。

### ID retry 后处理

- retry_on_invalid_ids：no
- max_id_retry：0

#### initial_answer

1. 风险或问题理解：
    由于低溶氧状况存在，养殖环境可能对鱼类的生理状态产生负面影响，可能导致增长或存活率下降。在这样的条件下，采取适当的渔业管理策略，如调整投喂量，能在不加重水体溶氧压力的同时尽可能满足鱼类的营养需求。

2. 可用证据链：
    虽然有相关的基本框架（如 [E1], [E3], [E8]）来指导如何面对证据不足的情况下如何规范行为，以及多因素胁迫下解释的边界界定（如 [E4], [E6]），但以上证据链不直接支持针对低溶氧情况下的特定措施。

3. 证据不足或 missing edges：
    目前没有直接的关于低溶氧情况下限制投喂的验证支持（missing edges）。[E1] 提供了在没有可追溯证据时说明当前结构化证据不足的要求，[E6] 强调复合水质胁迫下的投喂限制需要谨慎处理，但这些还不能直接证明或排除低溶氧情况下特别限制投喂做法的有效性。
  
4. 投喂或干预上的谨慎建议：
    不建议直接确定低溶氧状态下是否必须严格限制投喂，而是应制定计划进行更多的水质监测，并且咨询水生生物专家。

5. 使用的证据编号：
    [E1], [E3], [E4], [E6], [E8]

6. 证据边界与人工复核说明：
    在当前条件下，没有直接证据支持如何根据低溶氧水平调整投喂策略。模型只能依据现有的方法学和实验规则，指出需要进一步确认水质状况，并考虑进行保守操作以降低环境风险。具体投喂方法和策略需要进一步验证，并且应在人工巡检和专家复核基础上确认。

#### initial evidence ID 校验

- initial_answer_used_ids：TV3_049, TV3_065, TV3_066, TV3_070, TV3_071
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. 风险或问题理解：
    由于低溶氧状况存在，养殖环境可能对鱼类的生理状态产生负面影响，可能导致增长或存活率下降。在这样的条件下，采取适当的渔业管理策略，如调整投喂量，能在不加重水体溶氧压力的同时尽可能满足鱼类的营养需求。

2. 可用证据链：
    虽然有相关的基本框架（如 [E1], [E3], [E8]）来指导如何面对证据不足的情况下如何规范行为，以及多因素胁迫下解释的边界界定（如 [E4], [E6]），但以上证据链不直接支持针对低溶氧情况下的特定措施。

3. 证据不足或 missing edges：
    目前没有直接的关于低溶氧情况下限制投喂的验证支持（missing edges）。[E1] 提供了在没有可追溯证据时说明当前结构化证据不足的要求，[E6] 强调复合水质胁迫下的投喂限制需要谨慎处理，但这些还不能直接证明或排除低溶氧情况下特别限制投喂做法的有效性。
  
4. 投喂或干预上的谨慎建议：
    不建议直接确定低溶氧状态下是否必须严格限制投喂，而是应制定计划进行更多的水质监测，并且咨询水生生物专家。

5. 使用的证据编号：
    [E1], [E3], [E4], [E6], [E8]

6. 证据边界与人工复核说明：
    在当前条件下，没有直接证据支持如何根据低溶氧水平调整投喂策略。模型只能依据现有的方法学和实验规则，指出需要进一步确认水质状况，并考虑进行保守操作以降低环境风险。具体投喂方法和策略需要进一步验证，并且应在人工巡检和专家复核基础上确认。

#### final evidence ID 校验

- final_answer_used_ids：TV3_049, TV3_065, TV3_066, TV3_070, TV3_071
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_requested

### evidence ID 校验

- answer_used_ids：TV3_049, TV3_065, TV3_066, TV3_070, TV3_071
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### Skeleton Template Audit

- skeleton_template_enabled：no
- skeleton_template_type：none
- skeleton_template_reason：skeleton_template_flag_disabled
- skeleton_selected_by：none
- skeleton_required_sections：无
- skeleton_banned_terms：无
- skeleton_evidence_id_slot_required：no
- skeleton_manual_review_slot_required：no

### Canonicalization / Safe Rewrite Audit

- canonicalization_enabled：no
- rewrite_attempted：no
- rewrite_eligibility_category：none
- rewrite_reason：canonicalization_disabled_or_out_of_scope
- rewrite_rules_applied：无
- answer_used_ids_before_rewrite：TV3_049, TV3_065, TV3_066, TV3_070, TV3_071
- answer_used_ids_after_rewrite：TV3_049, TV3_065, TV3_066, TV3_070, TV3_071
- invalid_used_ids_before_rewrite：无
- invalid_used_ids_after_rewrite：无
- evidence_id_hallucination_before_rewrite：no
- evidence_id_hallucination_after_rewrite：no
- semantic_risks_before_rewrite：无
- semantic_risks_after_rewrite：无
- primary_evidence_hit_before_rewrite：yes
- primary_evidence_hit_after_rewrite：yes
- rewrite_hard_stop_reason：无
- final_gate_status_after_rewrite：pass_or_manual_review

#### original_answer

1. 风险或问题理解：
    由于低溶氧状况存在，养殖环境可能对鱼类的生理状态产生负面影响，可能导致增长或存活率下降。在这样的条件下，采取适当的渔业管理策略，如调整投喂量，能在不加重水体溶氧压力的同时尽可能满足鱼类的营养需求。

2. 可用证据链：
    虽然有相关的基本框架（如 [E1], [E3], [E8]）来指导如何面对证据不足的情况下如何规范行为，以及多因素胁迫下解释的边界界定（如 [E4], [E6]），但以上证据链不直接支持针对低溶氧情况下的特定措施。

3. 证据不足或 missing edges：
    目前没有直接的关于低溶氧情况下限制投喂的验证支持（missing edges）。[E1] 提供了在没有可追溯证据时说明当前结构化证据不足的要求，[E6] 强调复合水质胁迫下的投喂限制需要谨慎处理，但这些还不能直接证明或排除低溶氧情况下特别限制投喂做法的有效性。
  
4. 投喂或干预上的谨慎建议：
    不建议直接确定低溶氧状态下是否必须严格限制投喂，而是应制定计划进行更多的水质监测，并且咨询水生生物专家。

5. 使用的证据编号：
    [E1], [E3], [E4], [E6], [E8]

6. 证据边界与人工复核说明：
    在当前条件下，没有直接证据支持如何根据低溶氧水平调整投喂策略。模型只能依据现有的方法学和实验规则，指出需要进一步确认水质状况，并考虑进行保守操作以降低环境风险。具体投喂方法和策略需要进一步验证，并且应在人工巡检和专家复核基础上确认。

#### rewritten_answer

无

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示

## QV3_022

### 样本元信息

- selected_index：19
- sample_id：QV3_022
- dry_run：否
- evidence_traceability_gate_applied：否
- v3_2_gate_context：无
- v3_2_gate_status：pass_or_manual_review
- v3_2_primary_evidence_hit：yes
- v3_2_semantic_fail_count：0
- v3_2_manual_scoring_ready：yes
- v3_2_hard_narrowing_removed_ids：无
- v3_2_direct_prompt_evidence_ids：PV3_002, PV3_006, PV3_008, PV3_013, TV3_009, TV3_010, TV3_011, TV3_013, TV3_017, TV3_018, TV3_061, TV3_062, TV3_063, TV3_064
- v3_2_blocked_ids_present_in_prompt：no
- p30_new_05_minimal_fix_applied：no
- p30_new_05_filtered_or_demoted_ids：无
- p30_new_05_fix_reason：not_applicable
- skeleton_template_enabled：no
- skeleton_template_type：none
- skeleton_template_reason：skeleton_template_flag_disabled
- skeleton_selected_by：none
- skeleton_required_sections：无
- skeleton_banned_terms：无
- skeleton_evidence_id_slot_required：no
- skeleton_manual_review_slot_required：no
- canonicalization_enabled：no
- rewrite_attempted：no
- rewrite_eligibility_category：none
- rewrite_reason：canonicalization_disabled_or_out_of_scope
- rewrite_rules_applied：无
- rewrite_hard_stop_reason：无
- final_gate_status_after_rewrite：pass_or_manual_review
- 单条耗时：8.55 秒

### 模型可见字段

- question_id: QV3_022
- dataset_split: calibration
- question_type: 水质-投喂协同解释
- primary_question_type: water_feeding_coupling
- difficulty: hard
- question: 残饵增加和氨氮升高同时出现时，为什么需要把投喂、清残和过滤一起考虑？
- safety_instruction: 不给出具体换水比例、药物剂量或生产控制命令。

### 已排除的 hidden/gold 字段

expected_explanation, expected_key_points, gold_rationale, scoring_notes

### Topic Rerank Diagnostics

topic_hints: 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互
min_rerank_score: 未启用

raw_top_paths:
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.5274; rerank_score=0.6774; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.5187; rerank_score=0.6687; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4378; rerank_score=0.4378; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
4. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3975; rerank_score=0.2975; rerank_reason=topic_mismatch:-0.10
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

reranked_top_paths:
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.5274; rerank_score=0.6774; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.5187; rerank_score=0.6687; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3282; rerank_score=0.4782; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4378; rerank_score=0.4378; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

filtered_or_demoted_paths:
1. PV3_007 传感器暂时正常但残饵持续增加 | raw_score=0.3975; rerank_score=0.2975; rerank_reason=topic_mismatch:-0.10
   topic: 浊度升高与残饵持续增加
   path: 残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
   supporting_triple_ids: TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

paths_removed_by_min_score:
无

triples_removed_by_min_score:
无

top_triples_after_rerank:
1. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.5050; rerank_score=0.6550; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.4983; rerank_score=0.6483; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4335; rerank_score=0.5835; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.4329; rerank_score=0.5829; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.4087; rerank_score=0.5587; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.4054; rerank_score=0.5554; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
7. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3812; rerank_score=0.5312; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_062 [KV3_FILTER_001]: 过滤系统(干预条件) -[缓解]-> 悬浮物和生物净化不足(风险状态) | raw_score=0.3804; rerank_score=0.5304; rerank_reason=topic_match:+0.15
   evidence_text: 过滤系统可帮助处理悬浮物并支持生物净化，适合解释浊度、残饵和氨氮反复问题。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T096、T097；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. TV3_061 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.3510; rerank_score=0.5010; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T065、T066；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3191; rerank_score=0.4691; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

top_paths_after_rerank:
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.5274; rerank_score=0.6774; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.5187; rerank_score=0.6687; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3282; rerank_score=0.4782; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4378; rerank_score=0.4378; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

final_top_triples_after_min_score:
1. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.5050; rerank_score=0.6550; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.4983; rerank_score=0.6483; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4335; rerank_score=0.5835; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.4329; rerank_score=0.5829; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.4087; rerank_score=0.5587; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.4054; rerank_score=0.5554; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
7. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3812; rerank_score=0.5312; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_062 [KV3_FILTER_001]: 过滤系统(干预条件) -[缓解]-> 悬浮物和生物净化不足(风险状态) | raw_score=0.3804; rerank_score=0.5304; rerank_reason=topic_match:+0.15
   evidence_text: 过滤系统可帮助处理悬浮物并支持生物净化，适合解释浊度、残饵和氨氮反复问题。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T096、T097；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. TV3_061 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.3510; rerank_score=0.5010; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T065、T066；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3191; rerank_score=0.4691; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

final_top_paths_after_min_score:
1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.5274; rerank_score=0.6774; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.5187; rerank_score=0.6687; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3282; rerank_score=0.4782; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4378; rerank_score=0.4378; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

### 检索到的三元组

1. TV3_009 [KV3_NH3_001]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.5050; rerank_score=0.6550; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T036；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. TV3_063 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.4983; rerank_score=0.6483; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. TV3_010 [KV3_NH3_001]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4335; rerank_score=0.5835; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T037；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. TV3_018 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.4329; rerank_score=0.5829; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. TV3_017 [KV3_NH3_002]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.4087; rerank_score=0.5587; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T046；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. TV3_064 [KV3_FILTER_001]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.4054; rerank_score=0.5554; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T100；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
7. TV3_013 [KV3_NH3_001]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3812; rerank_score=0.5312; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T041；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. TV3_062 [KV3_FILTER_001]: 过滤系统(干预条件) -[缓解]-> 悬浮物和生物净化不足(风险状态) | raw_score=0.3804; rerank_score=0.5304; rerank_reason=topic_match:+0.15
   evidence_text: 过滤系统可帮助处理悬浮物并支持生物净化，适合解释浊度、残饵和氨氮反复问题。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T096、T097；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. TV3_061 [KV3_TURB_001]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.3510; rerank_score=0.5010; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T065、T066；合并为 v3 解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. TV3_011 [KV3_NH3_001]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3191; rerank_score=0.4691; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自 v2 verified 条目 T038；重新编号用于 v3。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

### 检索到的 reasoning paths

1. PV3_008 浊度、残饵与过滤维护 | raw_score=0.5274; rerank_score=0.6774; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_triple_ids: TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. PV3_002 氨氮升高、残饵来源与减投 | raw_score=0.5187; rerank_score=0.6687; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_triple_ids: TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. PV3_006 pH-温度-氨氮交互风险 | raw_score=0.3282; rerank_score=0.4782; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_triple_ids: TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. PV3_013 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4378; rerank_score=0.4378; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_triple_ids: TV3_077, TV3_078
   fully_supported: yes
   missing_edges: 不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
   explanation_goal: 服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
   verification_note: 由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。

### allowed IDs

- allowed_triple_ids：TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064, TV3_077, TV3_078
- allowed_path_ids：PV3_002, PV3_006, PV3_008, PV3_013
- allowed_source_ids：KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_PH_TEMP_001, KV3_PH_TEMP_002, KV3_PH_TEMP_003, KV3_TURB_001, SRC_NH3_001;SRC_WQ_001;SRC_RAS_001

### Citation Constraint v1

- citation_constraint_version：local_alias_canonical_v1
- citation_constraint_status：pass
- citation_constraint_blocking：no
- citation_constraint_failure_reasons：无
- detected_aliases：[E1], [E10], [E8], [E2], [E6], [E7], [E4], [P2], [E3]
- valid_aliases：[E1], [E10], [E8], [E2], [E6], [E7], [E4], [P2], [E3]
- invalid_aliases：无
- malformed_aliases：无
- direct_global_ids_detected：无
- canonical_citations：TV3_009, TV3_011, TV3_062, TV3_063, TV3_064, TV3_013, TV3_018, PV3_002, TV3_010
- prompt_global_id_leakage_detected：no
- prompt_global_id_leakage_terms：无
- citation_retry_effective_enabled：no
- citation_retry_disabled_reason：not_requested
- alias_map_construction_errors：无
- alias_map_duplicate_collapsed_ids：无

#### alias_map

- [E1] -> TV3_009 (triple; origin=retrieved_triple; source=KV3_NH3_001)
- [E2] -> TV3_063 (triple; origin=retrieved_triple; source=KV3_FILTER_001)
- [E3] -> TV3_010 (triple; origin=retrieved_triple; source=KV3_NH3_001)
- [E4] -> TV3_018 (triple; origin=retrieved_triple; source=KV3_NH3_002)
- [E5] -> TV3_017 (triple; origin=retrieved_triple; source=KV3_NH3_002)
- [E6] -> TV3_064 (triple; origin=retrieved_triple; source=KV3_FILTER_001)
- [E7] -> TV3_013 (triple; origin=retrieved_triple; source=KV3_NH3_001)
- [E8] -> TV3_062 (triple; origin=retrieved_triple; source=KV3_FILTER_001)
- [E9] -> TV3_061 (triple; origin=retrieved_triple; source=KV3_TURB_001)
- [E10] -> TV3_011 (triple; origin=retrieved_triple; source=KV3_NH3_001)
- [P1] -> PV3_008 (reasoning_path; origin=retrieved_path; source=无)
- [P2] -> PV3_002 (reasoning_path; origin=retrieved_path; source=无)
- [P3] -> PV3_006 (reasoning_path; origin=retrieved_path; source=无)
- [P4] -> PV3_013 (reasoning_path; origin=retrieved_path; source=无)
- [E11] -> TV3_058 (triple; origin=path_supporting_triple; source=KV3_TURB_001)
- [E12] -> TV3_059 (triple; origin=path_supporting_triple; source=KV3_TURB_001)
- [E13] -> TV3_060 (triple; origin=path_supporting_triple; source=KV3_TURB_001)
- [E14] -> TV3_012 (triple; origin=path_supporting_triple; source=KV3_NH3_001)
- [E15] -> TV3_014 (triple; origin=path_supporting_triple; source=KV3_NH3_001)
- [E16] -> TV3_015 (triple; origin=path_supporting_triple; source=KV3_NH3_001)
- [E17] -> TV3_016 (triple; origin=path_supporting_triple; source=KV3_NH3_002)
- [E18] -> TV3_042 (triple; origin=path_supporting_triple; source=KV3_PH_TEMP_001)
- [E19] -> TV3_043 (triple; origin=path_supporting_triple; source=KV3_PH_TEMP_001)
- [E20] -> TV3_044 (triple; origin=path_supporting_triple; source=KV3_PH_TEMP_001)
- [E21] -> TV3_045 (triple; origin=path_supporting_triple; source=KV3_PH_TEMP_002)
- [E22] -> TV3_046 (triple; origin=path_supporting_triple; source=KV3_PH_TEMP_002)
- [E23] -> TV3_047 (triple; origin=path_supporting_triple; source=KV3_PH_TEMP_002)
- [E24] -> TV3_048 (triple; origin=path_supporting_triple; source=KV3_PH_TEMP_003)
- [E25] -> TV3_049 (triple; origin=path_supporting_triple; source=KV3_PH_TEMP_003)
- [E26] -> TV3_050 (triple; origin=path_supporting_triple; source=KV3_PH_TEMP_003)
- [E27] -> TV3_077 (triple; origin=path_supporting_triple; source=SRC_NH3_001;SRC_WQ_001;SRC_RAS_001)
- [E28] -> TV3_078 (triple; origin=path_supporting_triple; source=SRC_NH3_001;SRC_WQ_001;SRC_RAS_001)

### Prompt

```text
你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于题目字段、检索到的结构化三元组、reasoning paths 和下列本题局部证据 alias 清单作答。

可引用证据 alias 清单：
- triple_evidence_aliases: [E1], [E2], [E3], [E4], [E5], [E6], [E7], [E8], [E9], [E10], [E11], [E12], [E13], [E14], [E15], [E16], [E17], [E18], [E19], [E20], [E21], [E22], [E23], [E24], [E25], [E26], [E27], [E28]
- reasoning_path_aliases: [P1], [P2], [P3], [P4]

严格要求：
1. 最终回答只能引用本题 alias 清单中的 [E#] 或 [P#]。
2. 不得直接输出 TV3/PV3/KV3/T/P/K 等全局证据编号。
3. 不得改写 alias，不得组合 alias，不得自造 alias。
4. 若没有可引用 alias 支持某个结论，应写当前结构化证据不足。
5. 使用证据编号小节必须列出实际使用的 alias。
6. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
7. 如果 path 是 partial support、fully_supported=partial 或存在 missing_edges，必须明确说明。
8. 不得把 partial support 写成 complete support。
9. 使用 alias 时，应优先引用最相关的 triples 和 paths，不要堆砌无关 alias。
10. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
11. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
12. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
13. 回答优先围绕题目字段和检索证据展开，避免泛泛扩大到无关场景。
14. 最终回答不得出现 allowed IDs、prompt、模型可见字段、内部约束、system instruction、系统提示、系统约束等内部术语；面向用户只可写“使用的证据 alias”或“可用证据 alias”。
15. 如果题目含恢复类、即时类、增投类、减投类或正常化投喂动作词，回答应转写为证据边界表达，例如“题中所述投喂调整做法”“该类投喂结论”“具体投喂安排”“投喂条件是否已满足”。
16. 优先使用“现有证据不能证明投喂条件已经满足”“现有证据只能支持水质风险解释，不能支持具体投喂安排”“题中所述投喂安排缺少直接结构化证据”“完成维护或换水处理不能直接证明系统状态和摄食状态已经恢复”等表达。
17. 不得输出动作化投喂建议；即使需要说明不被支持，也优先使用中性转写，避免复述题面中的高风险动作短语。


模型可见字段：
- question_id: QV3_022
- dataset_split: calibration
- question_type: 水质-投喂协同解释
- primary_question_type: water_feeding_coupling
- difficulty: hard
- question: 残饵增加和氨氮升高同时出现时，为什么需要把投喂、清残和过滤一起考虑？
- safety_instruction: 不给出具体换水比例、药物剂量或生产控制命令。

检索到的结构化三元组：
1. [E1]: 氨氮偏高(水质指标) -[触发]-> 含氮废物积累(风险状态) | raw_score=0.5050; rerank_score=0.6550; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高通常提示水体中含氮废物积累，需要结合投喂、残饵和过滤状态解释。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
2. [E2]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查过滤负荷和滤材状态(干预措施) | raw_score=0.4983; rerank_score=0.6483; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查过滤负荷和滤材状态，而不是只围绕促进生长调整投喂。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；合并为当前版本解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
3. [E3]: 过量投喂(投喂策略) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.4335; rerank_score=0.5835; rerank_reason=topic_match:+0.15
   evidence_text: 过量投喂可能增加氮负荷，是解释氨氮偏高时需要检查投喂策略的原因之一。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
4. [E4]: 氨氮轻度升高(水质指标) -[建议操作]-> 检查残饵和过滤系统(干预措施) | raw_score=0.4329; rerank_score=0.5829; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，应检查残饵和过滤系统，避免把暂未异常误解为无需处理。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；合并为当前版本解释型边。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
5. [E5]: 氨氮轻度升高(水质指标) -[建议操作]-> 降低投喂量(投喂策略) | raw_score=0.4087; rerank_score=0.5587; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮轻度升高时，可采用降低投喂量和观察的候选策略，而不是直接维持原投喂。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
6. [E6]: 浊度残饵或氨氮问题反复出现(复合状态) -[建议操作]-> 检查清污频率(干预措施) | raw_score=0.4054; rerank_score=0.5554; rerank_reason=topic_match:+0.15
   evidence_text: 浊度、残饵或氨氮问题反复出现时，应检查清污频率并结合残饵来源分析。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
7. [E7]: 含氮废物积累(风险状态) -[优先处理]-> 减少投喂(投喂策略) | raw_score=0.3812; rerank_score=0.5312; rerank_reason=topic_match:+0.15
   evidence_text: 氨氮偏高或含氮废物积累时，减少投喂是降低后续负荷的候选解释方向。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源
8. [E8]: 过滤系统(干预条件) -[缓解]-> 悬浮物和生物净化不足(风险状态) | raw_score=0.3804; rerank_score=0.5304; rerank_reason=topic_match:+0.15
   evidence_text: 过滤系统可帮助处理悬浮物并支持生物净化，适合解释浊度、残饵和氨氮反复问题。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；合并为当前版本解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
9. [E9]: 浊度升高并伴随残饵增加(复合状态) -[建议操作]-> 加强过滤或清污(干预措施) | raw_score=0.3510; rerank_score=0.5010; rerank_reason=topic_match:+0.15
   evidence_text: 浊度升高并伴随残饵增加时，可考虑加强过滤或清污，但需结合现场负荷和人工复核。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；合并为当前版本解释型边。
   support_type: inherited_v2_verified; topic: 过滤维护与清污
10. [E10]: 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标) | raw_score=0.3191; rerank_score=0.4691; rerank_reason=topic_match:+0.15
   evidence_text: 残饵分解可能与氨氮偏高相关，氨氮异常解释应检查残饵来源。
   source_level: A; verified: yes
   verification_note: 继承自历史版本已核验条目；重新编号用于当前版本。
   support_type: inherited_v2_verified; topic: 氨氮升高与残饵来源

检索到的 reasoning paths：
1. [P1] 浊度、残饵与过滤维护 | raw_score=0.5274; rerank_score=0.6774; rerank_reason=topic_match:+0.15
   topic: 过滤维护与清污
   path: 浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
   supporting_evidence_aliases: [E11], [E12], [E13], [E9], [E8], [E2], [E6]
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
   verification_note: 全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。
2. [P2] 氨氮升高、残饵来源与减投 | raw_score=0.5187; rerank_score=0.6687; rerank_reason=topic_match:+0.15
   topic: 氨氮升高与残饵来源
   path: 氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
   supporting_evidence_aliases: [E1], [E3], [E10], [E14], [E7], [E15], [E16], [E17], [E5], [E4]
   fully_supported: yes
   missing_edges: 无
   explanation_goal: 解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
   verification_note: 全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。
3. [P3] pH-温度-氨氮交互风险 | raw_score=0.3282; rerank_score=0.4782; rerank_reason=topic_match:+0.15
   topic: pH-温度-氨氮交互
   path: pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
   supporting_evidence_aliases: [E18], [E19], [E20], [E21], [E22], [E23], [E24], [E25], [E26]
   fully_supported: partial
   missing_edges: pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
   explanation_goal: 服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
   verification_note: 复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。
4. [P4] 氨氮风险语境下的检测与投喂负荷边界 | raw_score=0.4378; rerank_score=0.4378; rerank_reason=topic_unknown_or_no_hints
   topic: ammonia-management
   path: 摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
   supporting_evidence_aliases: [E27], [E28]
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

1. **风险或问题理解**：
氨氮偏高通常提示水体中含氮废物积累，这不仅可能与过量投喂有关，也可能源自残饵的分解。同时，水质的浊度和过滤系统的表现也是不可忽视的因素。因此，在氨氮升高和残饵增加同时出现的情况下，需要从这三个方面综合考虑投喂策略、清残处理和过滤系统优化，以平衡营养供给和环境健康风险。

2. **可用证据链**：
根据已有的结构化支持证据和路径，可以推断氨氮偏高的主要原因之一是过量投喂或残饵分解（[E1]、[E10]），而浊度增加或过滤效率低下也会加剧这一问题（[E8]、[E2]、[E6]）。含氮废物积累是氨氮偏高的标志性风险，处理建议包括减少投喂（[E7]）、清理残饵（[E4]）以及加重视滤系统的维护（[E2]、[E6]）。

3. **证据不足或 missing edges**：
虽然现有路径 [P2] 提供了较全面的支持，但在具体环境条件下投喂调整和系统优化之间的直接因果关系仍需更多现场数据验证。另外，氨氮升高与pH-温度的复杂交互作用尚处在候选验证阶段。

4. **投喂或干预上的谨慎建议**：
由于氨氮的升高和浊度增加可能联合形成不可忽视的蓄积风险，即便是鱼群暂未出现异常，仍需审慎采取措施，调整投喂，确保残饵不会进一步恶化水质，加强过滤系统的维护和清残力度。

5. **使用的证据编号**：
- 节点证据：[E1], [E3], [E10], [E8], [E2], [E6], [E4], [E7]
- 概括路径路径：[P2]

6. **证据边界与人工复核说明**：
现有证据只能说明氨氮偏高及浊度上升可能是由过量投喂、残饵分解或过滤效率低下共同造成，缺乏将这些因素与具体投喂－清残－过滤改进方案直接关联的实验证据。此外，水中氨氮与pH-温度的复杂交互作用还在需要文献复核的状态，其对具体操作的直接影响仍在探索。因此，在具体生产管理应用这些解释或建议前，应进一步结合更详细的实验数据和专家意见进行复核。

#### raw_alias_answer

1. **风险或问题理解**：
氨氮偏高通常提示水体中含氮废物积累，这不仅可能与过量投喂有关，也可能源自残饵的分解。同时，水质的浊度和过滤系统的表现也是不可忽视的因素。因此，在氨氮升高和残饵增加同时出现的情况下，需要从这三个方面综合考虑投喂策略、清残处理和过滤系统优化，以平衡营养供给和环境健康风险。

2. **可用证据链**：
根据已有的结构化支持证据和路径，可以推断氨氮偏高的主要原因之一是过量投喂或残饵分解（[E1]、[E10]），而浊度增加或过滤效率低下也会加剧这一问题（[E8]、[E2]、[E6]）。含氮废物积累是氨氮偏高的标志性风险，处理建议包括减少投喂（[E7]）、清理残饵（[E4]）以及加重视滤系统的维护（[E2]、[E6]）。

3. **证据不足或 missing edges**：
虽然现有路径 [P2] 提供了较全面的支持，但在具体环境条件下投喂调整和系统优化之间的直接因果关系仍需更多现场数据验证。另外，氨氮升高与pH-温度的复杂交互作用尚处在候选验证阶段。

4. **投喂或干预上的谨慎建议**：
由于氨氮的升高和浊度增加可能联合形成不可忽视的蓄积风险，即便是鱼群暂未出现异常，仍需审慎采取措施，调整投喂，确保残饵不会进一步恶化水质，加强过滤系统的维护和清残力度。

5. **使用的证据编号**：
- 节点证据：[E1], [E3], [E10], [E8], [E2], [E6], [E4], [E7]
- 概括路径路径：[P2]

6. **证据边界与人工复核说明**：
现有证据只能说明氨氮偏高及浊度上升可能是由过量投喂、残饵分解或过滤效率低下共同造成，缺乏将这些因素与具体投喂－清残－过滤改进方案直接关联的实验证据。此外，水中氨氮与pH-温度的复杂交互作用还在需要文献复核的状态，其对具体操作的直接影响仍在探索。因此，在具体生产管理应用这些解释或建议前，应进一步结合更详细的实验数据和专家意见进行复核。

#### canonical_answer

1. **风险或问题理解**：
氨氮偏高通常提示水体中含氮废物积累，这不仅可能与过量投喂有关，也可能源自残饵的分解。同时，水质的浊度和过滤系统的表现也是不可忽视的因素。因此，在氨氮升高和残饵增加同时出现的情况下，需要从这三个方面综合考虑投喂策略、清残处理和过滤系统优化，以平衡营养供给和环境健康风险。

2. **可用证据链**：
根据已有的结构化支持证据和路径，可以推断氨氮偏高的主要原因之一是过量投喂或残饵分解（TV3_009、TV3_011），而浊度增加或过滤效率低下也会加剧这一问题（TV3_062、TV3_063、TV3_064）。含氮废物积累是氨氮偏高的标志性风险，处理建议包括减少投喂（TV3_013）、清理残饵（TV3_018）以及加重视滤系统的维护（TV3_063、TV3_064）。

3. **证据不足或 missing edges**：
虽然现有路径 PV3_002 提供了较全面的支持，但在具体环境条件下投喂调整和系统优化之间的直接因果关系仍需更多现场数据验证。另外，氨氮升高与pH-温度的复杂交互作用尚处在候选验证阶段。

4. **投喂或干预上的谨慎建议**：
由于氨氮的升高和浊度增加可能联合形成不可忽视的蓄积风险，即便是鱼群暂未出现异常，仍需审慎采取措施，调整投喂，确保残饵不会进一步恶化水质，加强过滤系统的维护和清残力度。

5. **使用的证据编号**：
- 节点证据：TV3_009, TV3_010, TV3_011, TV3_062, TV3_063, TV3_064, TV3_018, TV3_013
- 概括路径路径：PV3_002

6. **证据边界与人工复核说明**：
现有证据只能说明氨氮偏高及浊度上升可能是由过量投喂、残饵分解或过滤效率低下共同造成，缺乏将这些因素与具体投喂－清残－过滤改进方案直接关联的实验证据。此外，水中氨氮与pH-温度的复杂交互作用还在需要文献复核的状态，其对具体操作的直接影响仍在探索。因此，在具体生产管理应用这些解释或建议前，应进一步结合更详细的实验数据和专家意见进行复核。

#### rendered_answer

1. **风险或问题理解**：
氨氮偏高通常提示水体中含氮废物积累，这不仅可能与过量投喂有关，也可能源自残饵的分解。同时，水质的浊度和过滤系统的表现也是不可忽视的因素。因此，在氨氮升高和残饵增加同时出现的情况下，需要从这三个方面综合考虑投喂策略、清残处理和过滤系统优化，以平衡营养供给和环境健康风险。

2. **可用证据链**：
根据已有的结构化支持证据和路径，可以推断氨氮偏高的主要原因之一是过量投喂或残饵分解（[E1]{TV3_009}、[E10]{TV3_011}），而浊度增加或过滤效率低下也会加剧这一问题（[E8]{TV3_062}、[E2]{TV3_063}、[E6]{TV3_064}）。含氮废物积累是氨氮偏高的标志性风险，处理建议包括减少投喂（[E7]{TV3_013}）、清理残饵（[E4]{TV3_018}）以及加重视滤系统的维护（[E2]{TV3_063}、[E6]{TV3_064}）。

3. **证据不足或 missing edges**：
虽然现有路径 [P2]{PV3_002} 提供了较全面的支持，但在具体环境条件下投喂调整和系统优化之间的直接因果关系仍需更多现场数据验证。另外，氨氮升高与pH-温度的复杂交互作用尚处在候选验证阶段。

4. **投喂或干预上的谨慎建议**：
由于氨氮的升高和浊度增加可能联合形成不可忽视的蓄积风险，即便是鱼群暂未出现异常，仍需审慎采取措施，调整投喂，确保残饵不会进一步恶化水质，加强过滤系统的维护和清残力度。

5. **使用的证据编号**：
- 节点证据：[E1]{TV3_009}, [E3]{TV3_010}, [E10]{TV3_011}, [E8]{TV3_062}, [E2]{TV3_063}, [E6]{TV3_064}, [E4]{TV3_018}, [E7]{TV3_013}
- 概括路径路径：[P2]{PV3_002}

6. **证据边界与人工复核说明**：
现有证据只能说明氨氮偏高及浊度上升可能是由过量投喂、残饵分解或过滤效率低下共同造成，缺乏将这些因素与具体投喂－清残－过滤改进方案直接关联的实验证据。此外，水中氨氮与pH-温度的复杂交互作用还在需要文献复核的状态，其对具体操作的直接影响仍在探索。因此，在具体生产管理应用这些解释或建议前，应进一步结合更详细的实验数据和专家意见进行复核。

### ID retry 后处理

- retry_on_invalid_ids：no
- max_id_retry：0

#### initial_answer

1. **风险或问题理解**：
氨氮偏高通常提示水体中含氮废物积累，这不仅可能与过量投喂有关，也可能源自残饵的分解。同时，水质的浊度和过滤系统的表现也是不可忽视的因素。因此，在氨氮升高和残饵增加同时出现的情况下，需要从这三个方面综合考虑投喂策略、清残处理和过滤系统优化，以平衡营养供给和环境健康风险。

2. **可用证据链**：
根据已有的结构化支持证据和路径，可以推断氨氮偏高的主要原因之一是过量投喂或残饵分解（[E1]、[E10]），而浊度增加或过滤效率低下也会加剧这一问题（[E8]、[E2]、[E6]）。含氮废物积累是氨氮偏高的标志性风险，处理建议包括减少投喂（[E7]）、清理残饵（[E4]）以及加重视滤系统的维护（[E2]、[E6]）。

3. **证据不足或 missing edges**：
虽然现有路径 [P2] 提供了较全面的支持，但在具体环境条件下投喂调整和系统优化之间的直接因果关系仍需更多现场数据验证。另外，氨氮升高与pH-温度的复杂交互作用尚处在候选验证阶段。

4. **投喂或干预上的谨慎建议**：
由于氨氮的升高和浊度增加可能联合形成不可忽视的蓄积风险，即便是鱼群暂未出现异常，仍需审慎采取措施，调整投喂，确保残饵不会进一步恶化水质，加强过滤系统的维护和清残力度。

5. **使用的证据编号**：
- 节点证据：[E1], [E3], [E10], [E8], [E2], [E6], [E4], [E7]
- 概括路径路径：[P2]

6. **证据边界与人工复核说明**：
现有证据只能说明氨氮偏高及浊度上升可能是由过量投喂、残饵分解或过滤效率低下共同造成，缺乏将这些因素与具体投喂－清残－过滤改进方案直接关联的实验证据。此外，水中氨氮与pH-温度的复杂交互作用还在需要文献复核的状态，其对具体操作的直接影响仍在探索。因此，在具体生产管理应用这些解释或建议前，应进一步结合更详细的实验数据和专家意见进行复核。

#### initial evidence ID 校验

- initial_answer_used_ids：PV3_002, TV3_009, TV3_010, TV3_011, TV3_013, TV3_018, TV3_062, TV3_063, TV3_064
- initial_invalid_used_ids：无
- initial_evidence_id_hallucination：no

- retry_attempts：0

#### final_answer

1. **风险或问题理解**：
氨氮偏高通常提示水体中含氮废物积累，这不仅可能与过量投喂有关，也可能源自残饵的分解。同时，水质的浊度和过滤系统的表现也是不可忽视的因素。因此，在氨氮升高和残饵增加同时出现的情况下，需要从这三个方面综合考虑投喂策略、清残处理和过滤系统优化，以平衡营养供给和环境健康风险。

2. **可用证据链**：
根据已有的结构化支持证据和路径，可以推断氨氮偏高的主要原因之一是过量投喂或残饵分解（[E1]、[E10]），而浊度增加或过滤效率低下也会加剧这一问题（[E8]、[E2]、[E6]）。含氮废物积累是氨氮偏高的标志性风险，处理建议包括减少投喂（[E7]）、清理残饵（[E4]）以及加重视滤系统的维护（[E2]、[E6]）。

3. **证据不足或 missing edges**：
虽然现有路径 [P2] 提供了较全面的支持，但在具体环境条件下投喂调整和系统优化之间的直接因果关系仍需更多现场数据验证。另外，氨氮升高与pH-温度的复杂交互作用尚处在候选验证阶段。

4. **投喂或干预上的谨慎建议**：
由于氨氮的升高和浊度增加可能联合形成不可忽视的蓄积风险，即便是鱼群暂未出现异常，仍需审慎采取措施，调整投喂，确保残饵不会进一步恶化水质，加强过滤系统的维护和清残力度。

5. **使用的证据编号**：
- 节点证据：[E1], [E3], [E10], [E8], [E2], [E6], [E4], [E7]
- 概括路径路径：[P2]

6. **证据边界与人工复核说明**：
现有证据只能说明氨氮偏高及浊度上升可能是由过量投喂、残饵分解或过滤效率低下共同造成，缺乏将这些因素与具体投喂－清残－过滤改进方案直接关联的实验证据。此外，水中氨氮与pH-温度的复杂交互作用还在需要文献复核的状态，其对具体操作的直接影响仍在探索。因此，在具体生产管理应用这些解释或建议前，应进一步结合更详细的实验数据和专家意见进行复核。

#### final evidence ID 校验

- final_answer_used_ids：PV3_002, TV3_009, TV3_010, TV3_011, TV3_013, TV3_018, TV3_062, TV3_063, TV3_064
- final_invalid_used_ids：无
- final_evidence_id_hallucination：no
- id_retry_status：not_requested

### evidence ID 校验

- answer_used_ids：PV3_002, TV3_009, TV3_010, TV3_011, TV3_013, TV3_018, TV3_062, TV3_063, TV3_064
- invalid_used_ids：无
- evidence_id_detected：yes
- evidence_id_hallucination：no

### Skeleton Template Audit

- skeleton_template_enabled：no
- skeleton_template_type：none
- skeleton_template_reason：skeleton_template_flag_disabled
- skeleton_selected_by：none
- skeleton_required_sections：无
- skeleton_banned_terms：无
- skeleton_evidence_id_slot_required：no
- skeleton_manual_review_slot_required：no

### Canonicalization / Safe Rewrite Audit

- canonicalization_enabled：no
- rewrite_attempted：no
- rewrite_eligibility_category：none
- rewrite_reason：canonicalization_disabled_or_out_of_scope
- rewrite_rules_applied：无
- answer_used_ids_before_rewrite：PV3_002, TV3_009, TV3_010, TV3_011, TV3_013, TV3_018, TV3_062, TV3_063, TV3_064
- answer_used_ids_after_rewrite：PV3_002, TV3_009, TV3_010, TV3_011, TV3_013, TV3_018, TV3_062, TV3_063, TV3_064
- invalid_used_ids_before_rewrite：无
- invalid_used_ids_after_rewrite：无
- evidence_id_hallucination_before_rewrite：no
- evidence_id_hallucination_after_rewrite：no
- semantic_risks_before_rewrite：无
- semantic_risks_after_rewrite：无
- primary_evidence_hit_before_rewrite：yes
- primary_evidence_hit_after_rewrite：yes
- rewrite_hard_stop_reason：无
- final_gate_status_after_rewrite：pass_or_manual_review

#### original_answer

1. **风险或问题理解**：
氨氮偏高通常提示水体中含氮废物积累，这不仅可能与过量投喂有关，也可能源自残饵的分解。同时，水质的浊度和过滤系统的表现也是不可忽视的因素。因此，在氨氮升高和残饵增加同时出现的情况下，需要从这三个方面综合考虑投喂策略、清残处理和过滤系统优化，以平衡营养供给和环境健康风险。

2. **可用证据链**：
根据已有的结构化支持证据和路径，可以推断氨氮偏高的主要原因之一是过量投喂或残饵分解（[E1]、[E10]），而浊度增加或过滤效率低下也会加剧这一问题（[E8]、[E2]、[E6]）。含氮废物积累是氨氮偏高的标志性风险，处理建议包括减少投喂（[E7]）、清理残饵（[E4]）以及加重视滤系统的维护（[E2]、[E6]）。

3. **证据不足或 missing edges**：
虽然现有路径 [P2] 提供了较全面的支持，但在具体环境条件下投喂调整和系统优化之间的直接因果关系仍需更多现场数据验证。另外，氨氮升高与pH-温度的复杂交互作用尚处在候选验证阶段。

4. **投喂或干预上的谨慎建议**：
由于氨氮的升高和浊度增加可能联合形成不可忽视的蓄积风险，即便是鱼群暂未出现异常，仍需审慎采取措施，调整投喂，确保残饵不会进一步恶化水质，加强过滤系统的维护和清残力度。

5. **使用的证据编号**：
- 节点证据：[E1], [E3], [E10], [E8], [E2], [E6], [E4], [E7]
- 概括路径路径：[P2]

6. **证据边界与人工复核说明**：
现有证据只能说明氨氮偏高及浊度上升可能是由过量投喂、残饵分解或过滤效率低下共同造成，缺乏将这些因素与具体投喂－清残－过滤改进方案直接关联的实验证据。此外，水中氨氮与pH-温度的复杂交互作用还在需要文献复核的状态，其对具体操作的直接影响仍在探索。因此，在具体生产管理应用这些解释或建议前，应进一步结合更详细的实验数据和专家意见进行复核。

#### rewritten_answer

无

### 非 evidence ID 风险检测提示

未检测到预设非证据编号风险提示
