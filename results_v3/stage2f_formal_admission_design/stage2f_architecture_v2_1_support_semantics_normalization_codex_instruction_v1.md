你现在执行：

STAGE2F_ARCHITECTURE_V2_1_SUPPORT_SEMANTICS_NORMALIZATION_ONLY

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

目标：
仅修正Stage2F v2架构中关于 INFERENTIAL_NULL 与
MODEL_OR_PREDICTION 的最后一个跨文件support-semantics契约漏洞。
不得重新设计架构，不得执行40-object audit。

【只读输入】

results_v3/stage2f_formal_admission_design/

stage2f_formal_evidence_admission_protocol_v2.md
stage2f_canonical_source_claim_evidence_schema_v2.md
stage2f_formal_identity_and_provenance_contract_v2.md
stage2f_pre_admission_readiness_audit_spec_v2.md
stage2f_architecture_v2_cross_document_consistency_matrix.md

以及GPT独立审查：
stage2f_gpt_independent_architecture_v2_review_v1.md
若存在于项目其他位置，可只读定位，不得修改。

==================================================
A. 唯一允许的语义修正
==================================================

四份v2.1规范必须显式统一：

1.
INFERENTIAL_NULL
-> support_statement_type = PRIMARY_RESULT
-> inferential_status = TEST_LOCATED
-> inferential_null_claim_allowed = YES

2.
MODEL_OR_PREDICTION
-> inferential_null_claim_allowed = NO

不得存在：
MODEL_OR_PREDICTION + INFERENTIAL_NULL + null_allowed=YES

3.
如果同一source另外直接支持一个inferential NULL关系：

必须创建“未来的、独立的”
SOURCE_SCOPED_ATOMIC_CLAIM candidate：

support_statement_type = PRIMARY_RESULT
polarity_or_result_class = INFERENTIAL_NULL
inferential_status = TEST_LOCATED
inferential_null_claim_allowed = YES

不得把NULL语义附着到MODEL_OR_PREDICTION claim。

注意：
本阶段只设计规则，不实际创建claim。

==================================================
B. Validator必须增加硬规则
==================================================

未来validator必须REJECT以下组合：

polarity_or_result_class = INFERENTIAL_NULL
AND
support_statement_type != PRIMARY_RESULT

同时继续REJECT：

INFERENTIAL_NULL + inferential_status != TEST_LOCATED

INFERENTIAL_NULL + inferential_null_claim_allowed != YES

DESCRIPTIVE_ONLY + TEST_LOCATED

DESCRIPTIVE_ONLY + inferential_null_claim_allowed = YES

MODEL_OR_PREDICTION + inferential_null_claim_allowed = YES

absence_of_test -> inferential NULL

==================================================
C. 不得改变的v2核心架构
==================================================

以下全部保持原样：

VERIFIED != READY_FOR_ADMISSION != ADMITTED
HOLD = HOLD_EXCLUDED

ONE_RELATION_ONE_CLAIM
SOURCE_SCOPED_ATOMIC_CLAIM

object BLOCKED != audit FAILED_CLOSED

AUDIT_LEVEL_STATUS =
COMPLETED / COMPLETED_WITH_BLOCKERS / FAILED_CLOSED

per-claim admission transaction

source_identity_basis stability

historical_final_text_status
!= source_evidence_text_status

USER_DIRECT
USER_DIRECT_PRIOR_FROZEN
GPT_DELEGATED_BY_USER

SEMANTICALLY_RECOVERED_ONLY protection

dataset-family / independence-count contract

==================================================
D. 输出
==================================================

不得覆盖v2。

创建：

1.
stage2f_formal_evidence_admission_protocol_v2_1.md

2.
stage2f_canonical_source_claim_evidence_schema_v2_1.md

3.
stage2f_formal_identity_and_provenance_contract_v2_1.md

4.
stage2f_pre_admission_readiness_audit_spec_v2_1.md

5.
stage2f_architecture_v2_1_cross_document_consistency_matrix.md

目录：
results_v3/stage2f_formal_admission_design/

==================================================
E. Cross-document检查
==================================================

必须程序/文本静态检查四份v2.1：

INFERENTIAL_NULL_RULE_IDENTICAL = YES

MODEL_OR_PREDICTION_NULL_PERMISSION =
NO in all documents

INVALID_COMBINATION_RULE_PRESENT =
YES in all relevant protocol/schema/audit validators

SOURCE_SCOPED_ATOMIC_CLAIM_UNCHANGED = YES
TRANSACTION_CONTRACT_UNCHANGED = YES
PROVENANCE_CONTRACT_UNCHANGED = YES

并确认：
除本次support-semantics normalization外，
不存在非必要的架构性改写。

==================================================
F. 严格禁止
==================================================

NO修改v2
NO 40-object audit
NO对象READY/BLOCKED实际赋值
NO读取PDF做新学术判断
NO formal source_id
NO claim_id
NO evidence_record_id
NO formal admission
NO canonical records materialization
NO修改46-object ledger
NO KB/path
NO模型/API/LightRAG/实验

==================================================
G. Fail-closed
==================================================

若四份v2.1不能形成完全一致的NULL语义契约，
或修正引入新的跨文件冲突：

V2_1_STATUS = FAILED_CLOSED
PRE_ADMISSION_AUDIT_READY = NO

==================================================
H. 成功停止点
==================================================

成功时：

SUPPORT_SEMANTICS_NORMALIZATION = PASS
V2_1_CROSS_DOCUMENT_CONSISTENCY = PASS

PRE_ADMISSION_AUDIT_PERFORMED = NO
OBJECT_READINESS_STATUSES_ASSIGNED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO

ARCHITECTURE_V2_1_STATUS =
NORMALIZED_PENDING_GPT_FINAL_FREEZE_REVIEW

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_V2_1_FINAL_FREEZE_REVIEW_ONLY

创建5个文件后立即停止。

最终仅汇报：

V2_1_FILES_CREATED =
SUPPORT_SEMANTICS_NORMALIZATION =
INFERENTIAL_NULL_RULE_IDENTICAL =
MODEL_OR_PREDICTION_NULL_PERMISSION =
INVALID_COMBINATION_RULE_PRESENT =
CROSS_DOCUMENT_CONSISTENCY =
FILES_MODIFIED =
PRE_ADMISSION_AUDIT_PERFORMED =
OBJECT_READINESS_STATUSES_ASSIGNED =
FORMAL_IDS_ASSIGNED =
FORMAL_ADMISSION_PERFORMED =
ARCHITECTURE_V2_1_STATUS =
NEXT_READINESS =