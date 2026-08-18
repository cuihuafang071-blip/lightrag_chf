继续，但现在**不该直接生成 Codex 指令**。Stage 2E 已经正式收口，下一步需要先把“正式证据准入层”设计清楚，否则很容易把 `VERIFIED verification object` 偷偷变成“正式知识库事实”。这种捷径通常只在项目返工时才显得很有创意。

当前权威状态是：

```text
STAGE2E =
CLOSED_FOR_CURRENT_RESEARCH_SCOPE

WORKING_CANDIDATE_RECORDS = 87

FINAL_VERIFICATION_OBJECTS = 46
VERIFIED = 40
HOLD = 6

FINAL_COVERAGE =
39 COVERED
6 PARTIALLY_COVERED
42 NOT_COVERED
0 UNCERTAIN

STRUCTURALLY_NECESSARY_GAPS = 0

FORMAL_VERIFIED_CLAIMS = 0
FORMAL_EVIDENCE_RECORDS_ADMITTED = 0
FORMAL_SOURCE_ID = NOT_ASSIGNED
FORMAL_CLAIM_ID = NOT_ASSIGNED
```

这与最终 Codex closure reconciliation 一致。

# 下一阶段建议

我建议把下一阶段定义为：

```text
STAGE2F_FORMAL_EVIDENCE_ADMISSION_ARCHITECTURE
_AND_CANONICAL_RECORD_SCHEMA_DESIGN_ONLY
```

注意是 **design only**。

现在还不真正把40个 VERIFIED 对象 admit 进去。

## 为什么必须先做这一层

Stage 2E 回答的是：

> 哪些候选证据经过了足够严格的核验，哪些应该 HOLD，以及我们的证据结构是否已经够用。

下一阶段要回答的则是：

> 一个已经 VERIFIED 的 verification object，到底满足什么条件后，才允许成为正式 `source / claim / evidence record`，并最终进入 publication-grade KB。

这两件事不是同一个动作。

例如当前46个对象里还有这些治理问题必须在 admission 前明确定义：

```text
USER_DIRECT
vs
GPT_DELEGATED_BY_USER

historical verbatim
vs
SEMANTICALLY_RECOVERED_ONLY

VERIFIED
vs
HOLD

ONE working row -> multiple atomic objects

multiple objects -> one working row

B2-10 verified auxiliary object
but outside reconstructed 87 baseline

shared dataset family risk

TERMINOLOGY_CONFLICT

DESCRIPTIVE_ONLY
vs
INFERENTIAL_NULL

composite treatment
vs
single-factor causal claim
```

不先定协议，后面 ID 一发、KB 一建，再想纠正就会体验学术版数据库迁移。

# 我建议采用“最大安全合并版”

这一阶段可以一次设计完整，但**不执行正式 admission**。

建议本阶段一次完成以下 6 件事：

1. **Formal admission gate**

   明确定义什么对象允许进入正式层，例如：

   ```text
   VERIFIED
   + source identifiable
   + atomic relation
   + exact evidence locator available
   + polarity/statement type explicit
   + methodological boundary explicit
   + provenance explicit
   + variable identity sufficiently resolved
   + forbidden extrapolation explicit
   ```

   HOLD 必须默认：

   ```text
   NOT_ADMISSIBLE
   ```

   除非以后重新裁决。

2. **Canonical Source Record schema**

   设计正式来源层，例如：

   ```text
   source_id
   title
   authors
   year
   journal
   DOI
   species
   system
   source_role
   fulltext_status
   source_provenance
   dataset_family_id
   shared_dataset_risk
   source_internal_consistency_flag
   ```

   一个论文只应有一个 canonical source identity。

3. **Canonical Claim Record schema**

   正式 claim 必须继续遵守：

   ```text
   ONE_RELATION_ONE_CLAIM
   ```

   并至少包含：

   ```text
   claim_id
   source_id
   factor
   outcome
   direction/polarity
   conditions
   species
   culture system
   duration
   experimental unit
   causal isolation
   evidence directness
   allowed conclusion
   forbidden extrapolation
   ```

4. **Evidence Support Record schema**

   把“论文是什么”和“claim是什么”之外，再单独保存证据定位：

   ```text
   evidence_record_id
   claim_id
   source_id
   PDF locator
   table/figure/section
   result summary
   support type
   inferential/descriptive
   statistical support
   provenance
   reviewer/adjudication authority
   ```

   这样以后 LightRAG 检索时不会把“来源”和“claim”揉成一个神秘 JSON 块。

5. **Admission state machine**

   我建议至少设计：

   ```text
   PRE_ADMISSION
   READY_FOR_ADMISSION
   BLOCKED_LOCATOR
   BLOCKED_SOURCE_IDENTITY
   BLOCKED_VARIABLE_IDENTITY
   BLOCKED_PROVENANCE
   HOLD_EXCLUDED
   ADMITTED
   ```

   这一步尤其重要，因为 **VERIFIED ≠ ADMITTED**。

6. **46-object → formal layer mapping contract**

   明确以后怎样处理：

   ```text
   S2E-B3-06A / 06B
   一个working row拆两个claim
   
   S2E-B3-07A / 07B
   一个working row拆两个claim
   
   B2-10
   不在87 reconstructed baseline
   但仍是verified auxiliary object
   
   HOLD-H1 / HOLD-H2
   有verification object
   但不得生成正式claim
   ```

# 本阶段允许和禁止什么

允许：

```text
读取现有87-row baseline
读取46-object final ledger
读取final coverage/reverse map
读取Stage2E closure材料

设计schema
设计ID规则
设计admission gates
设计status state machine
设计provenance contract
设计mapping contract
```

禁止：

```text
NO真正分配source_id
NO真正分配claim_id
NO真正创建formal evidence records
NO把40 VERIFIED批量admit
NO修改46-object ledger
NO重新判论文
NO新增文献
NO KB construction
NO path construction
NO模型选择
NO LightRAG/API/实验
```

# 一个关键原则：不能默认“40 VERIFIED = 40 formal claims”

正式设计时必须允许：

```text
one verification object
→ one formal claim

one working row
→ multiple formal claims

verified auxiliary object
→ formal claim candidate

VERIFIED object
→ blocked before admission
```

比如一个对象虽然 `VERIFIED`，如果缺精确 locator 或 provenance 不足，正式状态应该是：

```text
VERIFIED_BUT_NOT_ADMISSION_READY
```

而不是为了让数字好看直接塞进知识库。

# 本阶段建议产物

我建议最终只产生 4 个设计文件：

```text
1.
stage2f_formal_evidence_admission_protocol_v1.md

2.
stage2f_canonical_source_claim_evidence_schema_v1.md

3.
stage2f_formal_identity_and_provenance_contract_v1.md

4.
stage2f_pre_admission_readiness_audit_spec_v1.md
```

第四个只是定义**下一轮如何审46个对象**，不是现在就执行 admission。

# 完成本阶段后的停止点

如果设计通过：

```text
STAGE2F_ADMISSION_ARCHITECTURE =
DESIGNED_AND_FROZEN
```

下一阶段才是：

```text
STAGE2F_PRE_ADMISSION_READINESS_AUDIT
```

那时才逐个检查40 VERIFIED对象：

```text
READY_FOR_ADMISSION
or
BLOCKED_*
```

再之后才是真正：

```text
FORMAL_ADMISSION_EXECUTION
```

这样路线就是：

```text
Stage2E evidence verification
✅ CLOSED

↓
Stage2F-A admission architecture/schema design
← 下一步

↓
Stage2F-B pre-admission readiness audit

↓
Stage2F-C bounded formal admission

↓
canonical KB/path materialization

↓
Stage C closure

↓
D final model selection
```

这个顺序比较稳，也避免我们刚把 Stage2E 治理得干干净净，下一步就一脚把所有语义边界踢进一个 TSV 里。

## 当前建议冻结

```text
NEXT_STAGE =
STAGE2F_FORMAL_EVIDENCE_ADMISSION_ARCHITECTURE_AND_CANONICAL_RECORD_SCHEMA_DESIGN_ONLY

TASK_NECESSITY =
REQUIRED

MERGE_LEVEL =
MAXIMUM_SAFE_COMBINED_DESIGN_ONLY

FORMAL_ADMISSION =
NOT_AUTHORIZED

EXPECTED_OUTPUTS =
4 DESIGN ARTIFACTS

STOP_POINT =
READY_FOR_GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_REVIEW_ONLY
```

如果你认可这个范围，下一步我再给你**正式 Codex 指令**，不会让 Codex提前执行 admission。

> **建议留档：**这一条已经定义了 Stage 2E 关闭后新的正式主线和 Stage 2F 分层，建议保存为
> `stage2f_formal_admission_architecture_stage_decision_v1.md`。