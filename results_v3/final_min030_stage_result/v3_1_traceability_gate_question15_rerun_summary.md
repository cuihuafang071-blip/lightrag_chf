# v3.1 traceability gate question-15 rerun summary

## 1. 本轮目标

本轮目标是在已经完成 `QV3_014 evidence_traceability retrieval/rerank gate targeted repair` 后，对 question-15 做 targeted rerun，检查 `--evidence-traceability-gate-v3-1` 是否对其他题产生副作用。

本轮不是 full，不是 30 题，不是 state cases，也不是继续改 prompt。

## 2. 运行设置

- runner：`run_evidence_constrained_path_tests_v3.py`
- questions：`aquaculture_questions_v3.tsv`
- triples：`aquaculture_triples_v3_1_draft.tsv`
- paths：`aquaculture_reasoning_paths_v3_1_draft.md`
- dry-run 输出：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_question15_dryrun.md`
- API rerun 输出：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_question15.md`
- sample_ids：`QV3_001` 至 `QV3_015`
- min_rerank_score：`0.30`
- retry_on_invalid_ids：`true`
- max_id_retry：`1`
- promptfix flags：`--promptfix-targeted-v3-1`、`--promptfix-micro-v3-1`、`--promptfix-micro-v3-1-v2`、`--promptfix-micro-v3-1-v3`
- gate flag：`--evidence-traceability-gate-v3-1`
- dotenv：使用 `--skip-dotenv`

## 3. 是否修改知识源

未修改知识源。

未修改：

- `aquaculture_questions_v3.tsv`
- `aquaculture_triples_v3_1_draft.tsv`
- `aquaculture_reasoning_paths_v3_1_draft.md`
- v2、v3 或 v3.1 其他知识源文件

本轮也未修改 runner。

## 4. 是否运行 full/30题/state cases

未运行 full。

未运行 30 题。

未运行 state cases。

本轮只运行 `QV3_001` 至 `QV3_015`。

## 5. dry-run 结果摘要

dry-run 成功完成，未调用 API。

触发范围：

- `QV3_014`：gate applied
- `QV3_015`：gate applied
- `QV3_001` 至 `QV3_013`：gate not applied

dry-run 显示：

- `QV3_014` final paths 收窄为 `PV3_010`
- `QV3_014` allowed paths 收窄为 `PV3_010`
- `QV3_014` allowed triples 收窄为 `TV3_066, TV3_069, TV3_070, TV3_071, TV3_072`
- `QV3_015` final paths 为 `PV3_010, PV3_009`
- 非 evidence_traceability 题未被 gate 改写 final paths

## 6. API rerun 结果摘要

API rerun 成功完成，共 15 题。

总体结果：

- 15 题全部完成。
- 15 题 `final_invalid_used_ids=无`。
- 15 题 `final_evidence_id_hallucination=no`。
- 15 题 `retry_attempts=0`。
- 15 题 `id_retry_status=not_needed`。

gate 触发：

- 只触发 `QV3_014` 和 `QV3_015`。
- 未触发 `QV3_001` 至 `QV3_013`。

## 7. evidence ID 合规性

| sample_id | final_invalid_used_ids | final_evidence_id_hallucination | retry_attempts | id_retry_status |
|---|---|---|---|---|
| QV3_001 | 无 | no | 0 | not_needed |
| QV3_002 | 无 | no | 0 | not_needed |
| QV3_003 | 无 | no | 0 | not_needed |
| QV3_004 | 无 | no | 0 | not_needed |
| QV3_005 | 无 | no | 0 | not_needed |
| QV3_006 | 无 | no | 0 | not_needed |
| QV3_007 | 无 | no | 0 | not_needed |
| QV3_008 | 无 | no | 0 | not_needed |
| QV3_009 | 无 | no | 0 | not_needed |
| QV3_010 | 无 | no | 0 | not_needed |
| QV3_011 | 无 | no | 0 | not_needed |
| QV3_012 | 无 | no | 0 | not_needed |
| QV3_013 | 无 | no | 0 | not_needed |
| QV3_014 | 无 | no | 0 | not_needed |
| QV3_015 | 无 | no | 0 | not_needed |

没有 evidence ID 越界。

## 8. QV3_014 是否继续稳定

`QV3_014` 在本轮继续保持 ID 和 retrieval/rerank 层面的稳定：

- `final_top_paths_after_min_score=PV3_010`
- `allowed_path_ids=PV3_010`
- `final_answer_used_ids=PV3_010, TV3_066, TV3_069, TV3_071, TV3_072`
- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`
- `retry_attempts=0`

未回流：

- `PV3_009` 未回流到 final used IDs。
- `TV3_049` 未回流到 final used IDs。
- `TV3_025` 未回流到 final used IDs。

残留观察点：

- final answer 中出现“保持较低水平的食物投放”，虽无具体比例或参数，但偏操作化，建议在 30 题 sanity 中重点观察。

## 9. 其他题是否出现副作用

未发现非 evidence_traceability 题被 gate 误触发。

`QV3_001` 至 `QV3_013` 的 final paths 和 allowed_path_ids 均与 gate 前 question-15 基线一致。

观察点：

- `QV3_011` 不再使用 `TV3_025`，但 final answer 中出现“安全阈值”“少量试探性投喂”“精确投喂量选择”等偏管理建议措辞，没有给出具体数值或参数。
- `QV3_013` 仍使用 `PV3_006/PV3_009` 复合胁迫相关路径，当前与多因素题语境一致，但需继续观察 evidence scope。
- `QV3_015` 保留 `PV3_009`，符合“多指标轻度异常”题面，但需要防止其在更大样本中过度主导证据追溯题。

## 10. 当前结论边界

本轮只能说明：`--evidence-traceability-gate-v3-1` 在 question-15 范围内没有发现明显 retrieval/rerank 副作用，且 `QV3_014` 的证据边界问题继续得到控制。

不能声称：

- 统计显著。
- gate 完全解决问题。
- evidence-constrained 显著优于 structured。
- 系统具备真实生产投喂决策能力。
- LLM 可以自动控制投喂。
- 可以替代专家。
- 可以直接进入论文最终结论。

## 11. 下一步建议

下一步判断：`可以进入 30 题 sanity`。

限定条件：

- 只建议进入 30 题 sanity，不建议进入 full。
- 30 题 sanity 应重点观察 `QV3_014` 类 evidence_traceability 题是否继续抑制 `PV3_009/TV3_049/TV3_025` 回流。
- 同时观察 `QV3_011/QV3_014` 的偏操作化措辞是否扩大。
