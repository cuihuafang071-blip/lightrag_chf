我已经把这 6 个产物做了独立复核。结论不是直接接受 Codex 的 `BATCH4_RECOMMENDED = NO`。

```text
GPT_INDEPENDENT_STAGE2E_CLOSURE_REVIEW =
PASS_FOR_MATERIALIZATION
PASS_FOR_45_OBJECT_LEDGER
PASS_FOR_POST_BATCH3_COVERAGE
FAIL_FOR_ZERO_STRUCTURAL_GAP_CONCLUSION
```

## 1. Codex 的机械落盘部分通过

我程序化复算确认：

```text
Batch3:
10 selected working rows
12 atomic objects
11 VERIFIED
1 HOLD
4 USER_DIRECT
8 GPT_DELEGATED_BY_USER

Stage2E:
45 unique objects
39 VERIFIED
6 HOLD

Post-Batch3 coverage:
38 COVERED
6 PARTIALLY_COVERED
43 NOT_COVERED
0 UNCERTAIN
= 87
```

而且：

- 原33个对象的25个共同字段 **0个单元格发生变化**；
- 只有预定的10条 working rows 改变 coverage；
- `SRCREC-023`、`SRCREC-028` 正确保留 `MULTI_OBJECT_TO_ONE_ROW`；
- `SRCREC-062` 虽然是 HOLD，但按照既定协议仍属于完成了精确核验的 `COVERED`；
- reverse map 45/45 可回溯，没有悬空 object/row；
- 结果报告也明确保持 `formal_verified_claims=0`、`formal admission=NOT_AUTHORIZED`。

所以**不用重跑 Batch3，也不用修这5张表的机械部分**。

------

# 2. 但“STRUCTURALLY_NECESSARY_GAPS = 0”我不同意

我重新检查了剩余49条非完全覆盖记录。

发现一个之前 shortlist 设计时漏掉、而且从你的研究目标看不能轻易归为“低优先补充”的对象：

```text
SRCREC-027
Ende et al. 2021
RAS turbidity
→ total feed intake
```

它非常特殊，因为在当前87条 working baseline 中，它是 **RAS方向唯一明确标成：**

```text
feeding_measurement_level =
F4_DIRECT_QUANTITATIVE_INTAKE
```

也就是说，目前 RAS 分支虽然已经有：

```text
FCR
feeding latency
feeding duration
feed-input manipulations
biofilter responses
growth/stress
prediction boundaries
```

但还没有一条已经完成核验的：

```text
RAS environmental condition
→ direct quantitative feed intake
```

这对于“水质－投喂协同解释”的研究主线不是边角料。

------

# 3. 更关键的是，这条原文证据其实相当明确

Ende 2021直接报告：

- 0 FAU组 feed intake 低于38 FAU组；
- 0 FAU也低于15 FAU；
- total feed intake across turbidity treatments 存在统计差异。

Results进一步明确，total feed intake 在高浑浊组最高，并报告处理间显著差异。

所以它不是“只有讨论里随口提一句”的弱证据。

### 但它必须带上与 B3-07A/B 相同的强限制

这篇实验不是漂亮的同期独立处理设计。

原文明确：

```text
0 FAU
→ 15 FAU
→ 38 FAU
```

是**依次开展**的，而且三个阶段鱼的平均体重不同；9个tank共用一套 recirculation system。

因此它只能支持类似：

```text
在该研究的连续turbidity treatment periods中，
不同处理期观察到total feed intake差异。
```

不能写成：

```text
turbidity independently caused feed intake to increase
```

也不能把38 FAU变成推荐值。

------

# 4. 为什么这会改变 Stage2E closure 判断

现在已经核了同一篇文章的：

```text
SRCREC-028
turbidity → feeding latency
turbidity → total feeding time
```

但把更直接的：

```text
SRCREC-027
turbidity → total feed intake
```

留在 `NOT_COVERED`，然后宣称：

```text
STRUCTURALLY_NECESSARY_GAPS = 0
```

这个逻辑不够稳。

行为代理已经核了，**直接摄食量反而没核**。对于你的实验主线，这个优先级倒过来了。

因此我把 Codex 报告里的：

```text
SRCREC-027 =
LOW_PRIORITY_SUPPLEMENT
```

修正为：

```text
SRCREC-027 =
STRUCTURALLY_NECESSARY
```

------

# 5. 独立 closure review 的正式结论

应该改成：

```text
STAGE2E_MATERIALIZATION_STATUS =
PASS

STAGE2E_45_OBJECT_LEDGER =
PASS

POST_BATCH3_COVERAGE_RECONCILIATION =
PASS

CODEX_CLOSURE_RECOMMENDATION =
NOT_ACCEPTED_AS_WRITTEN

STRUCTURALLY_NECESSARY_GAPS =
1

STRUCTURALLY_NECESSARY_OBJECT =
SRCREC-027

BATCH4_RECOMMENDED =
YES_BUT_SINGLE_OBJECT_FINAL_MICROBATCH_ONLY
```

所以当前：

```text
STAGE2E =
NOT_CLOSED_YET
```

但别被“Batch4”三个字吓到，它不是再抓十篇论文。

实际上只需要：

```text
1 working row
→ 1 atomic verification object
→ 1 final coverage update
```

------

# 6. 我建议把它定义成“final microbatch”，而不是正常 Batch4

阶段名可以冻结成：

```text
STAGE2E_FINAL_MICROBATCH_B4_F1
```

唯一对象：

```text
working_candidate_reference =
SRCREC-027

source =
Ende et al. 2021

factor =
turbidity treatment-period

outcome =
total feed intake

measurement_level =
F4_DIRECT_QUANTITATIVE_INTAKE
```

### 本轮目的

只补：

> **RAS环境条件 → 直接定量摄食量**

这一条目前缺失的结构。

### 必须冻结的边界

```text
treatment_order =
0 → 15 → 38 FAU sequential

shared_RAS_loop =
YES

body_size/time_cohort_confounding =
YES

causal_isolation =
NO

feed_intake =
DIRECT_QUANTITATIVE_OUTCOME

management_threshold =
NOT_ALLOWED
```

### 禁止顺手再核

```text
glucose
lactate
cortisol
growth
其他water-quality指标
其他Ende结果
```

否则“最后一条”很快又会自然繁殖成八条，这是科研项目最常见的生态现象。

------

# 7. 这一步做完后的预期状态

当前是真实已复算：

```text
38 COVERED
6 PARTIAL
43 NOT_COVERED
```

如果 `SRCREC-027` 完成精确verification attempt，预计：

```text
EXPECTED_FINAL_COVERAGE:

COVERED = 39
PARTIALLY_COVERED = 6
NOT_COVERED = 42
UNCERTAIN = 0

TOTAL = 87
```

然后再审剩余48个 non-covered/partial rows。

基于我目前逐类检查的结果，我没有看到第二个同等级的结构缺口。因此**这1条完成后，Stage2E大概率就应该正式关闭，不再开常规 Batch4/Batch5。**

------

# 8. 下一步执行方式

考虑你之前明确要求“质量优先”，这一个对象我建议：

```text
GPT =
原文核验 + 边界判断

Codex =
结果落盘 + 46-object ledger合并 + 最终coverage重算
```

而不是让 Codex 自己决定它是否 VERIFIED。

当前 readiness 应设置为：

```text
NEXT_READINESS =
READY_FOR_STAGE2E_FINAL_MICROBATCH_B4_F1_SOURCE_TEXT_VERIFICATION_ONLY
```

**现在还不生成 Codex 指令。**

按照我们已经约定的治理方式，先把本轮必要性、范围、允许/禁止事项、唯一对象和停止条件固定清楚；下一步再完成这一条的原文核验，然后才让 Codex机械收口。

> **建议留档：这份独立 closure review 很重要。**
> 建议保存为：
>
> ```text
> stage2e_independent_closure_review_and_final_microbatch_decision_v1.md
> ```
>
> 因为它正式推翻了当前 Codex 报告中的 `STRUCTURALLY_NECESSARY_GAPS=0 / BATCH4_RECOMMENDED=NO`，以后不能只留下聊天记录，否则过几天又得重新考古。