可以。为了保证质量，我没有把剩下的学术判断扔给 Codex，而是直接按**论文原文 + 既有 Stage 2E 边界 + 前序判例一致性**重新核了一遍。

这一步现在可以收口。

# Stage 2E Batch3 剩余核验结果

先修正一个计数问题：

```text
Batch3_selected_working_rows = 10
Batch3_atomic_verification_objects = 12
```

不是之前暂估的 11 个。原因是有两条必须拆分，否则违反 `ONE_RELATION_ONE_CLAIM`：

```text
SRCREC-028
→ latency
→ total feeding time

SRCREC-023
→ ammonia removal
→ nitrite removal
```

所以 Batch3 最终应是 **10 个 working rows → 12 个 atomic verification objects**。人类喜欢把两个结果塞一格表里，然后再花三轮会议把它们拆开，我们这次直接省掉这项传统活动。

## 一、我对剩余 8 个 atomic objects 的最终判定

| Object         | Working row | 最终判定     | 收窄后的可接受含义                                           |
| -------------- | ----------- | ------------ | ------------------------------------------------------------ |
| **S2E-B3-05**  | SRCREC-062  | **HOLD**     | temperature-associated system groups 与 feeding-click activity 存在观测差异，但不能验证“temperature → clicks”的独立因果关系 |
| **S2E-B3-07A** | SRCREC-028  | **VERIFIED** | turbidity treatment-period/group 与 feeding latency 的差异，严格保留固定顺序、体重/时间混杂 |
| **S2E-B3-07B** | SRCREC-028  | **VERIFIED** | turbidity treatment-period/group 与 total feeding time 的差异，不能把 duration 当 intake |
| **S2E-B3-08**  | SRCREC-031  | **VERIFIED** | prediction / feature importance ≠ causality，作为 `CONSTRAINT_ONLY` |
| **S2E-B3-06A** | SRCREC-023  | **VERIFIED** | feeding frequency 与 biofilter ammonia removal 的**描述性比较** |
| **S2E-B3-06B** | SRCREC-023  | **VERIFIED** | feeding frequency 与 biofilter nitrite removal 的**描述性比较** |
| **S2E-B3-09**  | SRCREC-070  | **VERIFIED** | temperature → RAS-derived bio-element TAN removal，限定于 batch-reactor component experiment |
| **S2E-B3-10**  | SRCREC-082  | **VERIFIED** | hydraulic loading → trickling-biofilter N-TAN removal，关系有平台效应和交互，不是线性规则 |

下面是我为什么这样判。这里有几处如果放宽一点会更“漂亮”，但论文发表最怕这种漂亮。

------

## 二、最重要的一个 HOLD：B3-05

Costa Filho 2026 的结果本身很清楚：click activity 在不同温度处理之间有显著差异，GLS 的 treatment effect 和 treatment × time interaction 也显著。

但实验设计存在致命的处理层级问题：

> 每 4 个 aquarium 接入一个独立 recirculating system，而**每一个 system 只对应一个 temperature treatment**。

因此实际结构是：

```text
temperature
=
system identity
```

不是：

```text
multiple independent systems
within each temperature
```

所以论文虽然把四个 aquarium recordings 作为 `n=4 experimental units` 进入统计分析，但**温度是在系统层赋值的**。四个 aquarium 不能凭统计软件的一纸证明突然长成四套独立 RAS。

这与已经冻结的 `S2E-B1-05` 完全是同一个根本问题，而 B1-05 已经被你判为：

```text
HOLD
temperature completely confounded
with recirculating-system identity
```



因此为了前后治理一致性，我不会因为这次 outcome 从 food consumption 换成 clicks 就偷偷降低标准。

最终：

```text
S2E-B3-05 =
HOLD

reason =
TEMPERATURE_COMPLETELY_CONFOUNDED_WITH_RAS_SYSTEM_IDENTITY
```

允许保留：

```text
temperature-associated system groups
showed different click activity
```

禁止升级成：

```text
temperature independently caused
the click differences
```

同时：

```text
click activity ≠ feed intake
```

------

# 三、Ende 2021：B3-07A / 07B 可以 VERIFIED，但必须带着设计缺陷一起活着

论文直接报告：

- 低浑浊组 feeding latency 更长；
- 高浑浊组 total feeding time 更长；
- 差异达到 `p < 0.05`。

更具体地，高浑浊组总摄食时间比无浑浊组约长 38%，比中等浑浊组约长 29%。

但 Methods 给出了非常重要的限制：

```text
FAU 0
→ FAU 15
→ FAU 38
```

三个处理是**按固定顺序连续开展**的，不是同期随机处理；而三个阶段鱼的初始平均体重明显不同，作者自己说明体重差异来自试验开展时间不同。所有 9 个 tank 又连接同一个 RAS。

所以最终不能写：

```text
turbidity causally increases/decreases feeding behavior
```

只能冻结为：

```text
under the study's sequential turbidity-treatment periods,
the observed groups differed in latency / feeding duration
```

因此：

```text
S2E-B3-07A = VERIFIED
S2E-B3-07B = VERIFIED

causal_isolation = NO
treatment_order_confounded = YES
body_size/time_cohort_confounded = YES
shared_RAS_loop = YES
```

另外，07A 与 07B 必须继续拆着：

```text
latency ≠ feeding duration ≠ feed intake
```

这点不能再合回去。

------

# 四、Costa 2024：B3-08 是一个很有价值的 VERIFIED 边界证据

这篇论文的价值恰恰不是证明“哪个水质参数导致死亡”。

它使用树模型做 mortality prediction 和 feature importance，数据包含日死亡、水温、盐度、pH、氮相关变量等；同时没有完整采集 pathogen、bacteria、feeding pattern 等潜在重要变量。

更关键的是，作者明确承认：

```text
没有发现物理化学水质参数
与死亡值之间的直接因果关系
```

并指出还有未测量的病原、细菌和化学因素等可能参与。

所以：

```text
S2E-B3-08 = VERIFIED
support_statement_type = CONSTRAINT_ONLY
```

最终边界：

```text
feature importance ≠ causal effect
prediction ≠ causal identification
model association ≠ intervention evidence
```

并继续保留：

```text
VARIABLE_IDENTITY_STATUS =
TERMINOLOGY_CONFLICT
```

因为文章不同位置存在 `NO2` 与 “nitrate” 表述不一致的问题，不应替作者偷偷把化学物种统一掉。既然连论文自己都没统一，我们就别替氮元素做身份认证。

------

# 五、Guo 2025：这里必须再拆一次

原工作记录：

```text
SRCREC-023
feeding frequency
→ ammonia/nitrite removal
```

必须拆成：

```text
S2E-B3-06A
feeding frequency → ammonia removal

S2E-B3-06B
feeding frequency → nitrite removal
```

实验本身具有较好的结构：每个 tank 配有自己的 RAS 处理系统，每处理 3 个重复；FF1/FF2/FF3 分别每天投喂 1、2、3 次，同时保持**每日总投喂量相同**。

论文报告的平均 removal rate 是：

|         | FF1    | FF2        | FF3    |
| ------- | ------ | ---------- | ------ |
| ammonia | 18.46% | **22.49%** | 20.33% |
| nitrite | 5.75%  | **6.93%**  | 5.77%  |



但这里有一个非常容易被论文摘要带跑的问题。

我检查了 Statistical Analysis，作者明确列出的 inferential analysis 主要覆盖 growth 和 microbial community；**没有定位到 ammonia/nitrite removal-rate treatment comparison 对应的明确 ANOVA / p-value 检验**。

因此不能写：

```text
FF2 significantly improved ammonia removal
FF2 significantly improved nitrite removal
```

只能写：

```text
FF2 showed the highest observed mean ammonia removal rate
FF2 showed the highest observed mean nitrite removal rate
```

所以两条均：

```text
VERIFIED

comparison_support_type =
DESCRIPTIVE_COMPARISON

inferential_treatment_effect =
NOT_LOCATED

significance_claim_allowed =
NO
```

还有一个来源内部的小麻烦：Methods 一处写 culture water `18 ± 2°C`，紧接着实际监测温度却写成 `11.3–12.9°C`。

这不足以否掉 feeding-frequency comparison，但必须留下：

```text
source_internal_consistency_flag =
TEMPERATURE_CONTEXT_CONFLICT

effect_on_verdict =
NON_FATAL_BUT_LIMITS_CONTEXT_GENERALIZATION
```

------

# 六、Kinyage & Pedersen：B3-09 可以比较干净地 VERIFIED

这篇比前面几篇省心不少。

作者把来自稳定 freshwater RAS moving-bed biofilter 的成熟 bio-elements 转移到 triplicate 6-L batch reactors，并在其他条件尽量标准化的情况下测试：

```text
6
12
18
24
30
36 °C
```

TAN surface removal rate：

```text
6°C  ≈ 0.04
30°C ≈ 0.25
36°C ≈ 0.14
g TAN m⁻² d⁻¹
```

即 6→30°C 明显增加，但到 36°C 又下降。

所以：

```text
S2E-B3-09 = VERIFIED
```

但必须冻结范围：

```text
component =
RAS-derived moving-bed bio-elements

experimental_setting =
triplicate batch reactors

whole_RAS_performance_claim =
NO
```

以及：

```text
6→30°C increase
+
36°C decline

≠ temperature越高越好
```

更不能变成生产温度推荐。

------

# 七、Godoy-Olmos：B3-10 VERIFIED，但必须是 CONDITION_DEPENDENT

这是另一个很容易被写成“流量越大硝化越好”的来源，而论文实际结果明显不是那样。

研究使用独立 tank + trickling-filter subsystems，并联合测试：

```text
temperature
× TAN load
× hydraulic loading
```



总体 hydraulic-loading 主效应显著，但结果是：

```text
4 m³ m⁻² h⁻¹
→ removal rate 最低

8
vs
11 m³ m⁻² h⁻¹
→ 无显著差异
```

而且 TAN load × hydraulic loading 存在显著交互，temperature × TAN load 也显著。

因此：

```text
S2E-B3-10 = VERIFIED
result_direction = CONDITION_DEPENDENT
```

允许：

```text
4 was lower than 8/11 under the studied design;
8 and 11 were not significantly different overall.
```

禁止：

```text
higher hydraulic loading always improves TAN removal
```

这正是 evidence-constrained 数据集应该保留下来的非线性边界，否则知识图谱最后就会变成一本用箭头写成的民间偏方集。

------

# 八、Batch3 最终对账

原来 V1 的 4 个对象保持你已经签署的结果，不重新判：

```text
S2E-B3-01 = USER_VERIFIED
S2E-B3-02 = USER_VERIFIED
S2E-B3-03 = USER_VERIFIED
S2E-B3-04 = USER_VERIFIED
```

本次你已明确把剩余学术核验授权给我，所以后 8 个**不能伪造为 USER_VERIFIED**，应记录：

```text
adjudication_authority =
GPT_DELEGATED_BY_USER
```

最终 Batch3：

```text
SELECTED_WORKING_ROWS = 10

ATOMIC_VERIFICATION_OBJECTS = 12

USER_DIRECT_VERIFIED = 4

GPT_DELEGATED_VERIFIED = 7
GPT_DELEGATED_HOLD = 1

TOTAL_VERIFIED = 11
TOTAL_HOLD = 1

NARROWING_REQUIRED = 0
REJECTED = 0
```

其中唯一新增 HOLD：

```text
S2E-B3-05
=
temperature/system identity complete confounding
```

------

# 九、Stage 2E 全局账本因此应变成

前两批：

```text
33 objects
28 VERIFIED
5 HOLD
```

加入 Batch3：

```text
12 objects
11 VERIFIED
1 HOLD
```

所以待机械落盘后的正确总数应为：

```text
STAGE2E_VERIFICATION_OBJECTS = 45

VERIFIED = 39
HOLD = 6
NARROWING_REQUIRED = 0
REJECTED = 0
```

其中：

```text
DIRECT_USER_VERIFIED = 32
GPT_DELEGATED_VERIFIED = 7

PREVIOUS_USER_HOLD = 5
GPT_DELEGATED_HOLD = 1
```

而下面这些**仍然完全不变**：

```text
WORKING_CANDIDATE_RECORDS = 87

FORMAL_VERIFIED_CLAIMS = 0
FORMAL_EVIDENCE_RECORDS_ADMITTED = 0

FORMAL_SOURCE_ID = NOT_ASSIGNED
FORMAL_CLAIM_ID = NOT_ASSIGNED
FORMAL_ADMISSION = NOT_AUTHORIZED
```

`VERIFIED verification object` 不是 `formal verified claim`。这两个概念一旦混起来，后面的论文数据治理就会开始表演自由落体。

------

# 十、对 coverage 的预期影响

旧 coverage 是：

```text
COVERED = 28
PARTIALLY_COVERED = 7
NOT_COVERED = 52
UNCERTAIN = 0
```



Batch3 的 10 个 working rows 中：

- `SRCREC-011` 原来是 PARTIALLY_COVERED；
- 其余 9 个是 NOT_COVERED。

而现行 coverage contract 明确规定：**精确映射的 HOLD 也属于已经完成 verification attempt，不重新视为 NOT_COVERED**。

因此如果下一轮 Codex 机械重算无误，预期应该得到：

```text
EXPECTED_POST_BATCH3:

COVERED = 38
PARTIALLY_COVERED = 6
NOT_COVERED = 43
UNCERTAIN = 0

TOTAL = 87
```

注意我现在把它叫 **EXPECTED**，还没有把它冒充成已经本地复算后的权威结果。

------

# 十一、现在应该停在哪里

我**不建议现在开启 Batch4**。

Batch3 已经补上了此前最明显的几个结构性空洞：

```text
physiology / recovery evidence
measurement-surrogate boundary
prediction-vs-causality boundary
biofilter ammonia removal
biofilter nitrite removal
temperature-component response
hydraulic-loading component response
```

原 coverage audit 本身也已经说明，shortlist 以外大量未覆盖项属于普通直接关系、同来源冗余机制、预测模型变体或较低优先级补充。

所以现在正确的下一阶段不是再抓一批论文，而是：

```text
STAGE2E_BATCH3_RESULT_MATERIALIZATION
_AND_FINAL_COVERAGE_RECONCILIATION_ONLY
```

目的只有三个：

```text
1. 把本轮12个atomic objects正式机械落盘；
2. 重算87-row coverage；
3. 判断Stage2E是否可以正式关闭，还是确实还存在一个不可忽略的最后结构缺口。
```

Codex 下一步只负责**落表、计数、映射、静态一致性检查**，不允许重新解释论文，也不允许推翻今天的学术判定。

当前状态可以冻结为：

```text
STAGE2E_BATCH3_ACADEMIC_VERIFICATION =
COMPLETED

BATCH3_SELECTED_ROWS = 10
BATCH3_ATOMIC_OBJECTS = 12

BATCH3_VERIFIED = 11
BATCH3_HOLD = 1

NEW_HOLD =
S2E-B3-05

FORMAL_ADMISSION =
NOT_AUTHORIZED

NEXT_READINESS =
READY_FOR_STAGE2E_BATCH3_RESULT_MATERIALIZATION_AND_FINAL_COVERAGE_RECONCILIATION_ONLY
```

**这一轮到这里停止，不进入 Batch4、不进入 formal admission、不建 KB、不跑 LightRAG。**