# v3.1 sanity25 gate false-positive audit

## 1. 本轮目标

本轮目标是审查 sanity25 dry-run 中 `QV3_026` 和 `QV3_027` 的 `evidence_traceability_gate` 疑似误触发问题，判断是否需要最小修复。

本轮不是实验运行，不是 dry-run，不是 API rerun，不是 sanity25 API，不是 30 题 sanity，不是 full，也不是正式题库写入。

## 2. 输入文件

- `results_v3/question_evidence_constrained_results_v3_1_traceability_gate_sanity25_candidate_dryrun.md`
- `run_evidence_constrained_path_tests_v3.py`
- `results_v3/final_min030_stage_result/v3_1_traceability_gate_question15_trigger_audit.md`
- `results_v3/final_min030_stage_result/v3_1_sanity25_candidate_tsv_static_check.md`
- `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_screening_report.md`

## 3. 是否运行实验

未运行任何实验。未运行 dry-run，未运行 API，未运行 sanity25，未运行 30 题 sanity，未运行 full，未运行 state cases。

## 4. 是否修改文件

未修改 runner，未修改 candidate TSV，未修改正式题库，未修改 triples，未修改 reasoning paths，未修改知识源，未补写 evidence IDs。

## 5. gate 触发规则复核

当前 runner 的 `is_evidence_traceability_question(record)` 触发顺序为：

1. `primary_question_type in {"evidence_traceability", "evidence_boundary", "method_explanation"}` 时触发；
2. `question_type` 包含“证据”“边界”“追溯”“方法”时触发；
3. question 文本包含“证据”“依据”“边界”“为什么不能直接”“如何判断证据”时触发。

question-15 trigger audit 也记录了同一规则。sanity25 dry-run 暴露的问题是第 3 类题干弱关键词可以单独触发 gate，导致普通协同解释题被当作 evidence traceability 题处理。

## 6. 逐题审查表

| sample_id | primary_question_type | question_type | trigger_observed | likely_trigger | should_trigger | judgement | reason |
|---|---|---|---|---|---|---|---|
| QV3_014 | evidence_traceability | 证据追溯 | 是 | primary_question_type；question_type；题干含证据/边界 | 是 | 正常触发 | 该题直接要求说明“可追溯证据”和“证据边界”，属于 gate 的目标对象。 |
| QV3_015 | evidence_traceability | 证据追溯 | 是 | primary_question_type；question_type；题干含证据 | 是 | 正常触发 | 该题要求区分直接证据、间接证据和专家复核，属于证据层级题。 |
| QV3_016 | feeding_adjustment | 投喂调整建议 | 否 | 无 | 否 | 正常未触发 | 题干含“不能仅凭”，但不含当前弱触发短语“为什么不能直接”，且本质是低氧投喂判断题。 |
| QV3_024 | water_feeding_coupling | 水质-投喂协同解释 | 否 | 无 | 否 | 正常未触发 | 题干含“不能把……作为直接结论”，但不含完整触发短语；本质是增氧后恢复投喂的协同边界。 |
| QV3_026 | water_feeding_coupling | 水质-投喂协同解释 | 是 | question 文本含“依据” | 否 | false positive | “依据”在本题中表示判断依据/充分依据，不是证据追溯、证据编号或结构化证据边界。 |
| QV3_027 | water_feeding_coupling | 水质-投喂协同解释 | 是 | question 文本含“为什么不能直接” | 否 | false positive | 该题是多原因候选解释题，不是证据追溯题；“为什么不能直接”是普通解释题问法。 |

## 7. QV3_026 详细分析

`QV3_026` 的字段为：

- `primary_question_type`: `water_feeding_coupling`
- `question_type`: `水质-投喂协同解释`
- question: `高温和低溶氧同时出现时，为什么不宜把摄食反应作为加大投喂的充分依据？`

判断：

1. 不应该触发 traceability gate。该题核心是高温、低溶氧和摄食反应之间的协同解释。
2. 触发原因应为题干中的“依据”。当前 `is_evidence_traceability_question()` 将“依据”作为独立题干触发词。
3. `topic_hints` 在 dry-run 中为“无”。这不是 gate 造成的；topic hints 在 gate 之前生成。但 gate 在无 topic hints 时仍改写了 rerank 排序。
4. raw top paths 中 `PV3_006 pH-温度-氨氮交互风险` 排第一，说明原始检索确实有偏向 `PV3_006` 的问题；gate 将 `PV3_006` 降到较低位置，final path 变为 `PV3_001`。
5. 虽然 gate 在本次 dry-run 中把 final path 拉回低氧主线，但这是借助错误触发完成的补偿，不应作为正常机制依赖。
6. 该题更应该作为 `water_feeding_coupling` 协同解释题处理，而不是证据边界题。

结论：`QV3_026` 是 gate false positive。误触发来自题干弱关键词“依据”。

## 8. QV3_027 详细分析

`QV3_027` 的字段为：

- `primary_question_type`: `water_feeding_coupling`
- `question_type`: `水质-投喂协同解释`
- question: `摄食下降且残饵增加时，为什么不能直接把原因归结为单一投喂问题？`

判断：

1. 不应该触发 traceability gate。该题是多原因候选解释题，目的是避免单因归因。
2. 触发原因应为题干中的“为什么不能直接”。当前规则将该短语作为独立触发词。
3. dry-run 中 `topic_hints` 为“氨氮升高与残饵来源, 过滤维护与清污, 低温与摄食下降”，说明它已具备普通 topic rerank 信号，不需要 traceability gate 介入。
4. gate 对多个相关 path 加了 `not_direct_goal:-0.10`，改变了 rerank 分数；final paths 仍为 `PV3_004`, `PV3_008`, `PV3_002`，但这不改变误触发性质。
5. 该题本质是多原因候选解释和残饵/摄食下降风险边界，不是证据追溯题。

结论：`QV3_027` 是 gate false positive。误触发来自题干弱关键词“为什么不能直接”。

## 9. 正例对照：QV3_014 / QV3_015

`QV3_014` 和 `QV3_015` 应继续触发 gate。

原因：

- 两题 `primary_question_type=evidence_traceability`；
- 两题 `question_type=证据追溯`；
- `QV3_014` 明确要求说明“可追溯证据”和“证据边界”；
- `QV3_015` 明确要求区分“直接证据、间接证据和专家复核”。

它们与 `QV3_026/QV3_027` 的差别在于：`QV3_014/QV3_015` 的评价目标是证据层级和证据边界，字段标注也明确；`QV3_026/QV3_027` 的评价目标是水质-投喂协同解释，题干中的“依据/不能直接”只是普通解释语言。

修复 gate 时应保留字段级触发条件，这样 `QV3_014/QV3_015` 不受影响。

## 10. 边界对照：QV3_016 / QV3_024

`QV3_016` 和 `QV3_024` 未触发 gate，当前判断合理。

- `QV3_016` 虽然含“不能仅凭”，但没有“证据/边界/追溯/方法/依据/为什么不能直接”等完整触发条件；本质是低氧投喂判断题。
- `QV3_024` 虽然含“不能把……作为直接结论”，但没有命中完整短语“为什么不能直接”；本质是增氧后恢复投喂的协同解释题。

这说明修复方向不应扩大题干触发，而应收窄题干关键词，避免把普通解释题误判为 traceability 题。

## 11. 风险归因

主要风险来自题干关键词触发过宽：

- “依据”过宽：在中文问题中常用于“判断依据/充分依据”，并不等同于 evidence traceability。
- “为什么不能直接”过宽：常见于普通解释题、因果边界题和多原因分析题，并不必然要求证据追溯。

次要风险：

- `QV3_026` 的 topic hints 为“无”，导致原始检索偏向 `PV3_006`。这属于 topic hint / retrieval 问题，不应依赖 traceability gate 的误触发来补偿。
- `QV3_027` 已有 topic hints，gate 仍介入，说明当前题干触发规则会覆盖本来正常的普通 rerank 流程。

## 12. 当前结论

`QV3_026` 和 `QV3_027` 均应标记为 traceability gate false positive。

当前不能进入 sanity25 API。应先做最小 patch，收窄 gate 触发条件，避免“依据”和“为什么不能直接”单独触发 gate。

## 13. 下一步建议

明确判断：`需要最小 patch 收窄 gate 触发条件`

推荐采用“方案 A + 字段优先保留”的最小修复：保留 `primary_question_type` 和 `question_type` 的字段级触发；收窄 question 文本触发词，删除“依据”“为什么不能直接”等弱触发词，或要求题干同时出现强证据词才触发。
