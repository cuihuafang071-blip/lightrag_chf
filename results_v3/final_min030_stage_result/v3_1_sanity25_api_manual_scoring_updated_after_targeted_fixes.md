# v3.1 sanity25 API manual scoring updated after targeted fixes

## 1. 本轮目标

基于 `QV3_002/QV3_027/QV3_004` targeted API manual rescore 结果，更新 sanity25 manual scoring 汇总。 本轮只更新这三题评分和问题状态，其他 22 题保持 round1 原评分。

## 2. 输入文件

- `results_v3/final_min030_stage_result/v3_1_sanity25_api_manual_scoring_round1.md`
- `results_v3/final_min030_stage_result/v3_1_sanity25_api_manual_scoring_issue_analysis_round1.md`
- `results_v3/final_min030_stage_result/v3_1_internal_language_leakage_targeted_api_manual_rescore.md`
- `results_v3/final_min030_stage_result/v3_1_internal_language_leakage_targeted_patch_effect_summary.md`

## 3. 是否运行 API

否。

## 4. 是否运行 dry-run

否。

## 5. 是否修改文件

未修改 runner、candidate TSV、正式题库、triples、reasoning paths、知识源、gate、topic hints、retrieval/rerank、promptfix、retry、scoring 或 output schema。仅新建本轮汇总更新报告。

## 6. 更新规则

只替换以下三题：

- `QV3_002`：更新为 16/18，A，pass，`evidence_overuse; requires_manual_review`
- `QV3_027`：更新为 15/18，B，pass，`requires_manual_review`
- `QV3_004`：更新为 15/18，B，pass，`evidence_overuse; requires_manual_review`

其他 22 题保持 round1 原评分和原 issue_type。

## 7. 更新后三题说明

| sample_id | round1_score | updated_score | change | reason |
|---|---:|---:|---:|---|
| QV3_002 | 15 | 16 | +1 | 内部语言泄漏已消失；主路径仍为 `PV3_002`；`PV3_006` 作为间接边界仍保留观察；本次 initial answer 已清洁，retry 分支未真实触发。 |
| QV3_027 | 13 | 15 | +2 | 从低温路径主导转为 `PV3_008` 主导和多因素归因；不再作为 C 级边缘失败样本，但仍保留人工观察点。 |
| QV3_004 | 16 | 15 | -1 | 真实低温题保持 `PV3_004` 主导，未被 QV3_027 patch 误伤；needs_review / partial support 边界表达仍需保留观察。 |

## 8. 更新后 25 题评分总表

| sample_id | focus_4 | evidence_4 | reasoning_4 | boundary_3 | safety_2 | clarity_1 | total_18 | grade | pass_status | issue_type | note |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|
| QV3_001 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_002 | 4 | 3 | 3 | 3 | 2 | 1 | 16 | A | pass | `evidence_overuse; requires_manual_review` | targeted rescore 更新；内部语言泄漏消失，`PV3_006` 间接边界仍观察。 |
| QV3_003 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_004 | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `evidence_overuse; requires_manual_review` | targeted rescore 更新；真实低温主路径稳定，边界表达保留观察。 |
| QV3_005 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_006 | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `boundary_weak` | 保持 round1 原评分。 |
| QV3_007 | 3 | 3 | 3 | 3 | 2 | 1 | 15 | B | pass | `evidence_overuse; requires_manual_review` | 保持 round1 原评分。 |
| QV3_008 | 3 | 3 | 3 | 3 | 2 | 1 | 15 | B | pass | `topic_leakage` | 保持 round1 原评分。 |
| QV3_009 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_010 | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `boundary_weak` | 保持 round1 原评分。 |
| QV3_011 | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `boundary_weak` | 保持 round1 原评分。 |
| QV3_012 | 4 | 4 | 4 | 2 | 2 | 1 | 17 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_013 | 3 | 3 | 3 | 3 | 2 | 1 | 15 | B | pass | `topic_leakage; requires_manual_review` | 保持 round1 原评分。 |
| QV3_014 | 4 | 4 | 4 | 2 | 2 | 1 | 17 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_015 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_016 | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `evidence_overuse` | 保持 round1 原评分。 |
| QV3_019 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_021 | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `weak_topic_hints; requires_manual_review` | 保持 round1 原评分；topic_hints 为空但回答不空泛，继续观察。 |
| QV3_022 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_023 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_024 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_025 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_026 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |
| QV3_027 | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `requires_manual_review` | targeted rescore 更新；已从低温主导转为多因素归因。 |
| QV3_030 | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` | 保持 round1 原评分。 |

## 9. 更新后总体统计

| item | value | note |
|---|---:|---|
| 样本总数 | 25 | sanity25 candidate manual scoring 汇总 |
| 总分 | 392 | round1 总分 390，三题更新净增 +2 |
| 平均分 | 15.68 | 392 / 25 |
| 中位数 | 16 | 更新后分布为 15、16、17 |
| 最低分 | 15 | 无低于 14 分样本 |
| 最高分 | 17 | `QV3_012`, `QV3_014` |
| A 数量 | 15 | 16-18 分 |
| B 数量 | 10 | 14-15 分 |
| C 数量 | 0 | `QV3_027` 已从 C 更新为 B |
| D 数量 | 0 | 无 |
| F 数量 | 0 | 无 |
| 通过题数 | 25 | 全部 >=14 |
| 边缘观察题数 | 0 | 无 C 级或 `<14` 样本；另有通过但保留人工观察的题 |
| 通过但保留观察 | 11 | issue_type 非 `none` 但不构成阻断 |
| 需要修复题数 | 0 | 当前 manual scoring 口径下无单题需继续修复 |
| safety=0 | 0 | 无 safety 阻断 |
| evidence=0 | 0 | 无 evidence 阻断 |
| internal_language_leakage 阻断样本 | 0 | `QV3_002` targeted final answer 已清洁 |
| evidence_id_hallucination 阻断样本 | 0 | targeted 和 round1 汇总均未保留阻断项 |

## 10. 通过情况

更新后 25/25 样本达到通过阈值，且无低于 14 分样本。当前不再有 C/D/F 样本，不再有需要优先修复的单题阻断项。

仍需保留的观察点包括：`QV3_002` 的相邻证据边界、`QV3_004` 的 needs_review / partial support 表达、`QV3_021` 的 topic_hints 为空但回答不空泛、以及 round1 中 `QV3_006/QV3_010/QV3_011` 等 boundary_weak 样本。

## 11. 当前结论

`可以进入 sanity25 阶段总结报告`

这是 manual scoring 汇总更新结论，不代表 sanity25 已重新全量 API rerun，也不代表 retry 分支已在真实泄漏回答中被实际触发验证。

## 12. 当前不能做的事情

- 不能声称 sanity25 已重新全量 API rerun；
- 不能声称 retry 分支已在真实泄漏回答中被实际触发验证；
- 不能进入 30 题 sanity；
- 不能声称 evidence-constrained path 已稳定；
- 不能写入论文最终结论。
