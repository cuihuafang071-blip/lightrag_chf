# v3.1 QV3_026 topic hints minimal patch summary

## 1. 本轮目标

本轮目标是对 topic hints 逻辑做最小 patch，使 `QV3_026` 这类“高温 + 低溶氧 + 投喂风险”问题命中低氧投喂主题，而不依赖 traceability gate 误触发来修正检索排序。

## 2. 输入文件

- `run_structured_path_tests_v3.py`
- `run_evidence_constrained_path_tests_v3.py`
- `results_v3/final_min030_stage_result/v3_1_QV3_026_topic_hints_retrieval_review.md`
- `results_v3/final_min030_stage_result/v3_1_QV3_026_topic_hints_retrieval_fix_plan.md`

## 3. 修改文件

只修改：

- `run_structured_path_tests_v3.py`

## 4. 是否运行实验

未运行 dry-run、sanity25 全量、30 题 sanity、full 或 state cases。

## 5. 是否调用 API

未调用 API。

## 6. 修改范围

只修改 `topic_hints_for_record(record)` 中的 topic hints 生成逻辑。

未修改 `KEYWORD_TOPIC_HINTS`、`QUESTION_TOPIC_HINTS`、retrieval/rerank 主流程、traceability gate、promptfix、retry、scoring 或 output schema。

## 7. 修改前问题

`QV3_026` 题干为：

`高温和低溶氧同时出现时，为什么不宜把摄食反应作为加大投喂的充分依据？`

修改前低氧关键词规则覆盖 `溶解氧 / 低氧 / 增氧`，但没有覆盖 `低溶氧`。因此 `QV3_026` 的 `topic_hints` 为空，rerank 无法给 `PV3_001 低溶氧与保守投喂` 和 `PV3_005 增氧后少量试投` 加分。

## 8. 修改后逻辑

在 `topic_hints_for_record(record)` 中新增窄条件映射：

```python
primary_question_type = record.visible_fields.get("primary_question_type", "")
question = record.visible_fields.get("question", "")
if (
    primary_question_type == "water_feeding_coupling"
    and "高温" in question
    and any(keyword in question for keyword in ["低溶氧", "低氧", "溶解氧", "溶氧"])
):
    for topic in ["低溶氧与保守投喂", "增氧后少量试投"]:
        if topic not in hints:
            hints.append(topic)
```

该逻辑不把 `高温` 单独映射到 `pH-温度-氨氮交互`，也不直接加宽全局关键词。

## 9. 预期改善行为

| sample_id | expected_behavior | reason |
|---|---|---|
| `QV3_026` | topic hints 预期包含 `低溶氧与保守投喂` 和 `增氧后少量试投` | 题干同时包含 `高温` 与 `低溶氧`，且 `primary_question_type=water_feeding_coupling` |
| `QV3_026` | `PV3_001` 预期获得 topic match 加分 | `PV3_001` topic 为 `低溶氧与保守投喂` |
| `QV3_026` | `PV3_005` 预期作为补充 topic 获得 topic match 加分 | `PV3_005` topic 为 `增氧后少量试投` |
| `QV3_026` | `PV3_006` 不应因本 patch 获得额外加分 | 本 patch 不映射 `pH-温度-氨氮交互` |
| `QV3_014/QV3_015` | traceability gate 预期不受影响 | 本 patch 未修改 gate 逻辑 |

以上为静态预期，尚未通过 dry-run 验证。

## 10. 未修改内容确认

- 未修改 candidate TSV；
- 未修改正式 `aquaculture_questions_v3.tsv`；
- 未修改 triples；
- 未修改 reasoning paths；
- 未修改知识源；
- 未修改 traceability gate；
- 未修改 retrieval/rerank 主流程；
- 未直接降权 `PV3_006`；
- 未新增高温低氧 path；
- 未新增高温低氧 triple；
- 未新增 promptfix；
- 未修改 retry；
- 未修改 scoring；
- 未补写或编造 evidence IDs；
- 未修改 `QV3_026` 题干；
- 未增加 sample-level denylist；
- 未读取或输出 `.env` 或敏感变量。

## 11. 当前结论边界

本轮只能说明 `QV3_026` topic hints minimal patch 已完成静态修改，并通过语法检查。不能声称 `QV3_026` 已修复，也不能声称可以进入 sanity25 全量 dry-run 或 API。

## 12. 下一步建议

明确判断：`可以进入 QV3_026 topic hints targeted dry-run`

下一步只建议做 targeted dry-run，覆盖 `QV3_026` 及少量副作用对照样本，确认 topic hints、final paths、allowed IDs 和 `PV3_006` 排序是否符合预期。
