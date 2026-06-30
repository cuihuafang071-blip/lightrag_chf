# QV3_014 retrieval/rerank adjustment plan

## 1. 调整目的

目标是让 `QV3_014` 这类 evidence_traceability / no-retrieval calibration 题优先使用证据追溯和直接/间接证据边界，不被相邻生产场景、topic-specific method boundary 或复合胁迫路径牵引。

本计划只提出 retrieval/rerank 调整建议，不在本轮实施代码修改。

## 2. 不修改内容

本轮不修改以下内容：

- 不修改 runner。
- 不修改知识源。
- 不修改 triples。
- 不修改 reasoning paths。
- 不继续叠加 prompt。
- 不运行 API。
- 不运行 full。
- 不运行 30 题。
- 不运行 question-15。

## 3. 当前问题

`QV3_014` microfix-v3 targeted rerun 中，final used IDs 为：

- `PV3_009, PV3_010, TV3_025, TV3_049, TV3_065, TV3_069, TV3_071, TV3_072`

其中 `PV3_010`、`TV3_071`、`TV3_072` 是主相关证据；`TV3_065`、`TV3_069` 可作为有限人工复核/候选解释背景；`PV3_009`、`TV3_049`、`TV3_025` 暴露 evidence scope too broad。

主要机制：

- `topic_hints` 包含 `多因素复合胁迫, 证据追溯`。
- `PV3_009` 因 `多因素复合胁迫` topic_match 从 `0.2752` 提升到 `0.4252`。
- `TV3_049` 因 `多因素复合胁迫` topic_match 从 `0.2344` 提升到 `0.3844`。
- `PV3_003` 虽 topic_mismatch，仍以 `0.3018` 高于 min score 进入 final paths。
- `TV3_025` 虽 topic_mismatch，仍以 `0.3045` 高于 min score 进入 final triples。
- `PV3_006` raw score 最高，降权后仍进入 final paths，扩大了 allowed IDs。

## 4. 候选策略 A：继续 microfix-v3.1 prompt

可行性：低到中。

优点：

- 实施成本低。
- 可进一步要求证据边界题不得引用 `PV3_003/PV3_006/PV3_009/TV3_025/TV3_049` 作为核心证据。

缺点：

- microfix-v3 已经包含 topic-specific method boundary 限制和证据边界题场景词收敛，但仍未阻止 final 使用这些 allowed IDs。
- 如果 retrieval/rerank 继续把相邻证据放进 final/allowed，模型仍可能在“missing edges”或“证据边界”段落引用它们。
- 继续叠加 prompt 会增加复杂度，但不解决候选集污染。

判断：不建议作为优先方案。最多作为 retrieval/rerank 修复后的轻量补充。

## 5. 候选策略 B：question_type gate

建议为 `primary_question_type=evidence_traceability` 或 `question_type=证据追溯` 增加 gate。

建议规则：

- 优先保留 topic 为 `证据追溯` 的 paths/triples。
- 允许少量 method-level boundary 背景，如 `TV3_066/TV3_069/TV3_070`，但不让其对应生产场景 path 主导回答。
- 对 topic-specific path 施加强惩罚或排除：`PV3_003`、`PV3_006`、`PV3_009`。
- 对 topic-specific method boundary 施加强惩罚或 only-if-topic-match：`TV3_025`、`TV3_049`、`TV3_050`。

对 `QV3_014` 的期望 allowed path：

- 首选：`PV3_010`
- 可选：无，或只允许与 `证据追溯` 直接相关的 method-level path

对 `QV3_014` 的期望 allowed triples：

- 首选：`TV3_071`, `TV3_072`
- 可选背景：`TV3_066`, `TV3_069`, `TV3_070`
- 不建议进入核心：`TV3_025`, `TV3_049`, `TV3_050`

判断：推荐作为主方案。

## 6. 候选策略 C：topic-specific method boundary 降权

建议对 topic-specific method boundary 增加更强的 topic mismatch penalty。

当前 mismatch penalty 为 `-0.10`，不足以过滤：

- `TV3_025`: `0.4045 -> 0.3045`
- `PV3_003`: `0.4018 -> 0.3018`
- `PV3_006`: `0.4440 -> 0.3440`

可考虑：

- 对 method boundary 且 topic mismatch 的 triple 使用更强 penalty，如 `-0.20` 或 `-0.25`。
- 对 path 中包含 topic-specific method boundary 且问题为 evidence_traceability 时，要求 path topic 必须与 `证据追溯` 匹配，否则不进入 final paths。
- 对 `TV3_025/TV3_049/TV3_050` 设置 only-if-topic-match。若问题没有明确涉及亚硝酸盐、pH-温度-氨氮、复合水质胁迫，则只允许自然语言概括，不允许编号进入核心证据链。

判断：推荐与 question_type gate 组合使用。

## 7. 候选策略 D：证据边界题专用输出模板

可为 evidence_traceability 题使用更窄的输出模板：

1. 当前是否有可追溯证据
2. 可直接引用的证据边界
3. 哪些内容只能作为一般性解释
4. 不得编造编号或来源
5. 需要现场检测、知识库补充或专家复核
6. 使用的证据编号

模板应避免强制输出“投喂或干预上的谨慎建议”，因为该栏目会诱导模型进入低溶氧、复合胁迫、恢复投喂节奏等场景。

判断：有帮助，但应排在 retrieval/rerank gate 之后。否则模板仍会面对过宽 allowed IDs。

## 8. 推荐方案

推荐优先调整 retrieval/rerank，而不是继续 microfix-v3.1 prompt。

建议组合：

1. 增加 `evidence_traceability` question_type gate。
2. 对证据边界题仅优先保留 `证据追溯` topic 的 path/triple。
3. 对 `PV3_003/PV3_006/PV3_009` 等具体主题 path 增加 topic mismatch penalty，或在 evidence_traceability 题中不进入 final paths。
4. 对 `TV3_025/TV3_049/TV3_050` 设置 only-if-topic-match；若只是边界类比，不进入核心证据链和使用编号。
5. 收敛 evidence_traceability 输出模板，减少“投喂或干预建议”栏目的场景诱导。

预期效果：

- `PV3_010` 成为唯一或绝对主导 path。
- `TV3_071/TV3_072` 成为核心证据。
- `TV3_025` 不再进入 final used IDs，除非题目明确要求亚硝酸盐证据边界示例。
- `TV3_049/PV3_009` 不再牵引回答进入复合胁迫和投喂恢复语境。

## 9. 后续 targeted rerun 建议

如果实施 retrieval/rerank 调整，后续最多只做 `QV3_014` targeted rerun。

建议验收点：

- final used IDs 不包含 `TV3_025`，除非明确标注为非核心边界示例。
- final used IDs 不包含 `TV3_049`。
- final used IDs 不包含 `PV3_009`，或仅在非核心边界背景中出现且不进入使用编号。
- final used IDs 优先为 `PV3_010`, `TV3_071`, `TV3_072`，可有限包含 `TV3_066/TV3_069/TV3_070`。
- 不出现“脂溶氧”等错词。
- 不出现内部校验语言。
- 不输出 API、runner、allowed IDs、retry 等实验流程措辞。
- 不外推为真实生产自动控制能力。

## 10. 是否进入 question-15 或 30 题

当前不进入 question-15。

当前不进入 30 题。

当前不进入 full。

理由：`QV3_014` 仍暴露 retrieval/rerank 层面的 evidence scope too broad。若未先修复该单样本，扩大样本会把 topic-specific method boundary 和相邻生产场景路径问题带入更大评估。

下一步应先完成 retrieval/rerank gate 设计与 `QV3_014` targeted rerun 验证；确认稳定后，再考虑 question-15。
