# v3 数据集字段与标签规范

## 1. 规范目的

本文件用于固定 v3 普通问答问题集和状态案例集的标签、字段、输入边界、gold 字段边界、知识覆盖边界、公平性规则和静态校验规则。

后续所有 v3 数据文件、实验脚本、检索输入、评分表和统计分析都应以本规范为准。若后续确需调整字段、标签或受控词表，应先修改本规范并记录原因，再生成或更新数据集。

本规范只定义数据结构和校验口径，不生成具体问题集、不生成状态案例集、不扩充知识库、不修改脚本、不运行模型。

## 2. 普通问答主标签体系

普通问答问题固定使用以下 6 个主标签。每个问题只能有一个 `primary_question_type`。主标签应互斥优先，用于主要分类型统计；复杂问题可以使用 `secondary_attributes` 记录次级属性，次级属性只用于辅助分析。

| 标签代码 | 中文名称 | 定义 | 纳入条件 | 排除条件 | 建议数量 |
|---|---|---|---|---|---:|
| `water_quality_abnormality` | 水质异常解释 | 围绕单一或明确主导的水质异常，解释异常含义、风险来源和基础处置方向。 | 问题核心是某个水质指标异常，如低溶氧、氨氮升高、pH 异常、浊度升高。 | 若核心是投喂策略选择，归入 `feeding_adjustment`；若必须同时解释水质与投喂相互影响，归入 `water_feeding_coupling`。 | 10 |
| `feeding_adjustment` | 投喂调整建议 | 围绕投喂量、投喂时机、投喂方式或恢复投喂条件提出解释。 | 问题核心是减投、停投、延迟投喂、少量试投或恢复投喂。 | 若主要目标是解释水质异常本身，归入 `water_quality_abnormality`；若需要完整解释水质和投喂相互作用，归入 `water_feeding_coupling`。 | 10 |
| `water_feeding_coupling` | 水质—投喂协同解释 | 同时解释水质状态、摄食状态、投喂策略和干预措施之间的相互影响。 | 问题要求说明投喂行为如何影响水质，或水质风险如何限制投喂。 | 若只问单一水质指标或单一投喂建议，不归入本类。 | 12 |
| `risk_warning` | 风险预警 | 针对潜在风险、早期信号或异常行为，解释为什么需要提前观察或干预。 | 问题核心是浮头、聚集增氧口、活动迟缓、临界低氧、风险趋势等预警信号。 | 若已经给出明确多因素组合并要求综合分析，归入 `multi_factor_analysis`。 | 8 |
| `multi_factor_analysis` | 多因素综合分析 | 涉及多个水质、环境或摄食因素，要求判断主次关系、冲突信号或证据边界。 | 问题包含两个及以上关键变量，如 pH + 温度 + 氨氮、溶氧 + 残饵 + 摄食行为。 | 若多因素只是背景，而核心仍是单一证据追溯任务，归入 `evidence_traceability`。 | 10 |
| `evidence_traceability` | 证据追溯 | 重点考察回答是否能按指定证据、路径或证据边界作答。 | 问题要求基于某个 triple/path/source，说明支持关系、缺失边、部分支持或证据边界。 | 若未要求证据编号或证据边界，优先按实质问题归入其他类别。 | 10 |

主标签使用原则：

- 每个问题只允许一个 `primary_question_type`；
- 主标签按问题的主要评价目标选择，而不是按出现的关键词机械选择；
- 主标签之间尽量避免重叠；
- 若问题同时满足多个标签，优先选择评分时最需要单独统计的标签；
- 次级风险、变量和证据属性写入 `secondary_attributes`，不改变主标签。

## 3. 状态案例主标签体系

状态案例固定使用以下 6 个主标签。每个案例只能有一个 `primary_case_type`。可以使用 `risk_types` 和 `secondary_attributes` 记录其他风险。状态案例分类型统计属于描述性比较，不作为强统计推断。

| 标签代码 | 中文名称 | 定义 | 纳入条件 | 排除条件 | 建议数量 |
|---|---|---|---|---|---:|
| `low_do_case` | 低溶氧案例 | 以溶解氧偏低、临界低氧或低氧恢复为核心的状态案例。 | 溶氧状态是主要风险来源，投喂策略主要围绕低氧风险调整。 | 若低氧只是多因素之一且无主导地位，归入 `compound_stress_case`。 | 4 |
| `ammonia_risk_case` | 氨氮风险案例 | 以氨氮轻度升高、偏高或明显升高为核心的状态案例。 | 氨氮风险主导风险判断、投喂策略或干预措施。 | 若重点是亚硝酸盐，归入 `nitrite_risk_case`；若多因素同等重要，归入 `compound_stress_case`。 | 4 |
| `nitrite_risk_case` | 亚硝酸盐风险案例 | 以亚硝酸盐升高或亚硝酸盐相关毒性风险为核心的状态案例。 | v3 知识、triples 和 paths 已满足亚硝酸盐覆盖门槛，且亚硝酸盐是主要风险。 | 未满足亚硝酸盐知识覆盖门槛时不得生成正式案例。 | 3 |
| `ph_temperature_interaction_case` | pH—温度交互案例 | 以 pH 与温度交互影响为核心的状态案例。 | pH 和温度共同影响氨毒性、摄食稳定性、代谢或应激判断。 | 若只有单一 pH 或温度问题，应归入其他更具体类型或普通问答标签。 | 3 |
| `residual_feed_case` | 残饵与水质案例 | 以残饵增加、残饵反复、浊度变化或摄食下降为核心的状态案例。 | 风险判断主要依赖残饵、浊度、摄食行为和水质后续变化。 | 若氨氮明显升高是主导风险，优先归入 `ammonia_risk_case`。 | 3 |
| `compound_stress_case` | 多因素复合胁迫案例 | 多个水质、环境或行为因素共同构成风险，且不存在单一绝对主导因素。 | 至少两个关键风险因素需要联合解释，且需要说明主次关系或证据边界。 | 若存在明确主导风险，应优先归入对应单主因案例。 | 3 |

状态案例标签使用原则：

- 每个案例只允许一个 `primary_case_type`；
- `risk_types` 记录风险集合；
- `secondary_attributes` 记录次级变量、证据边界或干预优先级；
- 分类型统计用于描述不同案例类型下方法表现，不进行过强统计推断。

## 4. 受控词表

正式数据不得临时使用未登记值。如需新增值，必须先修改本规范。多值字段统一使用 `|` 分隔。

### 4.1 `main_variables` 合法值

`main_variables` 用于普通问答，记录问题主要涉及的变量或措施。合法值至少包括：

```text
dissolved_oxygen
ammonia
nitrite
ph
temperature
turbidity
residual_feed
feeding_behavior
feeding_load
filtration
water_exchange
aeration
```

### 4.2 `risk_types` 合法值

`risk_types` 用于状态案例，记录案例涉及的风险类型。合法值至少包括：

```text
low_do_risk
ammonia_risk
nitrite_risk
toxicity_risk
oxygen_consumption_risk
residual_feed_risk
feeding_overload_risk
compound_stress_risk
```

### 4.3 `secondary_attributes` 合法值

`secondary_attributes` 用于普通问答和状态案例，记录次级属性。合法值固定为：

```text
low_do
ammonia
nitrite
ph
temperature
turbidity
residual_feed
feeding_behavior
feeding_load
filtration
water_exchange
aeration
risk_warning
evidence_boundary
intervention_priority
partial_support
multi_factor
```

示例：

```text
low_do|feeding_behavior|intervention_priority
ammonia|residual_feed|evidence_boundary
```

`main_variables`、`risk_types` 和 `secondary_attributes` 均默认不得作为模型输入。

## 5. 亚硝酸盐知识覆盖门槛

`nitrite_risk_case` 是 v3 新增主题。生成亚硝酸盐问题或案例前，必须确认：

1. v3 知识库中存在亚硝酸盐相关知识条目；
2. 知识条目记录来源核验状态；
3. triples 中存在对应实体和关系；
4. reasoning paths 中存在可追溯路径；
5. gold 答案不得仅依赖模型常识；
6. 未满足覆盖门槛时，不得生成正式亚硝酸盐测试案例。

建议静态检查项：

- 是否存在至少一个 `KV3_*` 亚硝酸盐知识条目；
- 是否有 verified 或 partial verified 状态记录；
- 是否存在 `TV3_*` 中以亚硝酸盐为 head/tail 的 triples；
- 是否存在包含亚硝酸盐 triples 的 `PV3_*` path；
- 所有 nitrite 相关题目或案例的 required/related IDs 均非空且可追溯。

## 6. dataset_split 规则

普通问答和状态案例 TSV 均必须包含 `dataset_split` 字段。

允许值：

```text
calibration
test
```

含义：

- `calibration`：用于 Prompt、脚本、sample 测试和评分尺度校准，不进入正式论文统计。
- `test`：用于正式实验统计，正式论文结果只统计 `test`。

建议划分：

| 数据类型 | calibration | test | 总数 |
|---|---:|---:|---:|
| 普通问答 | 12 | 48 | 60 |
| 状态案例 | 4 | 16 | 20 |

校验要求：

- 每条数据必须且只能属于一个 split；
- calibration 和 test 不得存在文本重复或 gold 要点重复；
- 用于调整 prompt、脚本或评分尺度的 calibration 样本不得进入正式统计。

## 7. 普通问答 TSV 字段顺序

`aquaculture_questions_v3.tsv` 固定字段顺序如下：

```text
question_id
dataset_split
primary_question_type
secondary_attributes
question
main_variables
involves_feeding
involves_risk
expected_key_points
expected_risk
expected_feeding_strategy
expected_intervention
required_triple_ids
required_path_ids
difficulty
notes
```

字段规范：

| 字段 | 字段含义 | 是否必填 | 允许值 | 是否作为模型输入 | 是否用于统计 | 是否属于 gold 字段 |
|---|---|---|---|---|---|---|
| `question_id` | 普通问答问题唯一 ID。 | 是 | `QV3_001` 至 `QV3_060` | 否 | 是 | 否 |
| `dataset_split` | 数据划分。 | 是 | `calibration` / `test` | 否 | 是 | 否 |
| `primary_question_type` | 普通问答主标签。 | 是 | 第 2 节固定 6 类之一 | 否 | 是 | 否 |
| `secondary_attributes` | 次级属性，多值用 `|` 分隔。 | 否 | 第 4.3 节受控词表 | 否 | 是 | 否 |
| `question` | 模型需要回答的问题文本。 | 是 | 自然语言文本 | 是 | 否 | 否 |
| `main_variables` | 主要变量。 | 是 | 第 4.1 节受控词表，多值用 `|` 分隔 | 否 | 是 | 否 |
| `involves_feeding` | 是否涉及投喂策略。 | 是 | `yes` / `no` | 否 | 是 | 否 |
| `involves_risk` | 是否涉及风险判断或预警。 | 是 | `yes` / `no` | 否 | 是 | 否 |
| `expected_key_points` | 标准要点或评分依据。 | 是，非空 | 文本 | 否 | 否 | 是 |
| `expected_risk` | 期望风险判断。 | 视问题类型可空 | 文本；无则空字符串 | 否 | 否 | 是 |
| `expected_feeding_strategy` | 期望投喂策略。 | 视问题类型可空 | 文本；无则空字符串 | 否 | 否 | 是 |
| `expected_intervention` | 期望干预措施。 | 视问题类型可空 | 文本；无则空字符串 | 否 | 否 | 是 |
| `required_triple_ids` | 期望支撑 triples。 | 是，非空 | 仅允许 `TV3_*`，多值用 `|` 分隔 | 否 | 是 | 是 |
| `required_path_ids` | 期望支撑 paths。 | 是，非空或 `not_applicable` | 仅允许 `PV3_*`，多值用 `|` 分隔；或 `not_applicable` | 否 | 是 | 是 |
| `difficulty` | 难度。 | 是 | `easy` / `medium` / `hard` | 否 | 是 | 否 |
| `notes` | 出题备注、边界说明、审核记录。 | 否 | 文本；无则空字符串 | 否 | 否 | 视内容默认按不可见处理 |

gold 字段非空要求：

- `expected_key_points` 必须非空；
- `required_triple_ids` 必须非空；
- `required_path_ids` 必须非空，或填写 `not_applicable`；
- `expected_risk`、`expected_feeding_strategy`、`expected_intervention` 可根据问题类型为空。

## 8. 普通问答模型输入边界

默认模型可见字段只能包括：

```text
question
```

以下字段默认不可作为模型输入：

```text
question_id
dataset_split
primary_question_type
secondary_attributes
main_variables
involves_feeding
involves_risk
expected_key_points
expected_risk
expected_feeding_strategy
expected_intervention
required_triple_ids
required_path_ids
difficulty
notes
```

说明：

- `question_id` 只用于结果记录和追踪，不进入 Prompt；
- 类型标签、变量标签、split 和难度标签只用于统计和覆盖检查；
- expected、required、gold、notes 字段不得进入 prompt 或 retrieval query；
- 如果后续确实需要增加模型可见安全说明，应新增独立字段 `visible_safety_instruction`，不能复用 `notes`；
- 脚本构建 prompt 时必须使用字段白名单；
- sample/full 结果应记录实际进入模型的字段，便于审计。

## 9. 状态案例 TSV 字段顺序

`aquaculture_state_cases_v3.tsv` 固定字段顺序如下：

```text
case_id
dataset_split
primary_case_type
secondary_attributes
risk_types
state_description
water_quality_variables
feeding_context
risk_judgement
feeding_strategy
intervention_action
expected_explanation
related_triple_ids
related_path_ids
difficulty
notes
```

字段规范：

| 字段 | 字段含义 | 是否必填 | 允许值 | 是否作为模型输入 | 是否用于统计 | 是否属于 gold 字段 |
|---|---|---|---|---|---|---|
| `case_id` | 状态案例唯一 ID。 | 是 | `CV3_001` 至 `CV3_020` | 否 | 是 | 否 |
| `dataset_split` | 数据划分。 | 是 | `calibration` / `test` | 否 | 是 | 否 |
| `primary_case_type` | 状态案例主标签。 | 是 | 第 3 节固定 6 类之一 | 否 | 是 | 否 |
| `secondary_attributes` | 次级属性，多值用 `|` 分隔。 | 否 | 第 4.3 节受控词表 | 否 | 是 | 否 |
| `risk_types` | 风险类型集合。 | 是 | 第 4.2 节受控词表，多值用 `|` 分隔 | 否 | 是 | 否 |
| `state_description` | 状态自然语言概述。 | 是 | 文本 | 是 | 否 | 否 |
| `water_quality_variables` | 机器可解析的水质变量状态集合。 | 是 | 第 10 节格式 | 是 | 是 | 否 |
| `feeding_context` | 残饵、摄食行为、投喂背景。 | 是 | 文本或结构化状态文本 | 是 | 是 | 否 |
| `risk_judgement` | 给定风险判断，模型需解释其依据。 | 是 | 文本 | 是 | 否 | 否 |
| `feeding_strategy` | 给定投喂策略，模型需解释其依据。 | 是 | 文本 | 是 | 否 | 否 |
| `intervention_action` | 给定干预措施，模型需解释其依据。 | 是 | 文本 | 是 | 否 | 否 |
| `expected_explanation` | 标准解释或人工评价依据。 | 是，非空 | 文本 | 否 | 否 | 是 |
| `related_triple_ids` | gold 相关 triples。 | 是，非空 | 仅允许 `TV3_*`，多值用 `|` 分隔 | 否 | 是 | 是 |
| `related_path_ids` | gold 相关 paths。 | 是，非空或 `not_applicable` | 仅允许 `PV3_*`，多值用 `|` 分隔；或 `not_applicable` | 否 | 是 | 是 |
| `difficulty` | 难度。 | 是 | `easy` / `medium` / `hard` | 否 | 是 | 否 |
| `notes` | 案例备注、适用边界、审核记录。 | 否 | 文本；无则空字符串 | 否 | 否 | 视内容默认按不可见处理 |

gold 字段非空要求：

- `expected_explanation` 必须非空；
- `related_triple_ids` 必须非空；
- `related_path_ids` 必须非空，或填写 `not_applicable`。

## 10. water_quality_variables 格式

`water_quality_variables` 是状态案例的机器可解析结构化变量字段。固定格式：

```text
variable=value|variable=value
```

示例：

```text
dissolved_oxygen=low|ammonia=normal|temperature=high
```

允许变量名优先使用第 4.1 节中与水质状态直接相关的值，包括：

```text
dissolved_oxygen
ammonia
nitrite
ph
temperature
turbidity
residual_feed
feeding_behavior
```

允许状态值：

```text
low
normal
high
unknown
not_measured
```

说明：

- `state_description` 是自然语言概述；
- `water_quality_variables` 是结构化变量；
- 两者不得冲突；
- 静态校验应检查明显不一致，例如 `state_description` 写“溶氧偏低”但 `water_quality_variables` 写 `dissolved_oxygen=normal`。

## 11. 状态案例模型输入边界

默认模型可见字段只能包括：

```text
state_description
water_quality_variables
feeding_context
risk_judgement
feeding_strategy
intervention_action
```

以下字段默认不可作为模型输入：

```text
case_id
dataset_split
primary_case_type
secondary_attributes
risk_types
expected_explanation
related_triple_ids
related_path_ids
difficulty
notes
```

说明：

- `case_id` 只用于结果记录和追踪，不进入 Prompt；
- 构建 prompt 时必须使用字段白名单；
- gold 字段不得作为 prompt、retrieval query 或检索增强提示的一部分；
- sample 和 full 结果文件应记录实际使用的模型输入字段；
- full 实验前必须进行 gold leakage 静态检查；
- 如果后续需要模型可见安全说明，应新增 `visible_safety_instruction`，不能复用 `notes`。

## 12. ID 命名与引用规则

正式 v3 数据集只允许引用以下 v3 ID：

```text
KV3_*
TV3_*
PV3_*
```

固定建议命名：

```text
普通问答：QV3_001 至 QV3_060
状态案例：CV3_001 至 CV3_020
知识条目：KV3_001 起
三元组：TV3_001 起
推理路径：PV3_001 起
```

规则：

- ID 必须唯一；
- ID 不得重复使用；
- 删除数据时不得将旧 ID 分配给新数据；
- 正式 v3 问题集和状态案例集不得直接引用 v2 ID；
- 如需复用 v2 内容，后续建立 `v3_id_mapping.tsv`，将 v2 ID 映射为 v3 ID；
- required/related IDs 必须可追溯；
- 同一文件内 ID 不得重复；
- 跨文件引用时必须保持前缀类型一致，例如 `required_triple_ids` 只能引用 `TV3_*`。

## 13. 字段分隔规则

字段格式规则：

- 多值字段统一使用 `|` 分隔；
- `water_quality_variables` 使用 `variable=value|variable=value`；
- TSV 单元格中不得包含未转义的制表符；
- 换行应避免写入单元格；
- 布尔值统一使用 `yes` / `no`；
- 难度统一使用 `easy` / `medium` / `hard`；
- 空值统一使用空字符串，不使用 `N/A`、`none`、`-` 混写；
- `required_path_ids` 或 `related_path_ids` 确实不适用时，使用 `not_applicable`，并在 `notes` 中说明原因；
- 文本字段应避免写入会被误识别为 evidence ID 的伪编号。

## 14. 正式实验知识范围与公平性规则

正式实验必须保证三种方法处于相同知识覆盖范围内：

1. 正式 test 集的 gold 要点只能基于达到规定核验状态的知识条目；
2. `naive_rag` 使用的文本知识范围应与 `structured_path` 和 `evidence_constrained_path` 使用的 triples 上游知识范围一致；
3. 不允许三种方法使用不同知识覆盖范围造成不公平比较；
4. partial 知识若进入正式实验，必须单独记录并在报告中说明；
5. 无可靠知识覆盖的问题或案例不得进入正式 test 集。

执行要求：

- knowledge stats 文件应记录哪些 `KV3_*` 进入正式 test 支撑范围；
- triples 和 paths 必须能追溯到同一批知识范围；
- calibration 可用于发现知识覆盖不足，但不能把无可靠知识覆盖的样本转入 test；
- 报告中应区分 verified 与 partial 知识支撑的题目或案例。

## 15. 问题和案例去重规则

后续数据构建时至少检查以下重复类型：

- 问题文本完全重复；
- 问题文本高度相似，仅替换少量词语；
- 变量组合重复，如同样的溶氧、氨氮、残饵组合被多次包装；
- gold 要点重复；
- 同一主标签内部重复；
- 不同主标签之间仅换表述但实质相同；
- 状态案例数值或状态组合高度相似；
- 同一知识路径被重复包装为多个问题；
- 同一风险判断和投喂策略组合被重复包装为多个状态案例；
- calibration 与 test 之间存在实质重复。

处理原则：

- 完全重复必须删除或合并；
- 高度相似问题只保留证据覆盖更清晰的一条；
- 若为刻意构造的对照题，必须在 `notes` 中说明对照目的；
- 每个主标签内部应尽量覆盖不同变量和证据路径；
- 不应为了凑数量重复包装同一 path。

## 16. 知识覆盖与证据可追溯要求

每个正式普通问答必须满足：

- `expected_key_points` 非空；
- `required_triple_ids` 非空；
- `required_path_ids` 非空或为 `not_applicable`；
- required IDs 均存在，且只能使用 `TV3_*` 和 `PV3_*`；
- required triples 均能追溯到 `KV3_*` 知识条目；
- required paths 均能追溯到 supporting triples；
- gold 要点不能超出当前知识证据边界。

每个正式状态案例必须满足：

- `expected_explanation` 非空；
- `related_triple_ids` 非空；
- `related_path_ids` 非空或为 `not_applicable`；
- related IDs 均存在，且只能使用 `TV3_*` 和 `PV3_*`；
- 风险判断、投喂策略和干预措施均有知识依据；
- related triples 均能追溯到 `KV3_*` 知识条目；
- related paths 均能追溯到 supporting triples；
- gold 解释不能仅依赖模型常识。

追溯链固定为：

```text
Knowledge -> Triple -> Path
```

任何 gold 答案、expected 字段或 related/required ID 都不得依赖不可追溯的模型常识。

## 17. 静态校验规则

后续数据文件至少需要检查：

- 行数是否符合目标规模和 split 规模；
- 列数是否一致；
- 表头是否与本规范字段顺序一致；
- ID 是否唯一；
- 是否存在 v2 ID 直接引用；
- `dataset_split` 是否只使用 `calibration` / `test`；
- 主标签是否合法；
- `main_variables`、`secondary_attributes` 和 `risk_types` 是否来自受控词表；
- `water_quality_variables` 是否符合 `variable=value|variable=value` 格式；
- `water_quality_variables` 的变量名和状态值是否合法；
- `state_description` 与 `water_quality_variables` 是否存在明显不一致；
- 布尔字段是否合法；
- 难度字段是否合法；
- required/related IDs 是否存在；
- `Knowledge -> Triple -> Path` 是否可追溯；
- gold 字段是否按本规范满足非空要求；
- 模型可见字段与 gold 字段是否隔离；
- 是否存在明显重复问题或案例；
- 是否存在 calibration/test 泄漏或重复；
- 是否存在无知识覆盖的问题或案例；
- 是否存在未满足亚硝酸盐覆盖门槛的 nitrite 题目或案例；
- 是否存在未转义制表符、单元格换行或混用空值标记。

建议为静态校验输出独立报告，至少包含错误数量、警告数量、重复候选清单、ID 追溯失败清单、v2 ID 引用清单、受控词表违规清单和 gold leakage 风险清单。

## 18. 下一阶段验收条件

进入普通问答问题集构建阶段前，必须满足：

- 普通问答主标签已固定；
- 状态案例主标签已固定；
- 受控词表已固定；
- `dataset_split` 字段已固定；
- 两个 TSV 字段顺序已固定；
- 模型可见字段已固定，且 ID 不进入模型输入；
- gold 不可见字段已固定；
- gold 字段非空要求已固定；
- `water_quality_variables` 机器可解析格式已固定；
- v3-only ID 引用规则已固定；
- 分隔规则已固定；
- 正式实验知识范围与公平性规则已固定；
- 去重规则已固定；
- 知识覆盖门槛已固定；
- 静态校验规则已固定；
- v2 文件不被覆盖；
- 不生成具体问题或案例，直到本规范经过人工确认。
