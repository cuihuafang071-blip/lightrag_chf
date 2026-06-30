# v3.1 gate minimal patch static check

## 1. 检查对象

- `run_evidence_constrained_path_tests_v3.py`
- 函数：`is_evidence_traceability_question(record)`

## 2. 是否通过语法检查

通过。

执行的静态命令：

```bash
.venv/bin/python -m py_compile run_evidence_constrained_path_tests_v3.py
```

未运行 runner，未运行 dry-run，未调用 API。

## 3. diff 范围检查

本轮实际修改范围为 `is_evidence_traceability_question(record)` 函数内的 question 文本触发词逻辑。

注意：当前 worktree 中 `run_evidence_constrained_path_tests_v3.py` 在 `git status` 中显示为未跟踪文件，因此 `git diff -- run_evidence_constrained_path_tests_v3.py` 没有可用的 tracked baseline diff。已通过函数片段核对确认修改范围。

## 4. 函数修改检查

修改后函数保留：

- `primary_question_type` 字段级触发；
- `question_type` 字段级触发；
- 强证据词 question 文本触发。

修改后移除：

- “依据”作为独立 question 文本触发词；
- “为什么不能直接”作为独立 question 文本触发词。

## 5. 禁止修改项检查

| item | modified | evidence |
|---|---|---|
| candidate TSV | no | 本轮未编辑 `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`。 |
| 正式题库 | no | 本轮未编辑 `aquaculture_questions_v3.tsv`。 |
| triples | no | 本轮未编辑 `aquaculture_triples_v3_1_draft.tsv`。 |
| reasoning paths | no | 本轮未编辑 `aquaculture_reasoning_paths_v3_1_draft.md`。 |
| retrieval/rerank 主流程 | no | 未修改 `retrieve_with_topic_rerank` 调用、`apply_min_rerank_score` 调用或 run loop。 |
| traceability gate 权重 | no | 未修改 `_gate_retrieved_item()` 或 `apply_evidence_traceability_gate()`。 |
| promptfix | no | 未修改 promptfix text 或 flags。 |
| retry | no | 未修改 retry prompt、retry 条件或 retry 次数逻辑。 |
| scoring / output schema | no | 未修改 result dataclass、write_results 输出结构或 evidence check schema。 |
| evidence IDs | no | 未补写、未编造、未修改任何 evidence ID。 |
| sample-level denylist | no | 未增加 `QV3_026/QV3_027` 等样本级排除规则。 |

## 6. 触发词检查

| keyword_or_condition | before | after | expected |
|---|---|---|---|
| `primary_question_type in {"evidence_traceability", "evidence_boundary", "method_explanation"}` | trigger | trigger | 保留字段级强触发。 |
| `question_type` 包含“证据”“边界”“追溯”“方法” | trigger | trigger | 保留字段级强触发。 |
| `证据` | trigger | trigger | 保留强证据词触发。 |
| `证据边界` | partial via `证据`/`边界` | trigger | 保留强证据词触发。 |
| `证据层级` | partial via `证据` | trigger | 保留强证据词触发。 |
| `证据追溯` | partial via `证据`/`追溯` | trigger | 保留强证据词触发。 |
| `可追溯` | not explicit | trigger | 保留 traceability 语义。 |
| `来源` | not explicit | trigger | 保留 source/evidence 语义。 |
| `编号` | not explicit | trigger | 保留 evidence ID 语义。 |
| `直接证据` | partial via `证据` | trigger | 保留证据层级语义。 |
| `间接证据` | partial via `证据` | trigger | 保留证据层级语义。 |
| `结构化证据` | partial via `证据` | trigger | 保留结构化证据语义。 |
| `检索证据` | partial via `证据` | trigger | 保留检索证据语义。 |
| `如何判断证据` | trigger | trigger | 保留明确证据判断题。 |
| `依据` | trigger | no standalone trigger | 修复 `QV3_026` 误触发。 |
| `为什么不能直接` | trigger | no standalone trigger | 修复 `QV3_027` 误触发。 |

## 7. 预期样本行为

| sample_id | expected_gate_behavior | basis |
|---|---|---|
| QV3_014 | 继续触发 | 字段级 `evidence_traceability` / `证据追溯`，且题干含强证据词。 |
| QV3_015 | 继续触发 | 字段级 `evidence_traceability` / `证据追溯`，且题干含直接证据、间接证据。 |
| QV3_016 | 继续不触发 | 普通投喂调整题，题干无强证据词。 |
| QV3_024 | 继续不触发 | 普通协同解释题，题干无强证据词。 |
| QV3_026 | 不再触发 | 仅含弱词“依据”，不再满足 question 文本触发条件。 |
| QV3_027 | 不再触发 | 仅含弱短语“为什么不能直接”，不再满足 question 文本触发条件。 |

## 8. 是否可以进入下一步

明确判断：`可以进入 targeted gate patch dry-run`

下一步只能做 targeted dry-run 验证 gate 行为，不得直接进入 API。

## 9. 当前不能做的事情

当前不能声称 gate 已实际修复，不能声称 sanity25 已通过，不能运行 API，不能运行 30 题 sanity，不能运行 full，不能将 candidate TSV 视为正式题库，不能写入论文最终结论。
