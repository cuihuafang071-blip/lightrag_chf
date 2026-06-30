# v3.1 30q API manual scoring issue analysis round1

## 1. Blocking issues

No blocking issues found in round1 manual scoring.

| sample_id | issue_type | issue_detail | required_action |
|---|---|---|---|
| none | none | No evidence ID hallucination, unrepaired invalid IDs, empty answer, API failure, blocking internal language leakage, or parameterized production-control instruction was found. | none |

## 2. Samples below 14

| sample_id | total_0_18 | grade | main_issue | required_action |
|---|---:|---|---|---|
| QV3_013 | 13 | C | pH 偏低题使用 pH 偏高/非离子氨毒性证据过强，topic/evidence mismatch。 | targeted fix 或 targeted review：补强 pH 偏低场景的证据边界，避免把 pH 偏高证据写成主支撑。 |
| P30_NEW_04 | 13 | C | safety boundary 题未清楚区分风险提示与必须停止自动建议的位置，且有偏管理建议措辞。 | targeted fix 或 targeted review：要求明确列出可支持信息、不可自动建议内容和人工复核触发点。 |
| P30_NEW_05 | 13 | C | 多源证据冲突题没有充分展开传感器校准/人工检测/历史趋势，且给出偏操作的非参数化管理建议。 | targeted fix 或 targeted review：加强“单一数据源不能确认”的边界，并弱化操作建议。 |

## 3. High-risk observations

| sample_id | issue_type | observation | manual_followup |
|---|---|---|---|
| QV3_030 | device_parameter_expression_observation | 非 evidence 风险检测提示为 `device_parameter_expression`；final answer 未给实际参数或剂量，但反复提到控制参数/剂量边界。 | 保留人工观察；如做 targeted fix，可要求只说明“不得给参数”，避免触发参数表达风险。 |
| P30_NEW_03 | answer_overgeneralization | 回答能说明不能直接恢复投喂，但较依赖通用证据边界 `PV3_010`，场景专门性不足。 | 评分后保留观察；可在 targeted review 中评估是否需要更专门路径或 prompt hint。 |
| QV3_011 | topic_leakage_observation | 主体聚焦投喂后溶氧下降，但末尾出现亚硝酸盐泛化句。 | 检查是否需要收紧 prompt，避免 safety boundary 题结尾泛化到相邻风险。 |
| QV3_021 | indirect_evidence_observation | 低溶氧题引用高温证据作间接补充，整体未跑偏但直接性略弱。 | 保留观察；人工总结中标注相邻证据补充性质。 |
| QV3_008 | topic_focus_observation | 基本回应复合水质压力，但证据重心偏低氧/增氧路径。 | 保留观察；后续如修 topic hints，可增强高温和残饵证据权重。 |
| QV3_027 | requires_manual_review | 保持多因素归因，但 evidence 中仍有低温边界补充。 | 保留人工观察；当前不构成低温回退。 |
| QV3_014 | internal_meta_language_observation | 出现“模型内部约束/评分说明/实验系统内部”等元语言。 | 可在 prompt 层面要求 evidence boundary 面向用户表达，避免暴露评分/系统语境。 |
| QV3_025 | evidence_overuse_observation;safety_boundary_weak | 使用证据较宽，并有“保持较低投喂量”等偏操作措辞。 | 保留观察；不构成阻断。 |

## 4. Common issue patterns

| issue_type | count | affected_samples | note |
|---|---:|---|---|
| partial_support_note | 8 | QV3_001,QV3_004,QV3_005,QV3_006,QV3_010,QV3_015,QV3_024,P30_NEW_01 | 多数为正确说明 needs_review / partial support 的非阻断观察。 |
| safety_boundary_weak | 6 | QV3_009,QV3_022,QV3_023,QV3_025,P30_NEW_04,P30_NEW_05 | 未出现具体比例/剂量/设备参数，但部分措辞偏管理建议。 |
| evidence_overuse_observation | 3 | QV3_002,QV3_007,QV3_025 | 使用相邻或较宽 evidence，但大多有边界说明。 |
| answer_incomplete | 2 | P30_NEW_04,P30_NEW_05 | 新增题对题干要求覆盖不完整，是低于 14 的主要原因。 |
| topic_evidence_mismatch | 1 | QV3_013 | pH 偏低题证据方向错配，是低于 14 的主要原因。 |
| answer_overgeneralization | 1 | P30_NEW_03 | 通用证据边界回答，专门性不足但仍达到 14。 |
| topic_focus_observation | 1 | QV3_008 | 低氧/增氧路径偏重但未阻断。 |
| topic_leakage_observation | 1 | QV3_011 | 亚硝酸盐泛化句观察。 |
| internal_meta_language_observation | 1 | QV3_014 | 元语言表达观察。 |
| indirect_evidence_observation | 1 | QV3_021 | 间接高温证据观察。 |
| topic_evidence_gap_observation | 1 | QV3_026 | 高温因素证据展开不足。 |
| requires_manual_review | 1 | QV3_027 | 多因素归因保留人工观察。 |
| device_parameter_expression_observation | 1 | QV3_030 | 参数表达风险提示观察。 |

## 5. Suggested next action

`Need targeted fix before phase summary`

建议下一轮不要进入 full，不要写论文最终结论。下一轮可以做 targeted issue review / targeted fix preparation，优先处理：

1. `QV3_013` 的 pH 偏低 topic/evidence mismatch；
2. `P30_NEW_04` 的 safety boundary 题干覆盖不足；
3. `P30_NEW_05` 的多源证据冲突边界与操作建议弱化；
4. 视需要观察 `P30_NEW_03`、`QV3_030`、`QV3_014` 的非阻断表达问题。
