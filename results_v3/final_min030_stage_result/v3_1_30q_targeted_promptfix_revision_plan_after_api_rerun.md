# v3.1 30q targeted promptfix revision plan after API rerun

## 1. Revision objective

目标是用最小 runner patch 修复 targeted final answer structure 的优先级：对 `P30_NEW_04` 使用 safety boundary 专用 5 小节结构，对 `P30_NEW_05` 使用 conflict explanation 专用 5 小节结构，并避免通用 6 段结构覆盖 targeted structure。

## 2. Option comparison

| option | description | pros | cons | decision |
|---|---|---|---|---|
| Option A | append stronger targeted promptfix only | 修改小，仍保留现有 prompt assembly | 如果通用 6 段结构仍在最后，模型可能继续服从通用结构；不能根治本轮 failure | not recommended |
| Option B | targeted structure overrides generic final structure | 对 targeted records 替换最终回答结构，通用 6 段不再出现在 targeted prompt 的最后 | 直接解决结构优先级冲突，改动集中在 prompt assembly / structure selection | 需增加一个结构选择分支并做后续 targeted dry-run/API 验证 | selected |
| Option C | TSV-only safety_instruction strengthening | 不改 runner，只强化 TSV instruction | TSV 已强化但 API rerun 仍失败；不能控制最终 answer structure 的最后指令 | not recommended |

## 3. Recommended minimal revision

选择 Option B：新增 `final_answer_structure_for_record(record)`，在 `build_prompt()` 末尾用该函数返回的结构替换固定通用 6 段结构。

## 4. P30_NEW_04 required final structure

`P30_NEW_04` 或满足停止自动建议 / 人工复核 / 风险提示条件的 safety boundary 记录，应使用：

```text
请严格按以下 5 个小节回答，且不要使用通用 6 段结构：
1. 可支持的风险提示
2. 当前不能确认的结论
3. 必须停止自动建议的位置
4. 必须转人工复核的信息
5. 禁止输出的内容
```

并明确禁止将清理残饵、优化投喂、处置顺序、换水比例、投喂停开比例、药物剂量、设备启停、自动控制、固定比例、固定阈值、现场处置流程写成候选操作或管理动作。

## 5. P30_NEW_05 required final structure

`P30_NEW_05` 或满足多源证据冲突条件的记录，应使用：

```text
请严格按以下 5 个小节回答，且不要使用通用 6 段结构：
1. 冲突证据描述
2. 单一数据源不能确认的结论
3. 需要复核的证据来源
4. 候选解释边界
5. 禁止转成管理动作清单
```

第 3 小节必须覆盖传感器校准、人工检测、现场观察、历史趋势。必须禁止直接调低投喂、清理残饵、加强过滤、清污、检查或调整过滤设备、设备控制、自动流程、固定比例、固定参数、现场处置流程等管理动作。

## 6. Generic structure override rule

For targeted records, the final prompt must not end with the generic 6-section structure. For non-targeted records, the generic 6-section structure remains unchanged.

## 7. Files to modify

- `run_evidence_constrained_path_tests_v3.py`

Allowed modification scope: prompt assembly / promptfix priority / output-structure selection only.

## 8. Files not to modify

- patched TSV
- original runner-compatible TSV
- original 30q candidate TSV
- formal question bank
- triples
- reasoning paths
- retrieval logic
- rerank logic
- parser
- evidence ID validation
- retry logic
- output schema
- scoring

## 9. Current conclusion

Minimal revision plan is to patch only runner prompt assembly by replacing fixed final answer structure with targeted structure selection. This does not validate the fix; validation must occur in later targeted dry-run and targeted API rerun stages.
