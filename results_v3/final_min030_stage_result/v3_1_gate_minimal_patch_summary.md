# v3.1 gate minimal patch summary

## 1. 本轮目标

本轮目标是根据 sanity25 gate false-positive audit 和 minimal fix plan，对 runner 中 `is_evidence_traceability_question(record)` 做最小 patch，收窄 traceability gate 的 question 文本触发条件。

本轮不是实验运行，不是 dry-run，不是 API rerun，不是 sanity25，不是 30 题 sanity，不是 full，也不是正式题库写入。

## 2. 输入文件

- `run_evidence_constrained_path_tests_v3.py`
- `results_v3/final_min030_stage_result/v3_1_sanity25_gate_false_positive_audit.md`
- `results_v3/final_min030_stage_result/v3_1_sanity25_gate_minimal_fix_plan.md`
- `results_v3/question_evidence_constrained_results_v3_1_traceability_gate_sanity25_candidate_dryrun.md`

## 3. 修改文件

仅修改：

- `run_evidence_constrained_path_tests_v3.py`

## 4. 是否运行实验

未运行任何实验。未运行 dry-run，未运行 API rerun，未运行 sanity25，未运行 30 题 sanity，未运行 full，未运行 state cases。

## 5. 是否调用 API

未调用 API。

## 6. 修改范围

仅修改 `is_evidence_traceability_question(record)` 函数。

未修改 retrieval/rerank 主流程，未修改 traceability gate rerank 权重，未修改 promptfix，未修改 retry，未修改 scoring，未修改 output schema。

## 7. 修改前逻辑

修改前逻辑保留字段级触发，但 question 文本触发词过宽：

```python
if primary_type in {"evidence_traceability", "evidence_boundary", "method_explanation"}:
    return True
if any(keyword in question_type for keyword in ["证据", "边界", "追溯", "方法"]):
    return True
return any(
    keyword in question
    for keyword in ["证据", "依据", "边界", "为什么不能直接", "如何判断证据"]
)
```

其中“依据”和“为什么不能直接”会单独触发 gate，导致 `QV3_026` 和 `QV3_027` 这类普通协同解释题被误触发。

## 8. 修改后逻辑

修改后保留字段级触发，并将 question 文本触发收窄为强证据词：

```python
if primary_type in {"evidence_traceability", "evidence_boundary", "method_explanation"}:
    return True
if any(keyword in question_type for keyword in ["证据", "边界", "追溯", "方法"]):
    return True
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
return any(keyword in question for keyword in strong_question_keywords)
```

“依据”和“为什么不能直接”不再作为独立触发词。

## 9. 预期保留行为

| sample_id | expected_behavior | reason |
|---|---|---|
| QV3_014 | 继续触发 gate | `primary_question_type=evidence_traceability`，`question_type=证据追溯`，且题干含可追溯证据和证据边界。 |
| QV3_015 | 继续触发 gate | `primary_question_type=evidence_traceability`，`question_type=证据追溯`，且题干要求区分直接证据、间接证据和专家复核。 |
| QV3_016 | 继续不触发 gate | `primary_question_type=feeding_adjustment`，`question_type=投喂调整建议`，题干不含强证据词。 |
| QV3_024 | 继续不触发 gate | `primary_question_type=water_feeding_coupling`，`question_type=水质-投喂协同解释`，题干不含强证据词。 |

## 10. 预期修复行为

| sample_id | expected_behavior | reason |
|---|---|---|
| QV3_026 | 不再触发 gate | 误触发来自“依据”；该词已不再作为独立触发词。 |
| QV3_027 | 不再触发 gate | 误触发来自“为什么不能直接”；该短语已不再作为独立触发词。 |

## 11. 未修改内容确认

未修改：

- candidate TSV；
- 正式 `aquaculture_questions_v3.tsv`；
- triples；
- reasoning paths；
- 知识源；
- promptfix；
- retry；
- scoring；
- retrieval/rerank 主流程；
- traceability gate rerank 调整权重；
- output schema；
- evidence IDs。

未增加 sample-level denylist，未修改 `QV3_026/QV3_027` 题干。

## 12. 当前结论边界

本轮只说明 traceability gate 的触发函数已完成最小 patch，并通过静态语法检查。不能声称 gate 已经实际修复，不能声称 sanity25 已通过，不能直接进入 API。

## 13. 下一步建议

明确判断：`可以进入 targeted gate patch dry-run`

下一步应只对 `QV3_014,QV3_015,QV3_016,QV3_024,QV3_026,QV3_027` 做 targeted dry-run，验证预期 gate 行为；不得直接运行 API、30 题 sanity、full 或 state cases。
