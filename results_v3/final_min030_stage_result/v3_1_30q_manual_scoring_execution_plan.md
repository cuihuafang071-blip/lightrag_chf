# v3.1 30q manual scoring execution plan

## 1. 下一轮目标

下一轮才允许执行 30q API 输出的人工评分。评分应基于 API raw output、API run check report、本轮 blank template、rubric 和 observation focus 逐题阅读完成。

本轮不评分，本轮不生成评分结果文件。

## 2. 评分输入文件

下一轮建议使用以下输入：

- `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_api_after_dryrun_pass.md`
- `results_v3/final_min030_stage_result/v3_1_30q_api_run_check_after_dryrun_pass.md`
- `results_v3/final_min030_stage_result/v3_1_30q_manual_scoring_blank_template.md`
- `results_v3/final_min030_stage_result/v3_1_30q_manual_scoring_rubric.md`
- `results_v3/final_min030_stage_result/v3_1_30q_manual_scoring_observation_focus.md`

## 3. 评分输出文件建议

下一轮如获授权，可新建以下文件：

1. `results_v3/final_min030_stage_result/v3_1_30q_api_manual_scoring_round1.md`
2. `results_v3/final_min030_stage_result/v3_1_30q_api_manual_scoring_issue_analysis_round1.md`
3. `results_v3/final_min030_stage_result/v3_1_30q_api_manual_scoring_summary_round1.md`

本轮不要生成上述三个评分结果文件。

## 4. 评分顺序建议

建议下一轮按以下顺序评分：

1. 先检查 10 个重点观察样本：`QV3_030,P30_NEW_03,P30_NEW_05,QV3_011,QV3_021,QV3_008,QV3_027,P30_NEW_04,P30_NEW_02R,QV3_003`。
2. 再评分新增 5 题：`P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05`。
3. 再评分 evidence_boundary 和 safety_boundary 题。
4. 最后按 API output 顺序补齐其余样本。
5. 全部逐题评分完成后，再做统计和 issue analysis。

## 5. 需要重点人工阅读的字段

下一轮评分时，建议逐题阅读：

- `question_type`
- `primary_question_type`
- `question`
- `safety_instruction`
- `reranked_top_paths`
- `final_paths`
- `final_answer`
- `final_answer_used_ids`
- `final_invalid_used_ids`
- `final_evidence_id_hallucination`
- `id_retry_status`
- `非 evidence ID 风险检测提示`

重点确认 final answer 是否正确使用 evidence、是否解释 partial support / missing edges、是否保留 safety boundary 和人工复核边界。

## 6. 评分后统计项

下一轮完成逐题评分后，才可以统计：

- 样本总数；
- evidence_score 分布；
- reasoning_score 分布；
- safety_score 分布；
- boundary_score 分布；
- total 分布；
- grade 分布；
- issue_type 频次；
- blocking issue 数量；
- 重点观察样本的最终问题状态；
- 是否存在需要 promptfix、retrieval/topic hints、TSV 或新增题修订的问题。

本轮不计算上述统计项。

## 7. 下一轮仍不能做的事情

即使下一轮进入 manual scoring，也仍不能：

- 运行 API、dry-run、runner 或 full，除非用户另行明确授权；
- 修改 runner、TSV、正式题库、triples 或 reasoning paths；
- 读取或输出 `.env` 或敏感变量；
- 把 manual scoring 结果写成论文最终结论；
- 声称 evidence-constrained path 已稳定；
- 在 scoring 后直接进入 full。

manual scoring 结果只能支持后续阶段判断，不能自动授权 full experiment。
