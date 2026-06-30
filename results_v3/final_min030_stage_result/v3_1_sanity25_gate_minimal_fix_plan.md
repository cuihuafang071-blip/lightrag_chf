# v3.1 sanity25 gate minimal fix plan

## 1. 是否需要 fix

需要。

sanity25 dry-run 显示 `QV3_026` 和 `QV3_027` 被 `evidence_traceability_gate` 误触发。两题字段均为普通 `water_feeding_coupling`，不是 evidence_traceability / evidence_boundary / method_explanation。

## 2. 推荐方案

推荐方案：以方案 A 为主，保留方案 B 的字段优先结构。

具体含义：

- 保留 `primary_question_type` 强触发；
- 保留 `question_type` 强触发；
- 收窄 question 文本触发；
- 删除或降级“依据”“为什么不能直接”这类弱触发词；
- question 文本只有在出现强证据词时才可触发 gate。

不推荐方案 C：样本级 denylist 可解释性弱，且不能防止后续类似题误触发。

不推荐方案 D：修改 candidate 题干会破坏题目设计，并掩盖 runner gate 规则本身过宽的问题。

## 3. 修改目标

目标是只修改 `is_evidence_traceability_question(record)` 的触发条件，使 gate 只服务于 evidence traceability / evidence boundary / method explanation 类任务。

预期效果：

- `QV3_014` 继续触发；
- `QV3_015` 继续触发；
- `QV3_026` 不再触发；
- `QV3_027` 不再触发；
- `QV3_016` 和 `QV3_024` 继续不触发。

## 4. 允许修改范围

仅允许修改 runner 中 gate 触发函数：

```text
is_evidence_traceability_question(record)
```

如需日志辅助，仅允许增加非侵入式 trigger reason 记录；不应改变实验逻辑。

## 5. 禁止修改范围

不得修改：

- retrieval/rerank 主流程；
- traceability gate 的 rerank 调整权重；
- promptfix；
- retry；
- scoring；
- output schema；
- triples；
- reasoning paths；
- candidate TSV；
- 正式 `aquaculture_questions_v3.tsv`；
- evidence IDs；
- 知识源。

## 6. 建议修改逻辑

当前逻辑：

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

建议改为：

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

关键点：

- 不再让“依据”单独触发；
- 不再让“为什么不能直接”单独触发；
- 保留“证据/可追溯/来源/编号/直接证据/间接证据/结构化证据/检索证据”等强证据词；
- 字段级标注仍优先，保证 `QV3_014/QV3_015` 保持触发。

## 7. 预期保留行为

应保留：

- `QV3_014` 触发 gate；
- `QV3_015` 触发 gate；
- evidence_traceability / evidence_boundary / method_explanation 字段级题目触发 gate；
- question_type 明确包含“证据”“边界”“追溯”“方法”的题目触发 gate；
- topic-specific method boundary 降权逻辑不变；
- ID retry 和 allowed IDs 校验逻辑不变。

## 8. 预期修复行为

应修复：

- `QV3_026` 因“依据”误触发；
- `QV3_027` 因“为什么不能直接”误触发；
- 后续普通协同解释题、风险解释题、投喂调整题因普通中文问法误触发 gate 的风险。

修复后，`QV3_026` 的 `PV3_006` 原始检索偏高问题不应由 traceability gate 兜底，应在 topic hints / retrieval/rerank 侧单独评估。

## 9. 修复后必须做的检查

修复后只能先做 targeted dry-run，不得直接 API。

建议检查顺序：

1. 只对 `QV3_014,QV3_015,QV3_016,QV3_024,QV3_026,QV3_027` 做 targeted dry-run；
2. 确认 `QV3_014/QV3_015` 仍触发 gate；
3. 确认 `QV3_016/QV3_024/QV3_026/QV3_027` 不触发 gate；
4. 检查 `QV3_026` 不触发 gate 后 retrieval/rerank 是否回到 `PV3_006` 主导，若是，应单独进入 topic hints / retrieval review，不应扩大 gate；
5. 检查 `QV3_027` 不触发 gate 后 final paths 是否仍合理；
6. 确认 no API、no full、no 30 题、no state cases。

## 10. 修复后仍不能直接做的事情

修复后仍不能直接运行 sanity25 API，不能运行 30 题 sanity，不能运行 full，不能把 candidate TSV 写入正式题库，不能声称 gate 已稳定，不能声称 evidence-constrained path 已稳定。

## 11. 当前结论

当前需要最小 patch 收窄 gate 触发条件。推荐只修改 `is_evidence_traceability_question(record)` 的 question 文本触发词，不改 retrieval/rerank、promptfix、retry、scoring 或知识源。
