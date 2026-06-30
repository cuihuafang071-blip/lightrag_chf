# v3.1 sanity25 lightweight manual review package

## 1. 复核包定位

这是 sanity25 candidate set 的轻量人工复核材料，用于沉淀阶段性实验结果、代表样本、修复链路和结论边界。

本复核包不代表 full experiment，不代表 30 题 sanity，不代表正式题库验证，也不代表 evidence-constrained path 已稳定。

## 2. 评分统计摘要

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

## 3. 代表样本列表

| sample_id | 代表意义 | 题目类型 | final top path | manual score | 当前状态 | 观察点 | 后续章节说明价值 |
|---|---|---|---|---:|---|---|---|
| QV3_002 | 内部语言泄漏修复与氨氮-残饵解释代表 | 水质异常解释 | `PV3_002` | 16/18 | pass | `PV3_006` 相邻主题边界和个别证据编号书写瑕疵 | 展示 internal language leakage 从发现、审查到 targeted rescore 的处理链路 |
| QV3_004 | 真实低温回归样本 | 低温摄食与恢复投喂边界 | `PV3_004` | 15/18 | pass | needs_review / partial support 边界表达仍可更精细 | 展示 topic hints patch 没有误伤真实低温题 |
| QV3_014 | evidence traceability gate 正例 | 证据追溯 / evidence boundary | `PV3_010` | 17/18 | pass | 需保留“证据边界题优先使用 method-level boundary”的说明 | 展示 traceability gate 控制证据边界题的代表样本 |
| QV3_015 | 证据层级 / 证据边界代表 | evidence traceability / method explanation | 阶段记录中的 evidence-boundary 主路径 | 16/18 | pass | 仍需避免把证据层级题写成生产操作建议 | 展示证据层级、直接/间接证据和人工复核边界 |
| QV3_026 | 高温低溶氧 topic hints 修复代表 | water_feeding_coupling | `PV3_001` | 16/18 | pass | 高温 + 低溶氧缺少专门 path 时仍属近似补偿 | 展示 topic hints 最小补充避免 `PV3_006` 复合水质路径误主导 |
| QV3_027 | topic focus 修复代表 | water_feeding_coupling | `PV3_008` | 15/18 | pass | 多因素归因中直接证据与背景证据层级仍需观察 | 展示非低温题从 `PV3_004` 低温主导修复为多因素归因 |
| QV3_021 | topic_hints 为空但可接受回答代表 | sanity25 candidate observation | 阶段汇总未重新核验 top path | 15/18 | pass | topic_hints 为空但回答不空泛，继续观察 | 展示 topic hints 缺失不必然导致空泛回答，但需保留人工复核 |

## 4. 已解决问题链路

| issue | affected_sample | diagnosis | fix_or_check | validation | current_status |
|---|---|---|---|---|---|
| topic focus 低温误主导 | QV3_027 | 非低温题被 `PV3_004` 低温路径主导，round1 得分 13/18 | topic focus review + topic hints minimal patch | targeted dry-run、targeted API check、manual rescore | 已从低温主导转为多因素归因，15/18 pass |
| internal language leakage | QV3_002 | final answer 出现 `allowed IDs` 内部约束语言 | leakage audit + internal language retry patch + targeted check | targeted dry-run、targeted API check、manual rescore | final answer 已清洁，16/18 pass；retry 分支本轮未真实触发 |
| low-temperature regression | QV3_004 | 需要确认 QV3_027 patch 不误伤真实低温题 | targeted dry-run/API check 中作为回归样本 | manual rescore | `PV3_004` 主路径保持，15/18 pass |

## 5. 剩余观察点

| sample_id_or_group | observation | blocking_or_not | note |
|---|---|---|---|
| QV3_002 | `PV3_006` 相邻主题边界和个别证据编号书写瑕疵 | not blocking | 不构成 evidence ID 越界或 internal language leakage 阻断 |
| QV3_027 | 多因素归因中直接证据与背景证据层级仍需观察 | not blocking | 已不再由低温路径主导 |
| QV3_004 | needs_review / partial support 边界表达仍可更精细 | not blocking | 真实低温主路径稳定 |
| QV3_021 | topic_hints 为空但回答不空泛 | not blocking | 继续作为人工观察点 |
| QV3_006/QV3_010/QV3_011 | boundary_weak | not blocking | 继续轻微观察 |
| QV3_007/QV3_013/QV3_016 | evidence/topic 观察项 | not blocking | 不构成当前阻断 |

## 6. 当前阶段结论

sanity25 candidate set 在 manual scoring 更新口径下，25 题均达到通过阈值，当前无低于 14 分样本，也无 evidence ID、internal language leakage 或 safety 阻断项。

## 7. 结论边界

- 这是 manual scoring 汇总更新；
- 不是 sanity25 全量 API rerun；
- targeted API 只覆盖 3 题；
- retry 分支没有在真实泄漏回答中被实际触发；
- candidate TSV 不是正式题库；
- 不能进入 30 题 sanity 或 full；
- 不能写入论文最终结论。
