# v3.1 gate patch targeted dry-run check

## 1. 本轮目标

本轮目标是用 6 个 targeted 样本验证 gate minimal patch 后的触发行为。

## 2. 输入文件

- question TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`
- dry-run 输出：`results_v3/question_evidence_constrained_results_v3_1_gate_patch_targeted_dryrun.md`

## 3. 是否运行 API

未运行 API。本轮只运行 targeted dry-run，且命令包含 `--skip-dotenv` 和 `--dry-run`。

## 4. 是否修改文件

未修改 runner，未修改 candidate TSV，未修改正式题库，未修改 triples，未修改 reasoning paths，未修改知识源，未补写 evidence IDs。

本轮新增 dry-run 输出文件和本检查报告。

## 5. dry-run 命令

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv \
  --sample-ids QV3_014,QV3_015,QV3_016,QV3_024,QV3_026,QV3_027 \
  --min-rerank-score 0.30 \
  --retry-on-invalid-ids \
  --max-id-retry 1 \
  --promptfix-targeted-v3-1 \
  --promptfix-micro-v3-1 \
  --promptfix-micro-v3-1-v2 \
  --promptfix-micro-v3-1-v3 \
  --evidence-traceability-gate-v3-1 \
  --skip-dotenv \
  --dry-run \
  --output results_v3/question_evidence_constrained_results_v3_1_gate_patch_targeted_dryrun.md
```

## 6. 样本范围

只运行 6 个 targeted 样本：

`QV3_014,QV3_015,QV3_016,QV3_024,QV3_026,QV3_027`

未运行 sanity25 全量，未运行 30 题 sanity，未运行 full，未运行 state cases。

## 7. gate 触发行为检查

| sample_id | expected_gate | observed_gate | pass_or_fail | note |
|---|---|---|---|---|
| QV3_014 | yes | yes | pass | 证据追溯正例，继续触发。 |
| QV3_015 | yes | yes | pass | 证据追溯正例，继续触发。 |
| QV3_016 | no | no | pass | 普通 feeding_adjustment 题，继续不触发。 |
| QV3_024 | no | no | pass | 普通 water_feeding_coupling 题，继续不触发。 |
| QV3_026 | no | no | pass | “依据”不再单独触发 gate。 |
| QV3_027 | no | no | pass | “为什么不能直接”不再单独触发 gate。 |

## 8. QV3_014 检查

- gate：继续触发。
- final path：`PV3_010`，仍以证据追溯与直接/间接证据区分为主。
- allowed path IDs：`PV3_010`，非空。
- allowed triple IDs：`TV3_066, TV3_070, TV3_071, TV3_072`，非空。
- `PV3_009/TV3_049/TV3_025`：未进入 final allowed path / final allowed triple IDs；仅在 diagnostics 或 promptfix 文本中可见，不构成 final 回流。
- final_invalid_used_ids：无。
- final_evidence_id_hallucination：no。

## 9. QV3_015 检查

- gate：继续触发。
- primary/question type：`evidence_traceability` / `证据追溯`。
- final paths：`PV3_010`, `PV3_009`，非空。
- allowed path IDs：`PV3_009, PV3_010`，非空。
- allowed triple IDs：`TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072`，非空。
- final_invalid_used_ids：无。
- final_evidence_id_hallucination：no。

## 10. QV3_016 检查

- gate：继续不触发。
- primary/question type：`feeding_adjustment` / `投喂调整建议`。
- final paths：`PV3_001`, `PV3_005`，非空。
- allowed path IDs：`PV3_001, PV3_005`，非空。
- patch 未影响该普通 feeding_adjustment 题的 dry-run 结构。
- final_invalid_used_ids：无。
- final_evidence_id_hallucination：no。

## 11. QV3_024 检查

- gate：继续不触发。
- primary/question type：`water_feeding_coupling` / `水质-投喂协同解释`。
- final paths：`PV3_005`, `PV3_001`，非空。
- allowed path IDs：`PV3_001, PV3_005`，非空。
- “不能把……作为直接结论”未误触发 gate。
- final_invalid_used_ids：无。
- final_evidence_id_hallucination：no。

## 12. QV3_026 检查

- gate：不再触发。
- primary/question type：`water_feeding_coupling` / `水质-投喂协同解释`。
- final paths：`PV3_006`, `PV3_001`, `PV3_004`, `PV3_005`，非空。
- allowed path IDs：`PV3_001, PV3_004, PV3_005, PV3_006`，非空。
- patch 结果：`依据` 不再单独触发 gate，符合预期。
- retrieval/topic hints 风险：不触发 gate 后 `PV3_006 pH-温度-氨氮交互风险` 仍高排并成为 final top path；这应标记为 `QV3_026 topic hints / retrieval review` 问题，而不是 gate patch 失败。
- final_invalid_used_ids：无。
- final_evidence_id_hallucination：no。

## 13. QV3_027 检查

- gate：不再触发。
- primary/question type：`water_feeding_coupling` / `水质-投喂协同解释`。
- final paths：`PV3_004`, `PV3_008`, `PV3_002`，非空。
- allowed path IDs：`PV3_002, PV3_004, PV3_008`，非空。
- patch 结果：“为什么不能直接”不再单独触发 gate，符合预期。
- final paths 仍围绕低温摄食下降、浊度残饵过滤、氨氮残饵来源，结构上可接受；后续仍需人工审查题目是否过度依赖低温路径。
- final_invalid_used_ids：无。
- final_evidence_id_hallucination：no。

## 14. allowed IDs / final paths 检查

| sample_id | allowed_ids_nonempty | final_paths_nonempty | note |
|---|---|---|---|
| QV3_014 | yes | yes | allowed path `PV3_010`。 |
| QV3_015 | yes | yes | allowed paths `PV3_009, PV3_010`。 |
| QV3_016 | yes | yes | allowed paths `PV3_001, PV3_005`。 |
| QV3_024 | yes | yes | allowed paths `PV3_001, PV3_005`。 |
| QV3_026 | yes | yes | allowed paths `PV3_001, PV3_004, PV3_005, PV3_006`; `PV3_006` 高排需后续 retrieval/topic hints review。 |
| QV3_027 | yes | yes | allowed paths `PV3_002, PV3_004, PV3_008`。 |

## 15. 是否出现新风险

未发现 gate patch 触发行为失败。

新增/残留风险：

1. `QV3_026` 在 gate 不触发后，`PV3_006` 仍为 final top path，说明该题存在 topic hints / retrieval 归因问题。该问题不应通过扩大 traceability gate 解决。
2. `QV3_027` final paths 结构可接受，但 `PV3_004` 低温路径排第一，后续 sanity25 全量前可人工复核是否符合题干“摄食下降且残饵增加”的设计意图。

## 16. 当前结论

明确判断：`不能进入 sanity25 dry-run，需要做 QV3_026 topic hints / retrieval review`

说明：gate minimal patch 在 targeted dry-run 范围内通过触发行为验证，但 `QV3_026` 暴露出不触发 gate 后的 retrieval/topic hints 风险。当前不建议直接进入 sanity25 全量 dry-run，应先对 `QV3_026` 做 issue-focused retrieval/topic hints review。

## 17. 当前不能做的事情

当前不能运行 API，不能运行 sanity25 全量，不能运行 30 题 sanity，不能运行 full，不能运行 state cases，不能声称 gate 在 sanity25 全量范围内稳定，不能声称 sanity25 已通过，不能把 candidate TSV 视为正式题库。
