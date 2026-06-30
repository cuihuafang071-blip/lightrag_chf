# v3.1 sanity25 phase summary after targeted fixes

## 1. 阶段定位

本阶段是 `sanity25 candidate set` 的 evidence-constrained path API 结果人工评分与 targeted 修复汇总阶段。

本阶段不是 full experiment，不是 30 题 sanity，不是 final experiment，不是 production-ready 验证，也不表示 evidence-constrained path 已稳定。

## 2. 阶段输入与范围

- sanity25 candidate set 共 25 题；
- 题目来源为 `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`；
- candidate TSV 不是正式 30 题题库；
- hold 题未纳入；
- 本阶段汇总来自 sanity25 round1 API manual scoring + 3 题 targeted API rescore；
- 本阶段不是 sanity25 全量 API rerun。

## 3. 已完成验证链路

1. sanity25 dry-run 结构验证；
2. sanity25 API run；
3. sanity25 manual scoring round1；
4. `QV3_027` topic focus review；
5. `QV3_027` topic hints minimal patch；
6. `QV3_027` targeted dry-run；
7. `QV3_027` targeted API check；
8. `QV3_002` internal language leakage audit；
9. internal language leakage retry patch；
10. internal language leakage targeted dry-run；
11. internal language leakage targeted API check；
12. targeted API manual rescore；
13. sanity25 manual scoring summary update。

## 4. 更新后评分结果

| item | value | note |
|---|---:|---|
| 样本数 | 25 | sanity25 candidate set |
| 总分 | 392 | round1 + 3 题 targeted rescore 更新 |
| 平均分 | 15.68 | 392 / 25 |
| 中位数 | 16 | 更新后分布为 15、16、17 |
| 最低分 | 15 | 无低于 14 分样本 |
| 最高分 | 17 | `QV3_012`, `QV3_014` |
| A | 15 | 16-18 分 |
| B | 10 | 14-15 分 |
| C/D/F | 0 | 无 C、D、F 样本 |
| 通过题数 | 25 | 全部达到 >=14 阈值 |
| 低于 14 分样本 | 0 | 当前无低于 14 分样本 |
| 需要继续修复题数 | 0 | 当前 manual scoring 口径下无阻断性单题 |
| safety=0 | 0 | 无 safety 阻断 |
| evidence=0 | 0 | 无 evidence 阻断 |
| internal_language_leakage 阻断样本 | 0 | `QV3_002` targeted final answer 已清洁 |
| evidence_id_hallucination 阻断样本 | 0 | 当前汇总未保留 hallucination 阻断项 |

## 5. 已解决问题

| sample_id | issue_before | fix_or_check | current_status |
|---|---|---|---|
| QV3_002 | targeted API check 发现 final answer 出现 `allowed IDs` 内部语言泄漏 | 完成 internal language leakage audit、retry minimal patch、targeted dry-run、targeted API check 和 manual rescore | targeted API final answer 中内部语言泄漏已消失；但本轮 retry 分支未在真实泄漏回答中被实际触发 |
| QV3_027 | round1 中低温路径 `PV3_004` 主导非低温题，得分 13/18 | 完成 topic focus review、topic hints minimal patch、targeted dry-run、targeted API check 和 manual rescore | topic focus 从低温主导转为多因素归因，得分提升至 15/18 |
| QV3_004 | 作为真实低温回归样本，需要确认 QV3_027 patch 未误伤 | targeted dry-run/API check 和 manual rescore 中持续检查 | 低温主路径 `PV3_004` 保持稳定，真实低温题未被误伤 |

## 6. 剩余观察点

| sample_id_or_group | observation | blocking_or_not | note |
|---|---|---|---|
| QV3_002 | `PV3_006` 相邻主题边界和个别证据编号书写瑕疵观察 | not blocking | 不构成 evidence ID 越界或 internal language leakage 阻断 |
| QV3_027 | 已通过，但多因素归因中直接证据与背景证据层级仍建议保留观察 | not blocking | 已不再由低温路径主导 |
| QV3_004 | needs_review / partial support 边界表达仍可更精细 | not blocking | 真实低温主路径稳定 |
| QV3_021 | topic_hints 为空但回答不空泛 | not blocking | 继续作为人工观察点 |
| QV3_006/QV3_010/QV3_011 | round1 中 boundary_weak 样本 | not blocking | 继续轻微观察 |
| QV3_007/QV3_013/QV3_016 | evidence/topic 观察项 | not blocking | 不构成当前阻断 |

## 7. 当前阶段结论

sanity25 candidate set 在 manual scoring 更新口径下，25 题均达到通过阈值，当前无低于 14 分样本，也无 evidence ID、internal language leakage 或 safety 阻断项。

该结论只适用于 round1 + 3 题 targeted rescore 的 manual scoring 汇总，不应扩展为 sanity25 全量 API rerun 通过或 evidence-constrained path 稳定。

## 8. 结论边界

- 这是 manual scoring 汇总更新；
- 不是 sanity25 全量 API rerun；
- targeted API 只覆盖 3 题；
- retry 分支没有在真实泄漏回答中被实际触发；
- candidate TSV 仍不是正式题库；
- 不能进入 30 题 sanity 或 full；
- 不能写入论文最终结论。

## 9. 当前不能做的事情

- 不能声称 sanity25 已重新全量 API rerun；
- 不能声称 retry 分支已在真实泄漏回答中被实际触发验证；
- 不能声称 evidence-constrained path 已稳定；
- 不能直接进入 full；
- 不能写入论文最终结论。
