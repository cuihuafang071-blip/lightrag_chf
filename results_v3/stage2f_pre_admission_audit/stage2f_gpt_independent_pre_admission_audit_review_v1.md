继续完了。现在我可以给出 **Stage2F-B 的正式独立审查结论**。

```text
GPT_INDEPENDENT_STAGE2F_B_PRE_ADMISSION_AUDIT_REVIEW =
PASS_WITH_MANDATORY_BOUNDED_CORRECTION
```

不是 `FAIL_CLOSED`。40-object audit 的总体结构、来源分组、locator 数量、HOLD 排除、formal-ID 边界都成立，但 **Codex 的 26 READY 不能原样冻结**。我发现了两类确定性问题。

## 一、整体审计骨架通过

我独立读取并对账了全部 6 个产物：

```text
readiness ledger = 40 rows
source candidates = 18
locator candidates = 80
reverse map = 40
blocker register = 14
summary = complete
```

Codex 的结构统计真实成立：

```text
26 READY
13 BLOCKED_ATOMICITY
1 BLOCKED_VARIABLE_IDENTITY
= 40

HOLD_EXCLUDED = 6

SOURCE_CANDIDATES = 18
CLAIM_CANDIDATES = 40
LOCATOR_CANDIDATES = 80
```

没有 formal ID、canonical record 或 admission 越权行为。审计报告对此的汇总与实际文件一致。

13 个 `BLOCKED_ATOMICITY` 我也逐条检查过。目前**全部接受**，没有发现 Codex 把“composite factor”单纯因为复合就误杀的情况。这里主要是真正的 multi-outcome bundle，或者一个冻结对象同时包含显著和 NULL contrasts，需要未来授权 atomic split。

所以：

```text
ATOMICITY_BLOCKERS_ACCEPTED = 13/13
```

暂时一个都不要解除。

------

# 二、问题 1：5 个 READY 的 conclusion envelope 不够原子

这不是来源证据错，而是 Stage2F readiness materialization 把已经拆开的对象，又在 `allowed_conclusion` 里悄悄合回去了。

### `S2E-B1-14`

正式 semantic binding 明明只覆盖：

```text
composite feed-type treatment -> TAN
```

而且既有 coverage audit 明确记录：

> B1-14 只覆盖 TAN，同一 working row 的 NO2-N relation 仍未被该对象覆盖。

但当前 readiness ledger 的 allowed conclusion 写成了：

```text
floating pellet组 TAN 和 nitrite
均低于 paste-feed组
```

这把 nitrite 偷带进来了。

论文确实同时报告 TAN 和 NO2-N 差异，但那不意味着 **这个 atomic object** 可以一次认领两个 outcome。

因此必须改成只保留：

```text
floating-pellet组 TAN
相对 paste-feed组较低
```

并明确：

```text
NO2-N = outside this claim candidate
```

------

### `S2E-B3-06A / S2E-B3-06B`

Stage2E 当初就是因为 `ONE_RELATION_ONE_CLAIM` 特意拆成：

```text
06A = ammonia removal
06B = nitrite removal
```

结果当前两个 readiness row 的 allowed conclusion 都重新写成：

```text
氨和亚硝酸盐去除率存在差异，FF2最高
```

等于拆完又粘回去。科研版回形针工程。

必须分别冻结：

```text
06A:
FF2 observed mean ammonia-removal rate最高；
未定位到该treatment comparison明确显著性检验。

06B:
FF2 observed mean nitrite-removal rate最高；
未定位到该treatment comparison明确显著性检验。
```

原论文确实报告 FF2 的 ammonia 和 nitrite removal mean 最高，但我们此前已经冻结为 descriptive comparison，而不是 inferential treatment effect。

------

### `S2E-B3-07A / S2E-B3-07B`

这两条也早已明确要求：

```text
latency
!=
feeding duration
!=
feed intake
```



但 readiness ledger 两条 allowed conclusion 都写成：

```text
浊度水平改变了
潜伏期和总摄食时间
```

有两个问题：

1. 两个 outcome 又被合并；
2. “改变”带有不必要的 causal 语气。

原研究其实是固定顺序 `0 → 15 → 38 FAU` 的连续阶段，体重/时间 cohort 和 shared RAS 都混杂，所以只能说 observed groups differed。

正确应分别冻结：

```text
07A:
在研究的连续浊度处理阶段中，
observed groups differed in feeding latency；
保留固定顺序、时间/体重和shared-RAS混杂。

07B:
在研究的连续浊度处理阶段中，
observed groups differed in total feeding time；
保留同样混杂。
```

不能写：

```text
turbidity causally changed...
```

------

## 因此这 5 条是什么性质？

不是重新变成学术 HOLD。

它们的底层证据和 atomic outcome 已经成立，问题是 **Stage2F audit artifact 的 candidate conclusion envelope 写宽了**。

所以我判：

```text
FALSE_STAGE2E_VERDICT = NO

FALSE_SOURCE_SUPPORT = NO

READINESS_ARTIFACT_NORMALIZATION_REQUIRED = YES
```

修正后，这5条仍可保持：

```text
READY_FOR_ADMISSION
```

不需要把 READY 从26先砍成21再演一遍数字恢复术。

------

# 三、问题 2：`S2E-B3-08` 我不接受继续 BLOCKED_VARIABLE_IDENTITY

这一条是本次唯一真正要求 GPT 学术复核的对象，我现在已经完成裁决。

Codex把它判成：

```text
S2E-B3-08 =
BLOCKED_VARIABLE_IDENTITY
```

原因是论文同时出现：

```text
NO2
vs
nitrate concentration
```

这个术语冲突确实存在。

Methods / dataset table 明确列的是：

```text
NH3-N
NO2
```

但 abstract 又说模型相关参数包括：

```text
pH and nitrate concentration
```



所以 Stage2E 当时保留 `TERMINOLOGY_CONFLICT` 是完全正确的。

问题在于：

**B3-08 的 formal candidate 根本不是“NO2 → mortality”或“nitrate → mortality”。**

它冻结的是：

```text
prediction / feature importance
!=
causal identification
```

也就是一个 `CONSTRAINT_ONLY` 边界。

这条边界并不需要我们替论文确定那个氮变量究竟该叫 NO2 还是 nitrate。

换句话说：

```text
nitrogen-variable terminology conflict
=
real
```

但它对于：

```text
feature importance does not establish causality
```

是**局部、非致命冲突**。

v2.1 本身也允许 bounded terminology conflict，只要不会改变目标 claim 的含义；真正 meaning-changing 的 unresolved conflict 才必须 block。

因此我的最终学术裁决是：

```text
S2E-B3-08:

Stage2E verdict =
VERIFIED   # unchanged

Stage2F readiness =
READY_FOR_ADMISSION

variable_identity_gate =
PASS_WITH_BOUNDED_CONFLICT

source_internal_consistency_status =
BOUNDED_TERMINOLOGY_CONFLICT_NON_FATAL_FOR_CONSTRAINT_ONLY
```

允许结论只写：

```text
该研究中的预测关联和feature importance
不能建立物理化学水质变量与死亡之间的直接因果识别。
```

禁止：

```text
NO2 causes mortality
nitrate causes mortality
specific nitrogen feature is causal
model feature importance supports intervention/control
```

论文的数据和模型性质本身也支持这个因果边界，而不是因果结论。

所以：

```text
GPT_ACADEMIC_REVIEW_S2E_B3_08 =
COMPLETED

FINAL =
READY_WITH_BOUNDED_TERMINOLOGY_CONFLICT
```

------

# 四、独立审查后的预期最终计数

当前 Codex 原始状态：

```text
READY = 26
ATOMICITY = 13
VARIABLE_IDENTITY = 1
```

经过我的审查：

- 5个 READY 只是需要 deterministic envelope narrowing，最终仍 READY；
- B3-08 从 variable blocker 改为 READY；
- 13 atomic blockers全部保持。

因此修正后正确预期应是：

```text
READY_FOR_ADMISSION = 27

BLOCKED_ATOMICITY = 13

BLOCKED_VARIABLE_IDENTITY = 0
BLOCKED_LOCATOR = 0
BLOCKED_SOURCE_IDENTITY = 0
BLOCKED_PROVENANCE = 0
BLOCKED_METHOD_BOUNDARY = 0

TOTAL = 40
```

Audit level 仍然：

```text
COMPLETED_WITH_BLOCKERS
```

因为还有13个合法 atomicity blockers。

------

# 五、dataset independence 没有发现新的阻断

Codex报告：

```text
40 object records

18 dataset-family candidates

38 object rows =
COUNT_AS_INDEPENDENT

2 =
UNRESOLVED_DO_NOT_COUNT

conservative resolved independent dataset families =
16
```

这里需要特别说明：

```text
38 COUNT_AS_INDEPENDENT object records
!=
38 independent experiments
```

Codex最终 summary 已经另外报告了 `16` 个保守解析的独立 dataset families，因此没有把 object count 直接冒充独立实验数。

两条高风险对象：

```text
S2E-B2-14
S2E-B3-08
```

都被保守置为：

```text
UNRESOLVED_DO_NOT_COUNT
```

这一点我接受。

即使 B3-08 改为 READY，它的 independence 状态仍然：

```text
UNRESOLVED_DO_NOT_COUNT
```

不变。

------

# 六、所以 Stage2F-B 现在不能直接关闭

正式 verdict：

```text
GPT_INDEPENDENT_STAGE2F_B_PRE_ADMISSION_AUDIT_REVIEW =
PASS_WITH_MANDATORY_BOUNDED_CORRECTION
```

不是：

```text
PASS
```

需要修改的对象只有：

```text
S2E-B1-14
S2E-B3-06A
S2E-B3-06B
S2E-B3-07A
S2E-B3-07B
S2E-B3-08
```

即 **6 个对象**。

其中：

```text
5 = conclusion-envelope normalization
1 = GPT adjudicated readiness correction
```

除此之外：

```text
13 atomicity blockers = ACCEPTED
34 other audit rows = no readiness change
18 source candidates = unchanged
80 locator candidates = source grounding retained
6 HOLD exclusion = unchanged
```

------

# 七、下一步应该做什么

现在不要处理13个 atomicity blocker。

先做一个非常窄的：

```text
STAGE2F_B_PRE_ADMISSION_AUDIT_BOUNDED_CORRECTION_ONLY
```

任务只允许：

1. 对5条 READY 做 atomic conclusion-envelope 收窄；

2. 把 B3-08 从 `BLOCKED_VARIABLE_IDENTITY` 改成上面冻结的 READY-with-bounded-conflict；

3. 重新计算：

   ```text
   27 READY
   13 BLOCKED_ATOMICITY
   0 other blockers
   ```

4. blocker register 从 14 行变成 13 行；

5. 更新 reverse map / summary；

6. 如果 candidate fingerprint 把 conclusion/boundary tokens 纳入 identity，就必须按冻结算法同步重算受影响的 claim/locator fingerprints，不能人工保留旧 hash；

7. **不得拆13个 atomic blockers**；

8. 不生成 formal IDs，不 admission。

修完以后我再做一次非常短的 Stage2F-B final reconciliation。通过后才正式：

```text
STAGE2F_B =
CLOSED

FINAL_READY =
27

FINAL_BLOCKED_ATOMICITY =
13
```

然后我们再讨论那13条是先 bounded atomic decomposition，还是先 admission 27条。

------

> **建议留档：这份已经是重要的 Stage2F-B 独立审查裁决。**
> 推荐保存为：
>
> ```text
> stage2f_gpt_independent_pre_admission_audit_review_v1.md
> ```
>
> 尤其要保存 **B3-08 从 blocker → READY-with-bounded-conflict 的裁决** 和那5条 conclusion-envelope 修正范围。否则下一轮又得从氮元素的身份危机开始考古。