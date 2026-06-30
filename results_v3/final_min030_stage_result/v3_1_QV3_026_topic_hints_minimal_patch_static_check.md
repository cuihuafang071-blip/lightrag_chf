# v3.1 QV3_026 topic hints minimal patch static check

## 1. 检查对象

- `run_structured_path_tests_v3.py`
- `run_evidence_constrained_path_tests_v3.py`

## 2. 是否通过语法检查

通过。

执行命令：

```bash
.venv/bin/python -m py_compile run_structured_path_tests_v3.py run_evidence_constrained_path_tests_v3.py
```

该命令未运行 runner、dry-run、API 或任何实验样本。

## 3. diff 范围检查

实际修改文件：

- `run_structured_path_tests_v3.py`

实际修改函数：

- `topic_hints_for_record(record)`

当前工作区中的相关脚本未被 git 跟踪，`git diff -- run_structured_path_tests_v3.py run_evidence_constrained_path_tests_v3.py` 没有输出可用 diff。因此本报告采用人工范围检查：修改只出现在 `topic_hints_for_record(record)` 中新增的窄条件 topic hints 追加逻辑。

## 4. topic hints 修改检查

修改前问题：

```python
for keywords, topics in KEYWORD_TOPIC_HINTS:
    if any(keyword in query_text for keyword in keywords):
        for topic in topics:
            if topic not in hints:
                hints.append(topic)
return hints
```

修改后新增逻辑：

```python
primary_question_type = record.visible_fields.get("primary_question_type", "")
question = record.visible_fields.get("question", "")
if (
    primary_question_type == "water_feeding_coupling"
    and "高温" in question
    and any(keyword in question for keyword in ["低溶氧", "低氧", "溶解氧", "溶氧"])
):
    for topic in ["低溶氧与保守投喂", "增氧后少量试投"]:
        if topic not in hints:
            hints.append(topic)
return hints
```

检查结论：

- 使用窄条件：`primary_question_type == water_feeding_coupling`；
- 要求题干包含 `高温`；
- 要求题干同时包含 `低溶氧/低氧/溶解氧/溶氧` 之一；
- 只追加 `低溶氧与保守投喂` 和 `增氧后少量试投`；
- 保留顺序去重；
- 未把 `高温` 单独映射为 `pH-温度-氨氮交互`；
- 未修改 `PV3_006` 权重。

## 5. 禁止修改项检查

| item | modified | evidence |
|---|---|---|
| candidate TSV | no | 未修改 `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv` |
| 正式题库 | no | 未修改 `aquaculture_questions_v3.tsv` |
| triples | no | 未修改 `aquaculture_triples_v3.tsv` |
| reasoning paths | no | 未修改 `aquaculture_reasoning_paths_v3.md` |
| traceability gate | no | 未修改 `run_evidence_constrained_path_tests_v3.py` 中 gate 逻辑 |
| retrieval/rerank 主流程 | no | 未修改 `retrieve_with_topic_rerank()` 或 `rerank_by_topic()` |
| `PV3_006` 直接降权 | no | 未新增 path_id 降权规则 |
| 高温低氧 path/triple | no | 未新增知识源条目 |
| promptfix | no | 未修改 promptfix 文本 |
| retry | no | 未修改 retry 逻辑 |
| scoring | no | 未修改 scoring 规则 |
| evidence IDs | no | 未补写或编造 evidence IDs |
| `QV3_026` 题干 | no | 未修改 candidate TSV 或正式题库 |
| sample-level denylist | no | 未新增样本 denylist |

## 6. 预期样本行为

| sample_id | expected_topic_hints_or_behavior | basis |
|---|---|---|
| `QV3_026` | 命中 `低溶氧与保守投喂`, `增氧后少量试投` | `primary_question_type=water_feeding_coupling` 且题干含 `高温`、`低溶氧` |
| `QV3_026` | `PV3_001` 预期上升为更合适主路径 | topic match 加分应作用于 `低溶氧与保守投喂` |
| `QV3_026` | `PV3_005` 预期作为补充路径保留 | topic match 加分应作用于 `增氧后少量试投` |
| `QV3_026` | `PV3_006` 不因 patch 获得 topic match | patch 未加入 `pH-温度-氨氮交互` hint |
| `QV3_012` | 不应被本 patch 误伤 | 真正 pH/温度/氨氮交互题仍由既有规则处理 |
| `QV3_014/QV3_015` | gate 行为不应变化 | 本 patch 未修改 traceability gate |
| `QV3_016/QV3_024/QV3_027` | 不应因本 patch 触发新 topic hints，除非同时满足高温 + 低氧条件 | patch 条件限定在题干组合而非样本 denylist |

以上为静态预期，尚未通过 targeted dry-run 验证。

## 7. 可能副作用

- 包含 `高温` 和 `溶氧` 的其他 `water_feeding_coupling` 题也会命中低氧投喂 topic；这通常符合语义，但需要 targeted dry-run 验证。
- 如果未来题干只是泛泛提到 `溶氧`，但不是低氧风险，也可能获得低氧 topic hints；当前通过同时要求 `高温` 降低了误触发范围。
- 该 patch 不新增高温低氧专门 path，因此 `PV3_006` 仍可能作为背景候选出现；后续检查重点是它是否不再主导。

## 8. 是否可以进入下一步

明确判断：`可以进入 QV3_026 topic hints targeted dry-run`

## 9. 当前不能做的事情

当前仍不能：

- 运行 API；
- 进入 sanity25 全量 dry-run；
- 进入 30 题 sanity；
- 进入 full；
- 修改 candidate TSV 或正式题库；
- 修改 triples 或 reasoning paths；
- 声称 `QV3_026` 已修复；
- 声称 gate 已在 sanity25 全量稳定；
- 将 candidate TSV 视为正式题库。
