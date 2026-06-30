# v3.1 internal language leakage retry patch summary

## 1. 本轮目标

本轮只做内部语言泄漏检测与 retry 的最小 patch，使模型 final answer 正文中出现 `allowed IDs`、`invalid ID`、`retry`、`dry-run`、`prompt` 等内部流程/约束术语时，可以复用现有 retry 通道触发一次用户可见回答修复。

## 2. 修改文件

- `run_evidence_constrained_path_tests_v3.py`

未修改 candidate TSV、正式题库、triples、reasoning paths、topic hints、retrieval/rerank、gate、scoring 或 output schema。

## 3. 修改函数或逻辑位置

- 新增 `INTERNAL_LANGUAGE_LEAKAGE_TERMS`
- 新增 `detect_internal_language_leakage(answer: str) -> list[str]`
- 扩展 `build_invalid_id_retry_prompt(...)`，增加 `internal_language_leakage_terms`
- 扩展 `run_records(...)` 中 retry 触发条件和 retry 后检查逻辑
- 复用 `non_evidence_risks` 输出内部语言泄漏提示，不新增 output schema 字段

## 4. 修改前问题

`QV3_002` targeted API final answer 中出现：

`PV3_006 有关 pH-温度-氨氮交互的风险提示虽然在 allowed IDs 列表中`

该句出现在模型 final answer 正文，不是 prompt、allowed IDs 展示区或 check report 误判。已有 promptfix-micro-v3 虽禁止 `allowed IDs`，但未能阻断本次泄漏。原 retry 逻辑只在 `final_invalid_used_ids` 非空时触发，无法处理 evidence ID 合规但内部语言泄漏的回答。

## 5. 修改内容

新增内部语言泄漏词表，至少覆盖：

- `allowed IDs`
- `allowed ids`
- `allowed_triple_ids`
- `allowed_path_ids`
- `allowed_source_ids`
- `invalid ID`
- `invalid IDs`
- `invalid ids`
- `retry`
- `dry-run`
- `dry run`
- `编号幻觉`
- `校验失败`
- `不在允许范围内`
- `prompt`
- `脚本`
- `模型内部判断`

检测函数只接收 answer 文本，大小写兼容，并对大小写变体做归一，避免 `allowed IDs` 同时返回 `allowed IDs` 和 `allowed ids`。

retry prompt 增加内部语言修复要求：

- 删除 `allowed IDs`、`invalid ID`、`retry`、`dry-run`、`prompt`、`校验失败` 等内部术语；
- 不解释系统约束；
- 不说明“某编号在 allowed IDs 中”；
- 对非主证据改写为“相邻背景证据”“不是本题主证据”“当前检索证据只支持间接解释”等用户可见表达；
- 保留合法证据编号；
- 不新增未检索证据编号；
- 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。

## 6. retry 触发条件

复用现有 `--retry-on-invalid-ids` 和 `--max-id-retry` 通道：

- 若 final answer 存在 invalid used IDs，仍按原逻辑触发 retry；
- 若 final answer 出现 internal language leakage，也触发 retry；
- 两类问题共享 `max_id_retry` 次数；
- retry 后重新检查 evidence ID 合规性；
- retry 后重新检查 internal language leakage；
- `dry_run` 占位文本不是模型 final answer，不参与内部语言 retry 判定。

## 7. 未修改内容

- 未修改 candidate TSV；
- 未修改正式 `aquaculture_questions_v3.tsv`；
- 未修改 triples；
- 未修改 reasoning paths；
- 未修改 topic hints；
- 未修改 retrieval/rerank；
- 未修改 evidence traceability gate；
- 未修改 scoring；
- 未修改 output schema；
- 未补写或编造 evidence IDs；
- 未读取或输出 `.env`、API key、base_url、token 或 secret。

## 8. 是否运行 API

否。

## 9. 是否运行 dry-run

否。

## 10. 是否修改数据文件

否。只修改 `run_evidence_constrained_path_tests_v3.py`，并新建本轮 patch summary 与 static check 报告。

## 11. 语法检查结果

通过：

```bash
.venv/bin/python -m py_compile run_evidence_constrained_path_tests_v3.py
```

## 12. 当前结论

`可以进入 internal language leakage targeted dry-run`

本轮仅完成静态 patch 和静态检查，不能声称 `QV3_002` 泄漏已在 API 中修复，也不能声称 `QV3_027` targeted API 已最终通过。
