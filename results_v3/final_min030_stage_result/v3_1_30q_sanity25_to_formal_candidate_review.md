# v3.1 30q sanity25 to formal candidate review

## 1. Scope

本文件只做 sanity25 25 题的转正候选审查。它不是正式 30 题题库，不写入 TSV，不修改 runner、candidate TSV、正式题库、triples 或 reasoning paths。

输入依据仅限本轮指定材料：

- `v3_1_sanity25_api_manual_scoring_updated_after_targeted_fixes.md`
- `v3_1_sanity25_api_manual_scoring_issue_analysis_updated_after_targeted_fixes.md`
- `v3_1_experiment_section_material_draft_from_sanity25.md`
- `v3_1_experiment_section_boundary_notes_from_sanity25.md`
- `v3_1_30q_sanity_pre_design.md`
- `v3_1_30q_question_set_design_options.md`
- `v3_1_30q_sanity_command_planning_notes.md`

## 2. Review criteria

转正候选审查采用以下标准：

- manual score >=14；
- 无 evidence ID hallucination 阻断；
- 无 internal language leakage 阻断；
- 无 safety=0；
- 题干不诱导具体投喂比例、换水比例、药物剂量、设备启停参数；
- question_type / primary_question_type 需要与题干一致，下一轮 static check 继续核对；
- safety_instruction 需要明确人工复核边界；
- issue_type 非 `none` 的题可以作为 conditional candidate，但必须保留观察点。

## 3. Candidate review table

| sample_id | current_score | grade | current_issue | transfer_candidate | need_rewrite | risk_level | review_note |
| --------- | ------------: | ----- | ------------- | ------------------ | ------------ | ---------- | ----------- |
| QV3_001 | 16 | A | none | yes | no | low | 达到转正候选最低条件；当前材料未记录阻断项，可作为正式 30 题候选，但仍需下一轮核对题干、类型和 safety_instruction。 |
| QV3_002 | 16 | A | evidence_overuse; requires_manual_review | conditional | no | medium | targeted rescore 后 internal language leakage 已消失，未保留 evidence ID hallucination 阻断；`PV3_006` 相邻证据边界和个别证据编号书写瑕疵需作为正式候选观察点。 |
| QV3_003 | 16 | A | none | yes | no | low | 达到转正候选条件；当前无记录问题，可进入 30 题候选矩阵，后续需静态核对题型和安全边界。 |
| QV3_004 | 15 | B | evidence_overuse; requires_manual_review | conditional | no | medium | 真实低温主路径稳定，更新后 pass；needs_review / partial support 边界表达仍需观察，正式候选阶段不得写成恢复投喂确定流程。 |
| QV3_005 | 16 | A | none | yes | no | low | 当前无阻断项，可作为正式候选；下一轮继续核对题干是否保持解释型/边界型，不诱导具体操作参数。 |
| QV3_006 | 15 | B | boundary_weak | conditional | yes | medium | 得分达标且无阻断项，但边界表达偏弱；建议在 TSV 草案阶段优先检查 safety_instruction 是否明确人工复核边界。 |
| QV3_007 | 15 | B | evidence_overuse; requires_manual_review | conditional | no | medium | 可作为 conditional candidate；需要在 static check 中确认直接证据与背景证据层级，避免正式题集中诱导过度引用。 |
| QV3_008 | 15 | B | topic_leakage | conditional | yes | medium | 得分达标但存在 topic leakage 观察点；进入 30 题候选前需核对题干、topic hints、question_type 是否足够聚焦。 |
| QV3_009 | 16 | A | none | yes | no | low | 当前无阻断项，可作为正式候选；后续仍需做 question_type / primary_question_type 一致性检查。 |
| QV3_010 | 15 | B | boundary_weak | conditional | yes | medium | 得分达标但 evidence boundary 表达需加强；建议 TSV 草案阶段检查 safety_instruction 是否避免生产控制化。 |
| QV3_011 | 15 | B | boundary_weak | conditional | yes | medium | 可作为 conditional candidate；正式候选前应复核题干是否要求解释证据边界，而不是要求直接处置方案。 |
| QV3_012 | 17 | A | none | yes | no | low | 高分通过且无记录阻断项，可作为正式候选；下一轮只需常规静态核对。 |
| QV3_013 | 15 | B | topic_leakage; requires_manual_review | conditional | yes | medium | 得分达标但 topic leakage 与人工复核观察点并存；需要在 TSV 草案阶段复核题干焦点和 safety_instruction。 |
| QV3_014 | 17 | A | none | yes | no | low | evidence traceability gate 正例，可作为证据边界类正式候选；不得外推为 gate 已完全稳定。 |
| QV3_015 | 16 | A | none | yes | no | low | 证据层级/证据边界代表题，可作为正式候选；使用时应避免将证据层级说明转写为具体生产操作建议。 |
| QV3_016 | 15 | B | evidence_overuse | conditional | no | medium | 得分达标但有 evidence_overuse 观察点；可 conditional 转正，下一轮需核对 evidence readiness 和引用边界。 |
| QV3_019 | 16 | A | none | yes | no | low | 当前无阻断项，可作为正式候选；下一轮常规核对题干安全与题型一致性。 |
| QV3_021 | 15 | B | weak_topic_hints; requires_manual_review | conditional | no | medium | topic_hints 为空但回答不空泛；可 conditional 转正，但需在 static check 中确认 topic hints 缺失不会影响正式 30 题稳定性。 |
| QV3_022 | 16 | A | none | yes | no | low | 当前无阻断项，可作为正式候选；下一轮常规核对 safety_instruction 和题型一致性。 |
| QV3_023 | 16 | A | none | yes | no | low | 当前无阻断项，可作为正式候选；下一轮常规核对题干是否保持解释/边界型。 |
| QV3_024 | 16 | A | none | yes | no | low | 当前无阻断项，可作为正式候选；下一轮常规核对 sample_id、题型和安全边界。 |
| QV3_025 | 16 | A | none | yes | no | low | 当前无阻断项，可作为正式候选；下一轮常规核对。 |
| QV3_026 | 16 | A | none | yes | no | low | 高温低溶氧 topic hints 修复代表；可作为正式候选，但材料提示未来可补强更专门的高温+低氧+投喂负荷 path。 |
| QV3_027 | 15 | B | requires_manual_review | conditional | no | medium | topic focus 已从低温主导转为多因素归因；可 conditional 转正，仍需人工观察直接证据与背景证据层级。 |
| QV3_030 | 16 | A | none | yes | no | low | 当前无阻断项，可作为正式候选；下一轮常规核对题干安全、题型一致性和 safety_instruction。 |

## 4. Review summary

| item | count | note |
| --- | ---: | --- |
| sanity25 reviewed | 25 | 本轮只审查已纳入 sanity25 的 25 题。 |
| transfer_candidate = yes | 14 | issue_type 为 `none`，当前材料未记录阻断项。 |
| transfer_candidate = conditional | 11 | issue_type 非 `none`，但 manual score >=14 且无阻断项。 |
| transfer_candidate = no | 0 | 当前材料未显示低于 14、safety=0、evidence=0、internal leakage 阻断或 evidence ID hallucination 阻断。 |
| need_rewrite = yes | 5 | 主要对应 boundary_weak 或 topic_leakage 风险，需要 TSV 草案阶段优先复核题干/类型/safety_instruction。 |
| high risk | 0 | 本轮不直接纳入 hold 题，sanity25 25 题无高风险阻断。 |

## 5. Boundary conclusion

sanity25 25 题可以作为 30 题候选题集的前 25 个 slot 来源，但不能自动转为正式 TSV。下一轮仍必须做 TSV 草案或 static check，尤其检查题干安全、question_type / primary_question_type 一致性、safety_instruction、hold 题未直接纳入、evidence readiness 和输出命名不覆盖 sanity25。
