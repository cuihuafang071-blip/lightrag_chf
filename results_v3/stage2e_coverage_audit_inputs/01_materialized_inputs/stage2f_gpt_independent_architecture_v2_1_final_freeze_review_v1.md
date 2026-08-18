我已经对 5 个 v2.1 文件做了最终冻结审查，并额外做了程序化检查，包括：

- 四份规范的 `Common normative contract` 是否逐字一致；
- `INFERENTIAL_NULL` / `MODEL_OR_PREDICTION` 的组合约束；
- source-scoped claim、transaction、provenance 是否被意外改动；
- 是否出现实际 `SRC-/CLM-/EVR-` 正式 ID；
- 5 个文件 SHA-256。

这次可以正式通过。

```text
GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_V2_1_FINAL_FREEZE_REVIEW =
PASS

STAGE2F_ADMISSION_ARCHITECTURE =
FROZEN

PRE_ADMISSION_AUDIT_READY =
YES
```

## 一、最后一个 support-semantics 漏洞已经封死

四份 v2.1 规范现在共同冻结：

```text
INFERENTIAL_NULL
-> support_statement_type = PRIMARY_RESULT
-> inferential_status = TEST_LOCATED
-> inferential_null_claim_allowed = YES

MODEL_OR_PREDICTION
-> inferential_null_claim_allowed = NO
```

而且明确禁止：

```text
MODEL_OR_PREDICTION
+
INFERENTIAL_NULL semantics
```

如果同一来源另外真的支持一个 inferential NULL，则未来必须产生**另一条独立 source-scoped atomic claim candidate**，不能把 NULL 挂在 prediction claim 上。

这正是上一轮唯一剩余的问题，现在已经解决。

------

## 二、四份 normative contract 确实逐字一致

我不是只看 consistency matrix 的 `PASS`。

我直接抽取了四份文件里的 common normative contract，四块文本的 SHA-256 **完全相同**：

```text
98fca37b37bf6be9eaf546184a55e4c01081b13f3b9841f779a539c1a84e7084
```

因此以下核心合同现在真正统一：

```text
VERIFIED != READY_FOR_ADMISSION != ADMITTED

HOLD = HOLD_EXCLUDED

ONE_RELATION_ONE_CLAIM = REQUIRED

CANONICAL_CLAIM_SCOPE =
SOURCE_SCOPED_ATOMIC_CLAIM

OBJECT_RESULT =
READY_FOR_ADMISSION | specific BLOCKED_*

AUDIT_LEVEL_STATUS =
COMPLETED
COMPLETED_WITH_BLOCKERS
FAILED_CLOSED
```

------

## 三、source / claim / evidence 三层架构冻结通过

正式层仍然保持：

```text
canonical_source_record
        1
        ↓
        N
canonical_claim_record
        1
        ↓
        N
evidence_support_record
```

而且 claim 明确是：

```text
SOURCE_SCOPED_ATOMIC_CLAIM
```

所以两个不同论文即使都得到：

```text
ammonia → feeding response
```

也不能压成同一个 formal claim。

跨来源聚类如果以后需要，只能另外设计 `claim_family / relation_family`，不能污染正式 evidence claim 层。

这一点非常重要，因为它保证以后统计“来源数”和“claim数”不会开始互相冒充。

------

# 四、pre-admission audit 状态机已经可执行

现在单个对象缺东西时：

```text
BLOCKED_LOCATOR
BLOCKED_SOURCE_IDENTITY
BLOCKED_VARIABLE_IDENTITY
BLOCKED_PROVENANCE
BLOCKED_ATOMICITY
BLOCKED_METHOD_BOUNDARY
```

都是**正常 audit 结果**。

例如未来如果：

```text
READY = 34
BLOCKED_LOCATOR = 4
BLOCKED_VARIABLE_IDENTITY = 2
```

那么：

```text
AUDIT_LEVEL_STATUS =
COMPLETED_WITH_BLOCKERS
```

而不是：

```text
FAILED_CLOSED
```

`FAILED_CLOSED` 现在只保留给真正的全局完整性事故，例如：

- 46/40/6 对不上；
- object 缺失或重复；
- HOLD 混进40 VERIFIED；
- frozen input hash 漂移；
- schema版本不匹配；
- provenance系统性丢失；
- 意外创建正式 ID / record / admission。

这个设计现在是合理的。

------

# 五、transaction 粒度也冻结通过

未来 admission 不会是：

```text
40条必须一起成功
```

而是：

```text
ONE SOURCE-SCOPED ATOMIC CLAIM CANDIDATE
+
SOURCE UPSERT / REUSE
+
REQUIRED EVIDENCE SUPPORT RECORDS
+
CONTRIBUTING VERIFICATION PROVENANCE
```

所以一条失败：

```text
rollback that claim transaction
```

不拖着另外39条陪葬。

------

# 六、历史文本与PDF证据文本已经真正分开

现在：

```text
historical_final_text_status
=
RECOVERED / NOT_RECOVERED
```

和：

```text
source_evidence_text_status
=
DIRECTLY_LOCATED / NOT_LOCATED / NOT_APPLICABLE
```

是完全独立的。

因此未来很正常地可以出现：

```text
semantic_recovery_status =
SEMANTICALLY_RECOVERED_ONLY

historical_final_text_status =
NOT_RECOVERED

source_evidence_text_status =
DIRECTLY_LOCATED
```

这恰恰符合当前 Stage2E 数据的真实情况。

以后即使重新从PDF准确定位了原文，也不能倒过来说：

> “我们恢复了当时聊天里的历史最终文本。”

终于把“历史文字”和“来源原文”这两个很容易被人类文件系统混成一锅的概念拆开了。

------

# 七、source identity 稳定性通过

现在 source identity 第一次正式 materialize 时会冻结：

```text
source_identity_basis =
DOI
或
BIBLIOGRAPHIC_FINGERPRINT
```

如果最初没有 DOI，后来找到了匹配 DOI：

```text
DOI -> VERIFIED_ALIAS
source_id -> unchanged
identity basis -> unchanged
```

只有真正发生 identity-bearing conflict，才进入授权 correction / supersedes。

这避免以后因为补了几个元数据字段，一篇论文突然换身份证。

------

# 八、dataset independence 规则也可以冻结

现在已经明确：

```text
COUNT_AS_INDEPENDENT
DO_NOT_COUNT_AS_INDEPENDENT
UNRESOLVED_DO_NOT_COUNT
```

所以：

```text
dataset family unresolved
```

不一定阻断 claim admission，但绝对不能乐观地算成一个新的独立实验。

这对 Lopes / Costa 这种潜在共享数据尤其重要。

------

# 九、没有偷偷执行 audit 或 admission

我扫描了全部5个 v2.1 文件。

没有发现任何实例化的：

```text
SRC-...
CLM-...
EVR-...
```

所以当前仍然真实保持：

```text
PRE_ADMISSION_AUDIT_PERFORMED = NO

OBJECT_READINESS_STATUSES_ASSIGNED = 0

CANONICAL_SOURCE_RECORDS_CREATED = 0
CANONICAL_CLAIM_RECORDS_CREATED = 0
EVIDENCE_SUPPORT_RECORDS_CREATED = 0

FORMAL_IDS_ASSIGNED = NO

FORMAL_ADMISSION_PERFORMED = NO
```

这与 consistency matrix 和 audit spec 声明一致。

------

# 十、唯一看到的非阻断性小问题

部分 v2.1 正文中还残留类似：

```text
v2 defines no such entity
```

这种版本文字。

严格说现在文档已经叫 v2.1，更整齐的写法应该是：

```text
v2.1 defines no such entity
```

但这只是**编辑性版本标签**，不会影响 schema、状态机、validator 或未来数据结果。

因此：

```text
EDITORIAL_CORRECTION_REQUIRED = NO
ARCHITECTURE_BLOCKING = NO
```

没必要为了两个字符再制造 v2.1.1。版本号再这样繁殖下去，很快就会开始像路由器固件。

------

# 十一、Stage2F-A 可以正式关闭

最终权威状态建议冻结为：

```text
STAGE2F_A_FORMAL_ADMISSION_ARCHITECTURE =
CLOSED_AND_FROZEN

AUTHORITATIVE_ARCHITECTURE_VERSION =
v2.1

MANDATORY_V1_CORRECTIONS =
5 / 5 PASS

V2_1_SUPPORT_SEMANTICS_NORMALIZATION =
PASS

CROSS_DOCUMENT_CONSISTENCY =
PASS

ARCHITECTURE_BLOCKERS =
0
```

同时：

```text
FORMAL_ADMISSION =
NOT_STARTED

PRE_ADMISSION_AUDIT =
NOT_STARTED
```

------

## 十二、v2.1 文件完整性基线

我独立计算：

```text
stage2f_formal_evidence_admission_protocol_v2_1.md
754aa070554063389ae4425f88d4af1bc6aa5516f6bfa13d42888caa2c8342bc

stage2f_canonical_source_claim_evidence_schema_v2_1.md
0114d0798ce983a6671e09bb4a4c30db7e4ec3e66513b62d841ce32114ffd689

stage2f_formal_identity_and_provenance_contract_v2_1.md
6d4688f64a07f1175ba2c3e2a055a597a250df8749d90c2dfddda7e066a89374

stage2f_pre_admission_readiness_audit_spec_v2_1.md
e824ce58f00cf43a80863397098e5b12d358cb682007256c8fb66eb5ec7a150e

stage2f_architecture_v2_1_cross_document_consistency_matrix.md
34db41ae60784e67500be521cf89f08a6af693ecda72307556dd33aef205aefe
```

这些现在可以作为 Stage2F-A 正式冻结基线。

------

# 十三、下一阶段是什么

现在终于可以进入：

```text
STAGE2F_B_PRE_ADMISSION_READINESS_AUDIT
```

目标不是 admission，而是把当前：

```text
40 VERIFIED objects
```

逐个审成：

```text
READY_FOR_ADMISSION
或
具体 BLOCKED_*
```

### 我建议这一阶段采用一次“最大安全合并版”

不是再分 Batch 1/2/3。

原因是：

- 40对象已经全部冻结；
- audit schema已经冻结；
- 每条使用同一个 gate；
- object-level blocker不会导致全局失败；
- 这次是机械/证据定位审计，不是重新做学术 adjudication。

### 但 audit 会比前面的 Codex机械整理更严格

它需要检查每个对象的：

```text
source identity
atomicity
variable identity
support semantics
PDF/result locator
experimental unit
causal boundary
provenance
dataset family
internal consistency
conclusion envelope
```

最后生成40行 readiness ledger。

**仍然不允许创建正式 source_id / claim_id / evidence_record_id。**

------

## 当前新的唯一 readiness

```text
NEXT_STAGE =
STAGE2F_B_PRE_ADMISSION_READINESS_AUDIT

CURRENT_READINESS =
READY_FOR_STAGE2F_PRE_ADMISSION_READINESS_AUDIT_TASK_DESIGN_ONLY
```

按照我们既定治理规则，**现在先不直接给 Codex 指令**。

下一步先固定 Stage2F-B 的：

- 为什么必须做；
- 是否允许 Codex读取本地28篇PDF；
- source identity能否依赖DOI/元数据；
- locator要求精确到什么程度；
- 40条一次完成还是允许 object-level blocker；
- 输出表结构；
- fail-closed条件；
- 停止点。

确定这些后，再生成正式 Codex 指令。

> **建议留档：这份是 Stage2F-A 的最终冻结审查，必须保存。**
> 推荐文件名：
>
> ```
> stage2f_gpt_independent_architecture_v2_1_final_freeze_review_v1.md
> ```
>
> 后面真正跑40-object audit时，应以这份结论和5个v2.1文件作为唯一架构基线。