保存好就可以了。那份独立 closure review 现在可以作为后续收口的依据。

我继续把唯一的 **Final Microbatch B4-F1** 原文核验直接做完。这个对象值得认真核，因为它补的是 RAS 方向目前缺少的**直接定量摄食量证据**，不是又加一个边角指标。

# Stage 2E Final Microbatch B4-F1

```text
CURRENT_STAGE =
STAGE2E_FINAL_MICROBATCH_B4_F1_SOURCE_TEXT_VERIFICATION_ONLY

working_candidate_reference =
SRCREC-027

proposed_object_id =
S2E-B4-F1-01
```

来源：

**Ende et al. 2021, \*Low turbidity in recirculating aquaculture systems (RAS) reduces feeding behavior and increases stress-related physiological parameters in pikeperch during grow-out\*.**

## 1. Outcome 确实是直接定量 feed intake

这篇论文不是用 FCR、click、feeding duration 来代替摄食量。

Methods 明确：

```text
TFI = total feed intake per feeding
```

具体测量方式是：

- 每次逐批提供 pellet；
- 停止摄食后移除剩余 pellet；
- 未摄食 pellet 被计数、干燥；
- 从投喂量中扣除；
- 得到实际 `total feed intake`。

因此这一条可以明确冻结为：

```text
feeding_measurement_level =
F4_DIRECT_QUANTITATIVE_INTAKE
```

这和前面核过的 latency、total feeding time 是不同 outcome。

------

# 2. 原文确实存在显著的 TFI 组间差异

Results 明确报告：

```text
Total feed intake differed significantly
across turbidity treatments
P < 0.05
```

并且方向是：

```text
38 FAU highest
15 FAU intermediate
0 FAU lowest
```

Fig. 1C 也是专门的：

```text
Total Feed Intake (TFI, g)
```

所以核心结果本身有直接 Results-level 支持，不是从 Discussion 猜出来的。

摘要也报告低浊度组摄食量低于15和38 FAU组，并给出了显著性结果。

因此：

```text
RESULT_LEVEL_SUPPORT =
YES

INFERENTIAL_SUPPORT =
YES
```

------

# 3. 但绝对不能把它写成干净的“turbidity causes feed intake”

这里是这条证据最重要的边界。

Methods 明确说明三个处理是按固定顺序进行：

```text
0 FAU
→ 15 FAU
→ 38 FAU
```

不是三个 turbidity treatment 同期随机平行进行。

更麻烦的是三个时期的平均初始体重分别约为：

```text
0 FAU:
436.5 ± 60.9 g

15 FAU:
486.3 ± 68.2 g

38 FAU:
601.6 ± 120.5 g
```

作者自己说明这种体重差异来自**三个处理开展时间不同**。

同时9个tank都连接到同一套 recirculation system。

所以必须冻结：

```text
causal_isolation = NO

treatment_order_confounded = YES

time_cohort_confounded = YES

body_size_confounded = YES

shared_RAS_loop = YES
```

也就是说：

### 可以说

> 在 Ende et al. 2021 的连续 turbidity treatment periods 中，不同处理期的 pikeperch total feed intake 存在统计差异，其中38 FAU处理期观察到的摄食量最高，0 FAU最低。

### 不能说

> 增加浊度独立导致摄食量增加。

更不能说：

```text
38 FAU = optimal turbidity
38 FAU should be maintained in RAS
```

------

# 4. 我还发现一个需要保留的来源内部数字问题

这是前面 closure review 没特别指出的，但正式核验时值得留下。

摘要表述大意是：

```text
0 FAU feed intake
比38 FAU低约25%

0 FAU
比15 FAU低约10.5%
```



但 Results 又写：

```text
38 FAU TFI
比0 FAU高25%

38 FAU
比15 FAU高16%
```



“低25%”和“高25%”作为相反分母的百分比**数学上并不等价**。

因此我不建议正式 candidate claim 锁死这些百分比。

冻结：

```text
source_internal_consistency_flag =
EFFECT_SIZE_PERCENTAGE_WORDING_CONFLICT
```

但这**不影响方向和显著性核验**，因为：

- 两处方向一致；
- Results明确有 inferential significance；
- Fig.1C支持组间排序。

所以属于：

```text
NON_FATAL
```

而不是 HOLD 理由。

------

# 5. 最终收窄后的 verification object

我建议冻结成：

```text
verification_object_id =
S2E-B4-F1-01

working_candidate_reference =
SRCREC-027

source =
Ende et al. 2021

candidate_type =
DIRECT_RELATION

factor =
sequential turbidity treatment-period/group

factor_levels =
approximately 0 / 15 / 38 FAU

outcome =
total feed intake per feeding

feeding_measurement_level =
F4_DIRECT_QUANTITATIVE_INTAKE

result_direction =
CONDITION_DEPENDENT_GROUP_DIFFERENCE

support_polarity =
POSITIVE_ASSOCIATION_WITH_HIGHER_TURBIDITY_GROUPS

inferential_support =
YES

final_verdict =
VERIFIED

adjudication_authority =
GPT_DELEGATED_BY_USER
```

### Critical boundaries

```text
causal_isolation = NO

treatment_order =
SEQUENTIAL_0_15_38_FAU

treatment_order_confounded = YES

time_cohort_confounded = YES

body_size_confounded = YES

shared_RAS_loop = YES

direct_quantitative_intake = YES

management_threshold_allowed = NO

source_internal_consistency_flag =
EFFECT_SIZE_PERCENTAGE_WORDING_CONFLICT
```

------

# 6. 最终允许的结论

建议机器可用的 `allowed_conclusion`：

```text
Under the sequential turbidity-treatment periods studied by
Ende et al. 2021, directly quantified total feed intake differed
significantly among the observed pikeperch groups, with the
highest observed intake during the highest-turbidity period.

Because turbidity treatments were conducted consecutively,
fish body size differed across treatment periods, and tanks
shared one RAS, the result does not isolate an independent
causal effect of turbidity on feed intake.
```

`forbidden_extrapolation`：

```text
- turbidity independently causes increased feed intake
- 38 FAU is an optimal or recommended RAS turbidity
- the observed percentages are universally transferable
- the relation applies to other species/life stages
- this evidence supports automatic feeding control
```

------

# 7. Final Microbatch 判定

正式结果：

```text
STAGE2E_FINAL_MICROBATCH_B4_F1 =
COMPLETED

S2E-B4-F1-01 =
VERIFIED

WORKING_ROW =
SRCREC-027

EVIDENCE_FEATURE =
RAS_ENVIRONMENTAL_CONDITION
TO
DIRECT_QUANTITATIVE_FEED_INTAKE

F4_DIRECT_QUANTITATIVE_INTAKE =
YES

CAUSAL_ISOLATION =
NO

NARROWING_REQUIRED =
NO

HOLD =
NO

REJECTED =
NO
```

因此 Stage 2E ledger 下一次机械合并的**预期**状态变为：

```text
45 existing objects
+ 1 final microbatch object
=
46 verification objects

EXPECTED:

VERIFIED = 40
HOLD = 6
NARROWING_REQUIRED = 0
REJECTED = 0
```

coverage 预期：

```text
SRCREC-027:
NOT_COVERED
→ COVERED

EXPECTED_FINAL_COVERAGE:

COVERED = 39
PARTIALLY_COVERED = 6
NOT_COVERED = 42
UNCERTAIN = 0

TOTAL = 87
```

注意这仍然是**待 Codex 程序化复算确认的 expected count**，不是我拿计算器想当然之后宣布的数据库事实。

------

## 当前下一步

现在**不要再找 Batch4 第二条**。

唯一下一任务应该是：

```text
STAGE2E_FINAL_MICROBATCH_MATERIALIZATION
_AND_FINAL_CLOSURE_RECONCILIATION_ONLY
```

Codex只需要：

```text
新增 S2E-B4-F1-01
→ 45 objects 合并成46
→ SRCREC-027 更新coverage
→ 程序化复算87 rows
→ 对剩余48个non-covered/partial做最终closure reconciliation
→ 不允许再主动生成新batch
```

如果最终没有第二个真正的 `STRUCTURALLY_NECESSARY` gap，就应该：

```text
STAGE2E =
CLOSED_FOR_CURRENT_RESEARCH_SCOPE
```

然后我们才能返回项目总主线的下一阶段，而不是继续在 Stage2E 里养老。

> **建议留档：这份核验属于后续46-object ledger的直接学术依据，必须保存。**
> 推荐文件名：
>
> ```text
> stage2e_final_microbatch_b4_f1_src027_academic_verification_v1.md
> ```
>
> 建议仍保存到 `01_materialized_inputs`，然后下一步再给 Codex 发机械落盘指令。