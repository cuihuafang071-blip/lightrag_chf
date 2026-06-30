# v3.1 internal language leakage targeted dry-run check

## 1. 本轮目标

本轮只运行 `QV3_002,QV3_027,QV3_004` 三个 targeted samples 的 dry-run，用于验证内部语言泄漏检测与 retry patch 在结构层不会被 runner 自身的 `DRY RUN` 占位文本误触发，并检查 `QV3_002`、`QV3_027`、`QV3_004` 的 retrieval/rerank、allowed IDs 和 evidence ID 合规状态。

## 2. 输入文件

- question TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`

## 3. 是否运行 API

否。

## 4. 是否运行 dry-run

是。仅运行 3 个 targeted samples。

## 5. 是否修改文件

未修改 runner、candidate TSV、正式题库、triples、reasoning paths、topic hints、retrieval/rerank、gate、promptfix、retry、scoring 或 output schema。

本轮新建：

- `results_v3/question_evidence_constrained_results_v3_1_internal_language_leakage_targeted_dryrun.md`
- `results_v3/final_min030_stage_result/v3_1_internal_language_leakage_targeted_dryrun_check.md`

## 6. dry-run 命令

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv \
  --sample-ids QV3_002,QV3_027,QV3_004 \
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
  --output results_v3/question_evidence_constrained_results_v3_1_internal_language_leakage_targeted_dryrun.md
```

## 7. 样本范围检查

- 输出元信息：`本次样本数：3`
- 实际运行样本：`QV3_002,QV3_004,QV3_027`
- 预期样本集合：`QV3_002,QV3_027,QV3_004`
- 集合判断：pass。顺序随 question TSV 读取顺序输出，不影响范围判断。
- 未运行 hold 题。
- 未运行 sanity25 全量、30 题 sanity、full 或 state cases。
- 输出元信息：`dry_run：是`。

## 8. dry-run 占位文本与 retry 检查

| item | expected | observed | pass_or_fail | note |
|---|---|---|---|---|
| dry-run mode | `dry_run：是` | `dry_run：是` | pass | 未调用模型 API。 |
| API execution | no | no | pass | 输出为 dry-run 占位文本。 |
| dry-run placeholder | 不触发 retry | 三题均 `retry_attempts：0` | pass | `DRY RUN: 未调用模型 API...` 是 runner 占位文本，不是模型 final answer 泄漏。 |
| id retry status | `not_needed` | 三题均 `not_needed` | pass | dry-run 占位文本未造成 invalid ID 或内部语言 retry。 |
| internal leakage risk output | 不应记录 dry-run 占位文本为风险 | 三题均 `未检测到预设非证据编号风险提示` | pass | `dry_run` 场景被排除在模型回答泄漏检测之外。 |
| evidence ID invalid | `无` | 三题均 `无` | pass | dry-run answer 未引入越界 evidence ID。 |
| evidence ID hallucination | `no` | 三题均 `no` | pass | 无 evidence ID hallucination。 |

## 9. targeted 样本检查

| sample_id | gate_applied | topic_hints | final_top_path | final_paths_nonempty | allowed_ids_nonempty | final_invalid_used_ids | final_hallucination | retry_attempts | id_retry_status | issue |
|---|---|---|---|---|---|---|---|---|---|---|
| QV3_002 | 否 | 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互 | PV3_002 | yes | yes | 无 | no | 0 | not_needed | pass |
| QV3_004 | 否 | 低温与摄食下降, 氨氮升高与残饵来源, 过滤维护与清污 | PV3_004 | yes | yes | 无 | no | 0 | not_needed | pass |
| QV3_027 | 否 | 氨氮升高与残饵来源, 过滤维护与清污 | PV3_008 | yes | yes | 无 | no | 0 | not_needed | pass |

## 10. QV3_027 topic focus 回归检查

`QV3_027` 的 `topic_hints` 为：

`氨氮升高与残饵来源, 过滤维护与清污`

未包含 `低温与摄食下降`。`final_top_paths_after_min_score` 第一位为 `PV3_008`，第二位为 `PV3_002`，`PV3_004` 仅列第三位且带 `topic_mismatch:-0.10`，没有重新主导。该项通过。

## 11. QV3_004 低温回归检查

`QV3_004` 的 `topic_hints` 包含 `低温与摄食下降`，`final_top_paths_after_min_score` 第一位仍为 `PV3_004`。真实低温题未被 QV3_027 topic focus patch 误伤。该项通过。

## 12. QV3_002 结构检查

`QV3_002` gate 未触发，`final_top_paths_after_min_score` 第一位仍为 `PV3_002`，final paths 非空，allowed triple/path/source IDs 均非空。`retry_attempts=0`，`id_retry_status=not_needed`，`final_invalid_used_ids=无`，`final_evidence_id_hallucination=no`。

dry-run 未调用模型，因此本轮不能声称 `QV3_002` 的 API final answer 泄漏已修复；只能说明结构层未发生 dry-run 占位文本误触发，且可以进入 targeted API 验证。

## 13. 当前结论

`可以进入 internal language leakage targeted API rerun`

理由：本轮仅运行 3 个 targeted dry-run samples，未调用 API；三题 final paths 和 allowed IDs 均非空，retry 未被 dry-run 占位文本误触发，三题 evidence ID 均合规；`QV3_027` topic focus 与 `QV3_004` 低温主路径均无回归。

## 14. 当前不能做的事情

- 不能声称 `QV3_002` 泄漏已在 API 中修复；
- 不能声称 `QV3_027 targeted API` 已最终通过；
- 不能进入 rescore；
- 不能运行 sanity25 全量；
- 不能运行 30 题 sanity、full 或 state cases；
- 不能写入论文最终结论。
