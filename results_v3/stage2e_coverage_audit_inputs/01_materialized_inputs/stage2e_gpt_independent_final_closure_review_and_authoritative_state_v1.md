我已经对这次 **6 个最终产物做了独立复核**，包括 46-object ledger、87-row final coverage、旧45对象逐单元格对比、reverse map、type summary 和剩余48条结构分类。

结论这次可以正式落下来了：

```text
GPT_INDEPENDENT_STAGE2E_FINAL_CLOSURE_REVIEW =
PASS

STAGE2E =
CLOSED_FOR_CURRENT_RESEARCH_SCOPE
```

## 1. 最终账本全部对得上

我独立复算：

```text
STAGE2E_TOTAL_OBJECTS = 46
UNIQUE_OBJECT_IDS = 46

VERIFIED = 40
HOLD = 6
NARROWING_REQUIRED = 0
REJECTED = 0
```

来源构成也正确：

```text
Batch1 = 19
Batch2 = 14
Batch3 = 12
Batch4-F1 = 1
----------------
TOTAL = 46
```

判定权限没有被篡改：

```text
USER_DIRECT_PRIOR_FROZEN = 33
USER_DIRECT = 4
GPT_DELEGATED_BY_USER = 9
```

其中9个 GPT delegated 正好是 Batch3 后8个对象 + B4-F1 1个。

------

## 2. 旧45个对象确认完全没被改

我直接比较了：

```text
stage2e_verification_objects_final_45_post_batch3_v1.tsv
vs
stage2e_verification_objects_final_46_post_b4_f1_v1.tsv
```

前45行全部28个共同字段：

```text
CHANGED_CELLS = 0
```

所以：

```text
OLD_45_OBJECTS_CHANGED = 0
```

是真的，不是 Codex 自己给自己发奖状。

------

## 3. B4-F1 落盘正确

新增对象：

```text
S2E-B4-F1-01
→ SRCREC-027
→ VERIFIED
```

保留了我们冻结的全部关键边界：

```text
F4_DIRECT_QUANTITATIVE_INTAKE = YES

causal_isolation = NO

treatment_order =
SEQUENTIAL_0_15_38_FAU

treatment_order_confounded = YES
time_cohort_confounded = YES
body_size_confounded = YES
shared_RAS_loop = YES

management_threshold_allowed = NO

source_internal_consistency_flag =
EFFECT_SIZE_PERCENTAGE_WORDING_CONFLICT
```

也就是说，正式保留的是：

> 连续不同浊度处理期之间存在直接定量摄食量差异。

而不是：

> 浊度独立导致摄食量增加。

这一点通过。

------

# 4. 87-row coverage 最终复算通过

独立统计结果：

```text
FINAL_COVERED = 39
FINAL_PARTIALLY_COVERED = 6
FINAL_NOT_COVERED = 42
FINAL_UNCERTAIN = 0

TOTAL = 87
```

mapping：

```text
ONE_TO_ONE = 37
ONE_OBJECT_TO_MULTI_ROW = 5
MULTI_OBJECT_TO_ONE_ROW = 3
MANY_TO_MANY = 0
UNMAPPED = 42

TOTAL = 87
```

而且与上一版 coverage ledger 比较：

```text
CHANGED_ROWS = 1
```

唯一变化就是：

```text
SRCREC-027

NOT_COVERED
→
COVERED
```

没有任何其他 working row 被悄悄修改。

Codex报告对此的描述与实际文件一致。

------

# 5. 46-object reverse map 也通过

确认：

```text
REVERSE_MAP_ROWS = 46
UNIQUE_OBJECT_IDS = 46
```

所有指向 working rows 的引用都有效，没有不存在的 `SRCREC`。

仍有3个历史 reverse-map-only 对象：

```text
HOLD-H1
HOLD-H2
S2E-B2-10
```

这和之前冻结状态一致。

其中 `S2E-B2-10` 仍然是那个：

```text
VERIFIED auxiliary alpha-diversity object
outside reconstructed 87-row baseline
```

它没有消失，也没有被强行造出“第88行”。

正确。

------

# 6. 我重点重新检查了剩余48条

现在剩余：

```text
6 PARTIALLY_COVERED
+
42 NOT_COVERED
=
48
```

Codex分类为：

```text
STRUCTURALLY_NECESSARY = 0

USEFUL_BUT_REDUNDANT = 24

LOW_PRIORITY_SUPPLEMENT = 7

DEFER_METHOD_MODEL = 7

ADJACENT_OR_OUT_OF_SCOPE = 10
```

我核对了48个 ID：

```text
48 classified rows
=
48 actual residual rows

missing = 0
extra = 0
duplicates = 0
```

而且这一次我特别重新检查了可能再次翻车的类别。

### 剩下的 direct feeding evidence

例如：

```text
SRCREC-005
ammonia → direct quantitative Artemia intake
```

虽然也是 `F4_DIRECT_QUANTITATIVE_INTAKE`，但 SHRIMP 方向已经有 Zhang 等直接 intake evidence，同时 B4-F1 已经补齐 RAS 方向直接 intake，所以它不再构成新的结构缺失。

### 剩余 feeding-click evidence

```text
SRCREC-003
SRCREC-033
SRCREC-036
SRCREC-038
```

属于已经有代表性 click / surrogate / intake-correlation boundary 后的补充关系，不需要为了“每种水质变量都核一次click”继续扩批。

### 剩余 biofilter/component

```text
SRCREC-071
SRCREC-072
SRCREC-081
SRCREC-083
```

当前已经有：

```text
ammonia removal
nitrite removal
temperature-component TAN response
hydraulic-loading TAN response
```

结构已经覆盖。

### 剩余 model/prediction

7条仍未完全覆盖，但我们已经建立：

```text
prediction / feature importance
!=
causal identification
```

这些更适合以后 methods/model 层，而不是继续 Stage2E evidence verification。

所以这一次：

```text
STRUCTURALLY_NECESSARY_GAPS = 0
```

我接受。

------

# 7. 因此 Batch5 不应该存在

正式决定：

```text
BATCH5_RECOMMENDED = NO
BATCH5_AUTHORIZED = NO

SECOND_B4_OBJECT = NOT_REQUIRED
```

再继续抽 working rows 出来核，收益已经明显下降，只会把“代表性证据治理”做成“87条全部盖章”。那不是我们当前研究需要的。

------

# 8. Stage 2E 最终权威状态

从现在开始，项目状态建议正式冻结为：

```text
STAGE2E_STATUS =
CLOSED_FOR_CURRENT_RESEARCH_SCOPE

WORKING_CANDIDATE_RECORDS = 87

FINAL_VERIFICATION_OBJECTS = 46

VERIFIED = 40
HOLD = 6
NARROWING_REQUIRED = 0
REJECTED = 0

FINAL_COVERAGE:
COVERED = 39
PARTIALLY_COVERED = 6
NOT_COVERED = 42
UNCERTAIN = 0

STRUCTURALLY_NECESSARY_GAPS = 0

ADDITIONAL_VERIFICATION_BATCH_REQUIRED = NO
```

但是必须同时冻结另一半：

```text
FORMAL_VERIFIED_CLAIMS = 0

FORMAL_EVIDENCE_RECORDS_ADMITTED = 0

FORMAL_SOURCE_ID = NOT_ASSIGNED
FORMAL_CLAIM_ID = NOT_ASSIGNED

FORMAL_ADMISSION =
NOT_STARTED / NOT_AUTHORIZED
```

所以：

> **Stage2E完成的是“证据候选核验与结构充分性收口”，不是正式知识库准入完成。**

这一区别之后绝对不能丢。

------

# 9. 六个最终文件 SHA-256

我独立计算如下：

```text
stage2e_final_microbatch_b4_f1_verification_object_v1.tsv
591dc250dd803aff4a9edbc1b5dd6b053c101838d669883439c3fe948d489f2a

stage2e_verification_objects_final_46_post_b4_f1_v1.tsv
65483a4c92eb8d068d28eea3d574d94942afbe5d4c2c2de346286a4e21b342e3

stage2e_working_candidate_coverage_ledger_final_v1.tsv
a9f2f465d7d46b61e1858e38f7c35033497586d65cfb41eedf18f7ea7b7e450e

stage2e_verification_object_reverse_map_final_v1.tsv
039ab68fcee8b4ce7dd0620e36cf032421ccd98ed2fc0bdb9a987dbf1c827ca5

stage2e_candidate_type_coverage_summary_final_v1.tsv
4a645394c23d4b6351ce989c4a9a70116ad132099ecde4f1a9a8d80ded920e22

stage2e_final_microbatch_materialization_and_stage2e_closure_reconciliation_v1.md
5735e52c052e344c5b8e88fdb973486c48efd4b71a8c1a626265e0813eb3488a
```

这些可以作为当前 Stage2E closure artifact 的完整性基线。

------

# 10. 现在项目应该往哪里走

**不能直接跳模型选择 D。**

因为 Stage C 的真正研究数据还没有完成正式化：

```text
40 VERIFIED verification objects
↓
还不是
formal evidence records
↓
也还没有
正式 source_id / claim_id
↓
更没有
publication-grade KB/path layer
```

因此 Stage2E之后，正确的下一块工作应该是：

```text
Stage2E CLOSED
↓
Formal evidence admission / canonical research-record layer
↓
formal source + claim identity
↓
正式知识模块 / KB-path materialization
↓
Stage C closure
↓
D 最终模型选择
```

但下一步具体应该怎样划 Stage、是否一次安全合并做 admission protocol + canonical schema design，**我们先讨论范围，不立即给 Codex 指令**。这是之前已经定下来的治理规则。

------

> **强烈建议留档：这一条是 Stage 2E 的最终独立 closure verdict。**
>
> 推荐保存为：
>
> ```text
> stage2e_gpt_independent_final_closure_review_and_authoritative_state_v1.md
> ```
>
> 这份比前面的中间 reconciliation 更重要，因为以后项目应以这里的：
>
> ```text
> Stage2E CLOSED
> 87 working
> 46 objects
> 40 VERIFIED
> 6 HOLD
> 39/6/42/0 coverage
> formal admission = 0
> ```
>
> 作为 Stage 2E 最终权威基线。