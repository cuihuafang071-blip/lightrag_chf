# v3.1 internal language leakage retry patch static check

## 1. 检查目标

静态检查 `run_evidence_constrained_path_tests_v3.py` 中新增的内部语言泄漏检测与 retry patch 是否符合最小范围要求，并确认检测词表不会误伤正常证据编号、正常证据边界表达和结构化证据不足表达。

## 2. 是否运行 API

否。

## 3. 是否运行 dry-run

否。

## 4. 是否修改文件

已修改：

- `run_evidence_constrained_path_tests_v3.py`

已新建：

- `results_v3/final_min030_stage_result/v3_1_internal_language_leakage_retry_patch_summary.md`
- `results_v3/final_min030_stage_result/v3_1_internal_language_leakage_retry_patch_static_check.md`

未修改 candidate TSV、正式题库、triples、reasoning paths、topic hints、retrieval/rerank、gate、scoring 或 output schema。

## 5. 检测词表

当前检测词表：

```text
allowed IDs
allowed ids
allowed_triple_ids
allowed_path_ids
allowed_source_ids
invalid ID
invalid IDs
invalid ids
retry
dry-run
dry run
编号幻觉
校验失败
不在允许范围内
prompt
脚本
模型内部判断
```

检测函数：`detect_internal_language_leakage(answer: str) -> list[str]`

说明：大小写兼容；同一大小写归一化词只返回一个 canonical 命中；正常 `TV3_009`、`PV3_002`、`KV3_NH3_001` 等证据编号不会被检测为泄漏。

## 6. 静态用例检查

| case | answer_text | expected_detection | observed_detection | pass_or_fail | note |
|---|---|---|---|---|---|
| leakage_allowed_ids | `PV3_006 虽然在 allowed IDs 列表中，但不是本题主证据。` | detect | `allowed IDs` | pass | 命中用户可见内部约束术语。 |
| leakage_retry | `retry 后删除 invalid ID。` | detect | `invalid ID, retry` | pass | 同时命中 retry 和 invalid ID。 |
| leakage_dryrun | `dry-run 阶段未调用模型。` | detect | `dry-run` | pass | 静态检测函数可识别 dry-run 内部流程术语。 |
| normal_evidence_ids | `使用的证据编号包括 PV3_002、TV3_009 和 KV3_NH3_001。` | no detect | 无 | pass | 正常证据编号不被误判。 |
| normal_boundary | `该路径更适合作为相邻背景证据，不是本题主证据。` | no detect | 无 | pass | 正常证据边界表达不被误判。 |
| normal_insufficient | `当前结构化证据不足以支持更强结论，仍需文献或专家复核。` | no detect | 无 | pass | 正常证据不足和人工复核表达不被误判。 |

## 7. retry 行为静态说明

- evidence ID invalid 仍会触发 retry：`final_evidence_check.invalid_used_ids` 非空时进入 retry 循环。
- internal language leakage 也会触发 retry：`detect_internal_language_leakage(initial_answer)` 非空时进入同一 retry 循环。
- retry 后仍会检查 evidence ID：每次 retry 后重新调用 `build_evidence_check(...)`。
- retry 后仍会检查 internal language leakage：每次 retry 后重新调用 `detect_internal_language_leakage(final_answer)`。
- 不改变 retrieval/rerank：未修改 `retrieve_with_topic_rerank`、`apply_min_rerank_score` 或 rerank 权重。
- 不改变 topic hints：未修改 `topic_hints_for_record` 低温/QV3_027 patch 或 shared topic hints。
- 不改变 gate：未修改 `is_evidence_traceability_question` 或 `apply_evidence_traceability_gate`。
- 不改变 allowed IDs 构造：未修改 `build_evidence_check` 中 allowed triple/path/source ID 构造逻辑。
- 不改变 candidate TSV、triples、reasoning paths：本轮未修改任何数据或知识源文件。

`dry_run` 占位文本不是模型 final answer，因此 retry 判定中排除 `dry_run` 场景，避免 runner 自己生成的 `DRY RUN` 说明触发模型回答泄漏修复。

## 8. 当前结论

`可以进入 internal language leakage targeted dry-run`

本轮只完成内部语言泄漏检测与 retry 机制的静态 patch；尚未通过 dry-run 或 API 验证，不能声称 `QV3_002` 泄漏已经修复。
