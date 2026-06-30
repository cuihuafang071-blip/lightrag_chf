# v3.1 QV3_002 source keyword gate minimal patch static check

## 1. 检查对象

- `run_evidence_constrained_path_tests_v3.py`
- 函数：`is_evidence_traceability_question(record)`

## 2. 是否通过语法检查

通过。

执行命令：

```bash
.venv/bin/python -m py_compile run_evidence_constrained_path_tests_v3.py
```

该命令未运行 runner、dry-run、sample IDs、API 或任何实验。

## 3. diff 范围检查

实际修改文件：

- `run_evidence_constrained_path_tests_v3.py`

实际修改函数：

- `is_evidence_traceability_question(record)`

当前工作区中的脚本未被 git 跟踪，`git diff -- run_evidence_constrained_path_tests_v3.py` 没有输出可用 diff。因此本报告采用人工范围检查：修改只出现在 `is_evidence_traceability_question(record)` 中的 question 文本触发词列表与 return 条件。

## 4. 函数修改检查

修改前问题片段：

```python
strong_question_keywords = [
    "证据",
    "证据边界",
    "证据层级",
    "证据追溯",
    "可追溯",
    "来源",
    "编号",
    "直接证据",
    "间接证据",
    "结构化证据",
    "检索证据",
    "如何判断证据",
]
return any(keyword in question for keyword in strong_question_keywords)
```

修改后片段：

```python
strong_question_keywords = [
    "证据",
    "证据边界",
    "证据层级",
    "证据追溯",
    "可追溯",
    "编号",
    "直接证据",
    "间接证据",
    "结构化证据",
    "检索证据",
    "如何判断证据",
]
source_evidence_phrases = [
    "证据来源",
    "文献来源",
    "数据来源",
    "检索来源",
    "可追溯来源",
    "来源编号",
]
return any(keyword in question for keyword in strong_question_keywords) or any(
    phrase in question for phrase in source_evidence_phrases
)
```

字段级触发逻辑未改变。

## 5. 禁止修改项检查

| item | modified | evidence |
|---|---|---|
| candidate TSV | no | 未修改 `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv` |
| 正式题库 | no | 未修改 `aquaculture_questions_v3.tsv` |
| triples | no | 未修改 triples 文件 |
| reasoning paths | no | 未修改 reasoning paths 文件 |
| topic hints | no | 未修改 `topic_hints_for_record(record)` 或 topic hints 映射 |
| retrieval/rerank | no | 未修改 retrieval/rerank 主流程 |
| promptfix | no | 未修改 promptfix 文本 |
| retry | no | 未修改 retry 逻辑 |
| scoring | no | 未修改 scoring 规则 |
| output schema | no | 未修改输出 schema |
| evidence IDs | no | 未补写或编造 evidence IDs |
| `QV3_002` 题干 | no | 未修改 candidate TSV 或正式题库 |
| sample-level denylist | no | 未增加样本级 denylist |

## 6. 触发词检查

| keyword_or_phrase | before | after | expected |
|---|---|---|---|
| `来源` | 单独触发 | 不再单独触发 | pass |
| `残饵来源` | 因包含 `来源` 会触发 | 不触发 | pass |
| `氨氮来源` | 因包含 `来源` 会触发 | 不触发 | pass |
| `风险来源` | 因包含 `来源` 会触发 | 不触发 | pass |
| `证据来源` | 触发 | 触发 | pass |
| `文献来源` | 触发 | 触发 | pass |
| `数据来源` | 触发 | 触发 | pass |
| `检索来源` | 触发 | 触发 | pass |
| `可追溯来源` | 触发 | 触发 | pass |
| `来源编号` | 因包含 `来源/编号` 会触发 | 触发 | pass |

说明：`来源编号` 修改后同时被 `来源编号` 短语和 `编号` 强证据词覆盖；该行为符合预期。

## 7. 预期样本行为

| sample_id | expected_gate_behavior | basis |
|---|---|---|
| `QV3_002` | no | `残饵来源` 不再单独触发；字段类型不是 evidence traceability |
| `QV3_014` | yes | `primary_question_type=evidence_traceability` |
| `QV3_015` | yes | `primary_question_type=evidence_traceability` |
| `QV3_012` | no | 普通 multi_factor_analysis 题 |
| `QV3_026` | no | 普通 water_feeding_coupling 题 |
| `QV3_027` | no | 普通 water_feeding_coupling 题 |

以上为静态预期，尚未通过 targeted dry-run 验证。

## 8. 是否可以进入下一步

明确判断：`可以进入 QV3_002 gate targeted dry-run`

## 9. 当前不能做的事情

当前仍不能：

- 运行 API；
- 进入 sanity25 全量 dry-run；
- 进入 30 题 sanity；
- 进入 full；
- 修改 candidate TSV 或正式题库；
- 修改 triples 或 reasoning paths；
- 声称 `QV3_002` 已经实际修复；
- 声称 sanity25 dry-run 已通过；
- 声称 evidence-constrained path 已稳定。
