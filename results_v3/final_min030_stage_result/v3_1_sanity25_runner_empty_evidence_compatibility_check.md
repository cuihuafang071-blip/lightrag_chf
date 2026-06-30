# v3.1 sanity25 runner empty-evidence compatibility check

## 1. 本轮目标

本轮只检查 `run_evidence_constrained_path_tests_v3.py` 对独立 candidate question TSV 和空 evidence ID 字段的静态兼容性。

本轮不是实验运行，不是 dry-run，不是 API rerun，不是 sanity25，不是 30 题 sanity，不是 full，也不是正式题库写入。

## 2. 检查对象

- `run_evidence_constrained_path_tests_v3.py`
- `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- `results_v3/final_min030_stage_result/v3_1_sanity25_candidate_sample_ids.txt`
- `results_v3/final_min030_stage_result/v3_1_sanity25_candidate_tsv_static_check.md`
- `results_v3/final_min030_stage_result/v3_1_sanity25_candidate_tsv_generation_summary.md`

## 3. 是否运行实验

未运行任何实验。未运行 sample，未运行 dry-run，未运行 API rerun，未运行 sanity25，未运行 30 题 sanity，未运行 full，未运行 state cases。

执行过的 `--help` 仅用于查看参数；没有提供 `--sample-ids`、`--dry-run`、`--output` 或任何实验参数。

## 4. 是否修改文件

未修改 runner，未修改正式题库，未修改 candidate TSV，未修改 triples，未修改 reasoning paths，未补写 evidence IDs，未读取或输出 `.env`。

## 5. question file 参数检查

| item | result | evidence |
|---|---|---|
| 是否支持指定外部 question TSV | 支持 | `parse_args()` 中存在 `parser.add_argument("--questions", type=Path, default=DEFAULT_QUESTIONS)`；`--help` 输出包含 `--questions QUESTIONS`。 |
| 参数名 | `--questions` | help 输出为 `run_evidence_constrained_path_tests_v3.py ... [--questions QUESTIONS]`。 |
| 是否只有固定正式 TSV | 否 | runner 在 `async_main()` 中调用 `read_questions(args.questions, ...)`，并在报告中写入 `questions_file=args.questions`。 |
| 默认读取来源 | `DEFAULT_QUESTIONS` | runner 本身没有硬编码字符串 `aquaculture_questions_v3.tsv`，而是从 `run_structured_path_tests_v3` 导入 `DEFAULT_QUESTIONS`。 |
| 是否已有 `--questions-file` / `--question-file` / `--questions-path` / `--input-questions` | 未发现 | 当前可用参数是 `--questions`，未发现其他别名。 |
| 后续运行 candidate TSV 是否需要最小 patch | 不需要为 question file 参数做 patch | 可以通过 `--questions results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv` 指定独立 candidate TSV。 |

## 6. 空 evidence ID 字段处理

| field | empty_allowed | runner_behavior | risk |
|---|---|---|---|
| `required_triple_ids` | 静态看可为空 | runner 中未直接读取该字段；prompt 可见字段只来自 `record.visible_fields`，allowed IDs 由检索到的 triples/paths 生成。 | 需要确认 `read_questions()` 对空 hidden 字段不做非空校验；runner 本文件未显示非空校验。 |
| `required_path_ids` | 静态看可为空 | runner 中未直接读取该字段；不参与 retrieval、allowed IDs、retry 或 hallucination check。 | 同上，解析兼容性由导入的 `read_questions()` 决定。 |
| `related_triple_ids` | 静态看可为空 | runner 中未直接读取该字段；不进入 prompt、不进入 query、不进入 allowed ID 集合。 | 同上。 |
| `related_path_ids` | 静态看可为空 | runner 中未直接读取该字段；不进入 prompt、不进入 query、不进入 allowed ID 集合。 | 同上。 |

candidate TSV 的新增 10 题四个 evidence ID 字段均为空，且 TSV 每行字段数一致。空字段是有意保留，用于避免伪造 evidence IDs。

## 7. 对 allowed IDs 的影响

runner 的 `build_evidence_check()` 只从以下对象生成 allowed IDs：

- 检索到的 triples 的 `triple_id`
- 检索到的 triples 的 `source_id`
- 检索到的 paths 的 `path_id`
- 检索到的 paths 的 `supporting_triple_ids`
- supporting triples 对应的 `source_id`

因此，`required_triple_ids`、`required_path_ids`、`related_triple_ids`、`related_path_ids` 为空不会直接导致 allowed IDs 为空。allowed IDs 是否为空取决于 retrieval/rerank 后是否有 retrieved triples/paths，而不是 question TSV 的 gold evidence 字段。

## 8. 对 final_invalid_used_ids 的影响

`final_invalid_used_ids` 来自 `build_evidence_check()`：先从 final answer 提取 TV3/PV3/KV3 等 evidence IDs，再与 retrieval 生成的 allowed IDs 比较。

空 evidence ID 字段不会把新增题的 allowed IDs 置空，也不会把 gold evidence 作为校验基准。因此：

- 不会因为 `required_*` / `related_*` 为空而自动误判 final answer invalid；
- 若回答引用了未检索到的 ID，仍会被判为 invalid；
- 若回答没有引用 ID，则 `final_invalid_used_ids` 为 `无`；
- 若检索 allowed IDs 非空且回答只引用 allowed IDs，则不会触发 hallucination 风险。

## 9. 对 retry 的影响

retry 逻辑只依赖 `final_evidence_check.invalid_used_ids`：

- 如果没有 invalid IDs，`id_retry_status = "not_needed"`；
- 如果有 invalid IDs，才构造 retry prompt；
- retry prompt 使用当前 allowed IDs 和 invalid IDs，不读取 `required_*` / `related_*` 字段。

因此，空 evidence ID 字段本身不会导致 retry 机制异常。真正风险是检索结果与题目不匹配时，allowed IDs 可能与答案意图不一致，但这属于 retrieval/rerank 质量问题，不是空字段解析问题。

## 10. 对 evidence_traceability gate 的影响

gate 触发由 `is_evidence_traceability_question(record)` 判断，读取：

- `primary_question_type`
- `question_type`
- `question`

gate 上下文 `_traceability_gate_context(record)` 也只拼接 `question_type`、`primary_question_type`、`question`。

因此，空 `required_*` / `related_*` 字段不会影响 evidence_traceability gate 触发。

## 11. 是否支持直接读取 candidate TSV

静态结论：支持通过 `--questions` 指定 candidate TSV。

但当前仍不建议直接运行 sanity25。原因不是 question file 参数缺失，而是：

1. 本轮没有执行 `read_questions()` 的实际解析测试；
2. 新增 10 题 evidence ID 字段为空，后续运行前应确认 `read_questions()` 对空 hidden fields 的兼容性；
3. 需要先人工复核 candidate TSV 和 sample IDs；
4. 需要明确后续若运行，只能先做前置命令生成或静态人工复核，而不是直接 API。

## 12. 当前风险判断

1. `--questions` 参数已存在，不需要为了 candidate TSV 增加新参数。
2. runner 本文件没有使用空 evidence ID 字段生成 allowed IDs，也没有基于这些字段做 final_invalid_used_ids 或 retry 判断。
3. 空 evidence ID 字段不会影响 question 文本、question_type、primary_question_type、topic hints、retrieval/rerank 或 gate 的静态逻辑。
4. 剩余风险是导入的 `read_questions()` 解析函数是否允许空 hidden fields；本轮按输入文件限制未读取其实现，也未运行解析测试。

## 13. 下一步建议

明确判断：`可以进入 sanity25 dry-run 前置命令生成`

该判断只表示可以准备下一阶段命令草案或做进一步静态人工复核；不表示可以直接运行 sanity25 API，也不表示 candidate TSV 是正式题库。

## 14. 当前不能做的事情

当前不能运行 dry-run，不能运行 API，不能运行 sanity25，不能运行 30 题 sanity，不能运行 full，不能修改 runner，不能修改正式题库，不能补写 evidence IDs，不能声称 candidate TSV 已经是正式题库，不能声称 evidence-constrained path 或 gate 已稳定。
