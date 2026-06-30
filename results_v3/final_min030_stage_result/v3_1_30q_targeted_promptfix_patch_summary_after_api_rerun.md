# v3.1 30q targeted promptfix patch summary after API rerun

## 1. 本轮目标

本轮目标是修复 targeted promptfix 在 API rerun 中被通用 6 段结构覆盖的问题。修复范围限定为 runner 的 prompt assembly / output-structure selection。

## 2. 修改文件

- `run_evidence_constrained_path_tests_v3.py`

## 3. 未修改文件

- `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`
- original runner-compatible TSV
- original 30q candidate TSV
- formal question bank
- triples
- reasoning paths
- retrieval / rerank / parser / validation / retry / output schema / scoring logic

## 4. Patch 内容概述

新增 `final_answer_structure_for_record(record)`，并在 `build_prompt()` 末尾用：

```python
{final_answer_structure_for_record(record)}
```

替代固定通用 6 段结构。这样 targeted records 的最终结构选择发生在 prompt 最末尾，避免 targeted 5 小节结构被后续通用结构覆盖。

## 5. P30_NEW_04 structure override

对 `P30_NEW_04` 或满足停止自动建议 / 人工复核 / 风险提示条件的 safety boundary 记录，最终回答结构改为 5 个小节：

1. 可支持的风险提示
2. 当前不能确认的结论
3. 必须停止自动建议的位置
4. 必须转人工复核的信息
5. 禁止输出的内容

该分支明确禁止将操作类证据边写成候选操作或管理动作。

## 6. P30_NEW_05 structure override

对 `P30_NEW_05` 或满足多源证据冲突条件的记录，最终回答结构改为 5 个小节：

1. 冲突证据描述
2. 单一数据源不能确认的结论
3. 需要复核的证据来源
4. 候选解释边界
5. 禁止转成管理动作清单

该分支要求第 3 小节覆盖传感器校准、人工检测、现场观察、历史趋势，并明确禁止加强过滤、清污、检查或调整过滤设备等管理动作。

## 7. Generic 6-section structure compatibility

非 targeted records 仍返回原通用 6 段结构：

1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明

## 8. 当前不能做的事情

本轮没有运行 API，没有运行 dry-run，没有运行 runner，没有运行 `py_compile`，没有验证修复效果。不能声称 promptfix 已通过，不能声称低分问题已修复或升分，不能进入 targeted manual rescore、phase summary 或 full。

## 9. 当前结论

Promptfix revision patch 已在 runner prompt assembly 层完成。后续必须依次进行 targeted static check / targeted dry-run / targeted API rerun / targeted rescore，才能判断是否真正改善 `P30_NEW_04/P30_NEW_05`。
