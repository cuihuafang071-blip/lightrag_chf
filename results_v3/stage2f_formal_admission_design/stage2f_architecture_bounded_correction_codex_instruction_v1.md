你现在执行：

STAGE2F_ARCHITECTURE_BOUNDED_CORRECTION_ONLY

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

目标：
基于已完成GPT独立审查的Stage2F-A v1架构，仅修正5项跨文件契约问题，形成v2冻结候选。
不得执行pre-admission audit、不得给40个对象分配readiness、不得创建formal records/IDs。

【只读输入】

results_v3/stage2f_formal_admission_design/

1. stage2f_formal_evidence_admission_protocol_v1.md
2. stage2f_canonical_source_claim_evidence_schema_v1.md
3. stage2f_formal_identity_and_provenance_contract_v1.md
4. stage2f_pre_admission_readiness_audit_spec_v1.md

以及只读GPT审查文件：
stage2f_gpt_independent_architecture_review_v1.md
（若该文件位于其他目录，先定位；不得修改）

Stage2E权威状态保持：
46 verification objects
40 VERIFIED
6 HOLD
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO

==================================================
A. 仅允许修正以下5项
==================================================

1. inferential-status contract统一

统一为正交字段：

support_statement_type =
PRIMARY_RESULT / DESCRIPTIVE_ONLY /
MODEL_OR_PREDICTION / CONSTRAINT_ONLY / 其他已定义合法值

inferential_status =
TEST_LOCATED / NO_TEST_LOCATED / NOT_APPLICABLE

规则：
DESCRIPTIVE_ONLY
-> NO_TEST_LOCATED或NOT_APPLICABLE
-> inferential_null_claim_allowed=NO

INFERENTIAL_NULL
-> TEST_LOCATED
-> inferential_null_claim_allowed=YES

四份v2不得再把DESCRIPTIVE_ONLY同时定义为inferential_status枚举值。

2. canonical claim明确source-scoped

冻结：

CANONICAL_CLAIM_SCOPE =
SOURCE_SCOPED_ATOMIC_CLAIM

一个formal claim只能有一个primary canonical source。

multiple verification objects -> one claim candidate
仅允许：
same canonical source
+ same atomic factor/outcome
+ same polarity/statement type
+ compatible critical conditions/boundaries

不同论文即使语义相同也生成不同source-scoped claims。

可设计未来claim_family/relation_family用于跨来源聚类，
但本阶段不得创建该层实体或ID。

3. object blocker与global audit failure分离，并冻结transaction粒度

对象级正常结果：
READY_FOR_ADMISSION
或具体 BLOCKED_*

单个对象BLOCKED不得使40-object audit自动FAILED_CLOSED。

未来audit-level状态至少：
COMPLETED
COMPLETED_WITH_BLOCKERS
FAILED_CLOSED

FAILED_CLOSED仅用于全局结构失真，例如：
46/40/6不一致、对象缺失/重复、HOLD进入population、
输入hash/version变化、provenance丢失、意外formal ID创建等。

同时冻结：

ADMISSION_TRANSACTION_UNIT =
ONE_SOURCE_SCOPED_ATOMIC_CLAIM_CANDIDATE
+ SOURCE_UPSERT_OR_REUSE
+ REQUIRED_EVIDENCE_SUPPORT_RECORDS
+ CONTRIBUTING_VERIFICATION_PROVENANCE

一个claim transaction失败只回滚该transaction，
不得要求40个对象全部成功后才能admit。

4. source-ID identity basis稳定

首次future source materialization时记录并冻结：
source_identity_basis =
DOI
或
BIBLIOGRAPHIC_FINGERPRINT

若首次以bibliographic fingerprint建identity，
后来发现与该source一致的DOI：
-> DOI作为verified alias/metadata补充
-> source_id保持不变

只有发现identity-bearing冲突并经过授权纠正时，
才允许replacement/supersedes，不得因元数据更完整自动换ID。

5. historical verbatim与PDF source text彻底拆分

统一采用：

historical_final_text_status =
RECOVERED / NOT_RECOVERED

source_evidence_text_status =
DIRECTLY_LOCATED / NOT_LOCATED / NOT_APPLICABLE

当前SEMANTICALLY_RECOVERED_ONLY对象不得因未来PDF locator存在，
被改写为historical verbatim recovered。

==================================================
B. 建议增强：dataset independence
==================================================

加入：

independence_count_eligibility =
COUNT_AS_INDEPENDENT
DO_NOT_COUNT_AS_INDEPENDENT
UNRESOLVED_DO_NOT_COUNT

dataset family unresolved可不必自动阻断claim admission，
但不得在独立证据统计中乐观计数。

==================================================
C. 跨文件一致性检查
==================================================

必须检查4份v2对以下概念定义完全一致：

VERIFIED != READY_FOR_ADMISSION != ADMITTED
HOLD = HOLD_EXCLUDED

source-scoped claim
ONE_RELATION_ONE_CLAIM

support_statement_type
inferential_status
inferential_null_claim_allowed

object BLOCKED vs audit FAILED_CLOSED

admission transaction unit

source_identity_basis stability

historical_final_text_status
source_evidence_text_status

USER_DIRECT / USER_DIRECT_PRIOR_FROZEN /
GPT_DELEGATED_BY_USER

SEMANTICALLY_RECOVERED_ONLY

dataset_family / independence counting

==================================================
D. 输出
==================================================

不得覆盖v1。

创建：

1. stage2f_formal_evidence_admission_protocol_v2.md
2. stage2f_canonical_source_claim_evidence_schema_v2.md
3. stage2f_formal_identity_and_provenance_contract_v2.md
4. stage2f_pre_admission_readiness_audit_spec_v2.md
5. stage2f_architecture_v2_cross_document_consistency_matrix.md

仍放：
results_v3/stage2f_formal_admission_design/

==================================================
E. 严格禁止
==================================================

NO修改v1
NO读取PDF做新学术判断
NO 40-object readiness audit
NO READY/BLOCKED对象级实际赋值
NO formal source_id/claim_id/evidence_record_id
NO admission
NO修改46-object ledger
NO KB/path
NO模型/API/LightRAG/实验

==================================================
F. FAIL-CLOSED
==================================================

若5项无法在4份文档中一致表达，
或修正引入新的跨文件冲突：

ARCHITECTURE_V2_STATUS = FAILED_CLOSED

不得进入audit。

==================================================
G. 成功停止点
==================================================

成功时仅允许：

ARCHITECTURE_V2_STATUS =
CORRECTED_PENDING_GPT_INDEPENDENT_REVIEW

PRE_ADMISSION_AUDIT_PERFORMED = NO
OBJECT_READINESS_STATUSES_ASSIGNED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_V2_REVIEW_ONLY

创建5个文件并完成静态cross-document检查后立即停止。

最终仅汇报：

V2_FILES_CREATED =
MANDATORY_CORRECTIONS_APPLIED =
CROSS_DOCUMENT_CONSISTENCY_CHECK =
FILES_MODIFIED =
PRE_ADMISSION_AUDIT_PERFORMED =
OBJECT_READINESS_STATUSES_ASSIGNED =
FORMAL_IDS_ASSIGNED =
FORMAL_ADMISSION_PERFORMED =
ARCHITECTURE_V2_STATUS =
NEXT_READINESS =