你现在执行：

STAGE2F_E_FORMAL_EVIDENCE_ADMISSION_TRANSACTIONAL_MATERIALIZATION_AND_INTERNAL_RECONCILIATION_ONLY

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

OUTPUT_DIR:
results_v3/stage2f_formal_evidence_admission/

目标：
依据冻结的Stage2F v2.1架构，将Stage2F-D v2中的104条READY_FOR_ADMISSION successor candidates正式准入为canonical source、canonical claim和evidence-support records，生成确定性SRC/CLM/EVR身份与完整provenance。

本阶段仅完成formal admission及内部一致性核验。
不得进入KB、reasoning path、模型、API或实验。

==================================================
1. 权威只读输入
==================================================

Stage2F-A：
results_v3/stage2f_formal_admission_design/
- stage2f_formal_evidence_admission_protocol_v2_1.md
- stage2f_canonical_source_claim_evidence_schema_v2_1.md
- stage2f_formal_identity_and_provenance_contract_v2_1.md
- stage2f_pre_admission_readiness_audit_spec_v2_1.md
- stage2f_architecture_v2_1_cross_document_consistency_matrix.md
- stage2f_gpt_independent_architecture_v2_1_final_freeze_review_v1.md

Stage2F-D权威v2：
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/
- stage2f_d_parent_supersession_ledger_v2.tsv
- stage2f_d_parent_child_materialization_map_v2.tsv
- stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv
- stage2f_d_successor_pre_admission_readiness_ledger_v2.tsv
- stage2f_d_successor_locator_association_map_v2.tsv
- stage2f_d_successor_reverse_map_v2.tsv
- stage2f_d_successor_pre_admission_blocker_register_v2.tsv
- stage2f_d_successor_independence_reconciliation_and_reporting_bounded_correction_summary_v1.md
- stage2f_gpt_independent_materialization_and_successor_reaudit_final_reconciliation_v1.md

不得修改任何输入。

==================================================
2. 固定准入population
==================================================

ACTIVE_SUCCESSOR_CANDIDATES = 104
READY_FOR_ADMISSION = 104
BLOCKED = 0
SOURCE_CANDIDATES = 18
LOCATOR_ASSOCIATIONS = 208

排除：
- 13个SUPERSEDED parents
- 6个Stage2E HOLD objects
- 所有历史v1/v2候选和非active records

==================================================
3. 正式身份与物化顺序
==================================================

严格使用v2.1 identity/provenance contract，不得自行设计ID。

顺序：

A. materialize canonical sources
B. execute 104 per-claim atomic admission transactions
C. materialize evidence-support records
D. build maps、registry、reverse provenance
E. perform full internal reconciliation

正式ID必须：
- deterministic
- 不依赖行号或文件排序
- 同一source fingerprint只能对应一个SRC
- 同一claim fingerprint只能对应一个CLM
- 同一claim-locator support只能对应一个EVR
- 无ID collision或fallback ID

source_identity_basis须按冻结合同处理；后续兼容DOI只能作为alias，不得改变已生成SRC身份。

==================================================
4. 原子事务规则
==================================================

每条claim事务必须同时完成：

- CLM record
- 1 DIRECT_RESULT EVR
- 1 METHOD_BOUNDARY EVR
- source-claim map
- claim-evidence map
- ID/fingerprint registry
- reverse provenance
- transaction status

只有全部成功才可：
ADMITTED

任一组成失败：
回滚该claim及其EVR和映射，并记录
ADMISSION_BLOCKED_<SPECIFIC_REASON>

不得出现孤立CLM、孤立EVR、缺失外键或半完成事务。

单claim失败不影响其他claim。
以下全局问题必须FAILED_CLOSED：
- 输入hash/version漂移
- population不等于104
- source/claim/evidence ID collision
- broken foreign keys
- partial write
- provenance不能反向追踪
- independence字段漂移
- 意外准入HOLD或SUPERSEDED parent

==================================================
5. 语义和独立性保护
==================================================

保持：
VERIFIED != READY_FOR_ADMISSION != ADMITTED

不得改写factor、outcome、polarity、support semantics、allowed conclusion或forbidden extrapolation。

所有INFERENTIAL_NULL必须继续：
support_statement_type = PRIMARY_RESULT
inferential_status = TEST_LOCATED
inferential_null_claim_allowed = YES

保留：
ACTIVE_SUCCESSOR_DATASET_FAMILIES = 18
ACTIVE_SUCCESSOR_INDEPENDENCE_CLUSTERS = 18
COUNT_ELIGIBLE_CLUSTERS = 16

以下继续UNRESOLVED_DO_NOT_COUNT：
- LI_2019_SHARED_LOOP_FLOW
- SEA8_SENEGALESE_SOLE_OPERATIONAL_DATA_FAMILY

104 claims不得解释为104份独立证据。

保留authority字段：
USER_DIRECT
USER_DIRECT_PRIOR_FROZEN
GPT_DELEGATED_BY_USER

SEMANTICALLY_RECOVERED_ONLY不得标记为historical verbatim。

==================================================
6. 输出
==================================================

仅创建：

1. stage2f_e_canonical_source_ledger_v1.tsv
2. stage2f_e_canonical_claim_ledger_v1.tsv
3. stage2f_e_evidence_support_ledger_v1.tsv
4. stage2f_e_source_claim_map_v1.tsv
5. stage2f_e_claim_evidence_map_v1.tsv
6. stage2f_e_formal_admission_transaction_ledger_v1.tsv
7. stage2f_e_formal_id_and_fingerprint_registry_v1.tsv
8. stage2f_e_independence_counting_ledger_v1.tsv
9. stage2f_e_formal_admission_blocker_register_v1.tsv
10. stage2f_e_reverse_provenance_map_v1.tsv
11. stage2f_e_formal_admission_manifest_v1.tsv
12. stage2f_e_formal_evidence_admission_summary_v1.md

预期在无blocker时：
canonical sources = 18
canonical claims = 104
evidence-support records = 208
source-claim mappings = 104
claim-evidence mappings = 208
admitted claims = 104

不得为达到预期数字复制记录或弱化检查。

==================================================
7. 严格禁止
==================================================

NO修改Stage2F-A/D输入
NO新学术裁决
NO web/download/OCR
NO新增来源或claim
NO KB/path/retrieval materialization
NO model/API/LightRAG/experiment
NO Git add/commit/reset/clean

==================================================
8. 停止点
==================================================

完成12个文件和全表一致性检查后立即停止。

审计状态只能为：
COMPLETED
COMPLETED_WITH_BLOCKERS
FAILED_CLOSED

成功状态：

STAGE2F_E_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_E_FORMAL_ADMISSION_REVIEW_ONLY

最终仅汇报：

SOURCE_CANDIDATES_PROCESSED =
CANONICAL_SOURCES_CREATED =
CLAIM_CANDIDATES_PROCESSED =
CLAIMS_ADMITTED =
CLAIMS_BLOCKED =
EVIDENCE_SUPPORT_RECORDS_CREATED =
DIRECT_RESULT_EVR =
METHOD_BOUNDARY_EVR =
SOURCE_CLAIM_MAPPINGS =
CLAIM_EVIDENCE_MAPPINGS =
FORMAL_SRC_IDS =
FORMAL_CLM_IDS =
FORMAL_EVR_IDS =
ID_COLLISIONS =
COUNT_ELIGIBLE_CLUSTERS =
UNRESOLVED_DO_NOT_COUNT_CLUSTERS =
TRANSACTIONS_COMMITTED =
TRANSACTIONS_ROLLED_BACK =
FILES_CREATED =
FILES_MODIFIED =
FORMAL_ADMISSION_PERFORMED =
KB_MATERIALIZATION_PERFORMED =
AUDIT_STATUS =
STAGE2F_E_STATUS =
NEXT_READINESS =