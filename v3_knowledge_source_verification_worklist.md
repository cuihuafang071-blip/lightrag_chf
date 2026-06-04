# v3 知识来源人工核验工作清单

## 1. 当前状态

- 当前共有 30 条 `KV3_*` 知识候选；
- 其中 5 条 `excluded` 不进入正式知识库；
- 其余 25 条需要继续核验；
- 当前 `verified` 数量为 0；
- 在完成来源核验前，不能确定正式 test 知识范围。

当前非 excluded 待核验知识的优先级分布：

| verification_priority | 待核验条数 |
|---|---:|
| critical | 13 |
| high | 10 |
| medium | 2 |
| low | 0 |

## 2. 核验原则

- 不得仅凭模型常识将知识标记为 `verified`；
- 不得将模糊的 `review literature`、`linked to source`、`management inference` 等描述视为正式来源；
- 正式来源应优先考虑标准、官方技术资料、教材、同行评议论文或可靠机构资料；
- 强管理建议、具体阈值、组合风险和恢复投喂条件需要更严格来源；
- 来源只能支持其实际覆盖的结论，不能过度外推；
- pending 知识不得进入正式 test；
- partial 知识若进入正式实验，必须单独记录并说明证据边界。

## 3. critical 优先级核验任务

| knowledge_id | knowledge_topic | current_status | current_source_clue | main_claim_to_verify | missing_evidence | recommended_source_type | related_slot_ids | verification_result | notes |
|---|---|---|---|---|---|---|---|---|---|
| KV3_001 | 低溶氧风险与投喂限制 | partial | FAO Aeration and Oxygenation in Aquaculture; Global Seafood Alliance dissolved oxygen in pond aquaculture; Global Seafood Alliance oxygen demand of aquafeeds | 低氧风险、摄食下降、正常投喂和残饵排泄物增加耗氧负担 | 具体阈值、物种边界、正式参考文献格式 | 水产养殖水质标准、教材、综述、官方技术资料 | SLOT_QV3_001\|SLOT_QV3_011\|SLOT_QV3_021\|SLOT_QV3_047\|SLOT_QV3_051 |  | 核验重点是风险方向和适用边界。 |
| KV3_002 | 低溶氧风险与投喂限制 | partial | Linked to K001 dissolved oxygen sources; direct source for trial feeding pending | 临界低氧下不宜常规投喂，先观察和增氧，稳定后少量试投 | 少量试投和恢复投喂条件的直接来源 | 领域教材、综述、投喂管理资料、实验论文 | SLOT_QV3_016\|SLOT_QV3_035\|SLOT_QV3_042\|SLOT_QV3_054 |  | 核验重点是管理建议和恢复投喂边界。 |
| KV3_003 | 高温与低氧风险 | partial | FAO Aeration and Oxygenation in Aquaculture; Singapore Food Agency water quality article; low oxygen and temperature effects literature | 高温提高耗氧需求、降低水体溶氧能力，并使投喂策略趋于保守 | 高温低氧叠加下投喂调整的直接来源和适用边界 | 官方技术资料、教材、综述、实验论文 | SLOT_QV3_004\|SLOT_QV3_026\|SLOT_QV3_039\|SLOT_QV3_059 |  | 核验重点是风险方向、组合关系和投喂边界。 |
| KV3_004 | 氨氮升高与减投、清残、换水和过滤 | partial | UF/IFAS Ammonia in Aquatic Systems; ammonia toxicity review literature | 氨氮偏高与含氮废物积累相关，管理上可考虑减投、清残、换水和过滤 | 管理措施的直接来源、系统类型和操作强度边界 | 水质标准、大学推广资料、教材、综述 | SLOT_QV3_002\|SLOT_QV3_022\|SLOT_QV3_025\|SLOT_QV3_029\|SLOT_QV3_036\|SLOT_QV3_043\|SLOT_QV3_048\|SLOT_QV3_057 |  | 核验重点是风险方向和管理建议。 |
| KV3_005 | 残饵、浊度与清污过滤 | partial | Global Seafood Alliance oxygen demand of aquafeeds; aquaculture water quality management literature | 浊度升高伴残饵增加时可能提示投喂过量或摄食下降，可考虑减投、过滤或清污 | 浊度来源、残饵关系和过滤清污建议的直接来源 | 投喂管理教材、水质管理资料、综述 | SLOT_QV3_005\|SLOT_QV3_023\|SLOT_QV3_034\|SLOT_QV3_044\|SLOT_QV3_058 |  | 核验重点是风险信号和不过度因果化。 |
| KV3_007 | 增氧后仍需评估投喂 | partial | Linked to K001 and K003 sources; direct high-temperature low-oxygen feeding priority source pending | 增氧可缓解低氧风险，但增氧后仍需评估是否减少或恢复投喂 | 增氧后投喂恢复条件和高温低氧处理优先级的直接来源 | 养殖工程资料、水质调控教材、投喂管理资料 | SLOT_QV3_011\|SLOT_QV3_024\|SLOT_QV3_032\|SLOT_QV3_033\|SLOT_QV3_035\|SLOT_QV3_038\|SLOT_QV3_051\|SLOT_QV3_054 |  | 核验重点是组合关系和恢复投喂边界。 |
| KV3_008 | 残饵、浊度与清污过滤 | partial | Linked to K001/K010 sources; direct residual feed-ammonia source pending | 残饵持续增加可能带来耗氧和氨氮释放风险，应减投并清理残饵 | 残饵分解与氨氮释放的直接来源 | 投喂管理教材、水质管理资料、综述或实验论文 | SLOT_QV3_008\|SLOT_QV3_012\|SLOT_QV3_027\|SLOT_QV3_040\|SLOT_QV3_047\|SLOT_QV3_055 |  | 核验重点是风险方向和管理建议。 |
| KV3_012 | 氨氮升高与减投、清残、换水和过滤 | partial | UF/IFAS Ammonia in Aquatic Systems; ammonia toxicity review literature | 氨氮轻度升高但溶氧正常时，可采取减量、观察、检查残饵和过滤等保守处理 | 轻度异常分级、保守处理策略和适用边界 | 水质标准、教材、综述、投喂管理资料 | SLOT_QV3_013\|SLOT_QV3_025\|SLOT_QV3_036\|SLOT_QV3_052 |  | 核验重点是管理建议和适用边界。 |
| KV3_014 | 残饵、浊度与清污过滤 | pending |  | 残饵增加可作为投喂过量信号，持续残饵可能耗氧并释放氨氮 | 残饵到耗氧、氨氮释放的直接证据 | 投喂管理教材、水质管理资料、实验论文 | SLOT_QV3_008\|SLOT_QV3_027\|SLOT_QV3_049\|SLOT_QV3_055 |  | 核验重点是风险方向，未核验前不得进入 test。 |
| KV3_019 | 增氧后仍需评估投喂 | pending |  | 增氧后不代表可立即恢复正常投喂，应结合溶氧稳定性、鱼群活动和残饵评估 | 增氧后恢复投喂条件的直接来源 | 养殖工程资料、水质调控教材、投喂管理资料 | SLOT_QV3_024\|SLOT_QV3_051\|SLOT_QV3_054 |  | 核验重点是恢复投喂条件。 |
| KV3_021 | 亚硝酸盐风险及应激影响 | pending |  | 亚硝酸盐异常对鱼类毒性、应激或摄食状态的影响 | 亚硝酸盐风险机制、物种和场景适用范围 | 水质标准、教材、综述、同行评议论文 | SLOT_QV3_006\|SLOT_QV3_037\|SLOT_QV3_056 |  | v3 新增候选，未核验前不得进入 test。 |
| KV3_022 | 亚硝酸盐与溶氧、氨氮组合风险 | pending |  | 亚硝酸盐与溶氧、氨氮并存时是否存在组合风险 | 组合关系、适用边界和证据强度 | 水质标准、综述、同行评议论文 | SLOT_QV3_031\|SLOT_QV3_045 |  | v3 新增候选，组合关系不得用常识补全。 |
| KV3_025 | 多因素组合证据和 partial support 边界 | pending |  | 多因素组合解释中如何区分完整支持、partial support 和缺失边 | 证据边界规则、路径支持标准和报告口径 | 方法学规范、实验设计文档、可追溯证据链审查 | SLOT_QV3_050\|SLOT_QV3_051\|SLOT_QV3_052\|SLOT_QV3_053\|SLOT_QV3_055\|SLOT_QV3_058\|SLOT_QV3_060 |  | 核验重点是证据边界，不是新增水产事实。 |

## 4. high 优先级核验任务

| knowledge_id | knowledge_topic | current_status | current_source_clue | main_claim_to_verify | missing_evidence | recommended_source_type | related_slot_ids | verification_result | notes |
|---|---|---|---|---|---|---|---|---|---|
| KV3_009 | 低温与摄食下降、消化能力下降 | pending |  | 低温下代谢和消化能力可能下降，摄食积极性减弱，投喂应保守 | 低温影响摄食和消化的来源、物种和温度范围 | 投喂管理教材、综述、实验论文 | SLOT_QV3_009\|SLOT_QV3_014\|SLOT_QV3_049 |  | 核验重点是风险方向和适用边界。 |
| KV3_010 | pH 与氨毒性、摄食稳定性 | pending |  | pH 偏高可能增强非离子氨毒性风险，氨氮升高时应优先控制水质风险 | pH-非离子氨关系、阈值边界和管理建议来源 | 水质标准、教材、综述、官方技术资料 | SLOT_QV3_007\|SLOT_QV3_028\|SLOT_QV3_041\|SLOT_QV3_053\|SLOT_QV3_060 |  | 核验重点是风险机制和阈值边界。 |
| KV3_011 | pH 与氨毒性、摄食稳定性 | pending |  | pH 偏低可能影响生理状态和摄食稳定性，pH 调节期间投喂应少量、观察、逐步恢复 | pH 偏低与摄食稳定性、恢复投喂条件来源 | 水质标准、教材、投喂管理资料 | SLOT_QV3_003\|SLOT_QV3_017\|SLOT_QV3_046 |  | 核验重点是风险方向和恢复投喂边界。 |
| KV3_013 | 强氨氮风险与暂停或显著减投边界 | pending |  | 氨氮明显升高或鱼群异常时，可考虑暂停或显著减少投喂，并优先处理水质风险 | 强氨氮情形下暂停或显著减投的直接来源 | 水质标准、教材、综述、应急管理资料 | SLOT_QV3_018\|SLOT_QV3_032\|SLOT_QV3_045\|SLOT_QV3_060 |  | 强管理建议，必须严格核验。 |
| KV3_015 | 摄食行为异常与早期预警 | pending |  | 摄食下降但水质正常时，不应简单加大投喂，应先观察行为并排查原因 | 摄食异常原因、排查逻辑和非疾病诊断边界 | 投喂管理教材、鱼类行为资料、综述 | SLOT_QV3_015\|SLOT_QV3_027\|SLOT_QV3_038\|SLOT_QV3_044\|SLOT_QV3_049 |  | 不得扩展为疾病诊断。 |
| KV3_016 | 摄食行为异常与早期预警 | pending |  | 鱼群浮头、聚集增氧口或活动迟缓可作为低氧或水质应激预警信号 | 行为信号与低氧/水质应激关系的来源 | 教材、综述、官方技术资料、实验论文 | SLOT_QV3_033\|SLOT_QV3_038\|SLOT_QV3_054 |  | 只能作为预警，不得直接诊断。 |
| KV3_017 | 过滤维护与恢复投喂条件 | partial | Linked to K007/K008 ammonia management sources; direct filtration maintenance source pending | 过滤系统支持悬浮物去除和生物净化，反复浊度、残饵或氨氮问题应检查过滤维护 | 过滤维护与投喂控制、恢复投喂条件的直接来源 | 养殖工程资料、水质管理教材、综述 | SLOT_QV3_010\|SLOT_QV3_019\|SLOT_QV3_030\|SLOT_QV3_043\|SLOT_QV3_058 |  | 核验重点是过滤关系和恢复投喂条件。 |
| KV3_018 | 强氨氮风险与暂停或显著减投边界 | partial | Linked to K007 ammonia toxicity sources; direct strong-ammonia feeding suspension source pending | 强氨氮风险或鱼群异常时，暂停或显著减少投喂可作为候选保守策略 | 暂停投喂和显著减投的直接来源 | 水质标准、教材、应急管理资料、专家审核记录 | SLOT_QV3_018\|SLOT_QV3_040\|SLOT_QV3_045\|SLOT_QV3_060 |  | 强管理建议，不能仅凭氨毒性来源升级。 |
| KV3_020 | 多指标轻度异常下保守处理 | pending |  | 多指标轻度异常时，可优先低风险保守处理，而非激烈处理 | 多指标轻度异常管理依据、组合证据边界 | 水质管理教材、综述、实验设计或专家审核记录 | SLOT_QV3_041\|SLOT_QV3_050\|SLOT_QV3_053\|SLOT_QV3_060 |  | 组合原则较强，未核验前不得作为 test gold。 |
| KV3_023 | 亚硝酸盐风险下的投喂保守边界 | pending |  | 亚硝酸盐风险下是否应保守投喂、减投或停投及其适用边界 | 投喂管理建议的直接来源和风险等级边界 | 水质标准、教材、综述、同行评议论文 | SLOT_QV3_020\|SLOT_QV3_031\|SLOT_QV3_056 |  | v3 新增候选，不得写成停喂强规则。 |

## 5. medium 和 low 优先级核验任务

| knowledge_id | knowledge_topic | current_status | current_source_clue | main_claim_to_verify | missing_evidence | recommended_source_type | related_slot_ids | verification_result | notes |
|---|---|---|---|---|---|---|---|---|---|
| KV3_006 | 换水缓解与应激边界 | pending |  | 换水可稀释氨氮、降低部分悬浮污染物并改善水质，但过快或过大变化可能造成应激 | 换水适用范围、环境波动风险和操作边界 | 水质标准、养殖工程资料、教材、官方技术资料 | SLOT_QV3_029\|SLOT_QV3_048\|SLOT_QV3_057 |  | medium；不得写成唯一措施或具体换水比例。 |
| KV3_024 | pH—温度交互下的摄食稳定性 | pending |  | pH 与温度变化同时存在时，是否影响摄食稳定性和投喂恢复判断 | pH-温度组合关系、摄食稳定性证据和适用边界 | 教材、综述、同行评议论文 | SLOT_QV3_041\|SLOT_QV3_046\|SLOT_QV3_060 |  | medium；新增候选，未核验前只作 calibration 缺口。 |

本阶段无 `low` 优先级的非 excluded 待核验知识。

## 6. v3 新增候选知识专项核验

以下 5 条为 v3 新增候选知识，当前均为 `pending`：

| knowledge_id | 专项主题 | 当前要求 |
|---|---|---|
| KV3_021 | 亚硝酸盐风险及应激影响 | 需要可靠来源支持亚硝酸盐异常的毒性、应激或摄食影响，并明确物种和场景边界。 |
| KV3_022 | 亚硝酸盐与溶氧、氨氮组合风险 | 需要直接证据或权威资料支持组合风险，不能仅用常识连接。 |
| KV3_023 | 亚硝酸盐风险下的投喂保守边界 | 需要直接来源支持投喂调整建议，未核验前不得写成减投或停投强规则。 |
| KV3_024 | pH—温度交互下的摄食稳定性 | 需要核验组合条件是否影响摄食稳定性，不得构造强因果链。 |
| KV3_025 | 多因素组合证据和 partial support 边界 | 需要形成证据边界规则，区分完整支持、partial support 和缺失边。 |

说明：

- 这些条目当前均为 `pending`；
- 未获得可靠来源前不得进入正式 test；
- 不得仅根据通用常识生成正式 gold；
- nitrite 相关条目在来源和证据链完成前只能作为候选或 calibration 缺口。

## 7. verified 判定标准

建议 `verified` 至少满足：

1. 存在可明确记录的可靠来源；
2. 来源直接支持知识条目的核心结论；
3. 适用范围和限制条件可以说明；
4. 不包含来源未支持的强管理建议；
5. 可以支撑后续 Knowledge -> Triple -> Path 证据链；
6. 可以明确判断是否适合进入正式 test。

## 8. partial 判定标准

`partial` 的典型情况包括：

- 来源支持风险方向，但不直接支持管理建议；
- 来源支持单因素关系，但不支持组合关系；
- 来源支持一般机制，但物种或场景适用范围不明确；
- 来源支持定性结论，但不支持具体阈值或操作强度；
- 来源线索存在，但尚未完成正式参考文献格式、页码、章节或可追溯记录。

## 9. 人工核验后的更新流程

人工核验完成后，应更新：

```text
v3_knowledge_migration_and_verification_table.tsv
v3_id_mapping.tsv
```

并记录：

- `source_verification_status`
- `source_reference`
- `applicability_scope`
- `risk_notes`
- `eligible_for_calibration`
- `eligible_for_test`
- `review_notes`

更新原则：

- `v3_id_mapping.tsv` 中的 `source_verification_status` 必须与知识迁移表保持一致；
- pending 或 excluded 不得标记为 `eligible_for_test=yes`；
- partial 若进入 test，必须在报告中单独说明；
- 只有完成这些更新后，才能生成正式：

```text
aquaculture_knowledge_v3.txt
```

## 10. 下一阶段验收条件

进入 `aquaculture_knowledge_v3.txt` 构建前，至少满足：

- critical 核心知识已完成来源核验；
- 正式 test 所需知识至少有一批达到 `verified`；
- pending 知识未被错误用于正式 test；
- excluded 知识不会进入正式知识库；
- `source_reference` 可以规范记录；
- 适用范围和风险边界已填写；
- 三种方法可以使用相同的正式知识范围。
