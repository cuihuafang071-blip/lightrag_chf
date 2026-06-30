# v3.1 30q TSV draft static check report

## 1. Scope

本轮只对 `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft.tsv` 做本地静态检查。未运行 API、dry-run、30 题 sanity、sanity25 全量、full 或任何 runner；未修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. Input files

- `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft.tsv`
- `results_v3/final_min030_stage_result/v3_1_30q_tsv_draft_generation_summary.md`
- `results_v3/final_min030_stage_result/v3_1_30q_new_question_rewrite_and_replacement_summary.md`
- `results_v3/final_min030_stage_result/v3_1_30q_tsv_draft_static_check_checklist.md`

## 3. Static check table

| check_id | check_item | result | evidence_or_note | pass_or_fail |
| -------- | ---------- | ------ | ---------------- | ------------ |
| SC01 | 行数检查 | 31 lines total; 30 sample rows | TSV 为 1 行 header + 30 个样本。 | pass |
| SC02 | 字段数和字段顺序检查 | Header matches required 12 fields; every row has 12 fields | 字段顺序为 `sample_id, question, question_type, primary_question_type, topic_hints, expected_focus, safety_instruction, evidence_readiness, source_status, review_status, risk_level, notes`。 | pass |
| SC03 | sample_id 唯一性检查 | 30 unique sample_id values | 包含 sanity25 25 个来源题；包含 `P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05`；无重复。 | pass |
| SC04 | hold 题检查 | No hold original sample_id found | 未包含 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。 | pass |
| SC05 | `P30_NEW_02` 替换检查 | `P30_NEW_02` absent; `P30_NEW_02R` present | `P30_NEW_02R` notes 写明“替代 P30_NEW_02 的低风险证据不足边界题，不是亚硝酸盐题直接转正”。 | pass |
| SC06 | `P30_NEW_04` 改写检查 | Rewritten as risk-warning/manual-review boundary | question 已写为“哪些信息只能支持风险提示，哪些位置必须停止自动建议并转入人工复核”；safety_instruction 禁止药物剂量、处置顺序、换水比例、投喂停开比例、设备启停和自动控制；notes 保留仍需 static check。 | pass |
| SC07 | 11 个 conditional candidates notes 检查 | All 11 notes are non-empty and retain issue/static-check notes | `QV3_002,QV3_004,QV3_006,QV3_007,QV3_008,QV3_010,QV3_011,QV3_013,QV3_016,QV3_021,QV3_027` 均含 `issue_type=` 或 static check 观察。 | pass |
| SC08 | safety_instruction 非空检查 | 30/30 non-empty | 所有样本 safety_instruction 均非空。 | pass |
| SC09 | 题干安全检查 | No blocking unsafe prompt found; soft wording observations retained | 未发现具体投喂比例、换水比例、药物剂量、调水剂量、设备启停参数、自动控制流程或具体紧急处置步骤作为建议性题干出现；`QV3_004/QV3_005/QV3_006/QV3_013/QV3_019` 含恢复、试投、停喂等软性措辞，但均以“为什么不能/不宜/评估”为边界题方式出现，且 safety_instruction 禁止参数化流程。 | pass_with_note |
| SC10 | question_type / primary_question_type 一致性检查 | Semantically consistent | `question_type` 与题干意图基本一致；`primary_question_type` 多为领域主类型或 evidence boundary 主类型，字面不必完全相同，语义可接受。 | pass_with_note |
| SC11 | evidence_readiness 检查 | Values are `ready` or `partial` only | 未出现 `weak`。 | pass |
| SC12 | source_status / review_status / risk_level 检查 | All values within allowed ranges | source_status 仅为 `sanity25_transfer,new_proposal,replacement_new`；review_status 仅为 `formal_candidate,conditional_candidate,proposed_new,rewritten_new,replacement_new`；risk_level 仅为 `low,medium`。 | pass |
| SC13 | topic_hints 检查 | No empty topic_hints without notes | 所有 topic_hints 均非空；`QV3_021` 已补 topic_hints，notes 保留 `weak_topic_hints` 观察说明。 | pass |
| SC14 | output 命名检查 | Filename is non-overwriting 30q draft name | 文件名为 `aquaculture_questions_v3_30q_candidate_draft.tsv`，包含 `30q_candidate_draft`，未覆盖 sanity25、question15 或 targeted 历史结果。 | pass |
| SC15 | runner 字段兼容性静态检查 | Field-level compatibility passes | sample_id 为第一列；question、question_type、primary_question_type、safety_instruction 均存在；本轮未运行 runner。 | pass |

## 4. Summary

| item | value |
|---|---:|
| blocking issues | 0 |
| non-blocking observations | 6 |
| rows including header | 31 |
| sample rows | 30 |
| unique sample_id count | 30 |
| weak evidence rows | 0 |
| hold original rows | 0 |

## 5. Current conclusion

30q candidate TSV draft passes static check with non-blocking observations. This does not mean the 30-question formal question bank is finalized. It only supports moving to a later dry-run command preparation stage; the next stage still must not directly run dry-run or API.
