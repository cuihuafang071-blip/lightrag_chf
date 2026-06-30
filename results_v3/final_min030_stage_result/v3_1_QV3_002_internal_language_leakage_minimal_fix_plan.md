# v3.1 QV3_002 internal language leakage minimal fix plan

## 1. 问题定义

`QV3_002` 的 targeted API final answer 正文中出现了 `allowed IDs` 字样：

`PV3_006 有关 pH-温度-氨氮交互的风险提示虽然在 allowed IDs 列表中`

该文本不是证据编号本身，也不是正常的“证据边界”说明，而是将 runner/prompt 内部约束术语暴露给最终用户，属于内部语言泄漏。

## 2. 是否确认 final answer 泄漏

确认。

泄漏只在 `QV3_002` final answer 中确认；prompt、allowed IDs 展示区和 check report 中出现该词不作为本轮泄漏证据。

## 3. 可能原因

- prompt 中多次出现 allowed IDs 是否诱导模型复述：是。prompt 中既展示 `allowed IDs`，又多次使用 `allowed IDs` 解释约束，模型在说明 `PV3_006` 只是间接背景时复述了该内部术语。
- promptfix-micro-v3 是否已经禁止但执行不足：是。当前 promptfix-micro-v3 已写明最终回答不得输出 `allowed IDs`，但本次 final answer 仍出现该词，说明单条禁止语不能完全阻断。
- 输出结构第 5 部分“使用的证据编号”是否诱导模型解释 allowed IDs：可能。回答模板要求列出证据编号，同时 prompt 要求区分实际使用与 allowed 但未使用证据，容易诱导模型用 `allowed IDs` 解释相邻路径的地位。
- 是否是单样本偶发现象：目前只能判定为 targeted API 范围内的单样本泄漏。不能外推为全量系统性问题，也不能直接判定已修复。

## 4. 候选修复方案比较

| option | description | expected_effect | side_effect_risk | recommendation |
|---|---|---|---|---|
| A | 仅加强 prompt 中“不得出现 allowed IDs 字样”的用户可见语言约束，并给出替代表述，例如“若需说明边界，用‘当前检索证据’或‘相邻背景证据’”。 | 可降低复述概率，改动小。 | 当前 promptfix-micro-v3 已有禁令，单纯追加可能继续失效，并增加 prompt 堆叠。 | 可作为辅助，但不建议单独依赖。 |
| B | 后处理检测到内部语言泄漏时触发一次 retry，检测词包括 `allowed IDs`、`invalid ID`、`retry`、`dry-run`、`校验失败` 等。 | 对已知泄漏词更稳健，可只在 final answer 触发，避免扩大样本影响。 | 需要修改 retry/后处理逻辑；需控制只重写用户可见回答，不改变 retrieval/rerank、scoring 或 allowed IDs。 | 推荐作为最小有效修复方向。 |
| C | 只重跑 `QV3_002`，不改 prompt。 | 可验证是否偶发。 | 如果 prompt 诱因仍在，API rerun 可能再次泄漏；不能形成机制性防护。 | 不推荐作为唯一方案。 |
| D | 不修复，仅人工记录。 | 无工程改动。 | 不能进入 rescore，后续 sanity25/API 人工评分仍受阻。 | 不推荐。 |
| E | 扩大到全量 prompt 重写。 | 可能系统性降低内部术语暴露。 | 改动面过大，容易引入新副作用，不符合当前 targeted 修复阶段。 | 不推荐。 |

## 5. 推荐最小修复方案

`internal language leakage retry patch`

理由：当前 promptfix-micro-v3 已经明确禁止 `allowed IDs`，但仍出现泄漏，说明仅继续叠加 prompt 不够稳。更小而可验证的方案是在 final answer 后处理阶段检测内部语言泄漏词；若命中，则触发一次 targeted retry，要求保留证据编号合规性并将内部术语改写为用户可见表达，如“当前检索证据”“相邻背景证据”或“非本题主证据”。

## 6. 推荐修改范围

- runner：需要最小修改，仅增加 final answer 内部语言泄漏检测和 retry 触发条件。
- promptfix：可只新增 retry 修复提示，不建议继续堆叠主 prompt。
- retry：需要扩展为除 evidence ID invalid 外，也可对内部语言泄漏触发一次修复。
- scoring：不修改。
- output schema：不修改；如需记录，可复用已有风险提示字段或仅在报告中检查，不新增字段。
- candidate TSV：不修改。
- triples：不修改。
- reasoning paths：不修改。

## 7. 验证计划

如果进入最小 patch，建议先做 targeted dry-run，再由用户决定是否做 targeted API。建议最小验证样本：

```text
QV3_002,QV3_027,QV3_004
```

- `QV3_002`：泄漏样本，检查 final answer 是否移除 `allowed IDs` 等内部语言。
- `QV3_027`：刚修复 topic focus 的目标样本，检查 `PV3_008` 主导和多因素归因是否保持。
- `QV3_004`：真实低温回归样本，检查低温 topic hints 和 `PV3_004` 是否保持。

验证时重点检查：

- 不运行 full、30 题、state cases。
- 不修改 candidate TSV、正式题库、triples 或 reasoning paths。
- `QV3_002` 不再出现 `allowed IDs`、`retry`、`invalid ID`、`dry-run` 等内部词。
- 3 题 `final_invalid_used_ids` 均为 `无`。
- 3 题 `final_evidence_id_hallucination` 均为 `no`。
- 不引入具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。

## 8. 当前结论

`可以进入内部语言泄漏最小 patch`

本计划只说明下一步修复方向；本轮没有执行 patch、dry-run、API rerun、sanity25、30 题 sanity、full 或 state cases。
