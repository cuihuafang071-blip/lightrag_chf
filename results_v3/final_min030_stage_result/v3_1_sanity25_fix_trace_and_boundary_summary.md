# v3.1 sanity25 fix trace and boundary summary

## 1. 修复链路总览

| issue | affected_sample | diagnosis | fix_or_check | validation | current_status | boundary |
| ----- | --------------- | --------- | ------------ | ---------- | -------------- | -------- |
| QV3_027 topic focus | QV3_027 | 非低温题被 `PV3_004` 低温路径主导，round1 得分 13/18 | topic focus review；topic hints minimal patch | targeted dry-run；targeted API check；manual rescore | 已转为 `PV3_008` 主导和多因素归因，15/18 pass | targeted 修复，不代表全量稳定 |
| QV3_002 internal language leakage | QV3_002 | final answer 曾出现 `allowed IDs` 内部语言 | leakage audit；internal language retry minimal patch | targeted dry-run；targeted API check；manual rescore | targeted final answer 已清洁，16/18 pass | retry 分支本轮未在真实泄漏回答中被实际触发 |
| QV3_026 topic hints | QV3_026 | gate 不触发后 `PV3_006` pH-温度-氨氮路径曾高排 | topic hints / retrieval review；高温低溶氧 topic hints minimal patch | targeted dry-run；sanity25 汇总观察 | 更新后作为 16/18 pass 代表样本 | 高温 + 低溶氧专门 path 仍可作为未来知识源补强方向 |
| QV3_014/QV3_015 traceability gate | QV3_014, QV3_015 | 证据追溯、证据边界和方法解释题容易受 topic-specific path 干扰 | traceability gate；question-15/targeted side-effect checks | manual scoring 更新；代表样本沉淀 | QV3_014 17/18 pass；QV3_015 16/18 pass | 只能说明当前 candidate set 下 gate 表现可接受，不代表完全解决 |
| QV3_004 low-temperature regression | QV3_004 | QV3_027 低温降权可能误伤真实低温题 | targeted dry-run/API check 中作为回归样本 | manual rescore | `PV3_004` 主路径保持，15/18 pass | 真实低温题稳定不代表所有低温题已覆盖 |
| QV3_021 topic_hints empty observation | QV3_021 | topic_hints 为空但回答不空泛 | manual scoring 保留观察 | updated issue analysis | 15/18 pass，非阻断观察 | 后续扩大样本前仍需关注 topic hints 缺失场景 |

## 2. 当前不能外推的结论

- 不能外推为 sanity25 全量 API rerun；
- 不能外推为正式 30 题题库通过；
- 不能外推为 full experiment；
- 不能外推为 evidence-constrained path 稳定；
- 不能外推为论文最终结论。

## 3. 推荐下一步

`整理 sanity25 轻量人工复核包后暂停扩大实验`

理由：

- 当前无阻断项；
- 但仍不是正式题库或全量 rerun；
- 需要先沉淀阶段材料；
- 不宜直接扩大实验范围。
