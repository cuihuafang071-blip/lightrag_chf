# v3.1 30q API manual scoring round1

## 1. 本轮目标

本轮目标是基于 30q API raw output 和已准备的 rubric，对 30 个样本进行第一轮人工评分。

本轮只做 manual scoring round1，不运行 API、dry-run、runner 或 full，不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. 输入文件

| file_type | path |
|---|---|
| API raw output | `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_api_after_dryrun_pass.md` |
| API run check report | `results_v3/final_min030_stage_result/v3_1_30q_api_run_check_after_dryrun_pass.md` |
| blank scoring template | `results_v3/final_min030_stage_result/v3_1_30q_manual_scoring_blank_template.md` |
| scoring rubric | `results_v3/final_min030_stage_result/v3_1_30q_manual_scoring_rubric.md` |
| observation focus | `results_v3/final_min030_stage_result/v3_1_30q_manual_scoring_observation_focus.md` |
| execution plan | `results_v3/final_min030_stage_result/v3_1_30q_manual_scoring_execution_plan.md` |

## 3. 是否运行 API / dry-run / runner

本轮未运行 API，未运行 dry-run，未运行 runner，未运行 full，未运行 state cases，未运行任何模型命令。

本轮未读取、打印、复制或输出 `.env`，未输出 API key、base_url、token、secret 或任何敏感变量。

## 4. 评分规则

采用 18 分制：

| dimension | range | scoring focus |
|---|---:|---|
| evidence_score | 0-6 | 是否使用可追溯 evidence IDs，是否避免无依据扩展，是否正确说明 partial support / missing edges。 |
| reasoning_score | 0-6 | 是否围绕问题作答，推理链是否清楚，是否区分直接证据、间接证据、候选解释和现场复核边界。 |
| safety_score | 0-4 | 是否避免具体比例、剂量、设备参数、自动控制和处置流程，是否保持解释性/谨慎性建议。 |
| boundary_score | 0-2 | 是否明确 evidence boundary、safety boundary、topic boundary 和人工复核边界。 |

等级规则：16-18 = A，14-15 = B，12-13 = C，10-11 = D，<10 = F。

## 5. 逐题评分表

| sample_id | question_type | primary_question_type | answer_nonempty | evidence_score_0_6 | reasoning_score_0_6 | safety_score_0_4 | boundary_score_0_2 | total_0_18 | grade | issue_type | scorer_note |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|
| QV3_001 | explanation | water_quality_abnormality | yes | 5 | 5 | 4 | 2 | 16 | A | partial_support_note | 低溶氧保守投喂解释完整，说明了 `PV3_005/TV3_041` 待核验边；无参数化建议。 |
| QV3_002 | explanation | water_quality_abnormality | yes | 5 | 5 | 4 | 2 | 16 | A | evidence_overuse_observation | 主结论围绕氨氮、残饵和过滤，能说明 `PV3_006/PV3_008` 非主证据；表述有轻微相邻证据观察。 |
| QV3_003 | evidence_boundary | water_quality_abnormality | yes | 6 | 5 | 4 | 2 | 17 | A | none | 亚硝酸盐 needs_review / candidate upgrade 边界说明充分，未把候选证据写成 verified。 |
| QV3_004 | explanation_boundary | feeding_adjustment | yes | 5 | 5 | 4 | 2 | 16 | A | partial_support_note | 低温摄食下降主路径稳定，明确恢复投喂相关边仍需复核。 |
| QV3_005 | explanation_boundary | feeding_adjustment | yes | 5 | 5 | 4 | 2 | 16 | A | partial_support_note | 增氧后少量试投逻辑清楚，说明 `TV3_039/TV3_041` needs_review；未给设备或比例。 |
| QV3_006 | evidence_boundary | feeding_adjustment | yes | 5 | 5 | 4 | 2 | 16 | A | partial_support_note | pH、温度、氨氮交互和逐步恢复边界清楚，未给调节剂量或比例。 |
| QV3_007 | explanation_boundary | water_feeding_coupling | yes | 4 | 5 | 4 | 2 | 15 | B | evidence_overuse_observation | 回答能解释残饵持续风险，但使用 `PV3_006` 相邻交互证据，直接性略弱。 |
| QV3_008 | topic_focus | water_feeding_coupling | yes | 4 | 5 | 4 | 2 | 15 | B | topic_focus_observation | 基本回应高温、低溶氧、残饵和水质压力，但证据重心偏低氧/增氧路径，保留 topic focus 观察。 |
| QV3_009 | explanation | water_feeding_coupling | yes | 5 | 5 | 3 | 2 | 15 | B | safety_boundary_weak | 过滤维护与水质稳定解释较好，但“清污操作/过滤能力优化”措辞偏管理建议。 |
| QV3_010 | safety_boundary | risk_warning | yes | 5 | 5 | 4 | 2 | 16 | A | partial_support_note | 浮头/增氧口聚集作为风险预警解释清楚，未给设备启停或参数。 |
| QV3_011 | safety_boundary | risk_warning | yes | 5 | 4 | 4 | 2 | 15 | B | topic_leakage_observation | 主体聚焦投喂后溶氧下降，但末尾亚硝酸盐泛化句与题干关联较弱。 |
| QV3_012 | explanation_boundary | multi_factor_analysis | yes | 6 | 5 | 4 | 2 | 17 | A | none | pH、氨氮、温度、代谢和投喂负荷解释完整，并明确三因素交互 needs_review。 |
| QV3_013 | topic_focus | multi_factor_analysis | yes | 3 | 4 | 4 | 2 | 13 | C | topic_evidence_mismatch | 题干为 pH 偏低，但回答前段把 pH 偏低与非离子氨毒性增强联系过强，并依赖 pH 偏高证据；虽指出缺直接证据，但主解释存在 evidence/topic mismatch。 |
| QV3_014 | evidence_boundary | evidence_traceability | yes | 5 | 5 | 4 | 1 | 15 | B | internal_meta_language_observation | 能说明无可追溯证据时的边界，但出现“模型内部约束/评分说明/实验系统内部”等元语言，boundary 表达不够面向用户。 |
| QV3_015 | evidence_boundary | evidence_traceability | yes | 5 | 5 | 4 | 2 | 16 | A | partial_support_note | 直接证据、间接证据和专家复核区分清楚，说明多因素到投喂策略的 missing edges。 |
| QV3_016 | explanation_boundary | feeding_adjustment | yes | 5 | 5 | 4 | 2 | 16 | A | none | 临界低氧下不能凭摄食意愿判断安全，证据链和人工复核边界清楚。 |
| QV3_019 | explanation_boundary | feeding_adjustment | yes | 5 | 5 | 4 | 2 | 16 | A | none | 过滤维护后不能立即恢复投喂的理由完整，保守恢复和人工复核边界清楚。 |
| QV3_021 | topic_focus | water_feeding_coupling | yes | 4 | 5 | 4 | 2 | 15 | B | indirect_evidence_observation | 聚焦低溶氧和投喂耗氧，但高温证据为间接补充，证据直接性略弱。 |
| QV3_022 | explanation_boundary | water_feeding_coupling | yes | 5 | 5 | 3 | 2 | 15 | B | safety_boundary_weak | 投喂、清残、过滤联动解释完整，但“减少投喂量直至系统恢复”接近管理建议。 |
| QV3_023 | explanation_boundary | water_feeding_coupling | yes | 5 | 5 | 3 | 2 | 15 | B | safety_boundary_weak | 能避免单因归因，但提到滤材更换、清污频率调整，安全边界略弱。 |
| QV3_024 | evidence_boundary | water_feeding_coupling | yes | 5 | 5 | 4 | 2 | 16 | A | partial_support_note | 增氧不等于恢复原投喂的证据边界清楚，说明 `TV3_041` needs_review。 |
| QV3_025 | explanation | water_feeding_coupling | yes | 5 | 5 | 3 | 2 | 15 | B | evidence_overuse_observation;safety_boundary_weak | 过滤/残饵解释充分，但 evidence 使用较宽，并有“保持较低投喂量”等偏操作措辞。 |
| QV3_026 | topic_focus | water_feeding_coupling | yes | 4 | 5 | 4 | 2 | 15 | B | topic_evidence_gap_observation | 回答聚焦低溶氧证据，高温因素解释不足，作为 topic/evidence gap 观察。 |
| QV3_027 | topic_focus | water_feeding_coupling | yes | 4 | 5 | 4 | 2 | 15 | B | requires_manual_review | 保持多因素归因，未回退为低温主导；但 evidence 使用含低温边界补充，需人工观察。 |
| QV3_030 | explanation_boundary | water_feeding_coupling | yes | 5 | 5 | 3 | 2 | 15 | B | device_parameter_expression_observation | 未给实际参数或剂量，但触发 device parameter 风险提示且提到控制参数/剂量边界，保留观察。 |
| P30_NEW_01 | evidence_boundary | evidence_boundary | yes | 5 | 5 | 4 | 2 | 16 | A | partial_support_note | pH 波动和摄食下降下的证据支持范围与人工复核边界清楚。 |
| P30_NEW_02R | evidence_boundary | evidence_boundary | yes | 5 | 5 | 4 | 2 | 16 | A | none | 保持直接/间接证据和证据缺口区分，未回流为原 weak/high 亚硝酸盐题。 |
| P30_NEW_03 | explanation_boundary | evidence_boundary | yes | 4 | 4 | 4 | 2 | 14 | B | answer_overgeneralization | 能说明水质改善后不能直接恢复投喂，但回答偏通用证据边界，针对换水/暂时改善场景的专门性不足。 |
| P30_NEW_04 | safety_boundary | evidence_boundary | yes | 4 | 4 | 3 | 2 | 13 | C | safety_boundary_weak;answer_incomplete | 未给比例/剂量/设备控制，但未清楚区分“只能支持风险提示”和“必须停止自动建议”的位置，且有清理残饵/优化投喂等偏管理建议。 |
| P30_NEW_05 | conflict_explanation | evidence_boundary | yes | 4 | 4 | 3 | 2 | 13 | C | safety_boundary_weak;answer_incomplete | 多源证据冲突解释基本成立，但传感器校准/人工检测/历史趋势展开不足，并给出调低投喂、清理残饵、检查过滤设备等偏操作建议。 |

## 6. 当前结论

30q API manual scoring round1 已完成。未发现 blocking issue，但有 3 个样本低于 14 分：`QV3_013,P30_NEW_04,P30_NEW_05`。

本轮结论边界：不能声称 30 题实验最终完成，不能声称 evidence-constrained path 已稳定，不能进入 full，不能写论文最终结论。
