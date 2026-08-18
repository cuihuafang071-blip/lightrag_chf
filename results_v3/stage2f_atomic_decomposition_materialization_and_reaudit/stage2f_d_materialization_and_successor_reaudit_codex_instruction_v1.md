你现在执行：

STAGE2F_D_AUTHORIZED_ATOMIC_DECOMPOSITION_MATERIALIZATION_AND_SUCCESSOR_PRE_ADMISSION_REAUDIT_ONLY

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

OUTPUT_DIR:
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/

目标：
将Stage2F-C批准的77条proposed atomic children实际物化为pre-admission claim candidates，与原27条READY candidates合并形成104条active successor candidates，并按冻结Stage2F v2.1协议完成全量readiness re-audit。

本阶段不执行formal admission、正式ID、KB、模型或实验。

==================================================
1. 只读权威输入
==================================================

Stage2F-A：
results_v3/stage2f_formal_admission_design/
- stage2f_formal_evidence_admission_protocol_v2_1.md
- stage2f_canonical_source_claim_evidence_schema_v2_1.md
- stage2f_formal_identity_and_provenance_contract_v2_1.md
- stage2f_pre_admission_readiness_audit_spec_v2_1.md
- stage2f_architecture_v2_1_cross_document_consistency_matrix.md
- stage2f_gpt_independent_architecture_v2_1_final_freeze_review_v1.md

Stage2F-B：
results_v3/stage2f_pre_admission_audit/
- stage2f_pre_admission_readiness_ledger_v2.tsv
- stage2f_pre_admission_source_identity_candidates_v2.tsv
- stage2f_pre_admission_locator_candidates_v2.tsv
- stage2f_pre_admission_reverse_map_v2.tsv
- stage2f_pre_admission_blocker_register_v2.tsv
- stage2f_gpt_independent_pre_admission_audit_final_reconciliation_v1.md

Stage2F-C：
results_v3/stage2f_atomicity_decomposition_assessment/
- stage2f_atomicity_decomposition_assessment_ledger_v2.tsv
- stage2f_proposed_atomic_child_candidates_v2.tsv
- stage2f_parent_child_provenance_map_v2.tsv
- stage2f_atomicity_decomposition_blocker_register_v2.tsv
- stage2f_atomicity_decomposition_assessment_bounded_correction_summary_v1.md
- stage2f_gpt_independent_decomposition_assessment_final_reconciliation_v1.md

允许只读：
/Users/cuihuafang/projects/LightRAG/source fulltexts/

不得修改任何输入。

==================================================
2. 固定population
==================================================

Stage2F-B：
40 audited candidates
- 27 READY_FOR_ADMISSION
- 13 BLOCKED_ATOMICITY

Stage2F-C：
- 13 parents approved for decomposition
- 77 proposed children
- 56 INFERENTIAL_NULL
- 8 dataset families
- 8 independence clusters

必须形成：

27 CARRIED_FORWARD_READY
+
77 AUTHORIZED_DECOMPOSED_CHILD
=
104 ACTIVE_SUCCESSOR_CANDIDATES

==================================================
3. Parent supersession
==================================================

13个旧parent必须记录：

parent_successor_status =
SUPERSEDED_BY_AUTHORIZED_ATOMIC_DECOMPOSITION

要求：
- 不删除或修改Stage2F-B parent记录
- 不让parent继续进入active successor pool
- 每个parent至少映射1个child
- 77 children全部反向映射到13 parents
- sibling child被阻断时，不恢复旧parent

==================================================
4. 77条child物化
==================================================

每条child继承Stage2F-C v2冻结字段，包括：

parent_object_id
child_temp_id
source_candidate_fingerprint
working reference
factor
outcome
polarity/result class
support_statement_type
inferential_status
inferential_null_claim_allowed
result locator
method locator
experimental-unit structure
causal/confounding boundary
critical conditions
allowed conclusion
forbidden extrapolation
dataset_family_id
independence_cluster
independence_counting_unit
independence_count_eligibility

创建稳定pre-admission candidate fingerprint。
不得使用SRC-*、CLM-*、EVR-*。

必须保持：

77 child rows
56 INFERENTIAL_NULL
56 PRIMARY_RESULT
56 TEST_LOCATED
56 null permission YES

S2E-B2-14继续：
UNRESOLVED_DO_NOT_COUNT

CHILD_CLAIM_ROW_COUNT != INDEPENDENT_EVIDENCE_COUNT

==================================================
5. 原27条READY继承
==================================================

origin_type =
CARRIED_FORWARD_READY

必须：
- 保留原candidate fingerprint及语义
- 不重写factor/outcome/conclusion/boundary
- 核对source、locator、schema和provenance
- 无漂移时继续READY_FOR_ADMISSION
- 有真实漂移时使用具体BLOCKED_*状态

不得因“历史READY”跳过静态复核。

==================================================
6. 104条readiness re-audit
==================================================

按照Stage2F v2.1 audit spec逐条审计：

- source identity
- source-scoped atomicity
- one relation one claim
- variable identity
- polarity/result class
- support semantics
- inferential NULL legality
- result locator
- method/boundary locator
- experimental unit
- causal/confounding boundary
- dataset-family independence
- provenance completeness
- allowed/forbidden conclusion consistency

每条只能为：

READY_FOR_ADMISSION
或协议已有的具体BLOCKED_*状态

不得创造模糊状态。

==================================================
7. 输出
==================================================

仅创建：

1. stage2f_d_parent_supersession_ledger_v1.tsv
   exactly 13 rows

2. stage2f_d_parent_child_materialization_map_v1.tsv
   exactly 77 rows

3. stage2f_d_successor_pre_admission_candidate_ledger_v1.tsv
   exactly 104 rows

4. stage2f_d_successor_pre_admission_readiness_ledger_v1.tsv
   exactly 104 rows

5. stage2f_d_successor_locator_association_map_v1.tsv
   expected 208 candidate-locator associations
   每个candidate至少1 result +1 method/boundary locator

6. stage2f_d_successor_reverse_map_v1.tsv
   exactly 104 rows

7. stage2f_d_successor_pre_admission_blocker_register_v1.tsv
   one row per blocker；无blocker时保留表头

8. stage2f_d_materialization_and_successor_reaudit_summary_v1.md

==================================================
8. Fail-closed
==================================================

以下任一情况全局FAILED_CLOSED：

- 权威输入hash/version漂移
- 13 parents或77 children集合不一致
- child fingerprints无法复算
- parent-child provenance不完整
- active successor population !=104
- 原27条发生未经授权语义修改
- dataset family/cluster缺失
- B2-14被改为可计数
- 创建formal ID或执行admission
- 意外进入KB、模型或实验

单条candidate不通过仅记录局部BLOCKED_*，不构成全局失败。

==================================================
9. 严格禁止
==================================================

NO修改Stage2F-B/Stage2F-C输入
NO web/download/OCR
NO新来源或新学术裁决
NO formal SRC/CLM/EVR IDs
NO formal admission
NO KB/path
NO model/API/LightRAG/experiment
NO Git add/commit/reset/clean

==================================================
10. 停止点
==================================================

完成8个文件和一致性检查后立即停止。

固定结果：

PARENTS_SUPERSEDED = 13
CHILDREN_MATERIALIZED = 77
CARRIED_FORWARD_CANDIDATES = 27
ACTIVE_SUCCESSOR_CANDIDATES = 104
ACTUAL_ATOMIC_DECOMPOSITION = YES
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO

审计级状态只能为：
COMPLETED
COMPLETED_WITH_BLOCKERS
FAILED_CLOSED

成功停止：

STAGE2F_D_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_D_MATERIALIZATION_AND_REAUDIT_REVIEW_ONLY

最终仅汇报：

PARENTS_SUPERSEDED =
CHILDREN_MATERIALIZED =
CARRIED_FORWARD_CANDIDATES =
ACTIVE_SUCCESSOR_CANDIDATES =
READY_FOR_ADMISSION =
BLOCKED_CANDIDATES =
BLOCKER_TYPE_COUNTS =
INFERENTIAL_NULL_CANDIDATES =
DATASET_FAMILY_IDS =
INDEPENDENCE_CLUSTERS =
COUNT_ELIGIBLE_CLUSTERS =
LOCATOR_ASSOCIATIONS =
FILES_CREATED =
FILES_MODIFIED =
ACTUAL_ATOMIC_DECOMPOSITION =
READINESS_TRANSITIONS =
FORMAL_IDS_ASSIGNED =
FORMAL_ADMISSION_PERFORMED =
AUDIT_STATUS =
STAGE2F_D_STATUS =
NEXT_READINESS =