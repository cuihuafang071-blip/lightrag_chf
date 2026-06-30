# v3.1 30q TSV draft generation summary

## 1. 本轮目标

本轮只做 30 题候选 TSV 草案编排。目标是基于上一轮静态复核和新增题纳入判定，生成 `aquaculture_questions_v3_30q_candidate_draft.tsv`，并记录新增题替换、改写和下一轮 static check 需求。

本轮不生成正式题库，不修改 `aquaculture_questions_v3.tsv`，不修改 sanity25 candidate TSV，不修改 runner、triples 或 reasoning paths。

## 2. 输入文件

本轮读取：

- `results_v3/final_min030_stage_result/v3_1_30q_candidate_static_review.md`
- `results_v3/final_min030_stage_result/v3_1_30q_new5_inclusion_decision.md`
- `results_v3/final_min030_stage_result/v3_1_30q_tsv_draft_readiness_decision.md`
- `results_v3/final_min030_stage_result/v3_1_30q_candidate_set_design_matrix.md`
- `results_v3/final_min030_stage_result/v3_1_30q_new5_question_design_proposal.md`
- `results_v3/final_min030_stage_result/v3_1_30q_sanity25_to_formal_candidate_review.md`
- `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`，仅用于读取前 25 题原题干和原 safety_instruction。

## 3. 是否运行 API / dry-run

| item | status | note |
|---|---|---|
| API | not_run | 未运行 API，也未生成 API 命令。 |
| dry-run | not_run | 未运行 dry-run，也未生成 dry-run 命令。 |
| 30 题 sanity | not_run | 未运行 30 题 sanity。 |
| sanity25 全量 | not_run | 未运行 sanity25 全量。 |
| full | not_run | 未运行 full。 |

## 4. 输出文件

| output_file | status | note |
|---|---|---|
| `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft.tsv` | created | 30 题候选 TSV 草案，不是正式题库。 |
| `results_v3/final_min030_stage_result/v3_1_30q_tsv_draft_generation_summary.md` | created | 本说明文件。 |
| `results_v3/final_min030_stage_result/v3_1_30q_new_question_rewrite_and_replacement_summary.md` | created | 新增题改写与替换说明。 |
| `results_v3/final_min030_stage_result/v3_1_30q_tsv_draft_static_check_checklist.md` | created | 下一轮 static check 清单。 |

## 5. TSV 草案构成

| group | count | note |
|---|---:|---|
| sanity25_transfer | 25 | 前 25 个 slot 使用 sanity25 25 题来源，sample_id 不变，核心题意不变。 |
| formal_candidate | 14 | 来自上一轮 `issue_type=none` 的 sanity25 formal candidates。 |
| conditional_candidate | 11 | 保留 notes 中的 issue_type、观察点和 required_static_action。 |
| new_proposal | 3 | `P30_NEW_01/P30_NEW_03/P30_NEW_05` 按上一轮纳入判定进入草案。 |
| rewritten_new | 1 | `P30_NEW_04` 已降风险改写后纳入候选。 |
| replacement_new | 1 | `P30_NEW_02R` 替代 weak/high 的原新增题方向。 |
| total_samples | 30 | TSV 草案包含 30 个样本，不含正式题库转正声明。 |

## 6. 新增题处理

| slot | id | action | note |
|---:|---|---|---|
| 26 | P30_NEW_01 | include_as_candidate | 保留 pH 异常与投喂恢复边界，evidence_readiness=partial，risk_level=medium。 |
| 27 | P30_NEW_02R | replacement_new | 替代 weak/high 的原亚硝酸盐方向，改为更低风险的一般水质异常证据不足边界题。 |
| 28 | P30_NEW_03 | include_as_candidate | 保留换水/水质恢复后的投喂恢复条件边界，禁止比例、时间表和自动恢复流程。 |
| 29 | P30_NEW_04 | rewritten_new | 已改写为风险提示、停止自动建议和人工复核边界题，降为 medium_if_rewritten 并保留 static check。 |
| 30 | P30_NEW_05 | include_as_candidate | 保留多源证据冲突解释边界，禁止转为设备校准流程或现场处置流程。 |

## 7. conditional candidates 处理

11 个 conditional candidates 均已在 TSV `notes` 中保留观察点或 required_static_action：

`QV3_002,QV3_004,QV3_006,QV3_007,QV3_008,QV3_010,QV3_011,QV3_013,QV3_016,QV3_021,QV3_027`

其中：

- `boundary_weak` 题保留 safety_instruction 强化或重写方向；
- `topic_leakage` 题保留 topic focus 静态核对方向；
- `evidence_overuse` 题保留直接证据、间接证据和 evidence readiness 核对方向；
- `weak_topic_hints` 题保留 topic hints 稳定性观察。

## 8. 当前不能做的事情

- 不能把本 TSV 草案写成正式题库；
- 不能运行 dry-run；
- 不能运行 API；
- 不能运行 30 题 sanity；
- 不能进入 full；
- 不能修改 runner、正式题库、triples 或 reasoning paths；
- 不能直接纳入 hold 原题；
- 不能写论文最终结论。

## 9. 当前结论

30q candidate TSV 草案已经形成。它只表示 30 题候选编排完成，不表示正式题库已确定。下一轮只能做 TSV 草案 static check，不能直接 dry-run，API 命令仍不能生成。
