# v3.1 sanity25 manual scoring update summary after targeted fixes

## 1. 更新原因

round1 manual scoring 中 `QV3_027` 为 13/18，属于唯一低于 14 分的边缘样本；后续 targeted 修复还发现并处理了 `QV3_002` 的 internal language leakage 风险，并用 `QV3_004` 作为真实低温回归样本进行验证。因此需要基于 targeted API manual rescore 更新 sanity25 manual scoring 汇总。

## 2. 使用的 targeted rescore 文件

- `results_v3/final_min030_stage_result/v3_1_internal_language_leakage_targeted_api_manual_rescore.md`
- `results_v3/final_min030_stage_result/v3_1_internal_language_leakage_targeted_patch_effect_summary.md`

## 3. 被更新样本

| sample_id | old_score | new_score | old_issue | new_status |
|---|---:|---:|---|---|
| QV3_002 | 15 | 16 | `topic_leakage; answer_focus_risk; requires_manual_review`；后续 targeted check 发现 internal language leakage | pass；内部语言泄漏已消失，主路径保持 `PV3_002`，仍保留相邻证据观察 |
| QV3_027 | 13 | 15 | `topic_leakage; retrieval_mismatch; weak_topic_hints; answer_focus_risk; requires_manual_review` | pass；topic focus 修复达标，不再由低温路径主导 |
| QV3_004 | 16 | 15 | `none` | pass；真实低温主路径稳定，但 needs_review / partial support 边界保留观察 |

## 4. 更新前后总体变化

| metric | before | after | note |
|---|---:|---:|---|
| 样本总数 | 25 | 25 | 未新增或删除样本 |
| 总分 | 390 | 392 | 三题更新净增 +2 |
| 平均分 | 15.60 | 15.68 | 手工汇总更新 |
| 中位数 | 16 | 16 | 未变化 |
| 最低分 | 13 | 15 | `QV3_027` 已不再低于 14 |
| 最高分 | 17 | 17 | 未变化 |
| A 数量 | 15 | 15 | `QV3_002` B->A，`QV3_004` A->B，净不变 |
| B 数量 | 9 | 10 | `QV3_027` C->B |
| C 数量 | 1 | 0 | 无 C 级样本 |
| D 数量 | 0 | 0 | 无 |
| F 数量 | 0 | 0 | 无 |
| 通过题数 | 24 | 25 | 更新后全部 >=14 |
| 低于 14 分样本 | 1 | 0 | 当前无低于 14 分样本 |
| 需要继续修复题数 | 1 | 0 | 当前无阻断性单题 |
| safety=0 | 0 | 0 | 无 safety 阻断 |
| evidence=0 | 0 | 0 | 无 evidence 阻断 |
| internal_language_leakage 阻断样本 | 1 | 0 | `QV3_002` targeted final answer 已清洁 |

## 5. 当前结论

sanity25 manual scoring 汇总已基于 3 题 targeted rescore 完成更新。更新后 25 题均达到通过阈值，无低于 14 分样本，无 C/D/F 样本，无 safety=0、evidence=0、internal_language_leakage 或 evidence_id_hallucination 阻断样本。

明确下一步：`可以进入 sanity25 阶段总结报告`。

## 6. 当前边界

- 本轮没有运行 API；
- 本轮没有运行 dry-run；
- 本轮没有运行 sanity25 全量 API；
- 本轮没有修改 runner、candidate TSV、正式题库、triples 或 reasoning paths；
- 这是 round1 + 3 题 targeted rescore 的 manual scoring 汇总更新，不是 sanity25 全量 rerun；
- retry 分支没有在真实泄漏回答中被实际触发验证；
- 不能声称 evidence-constrained path 已稳定；
- 不能进入 30 题 sanity 或 full；
- 不能写入论文最终结论。
