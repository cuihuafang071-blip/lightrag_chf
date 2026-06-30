# v3.1 QV3_026 topic hints / retrieval fix plan

## 1. 是否需要 fix

需要 fix。

`QV3_026` 在 gate 不触发后通过了触发行为检查，但 `topic_hints` 为空导致 `PV3_006 pH-温度-氨氮交互风险` 作为 final top path 高排。该问题不应通过扩大 traceability gate 解决。

## 2. 推荐方案

推荐方案 A：topic hints 映射最小补充。

优先在 topic hints 层补充“低溶氧”或“高温 + 低溶氧”问题到低氧投喂主题的映射，使 `PV3_001` 获得 topic match 加分，并使 `PV3_006` 在 pH/氨氮不匹配时不再保持主导。

不推荐当前阶段直接采用：

- 方案 B：全局 rerank 降权 `PV3_006`，规则更容易影响本来需要 `PV3_006` 的题；
- 方案 C：新增高温 + 低溶氧 + 投喂负荷 path，需先做来源核验；
- 方案 D：修改 `QV3_026` 题干或题型，容易掩盖检索问题。

## 3. 修改目标

后续如获准修改，应只让 `QV3_026` 或同类“高温 + 低溶氧 + 投喂风险”问题命中更合适的 topic hints：

- `低溶氧与保守投喂`
- `增氧后少量试投`，仅作为补充 topic

不应把该题映射为 `pH-温度-氨氮交互`，除非题干同时明确出现 pH 或氨氮。

## 4. 允许修改范围

建议后续只允许最小修改 topic hints 逻辑，例如：

- `run_structured_path_tests_v3.py` 中 `KEYWORD_TOPIC_HINTS` 的低氧关键词覆盖；
- 或 `topic_hints_for_record(record)` 中针对 `water_feeding_coupling` 且题干包含 `高温` 与 `低溶氧/低氧/溶解氧/溶氧` 的窄条件映射；
- 或 `QUESTION_TOPIC_HINTS` 中仅为 `QV3_026` 增加显式映射。

三种方式中，优先推荐窄条件映射或为低氧关键词补充 `低溶氧`、`溶氧`，避免样本级 denylist，也避免将高温单独映射到 pH-氨氮复合主题。

## 5. 禁止修改范围

后续 fix 不应修改：

- candidate TSV；
- 正式 `aquaculture_questions_v3.tsv`；
- `aquaculture_triples_v3.tsv`；
- `aquaculture_reasoning_paths_v3.md`；
- retrieval/rerank 主流程；
- traceability gate；
- promptfix；
- retry；
- scoring；
- output schema；
- evidence IDs。

不得临时新增未核验高温低氧知识，也不得补写或编造 evidence IDs。

## 6. 建议修改逻辑

建议逻辑之一：

```text
如果 primary_question_type == water_feeding_coupling，
且 question 同时包含高温，
且 question 包含低溶氧/低氧/溶解氧/溶氧之一，
则 topic_hints 增加：
- 低溶氧与保守投喂
- 增氧后少量试投
```

同时保留现有 question_id 显式映射和 keyword 映射行为。

如果选择更小的关键词修复，则可考虑将 `低溶氧`、`溶氧` 纳入低氧 topic hints 规则，但需检查是否会让非低氧题误命中。

## 7. 预期改善行为

预期后续 rerank 中：

- `PV3_001` 获得 `topic_match:+0.15`，成为 `QV3_026` 主路径；
- `PV3_005` 作为补充路径获得 topic match；
- `PV3_006` 在没有 pH/氨氮题干信号时不再主导；
- allowed IDs 仍非空；
- 不依赖 traceability gate 误触发；
- `QV3_014/QV3_015` 的 traceability gate 行为不应受影响。

## 8. 可能副作用

可能副作用包括：

- 如果把 `溶氧` 作为宽泛关键词，可能让部分“增氧后恢复投喂”或水质恢复题过多命中低氧 topic；
- 如果把 `高温` 单独映射，可能继续强化 `PV3_006` 或误伤高温但非低氧题；
- 如果用 question_id 显式映射，副作用最小，但泛化性较弱；
- 如果用 rerank 降权 `PV3_006`，可能影响 `QV3_012` 等真正涉及 pH/温度/氨氮交互的题。

## 9. 修复后必须做的检查

修复后不得直接 API。应先做 targeted dry-run，只覆盖必要样本：

- `QV3_026`：确认 topic hints 非空，`PV3_001` 主导，`PV3_006` 不再主导；
- `QV3_012`：确认真正的 pH-温度-氨氮交互题不被误伤；
- `QV3_014/QV3_015`：确认 traceability gate 正例继续触发；
- `QV3_016/QV3_024/QV3_027`：确认非 traceability 边界/水质-投喂题未被 gate 或 topic hints 误伤。

检查重点：

- final paths；
- allowed path IDs；
- allowed triple IDs；
- topic_hints；
- rerank_reason；
- `PV3_006` 是否只在匹配 pH/氨氮复合主题时主导；
- evidence ID 合规性；
- 是否出现回答过度操作化风险。

## 10. 修复后仍不能直接做的事情

修复后仍不能直接：

- 运行 API rerun；
- 进入 sanity25 全量 dry-run；
- 进入 30 题 sanity；
- 进入 full；
- 修改正式题库；
- 补写 evidence IDs；
- 声称 `QV3_026` 已修复；
- 声称 gate 已在 sanity25 全量稳定。

## 11. 当前结论

当前最小修复方向是：`需要最小补充 QV3_026 topic hints 映射`。

本轮只形成修复计划，未实际修改 runner、TSV、triples、reasoning paths 或知识源。
