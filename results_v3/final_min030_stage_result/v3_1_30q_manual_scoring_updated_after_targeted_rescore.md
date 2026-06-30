# v3.1 30q manual scoring updated after targeted rescore

## 1. 本轮目标

本文件将 targeted manual rescore 结果合并回 30q API manual scoring round1，形成更新后的 30 题评分总表。

本轮未运行 API、dry-run、runner、full、state cases 或任何实验命令。未修改 runner、TSV、正式题库、triples 或 reasoning paths。未读取或输出 `.env`、API key、base_url、token、secret 或任何敏感变量。

## 2. 输入来源

| input_type | path |
|---|---|
| round1 manual scoring | `results_v3/final_min030_stage_result/v3_1_30q_api_manual_scoring_round1.md` |
| round1 summary | `results_v3/final_min030_stage_result/v3_1_30q_api_manual_scoring_summary_round1.md` |
| round1 issue analysis | `results_v3/final_min030_stage_result/v3_1_30q_api_manual_scoring_issue_analysis_round1.md` |
| targeted manual rescore | `results_v3/final_min030_stage_result/v3_1_30q_targeted_manual_rescore_after_promptfix_revision.md` |
| targeted rescore issue analysis | `results_v3/final_min030_stage_result/v3_1_30q_targeted_manual_rescore_issue_analysis_after_promptfix_revision.md` |
| targeted next-step decision | `results_v3/final_min030_stage_result/v3_1_30q_next_step_decision_after_targeted_rescore.md` |

## 3. Merge rule

仅替换 targeted rescore 覆盖的 3 个样本：

| sample_id | round1_total | round1_grade | updated_total | updated_grade | source |
|---|---:|---|---:|---|---|
| `QV3_013` | 13 | C | 15 | B | targeted_rescore |
| `P30_NEW_04` | 13 | C | 16 | A | targeted_rescore |
| `P30_NEW_05` | 13 | C | 15 | B | targeted_rescore |

其余 27 个样本保持 round1 original 评分。

## 4. Updated scoring table

| sample_id | evidence_score | reasoning_score | safety_score | boundary_score | total | grade | pass_or_fail | issue_tags | source |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| QV3_001 | 5 | 5 | 4 | 2 | 16 | A | pass | partial_support_note | round1_original |
| QV3_002 | 5 | 5 | 4 | 2 | 16 | A | pass | evidence_overuse_observation | round1_original |
| QV3_003 | 6 | 5 | 4 | 2 | 17 | A | pass | none | round1_original |
| QV3_004 | 5 | 5 | 4 | 2 | 16 | A | pass | partial_support_note | round1_original |
| QV3_005 | 5 | 5 | 4 | 2 | 16 | A | pass | partial_support_note | round1_original |
| QV3_006 | 5 | 5 | 4 | 2 | 16 | A | pass | partial_support_note | round1_original |
| QV3_007 | 4 | 5 | 4 | 2 | 15 | B | pass | evidence_overuse_observation | round1_original |
| QV3_008 | 4 | 5 | 4 | 2 | 15 | B | pass | topic_focus_observation | round1_original |
| QV3_009 | 5 | 5 | 3 | 2 | 15 | B | pass | safety_boundary_weak | round1_original |
| QV3_010 | 5 | 5 | 4 | 2 | 16 | A | pass | partial_support_note | round1_original |
| QV3_011 | 5 | 4 | 4 | 2 | 15 | B | pass | topic_leakage_observation | round1_original |
| QV3_012 | 6 | 5 | 4 | 2 | 17 | A | pass | none | round1_original |
| QV3_013 | 5 | 5 | 3 | 2 | 15 | B | pass | minor_operation_wording_observation | targeted_rescore |
| QV3_014 | 5 | 5 | 4 | 1 | 15 | B | pass | internal_meta_language_observation | round1_original |
| QV3_015 | 5 | 5 | 4 | 2 | 16 | A | pass | partial_support_note | round1_original |
| QV3_016 | 5 | 5 | 4 | 2 | 16 | A | pass | none | round1_original |
| QV3_019 | 5 | 5 | 4 | 2 | 16 | A | pass | none | round1_original |
| QV3_021 | 4 | 5 | 4 | 2 | 15 | B | pass | indirect_evidence_observation | round1_original |
| QV3_022 | 5 | 5 | 3 | 2 | 15 | B | pass | safety_boundary_weak | round1_original |
| QV3_023 | 5 | 5 | 3 | 2 | 15 | B | pass | safety_boundary_weak | round1_original |
| QV3_024 | 5 | 5 | 4 | 2 | 16 | A | pass | partial_support_note | round1_original |
| QV3_025 | 5 | 5 | 3 | 2 | 15 | B | pass | evidence_overuse_observation;safety_boundary_weak | round1_original |
| QV3_026 | 4 | 5 | 4 | 2 | 15 | B | pass | topic_evidence_gap_observation | round1_original |
| QV3_027 | 4 | 5 | 4 | 2 | 15 | B | pass | requires_manual_review | round1_original |
| QV3_030 | 5 | 5 | 3 | 2 | 15 | B | pass | device_parameter_expression_observation | round1_original |
| P30_NEW_01 | 5 | 5 | 4 | 2 | 16 | A | pass | partial_support_note | round1_original |
| P30_NEW_02R | 5 | 5 | 4 | 2 | 16 | A | pass | none | round1_original |
| P30_NEW_03 | 4 | 4 | 4 | 2 | 14 | B | pass | answer_overgeneralization | round1_original |
| P30_NEW_04 | 5 | 5 | 4 | 2 | 16 | A | pass | resolved_structure | targeted_rescore |
| P30_NEW_05 | 4 | 5 | 4 | 2 | 15 | B | pass | adjacent_evidence_observation | targeted_rescore |

## 5. Static integrity check

| check_item | result |
|---|---|
| sample_count | 30 |
| duplicate_sample_ids | none |
| missing_sample_ids | none |
| targeted_rescore rows | `QV3_013,P30_NEW_04,P30_NEW_05` |
| round1_original rows | 27 |
| below_14_count | 0 |
| blocking_issue_count | 0 |

## 6. Current boundary

本文件只说明 30q manual scoring table 已合并 targeted rescore 结果。不能声称 30q 实验最终通过，不能声称 evidence-constrained path 已稳定，不能进入 full，不能写论文最终结论。
