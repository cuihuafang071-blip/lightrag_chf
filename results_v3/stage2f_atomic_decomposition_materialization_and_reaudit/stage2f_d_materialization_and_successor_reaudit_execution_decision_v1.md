现在进入 **Stage2F-D 执行方式决策**。这一阶段会第一次真正执行原子化物化，但仍然**不做正式准入，也不进入实验**。之前只是画拆分方案，现在才准备按图施工，终于不是继续给 TSV 做心理辅导了。

# 一、下一阶段名称

```text
STAGE2F_D_AUTHORIZED_ATOMIC_DECOMPOSITION_MATERIALIZATION
_AND_SUCCESSOR_PRE_ADMISSION_REAUDIT_ONLY
```

当前权威依据是：

```text
Stage2F-C = CLOSED
13/13 parents = ALLOW_DECOMPOSITION
77 proposed atomic children
56 inferential-null children
8 source candidates involved
```

Stage2F-C v2 已明确：77条子候选对应8个数据集家族和8个独立性 cluster，不能按77份独立证据计算；Li 2019 继续为 `UNRESOLVED_DO_NOT_COUNT`。

------

# 二、为什么现在必须执行这一阶段

Stage2F-B 当前仍然是：

```text
27 READY_FOR_ADMISSION
13 BLOCKED_ATOMICITY
```

Stage2F-C 只是确认：

```text
这13个parent可以安全拆成77个children
```

但这77条现在仍然只是：

```text
PROPOSED_CHILD_CANDIDATES
```

还没有进入正式的 pre-admission candidate pool。

所以必须先完成：

```text
13 blocked parents
        ↓
77 authorized atomic children
        ↓
与原27个READY candidates合并
        ↓
形成104个active successor candidates
        ↓
重新进行pre-admission readiness audit
```

否则直接 formal admission，会把“评估方案”误当成“已物化数据”。

------

# 三、本阶段的准确目标

本阶段一次完成两个紧密关联的模块。

## 模块A：实际原子化物化

正式执行：

```text
13 blocked parent candidates
→ 77 pre-admission atomic child candidates
```

这里的“实际物化”是指：

- 创建新的 pre-admission candidate records；
- 建立稳定 candidate fingerprint；
- 建立 parent → child provenance；
- 将13个旧 parent 标记为被授权原子拆分所替代；
- 从 successor active pool 中排除13个旧 parent。

但仍然不生成：

```text
SRC-*
CLM-*
EVR-*
```

这些属于 formal admission，不是这一阶段。

## 模块B：successor pool readiness re-audit

形成：

```text
原27个 READY candidates
+
新77个 decomposed child candidates
=
104个 active successor candidates
```

然后按照冻结的 Stage2F v2.1 架构重新审计。

------

# 四、104条候选如何处理

## 1. 原27条 READY

不能随意重写。

应标记为：

```text
origin_type = CARRIED_FORWARD_READY
```

要求：

- 保留原 candidate fingerprint；
- 保留原 source、locator、support semantics 和边界；
- 只做哈希、schema、引用完整性和版本一致性复核；
- 没有输入漂移时继续 `READY_FOR_ADMISSION`。

如果发现源文件、locator 或字段发生真实漂移，必须阻断，不能因为以前 READY 就永远免检。连护照都有有效期，科研候选记录自然也不该获得终身豁免。

## 2. 新77条 children

应标记为：

```text
origin_type = AUTHORIZED_DECOMPOSED_CHILD
```

每条必须独立检查：

- one relation one claim；
- source-scoped；
- factor与outcome原子；
- polarity/result class；
- support_statement_type；
- inferential_status；
- NULL许可；
- result locator；
- method locator；
  -实验单位和因果边界；
- dataset family与independence cluster；
- allowed conclusion；
- forbidden extrapolation；
- parent-child provenance。

**不能因为 Stage2F-C 已批准拆分，就自动宣布77条全部 READY。**

Stage2F-C批准的是“可以成为候选”，不是“已经通过所有准入检查”。

------

# 五、13个旧parent怎么处理

不能删除，也不能修改 Stage2F-B v2 文件。

在新的 Stage2F-D successor package 中标记：

```text
parent_successor_status =
SUPERSEDED_BY_AUTHORIZED_ATOMIC_DECOMPOSITION
```

要求：

```text
13 parent records仍可追溯
13 parent records不进入active successor pool
每个parent至少对应一个child
77 children全部反向对应到13 parents
```

如果某个 child 在 re-audit 中被阻断：

- child 单独 `BLOCKED_*`；
- 不把旧 parent 恢复为 active；
- 不重新把多个 children 合并回 parent；
- 其余 sibling children 可以继续审计。

------

# 六、readiness结果允许是什么

每个 active successor candidate 只能得到：

```text
READY_FOR_ADMISSION
```

或者 Stage2F v2.1 审计规范中已经定义的具体：

```text
BLOCKED_*
```

不得创造含糊状态，例如：

```text
PROBABLY_READY
MOSTLY_READY
READY_BUT_CHECK_LATER
```

这种命名通常意味着没人愿意负责。

最终审计级状态只能是：

```text
COMPLETED
COMPLETED_WITH_BLOCKERS
FAILED_CLOSED
```

------

# 七、建议采用最大安全合并版

执行方式建议：

```text
MATERIALIZATION + FULL SUCCESSOR REAUDIT
IN_ONE_BOUNDED_TASK
```

也就是同一轮完成：

1. 13 parent supersession；
2. 77 child candidate物化；
3. 27原READY记录无语义漂移地继承；
4. 建立104条 successor ledger；
5. 建立104条 readiness ledger；
6. 建立locator和reverse mapping；
7. 生成blocker register；
8. 汇总最终 readiness。

这样比先物化、再单独开一轮审计更高效，同时阶段边界仍然清楚。

------

# 八、允许读取的材料

允许只读：

```text
results_v3/stage2f_formal_admission_design/
results_v3/stage2f_pre_admission_audit/
results_v3/stage2f_atomicity_decomposition_assessment/
results_v3/stage2f_file_governance/
source fulltexts/
```

重点权威输入：

- Stage2F v2.1 architecture；
- Stage2F-B v2 package；
- Stage2F-C assessment v2 package；
- Stage2F-C GPT final reconciliation；
- 8份本地全文和冻结 locator。

允许在必要时读取本地 PDF 的冻结页面，用于核对 locator 和语义继承。

禁止：

```text
NO web
NO新下载文献
NO OCR
NO新学术结论
NO扩展到未批准来源
```

------

# 九、建议输出8个文件

新建目录：

```text
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/
```

## 1. Parent supersession ledger

```text
stage2f_d_parent_supersession_ledger_v1.tsv
```

固定13行。

记录：

- parent candidate fingerprint；
  -原 blocker；
- successor status；
- child count；
- child fingerprints；
- authority；
- provenance。

## 2. Parent-child materialization map

```text
stage2f_d_parent_child_materialization_map_v1.tsv
```

固定77行，一行一个 child。

## 3. Successor candidate ledger

```text
stage2f_d_successor_pre_admission_candidate_ledger_v1.tsv
```

固定104行：

```text
27 carried-forward
77 decomposed children
```

## 4. Successor readiness ledger

```text
stage2f_d_successor_pre_admission_readiness_ledger_v1.tsv
```

固定104行。

## 5. Locator association map

```text
stage2f_d_successor_locator_association_map_v1.tsv
```

每个candidate至少：

```text
1 result locator
1 method/boundary locator
```

预期为208条 candidate-locator associations。唯一 locator 本身可以被多条 candidate 共享。

## 6. Reverse map

```text
stage2f_d_successor_reverse_map_v1.tsv
```

固定104行。

## 7. Blocker register

```text
stage2f_d_successor_pre_admission_blocker_register_v1.tsv
```

一行一个实际 blocker。若无 blocker，保留表头并允许0数据行。

## 8. Summary

```text
stage2f_d_materialization_and_successor_reaudit_summary_v1.md
```

------

# 十、预期固定结构与不固定结果

## 固定结构

```text
PARENTS_SUPERSEDED = 13
CHILDREN_MATERIALIZED = 77

CARRIED_FORWARD_CANDIDATES = 27
DECOMPOSED_CHILD_CANDIDATES = 77
ACTIVE_SUCCESSOR_CANDIDATES = 104

FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

## 不能提前固定

```text
READY_FOR_ADMISSION = ?
BLOCKED_* = ?
```

最佳情况可能是：

```text
104 READY
0 BLOCKED
```

但不能在审计前宣布。若发现真实 blocker，就记录 blocker，不得为了漂亮数字篡改边界。

------

# 十一、全局失败条件

出现以下任一情况，应：

```text
FAILED_CLOSED
```

包括：

- Stage2F-B或Stage2F-C权威输入哈希漂移；
- 13 parent或77 children集合不一致；
- 77 child fingerprint无法复算；
- parent-child provenance丢失；
- active successor pool不是104；
- 原27 READY出现未经授权的语义修改；
- child丢失dataset family或independence cluster；
- `UNRESOLVED_DO_NOT_COUNT`被擅自改为可计数；
- 创建正式ID；
- 意外进入formal admission或KB。

单个 candidate readiness 不通过，只是该 candidate 的局部 blocker，不构成全局失败。

------

# 十二、停止点

本阶段完成后必须立即停止：

```text
ACTUAL_ATOMIC_DECOMPOSITION = YES
SUCCESSOR_PRE_ADMISSION_REAUDIT = COMPLETED
FORMAL_ADMISSION = NO
KB_MATERIALIZATION = NO
EXPERIMENT = NO
```

成功停止状态：

```text
STAGE2F_D_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW
```

下一状态：

```text
READY_FOR_GPT_INDEPENDENT_STAGE2F_D
_MATERIALIZATION_AND_REAUDIT_REVIEW_ONLY
```

我下一步将检查：

- 13→77是否完全对应；
- 104 active successor records是否准确；
- 原27是否无语义漂移；
- readiness审计是否真实执行；
- NULL和独立性边界是否被保留；
- 是否有人趁“物化”之名偷偷开始formal admission。

------

## 建议留档

**文件名：**

```text
stage2f_d_materialization_and_successor_reaudit_execution_decision_v1.md
```

**文件夹：**

```text
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/
```

**完整路径：**

```text
/Users/cuihuafang/projects/LightRAG/results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/stage2f_d_materialization_and_successor_reaudit_execution_decision_v1.md
```

这份文件不要放进 `stage2f_file_governance`，它属于 Stage2F-D 主线任务。

确认上述范围后，回复：

```text
确认执行Stage2F-D
```