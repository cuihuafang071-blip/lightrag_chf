# v3.1 experiment section tables from sanity25

## 1. sanity25 总体评分统计表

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

## 2. 代表样本表

| sample_id | representative_role | question_type | final_top_path | score | grade | status | observation | value_for_later_writeup |
|---|---|---|---|---:|---|---|---|---|
| QV3_002 | 内部语言泄漏修复与氨氮-残饵解释代表 | 水质异常解释 | `PV3_002` | 16 | A | pass | `PV3_006` 相邻主题边界和证据编号书写瑕疵观察 | 展示内部语言泄漏审查、最小 retry patch 和 targeted API rescore |
| QV3_004 | 真实低温回归样本 | 低温摄食与恢复投喂边界 | `PV3_004` | 15 | B | pass | needs_review / partial support 边界表达仍可更精细 | 展示 QV3_027 修复后真实低温题未被误伤 |
| QV3_014 | evidence traceability gate 正例 | evidence traceability / evidence boundary | `PV3_010` | 17 | A | pass | 需保留证据边界题不等同生产控制的边界 | 展示 traceability gate 对证据边界题的作用 |
| QV3_015 | 证据层级/证据边界代表 | evidence traceability / method explanation | 阶段记录中的 evidence-boundary 主路径 | 16 | A | pass | 避免将证据层级说明转为操作建议 | 展示直接证据、间接证据、needs_review 与人工复核边界 |
| QV3_026 | 高温低溶氧 topic hints 修复代表 | water_feeding_coupling | `PV3_001` | 16 | A | pass | 高温低氧专门 path 仍可补强 | 展示 topic hints 最小补充避免 `PV3_006` 误主导 |
| QV3_027 | topic focus 修复代表 | water_feeding_coupling | `PV3_008` | 15 | B | pass | 多因素归因中直接证据与背景证据层级仍需观察 | 展示从低温路径误主导修复到多因素归因 |
| QV3_021 | topic_hints 为空但可接受回答代表 | candidate observation | 阶段汇总未重新核验 top path | 15 | B | pass | topic_hints 为空但回答不空泛 | 展示 topic hints 缺失下仍可通过人工评分但需复核 |

## 3. 修复链路表

| issue | affected_sample | diagnosis | fix_or_check | validation | current_status | boundary |
| ----- | --------------- | --------- | ------------ | ---------- | -------------- | -------- |
| QV3_027 topic focus | QV3_027 | 非低温题被 `PV3_004` 低温路径主导 | topic focus review；topic hints minimal patch | targeted dry-run；targeted API check；manual rescore | 已转为 `PV3_008` 主导和多因素归因，15/18 pass | targeted 修复，不代表全量稳定 |
| QV3_002 internal language leakage | QV3_002 | final answer 曾出现 `allowed IDs` 内部语言 | leakage audit；internal language retry minimal patch | targeted dry-run；targeted API check；manual rescore | targeted final answer 已清洁，16/18 pass | retry 分支本轮未在真实泄漏回答中被实际触发 |
| QV3_026 topic hints | QV3_026 | gate 不触发后 `PV3_006` pH-温度-氨氮路径曾高排 | topic hints / retrieval review；高温低溶氧 topic hints minimal patch | targeted dry-run；sanity25 汇总观察 | 16/18 pass | 高温 + 低溶氧专门 path 仍可作为未来知识源补强方向 |
| QV3_014/QV3_015 traceability gate | QV3_014, QV3_015 | 证据追溯、证据边界和方法解释题容易受 topic-specific path 干扰 | traceability gate；question-15/targeted side-effect checks | manual scoring 更新；代表样本沉淀 | QV3_014 17/18 pass；QV3_015 16/18 pass | 当前 candidate set 下表现可接受，不代表完全解决 |
| QV3_004 low-temperature regression | QV3_004 | QV3_027 低温降权可能误伤真实低温题 | targeted dry-run/API check 中作为回归样本 | manual rescore | `PV3_004` 主路径保持，15/18 pass | 真实低温题稳定不代表所有低温题已覆盖 |
| QV3_021 topic_hints empty observation | QV3_021 | topic_hints 为空但回答不空泛 | manual scoring 保留观察 | updated issue analysis | 15/18 pass，非阻断观察 | 后续扩大样本前仍需关注 topic hints 缺失场景 |

## 4. 剩余观察点表

| sample_id_or_group | observation | blocking_or_not | note |
|---|---|---|---|
| QV3_002 | `PV3_006` 相邻主题边界和个别证据编号书写瑕疵 | not blocking | 不构成 evidence ID 越界或 internal language leakage 阻断 |
| QV3_027 | 多因素归因中直接证据与背景证据层级仍需观察 | not blocking | 已不再由低温路径主导 |
| QV3_004 | needs_review / partial support 边界表达仍可更精细 | not blocking | 真实低温主路径稳定 |
| QV3_021 | topic_hints 为空但回答不空泛 | not blocking | 继续作为人工观察点 |
| QV3_006/QV3_010/QV3_011 | boundary_weak | not blocking | 继续轻微观察 |
| QV3_007/QV3_013/QV3_016 | evidence/topic 观察项 | not blocking | 不构成当前阻断 |

## 5. 结论边界表

| boundary_item | statement |
|---|---|
| candidate set | sanity25 仍是 candidate set |
| official question bank | candidate TSV 不是正式 30 题题库 |
| API rerun | 本结果不是 sanity25 全量 API rerun |
| targeted coverage | targeted API 只覆盖 3 题 |
| retry branch | retry 分支没有在真实泄漏回答中被实际触发 |
| stability | 当前结果不能外推为 evidence-constrained path 已稳定 |
| final paper | 不能直接写入论文最终结论 |
| next expansion | 如进入 30 题，需要先做前置设计 |
