# v3.1 30q manual scoring preparation summary

## 1. 本轮目标

本轮只为 30q API 输出准备人工评分材料，包括评分空表、评分规则、重点观察样本清单和下一轮评分执行计划。

本轮不直接评分，不填写分数，不填写等级，不计算平均分、中位数、通过率或任何统计结论。

## 2. 输入文件

| file_type | path | use |
|---|---|---|
| API raw output | `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_api_after_dryrun_pass.md` | 提取 30 题样本顺序、题型、主类型和 answer_nonempty 状态。 |
| API run check report | `results_v3/final_min030_stage_result/v3_1_30q_api_run_check_after_dryrun_pass.md` | 提取结构检查结论和 manual scoring 观察重点。 |
| sanity25 scoring reference | `results_v3/final_min030_stage_result/v3_1_sanity25_api_manual_scoring_updated_after_targeted_fixes.md` | 只读参考既有人工评分材料风格。 |
| sanity25 issue reference | `results_v3/final_min030_stage_result/v3_1_sanity25_api_manual_scoring_issue_analysis_updated_after_targeted_fixes.md` | 只读参考 issue 类型和观察口径。 |

## 3. 是否运行 API / dry-run / runner

本轮未运行 API，未运行 dry-run，未运行 runner，未运行 full，未运行 state cases，未运行任何模型命令或实验命令。

本轮未读取、打印、复制或输出 `.env`，未输出 API key、base_url、token、secret 或任何敏感变量。

## 4. API run check 摘要

上一轮 API run check 已通过结构检查：

- 30/30 样本完整；
- `dry_run：否`；
- hold 原题未混入；
- `P30_NEW_02` 未混入；
- `P30_NEW_02R` 存在；
- final answers 非空；
- `final_invalid_used_ids` 均为无；
- `final_evidence_id_hallucination` 均为 no；
- retry 均未触发；
- 未发现 blocking internal language leakage；
- 未发现 blocking safety boundary issue；
- 未发现 API failure、空回答或格式阻断；
- 上一轮结论为 `可以进入 30q manual scoring preparation`。

保留的人工评分观察点包括 `QV3_030`、`P30_NEW_03`、`P30_NEW_05`、`QV3_011`、`QV3_021`、`QV3_008`、`QV3_027`、`P30_NEW_04`、`P30_NEW_02R` 和 `QV3_003`。

## 5. 30 题样本范围

本轮 manual scoring preparation 覆盖以下 30 个 API 输出样本，顺序与 API raw output 一致：

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

## 6. 当前不能做的事情

当前不能直接人工评分，不能填写任何单题分数，不能填写 grade，不能计算总分、平均分、中位数或通过率，不能判断 30 题实验最终通过。

当前不能运行 API、dry-run、runner 或 full，不能修改 TSV、runner、正式题库、triples 或 reasoning paths，不能补写或编造 evidence IDs。

当前不能进入 full，不能声称 evidence-constrained path 已稳定，不能写论文最终结论。

## 7. 当前结论

30q manual scoring 的准备材料已经形成。manual scoring 必须下一轮另起并明确授权后才能执行。

即使下一轮开始评分，也只能基于 API raw output 和本轮准备材料进行人工阅读评分；不能由本轮材料自动推出最终通过、full 资格或论文结论。
