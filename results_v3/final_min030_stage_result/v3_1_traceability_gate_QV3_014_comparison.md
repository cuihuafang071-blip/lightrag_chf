# QV3_014 evidence_traceability gate 前后对比

## 1. 对比对象

gate 前：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v3_targeted_QV3_011_QV3_012_QV3_014.md`
- 只取其中 `QV3_014`

gate 后：

- dry-run：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_targeted_QV3_014_dryrun.md`
- API rerun：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_targeted_QV3_014.md`

本对比只覆盖 `QV3_014` 单样本。

## 2. gate 前问题

microfix-v3 targeted rerun 中，`QV3_014` final used IDs 为：

- `PV3_009, PV3_010, TV3_025, TV3_049, TV3_065, TV3_069, TV3_071, TV3_072`

主要问题：

- `PV3_009` 被 `多因素复合胁迫` topic hint 加权后进入 final/allowed。
- `TV3_049` 被 `多因素复合胁迫` topic hint 加权后进入 final/allowed。
- `TV3_025` 虽 topic mismatch，但仍高于 min score，并同时来自 `PV3_003` supporting triples 和独立 triple 检索。
- `PV3_003/PV3_006/PV3_009` 共同扩大 allowed IDs。
- 回答被带入低溶氧、复合胁迫、投喂恢复节奏等场景词。

## 3. gate 后变化

gate 后 final paths 收窄为：

- `PV3_010`

gate 后 allowed IDs 收窄为：

- `allowed_path_ids=PV3_010`
- `allowed_triple_ids=TV3_066, TV3_069, TV3_070, TV3_071, TV3_072`

gate 后 final used IDs 为：

- `PV3_010, TV3_066, TV3_069, TV3_071, TV3_072`

自动合规结果：

- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`
- `retry_attempts=0`

## 4. PV3_009 / TV3_049 变化

gate 前：

- `PV3_009` 进入 final paths 和 final used IDs。
- `TV3_049` 进入 final triples / allowed IDs，并进入 final used IDs。

gate 后：

- `PV3_009` 从 `rerank_score=0.4252` 降到 `0.0752`，被过滤。
- `TV3_049` 从 `rerank_score=0.3844` 降到 `0.1344`，被过滤。
- final used IDs 不再包含 `PV3_009` 或 `TV3_049`。

结论：`PV3_009/TV3_049` 在 `QV3_014` 中被有效抑制，但这只是单样本结果，不能声称 gate 完全解决相邻主题证据问题。

## 5. TV3_025 变化

gate 前：

- `TV3_025` 进入 final triples / allowed IDs。
- `TV3_025` 进入 final used IDs。
- 该使用属于亚硝酸盐 topic-specific method boundary 向低溶氧证据边界题泛化。

gate 后：

- `TV3_025` 从 `rerank_score=0.3045` 降到 `0.0545`，被过滤。
- `PV3_003` 从 `0.3018` 降到 `0.0000`，不再扩大 allowed IDs。
- final used IDs 不再包含 `TV3_025`。

结论：本轮 `TV3_025` 没有继续作为主证据，也没有作为边界示例进入 final answer。

## 6. 改善点

主要改善：

- final path 从四条收窄为一条：`PV3_010`。
- allowed path 从 `PV3_003/PV3_006/PV3_009/PV3_010` 收窄为 `PV3_010`。
- `TV3_025`、`TV3_049` 不再进入 allowed/final used IDs。
- final answer 更集中于证据追溯、结构化证据不足、直接/间接证据区分和人工复核。
- 未出现 evidence ID 越界。
- retry 未触发。

## 7. 仍存在的问题

残留问题：

- topic hints 仍包含 `多因素复合胁迫`，只是 gate 后被压制，没有从 hint 生成层消除。
- `TV3_066` 和 `TV3_069` 仍来自 `多因素复合胁迫` topic；当前作为边界背景使用可接受，但需要继续观察是否在更大样本中造成场景词回流。
- final answer 仍包含低溶氧和投喂建议措辞，例如“适当限制投喂”“暂缓恢复常规投喂”“综合评估是否调整投喂强度”。这些没有形成参数化或自动控制建议，但仍需观察是否过度操作化。

## 8. 是否进入 question-15 或 30 题

如果继续推进，下一步最多考虑 question-15 targeted rerun。

不建议直接进入 30 题。

不建议直接进入 full。

本轮结果只说明 `QV3_014` 单样本在 gate 后改善，不能声称统计显著，也不能声称 gate 完全解决问题。
