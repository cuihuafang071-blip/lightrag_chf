# v3.1 QV3_002 source keyword gate minimal patch summary

## 1. 本轮目标

本轮目标是针对 sanity25 dry-run rerun 中发现的 `QV3_002` gate false-positive，对 `is_evidence_traceability_question(record)` 做最小 patch，收窄 question 文本中 `来源` 的触发条件。

## 2. 输入文件

- `run_evidence_constrained_path_tests_v3.py`
- `results_v3/final_min030_stage_result/v3_1_sanity25_dryrun_rerun_after_gate_topic_patch_check.md`
- `results_v3/question_evidence_constrained_results_v3_1_sanity25_dryrun_rerun_after_gate_topic_patch.md`

## 3. 修改文件

只修改：

- `run_evidence_constrained_path_tests_v3.py`

## 4. 是否运行实验

未运行 dry-run、sanity25、30 题 sanity、full 或 state cases。

## 5. 是否调用 API

未调用 API。

## 6. 修改范围

只修改 `is_evidence_traceability_question(record)`。

未修改 traceability gate 的 rerank 调整逻辑、retrieval/rerank 主流程、topic hints、promptfix、retry、scoring 或 output schema。

## 7. 修改前问题

修改前 `strong_question_keywords` 中包含单独的 `来源`：

```python
strong_question_keywords = [
    "证据",
    "证据边界",
    "证据层级",
    "证据追溯",
    "可追溯",
    "来源",
    "编号",
    "直接证据",
    "间接证据",
    "结构化证据",
    "检索证据",
    "如何判断证据",
]
```

因此 `QV3_002` 题干中的 `残饵来源` 被误判为 evidence traceability gate 触发信号。`QV3_002` 实际是普通水质异常解释题，`question_type=水质异常解释`，`primary_question_type=water_quality_abnormality`。

## 8. 修改后逻辑

修改后从 `strong_question_keywords` 中移除单独的 `来源`，并新增明确证据语境的来源短语：

```python
strong_question_keywords = [
    "证据",
    "证据边界",
    "证据层级",
    "证据追溯",
    "可追溯",
    "编号",
    "直接证据",
    "间接证据",
    "结构化证据",
    "检索证据",
    "如何判断证据",
]
source_evidence_phrases = [
    "证据来源",
    "文献来源",
    "数据来源",
    "检索来源",
    "可追溯来源",
    "来源编号",
]
return any(keyword in question for keyword in strong_question_keywords) or any(
    phrase in question for phrase in source_evidence_phrases
)
```

字段级触发保持不变：

- `primary_question_type in {"evidence_traceability", "evidence_boundary", "method_explanation"}` 仍触发；
- `question_type` 包含 `证据/边界/追溯/方法` 仍触发。

## 9. 预期保留行为

| sample_id | expected_behavior | reason |
|---|---|---|
| `QV3_014` | gate yes | `primary_question_type=evidence_traceability` |
| `QV3_015` | gate yes | `primary_question_type=evidence_traceability` |
| evidence source wording | gate yes | `证据来源/文献来源/数据来源/检索来源/可追溯来源/来源编号` 仍触发 |
| evidence wording | gate yes | `证据/证据边界/证据层级/证据追溯/直接证据/间接证据` 等仍触发 |

## 10. 预期修复行为

| sample_id | expected_behavior | reason |
|---|---|---|
| `QV3_002` | gate no | 普通水质异常解释题，`残饵来源` 不再触发 gate |
| `QV3_012` | gate no | 普通 multi_factor_analysis 题，不是证据追溯题 |
| `QV3_026` | gate no | 普通 water_feeding_coupling 题，不是证据追溯题 |
| `QV3_027` | gate no | 普通 water_feeding_coupling 题，不是证据追溯题 |

以上是静态预期，尚未通过 targeted dry-run 验证。

## 11. 未修改内容确认

- 未修改 candidate TSV；
- 未修改正式题库；
- 未修改 triples；
- 未修改 reasoning paths；
- 未修改 topic hints；
- 未修改 retrieval/rerank 主流程；
- 未修改 promptfix；
- 未修改 retry；
- 未修改 scoring；
- 未修改 output schema；
- 未补写或编造 evidence IDs；
- 未修改 `QV3_002` 题干；
- 未增加 sample-level denylist；
- 未读取或输出 `.env` 或敏感变量。

## 12. 当前结论边界

本轮只能说明 `QV3_002` source keyword gate false-positive 已完成最小静态 patch，并通过语法检查。不能声称 `QV3_002` 已经实际修复，也不能声称 sanity25 dry-run 已通过或可以直接进入 API。

## 13. 下一步建议

明确判断：`可以进入 QV3_002 gate targeted dry-run`

下一步建议只做 targeted dry-run，覆盖 `QV3_002,QV3_014,QV3_015,QV3_012,QV3_026,QV3_027`，确认 `QV3_002` 不再误触发，同时保留 `QV3_014/QV3_015` 正例触发。
