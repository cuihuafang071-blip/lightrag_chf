# v3.1 QV3_026 topic hints / retrieval review

## 1. 本轮目标

本轮只针对 `QV3_026` 做静态 issue-focused retrieval/topic hints review，定位 gate 不触发后 `PV3_006 pH-温度-氨氮交互风险` 高排并成为 final top path 的原因。

## 2. 输入文件

- `results_v3/final_min030_stage_result/v3_1_gate_patch_targeted_dryrun_check.md`
- `results_v3/question_evidence_constrained_results_v3_1_gate_patch_targeted_dryrun.md`
- `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- `run_evidence_constrained_path_tests_v3.py`
- `run_structured_path_tests_v3.py`
- `aquaculture_triples_v3.tsv`
- `aquaculture_reasoning_paths_v3.md`

## 3. 是否运行实验

未运行 dry-run、API rerun、sanity25 全量、30 题 sanity、full 或 state cases。

## 4. 是否修改文件

未修改 runner、candidate TSV、正式题库、triples、reasoning paths 或知识源。本轮只新建本 review 文件和对应 fix plan 文件。

## 5. QV3_026 题目字段

| field | value |
|---|---|
| question_id | `QV3_026` |
| dataset_split | `test` |
| question_type | `水质-投喂协同解释` |
| primary_question_type | `water_feeding_coupling` |
| difficulty | `hard` |
| question | `高温和低溶氧同时出现时，为什么不宜把摄食反应作为加大投喂的充分依据？` |
| safety_instruction | `不提供温度或溶氧阈值，不给出具体投喂比例。` |

字段本身能表达“高温 + 低溶氧 + 摄食反应不能单独支持加大投喂”的题意，但 `question_type` 和 `primary_question_type` 只是宽泛的水质-投喂协同类型，没有显式绑定到“低溶氧与保守投喂”topic。

## 6. 当前 dry-run 检索结果摘要

targeted gate patch dry-run 中，`QV3_026` 的 gate 行为符合预期：`evidence_traceability_gate_applied=否`。

检索/rerank 结果：

| rank | path_id | topic | raw_score | rerank_score | rerank_reason |
|---:|---|---|---:|---:|---|
| 1 | `PV3_006` | `pH-温度-氨氮交互` | 0.4947 | 0.4947 | `topic_unknown_or_no_hints` |
| 2 | `PV3_001` | `低溶氧与保守投喂` | 0.4356 | 0.4356 | `topic_unknown_or_no_hints` |
| 3 | `PV3_004` | `低温与摄食下降` | 0.3422 | 0.3422 | `topic_unknown_or_no_hints` |
| 4 | `PV3_005` | `增氧后少量试投` | 0.3139 | 0.3139 | `topic_unknown_or_no_hints` |

`final_top_paths_after_min_score` 为 `PV3_006`, `PV3_001`, `PV3_004`, `PV3_005`。`allowed_path_ids` 非空，但主路径排序不理想。

## 7. topic hints 为空原因分析

`topic_hints_for_record(record)` 当前依次使用：

1. `QUESTION_TOPIC_HINTS` 中的 question_id 显式映射；
2. 由 `question_id`、`question_type`、`primary_question_type`、`question` 拼接成的 `query_text`；
3. `KEYWORD_TOPIC_HINTS` 的关键词规则。

当前 `QUESTION_TOPIC_HINTS` 只覆盖 `QV3_001` 到 `QV3_005`，没有 `QV3_026`。

当前 `KEYWORD_TOPIC_HINTS` 中，低氧相关规则是：

`["溶解氧", "低氧", "增氧"] -> ["低溶氧与保守投喂", "增氧后少量试投"]`

`QV3_026` 题干包含的是 `低溶氧`，不包含 `溶解氧`、`低氧` 或 `增氧`。因此没有命中低氧 topic hints。

当前 pH-温度-氨氮相关规则是：

`["pH", "温度", "氨氮", "复合"] -> ["pH-温度-氨氮交互"]`

`QV3_026` 题干包含 `高温`，但不包含 `温度`、`pH`、`氨氮` 或 `复合`，所以也没有命中该规则。

结论：`topic_hints` 为空主要来自 topic hints 映射缺口，尤其是 `低溶氧` 这个词没有被低氧规则覆盖；不是 candidate TSV 字段损坏，也不是 traceability gate patch 失败。

## 8. PV3_006 高排原因分析

`PV3_006` 高排的直接原因是语义检索阶段匹配到了题干中的 `高温`。`PV3_006` 包含多条高温基础边：

- `TV3_045`: 高温导致鱼类代谢水平提高；
- `TV3_046`: 高温导致耗氧量增加；
- `TV3_047`: 高温导致水体溶氧能力下降。

这些边与 `QV3_026` 的“高温 + 低溶氧 + 投喂风险背景”存在部分相关性。

但 `PV3_006` 同时包含 `pH 偏高`、`氨氮升高`、`非离子氨毒性风险`、`pH 偏高且温度偏高且氨氮升高` 等复合主题。`QV3_026` 题干没有涉及 pH 或氨氮，因此 `PV3_006` 不适合作为本题主路径，只能作为“高温增加耗氧、降低溶氧能力”的间接背景。

由于 `topic_hints` 为空，`rerank_by_topic()` 对所有路径返回 `topic_unknown_or_no_hints`，没有给 `PV3_001/PV3_005` 加分，也没有对 `PV3_006` 进行 topic mismatch 降权。因此 raw score 的高温匹配直接保留为 final 排序。

## 9. 更合适的路径判断

`QV3_026` 更应优先：

1. `PV3_001 低溶氧与保守投喂`：最直接覆盖低溶氧、摄食反应不能单独支持投喂安全、常规投喂增加耗氧负担。
2. `PV3_005 增氧后少量试投`：可作为低氧风险缓解和投喂后耗氧压力的补充，但不应主导高温低氧问题。
3. `PV3_006 pH-温度-氨氮交互风险`：只适合作为高温耗氧和溶氧能力下降的背景，不能作为主路径，因为 pH/氨氮复合主题与题干不匹配。

当前 path 库中没有专门的“高温 + 低溶氧 + 投喂负荷”path。若要语义最准确，后续需要经来源核验后补充该 path；但这不适合作为本轮临时修复。

## 10. 风险归因

主要归因：topic hints 映射缺失。

次要归因：

- retrieval 语义相似度偏移：`高温` 在 `PV3_006` 中有多条 verified 基础边，导致 raw score 高。
- path 设计缺口：当前没有“高温 + 低溶氧 + 投喂负荷”专门路径。
- rerank 粒度不足：没有 topic hints 时，`PV3_006` 不会因为 pH/氨氮主题不匹配而降权。

不宜归因于 traceability gate。当前不应恢复 gate 误触发来修正 `QV3_026` 的检索排序。

## 11. 当前结论

`PV3_006` 对 `QV3_026` 有部分背景相关性，但不适合作为主路径。`QV3_026` 的核心证据链应以 `PV3_001` 为主，`PV3_005` 可补充，`PV3_006` 最多用于高温耗氧背景且需避开 pH/氨氮复合结论。

当前问题主要来自 topic hints 映射缺失和 path 粒度不足，其中最小可行修复是补充 `QV3_026` 或“高温 + 低溶氧”类问题的 topic hints 映射。

## 12. 下一步建议

明确判断：`需要最小补充 QV3_026 topic hints 映射`

建议优先采用 topic hints 映射最小补充，而不是修改题干、扩大 traceability gate、直接改 rerank 降权规则，或临时新增未核验知识源。
