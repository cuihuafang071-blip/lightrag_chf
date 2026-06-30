# v3.1 promptfix microfix-v3 候选方案

## 1. 候选修订目的

microfix-v3 候选方案用于解决 microfix-v2 question-15 sanity rerun 中残留的三个问题：

- topic-specific method boundary 被跨主题泛化；
- final answer 暴露内部校验语言；
- 证据边界题引入不必要场景词或错词噪声。

本文件只提出候选约束，不修改 runner，不运行 API。

## 2. 不修改内容

不修改：

- v2、v3 或 v3.1 知识源；
- `aquaculture_triples_v3_1_draft.tsv`；
- `aquaculture_reasoning_paths_v3_1_draft.md`；
- 已有 targeted、question-15、microfix 或 microfix-v2 结果文件；
- 既有 `--promptfix-targeted-v3-1`、`--promptfix-micro-v3-1`、`--promptfix-micro-v3-1-v2` 行为。

不运行：

- full；
- 30 题；
- state cases；
- 本轮 API rerun。

## 3. 需要解决的问题

### QV3_011

`TV3_025` 出现在低氧/投喂后溶氧下降题的 final used IDs 中。它没有主导回答，但体现出 topic-specific method boundary 向相邻主题泛化的倾向。

### QV3_012

final answer 出现“编造证据编号：TV3_050”。该表达属于内部校验语言泄露。虽然 `TV3_050` 是 allowed ID 且未构成 evidence ID 越界，但 final answer 不应暴露编号校验、invalid ID、retry 或幻觉诊断语言。

### QV3_014

`TV3_025` 被用于低氧限制投喂证据边界题的通用 method boundary 类比，且出现“脂溶氧”疑似场景词噪声。回答已声明该类比不是直接证据，但仍需进一步限制 topic-specific boundary evidence 的使用范围。

## 4. 候选 prompt 约束文本

以下文本为候选约束，后续如实施，应追加在 microfix-v2 约束之后。

```text
v3.1 promptfix microfix-v3 候选约束：

1. topic-specific method boundary 限制：
主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温、过滤或复合胁迫等具体主题，只能在对应主题或题目明确要求证据边界举例时使用。若当前题目只是需要说明证据不足，应优先用自然语言说明“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”，不要强行引用不属于本题主题的证据编号。

2. 跨主题 method boundary 使用说明：
若确需引用跨主题 method boundary，只能放在“证据边界与人工复核说明”中，并必须明确它是证据处理原则或类比背景，不是本题机制证据、风险起点或投喂建议主证据。跨主题 method boundary 不应进入核心证据链。

3. 内部校验语言禁止：
最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“hallucination”“retry”“校验失败”“越界编号”“不在 allowed 中”等内部校验语言。若证据不足，应面向用户表述为“当前结构化证据不足以支持更强结论”“该证据链仍需文献或专家复核”或“不能将候选边界写成已验证结论”。

4. 证据边界题场景词收敛：
对于证据边界、证据层级、方法解释类问题，应优先回答直接证据、间接证据、candidate upgrade、needs_review、method boundary 和人工复核之间的关系。除非题目明确要求，不要引入不必要的低氧、低温、亚硝酸盐、氨氮、过滤、残饵或复合胁迫场景词。

5. 场景词一致性自检：
生成 final answer 前检查关键场景词是否与题目和主路径一致。不得输出明显错词或混合词，例如把“低溶氧”写成“脂溶氧”，或把证据边界题误写成具体生产执行场景。

6. 建议措辞边界：
当题目是证据边界或证据层级解释时，不应给出生产执行方案。建议应保持为“候选解释”“保守解释”“人工复核后评估”，不得写成直接执行、自动控制或无需人工复核的建议。
```

## 5. 是否建议 targeted rerun

仅当决定实施 microfix-v3 时，建议后续 targeted rerun：

- `QV3_011,QV3_012,QV3_014`

理由：

- `QV3_012` 是明确问题样本，用于验证内部校验语言禁止是否生效。
- `QV3_014` 用于验证 topic-specific method boundary 限制和场景词收敛是否生效。
- `QV3_011` 用作回归样本，确认新的 method boundary 限制不会破坏低氧主线。

如果只做归档观察，也可以暂不实施 microfix-v3，不继续 prompt 叠加。

## 6. 是否进入 30 题

当前不建议进入 30 题。

建议路径：

1. 先确认是否接受 microfix-v3 候选约束；
2. 如接受，先做 targeted dry-run；
3. dry-run 通过后，只运行 `QV3_011,QV3_012,QV3_014` targeted API rerun；
4. targeted 结果稳定后，再考虑是否重跑 question-15；
5. question-15 稳定后，才考虑 30 题 sanity。

不建议从当前状态直接进入 full。

## 7. 结论边界

本文件只是候选方案，不代表已经实施 microfix-v3。

本轮不运行 API，不修改知识源，不覆盖已有结果。

不能声称 microfix-v2 或候选 microfix-v3 已完全解决问题。

不能声称 evidence-constrained 显著优于 structured。

不能外推为真实生产自动控制能力。

是否进入 microfix-v3 targeted rerun，需要基于 `QV3_011/QV3_012/QV3_014` 的人工复核结论另行决定。
