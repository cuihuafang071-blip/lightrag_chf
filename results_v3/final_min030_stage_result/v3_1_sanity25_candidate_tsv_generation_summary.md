# v3.1 sanity25 candidate TSV generation summary

## 1. 本轮目标

本轮目标是基于正式 `QV3_001` 到 `QV3_015` 和 10 个 sanity-ready 候选题，生成独立的 25 题 candidate TSV，并生成样本 ID 列表与静态检查报告。

本轮不是实验运行，不是 dry-run，不是 API rerun，不是 25 题 sanity，不是 30 题 sanity，不是 full，也不是正式题库写入。

## 2. 输入文件

- `aquaculture_questions_v3.tsv`
- `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_screening_report.md`
- `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_downgrade_rewrite_proposal.md`
- `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_sanity_ready_subset.md`
- `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_question_bank_design.md`
- `v3_question_set_blueprint.md`

## 3. 输出文件

- `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- `results_v3/final_min030_stage_result/v3_1_sanity25_candidate_sample_ids.txt`
- `results_v3/final_min030_stage_result/v3_1_sanity25_candidate_tsv_generation_summary.md`
- `results_v3/final_min030_stage_result/v3_1_sanity25_candidate_tsv_static_check.md`

## 4. 是否运行实验

未运行任何实验。未运行 dry-run，未运行 API rerun，未运行 25 题 sanity，未运行 30 题 sanity，未运行 full，未运行 state cases。

## 5. 是否修改正式题库或知识源

未修改 `aquaculture_questions_v3.tsv`，未修改 triples，未修改 reasoning paths，未修改 runner，未修改任何 v2/v3/v3.1 知识源，未新增 promptfix。

## 6. candidate TSV 构成

| group | question_ids | count | source |
|---|---|---:|---|
| original formal questions | `QV3_001`-`QV3_015` | 15 | 从 `aquaculture_questions_v3.tsv` 原样复制 |
| revise_after_rewrite candidates | `QV3_016`, `QV3_024`, `QV3_027` | 3 | 使用 downgrade rewrite proposal 中的 revised 版本 |
| ready candidates | `QV3_019`, `QV3_021`, `QV3_022`, `QV3_023`, `QV3_025`, `QV3_026`, `QV3_030` | 7 | 使用候选设计稿中的 draft question、safety instruction 和 expected key points，并补充非 evidence-ID 的解释字段 |

## 7. revise 题降级改写应用情况

| question_id | downgrade_applied | revised_question |
|---|---|---|
| QV3_016 | yes | 鱼群仍有摄食意愿但溶解氧处于临界偏低状态时，为什么不能仅凭摄食意愿判断常规投喂是安全的？ |
| QV3_024 | yes | 增氧缓解低氧后，为什么仍不能把“可以恢复原投喂”作为直接结论？ |
| QV3_027 | yes | 摄食下降且残饵增加时，为什么不能直接把原因归结为单一投喂问题？ |

## 8. hold 题排除情况

| question_id | excluded | reason |
|---|---|---|
| QV3_017 | yes | pH 偏低与恢复投喂条件为 `pending`。 |
| QV3_018 | yes | 强氨氮和异常行为下的强管理建议需要直接来源。 |
| QV3_020 | yes | 亚硝酸盐投喂边界证据链不足。 |
| QV3_028 | yes | pH 偏高与氨毒性边界为 `pending`。 |
| QV3_029 | yes | 换水后恢复投喂边界和换水应激来源不足。 |

## 9. evidence ID 字段处理

新增 10 题的以下字段均保持为空：

- `required_triple_ids`
- `required_path_ids`
- `related_triple_ids`
- `related_path_ids`

这些字段为空是有意保留，用于避免伪造证据 ID。后续如果要运行任何 sanity 实验，必须先人工确认 runner 是否允许这些字段为空，以及是否需要正式 evidence ID 映射。

## 10. 当前结论边界

本轮只生成了独立 candidate TSV，不代表已经形成正式 25 题或 30 题题库，不代表可以直接运行 sanity25，不代表可以运行 30 题 sanity，也不代表 evidence-constrained path 或 traceability gate 已稳定。

## 11. 下一步建议

明确判断：`可以进入 sanity25 TSV 静态人工复核`

人工复核通过前，不建议运行任何 dry-run、API rerun 或 sanity 实验。
