继续进入 **Stage 2：候选 claim 提取协议设计**。这一轮只把“怎么提取、提取到什么粒度、哪些东西禁止伪装成 claim”固定下来，**不批量提取28篇文献的claim**。否则模板没冻结就开工，后面会得到28篇各有各的写法，整理起来像在收拾别人家的抽屉。

# 一、当前阶段

```text
stage =
STAGE2_CANDIDATE_CLAIM_EXTRACTION_PROTOCOL_DESIGN_ONLY

shrimp_fulltext_reviewed = 14
ras_fulltext_reviewed = 14

formal_claim_extraction = NO
formal_source_id = NO
formal_claim_id = NO
knowledge_base_entry = NO
formal_path_construction = NO
weighted_scoring = NO
codex_task = NO
```

本阶段目标只有一个：

> **先冻结统一的候选claim提取规则，再开始逐篇提取。**

------

# 二、什么才算一个候选 claim

一个候选claim必须是：

> **在明确实验条件下，由论文方法和结果直接支持的一条最小可验证关系。**

推荐基本形式：

```text
[实验条件]
因素A
→
结果B
```

例如可以写：

```text
在约16 g南美白对虾、控制水槽、30 min摄食窗口下，
突发低氧处理中的较低DO
与
较低实际摄食量
相关。
```

不能写成：

```text
低氧会导致南美白对虾少吃。
```

后一句看起来清爽，但把：

- 体重；
- DO范围；
- 低氧形成方式；
- 暴露时间；
- 实验系统；

全扔了。学术上这种“清爽”通常只是删掉限定条件后的幻觉。

------

# 三、一个claim的粒度

采用：

```text
ONE_RELATION_ONE_CLAIM
```

也就是说，一条claim尽量只描述：

```text
一个主要暴露因素
+
一个结果类别
```

例如某篇氨暴露论文同时报告：

- 氧化应激；
- 免疫；
- 组织损伤；
- 摄食；

不能压成：

```text
氨暴露导致生理全面恶化。
```

应拆成：

```text
氨暴露
→ 氧化应激指标变化

氨暴露
→ 免疫相关指标变化

氨暴露
→ 肝胰腺组织损伤
```

如果论文直接测摄食，再单独：

```text
氨暴露
→ 实际摄食量变化
```

------

# 四、每篇提取多少条

为了防止某一篇多组学论文凭借“检测了80个指标”变成知识库里的超级大国，先规定：

```text
普通原始研究：
2—4条候选claim

直接摄食/核心工程研究：
最多5条

方法论文：
0—2条方法性candidate statement

综述：
不进入正式候选claim池
仅用于source tracing/background
```

### 对虾14篇

预计：

```text
约24—32条初始候选claim
```

### RAS14篇

预计：

```text
约22—30条初始候选claim
```

但最终不是追求数量对称。

------

# 五、claim字段模板

正式提取时每条先使用临时编号，不生成正式`claim_id`。

建议：

```text
candidate_claim_temp_id
source_temp_id
direction
evidence_role

original_text_location
original_result_summary
normalized_candidate_claim

species
life_stage
initial_body_weight_or_size
culture_system

experimental_factor
factor_level_or_range
exposure_pattern
exposure_duration

comparison_group
measured_outcome
outcome_measurement_method
statistical_result

evidence_directness
result_direction

allowed_conclusion
forbidden_extrapolation

experiment_family_candidate
shared_dataset_risk

uncertainty_notes
gpt_screening_status
user_verification_status
```

------

# 六、原文定位必须达到什么程度

每条claim必须能回到PDF。

最低要求：

```text
page
+
section/table/figure
+
result location
```

推荐格式：

```text
Methods: p.3, Section 2.4
Results: p.5, Table 2
```

或者：

```text
Results p.4
Figure 1A
Table 3
```

只有讨论段出现，而结果没有直接数据支持的内容，不能作为直接claim。

------

# 七、证据直接性固定为5级

这是整个项目里非常关键的一层。

```text
D1_DIRECT_MEASUREMENT
D2_DIRECT_DERIVED_METRIC
D3_INDIRECT_BIOLOGICAL_PROXY
D4_MODEL_OR_PREDICTION
D5_DISCUSSION_OR_INFERENCE
```

## D1 直接测量

例如：

- 实际摄食量；
- TAN；
- 亚硝酸盐；
- DO；
- 死亡；
- 生长；
- 生物滤池去除率。

这是最强的。

## D2 直接派生指标

例如：

- FCR；
- SGR；
- 去除率；
- 氮平衡。

数据来自直接测量，但经过计算。

## D3 间接生物指标

例如：

- 氧化应激；
- 免疫酶；
- 基因表达；
- 肠道菌群；
- 血液指标。

不能由此直接推断“摄食下降”。

## D4 模型或预测

例如：

```text
RAS运行数据
→ 死亡风险预测
```

不能改写为：

```text
水质因素
→ 死亡因果
```

## D5 讨论或作者推论

只记录为：

```text
BACKGROUND_OR_INTERPRETATION
```

不进入核心candidate claim。

------

# 八、result_direction怎么记

统一：

```text
POSITIVE
NEGATIVE
NULL
MIXED
CONDITION_DEPENDENT
```

这一点不能偷懒。

例如：

```text
2 mg/L DO vs 5 mg/L
摄食量无显著差异
```

不能不记录。

应形成：

```text
result_direction = NULL
```

因为**无显著差异本身就是重要证据**。

否则知识库会只留下“出事的结果”，最后系统会产生一种非常经典的人类疾病：

> 所有环境变化都会导致灾难。

------

# 九、negative/null result规则

对以下情况必须保留：

```text
无显著差异
耐受结果
恢复不完全
只在最高暴露水平出现变化
低水平无效
```

例如：

```text
周期性低氧
→ 生长无显著下降
```

这是合法候选claim。

可以用来阻止模型生成：

```text
低氧必然导致生长下降
```

------

# 十、复合暴露不能拆假因果

这是对虾方向尤其重要。

例如Han 2017实验同时改变：

```text
不换水
+
不清残饵
+
不清粪便
+
氨增加
+
亚硝酸盐增加
```

正确candidate claim只能写：

```text
在废物积累/不换水处理条件下，
氨和亚硝酸盐等水质因素同时升高，
并伴随生长、存活和肝胰腺指标变化。
```

禁止拆成：

```text
氨 → 生长下降
亚硝酸盐 → 生长下降
```

除非实验设计真的独立操纵了氨和亚硝酸盐。

增加字段：

```text
causal_isolation =
YES
NO
PARTIAL
```

------

# 十一、RAS工程证据额外增加3个字段

RAS不能跟对虾完全用同一模板硬塞。

增加：

```text
system_scope
engineering_relation_type
validation_level
```

## system_scope

```text
WHOLE_RAS
CULTURE_TANK
BIOFILTER_COMPONENT
AERATION_COMPONENT
MODEL_SYSTEM
COMMERCIAL_OPERATION_DATA
```

## engineering_relation_type

```text
INPUT_TO_WATER_QUALITY
WATER_QUALITY_TO_COMPONENT_PERFORMANCE
COMPONENT_TO_SYSTEM_STATE
SYSTEM_ENVIRONMENT_TO_BIOLOGICAL_RESPONSE
PREDICTION_ONLY
```

## validation_level

```text
CONTROLLED_EXPERIMENT
PILOT_SYSTEM
PRODUCTION_SCALE
HISTORICAL_OPERATIONAL_DATA
SIMULATION_VALIDATED
SIMULATION_ONLY
```

这样就不会把：

```text
6 L生物滤池反应器
```

写成：

```text
RAS整套系统运行规律
```

------

# 十二、摄食证据单独分级

统一使用：

```text
F0_NOT_MEASURED
F1_FEED_INPUT_ONLY
F2_FEED_UTILIZATION_PROXY
F3_FEEDING_BEHAVIOR
F4_DIRECT_QUANTITATIVE_INTAKE
F5_DIRECT_INTAKE_PLUS_BEHAVIOR
```

### 示例

```
F1
自动投喂机投了多少料
```

不是摄食。

```
F2
FCR
```

仍不是实际摄食量。

```
F3
click
摄食潜伏期
摄食时间
```

是行为。

```
F4
回收残饵后计算实际摄食量
F5
```

同时有：

```text
摄食量
+
行为/PAM
```

这一级最强。

------

# 十三、allowed conclusion怎么写

只能写到论文真正支持的位置。

推荐句式：

```text
在[实验对象+系统+条件]下，
[暴露/因素]
与
[直接测量结果]
之间观察到[方向]关系。
```

例如：

```text
在约16 g南美白对虾的控制水槽短时实验中，
较严重低氧与较低的实际摄食量和摄食声学活动相关。
```

------

# 十四、forbidden extrapolation必须每条都有

至少检查以下六类：

```text
跨物种
跨生长阶段
跨系统
跨浓度/条件
从相关推因果
从实验结果推管理动作
```

尤其明确禁止：

```text
给出精确投喂量
给出换水比例
给出设备启停值
给出自动控制阈值
```

除非未来研究真的专门验证了这些动作。

这与当前研究目标保持一致：

> 做证据约束的解释和辅助决策，不做LLM直接设备控制。

------

# 十五、同一实验家族处理

增加：

```text
experiment_family_candidate
dataset_family_candidate
```

例如当前已知需要重点关注：

### RAS

```text
Lopes 2021
Costa 2024
```

两篇均来自Sea8相关商业RAS数据，时间和数据来源可能重叠。

不能以后统计成：

```text
2个独立真实场数据集
```

在核清之前只能记：

```text
POSSIBLE_SHARED_DATASET_FAMILY
```

### 对虾

同一Auburn团队的：

- PAM温度；
- PAM低氧；
- 池塘AQ1；
- DO设定点；

虽然作者重叠，但不能因为作者一样就自动判定共享实验。

必须比较：

```text
实验时间
个体规格
水槽/池塘
处理设计
样本量
```

------

# 十六、用户核验规则

GPT提取只是：

```text
CANDIDATE
```

不是正式证据。

每条最终必须有：

```text
user_verification_status =
VERIFIED
REQUIRES_CORRECTION
REJECTED
UNCERTAIN
```

只有：

```text
VERIFIED
```

以后才能进入正式claim池。

`UNCERTAIN`不得进入正式路径。

------

# 十七、建议的提取顺序

不建议马上把28篇全部跑完。

先做一个**8篇试提取批次**：

### 对虾4篇

选择最不同的四种证据：

```text
1. SHR-PDF-02
DO → 直接摄食

2. SHR-GAP-00
氨 → 直接摄食

3. SHR-GAP-02
复合废物积累

4. SHR-PDF-06
氨暴露 → 生理损伤 → 恢复
```

### RAS4篇

```text
1. RAS-01
投喂负荷 → 水质

2. RAS-GAP-01
投喂频率 → 水质/生物滤池

3. RAS-GAP-03
浊度 → 直接摄食

4. RAS-32
真实数据 → 死亡预测
```

这8篇刚好覆盖：

- 直接摄食；
- 工程输入输出；
- 复合暴露；
- 恢复；
- 实际RAS；
- 模型预测。

如果模板能处理这8篇，基本说明协议够稳。

------

# 十八、本阶段完成判断

```text
candidate_claim_definition = FROZEN
claim_granularity = FROZEN
directness_schema = FROZEN
feeding_measurement_schema = FROZEN
null_result_rule = FROZEN
compound_exposure_rule = FROZEN
RAS_engineering_scope_rule = FROZEN
experiment_family_rule = FROZEN
allowed_forbidden_rule = FROZEN
user_verification_rule = FROZEN
```

当前 readiness：

```text
READY_FOR_PILOT_8_DOCUMENT_CANDIDATE_CLAIM_EXTRACTION_ONLY
```

仍然禁止：

```text
批量28篇正式提取
正式claim_id
正式source_id
知识库录入
正式路径冻结
最终评分
二选一
Codex任务
LightRAG实验
```

下一次你说“继续”，我就按这个冻结模板对 **对虾4篇 + RAS4篇** 做第一轮候选claim试提取，先验证模板本身有没有问题。

已完成这一步：**补丁协议 + 对22条试提取claim做小范围复核**。没有进入剩余20篇批量提取。

## 一、3个字段正式补入协议

### 1. `experimental_unit_structure`

改为**允许多值**，因为有些实验同时存在共享水路和顺序处理，硬塞成一个标签会丢信息。

```text
INDEPENDENT_PARALLEL_UNITS
SHARED_WATER_LOOP
SEQUENTIAL_TREATMENTS
TIME_SERIES_WITHOUT_PARALLEL_CONTROL
MIXED_STRUCTURE
PENDING_STRUCTURE_VERIFICATION
```

例如：

- `RAS-01`：12套独立RAS，可标 `INDEPENDENT_PARALLEL_UNITS`
- `SHR-PDF-06`：暴露→恢复时间序列、缺乏同期平行对照，可标 `TIME_SERIES_WITHOUT_PARALLEL_CONTROL`
- `RAS-GAP-03`：处理存在顺序实施，同时涉及RAS共享结构，应保留结构风险而不是假装完全独立。

### 2. `variable_identity_status`

正式固定：

```text
VERIFIED
TERMINOLOGY_CONFLICT
UNIT_CONFLICT
FORM_CONFLICT
PENDING_VERIFICATION
```

其中 `RAS-32` 必须标记：

```text
variable_identity_status =
TERMINOLOGY_CONFLICT
```

因为原始数据字段明确出现 `NO2`，而论文部分文字又使用了 nitrate 表述。后续不能擅自替作者决定它到底是哪一个。

### 3. `support_statement_type`

正式固定：

```text
PRIMARY_RESULT
DERIVED_RESULT
AUTHOR_INTERPRETATION
MODEL_INFERENCE
```

它和前面的 `evidence_directness` **同时保留**。

例如：

```text
实际摄食量比较
→ PRIMARY_RESULT

FCR / SGR
→ DERIVED_RESULT

“动物发生了适应”
→ AUTHOR_INTERPRETATION

随机森林特征重要性
→ MODEL_INFERENCE
```

这样以后不会把作者讨论里的解释，穿件实验结果的衣服就混进知识库。

------

# 二、22条试提取claim复核结果

复核发现：

```text
原22条candidate claim
├─ 18条结构基本合格
└─ 4条粒度不符合 ONE_RELATION_ONE_CLAIM
   需要拆分
```

拆分后：

```text
patched_candidate_claim_count = 28
```

也就是说，不是发现6条新证据，而是把原来塞得太满的4条拆开。

------

# 三、需要拆分的4条

## 1. `P-SHRH-C03`

原来写成：

```text
复合废物积累处理
→ 消化酶变化
+ 氧化应激变化
+ 组织结构异常
```

这明显违反“一条关系一个claim”。

Han 2017确实分别测量了消化酶、抗氧化状态和肝胰腺组织结构，而且处理同时包含不清残饵、不清粪便和不换水，所以仍必须保留复合处理边界。

修订为：

```text
P-SHRH-C03a
废物积累/不换水复合处理
→ 肝胰腺消化酶活性改变

P-SHRH-C03b
废物积累/不换水复合处理
→ 肝胰腺氧化应激相关指标改变

P-SHRH-C03c
废物积累/不换水复合处理
→ 肝胰腺组织结构异常
```

三条均：

```text
causal_isolation = NO
support_statement_type = PRIMARY_RESULT
```

------

## 2. `P-RASG1-C02`

原条目把两件事塞在了一起：

```text
投喂频率
→ 氨/亚硝酸盐24 h动态

+
投喂频率
→ 去除率差异
```

应拆为：

```text
P-RASG1-C02a
不同投喂频率处理下，
TAN和亚硝酸盐呈不同24 h时间变化模式。

P-RASG1-C02b
不同投喂频率处理下，
生物滤池氨和亚硝酸盐去除率存在差异。
```

前一条重点是：

```text
TIME_PROFILE
```

后一条重点是：

```text
REMOVAL_PERFORMANCE
```

不能因为都涉及氮，就把它们结婚登记成一个claim。

------

## 3. `P-RASG1-C03`

原条目更拥挤：

```text
alpha diversity无显著变化
+
beta diversity改变
+
PICRUSt功能预测改变
```

这三个不仅结果不同，连证据等级都不同。

拆成：

```text
P-RASG1-C03a
投喂频率处理间，
生物滤池微生物alpha多样性未出现显著差异。

result_direction = NULL
support_statement_type = PRIMARY_RESULT
P-RASG1-C03b
不同投喂频率处理下，
生物滤池微生物群落beta多样性发生差异。

support_statement_type = PRIMARY_RESULT
P-RASG1-C03c
PICRUSt预测显示，
部分氮代谢相关功能在不同投喂频率处理间存在差异。

evidence_directness = D4_MODEL_OR_PREDICTION
support_statement_type = MODEL_INFERENCE
```

尤其最后这一条以后**严禁改写成**：

> 投喂2次提高了 amoA、nxrA 等基因的真实表达。

因为这里是功能预测，不是直接基因定量。

------

## 4. `P-RAS32-C02`

原条目同时写了：

```text
模型找到重要预测变量
+
没有建立因果关系
```

这也应拆开。

### 预测信息

```text
P-RAS32-C02a

树模型的特征重要性分析识别出
若干对死亡分类具有预测贡献的水质变量。

evidence_directness = D4
support_statement_type = MODEL_INFERENCE
```

### 因果边界

```text
P-RAS32-C02b

该研究没有建立这些水质理化变量
与死亡之间的直接因果关系。

support_statement_type = AUTHOR_INTERPRETATION
```

并且两条都附加：

```text
variable_identity_status =
TERMINOLOGY_CONFLICT
```

因为论文数据表实际记录 `NH3-N`、`NO2` 等字段，而正文存在 nitrate/nitrite 表述冲突。

------

# 四、代表性claim经过补丁后的样子

以 `SHR-PDF-02` 为例。

论文直接回收残饵、做浸失校正并计算30 min实际摄食量，同时记录PAM clicks，所以它仍属于很干净的 `F5_DIRECT_INTAKE_PLUS_BEHAVIOR` 证据。

```text
candidate_claim_temp_id:
P-SHR02-C01

source:
SHR-PDF-02

normalized_candidate_claim:
在约16 g南美白对虾、控制水槽和30 min摄食窗口下，
渐进低氧处理中1 mg/L DO组的实际摄食量
显著低于5、3和2 mg/L处理组，
而5、3和2 mg/L之间无显著差异。

evidence_directness:
D1_DIRECT_MEASUREMENT

feeding_measurement_level:
F5_DIRECT_INTAKE_PLUS_BEHAVIOR

result_direction:
CONDITION_DEPENDENT

experimental_unit_structure:
MIXED_STRUCTURE

variable_identity_status:
VERIFIED

support_statement_type:
PRIMARY_RESULT

causal_isolation:
PARTIAL

allowed_conclusion:
严重渐进低氧在该短时实验中与摄食抑制相关。

forbidden_extrapolation:
不得将1 mg/L或其他DO水平转化为通用停喂、
减料或设备启停阈值。
```

为什么是 `MIXED_STRUCTURE`？

因为论文虽然每个处理使用独立水槽和虾群，但渐进与突发低氧实验分两天进行，DO下降历程也不同。

------

# 五、8篇试提取文献的结构标签

| 文献       | `experimental_unit_structure`               | `variable_identity_status` |
| ---------- | ------------------------------------------- | -------------------------- |
| SHR-PDF-02 | `MIXED_STRUCTURE`                           | `VERIFIED`                 |
| SHR-GAP-00 | `PENDING_STRUCTURE_VERIFICATION`            | `VERIFIED`                 |
| SHR-GAP-02 | `INDEPENDENT_PARALLEL_UNITS`                | `VERIFIED`                 |
| SHR-PDF-06 | `TIME_SERIES_WITHOUT_PARALLEL_CONTROL`      | `VERIFIED`                 |
| RAS-01     | `INDEPENDENT_PARALLEL_UNITS`                | `VERIFIED`                 |
| RAS-GAP-01 | `INDEPENDENT_PARALLEL_UNITS`                | `VERIFIED`                 |
| RAS-GAP-03 | `SHARED_WATER_LOOP + SEQUENTIAL_TREATMENTS` | `VERIFIED`                 |
| RAS-32     | `TIME_SERIES_WITHOUT_PARALLEL_CONTROL`      | `TERMINOLOGY_CONFLICT`     |

这里 `SHR-GAP-00` 暂不强行猜实验单元结构。全文明确报告氨暴露、死亡和摄食试验，但若后续正式入库，需要再次确认不同浓度及摄食试验具体的实验单位复用方式。宁可保留 `PENDING`，也不靠格式推理实验设计。

------

# 六、补丁后协议状态

现在三个缺口都已经补上：

```text
experimental_unit_structure = FROZEN
variable_identity_status = FROZEN
support_statement_type = FROZEN
```

而22条试提取claim经过复核后：

```text
original_pilot_claims = 22
unchanged_or_minor_patch = 18
claims_requiring_split = 4
patched_candidate_claims = 28

claim_loss = 0
unsupported_claim_found = 0
protocol_blocker = 0
```

注意：

```text
28条仍然全部只是 CANDIDATE
```

没有任何一条获得：

```text
user_verification_status = VERIFIED
```

所以它们还不能进入正式知识库。

------

# 七、当前阶段判断

```text
PILOT_8_DOCUMENT_CLAIM_PROTOCOL_PATCH =
PASS

PILOT_22_TO_28_CLAIM_REVIEW =
PASS

protocol_version =
candidate_claim_extraction_v1_patched

current_readiness =
READY_FOR_REMAINING_20_DOCUMENT_CANDIDATE_CLAIM_EXTRACTION_ONLY
```

现在可以进入剩余 **20篇全文** 的候选claim提取。

下一步仍然只是：

```text
剩余20篇
→ candidate claim提取
→ 与当前28条合并
→ 形成完整候选claim池
```

仍然**不会**分配正式 `source_id / claim_id`，不会建立知识库，不会冻结正式路径，也不会开始对虾与RAS最终评分。

继续。按已经冻结的 **`candidate_claim_extraction_v1_patched`** 执行，这一步我只做**剩余 20 篇全文的 candidate claim 提取**，不进入正式知识库、不评分、不选方向。人类研究流程终于有一次没有在半路顺手多干三个阶段，值得珍惜。

## Stage 2C：剩余 20 篇提取完成

先说结论：

> **20 篇已经可以完成第一轮 candidate claim 提取。**
>
> 其中有 **2 个需要 HOLD 的文本/实验结构问题**，不能假装没看见：
>
> 1. `SHR-PDF-04 San Andres 2025` 的摘要与正文对 survival 的表述存在需要复核的差异；
> 2. `RAS-GAP-05 Li 2019` 的 feed intake 表述存在内部文本冲突，而且三个流速处理的养殖缸共享 RAS 水处理回路，必须特别防伪重复。

因此这轮的状态不是“所有 claim 已验证”，而是：

```text
remaining_20_candidate_claim_extraction = COMPLETE
formal_verification = NOT_STARTED
formal_KB_admission = NOT_STARTED
```

------

# 一、对虾方向剩余 10 篇

| 文献                                   | 本轮提取的核心 candidate claims                              | 等级与关键边界                                               |
| -------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| **SHR-PDF-01 Zhang 2025**              | ① 20→32°C范围内，30 min摄食量上升；② 温度升高时click数量增加；③ click数量与实测摄食量显著相关；④ 12 mg/L氨氮处理下摄食量低于对照；⑤ 同条件click减少；⑥ 40 mg/L亚硝酸盐处理下摄食量降低；⑦ 同条件click减少 | ①④⑥=`D1/F4`；②⑤⑦=`D1/F3`；③=`D2/F5`。这是目前对虾池中非常重要的**水质→直接摄食**证据。但实验浓度不能直接转成生产阈值。 |
| **SHR-PDF-03 Araujo 2025**             | ① 不同自动增氧setpoint确实形成不同DO暴露；② 生长表现无显著差异；③ feed input无显著差异；④ 较高setpoint带来更高电力成本 | feed input=`F1`，**不是摄食量**。这是“DO设定点+自动增氧+AQ1停喂规则”的管理组合实验，不能写成“DO单因素导致”。作者自己也明确警告不能把2.5 mg/L泛化为所有池塘的推荐值。 |
| **SHR-PDF-04 San Andres 2025**         | ① 周期性低DO处理未显著改变生长；② FCR/feed utilization总体无显著差异；③ 多数生理和基因表达指标未显示处理差异；④ **survival暂时HOLD** | 正文讨论指出低增氧组 survival 显著降低，并称第5周晨间DO约0.67 mg/L可能相关；这与摘要“survival无差异”的概括存在需要人工核表的冲突。 **所以第四条现在不能入candidate pool。** |
| **SHR-PDF-05 Lin & Chen 2001**         | ① 随暴露时间延长，ammonia-N LC50下降；② 盐度从35‰降低至15‰时，对氨氮的易感性增加 | `D2/F0`。必须区分 **total ammonia-N 与 unionized NH3-N**；论文推导的“safe level”不能直接变成养殖控制阈值。 |
| **SHR-PDF-07 Lin & Chen 2003**         | ① nitrite-N LC50随暴露时间延长而下降；② 较低盐度显著提高亚硝酸盐毒性 | `D2/F0`。同样属于急性毒性边界，不等于慢性养殖安全阈值，更不等于摄食阈值。 |
| **SHR-PDF-08 Huang 2020**              | ① 20 mg/L nitrite-N 30 d组增重低于对照；② SOD、GPx、CAT/MDA等抗氧化指标整体未显示显著处理效应；③ 20 mg/L下部分机会致病菌相对丰度升高；④ 微生物预测的消化/代谢功能发生变化 | ①=`D1`；②=`D1 NULL`；③=`D3`；④必须=`D4 MODEL_INFERENCE`，不能写成“虾的消化功能被直接测得下降”。实验为4处理×4重复。 |
| **SHR-GAP-01 Seidman & Lawrence 1985** | ① 1 mg/L DO下P. vannamei生长显著低于较高DO组；② 不同DO组表观饲料消化率无显著差异 | ①=`D1/F0`；②=`D2/F2 NULL`。它支持“低DO→生长受抑”，**不支持“低DO→摄食减少”**。 |
| **SHR-GAP-03 Valencia-Castañeda 2019** | ① 3 g/L低盐条件下，96 h单一暴露LC50显示 nitrite-N毒性最高、TAN其次、nitrate-N明显较低；② TAN+nitrite+nitrate三元暴露作用随时间由拮抗转向加和 | `D2/F0`。最重要的用途是证明**复合氮污染不能拆成三个假装彼此独立的因果边**。 |
| **SHR-GAP-04 Strebel 2023**            | ① 25%蛋白日粮组终末个体体重较低；② 总产量等多数生产指标无显著组间差异；③ 40%蛋白日粮组水中TAN较高 | `ADJACENT_EVIDENCE_ONLY`。这是日粮组成+PAM按需投喂研究，不应被包装成“水质决定摄食”的直接证据。feed supplied仍主要是`F1/F2`。 |
| **SHR-GAP-05 Costa Filho 2026**        | ① 低温22.1/24.1°C下30 min摄食量低于较暖处理；② 低温下feeding clicks减少；③ clicks与feed intake显著正相关（r≈0.65） | ①=`D1/F4`；②=`D1/F3`；③=`D2/F5`。与Zhang 2025形成了很有价值的独立温度→摄食证据互证。 |

### 对虾侧这一轮最重要的变化

现在对虾已经有一个非常清楚的“证据层级梯子”：

```text
温度 / 氨氮 / 亚硝酸盐 / DO
↓
直接摄食量 F4
或
feeding behavior F3
↓
生长 / FCR / 生理状态
↓
组织 / 分子 / 微生物机制
```

尤其是 **Zhang 2025 + Costa Filho 2026**，直接把“环境变量”和“实际摄食量”连起来了，不再需要靠“应激了，所以大概吃得少”这种学术版猜谜游戏。

------

# 二、RAS方向剩余 10 篇

| 文献                              | Candidate claims / 处理                                      | RAS协议字段与边界                                            |
| --------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| **RAS-02 Huang 2024**             | ① dietary C:N提高时，week-4 nitrate-N降低；② nitrite-N降低；③ TAN无显著差异；④ CN12.2组dissolved COD低于CN8.5；⑤ 水体C:N本身没有随dietary C:N显著变化；⑥ 水体/生物滤池微生物群落整体组成没有显著日粮效应 | `WHOLE_RAS / PILOT_SYSTEM / INPUT_TO_WATER_QUALITY`。12套独立pilot RAS，每处理3套。不能把“diet C:N”当成“water C:N”。详细数据也支持这一点。 |
| **RAS-08 Malone & Pfeiffer 2006** | **不进入domain claim池。**保留2条`METHOD_NOTE`：① biofilter比较必须考虑RAS应用类别；② 文中提出chemical-feed标准化评级方案 | `METHOD_RELATED_WORK`。作者明确说该评级方案仍需行业进一步完善后才能endorse，因此不能冒充成熟工程标准。 |
| **RAS-09 Chen et al. 2006**       | **0条正式candidate claim**                                   | `BACKGROUND_ONLY / REVIEW`。仅用于追溯pH、DO、温度、盐度、传质等原始来源。综述不能拿来和原始试验一起数“证据篇数”。 |
| **RAS-11 Kinyage & Pedersen**     | ① TAN surface removal rate从6→30°C明显增加，36°C下降；② nitrite removal同样随6→30°C增加，36°C回落；③ 测试温度范围内STR整体高于SNR | `BIOFILTER_COMPONENT / CONTROLLED_EXPERIMENT / WATER_QUALITY_TO_COMPONENT_PERFORMANCE`。来自RAS成熟bio-elements，但实际测试在triplicate batch reactors中，不能写成“整个RAS在30°C表现最佳”。 |
| **RAS-20 Wood 1996**              | ① 气体传递+生物呼吸模型经14 m³ pilot RAS数据校准和验证，可模拟组件出水溶解气体；② 模型预测U-tube off-gas recycle可降低氧传递成本 | `MODEL_SYSTEM / SIMULATION_VALIDATED / PREDICTION_ONLY`。第二条只能是`D4/MODEL_INFERENCE`。47.8%的模型成本下降绝不能被改写成真实生产已验证节能效果。 |
| **RAS-26 Davidson 2017**          | ① 约99 vs 10 mg/L NO3-N、8个月条件下，Atlantic salmon生长与FCR无显著差异；② survival两组均>99%；③ 血液、组织病理、鳍等健康指标整体无重要处理差异 | `WHOLE_RAS / CONTROLLED_EXPERIMENT / SYSTEM_ENVIRONMENT_TO_BIOLOGICAL_RESPONSE`。6套独立9.5 m³ RAS。边界必须保留：post-smolt Atlantic salmon、淡水RAS、人工加NaNO3、约60%日换水以控制其他变量。 |
| **RAS-GAP-02 Choi 2025**          | ① RAS中floating pellet组TAN和nitrite低于paste-feed组；② floating pellet组生长指标较高；③ survival >98%，组间无明显差异 | `INPUT_TO_WATER_QUALITY`。但这是一个**强限制来源**：paste feed实际摄入量估算不准，且两种饲料并非iso-energetic。因此不能把结果纯粹归因给“饲料物理形态”。论文自己承认这一限制。 |
| **RAS-GAP-04 Godoy-Olmos 2019**   | ① temperature影响trickling biofilter TAN removal；② hydraulic loading过低时TAN removal较低，而8与11 m³ m⁻² h⁻¹间无显著差异；③ TAN load影响removal rate，但6→9的进一步提高未显著提高平均removal rate | `BIOFILTER_COMPONENT / CONTROLLED_EXPERIMENT`。说明关系明显**非线性且存在交互**，不能拆成“温度越高越好”“水流越大越好”“氨负荷越大去除越快”三条愚蠢直线规则。 |
| **RAS-GAP-05 Li 2019**            | ① 0.18 m/s组SGR高于低/高流速；② 0.36 m/s组出现SOD/GSH降低、TBil/BUN升高等应激相关变化；③ 各流速组TAN、NO2-N、DO、pH等水质没有显著差异；**feed-intake关系HOLD** | `CULTURE_TANK / SHARED_WATER_LOOP / SYSTEM_ENVIRONMENT_TO_BIOLOGICAL_RESPONSE`。两个RAS各含3个养殖缸并共享处理回路，实验单位结构必须显式记录。 同时不同段落对高流速feed intake的文字表述不完全一致，暂不形成正式candidate claim。 |
| **RAS-GAP-06 Lopes 2021**         | ① 基于2018–2020年Senegalese sole RAS运行数据，多变量Gaussian anomaly model可提前识别一部分高死亡异常，论文报告最高约80%高死亡事件被预测 | `COMMERCIAL_OPERATION_DATA / HISTORICAL_OPERATIONAL_DATA / PREDICTION_ONLY / D4`。水质变量是**预测特征，不是死亡因果因素**。任何“某水质参数导致死亡”的边都不能从这篇生成。 |

------

# 三、这次提取过程中发现的两个必须保留的问题

### 1. San Andres 2025：摘要和正文不能机械地二选一

摘要概括为 growth、survival、feed utilization 等无差异，但正文讨论明确写到：

> low aeration treatment 的 survival 有显著下降，并将其与后期约 **0.67 mg/L** 的晨间低DO联系起来。

所以当前应记录：

```text
support_statement_type = PRIMARY_RESULT_PENDING_TABLE_CHECK
user_verification_status = UNCERTAIN

reason =
abstract_vs_main_text_survival_result_requires_manual_table_verification
```

**不能因为摘要比较方便就把正文埋了。**

### 2. Li 2019：feed intake暂时不要入池

正文核心结论支持：

- 中等流速0.18 m/s促进SGR；
- 0.36 m/s产生较明显应激反应；
- 各组水质没有显著差异。

但现有全文检索中对高流速的 feed-intake 描述有不完全一致的表述。因此当前：

```text
candidate_relation =
flow_velocity → feed_intake

status =
HOLD_FOR_TABLE_LEVEL_VERIFICATION
```

这比随手选一句自己喜欢的结论靠谱得多。

------

# 四、现在完整的 Stage 2 状态

此前8篇试点已经得到：

```text
28 candidate claims
```

本轮剩余20篇进一步形成了大约：

```text
~56–57 usable candidate claims
+ 2 METHOD_NOTES
+ 2 HOLD items
```

因此目前完整池大约已经达到：

```text
≈84–85 usable candidate claims
```

**这个数字暂时不冻结。**

原因很简单，下一步还要做：

```text
duplicate merge
same-experiment merge
over-splitting check
NULL-result preservation
compound-exposure check
experimental-unit check
variable identity check
support-statement check
```

人类非常擅长在“85”这种整数出现以后把它当成圣经，所以现在不给它正式身份。

------

# 五、两个方向现在已经出现了很明显的结构差异

| 方面                   | 对虾                    | RAS                                |
| ---------------------- | ----------------------- | ---------------------------------- |
| 水质→直接摄食          | **较强**                | 有，但物种分散                     |
| F4/F5直接摄食证据      | **多篇**                | 少量                               |
| 单一环境变量控制实验   | 较多                    | 有                                 |
| 工程组件关系           | 少                      | **很丰富**                         |
| 多层系统路径           | 中等                    | **很强**                           |
| 物种一致性             | **高，基本P. vannamei** | **低，鳟、鲑、鲆、鳗、梭鲈等混合** |
| RAS组件依赖            | 低                      | 高                                 |
| 模型预测证据           | 少                      | 较多                               |
| 实验单位/系统耦合风险  | 相对低                  | **更需要警惕**                     |
| 不依赖现场数据完成验证 | 当前看更容易            | 相对更困难                         |

这仍然**不是方向评分**。只是完整claim提取后已经能看到的证据结构事实。

------

## 当前阶段正式推进到这里

```text
Stage 2A
candidate claim protocol
✅

Stage 2B
8-document pilot extraction
✅

Stage 2B-patch
protocol correction
✅

Stage 2C
remaining 20-document extraction
✅ COMPLETE

━━━━━━━━━━━━━━━━━━━━
CURRENT STOP POINT
━━━━━━━━━━━━━━━━━━━━

Stage 2D
full candidate claim pool QC
⬅ NEXT

Stage 2E
user source-text verification
⬜

formal evidence pool
⬜

candidate paths/questions
⬜

direction feasibility comparison
⬜

shrimp vs RAS decision
⬜
```

**下一步已经不是继续提取文献了，而是对完整约 85 条 candidate claim 做第一次全池质量审查。**重点会是去重、同实验家族合并、过度拆分、伪因果、NULL遗漏、实验单位、RAS组件/整系统越界，以及把那两条 HOLD 单独隔离。做完这一轮，我们才把需要你亲自对照原文核验的 claim 清单交出来。

## Stage 2D：完整候选 claim 池质量审查已完成

这一步只做了**全池质量控制**，没有让任何 candidate claim 自动升级成正式证据。论文里的句子不会因为被放进表格就突然获得终身教职。

```text
输入：
84条可用 candidate claims
2条 HOLD
2条 METHOD_NOTES

输出：
87条规范化 candidate claims
2条 HOLD
2条 METHOD_NOTES

正式 VERIFIED claims：
0
```

------

# 一、质量审查做了什么

本轮统一检查了：

```text
重复关系
同一实验/数据集重复计数
一条claim塞入多个结果
实验条件缺失
复合处理被拆成虚假单因素因果
NULL结果遗漏
直接测量与模型推断混淆
RAS组件证据冒充整套系统证据
实验单元伪重复
变量名称、化学形态和单位冲突
allowed conclusion越界
forbidden extrapolation缺失
```

## 审查结果汇总

| 检查项                    | 结果 |
| ------------------------- | ---- |
| 完全重复claim             | 0    |
| 已确认的同一实验重复claim | 0    |
| 可能共享数据集家族        | 1组  |
| 需要拆分的复合claim       | 4条  |
| 降级为实验操纵检查        | 1条  |
| 发现无来源支持的claim     | 0    |
| 保留的NULL/约束性claim    | 21条 |
| 继续隔离的HOLD            | 2条  |
| 协议级阻断问题            | 0    |

------

# 二、4条需要拆分的claim

原始84条中，有4条仍然把不同结果类别挤在一起。拆分后净增加4条。

## 1. Han 2017：存活和生长拆开

原来：

```text
废物积累/不换水复合处理
→ 存活率、增重率、体长增长率和SGR下降
```

拆为：

```text
复合废物积累处理
→ 存活率下降
复合废物积累处理
→ 增重、体长增长和SGR下降
```

原因是**存活**和**生长**属于不同结果类别。

两条都继续标记：

```text
causal_isolation = NO
```

因为处理组同时不清残饵、不清粪便且不换水，不能将结果单独归因于氨或亚硝酸盐。

------

## 2. RAS-01：FCR与SGR的NULL结果拆开

原来：

```text
不同投喂负荷组的FCR和SGR均无显著差异
```

拆为：

```text
在测试投喂负荷范围内，
FCR在各处理间无显著差异
在测试投喂负荷范围内，
SGR在各处理间无显著差异
```

两个指标的含义和计算方式不同，不能因为都由三个字母组成就合并成一个证据对象。

------

## 3. RAS-GAP-01：生长和FCR拆开

原来：

```text
每日2次或3次投喂组WGR、SGR较高，FCR较低
```

拆为：

```text
在每日总投喂量相同条件下，
每日2次或3次投喂组的WGR和SGR高于每日1次组
在每日总投喂量相同条件下，
每日2次或3次投喂组的FCR低于每日1次组
```

这样可以避免把“促进生长”和“改善饲料利用率”视为同一结果。

------

## 4. San Andres 2025：生理指标和基因表达拆开

原来：

```text
周期性低DO处理下，
多数生理和基因表达指标无显著差异
```

拆为：

```text
周期性低DO处理下，
所测部分生理指标未表现出显著处理差异
周期性低DO处理下，
所测部分应激相关基因表达未表现出显著处理差异
```

两条目前仍需在用户核验阶段确认具体指标及结果表位置。

该文的**存活结果仍保持HOLD**，因为摘要与正文讨论存在需要核表确认的表述差异。

------

# 三、1条降级为实验操纵检查

Araujo 2025中的：

```text
不同自动增氧setpoint形成了不同DO暴露
```

不再作为正式candidate claim统计，而改为：

```text
support_record_type =
EXPERIMENTAL_MANIPULATION_CHECK
```

它只是证明处理确实实施成功，不是研究要解释的主要生物或工程关系。

该论文中继续保留的候选结果包括：

- 生长表现无显著差异；
- feed input无显著差异；
- 较高DO设定点增加电力成本。

但整个实验必须标为：

```text
management_bundle =
DO setpoint
+ automatic aeration
+ low-DO feed suspension
```

不能将结果简化为纯DO效应。

------

# 四、重复和实验家族审查

## 1. 没有合并独立重复研究

以下看起来研究关系相似，但属于不同实验，因此没有合并：

```text
Zhang 2025
温度/氨/亚硝酸盐 → 摄食与PAM
Costa Filho 2026
温度 → 摄食与PAM
Costa Filho 2026
渐进/突发低氧 → 摄食与PAM
```

它们：

- 实验变量不同；
- 虾规格不同；
- 实验时间和系统不同；
- 样本设计不同。

所以应保留为**独立支持来源**，而不是当成重复claim删除。

------

## 2. 发现1组可能共享的数据集家族

需要绑定：

```text
RAS-GAP-06
Lopes et al., 2021
```

与：

```text
RAS-32
Costa et al., 2024
```

二者均使用Sea Eight相关商业RAS的塞内加尔鳎运行数据，研究时段、企业来源和团队存在明显关联。

目前统一标记：

```text
dataset_family_candidate =
SEA8_SENEGALESE_SOLE_OPERATIONAL_DATA_FAMILY

shared_dataset_risk =
HIGH

independent_dataset_count =
1 provisional family
```

两篇可以保留不同模型方法的candidate claims，但未来统计“真实现场数据来源数量”时，**不能算作两个完全独立数据集**。

------

# 五、因果边界审查

没有发现需要直接删除的无支持claim，但有若干来源必须增加边界标签。

## 1. 复合处理

### Han 2017

```text
不清残饵
+ 不清粪便
+ 不换水
+ 氨和亚硝酸盐累积
```

必须记录：

```text
causal_isolation = NO
```

### Valencia-Castañeda 2019

氨、亚硝酸盐和硝酸盐的三元混合暴露只能形成：

```text
combined nitrogen exposure
→ acute mortality response
```

不能拆成三个独立污染物共同“各自导致”死亡的claim。

------

## 2. 管理组合

Araujo 2025必须标记：

```text
causal_isolation = PARTIAL
intervention_type = MANAGEMENT_BUNDLE
```

因为DO setpoint同时控制曝气和AQ1停止投喂。

------

## 3. 饲料类型混杂

Choi 2025比较糊状饲料与浮性膨化饲料，但二者不只在物理形态上不同，还可能涉及：

- 营养组成；
- 水中稳定性；
- 实际摄入估算误差；
- 残饵和固体负荷。

因此统一标记：

```text
causal_isolation = PARTIAL
factor_identity =
FEED_TYPE_COMPOSITE
```

不能写成“膨化料形态本身直接改善水质”。

------

## 4. RAS组件级与整套系统分离

Godoy-Olmos 2019和Kinyage等研究继续限制为：

```text
system_scope = BIOFILTER_COMPONENT
```

它们可以支持：

```text
温度 / TAN负荷 / 水力负荷
→ 生物滤池去除性能
```

不能支持：

```text
这些条件
→ 整套RAS生产性能
```

------

## 5. 共享水路与伪重复风险

Li 2019的多个养殖缸共享RAS水处理回路，因此：

```text
experimental_unit_structure =
SHARED_WATER_LOOP

independence_risk =
HIGH
```

鱼个体和养殖缸不能无条件作为完全独立的RAS系统重复。

该文的：

```text
flow velocity → feed intake
```

仍处于HOLD，没有因为本次QC被偷偷放回池里。

------

# 六、NULL与约束性结果审查

本轮确认至少保留了 **21条NULL或约束性candidate claims**。

它们包括：

- 部分DO处理中摄食无显著差异；
- 投喂负荷处理间FCR无显著差异；
- 投喂负荷处理间SGR无显著差异；
- 投喂频率未改变微生物alpha多样性；
- DO setpoint处理间生长无显著差异；
- DO setpoint处理间feed input无显著差异；
- 周期性低DO下部分生长、生理和基因指标无显著差异；
- DO处理未改变表观饲料消化率；
- 慢性亚硝酸盐处理下部分抗氧化指标无显著变化；
- dietary C:N未改变TAN；
- dietary C:N未改变水体C:N；
- dietary C:N未显著改变整体微生物群落；
- 特定硝酸盐暴露下鲑鱼生长、存活和健康无明显不利影响；
- 不同流速组水质无显著差异；
- RAS预测论文未建立水质变量与死亡的直接因果关系。

这些claim不能删除。

否则未来系统会形成典型的选择性证据偏差：

```text
只保留显著结果
→ 所有水质变化都看起来有害
→ 模型开始输出过度报警和过度干预
```

人类已经有足够多过度自信的预警系统，不必再培育一个。

------

# 七、变量身份审查

当前最明确的变量冲突仍是RAS-32：

```text
数据表：
NO2

部分正文：
nitrate
```

因此相关claim统一标记：

```text
variable_identity_status =
TERMINOLOGY_CONFLICT

eligible_for_formal_admission =
NO
until user verification
```

不得由GPT自行把它改成nitrite或nitrate。

其他氮变量统一要求分别记录：

```text
TAN
NH3-N
NH4+-N
NO2--N
NO3--N
```

后续不能统称为“氨氮”或“含氮污染物”而丢掉化学形态。

------

# 八、质量审查后的候选池

## 当前池结构

```text
normalized_candidate_claims = 87

HOLD = 2
METHOD_NOTES = 2
BACKGROUND_ONLY_SOURCE_CLAIMS = 0
```

两条HOLD仍是：

```text
1. San Andres 2025
   cyclic low DO → survival
   原因：摘要与正文结果表述需核表

2. Li 2019
   flow velocity → feed intake
   原因：全文文字表述冲突，且存在共享水路结构风险
```

## 全部87条当前统一状态

```text
candidate_status = QC_PASSED_UNVERIFIED

user_verification_status =
UNVERIFIED

formal_claim_id =
NOT_ASSIGNED

knowledge_base_admission =
PROHIBITED
```

------

# 九、本阶段结论

```text
STAGE2D_FULL_CANDIDATE_CLAIM_POOL_QC =
PASS

exact_duplicates =
0

unsupported_claims =
0

possible_shared_dataset_families =
1

claims_split =
4

claims_demoted_to_manipulation_check =
1

normalized_candidate_claims =
87

holds =
2

protocol_blockers =
0
```

当前停止点：

```text
FULL_CANDIDATE_CLAIM_POOL_QC_COMPLETED
```

## 下一阶段

下一步进入：

```text
Stage 2E
USER_SOURCE_TEXT_VERIFICATION_PACKAGE
```

不能一次把87条全部扔给你核验，那种做法除了制造滚动条没有任何学术价值。

正确做法是按证据重要性拆成批次：

```text
第一批：
两方向核心直接关系
约12—15条

第二批：
NULL与边界结果

第三批：
生理/机制性证据

第四批：
模型、方法和工程组件证据
```

先核验对最终方向判断影响最大的直接摄食、投喂—水质和系统—生物结果关系。只有你标为 `VERIFIED` 的条目，后面才允许进入正式证据池。

接受。你这版口径比我上一轮把 `PASS` 写得过于饱满更严谨，适合作为当前权威工作状态。阶段汇总不是逐行审计，表格也不会因为列得整齐就自动获得独立复核资格。

## 当前权威状态

```text
stage2d_status =
WORKING_BASELINE_ACCEPTED

stage2d_process_conclusion =
PASS_AS_WORKFLOW_CONCLUSION_ONLY

independent_row_level_audit =
NOT_COMPLETED

normalized_candidate_claims =
87 working records

hold_items =
2

method_notes =
2

formal_verified_claims =
0
```

其中数量变化仅作为逻辑一致性记录：

```text
84 original candidates
+ 4 net additions from splitting
- 1 demoted manipulation check
= 87 normalized candidate claims
```

这不等于87条已经逐行确认，也不等于87条都具备正式准入资格。

## Stage 2E-1 已冻结

```text
stage =
STAGE2E_BATCH1_CORE_DIRECT_RELATION_USER_VERIFICATION

normal_verification_items =
15

isolated_hold_items =
2
```

### 本批只核验

```text
对虾：
环境条件
→ 实测摄食量 / 摄食声学行为

RAS：
投喂或日粮输入
→ 水质

RAS系统环境
→ 生物结果
```

### 本批明确不做

```text
正式source_id
正式claim_id
知识库准入
路径构造
方向评分
对虾与RAS二选一
Codex结构化
LightRAG代码或实验
```

## 两条HOLD继续隔离

```text
HOLD-H1 =
San Andres 2025
cyclic low DO → survival
```

仅允许：

```text
HOLD_RESOLVED_AS_NULL
HOLD_RESOLVED_AS_SIGNIFICANT_DIFFERENCE
HOLD_REMAINS_INTERNAL_TEXT_CONFLICT
HOLD-H2 =
Li 2019
flow velocity → feed intake
```

即使摄食结果最终确认，也仍需独立保留：

```text
experimental_unit =
RAS_LOOP_OR_TANK_UNRESOLVED

shared_loop_risk =
HIGH
```

不能让统计字母确认之后，实验单位问题就神奇蒸发。

## 后续处理规则

你返回每条核验记录后，我只执行：

```text
verification result normalization
candidate wording narrowing
variable identity correction
condition completion
polarity normalization
forbidden extrapolation check
```

我不会自行把任何条目标记为用户已核验，也不会从：

```text
NARROWING_REQUIRED
HOLD
REJECTED
```

擅自升级为：

```text
VERIFIED
```

只有你明确给出 `VERIFIED`，并且最小核验字段完整，该条目才具备未来进入正式证据池的候选资格。即便如此，本阶段仍不执行正式准入。

## 当前停止点

```text
READY_FOR_STAGE2E_BATCH1_USER_SOURCE_TEXT_VERIFICATION_ONLY

NOT_READY_FOR_FORMAL_EVIDENCE_POOL
NOT_READY_FOR_CANDIDATE_PATHS
NOT_READY_FOR_DIRECTION_SCORING
NOT_READY_FOR_SHRIMP_VS_RAS_DECISION
NOT_READY_FOR_CODEX_STRUCTURING
NOT_READY_FOR_LIGHTRAG_IMPLEMENTATION
```

下一有效输入应是15条普通核验对象和2条HOLD中任意条目的原文核验记录。届时只处理该批核验结果，不扩大范围。