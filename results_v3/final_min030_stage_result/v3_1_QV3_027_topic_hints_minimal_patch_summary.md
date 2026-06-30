# v3.1 QV3_027 topic hints minimal patch summary

## 1. 本轮目标

本轮只做 `QV3_027` 相关的低温 topic hint 触发条件最小 patch，目标是避免非低温题仅因 `摄食下降/残饵增加` 命中 `低温与摄食下降`，从而使 `PV3_004` 获得不应有的 `topic_match`。

## 2. 修改文件

修改文件：

- `run_evidence_constrained_path_tests_v3.py`

未修改：

- `run_structured_path_tests_v3.py`
- candidate TSV
- 正式题库
- triples
- reasoning paths
- gate / rerank 权重 / promptfix / retry / scoring

## 3. 修改函数

`run_evidence_constrained_path_tests_v3.py` 原先从 `run_structured_path_tests_v3.py` 直接导入 `topic_hints_for_record`，本文件内没有本地定义。

本轮为遵守“只修改 evidence runner”的范围，将导入函数改为私有别名：

```python
topic_hints_for_record as base_topic_hints_for_record
```

并在 `run_evidence_constrained_path_tests_v3.py` 中新增本地同名 wrapper：

```python
def topic_hints_for_record(record: QuestionRecord) -> list[str]:
    ...
```

该 wrapper 只过滤 `低温与摄食下降` 的误触发，不改其他 topic hints。

## 4. 修改前问题

`QV3_027` 题干为：

`摄食下降且残饵增加时，为什么不能直接把原因归结为单一投喂问题？`

该题未出现低温、水温变化、降温、寒潮等条件，但 topic_hints 包含 `低温与摄食下降`，导致：

- `PV3_004` raw_score=0.4457；
- `PV3_004` 又获得 `topic_match:+0.15`；
- final top path 变为 `PV3_004`；
- final answer 被低温路径主导。

## 5. 修改内容

新增低温条件词列表：

```python
low_temp_condition_terms = [
    "低温",
    "水温低",
    "水温偏低",
    "温度过低",
    "温度偏低",
    "水温下降",
    "温度下降",
    "降温",
    "寒潮",
    "低水温",
]
```

过滤逻辑：

- 先调用 shared `base_topic_hints_for_record(record)` 保留原有 hints 生成逻辑；
- 拼接 `question_type`、`primary_question_type`、`question`；
- 如果 hints 中存在 `低温与摄食下降`，但上述文本中没有低温条件词，则移除该 hint；
- 不移除其他 hints；
- 不新增多因素 hints；
- 不写 sample-level denylist。

## 6. 未修改内容

本轮未修改：

- retrieval/rerank 权重；
- evidence traceability gate；
- promptfix；
- retry；
- scoring；
- output schema；
- candidate TSV；
- 正式题库；
- triples；
- reasoning paths；
- 任何题干；
- evidence IDs。

## 7. 是否运行 API

否。

## 8. 是否运行 dry-run

否。

## 9. 是否修改数据文件

否。未修改任何 TSV、triples、reasoning paths 或知识源。

## 10. 语法检查结果

通过。

执行的检查：

```bash
.venv/bin/python -m py_compile run_evidence_constrained_path_tests_v3.py
```

结果：退出码 0。

## 11. 当前结论

明确判断：`可以进入 QV3_027 targeted dry-run`

说明：本轮只完成静态 patch 和语法检查，不能声称 `QV3_027` 已修复。下一步应只做 targeted dry-run，建议覆盖 `QV3_027,QV3_004,QV3_007,QV3_008,QV3_013,QV3_021,QV3_002,QV3_026`，验证低温 hint 收窄是否生效以及是否误伤真实低温题。
