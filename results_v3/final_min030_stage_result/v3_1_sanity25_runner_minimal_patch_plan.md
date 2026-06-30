# v3.1 sanity25 runner minimal patch plan

## 1. 是否需要 patch

当前不需要 patch。

原因：`run_evidence_constrained_path_tests_v3.py` 已支持 `--questions` 参数，可指定外部 question TSV。runner 并非只能固定读取正式 `aquaculture_questions_v3.tsv`。

## 2. patch 目标

本轮不建议修改 runner。

如果后续人工决定增加别名参数，目标也只能是增加 question file 参数别名，例如 `--questions-file`，并映射到现有 `args.questions` 行为。但这不是当前必要修改。

## 3. 允许修改范围

当前无允许修改范围，因为不需要 patch。

若后续明确要求 patch，只应限制在：

- argparse 中新增 `--questions-file` 作为 `--questions` 的别名；
- 保持默认值仍为 `DEFAULT_QUESTIONS`；
- 保持 `read_questions(args.questions, ...)` 逻辑不变。

## 4. 禁止修改范围

即使后续执行最小 patch，也不得修改：

- retrieval/rerank 逻辑；
- promptfix 逻辑；
- evidence_traceability gate；
- retry 逻辑；
- scoring 或报告判定规则；
- triples；
- reasoning paths；
- 正式 `aquaculture_questions_v3.tsv`；
- candidate TSV；
- knowledge source；
- evidence ID 字段内容。

## 5. 建议新增参数

当前不建议新增参数。

如后续为了可读性需要别名，可考虑：

```text
--questions-file
```

并让它与现有 `--questions` 完全等价。不要引入新的读取分支。

## 6. 预期兼容行为

现有兼容行为已经满足 candidate TSV 的静态需求：

- 不传 `--questions` 时，默认读取 `DEFAULT_QUESTIONS`；
- 传入 `--questions <path>` 时，读取指定 TSV；
- `--sample-ids` 在读取 question file 后过滤；
- 输出报告记录实际 `questions_file`；
- retrieval/rerank 基于 `record.visible_fields` 和结构化 triples/paths，不依赖 gold evidence fields。

## 7. 不应改变的既有行为

不应改变：

- 当前 question-15 targeted rerun 的命令兼容性；
- 默认正式题库路径；
- sample ID missing check；
- `--skip-dotenv` 行为；
- dry-run/API 分支；
- allowed IDs 构建逻辑；
- final_invalid_used_ids 和 evidence_id_hallucination 判定；
- retry prompt 构造和 retry 次数；
- traceability gate 触发条件和 rerank 调整。

## 8. patch 后必须做的静态检查

如果后续仍决定 patch，应只做以下静态检查，不直接运行实验：

1. `--help` 中同时出现 `--questions` 和新增别名；
2. 默认值仍为 `DEFAULT_QUESTIONS`；
3. `args.questions` 仍传给 `read_questions()`；
4. 不出现新的 retrieval/rerank、promptfix、gate、retry、scoring diff；
5. 不读取 `.env`；
6. 不修改正式题库和 candidate TSV。

## 9. patch 后仍不能直接做的事情

即使未来增加参数别名，也不能直接运行 sanity25 API，不能运行 30 题 sanity，不能运行 full，不能把 candidate TSV 视为正式题库，不能补写或编造 evidence IDs。

## 10. 当前结论

不需要 patch。下一步可进入 `sanity25 dry-run 前置命令生成` 或继续做静态人工复核，但不能直接运行 sanity25。
