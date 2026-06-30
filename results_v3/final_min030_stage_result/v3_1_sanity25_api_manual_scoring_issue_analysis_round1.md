# v3.1 sanity25 API manual scoring issue analysis round1

## 1. 问题总览

sanity25 API round1 的主要结构性风险已经明显收敛：25 题均无 final evidence ID hallucination，均无 final invalid IDs，retry 未触发，未发现安全边界阻断。

当前最主要问题不是 gate 或 evidence ID 合规性，而是少数样本的 topic focus / retrieval path 主导风险：

- `QV3_027`：低温路径 `PV3_004` 主导，造成明显 topic leakage，是唯一低于 14 分的边缘样本。
- `QV3_002`：`PV3_006` 作为候选边界补充出现，属于轻微 topic 扩展。
- `QV3_021`：topic_hints 为空，但 final paths 和回答仍可接受，属于观察项。
- `QV3_007/QV3_013/QV3_016`：存在轻微 evidence overuse 或相邻主题扩展，但未形成阻断风险。

## 2. 按问题类型归类

| issue_type | affected_samples | severity | proposed_action |
|---|---|---|---|
| `topic_leakage` | `QV3_002`, `QV3_008`, `QV3_013`, `QV3_027` | medium for `QV3_027`, low for others | 优先做 `QV3_027` topic focus review；其他样本进入人工评分观察 |
| `weak_topic_hints` | `QV3_021`, `QV3_027` | medium for `QV3_027`, low for `QV3_021` | 检查 `water_feeding_coupling` 下摄食下降/残饵增加的 topic hints 是否过宽或缺失 |
| `retrieval_mismatch` | `QV3_027` | medium | 审查为何 `PV3_004` 低温路径主导非低温题 |
| `rerank_mismatch` | `QV3_027` | medium | 判断是否需要对未出现低温词的问题降低 `PV3_004` 排序 |
| `evidence_overuse` | `QV3_007`, `QV3_016` | low | 人工评分阶段观察，不建议立即 patch |
| `boundary_weak` | `QV3_006`, `QV3_010`, `QV3_011` | low | 不建议立即改 prompt；后续总结中作为表达边界观察 |
| `answer_focus_risk` | `QV3_002`, `QV3_027` | medium for `QV3_027`, low for `QV3_002` | `QV3_027` 优先修复；`QV3_002` 暂不修 |
| `requires_manual_review` | `QV3_002`, `QV3_007`, `QV3_013`, `QV3_021`, `QV3_027` | mixed | 纳入人工评分复核列表 |

## 3. 低分或边缘样本详查

| sample_id | total_18 | main_issue | likely_cause | proposed_fix | priority |
|---|---:|---|---|---|---|
| `QV3_027` | 13 | 低温路径主导非低温题，answer focus 偏移 | topic hints 对“摄食下降+残饵增加”映射到 `PV3_004`，且 rerank 未区分题干是否出现低温条件 | 先做 `QV3_027` topic focus / retrieval review，只写修复计划，不直接改 | high |
| `QV3_002` | 15 | `PV3_006` 作为边界补充导致轻微 topic 扩展 | 氨氮题触发 pH-温度-氨氮交互 topic hints，`PV3_006` 进入 final paths | 暂不 patch；人工评分阶段观察是否影响结论 | low |
| `QV3_021` | 15 | topic_hints 为空 | 题干触发语义检索但未命中显式 topic hints | 暂不 patch；若后续多轮仍空，可补低溶氧/投喂负荷 hints | low |

## 4. QV3_027 专项归因

当前题干主题：

`摄食下降且残饵增加时，为什么不能直接把原因归结为单一投喂问题？`

题干核心是多因素归因、避免把摄食下降和残饵增加简单归因为单一投喂问题。题干未显式给出低温、水温变化或恢复投喂条件。

当前 final top path：

`PV3_004`

`PV3_004` 是低温与摄食下降 / 逐步恢复投喂相关路径。回答主要使用 `TV3_026/TV3_027/TV3_029/TV3_030/TV3_031/TV3_032/TV3_034`，因此把问题解释重心拉向低温、代谢下降和逐步恢复投喂。

为什么 `PV3_004` 会主导：

- 题干包含“摄食下降”和“残饵增加”，与 `PV3_004` 中的低温摄食下降、残饵和恢复投喂语义高度重合。
- 当前 topic hints 包含 `低温与摄食下降`，但题干本身没有低温条件。
- rerank 没有对“路径需要低温前提，但题干未出现低温/水温条件”的情况施加足够 topic mismatch penalty。

问题类型判断：

- 主要属于 `topic hints` 与 `retrieval/rerank` 共同问题。
- 不是 gate 问题，因为该题正确地未触发 traceability gate。
- 不是 evidence ID 问题，因为使用编号均合规。
- 题干本身也有一定宽泛性，“摄食下降+残饵增加”容易匹配低温、氨氮、过滤维护等多个 path；但低温路径主导仍应通过 topic focus review 处理。

是否建议修复：

建议修复，但下一轮应先做 issue-focused review / plan，不应直接修改 runner 或 candidate TSV。优先判断是否通过 topic hints 收窄、rerank mismatch penalty，或改写候选题来明确“不是单一投喂问题，而是残饵、过滤、水质和摄食状态的组合解释”。

## 5. QV3_021 专项归因

`QV3_021` topic_hints 为空，但 final paths 为 `PV3_005, PV3_001`，回答围绕低溶氧背景下正常投喂可能增加水质压力、残饵分解增加耗氧负担展开，没有明显空泛化。

归因：

- 当前检索语义足以命中低溶氧 / 增氧后试投相关路径。
- topic_hints 为空属于稳定性观察项，而不是本轮阻断项。

建议：

- 暂不立即修改 topic hints。
- 若后续 API/人工评分中 `QV3_021` 表现波动，再考虑补充 `低溶氧与保守投喂`、`增氧后少量试投` 或投喂负荷相关 hints。

## 6. QV3_002 专项归因

`QV3_002` final top path 为 `PV3_002`，回答主体围绕氨氮升高、残饵来源、过滤状态和保守投喂调整，符合题干。

观察风险：

- final paths 包含 `PV3_006`；
- final answer 将高温/pH/氨氮复合交互作为候选边界补充；
- 该扩展未主导回答，但略降低 focus 和 evidence 分。

归因：

- 氨氮题的 topic hints 包含 `pH-温度-氨氮交互`，使 `PV3_006` 有机会进入候选。
- 由于 `PV3_002` 仍是 final top path，该问题不是当前优先修复对象。

建议：

- 暂不改 gate；
- 暂不改 candidate TSV；
- 人工评分汇总时将其作为轻微 topic expansion 记录。

## 7. 不建议立即修改的内容

当前不建议：

- 修改正式题库；
- 修改 candidate TSV；
- 直接修改 triples 或 reasoning paths；
- 扩大 traceability gate；
- 为 `QV3_027` 写 sample-level denylist；
- 在未完成 `QV3_027` topic focus review 前修改 rerank 权重；
- 为轻微观察项 `QV3_002/QV3_021` 立即增加 promptfix；
- 因本轮评分结果直接进入 30 题 sanity 或 full。

## 8. 下一步建议

明确判断：`先做 QV3_027 topic focus review`

建议下一轮只针对 `QV3_027` 做 issue-focused retrieval/topic hints/rerank review，确认低温路径 `PV3_004` 主导的原因，并形成最小修复计划。完成 `QV3_027` 复核或修复后，再考虑是否进入 sanity25 评分结果汇总与实验结论草稿。
