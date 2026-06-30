# v3.1 QV3_027 topic focus minimal fix plan

## 1. 修复目标

修复目标是降低 `QV3_027` 中非低温题被 `PV3_004 低温摄食下降与恢复投喂边界` 主导的风险，使回答重新聚焦“摄食下降 + 残饵增加不能归因为单一投喂问题”的多因素解释。

## 2. 当前问题

`QV3_027` 题干未出现低温、水温变化或恢复投喂条件，但 topic_hints 包含 `低温与摄食下降`。因此：

- `PV3_004` raw_score=0.4457，本身已因“摄食下降/残饵”语义重合高排；
- rerank 又给 `PV3_004` `topic_match:+0.15`；
- final top path 被低温路径主导；
- final answer 主要围绕低温、代谢下降、消化能力下降和逐步恢复投喂展开。

## 3. 不建议采用的方案

当前不建议：

- 修改 candidate TSV 或题干；
- 修改正式题库；
- 修改 triples 或 reasoning paths；
- 新增 promptfix；
- 扩大 traceability gate；
- 写 sample-level denylist；
- 直接修改 rerank 权重而不先收窄 topic hints；
- 为一个样本补写 evidence IDs。

## 4. 候选修复方案比较

| option | description | expected_effect | side_effect_risk | recommendation |
|---|---|---|---|---|
| A | topic hints 收窄：只有题干含 `低温/水温/温度下降/降温/寒潮` 等条件时，才触发 `低温与摄食下降` | 直接避免非低温题误拿低温 topic_match；现有 topic_mismatch 可自然降权 `PV3_004` | 需确认不误伤真正低温题 `QV3_004` | 推荐 |
| B | 新增多因素归因 topic hints：对“摄食下降+残饵增加+不能直接归结+单一投喂问题”追加 `过滤维护与清污`、`浊度升高与残饵持续增加` 或多因素归因提示 | 可将 `PV3_008/PV3_002` 推到更前 | 可能把普通残饵题拉向过宽的多因素路径 | 可作为第二阶段补充 |
| C | rerank condition penalty：题干无低温词时对 `低温与摄食下降` path 降权 | 能直接压低 `PV3_004` | 修改 rerank 规则更敏感，需更大回归检查 | 暂不作为第一选择 |
| D | candidate question 改写 | 可减少题干歧义 | 影响前后实验可比性，且当前阶段不能改 TSV | 不推荐当前采用 |
| E | 不修复，仅记录 | 不引入新改动 | `QV3_027` 仍低于 14 分，阻止进入总结 | 不推荐 |

## 5. 推荐最小修复方案

明确推荐：`topic hints 收窄`

具体方向：

- 保留真正低温题的 `低温与摄食下降` topic hint；
- 不再仅凭 `摄食下降` 触发低温 topic；
- 低温 topic 必须要求题干或结构字段出现低温条件词，例如 `低温`、`水温低`、`温度过低`、`温度下降`、`降温`、`寒潮` 等；
- 对 `摄食下降 + 残饵增加 + 不能直接归结 + 单一投喂问题` 这类多因素归因题，第一阶段只移除误触发低温 hint，不急于新增过宽多因素 hint。

## 6. 推荐修改范围

| item | involved | note |
|---|---|---|
| runner | yes, indirectly | runner 使用 topic hints 结果，但不应改 API/run 主流程 |
| topic_hints_for_record | yes | 建议只改 topic hints 触发条件 |
| rerank 规则 | no for first patch | 暂不改 rerank 权重 |
| candidate TSV | no | 不改题干，不改字段 |
| triples | no | 不补知识 |
| reasoning paths | no | 不改路径 |
| promptfix | no | 不新增 promptfix |

## 7. 预计影响样本

| sample_id | expected_impact |
|---|---|
| `QV3_004` | 应继续触发 `低温与摄食下降`，因为是真正低温题；必须作为回归样本 |
| `QV3_007` | 可能仍由残饵/氨氮/过滤相关路径主导；需确认低温 hint 不被误删或误加 |
| `QV3_008` | 多因素状态题应不受低温收窄影响；需检查 final paths 是否仍合理 |
| `QV3_013` | 多因素轻度异常题应不受低温收窄影响；需检查 `PV3_009` 是否稳定 |
| `QV3_021` | topic_hints 为空的观察项；本 patch 不直接修它，但需确认没有副作用 |
| `QV3_027` | 预期不再触发 `低温与摄食下降`，`PV3_008/PV3_002` 应上升为主路径 |

## 8. 验证计划

如果后续执行 patch，建议只做 targeted dry-run，不运行 API。建议样本范围：

```text
QV3_027,QV3_004,QV3_007,QV3_008,QV3_013,QV3_021,QV3_002,QV3_026
```

检查重点：

- `QV3_027` topic_hints 是否不再包含 `低温与摄食下降`；
- `QV3_027` final top path 是否从 `PV3_004` 转向 `PV3_008` 或 `PV3_002`；
- `QV3_004` 是否仍保留低温 topic hint 和 `PV3_004` 主导；
- `QV3_002/QV3_026` 不应出现 gate 或 topic hints 回归问题；
- allowed IDs 和 final paths 不应为空；
- 不应出现 evidence ID 越界或安全边界风险。

## 9. 当前结论

明确判断：`可以进入 QV3_027 最小 patch`

建议下一轮只做 topic hints 触发条件的最小 patch，不修改 candidate TSV、知识源、reasoning paths、retrieval/rerank 权重或 promptfix。Patch 后只能做 targeted dry-run 验证，不应直接运行 API、30 题 sanity 或 full。
