我已经对 5 个 v2 文件做了**独立交叉复核**，包括文本级一致性检查、关键枚举扫描和 SHA-256 复算。

结论是：

```text
GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_V2_REVIEW =
PASS_WITH_ONE_MANDATORY_SEMANTIC_CORRECTION
```

也就是说，**上一轮要求的5项修正全部真正完成了**，架构不用重做；但我发现还有 **1 个很窄、却最好在40-object audit之前消灭的 support-semantics 漏洞**。

## 一、上一轮5项强制修正确实全部通过

我确认四份规范中的 `Common normative contract` 是**逐字一致**的，而不是 Codex 在 consistency matrix 里自己写个 PASS 就算完事。

已经正确统一：

```text
VERIFIED != READY_FOR_ADMISSION != ADMITTED
HOLD = HOLD_EXCLUDED

ONE_RELATION_ONE_CLAIM = REQUIRED
CANONICAL_CLAIM_SCOPE = SOURCE_SCOPED_ATOMIC_CLAIM

inferential_status =
TEST_LOCATED
NO_TEST_LOCATED
NOT_APPLICABLE

OBJECT_RESULT =
READY_FOR_ADMISSION | BLOCKED_*

AUDIT_LEVEL_STATUS =
COMPLETED
COMPLETED_WITH_BLOCKERS
FAILED_CLOSED
```

cross-document matrix 对这些契约的描述与实际四份文件一致。

### 1. inferential-status 正交化：PASS

`DESCRIPTIVE_ONLY` 已不再被当作 `inferential_status`，而是只属于 `support_statement_type`。

### 2. source-scoped claim：PASS

现在明确冻结：

```text
CANONICAL_CLAIM_SCOPE =
SOURCE_SCOPED_ATOMIC_CLAIM
```

不同 publication 即使语义相似也不能合并成一个 formal claim。

### 3. object blocker 与 global fail-closed：PASS

现在：

```text
39 READY + 1 BLOCKED_LOCATOR
=
COMPLETED_WITH_BLOCKERS
```

而不是整个 audit 爆炸。只有 population/hash/schema/provenance 等全局完整性问题才允许 `FAILED_CLOSED`。

### 4. admission transaction 粒度：PASS

已经明确到：

```text
ONE_SOURCE_SCOPED_ATOMIC_CLAIM_CANDIDATE
+ source upsert/reuse
+ required evidence
+ provenance
```

一个 transaction 失败只回滚自己，不要求40个对象同生共死。

### 5. source identity 与两种 text-status：PASS

后来发现 DOI 不会让已有 source 自动“换身份证”；同时：

```text
historical_final_text_status
!=
source_evidence_text_status
```

已经彻底拆开。

------

# 二、唯一剩余问题：`MODEL_OR_PREDICTION` 与 inferential NULL 还有一个语义口子

Canonical schema 已经明确规定：

```text
INFERENTIAL_NULL
requires
support_statement_type = PRIMARY_RESULT
+
inferential_status = TEST_LOCATED
+
inferential_null_claim_allowed = YES
```

这个规则是正确的。

但 admission protocol 的 support-semantics 表里，对：

```text
MODEL_OR_PREDICTION
```

写的是：

```text
inferential_null_claim_allowed =
NO unless a separate inferential NULL claim is explicitly supported
```



问题就在这个 `unless`。

如果是**另一条 separate inferential NULL claim**，那就应该：

```text
创建另一条 source-scoped atomic claim

support_statement_type = PRIMARY_RESULT
polarity_or_result_class = INFERENTIAL_NULL
inferential_status = TEST_LOCATED
inferential_null_claim_allowed = YES
```

它不应该反过来让当前这个：

```text
MODEL_OR_PREDICTION
```

记录获得：

```text
inferential_null_claim_allowed = YES
```

否则后面机器 validator 有可能合法地产生这种荒谬组合：

```text
support_statement_type = MODEL_OR_PREDICTION
polarity = INFERENTIAL_NULL
inferential_null_claim_allowed = YES
```

而 canonical schema 明明又禁止它。

程序很擅长按照字面意思认真犯错，所以这里不能留“你应该懂我的意思”。

------

# 三、Pre-admission audit spec 也少了一条对应的硬校验

当前 audit spec 已经会拒绝：

```text
INFERENTIAL_NULL + no TEST_LOCATED
INFERENTIAL_NULL + null permission NO
DESCRIPTIVE_ONLY + TEST_LOCATED
```

但还没有明确拒绝：

```text
INFERENTIAL_NULL
+
support_statement_type != PRIMARY_RESULT
```



所以这是一个真实的跨文件 semantic validation gap，不只是措辞洁癖。

------

# 四、需要补的其实只有3行规则

不用 v3，不重写架构。

建议做一个：

```text
STAGE2F_ARCHITECTURE_V2_1_SUPPORT_SEMANTICS_NORMALIZATION_ONLY
```

只冻结：

```text
INFERENTIAL_NULL
-> support_statement_type = PRIMARY_RESULT

MODEL_OR_PREDICTION
-> inferential_null_claim_allowed = NO

If the same source separately supports an inferential NULL relation:
-> create a separate SOURCE_SCOPED_ATOMIC_CLAIM
-> PRIMARY_RESULT
-> TEST_LOCATED
-> inferential_null_claim_allowed = YES
```

并让 validator 增加：

```text
REJECT if:
polarity_or_result_class = INFERENTIAL_NULL
AND
support_statement_type != PRIMARY_RESULT
```

就够了。

------

# 五、需要改哪些文件

建议只生成修正版，不覆盖 v2：

```text
stage2f_formal_evidence_admission_protocol_v2_1.md

stage2f_canonical_source_claim_evidence_schema_v2_1.md

stage2f_formal_identity_and_provenance_contract_v2_1.md

stage2f_pre_admission_readiness_audit_spec_v2_1.md

stage2f_architecture_v2_1_cross_document_consistency_matrix.md
```

实际上 schema v2 本身已经是正确的，修改主要是为了让四份文件的 normative contract **显式完全相同**。

本轮禁止事项保持：

```text
NO 40-object audit
NO PDF核验
NO READY/BLOCKED实际赋值
NO formal IDs
NO admission
NO KB/path
NO模型/实验
```

这是最后一个架构级 normalization，不再开放其他设计范围。

------

# 六、因此目前还不能执行40-object audit

正式状态应更新为：

```text
STAGE2F_ARCHITECTURE_V2_CORE =
PASS

MANDATORY_V1_CORRECTIONS =
5_OF_5_PASS

NEW_ARCHITECTURE_DEFECTS =
0

REMAINING_CROSS_DOCUMENT_SEMANTIC_NORMALIZATION =
1

PRE_ADMISSION_AUDIT_READY =
NO

FORMAL_IDS_ASSIGNED =
NO

FORMAL_ADMISSION_PERFORMED =
NO
```

这里我区分了：

```text
architecture defect
vs
cross-document semantic normalization
```

因为这不是架构方向又错了，而是最后一个 validator 组合条件没封死。

修完以后，如果5份 v2.1 对账通过，我预计就可以正式：

```text
STAGE2F_ADMISSION_ARCHITECTURE =
FROZEN

NEXT =
40_OBJECT_PRE_ADMISSION_READINESS_AUDIT
```

不会再重新设计 source/claim/evidence 架构。

## 七、文件完整性基线

我独立计算的 SHA-256：

```text
stage2f_formal_evidence_admission_protocol_v2.md
4387bc36909168a68c2fea504d12946a7c12bd92159a0dd609f401a2fc1481ca

stage2f_canonical_source_claim_evidence_schema_v2.md
6c1317b8c4d687bc0465ed89774c43df78fd44a8574563629fb90809dc8581c9

stage2f_formal_identity_and_provenance_contract_v2.md
33e6414e092ffd799afa93a7bbf063f005e5f1cdbcf5166dcdab5e4e75e25550

stage2f_pre_admission_readiness_audit_spec_v2.md
5fb948cba59b6eb50e83cffda0947aa7becefd133179da07a0ec616650cb2107

stage2f_architecture_v2_cross_document_consistency_matrix.md
d3a819daa0964dab4af1cd43be5dd9bae19b4579062304c3aeb47d771d6e96b2
```

> **建议留档：这份审查要保存。** 推荐文件名：
>
> ```text
> stage2f_gpt_independent_architecture_v2_review_v1.md
> ```
>
> 它说明了 v2 的5项主要修正已经通过，以及为什么还不能直接启动40-object audit。

下一步只需要你确认这个 **v2→v2.1 单点 support-semantics normalization** 范围；确认后我再生成 Codex 正式修正指令。