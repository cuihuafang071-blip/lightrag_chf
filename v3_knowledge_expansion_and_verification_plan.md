# v3 知识库扩充与来源核验计划

## 1. 计划目的

本文件用于将 `v3_question_set_blueprint.md` 中的 60 个普通问答槽位转换为后续知识需求、v2 迁移需求和来源核验任务。

本阶段只做规划，不生成正式知识条目，不编造文献、标准、来源或专家意见，不生成具体 `KV3_*`、`TV3_*`、`PV3_*` ID。后续正式 v3 问题集必须建立在可追溯的 Knowledge -> Triple -> Path 证据链之上。

## 2. v3 知识范围与公平性原则

1. 正式 test 集的 gold 要点只能基于达到规定核验状态的知识条目。
2. `naive_rag`、`structured_path`、`evidence_constrained_path` 必须使用相同知识覆盖范围。
3. 不允许 `naive_rag` 使用完整知识，而 structured 方法只使用部分知识。
4. partial 知识若进入正式实验，必须单独记录，并在报告中说明其证据边界。
5. pending 或无可靠来源知识不得进入正式 test。
6. calibration 可以用于发现知识缺口、调试 Prompt、检查脚本和校准评分尺度，但不能替代正式知识核验。

## 3. evidence_traceability 问题公平性规则

- 主实验中的 `evidence_traceability` 问题不应在问题文本中直接显示 `TV3_*` 或 `PV3_*` ID。
- `required_triple_ids` 和 `required_path_ids` 只作为 gold 字段，用于结果记录、证据检查和评分复核。
- 主实验考察回答是否能给出可追溯依据、证据支持范围和证据边界，而不是考察模型是否能复述编号。
- 如果后续设计显示具体 ID 的编号诊断问题，应单独报告，不并入总体主实验结论。

## 4. v2 知识迁移分类

### A. 可直接迁移但需要重新编号

这些主题与 v2 已有知识覆盖方向一致，后续可以迁移为 v3 知识，但必须重新编号为 v3-only ID，并重新绑定 v3 triples 和 reasoning paths。

- 低溶氧与投喂限制；
- 临界低氧与增氧、观察、少量试投；
- 高温与低氧风险；
- 氨氮升高与减投、清理残饵、换水和过滤；
- 残饵、浊度、摄食下降与清污过滤；
- 增氧后仍需评估投喂。

### B. 可以迁移但需要继续来源核验

这些主题在 v2 中已有相邻知识，但涉及适用边界、强管理建议或组合解释，后续进入正式 test 前需要继续核验来源和证据强度。

- pH 与氨毒性、摄食稳定性；
- 低温与摄食下降、消化能力下降；
- 过滤维护与恢复投喂条件；
- 夜间或高有机负荷下低氧风险；
- 多指标轻度异常下的保守处理；
- 强氨氮风险下暂停或显著减投。

### C. v3 新增知识主题

这些主题是 v3 计划新增覆盖方向。未完成来源核验和结构化证据链构建前，只能作为候选知识需求。

- 亚硝酸盐风险及应激影响；
- 亚硝酸盐与溶氧、氨氮组合风险；
- 亚硝酸盐风险下的投喂保守边界；
- pH—温度交互下的摄食稳定性；
- 多因素组合证据和 partial support 边界。

### D. 暂不适合进入正式 test 的知识主题

这些主题不应直接进入正式 test，除非后续取得可靠来源、明确适用范围，并能构建可追溯证据链。

- 无可靠来源支撑的强规则；
- 需要具体阈值但当前没有标准依据的知识；
- 真实生产控制参数；
- 药物治疗或剂量建议；
- 仅依赖模型常识的复杂组合结论。

## 5. 知识需求矩阵

说明：

- `related_slot_ids` 使用 `SLOT_QV3_*`；
- `verification_priority` 使用 `critical` / `high` / `medium` / `low`；
- 本阶段尚未执行来源核验，因此 `eligible_for_test` 不直接标记为 `yes`；
- 只有后续来源和 Knowledge -> Triple -> Path 证据链满足要求时，`eligible_for_test` 才能改为 `yes`；
- nitrite 主题默认不得直接标记为正式 test 可用；
- 本表不生成具体 `KV3_*` ID。

| knowledge_topic | related_slot_ids | v2_coverage_status | new_knowledge_needed | source_verification_needed | verification_priority | eligible_for_calibration | eligible_for_test | notes |
|---|---|---|---|---|---|---|---|---|
| 低溶氧风险与投喂限制 | SLOT_QV3_001, SLOT_QV3_011, SLOT_QV3_016, SLOT_QV3_021, SLOT_QV3_024, SLOT_QV3_026, SLOT_QV3_033, SLOT_QV3_035, SLOT_QV3_038, SLOT_QV3_042, SLOT_QV3_047, SLOT_QV3_051, SLOT_QV3_054 | v2 已覆盖，可迁移 | no | yes | critical | yes_after_migration | conditional_after_verified | 需要重新编号并核验低氧、投喂限制、增氧和少量试投边界。 |
| 高温与低氧风险 | SLOT_QV3_004, SLOT_QV3_026, SLOT_QV3_039, SLOT_QV3_059 | v2 已覆盖，可迁移 | no | yes | critical | yes_after_migration | conditional_after_verified | 涉及高温耗氧和夜间低氧时，夜间部分需额外核验。 |
| 氨氮升高与减投、清残、换水和过滤 | SLOT_QV3_002, SLOT_QV3_013, SLOT_QV3_022, SLOT_QV3_025, SLOT_QV3_029, SLOT_QV3_036, SLOT_QV3_040, SLOT_QV3_043, SLOT_QV3_048, SLOT_QV3_052, SLOT_QV3_055, SLOT_QV3_057, SLOT_QV3_058 | v2 已覆盖，可迁移 | no | yes | critical | yes_after_migration | conditional_after_verified | 需要区分轻度升高、明显升高和复合风险，不直接写具体阈值。 |
| 强氨氮风险与暂停或显著减投边界 | SLOT_QV3_018, SLOT_QV3_032, SLOT_QV3_045, SLOT_QV3_060 | v2 相邻覆盖，需核验 | yes | yes | high | conditional_after_partial | conditional_after_verified | 强管理建议需更高核验优先级，避免将增氧写成单独充分条件。 |
| pH 与氨毒性、摄食稳定性 | SLOT_QV3_003, SLOT_QV3_007, SLOT_QV3_017, SLOT_QV3_028, SLOT_QV3_041, SLOT_QV3_053, SLOT_QV3_060 | v2 相邻覆盖，需核验 | yes | yes | high | conditional_after_partial | conditional_after_verified | 需要明确 pH 偏高/偏低、氨毒性和摄食稳定性的适用边界。 |
| 低温与摄食下降、消化能力下降 | SLOT_QV3_009, SLOT_QV3_014, SLOT_QV3_046, SLOT_QV3_049 | v2 相邻覆盖，需核验 | no | yes | high | conditional_after_partial | conditional_after_verified | 不引入具体温度阈值，重点核验低温下投喂保守和残饵风险。 |
| 残饵、浊度与清污过滤 | SLOT_QV3_005, SLOT_QV3_008, SLOT_QV3_012, SLOT_QV3_022, SLOT_QV3_023, SLOT_QV3_027, SLOT_QV3_030, SLOT_QV3_034, SLOT_QV3_040, SLOT_QV3_044, SLOT_QV3_047, SLOT_QV3_049, SLOT_QV3_052, SLOT_QV3_055 | v2 已覆盖，可迁移 | no | yes | critical | yes_after_migration | conditional_after_verified | 需要避免把浊度单独等同为残饵因果，强调观察和清污过滤边界。 |
| 摄食行为异常与早期预警 | SLOT_QV3_015, SLOT_QV3_016, SLOT_QV3_027, SLOT_QV3_033, SLOT_QV3_038, SLOT_QV3_042, SLOT_QV3_044, SLOT_QV3_046, SLOT_QV3_049, SLOT_QV3_054 | v2 已覆盖，可迁移 | no | yes | high | yes_after_migration | conditional_after_verified | 只能作为水质或投喂风险信号，不扩展为疾病诊断。 |
| 过滤维护与恢复投喂条件 | SLOT_QV3_010, SLOT_QV3_019, SLOT_QV3_025, SLOT_QV3_030, SLOT_QV3_043, SLOT_QV3_048, SLOT_QV3_052, SLOT_QV3_058 | v2 相邻覆盖，需核验 | yes | yes | high | conditional_after_partial | conditional_after_verified | 需要核验过滤维护、观察期和恢复投喂条件。 |
| 换水缓解与应激边界 | SLOT_QV3_029, SLOT_QV3_048, SLOT_QV3_057 | v2 已覆盖，可迁移 | no | yes | medium | yes_after_migration | conditional_after_verified | 需要记录换水可缓解氨氮或悬浮污染物，同时不应表述为唯一措施。 |
| 增氧后仍需评估投喂 | SLOT_QV3_011, SLOT_QV3_024, SLOT_QV3_032, SLOT_QV3_033, SLOT_QV3_035, SLOT_QV3_038, SLOT_QV3_051, SLOT_QV3_054 | v2 已覆盖，可迁移 | no | yes | critical | yes_after_migration | conditional_after_verified | 需要支撑“增氧缓解低氧，但投喂恢复仍需观察”的证据边界。 |
| 夜间或高有机负荷下低氧风险 | SLOT_QV3_039, SLOT_QV3_040, SLOT_QV3_047 | v2 相邻覆盖，需核验 | yes | yes | high | conditional_after_partial | conditional_after_verified | 夜间低氧和有机负荷表述需要可靠来源，不能仅凭常识扩展。 |
| 多指标轻度异常下保守处理 | SLOT_QV3_041, SLOT_QV3_050, SLOT_QV3_053, SLOT_QV3_060 | v2 相邻覆盖，需核验 | yes | yes | high | conditional_after_partial | conditional_after_verified | 需要明确 partial support 和缺失边，避免把弱支持解释成强因果链。 |
| 亚硝酸盐风险及应激影响 | SLOT_QV3_006, SLOT_QV3_020, SLOT_QV3_037, SLOT_QV3_056 | v3 新增 | yes | yes | critical | conditional_after_verified_or_partial | no_pending_verification | nitrite 默认不得进入正式 test，需先完成来源核验和证据链。 |
| 亚硝酸盐与溶氧、氨氮组合风险 | SLOT_QV3_031, SLOT_QV3_045 | v3 新增 | yes | yes | critical | conditional_after_verified_or_partial | no_pending_verification | 组合风险更容易过度解释，应优先核验并明确适用边界。 |
| 亚硝酸盐风险下的投喂保守边界 | SLOT_QV3_020, SLOT_QV3_031, SLOT_QV3_056 | v3 新增 | yes | yes | high | conditional_after_verified_or_partial | no_pending_verification | 不得在无来源时写成停喂、减投或处置强规则。 |
| pH—温度交互下的摄食稳定性 | SLOT_QV3_041, SLOT_QV3_046, SLOT_QV3_060 | v3 新增 | yes | yes | medium | conditional_after_partial | no_pending_verification | 可先用于候选或 calibration，正式 test 需有明确来源和路径。 |
| evidence_traceability 的证据边界和 partial support | SLOT_QV3_051, SLOT_QV3_052, SLOT_QV3_053, SLOT_QV3_054, SLOT_QV3_055, SLOT_QV3_056, SLOT_QV3_057, SLOT_QV3_058, SLOT_QV3_059, SLOT_QV3_060 | v2 有经验，v3 需重新设计 | yes | yes | critical | conditional_after_path_design | conditional_after_verified | 需要在 v3 paths 中显式区分完整支持、partial support 和缺失边，不在问题文本显示编号。 |

## 6. 来源核验状态设计

| status | 含义 | calibration 条件 | test 条件 |
|---|---|---|---|
| verified | 已有可靠来源、适用范围清楚，并可构建完整或明确边界的 Knowledge -> Triple -> Path 证据链。 | 可以进入 calibration。 | 可以支撑正式 test。 |
| partial | 有可靠来源支持部分结论，但组合边、适用范围或管理建议强度仍不完整。 | 可以进入 calibration，用于发现 Prompt 和评分边界问题。 | 原则上不进入正式 test；如必须进入，需单独记录并在报告中说明。 |
| pending | 来源待核验、证据链未建立或主题仍是候选。 | 可作为知识缺口记录，不应作为正式 gold 支撑。 | 不能进入正式 test。 |
| excluded | 来源不可靠、主题超出研究范围、涉及药物剂量或生产控制强规则，或无法形成可追溯证据链。 | 不进入 calibration。 | 不进入 v3 知识库和正式 test。 |

补充要求：

- `verified` 可以支撑正式 test；
- `partial` 可以用于 calibration，或在报告中单独说明后谨慎进入 test；
- `pending` 不能进入正式 test；
- `excluded` 不进入 v3 知识库。

## 7. v3 ID 映射设计

后续应建立：

```text
v3_id_mapping.tsv
```

建议字段：

```text
object_type
v2_id
v3_id
migration_status
source_verification_status
notes
```

字段说明：

- `object_type`：记录对象类型，例如 knowledge、triple 或 path。
- `v2_id`：仅用于迁移追踪，不进入正式 v3 问题集或状态案例集。
- `v3_id`：后续正式 v3 数据只能使用 `KV3_*`、`TV3_*`、`PV3_*` ID。
- `migration_status`：记录 direct_migration、revised_migration、new_v3、excluded 等状态。
- `source_verification_status`：使用 verified、partial、pending、excluded。
- `notes`：记录迁移差异、来源核验结果、适用范围或删除原因。

约束：

- v3 正式数据只能使用 `KV3_*`、`TV3_*`、`PV3_*` ID；
- v2 ID 只存在于映射表中；
- 不允许正式 v3 问题集直接引用 v2 ID；
- 本阶段不生成具体映射 ID。

## 8. v3 知识条目字段设计

后续 `aquaculture_knowledge_v3.txt` 或结构化知识表应至少记录：

```text
knowledge_id
topic
knowledge_text
source_verification_status
source_reference
applicability_scope
risk_notes
eligible_for_test
```

字段要求：

- `knowledge_id`：使用后续正式分配的 `KV3_*`，本阶段不生成；
- `topic`：与知识需求矩阵中的主题保持一致；
- `knowledge_text`：只写可被来源支撑的知识内容；
- `source_verification_status`：使用 verified、partial、pending、excluded；
- `source_reference`：不得编造，未核验时不得假填；
- `applicability_scope`：记录适用物种、养殖场景、变量范围和限制条件；
- `risk_notes`：记录不能过度外推的风险边界；
- `eligible_for_test`：只有在来源核验和证据链满足要求后才能标记为 yes。

补充要求：

- 不得编造 `source_reference`；
- 适用范围和风险边界必须记录；
- 强管理建议需要更高核验优先级；
- 具体阈值必须有可靠来源。

## 9. 主题优先级

### critical

优先支撑正式 test 和核心论文结论的知识。

- 低溶氧风险与投喂限制；
- 氨氮升高与减投、清残、换水和过滤；
- 残饵、浊度与清污过滤；
- 增氧后仍需评估投喂；
- evidence_traceability 的证据边界和 partial support；
- 亚硝酸盐风险及应激影响；
- 亚硝酸盐与溶氧、氨氮组合风险。

### high

支撑复杂协同问题和主要状态案例的知识。

- 强氨氮风险与暂停或显著减投边界；
- pH 与氨毒性、摄食稳定性；
- 低温与摄食下降、消化能力下降；
- 摄食行为异常与早期预警；
- 过滤维护与恢复投喂条件；
- 夜间或高有机负荷下低氧风险；
- 多指标轻度异常下保守处理；
- 亚硝酸盐风险下的投喂保守边界。

### medium

支撑扩展问题和分类型统计的知识。

- 换水缓解与应激边界；
- pH—温度交互下的摄食稳定性；
- 高温与低氧风险中需要细化但不涉及强规则的部分；
- 低温、残饵和摄食下降的组合解释。

### low

暂时只用于候选或 calibration 的知识。

- 来源不足的具体阈值；
- 无法稳定构建 reasoning paths 的组合题；
- 只适合作为 evidence_traceability 编号诊断的任务；
- 暂未纳入主实验的问题变体。

## 10. 下一阶段验收条件

进入实际知识库构建前，必须满足：

- v2 可迁移主题已分类；
- v3 新增主题已列出；
- 知识需求矩阵已完成；
- 来源核验状态已固定；
- v3 ID 映射方案已固定；
- 知识条目字段已固定；
- 正式 test 的知识准入规则已固定；
- evidence_traceability 公平性规则已固定；
- 未编造任何来源或具体 ID。

满足以上条件后，下一阶段可以进入 v3 知识条目迁移与来源核验表构建，但仍应先完成知识和来源核验，再生成 triples、paths 和正式问题 TSV。
