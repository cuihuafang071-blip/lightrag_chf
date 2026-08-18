你现在执行：

STAGE2F_B_PRE_ADMISSION_READINESS_AUDIT

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

目标：
依据已冻结的Stage2F v2.1架构，对全部40个Stage2E VERIFIED verification objects执行一次本地只读pre-admission readiness audit。

本阶段只判断：
READY_FOR_ADMISSION
或具体 BLOCKED_*

不得执行formal admission，不得创建任何formal ID或canonical record。

==================================================
1. 权威输入
==================================================

只读使用：

A. Stage2E最终冻结输入
- stage2e_verification_objects_final_46_post_b4_f1_v1.tsv
- stage2e_working_candidate_records_source_reconstructed_v1.tsv
- stage2e_working_candidate_coverage_ledger_final_v1.tsv
- stage2e_verification_object_reverse_map_final_v1.tsv
- Stage2E final closure review/materialization artifacts

B. Stage2F冻结架构v2.1
results_v3/stage2f_formal_admission_design/
- stage2f_formal_evidence_admission_protocol_v2_1.md
- stage2f_canonical_source_claim_evidence_schema_v2_1.md
- stage2f_formal_identity_and_provenance_contract_v2_1.md
- stage2f_pre_admission_readiness_audit_spec_v2_1.md
- stage2f_architecture_v2_1_cross_document_consistency_matrix.md

C. 项目中现有本地PDF/全文文件
仅允许只读使用已有文件。

不得修改任何输入。

==================================================
2. Frozen population
==================================================

必须先程序核验：

TOTAL_VERIFICATION_OBJECTS = 46
VERIFIED = 40
HOLD = 6

audit population：
exactly 40 VERIFIED objects

HOLD exclusion必须正好为：

S2E-B1-05
HOLD-H1
HOLD-H2
S2E-B2-02
S2E-B2-05
S2E-B3-05

HOLD不得进入40-object readiness population。

==================================================
3. 执行权限
==================================================

允许：
- 读取现有本地PDF/全文
- 确认bibliographic identity
- 使用本地已存在DOI/作者/题名/年份/期刊信息
- 定位Methods/Results/Table/Figure
- 核对factor/outcome原始术语
- 核对experimental unit、duration、shared loop、confounding
- 生成candidate fingerprints
- 分配READY/BLOCKED readiness结果

禁止：
NO web
NO Crossref/Scholar/CNKI检索
NO新下载PDF
NO OCR
NO新candidate claim
NO重新裁决Stage2E verdict
NO修改Stage2E对象
NO formal ID
NO admission

若PDF内容要求新的学术解释才能解决：
保持原对象不变，
设置具体BLOCKED_*，
并标记：
REQUIRES_GPT_ACADEMIC_REVIEW = YES

==================================================
4. 每个VERIFIED对象必须审计
==================================================

至少检查：

source identity
atomicity
factor identity
outcome identity
support semantics
evidence/result locator
method locator（若边界需要）
experimental-unit structure
causal isolation
critical conditions/confounding
provenance/authority
historical/source-text status
dataset family/shared-data risk
source internal consistency
allowed conclusion
forbidden extrapolation

只有全部mandatory gates通过才可：

READY_FOR_ADMISSION

否则使用：

BLOCKED_LOCATOR
BLOCKED_SOURCE_IDENTITY
BLOCKED_VARIABLE_IDENTITY
BLOCKED_PROVENANCE
BLOCKED_ATOMICITY
BLOCKED_METHOD_BOUNDARY

一个对象可有多个blocking_reasons，但只能有一个primary_object_result。

reporting precedence：

BLOCKED_SOURCE_IDENTITY
> BLOCKED_PROVENANCE
> BLOCKED_LOCATOR
> BLOCKED_VARIABLE_IDENTITY
> BLOCKED_ATOMICITY
> BLOCKED_METHOD_BOUNDARY

precedence只用于统计主状态，不代表学术严重度。

==================================================
5. Locator标准
==================================================

READY至少需要直接result locator：

pdf_artifact_reference
pdf_page_1based
printed_page_label（如有）
section
table/figure（如适用）
result_anchor

primary-result不得仅依赖Discussion。

若experimental unit、shared loop、duration、sequential treatment等边界需Methods证明，则必须追加METHOD locator。

允许一个object对应多个locator candidates。

无法可靠定位：
BLOCKED_LOCATOR

==================================================
6. Source identity
==================================================

仅使用本地证据。

优先：
verified local DOI

否则：
BIBLIOGRAPHIC_FINGERPRINT
(title + ordered authors + year + venue + compatible artifact evidence)

无法唯一resolve：
BLOCKED_SOURCE_IDENTITY

只允许生成：

source_candidate_fingerprint_sha256
claim_candidate_fingerprint_sha256
locator_candidate_fingerprint_sha256

严禁生成：
SRC-*
CLM-*
EVR-*

==================================================
7. v2.1 support-semantics硬规则
==================================================

必须REJECT：

INFERENTIAL_NULL
+ support_statement_type != PRIMARY_RESULT

INFERENTIAL_NULL
+ inferential_status != TEST_LOCATED

INFERENTIAL_NULL
+ inferential_null_claim_allowed != YES

DESCRIPTIVE_ONLY + TEST_LOCATED

DESCRIPTIVE_ONLY
+ inferential_null_claim_allowed = YES

MODEL_OR_PREDICTION
+ inferential_null_claim_allowed = YES

absence_of_test -> inferential NULL

不同source的相似关系不得合并成同一claim candidate。

CANONICAL_CLAIM_SCOPE =
SOURCE_SCOPED_ATOMIC_CLAIM

==================================================
8. Dataset independence
==================================================

使用：

COUNT_AS_INDEPENDENT
DO_NOT_COUNT_AS_INDEPENDENT
UNRESOLVED_DO_NOT_COUNT

dataset family unresolved本身不必阻断READY，
但必须：
UNRESOLVED_DO_NOT_COUNT

record count与independent evidence count分开报告。

==================================================
9. 输出
==================================================

创建目录：
results_v3/stage2f_pre_admission_audit/

仅创建：

1.
stage2f_pre_admission_readiness_ledger_v1.tsv
- exactly 40 rows
- one VERIFIED object per row

2.
stage2f_pre_admission_source_identity_candidates_v1.tsv
- one row per distinct source candidate
- no formal IDs

3.
stage2f_pre_admission_locator_candidates_v1.tsv
- one row per locator candidate

4.
stage2f_pre_admission_reverse_map_v1.tsv
object
↔ source candidate
↔ source-scoped claim candidate
↔ locator candidates
↔ working row / NO_BASELINE_ROW

5.
stage2f_pre_admission_blocker_register_v1.tsv
- one row per blocker
- multiple rows/object allowed

6.
stage2f_pre_admission_readiness_audit_summary_v1.md

不得覆盖任何旧文件。

==================================================
10. Audit-level status
==================================================

若40对象全部获得合法结果且全READY：
AUDIT_LEVEL_STATUS = COMPLETED

若40对象全部获得合法结果但至少1个BLOCKED：
AUDIT_LEVEL_STATUS = COMPLETED_WITH_BLOCKERS

仅以下全局错误可：
FAILED_CLOSED

包括：
46/40/6不一致
object缺失/重复
HOLD进入population
输入hash/version漂移
v2.1架构版本不一致
无法保证read-only
系统性provenance/authority丢失
输出无法对账40对象
意外创建formal ID/record/admission

单个locator/source/method问题不得使global audit FAILED_CLOSED。

==================================================
11. 严格禁止
==================================================

FORMAL_SOURCE_IDS = 0
FORMAL_CLAIM_IDS = 0
FORMAL_EVIDENCE_RECORD_IDS = 0

CANONICAL_SOURCE_RECORDS_CREATED = 0
CANONICAL_CLAIM_RECORDS_CREATED = 0
EVIDENCE_SUPPORT_RECORDS_ADMITTED = 0

FORMAL_ADMISSION_PERFORMED = NO

NO KB/path
NO model/API/LightRAG/experiment

==================================================
12. 停止条件
==================================================

完成40-object audit和6个输出文件后立即停止。

不得自动进入formal admission。

成功时：

PRE_ADMISSION_AUDIT_PERFORMED = YES
OBJECT_RESULTS_ASSIGNED = 40
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_B_PRE_ADMISSION_AUDIT_REVIEW_ONLY

最终仅汇报：

AUDIT_INPUT_OBJECTS =
VERIFIED_AUDITED =
HOLD_EXCLUDED =

READY_FOR_ADMISSION =
BLOCKED_LOCATOR =
BLOCKED_SOURCE_IDENTITY =
BLOCKED_VARIABLE_IDENTITY =
BLOCKED_PROVENANCE =
BLOCKED_ATOMICITY =
BLOCKED_METHOD_BOUNDARY =

SOURCE_CANDIDATES =
CLAIM_CANDIDATES =
LOCATOR_CANDIDATES =
INDEPENDENCE_COUNTS =

REQUIRES_GPT_ACADEMIC_REVIEW =

AUDIT_LEVEL_STATUS =
FILES_CREATED =
FILES_MODIFIED =
FORMAL_IDS_ASSIGNED =
FORMAL_ADMISSION_PERFORMED =
NEXT_READINESS =