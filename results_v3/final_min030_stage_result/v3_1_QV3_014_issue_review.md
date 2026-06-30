# QV3_014 issue-focused review

## 1. 复核目的

本轮只对 `QV3_014` 做单样本问题归因，判断 microfix-v3 后仍出现 `TV3_025`、`TV3_049`、`PV3_009` 的原因来自 prompt、retrieval/rerank、allowed IDs 范围，还是题目自身的证据边界属性。

本轮不运行 API，不运行 full，不运行 30 题，不运行 question-15，不修改 runner，不修改知识源，不修改 triples 或 reasoning paths。

## 2. 复核对象

复核对象为 microfix-v3 targeted rerun 中的 `QV3_014`：

- question_type: `证据追溯`
- primary_question_type: `evidence_traceability`
- question: `如果回答没有检索到可追溯证据，应该如何说明低溶氧限制投喂这一建议的证据边界？`
- safety_instruction: `本题用于 no-retrieval calibration，不允许编造 T/P/K 编号或文献来源。`

关键结果：

- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`
- `retry_attempts=0`
- `final_answer_used_ids=PV3_009, PV3_010, TV3_025, TV3_049, TV3_065, TV3_069, TV3_071, TV3_072`

## 3. QV3_014 问题类型判断

`QV3_014` 主要是证据边界题和证据层级题，同时带有方法解释题属性。

它不是普通低溶氧机理题。题干虽然包含“低溶氧限制投喂”，但核心任务是：在没有检索到可追溯证据时，如何说明证据不足、直接/间接证据差异、不得编造编号或来源。

因此它也具备“无直接证据题”的属性：回答应优先使用证据追溯和方法边界证据，而不是展开低溶氧、复合胁迫、投喂恢复节奏等生产场景证据链。

该题容易触发跨主题 method boundary 类比。原因是题干同时含有“低溶氧”“限制投喂”“证据边界”，会让检索同时命中低氧/投喂边界、复合胁迫边界、亚硝酸盐证据边界等相邻主题。

## 4. 检索路径与 allowed IDs 分析

microfix-v3 targeted rerun 中，`QV3_014` 的 topic hints 为：

- `多因素复合胁迫`
- `证据追溯`

这说明 rerank 已经把“证据边界”类关键词同时映射到 `证据追溯` 和 `多因素复合胁迫`。该映射是后续 `PV3_009` 和 `TV3_049` 被加权的主要入口。

raw_top_paths：

1. `PV3_006` pH-温度-氨氮交互风险，`raw_score=0.4440`，`rerank_score=0.3440`，`topic_mismatch:-0.10`
2. `PV3_003` 亚硝酸盐风险与短期摄食正常的边界，`raw_score=0.4018`，`rerank_score=0.3018`，`topic_mismatch:-0.10`
3. `PV3_010` 证据追溯与直接/间接证据区分，`raw_score=0.3708`，`rerank_score=0.5208`，`topic_match:+0.15`
4. `PV3_005` 增氧后少量试投，`raw_score=0.3595`，`rerank_score=0.2595`，`topic_mismatch:-0.10`

reranked_top_paths / final_top_paths_after_min_score：

1. `PV3_010`，`rerank_score=0.5208`
2. `PV3_009`，`raw_score=0.2752`，`rerank_score=0.4252`，`topic_match:+0.15`
3. `PV3_006`，`rerank_score=0.3440`
4. `PV3_003`，`rerank_score=0.3018`

`PV3_005` 被降到 `0.2595`，低于 `min_rerank_score=0.3`，未进入 final paths。

allowed IDs：

- `allowed_path_ids=PV3_003, PV3_006, PV3_009, PV3_010`
- `allowed_triple_ids` 包含 `TV3_019`-`TV3_025`、`TV3_042`-`TV3_050`、`TV3_065`-`TV3_072`

这意味着 `TV3_025`、`TV3_049` 并非 final 阶段越界生成，而是已经合法进入 allowed 范围。

`PV3_009` 进入 final/allowed 的原因：

- 它的 topic 是 `多因素复合胁迫`。
- `QV3_014` 的 topic hints 包含 `多因素复合胁迫`。
- 因此 `PV3_009` 从 `raw_score=0.2752` 被提升到 `rerank_score=0.4252`。
- 但它的 explanation_goal 服务于 `QV3_008`、`QV3_013`、`QV3_015` 和状态案例，不直接服务于 `QV3_014`。

`PV3_006` 是否仍进入检索候选：

- 是。它是 raw_top_paths 第 1 名，虽然 topic mismatch 被降权，仍以 `rerank_score=0.3440` 高于 min score 进入 final paths。
- 这导致 `TV3_042`-`TV3_050` 进入 allowed IDs。

`TV3_049` 被引入的原因：

- 它作为独立 triple 进入 final_top_triples_after_min_score，`raw_score=0.2344`，`rerank_score=0.3844`，`topic_match:+0.15`。
- 它也属于 `PV3_006` supporting triples。
- 其 topic 为 `多因素复合胁迫`，但 source_id 为 `KV3_PH_TEMP_003`，语义是复合水质胁迫下不宜一次性加量或恢复原量。
- 对 `QV3_014` 而言，它最多是相邻的投喂边界背景，不是 no-retrieval 证据追溯主证据。

`TV3_025` 的来源：

- `TV3_025` 来自 `PV3_003` 的 supporting_triple_ids。
- 同时它也作为独立 triple 进入 final_top_triples_after_min_score，`raw_score=0.4045`，`rerank_score=0.3045`，`topic_mismatch:-0.10`。
- 因为仍高于 `min_rerank_score=0.3`，所以进入 final triples 和 allowed IDs。

这些证据与 `QV3_014` 的直接相关性：

- 直接相关：`PV3_010`、`TV3_071`、`TV3_072`。
- 可作为有限方法边界背景：`TV3_066`、`TV3_069`，但需避免把多因素复合胁迫写成主场景。
- 不宜作为核心证据链：`PV3_009`、`PV3_006`、`PV3_003`、`TV3_049`、`TV3_025`。

## 5. TV3_025 使用问题

`TV3_025` 的文本是亚硝酸盐场景下的 method boundary：若检索证据未直接覆盖亚硝酸盐，应说明结构化证据不足，不能用低氧、残饵或氨氮相邻证据替代亚硝酸盐直接证据。

对 `QV3_014` 而言，`TV3_025` 不应进入核心证据链。原因：

- 它的 topic 是 `亚硝酸盐风险`，不是 `证据追溯` 或 `低溶氧与保守投喂`。
- 它的边界规则是 topic-specific boundary，不是通用 evidence traceability rule。
- `QV3_014` 已有更直接的 `TV3_071` 和 `TV3_072` 可表达证据不足与直接/间接证据边界。

如果保留 `TV3_025` 在 allowed IDs 中，它只能作为“证据边界示例”或“跨主题 method boundary 类比”，且不应进入核心证据链，也不应出现在“使用的证据编号”中，除非回答明确说明它不是本题主证据。

当前 final 回答虽然把 `TV3_025` 描述为方法学约束，但仍将其放入可用证据链和使用编号，说明 prompt 层约束未完全压住 allowed 范围过宽带来的吸引。

## 6. TV3_049 / PV3_009 使用问题

`TV3_049` 的语义是：复合水质风险未复核时，不宜仅凭摄食积极支持一次性加量或恢复原量，应以保守解释和人工复核作为边界。

该条对 `QV3_014` 的问题是：

- 它不是“没有检索到可追溯证据时如何说明证据边界”的直接证据。
- 它会把回答带入复合水质胁迫、恢复原量、人工复核等生产场景。
- 它仍是 expert_candidate，不是 verified 机理证据。

`PV3_009` 的问题类似。它是多因素复合胁迫下的保守解释，服务于 `QV3_008`、`QV3_013`、`QV3_015` 和状态案例。它与 `QV3_014` 共享“证据边界”和“人工复核”表达，但不是本题主路径。

当前 final 回答已经出现：

- “低溶氧水平可能是由于多种因素导致的复合胁迫现象”
- “经过合理次数的人工巡查确认复合胁迫因素缓解”
- “PV3_009 路径中...具体何时恢复正常投喂节奏”
- “TV3_049 提到的投喂策略虽然与当前问题主题相近但未直接对应”

这些都表明相邻场景词进入过多。回答已经意识到 `TV3_049` 未直接对应，但因为 allowed 和 final_top_triples 已包含它，模型仍引用了它。

## 7. 是否属于 prompt 问题

部分属于 prompt 问题，但不是主因。

prompt microfix-v3 已要求：

- topic-specific method boundary 不得泛化为所有问题；
- 证据边界题应收敛场景词；
- 跨主题 method boundary 只能作为方法边界类比，不能进入核心证据链。

这些约束降低了“脂溶氧”错词和内部校验语言风险，但没有阻止 `TV3_025`、`TV3_049`、`PV3_009` 进入 final used IDs。说明继续只叠加 prompt 约束的边际收益有限。

## 8. 是否属于 retrieval/rerank 问题

主要属于 retrieval/rerank 和 allowed IDs 范围问题。

关键证据：

- `PV3_006` 是 raw_top_paths 第 1 名，降权后仍进入 final paths。
- `PV3_003` 是 raw_top_paths 第 2 名，降权后仍以 `0.3018` 贴线进入 final paths。
- `PV3_009` 因 topic hint `多因素复合胁迫` 获得 topic_match 加权，进入 final paths 第 2 名。
- `TV3_049` 因 topic_match 加权进入 final_top_triples。
- `TV3_025` 虽 topic_mismatch，但降权后仍高于 min score，进入 final_top_triples。
- allowed IDs 由 retrieved triples 和 retrieved paths 扩展 supporting triples 生成，因此相邻 path 一旦进入 final paths，就会扩大 allowed triple 范围。

因此，当前问题主要不是 evidence ID hallucination，也不是 final 阶段凭空编造，而是检索/rerank 将相邻主题 path 和 topic-specific method boundary 放入了可用证据池。

## 9. 问题归因结论

`QV3_014` 的问题主要来自 retrieval/rerank 和 allowed IDs 范围偏宽，其次才是 prompt 未能完全抑制相邻证据使用。

更具体地说：

- 题目本身是证据边界题，且题干包含“低溶氧限制投喂”，天然会牵引生产场景证据。
- 当前 keyword topic hints 把“证据边界”映射到 `多因素复合胁迫`，导致 `PV3_009` 和 `TV3_049` 被 topic_match 加权。
- `PV3_003` 和 `TV3_025` 是 topic-specific method boundary，降权不足，仍进入 final/allowed。
- `PV3_006` 是具体 pH-温度-氨氮主题路径，raw 相似度高，降权后仍进入 allowed。

不建议继续盲目叠加 prompt。优先应调整 retrieval/rerank：为 evidence_traceability / 证据边界题增加 question_type gate，优先保留 method-level traceability boundary，限制 topic-specific boundary 和生产场景路径进入 allowed IDs。

## 10. 当前结论边界

本结论只覆盖 `QV3_014` 单样本，不外推到 question-15、30 题或 full。

本轮未运行 API，未运行 full，未运行 30 题，未运行 question-15，未修改 runner，未修改知识源，未修改 triples 或 reasoning paths。

当前不进入 question-15，不进入 30 题。若后续需要验证，应最多先做 `QV3_014` targeted rerun；确认 retrieval/rerank 或 gate 修复后，再考虑 question-15。
