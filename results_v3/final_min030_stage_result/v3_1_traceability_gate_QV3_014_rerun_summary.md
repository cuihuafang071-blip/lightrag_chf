# QV3_014 evidence_traceability gate targeted rerun 检查摘要

## 1. 本轮目标

本轮只是 `QV3_014` 单样本 evidence_traceability gate targeted repair。

目标是在不修改 v3.1 draft 知识源的前提下，为证据追溯 / 证据边界 / 方法解释类问题增加最小 retrieval/rerank gate，并只对 `QV3_014` 做 dry-run 和真实 API targeted rerun。

本轮不能声称统计显著，不能声称 gate 完全解决问题，不能声称 evidence-constrained 显著优于 structured，也不能外推为真实生产自动控制能力。

## 2. 运行设置

- runner：`run_evidence_constrained_path_tests_v3.py`
- 新增参数：`--evidence-traceability-gate-v3-1`
- dry-run 输出：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_targeted_QV3_014_dryrun.md`
- API 输出：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_targeted_QV3_014.md`
- sample_ids：`QV3_014`
- min_rerank_score：`0.30`
- retry_on_invalid_ids：`true`
- max_id_retry：`1`
- promptfix flags：`--promptfix-targeted-v3-1`、`--promptfix-micro-v3-1`、`--promptfix-micro-v3-1-v2`、`--promptfix-micro-v3-1-v3`
- dotenv：使用 `--skip-dotenv`

## 3. 是否修改知识源

未修改知识源。

未修改：

- `aquaculture_triples_v3_1_draft.tsv`
- `aquaculture_reasoning_paths_v3_1_draft.md`
- `aquaculture_questions_v3.tsv`
- v2、v3 或 v3.1 其他知识源文件

本轮只最小修改 runner，新增 gate 参数和 gate rerank 后处理逻辑。

## 4. 是否运行 full/30题/question-15/state cases

未运行 full。

未运行 30 题。

未运行 question-15。

未运行 state cases。

真实 API targeted rerun 只运行 `QV3_014`。

## 5. retrieval/rerank gate 是否启用

已启用。

结果文件显示：

- `evidence_traceability_gate_v3_1=是`
- `evidence_traceability_gate_applied=是`

`QV3_014` 命中 gate 的原因：

- `primary_question_type=evidence_traceability`
- `question_type=证据追溯`
- question 文本包含“证据”“边界”

## 6. QV3_014 rerank 结果变化

gate 前 microfix-v3 targeted rerun 中：

- `final_top_paths_after_min_score=PV3_010, PV3_009, PV3_006, PV3_003`
- `allowed_path_ids=PV3_003, PV3_006, PV3_009, PV3_010`
- `allowed_triple_ids` 包含 `TV3_025` 和 `TV3_049`

gate 后 dry-run 和 API rerun 中：

- `final_top_paths_after_min_score=PV3_010`
- `allowed_path_ids=PV3_010`
- `allowed_triple_ids=TV3_066, TV3_069, TV3_070, TV3_071, TV3_072`

具体变化：

- `PV3_009` 从 `0.4252` 降至 `0.0752`，被 min-score 过滤。
- `PV3_006` 从 `0.3440` 降至 `0.0000`，被 min-score 过滤。
- `PV3_003` 从 `0.3018` 降至 `0.0000`，被 min-score 过滤。
- `TV3_049` 从 `0.3844` 降至 `0.1344`，被 min-score 过滤。
- `TV3_025` 从 `0.3045` 降至 `0.0545`，被 min-score 过滤。

topic hints 仍显示 `多因素复合胁迫, 证据追溯`，但 gate 后 `多因素复合胁迫` 不再把 `PV3_009/TV3_049` 推入 final/allowed。

## 7. QV3_014 final answer 检查

gate 后 final used IDs：

- `PV3_010, TV3_066, TV3_069, TV3_071, TV3_072`

检查结果：

- 未使用 `PV3_009`。
- 未使用 `TV3_049`。
- 未使用 `TV3_025`。
- 未使用 `PV3_003` 或 `PV3_006`。
- 回答主线围绕没有可追溯证据、当前结构化证据不足、直接/间接证据区分、人工复核边界。

仍需观察：

- 回答仍包含“低溶氧”“投喂强度”“人工巡检”“长期观察”等题面相关或复核相关场景词。
- “适当限制投喂”“暂缓恢复常规投喂”仍偏建议化，但没有给出具体比例、阈值、设备参数、剂量或自动执行逻辑。

## 8. evidence ID 合规性

自动检查结果：

- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`
- `retry_attempts=0`
- `id_retry_status=not_needed`

没有 evidence ID 越界。

## 9. 是否发现新问题

未发现新的 evidence ID 越界。

未发现 `TV3_025` 继续作为主证据的问题。

未发现 `TV3_049/PV3_009` 回流到 final used IDs。

残留观察点：

- `TV3_066` 和 `TV3_069` 仍来自 `多因素复合胁迫` topic，但在 gate 后被作为边界背景保留，而不是通过 `PV3_009` 主导回答。
- 回答仍有低溶氧和投喂建议词，属于题面诱导下的残留场景词，需在后续 question-15 前继续观察。

## 10. 是否建议进入 question-15

如果只看 `QV3_014` 单样本，本轮 gate 后结果比 microfix-v3 targeted rerun 更稳定。

下一步最多考虑 question-15 targeted rerun，用于检查 gate 对其他 evidence_traceability / 证据边界问题是否有副作用。

不建议直接进入 30 题或 full。

## 11. 当前结论边界

本轮只是 `QV3_014` 单样本 targeted repair。

不能声称统计显著。

不能声称 gate 完全解决问题。

不能声称 evidence-constrained 显著优于 structured。

不能外推为真实生产自动控制能力。

如果继续推进，应先考虑 question-15；不建议直接进入 30 题或 full。
