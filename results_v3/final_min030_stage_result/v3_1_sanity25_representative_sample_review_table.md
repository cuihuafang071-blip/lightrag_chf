# v3.1 sanity25 representative sample review table

## 1. 表格用途

本表用于沉淀 sanity25 candidate set 的代表样本，服务于后续阶段汇报、实验章节材料整理和 30 题前置设计。表格中的结论来自 manual scoring 汇总更新和 targeted 修复链路，不代表 sanity25 全量 API rerun。

## 2. 代表样本总表

| sample_id | representative_role | question_type | final_top_path | score | grade | status | observation | value_for_later_writeup |
|---|---|---|---|---:|---|---|---|---|
| QV3_002 | 内部语言泄漏修复与氨氮-残饵解释代表 | 水质异常解释 | `PV3_002` | 16 | A | pass | `PV3_006` 相邻主题边界和证据编号书写瑕疵观察 | 展示内部语言泄漏审查、最小 retry patch 和 targeted API rescore 的处理链路 |
| QV3_004 | 真实低温回归样本 | 低温摄食与恢复投喂边界 | `PV3_004` | 15 | B | pass | needs_review / partial support 边界表达仍可更精细 | 展示修复 QV3_027 后真实低温题未被误伤 |
| QV3_014 | evidence traceability gate 正例 | evidence traceability / evidence boundary | `PV3_010` | 17 | A | pass | 需保留证据边界题不等同生产控制的边界 | 展示 traceability gate 对证据边界题的正向作用 |
| QV3_015 | 证据层级/证据边界代表 | evidence traceability / method explanation | 阶段记录中的 evidence-boundary 主路径 | 16 | A | pass | 需避免把证据层级说明转为操作建议 | 展示直接证据、间接证据、needs_review 与人工复核边界 |
| QV3_026 | 高温低溶氧 topic hints 修复代表 | water_feeding_coupling | `PV3_001` | 16 | A | pass | 高温低氧专门 path 仍可作为未来知识源补强方向 | 展示 topic hints 最小补充避免 `PV3_006` 误主导 |
| QV3_027 | topic focus 修复代表 | water_feeding_coupling | `PV3_008` | 15 | B | pass | 多因素归因中直接证据与背景证据层级仍需观察 | 展示从低温路径误主导修复到摄食下降 + 残饵多因素归因 |
| QV3_021 | topic_hints 为空但可接受回答代表 | candidate observation | 阶段汇总未重新核验 top path | 15 | B | pass | topic_hints 为空但回答不空泛 | 展示 topic hints 缺失下仍可通过人工评分，但应保留复核 |

## 3. 逐题简要说明

### QV3_002

`QV3_002` 是内部语言泄漏修复代表。targeted API check 曾发现 final answer 出现 `allowed IDs`，随后完成 leakage audit、internal language retry patch、targeted dry-run、targeted API check 和 manual rescore。更新后得分 16/18，A，pass。当前 final answer 已无内部语言泄漏，主路径保持 `PV3_002`，但 `PV3_006` 相邻主题边界和个别证据编号书写瑕疵仍作为观察点保留。

### QV3_004

`QV3_004` 是真实低温回归样本。它用于确认 QV3_027 topic focus patch 不会误伤真实低温题。更新后得分 15/18，B，pass；`低温与摄食下降` topic 和 `PV3_004` 主路径保持稳定。needs_review / partial support 边界表达仍可更精细。

### QV3_014

`QV3_014` 是 evidence traceability gate 正例。它代表证据边界/追溯类问题中对证据范围和方法边界的控制，更新后得分 17/18，A，pass。该样本可用于说明 traceability gate 对证据边界题的作用，但不能外推为生产控制能力。

### QV3_015

`QV3_015` 是证据层级/证据边界代表，更新后得分 16/18，A，pass。该样本适合用于展示直接证据、间接证据、needs_review、partial support 和人工复核边界的组织方式。使用时需要避免将证据层级说明写成具体生产操作建议。

### QV3_026

`QV3_026` 是高温低溶氧 topic hints 修复代表，更新后得分 16/18，A，pass。该样本记录了在不依赖 traceability gate 误触发的情况下，通过 topic hints 最小补充让回答回到低溶氧和保守投喂路径。当前仍可观察高温 + 低溶氧专门 path 的知识源补强需求。

### QV3_027

`QV3_027` 是 topic focus 修复代表。round1 中该题被低温路径 `PV3_004` 主导，得分 13/18；targeted 修复后 final top path 为 `PV3_008`，回答转为摄食下降、残饵、氨氮、过滤/清污的多因素归因，更新后 15/18，B，pass。仍建议观察直接证据与背景证据层级。

### QV3_021

`QV3_021` 是 topic_hints 为空但可接受回答代表，更新后 15/18，B，pass。该样本说明 topic hints 缺失不必然导致回答空泛，但在后续扩大样本或正式题库前仍应保留人工复核。

## 4. 使用边界

- 本表是 sanity25 轻量人工复核材料；
- 不代表 sanity25 全量 API rerun；
- 不代表 candidate TSV 已转正；
- 不代表可以进入 30 题 sanity 或 full；
- 不代表 evidence-constrained path 已稳定；
- 不可直接写入论文最终结论。
