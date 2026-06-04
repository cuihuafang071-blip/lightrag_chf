# v3 普通问答问题集覆盖蓝图

## 1. 蓝图目的

本文件只规划 v3 普通问答问题集的类型、主题、变量、难度、split 和知识覆盖需求，不生成最终问题 TSV，不填写正式 evidence IDs。

当前尚未创建 v3 知识库、v3 triples 和 v3 reasoning paths，因此本阶段不能提前填写正式证据引用。后续必须先完成知识库扩充、来源核验、ID 映射、triples 和 reasoning paths 构建，再依据本蓝图生成正式 `aquaculture_questions_v3.tsv`。

## 2. 总体数量分配

固定总数为 60：

| primary_question_type | 总数 | calibration | test |
|---|---:|---:|---:|
| water_quality_abnormality | 10 | 2 | 8 |
| feeding_adjustment | 10 | 2 | 8 |
| water_feeding_coupling | 12 | 2 | 10 |
| risk_warning | 8 | 2 | 6 |
| multi_factor_analysis | 10 | 2 | 8 |
| evidence_traceability | 10 | 2 | 8 |
| 合计 | 60 | 12 | 48 |

说明：

- `calibration` 用于 Prompt、脚本、sample 实验和评分尺度校准；
- `test` 用于正式论文统计；
- calibration 与 test 不得存在实质重复；
- 本蓝图中的 test 槽位仍是规划，不等同于正式 test 数据，必须经过知识覆盖和静态校验后才能进入正式 TSV。

## 3. 难度分配建议

建议总体难度分配：

| difficulty | 总数 | calibration | test | 说明 |
|---|---:|---:|---:|---|
| easy | 14 | 3 | 11 | 用于单指标、主因明确、证据链较短的问题。 |
| medium | 28 | 6 | 22 | 用于多数常规协同、投喂调整和风险解释问题。 |
| hard | 18 | 3 | 15 | 集中在多因素分析、协同解释和证据边界任务。 |

设计要求：

- calibration 不全部设为 easy，应包含 medium 和 hard；
- test 中保留足够 medium 和 hard，避免正式统计只覆盖简单题；
- hard 问题应集中在 `multi_factor_analysis`、`water_feeding_coupling` 和 `evidence_traceability`；
- 不为了增加难度而引入无知识支撑的复杂问题；
- nitrite 相关 hard 题在知识覆盖门槛未满足前只能作为候选槽位。

## 4. 变量覆盖矩阵

以下变量均来自受控词表。

| main_variable | 计划出现的问题类型 | 计划覆盖题数 | 是否 v2 已覆盖主题 | 是否需要 v3 新增知识支持 | 来源核验风险 |
|---|---|---:|---|---|---|
| dissolved_oxygen | water_quality_abnormality, feeding_adjustment, water_feeding_coupling, risk_warning, multi_factor_analysis, evidence_traceability | 18 | 是 | 否 | 中，需继续核验阈值和适用边界。 |
| ammonia | water_quality_abnormality, feeding_adjustment, water_feeding_coupling, risk_warning, multi_factor_analysis, evidence_traceability | 18 | 是 | 否 | 中，需区分轻度升高、偏高和明显升高。 |
| nitrite | water_quality_abnormality, risk_warning, multi_factor_analysis, evidence_traceability | 6 | 否 | 是 | 高，未满足知识覆盖门槛前不得进入正式 test。 |
| ph | water_quality_abnormality, feeding_adjustment, multi_factor_analysis, evidence_traceability | 10 | 是 | 部分需要 | 中，需明确 pH 偏高/偏低与氨毒性或摄食稳定性的边界。 |
| temperature | water_quality_abnormality, feeding_adjustment, multi_factor_analysis, evidence_traceability | 9 | 是 | 部分需要 | 中，需区分高温、低温和与溶氧的关系。 |
| turbidity | water_quality_abnormality, water_feeding_coupling, risk_warning, multi_factor_analysis | 8 | 是 | 部分需要 | 中，需避免将浊度与残饵关系过度因果化。 |
| residual_feed | feeding_adjustment, water_feeding_coupling, risk_warning, multi_factor_analysis, evidence_traceability | 13 | 是 | 否 | 中，需核验残饵与耗氧、氨氮释放边界。 |
| feeding_behavior | feeding_adjustment, water_feeding_coupling, risk_warning, multi_factor_analysis | 12 | 是 | 否 | 中，需区分摄食意愿、摄食下降和异常行为。 |
| feeding_load | feeding_adjustment, water_feeding_coupling, multi_factor_analysis | 9 | 是 | 部分需要 | 中，需避免把投喂负荷与所有水质压力直接等同。 |
| filtration | feeding_adjustment, water_feeding_coupling, multi_factor_analysis, evidence_traceability | 8 | 是 | 部分需要 | 中，需明确过滤维护、过滤能力和生物净化边界。 |
| water_exchange | water_quality_abnormality, feeding_adjustment, multi_factor_analysis, evidence_traceability | 6 | 是 | 部分需要 | 中，需明确换水缓解与应激风险。 |
| aeration | water_quality_abnormality, feeding_adjustment, risk_warning, evidence_traceability | 8 | 是 | 否 | 低至中，需避免将增氧表述为完全解决水质问题。 |

特别说明：

- `nitrite` 是 v3 新增主题；
- 未满足知识覆盖门槛前，nitrite 问题只能标记为候选，不得进入正式 test；
- 如果 v3 知识库、triples 和 paths 无法支撑 nitrite 槽位，应将相关 test 槽位替换为其他已覆盖变量。

## 5. 每类问题设计原则

### 5.1 water_quality_abnormality

该类问题要求主因明确，重点解释某个水质异常的风险含义和基本处置方向。问题不应混入复杂协同任务，也不应要求模型同时处理多个同等重要的变量。适合覆盖 dissolved_oxygen、ammonia、ph、temperature、turbidity 和候选 nitrite。

### 5.2 feeding_adjustment

该类问题以投喂量、投喂时机、投喂方式或恢复投喂条件为核心。问题应明确考察为什么减投、停投、延迟投喂、少量试投或恢复投喂，而不是泛泛解释水质异常。

### 5.3 water_feeding_coupling

该类问题必须同时体现水质状态与投喂行为之间的双向关系，例如低氧限制投喂、正常投喂增加耗氧负担、残饵影响水质、过滤维护影响投喂恢复判断等。

### 5.4 risk_warning

该类问题关注早期信号、异常行为或风险趋势。设计时应强调“为什么需要提前观察或干预”，而不是直接给出生产控制指令。适合覆盖临界低氧、鱼群异常、残饵反复、浊度变化和候选 nitrite 预警。

### 5.5 multi_factor_analysis

该类问题至少包含两个关键变量，考察主次关系、冲突信号或证据边界。hard 问题主要集中于此类，但不得引入无知识支撑的复杂组合。

### 5.6 evidence_traceability

该类问题考察证据支持、缺失边、partial support 或证据边界。本阶段不填写具体正式 evidence IDs，只规划需要哪类证据路径或边界说明。正式问题必须在 v3 triples 和 reasoning paths 建立后再绑定证据 ID。

## 6. 60 个问题槽位规划表

说明：

- `slot_id` 使用 `SLOT_QV3_001` 至 `SLOT_QV3_060`；
- `question_direction` 只写出题方向，不写最终问题文本；
- `knowledge_requirement` 说明需要哪些知识主题；
- `new_knowledge_needed` 使用 `yes` / `no`；
- 本表不填写任何正式 evidence IDs；
- 所有受控字段遵循 `v3_dataset_schema_and_label_spec.md`；
- 不允许为了凑数量重复包装同一知识路径。

| slot_id | dataset_split | primary_question_type | secondary_attributes | main_variables | involves_feeding | involves_risk | difficulty | question_direction | knowledge_requirement | new_knowledge_needed | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SLOT_QV3_001 | calibration | water_quality_abnormality | low_do | dissolved_oxygen | yes | yes | easy | 低溶氧单指标风险解释方向 | 低溶氧触发低氧风险、投喂限制基础知识 | no | 校准基础低氧解释口径。 |
| SLOT_QV3_002 | calibration | water_quality_abnormality | ammonia | ammonia | yes | yes | medium | 氨氮升高风险解释方向 | 氨氮升高、含氮废物、减投和观察边界 | no | 校准氨氮轻重程度表达。 |
| SLOT_QV3_003 | test | water_quality_abnormality | ph | ph | no | yes | easy | pH 偏低对生理状态影响方向 | pH 偏低、生理状态、摄食稳定性 | no | 避免扩展到未验证治疗措施。 |
| SLOT_QV3_004 | test | water_quality_abnormality | temperature|low_do | temperature|dissolved_oxygen | yes | yes | medium | 高温下溶氧风险解释方向 | 高温、耗氧增加、水体溶氧能力下降 | no | 覆盖高温低氧关联。 |
| SLOT_QV3_005 | test | water_quality_abnormality | turbidity|residual_feed | turbidity|residual_feed | yes | yes | medium | 浊度升高与残饵风险解释方向 | 浊度、残饵、摄食下降或投喂过量边界 | no | 注意不把浊度单独等同残饵。 |
| SLOT_QV3_006 | test | water_quality_abnormality | nitrite | nitrite | yes | yes | medium | 亚硝酸盐异常风险解释候选方向 | 亚硝酸盐风险、毒性或应激知识 | yes | 候选；未满足覆盖门槛不得进入正式 test。 |
| SLOT_QV3_007 | test | water_quality_abnormality | ammonia|ph | ammonia|ph | yes | yes | hard | pH 与氨氮风险边界解释方向 | pH、氨毒性、氨氮风险区分 | no | 需要避免强阈值表述。 |
| SLOT_QV3_008 | test | water_quality_abnormality | residual_feed | residual_feed | yes | yes | easy | 残饵持续增加的水质风险方向 | 残饵、耗氧、氨氮释放 | no | 主因明确。 |
| SLOT_QV3_009 | test | water_quality_abnormality | temperature | temperature | yes | yes | medium | 低温下摄食与投喂风险方向 | 低温、代谢下降、消化能力下降、残饵 | no | 与 feeding_adjustment 类保持差异。 |
| SLOT_QV3_010 | test | water_quality_abnormality | filtration|ammonia | filtration|ammonia | yes | yes | hard | 过滤能力不足与氨氮风险方向 | 过滤能力、氨氮偏高、生物过滤 | no | 需要来源继续核验。 |
| SLOT_QV3_011 | calibration | feeding_adjustment | low_do|aeration | dissolved_oxygen|aeration | yes | yes | medium | 低氧时延迟或减少投喂方向 | 低氧风险、增氧、投喂限制 | no | 校准投喂调整解释。 |
| SLOT_QV3_012 | calibration | feeding_adjustment | residual_feed | residual_feed|feeding_load | yes | yes | easy | 残饵增加时减投方向 | 残饵持续增加、减少投喂、清理残饵 | no | 校准残饵类减投。 |
| SLOT_QV3_013 | test | feeding_adjustment | ammonia | ammonia|feeding_load | yes | yes | medium | 轻度氨氮升高时降投方向 | 轻度氨氮、溶氧正常、不完全停喂 | no | 区分降投与停投。 |
| SLOT_QV3_014 | test | feeding_adjustment | temperature | temperature|feeding_load | yes | yes | medium | 低温摄食下降时投喂调整方向 | 低温、代谢下降、消化能力下降 | no | 不引入具体温度阈值。 |
| SLOT_QV3_015 | test | feeding_adjustment | feeding_behavior | feeding_behavior|feeding_load | yes | yes | easy | 摄食下降时避免立即加量方向 | 摄食下降、排查原因、观察行为 | no | 主体是投喂策略。 |
| SLOT_QV3_016 | test | feeding_adjustment | low_do|feeding_behavior | dissolved_oxygen|feeding_behavior | yes | yes | medium | 有摄食意愿但临界低氧时延迟投喂方向 | 临界低氧、摄食意愿、少量试投 | no | 避免重复低氧异常解释。 |
| SLOT_QV3_017 | test | feeding_adjustment | ph | ph|feeding_load | yes | yes | medium | pH 偏低时少量观察投喂方向 | pH 偏低、摄食稳定性、逐步恢复 | no | 需保守表述。 |
| SLOT_QV3_018 | test | feeding_adjustment | ammonia|feeding_behavior | ammonia|feeding_behavior|feeding_load | yes | yes | hard | 氨氮明显升高伴异常行为时停喂方向 | 强氨氮风险、异常行为、暂停或显著减投 | no | 高风险但避免生产控制语气。 |
| SLOT_QV3_019 | test | feeding_adjustment | filtration | filtration|feeding_load | yes | yes | medium | 过滤维护后是否恢复投喂方向 | 过滤维护、观察、投喂恢复边界 | yes | 可能需要 v3 扩充恢复投喂证据。 |
| SLOT_QV3_020 | test | feeding_adjustment | nitrite|feeding_load | nitrite|feeding_load | yes | yes | hard | 亚硝酸盐风险下保守投喂候选方向 | 亚硝酸盐毒性、保守投喂 | yes | 候选；未满足覆盖门槛不得进入正式 test。 |
| SLOT_QV3_021 | calibration | water_feeding_coupling | low_do|feeding_load | dissolved_oxygen|feeding_load | yes | yes | medium | 正常投喂与低氧耗氧负担方向 | 正常投喂、耗氧负担、水质压力 | no | 校准协同链条。 |
| SLOT_QV3_022 | calibration | water_feeding_coupling | ammonia|residual_feed | ammonia|residual_feed|feeding_load | yes | yes | hard | 残饵分解与氨氮风险协同方向 | 残饵、氨氮、减少投喂、清理残饵 | no | 校准复杂协同表达。 |
| SLOT_QV3_023 | test | water_feeding_coupling | turbidity|residual_feed | turbidity|residual_feed|filtration | yes | yes | medium | 浊度残饵与过滤清污协同方向 | 浊度、残饵、加强过滤、清污 | no | 避免因果过强。 |
| SLOT_QV3_024 | test | water_feeding_coupling | low_do|aeration | dissolved_oxygen|aeration|feeding_load | yes | yes | medium | 增氧后仍需评估投喂方向 | 增氧缓解低氧、评估是否减投 | no | 可支撑证据边界类后续题。 |
| SLOT_QV3_025 | test | water_feeding_coupling | ammonia|filtration | ammonia|filtration|feeding_load | yes | yes | medium | 氨氮轻度升高与检查过滤系统方向 | 轻度氨氮、检查过滤、观察频次 | no | 覆盖过滤协同。 |
| SLOT_QV3_026 | test | water_feeding_coupling | temperature|low_do | temperature|dissolved_oxygen|feeding_load | yes | yes | hard | 高温低氧叠加下不宜加投方向 | 高温、低氧风险、投喂限制 | no | hard 协同。 |
| SLOT_QV3_027 | test | water_feeding_coupling | residual_feed|feeding_behavior | residual_feed|feeding_behavior|feeding_load | yes | yes | medium | 摄食下降与残饵增加下投喂调整方向 | 摄食下降、残饵、投喂过量或适口性边界 | no | 需避免诊断疾病。 |
| SLOT_QV3_028 | test | water_feeding_coupling | ph|ammonia | ph|ammonia|feeding_load | yes | yes | hard | pH 与氨氮组合下投喂保守方向 | pH、氨氮、毒性风险、控制水质 | no | 证据边界需明确。 |
| SLOT_QV3_029 | test | water_feeding_coupling | water_exchange|ammonia | water_exchange|ammonia|feeding_load | yes | yes | medium | 换水缓解氨氮但投喂仍需观察方向 | 换水、氨氮、投喂恢复边界 | no | 需避免把换水写成唯一措施。 |
| SLOT_QV3_030 | test | water_feeding_coupling | filtration|residual_feed | filtration|residual_feed|feeding_load | yes | yes | medium | 反复残饵与过滤维护优先方向 | 过滤负荷、滤材状态、清污频率 | no | 与 C013 方向相邻但不重复。 |
| SLOT_QV3_031 | test | water_feeding_coupling | nitrite|low_do | nitrite|dissolved_oxygen|feeding_load | yes | yes | hard | 亚硝酸盐与溶氧组合风险候选方向 | 亚硝酸盐、溶氧、保守投喂 | yes | 候选；需新增知识支撑。 |
| SLOT_QV3_032 | test | water_feeding_coupling | ammonia|aeration | ammonia|aeration|feeding_load | yes | yes | hard | 氨氮风险下增氧不是单独充分条件方向 | 氨氮、增氧、过滤或换水协同边界 | yes | 需补充边界知识。 |
| SLOT_QV3_033 | calibration | risk_warning | feeding_behavior|low_do | feeding_behavior|dissolved_oxygen|aeration | yes | yes | medium | 鱼群异常行为作为低氧或应激预警方向 | 浮头、聚集增氧口、活动迟缓、保障溶氧 | no | 校准预警语气。 |
| SLOT_QV3_034 | calibration | risk_warning | residual_feed|turbidity | residual_feed|turbidity | yes | yes | easy | 残饵和浊度变化早期预警方向 | 残饵、浊度、水质趋势观察 | no | 校准趋势表达。 |
| SLOT_QV3_035 | test | risk_warning | low_do | dissolved_oxygen|aeration | yes | yes | medium | 临界低氧接近安全下限预警方向 | 临界低氧、观察、增氧、少量试投 | no | 避免阈值杜撰。 |
| SLOT_QV3_036 | test | risk_warning | ammonia | ammonia|feeding_load | yes | yes | medium | 氨氮继续累积风险预警方向 | 轻度氨氮、继续累积、观察频次 | no | 适合中等难度。 |
| SLOT_QV3_037 | test | risk_warning | nitrite | nitrite | yes | yes | hard | 亚硝酸盐早期预警候选方向 | 亚硝酸盐风险、毒性预警 | yes | 候选；未满足覆盖门槛不得进入正式 test。 |
| SLOT_QV3_038 | test | risk_warning | feeding_behavior | feeding_behavior|aeration | yes | yes | medium | 活动迟缓下优先保障溶氧方向 | 活动迟缓、低氧或水质应激、限制正常投喂 | no | 不要求完整传感器数据。 |
| SLOT_QV3_039 | test | risk_warning | temperature|low_do | temperature|dissolved_oxygen | yes | yes | medium | 高温夜间低氧风险趋势方向 | 高温、夜间、低氧风险、增氧 | yes | 夜间知识可能需扩充核验。 |
| SLOT_QV3_040 | test | risk_warning | residual_feed|ammonia | residual_feed|ammonia | yes | yes | hard | 残饵持续出现后的氨氮趋势预警方向 | 残饵、氨氮释放、减投和清理 | no | hard 预警。 |
| SLOT_QV3_041 | calibration | multi_factor_analysis | ph|ammonia|temperature | ph|ammonia|temperature | yes | yes | hard | pH 温度氨氮组合主次关系方向 | pH、温度、氨毒性、投喂保守边界 | yes | 校准多因素证据边界。 |
| SLOT_QV3_042 | calibration | multi_factor_analysis | low_do|feeding_behavior | dissolved_oxygen|feeding_behavior|feeding_load | yes | yes | medium | 低氧但仍有摄食意愿的冲突信号方向 | 临界低氧、摄食意愿、投喂限制 | no | 校准冲突信号。 |
| SLOT_QV3_043 | test | multi_factor_analysis | ammonia|residual_feed|filtration | ammonia|residual_feed|filtration | yes | yes | hard | 氨氮残饵过滤多因素主因判断方向 | 氨氮、残饵、过滤能力、减投与过滤维护 | no | 不重复单一氨氮题。 |
| SLOT_QV3_044 | test | multi_factor_analysis | turbidity|feeding_behavior|residual_feed | turbidity|feeding_behavior|residual_feed | yes | yes | medium | 浊度升高摄食下降残饵组合方向 | 浊度、摄食下降、残饵、清污过滤 | no | 需保持主次关系。 |
| SLOT_QV3_045 | test | multi_factor_analysis | nitrite|ammonia | nitrite|ammonia | yes | yes | hard | 亚硝酸盐与氨氮组合候选方向 | 亚硝酸盐、氨氮、复合毒性风险 | yes | 候选；新增知识必要。 |
| SLOT_QV3_046 | test | multi_factor_analysis | ph|temperature | ph|temperature|feeding_behavior | yes | yes | medium | pH 偏低与温度变化影响摄食方向 | pH、温度、摄食稳定性、逐步恢复 | yes | 需补充组合证据。 |
| SLOT_QV3_047 | test | multi_factor_analysis | low_do|residual_feed | dissolved_oxygen|residual_feed|feeding_load | yes | yes | hard | 低氧与残饵并存时主次风险方向 | 低氧、残饵耗氧、投喂限制 | no | hard 多因素。 |
| SLOT_QV3_048 | test | multi_factor_analysis | ammonia|water_exchange|filtration | ammonia|water_exchange|filtration | yes | yes | medium | 氨氮风险下换水与过滤优先级方向 | 换水、过滤、氨氮、应激边界 | no | 干预优先级。 |
| SLOT_QV3_049 | test | multi_factor_analysis | temperature|feeding_behavior|residual_feed | temperature|feeding_behavior|residual_feed | yes | yes | medium | 低温摄食下降和残饵风险组合方向 | 低温、摄食下降、残饵形成 | no | 不引入疾病诊断。 |
| SLOT_QV3_050 | test | multi_factor_analysis | multi_factor|evidence_boundary | dissolved_oxygen|ammonia|ph|feeding_load | yes | yes | hard | 多指标轻度异常下保守解释边界方向 | 多指标轻度异常、partial support、保守处理 | yes | 需要 v3 明确组合证据。 |
| SLOT_QV3_051 | calibration | evidence_traceability | evidence_boundary|partial_support | dissolved_oxygen|feeding_load|aeration | yes | yes | hard | 部分支持路径中缺失边说明方向 | 投喂后低氧、增氧、评估减投、缺失直接边 | no | 校准证据边界评分。 |
| SLOT_QV3_052 | calibration | evidence_traceability | evidence_boundary | ammonia|residual_feed|filtration | yes | yes | medium | 氨氮残饵过滤路径证据支持范围方向 | 氨氮、残饵、过滤维护、路径完整性 | no | 校准引用边界。 |
| SLOT_QV3_053 | test | evidence_traceability | partial_support|multi_factor | ph|ammonia|feeding_load | yes | yes | hard | 多指标部分支持路径边界方向 | pH、氨氮、少量投喂、缺失组合边 | no | 不填正式证据 ID。 |
| SLOT_QV3_054 | test | evidence_traceability | evidence_boundary|low_do | dissolved_oxygen|feeding_behavior|aeration | yes | yes | medium | 低氧摄食意愿路径完整支持方向 | 临界低氧、观察、增氧、少量试投 | no | 考察完整支持路径。 |
| SLOT_QV3_055 | test | evidence_traceability | evidence_boundary|residual_feed | residual_feed|ammonia | yes | yes | medium | 残饵到氨氮或耗氧证据边界方向 | 残饵、耗氧、氨氮释放、证据范围 | no | 防止过强因果。 |
| SLOT_QV3_056 | test | evidence_traceability | evidence_boundary|nitrite | nitrite | yes | yes | hard | 亚硝酸盐证据追溯候选方向 | 亚硝酸盐知识、triples、paths 可追溯性 | yes | 候选；无知识覆盖不得进入正式 test。 |
| SLOT_QV3_057 | test | evidence_traceability | intervention_priority | water_exchange|ammonia | yes | yes | medium | 换水缓解证据和应激边界方向 | 换水、氨氮、悬浮污染物、环境波动 | no | 考察边界陈述。 |
| SLOT_QV3_058 | test | evidence_traceability | filtration|evidence_boundary | filtration|turbidity|ammonia | yes | yes | medium | 过滤系统证据支持范围方向 | 过滤系统、悬浮物、生物净化、氨氮 | no | 不把过滤写成万能措施。 |
| SLOT_QV3_059 | test | evidence_traceability | evidence_boundary|temperature | temperature|dissolved_oxygen | yes | yes | medium | 高温低氧路径证据范围方向 | 高温、耗氧、水体溶氧能力、投喂限制 | no | 考察路径完整性。 |
| SLOT_QV3_060 | test | evidence_traceability | partial_support|multi_factor | ammonia|ph|temperature|feeding_load | yes | yes | hard | 复杂组合证据缺失边方向 | 多因素组合、证据边界、不得补强缺失边 | yes | 需要 v3 组合路径设计。 |

## 7. calibration 与 test 隔离原则

隔离原则：

- calibration 只能用于 Prompt、脚本和评分尺度校准；
- test 不得用于调 Prompt、改规则或修复检索参数；
- calibration 与 test 不得有文本重复、变量组合重复或 gold 要点高度重复；
- 后续正式统计只包含 test；
- 如果某个 test 槽位在知识覆盖审核中失败，应替换或降级为候选，不得用 calibration 经验直接修补。

## 8. 知识扩充需求清单

### 8.1 v2 已有且可迁移的知识主题

- 低溶氧与投喂限制；
- 临界低氧下观察、增氧和少量试投；
- 高温与溶氧下降；
- 氨氮升高与减少投喂、清理残饵、换水、加强过滤；
- 氨氮轻度升高但溶氧正常时的降投、观察和检查残饵/过滤；
- 残饵持续增加带来的耗氧和氨氮释放风险；
- 浊度、残饵、摄食下降与清污过滤；
- 摄食下降但水质参数正常时的观察和排查；
- 换水缓解氨氮和悬浮污染物，同时需注意环境因子波动；
- 增氧缓解低氧风险，以及增氧后仍需评估投喂。

### 8.2 v2 已有但需要继续核验的知识主题

- pH 与氨毒性、摄食稳定性的适用边界；
- 多指标轻度异常下的保守处理；
- 过滤系统与氨氮、悬浮物、生物净化之间的证据强度；
- 投喂后低氧风险与耗氧负担之间的缺失边；
- 夜间、阴雨天气或有机物负荷较高下的低氧风险；
- 强氨氮风险和异常行为下暂停或显著减投的边界。

### 8.3 v3 新增知识主题

- 亚硝酸盐风险、毒性或应激影响；
- 亚硝酸盐与溶氧、氨氮的组合风险；
- 亚硝酸盐风险下的投喂保守策略；
- pH—温度交互下的摄食稳定性和风险解释；
- 过滤维护后恢复投喂的观察条件；
- 多指标轻度异常的更直接组合证据。

### 8.4 暂不适合进入正式 test 的知识主题

- 未完成来源核验的 nitrite 相关题目；
- 只有模型常识支撑、没有知识条目和结构化证据的组合风险；
- 需要具体数值阈值但当前知识未提供阈值的题目；
- 真实生产控制参数、设备控制策略或药物治疗建议；
- 无法通过后续 triples 和 reasoning paths 追溯的证据边界题。

## 9. 下一阶段建议

下一阶段应先构建和核验：

```text
aquaculture_knowledge_v3.txt
v3_id_mapping.tsv
aquaculture_knowledge_v3_stats.md
```

然后再生成：

```text
aquaculture_triples_v3.tsv
aquaculture_reasoning_paths_v3.md
```

最后才能生成正式：

```text
aquaculture_questions_v3.tsv
```

原因：

- 正式问题必须引用 v3-only IDs；
- 证据追溯依赖 Knowledge -> Triple -> Path 链条；
- 没有 v3 knowledge/triples/paths 时，直接生成正式 TSV 会导致 required evidence IDs 缺失或被编造；
- 本蓝图应作为后续知识扩充和问题生成的覆盖约束，而不是最终数据文件。
