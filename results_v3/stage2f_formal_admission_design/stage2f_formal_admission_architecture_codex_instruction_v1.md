你现在执行：

STAGE2F_FORMAL_EVIDENCE_ADMISSION_ARCHITECTURE_AND_CANONICAL_RECORD_SCHEMA_DESIGN_ONLY

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

本阶段仅设计 publication-grade formal evidence admission architecture。
不得真正执行 admission、分配正式ID、建KB或运行实验。

==================================================
A. 权威前置状态
==================================================

Stage2E已关闭：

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

同时必须保持：

FORMAL_VERIFIED_CLAIMS = 0
FORMAL_EVIDENCE_RECORDS_ADMITTED = 0
FORMAL_SOURCE_ID = NOT_ASSIGNED
FORMAL_CLAIM_ID = NOT_ASSIGNED

Stage2E VERIFIED != formal ADMITTED。

==================================================
B. 必读输入
==================================================

只读优先使用：

results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/

stage2e_verification_objects_final_46_post_b4_f1_v1.tsv
stage2e_working_candidate_records_source_reconstructed_v1.tsv
stage2e_working_candidate_coverage_ledger_final_v1.tsv
stage2e_verification_object_reverse_map_final_v1.tsv
stage2e_final_microbatch_materialization_and_stage2e_closure_reconciliation_v1.md
stage2e_gpt_independent_final_closure_review_and_authoritative_state_v1.md
（若本地存在）

需要时可只读Stage2E其他冻结材料，但不得重新解释论文。

==================================================
C. 设计任务
==================================================

一次完成以下4部分。

1. Formal Admission Protocol

定义 VERIFIED object 进入正式层所需 gate，至少覆盖：

- final verdict eligibility
- source identity
- atomic relation
- evidence locator
- factor/outcome identity
- polarity / statement type
- methodological boundary
- causal isolation
- experimental-unit structure
- provenance
- adjudication authority
- variable identity
- dataset-family/shared-data risk
- source internal consistency
- allowed conclusion
- forbidden extrapolation

必须明确：

HOLD -> NOT_ADMISSIBLE

VERIFIED 不得自动等于 READY_FOR_ADMISSION。

设计状态机至少包括：

PRE_ADMISSION
READY_FOR_ADMISSION
BLOCKED_LOCATOR
BLOCKED_SOURCE_IDENTITY
BLOCKED_VARIABLE_IDENTITY
BLOCKED_PROVENANCE
BLOCKED_ATOMICITY
BLOCKED_METHOD_BOUNDARY
HOLD_EXCLUDED
ADMITTED

本阶段不得实际赋予任何对象 ADMITTED。

2. Canonical Record Schema

设计三个正式层：

A. canonical_source_record
至少：
source_id
bibliographic identity
DOI
species/system
source_role
fulltext/provenance
dataset_family_id
shared_dataset_risk
source_internal_consistency_flag

B. canonical_claim_record
严格：
ONE_RELATION_ONE_CLAIM

至少：
claim_id
source_id
factor
outcome
polarity/result_direction
conditions
species/life stage
culture system
duration
experimental unit
causal isolation
evidence directness
allowed conclusion
forbidden extrapolation

C. evidence_support_record
至少：
evidence_record_id
source_id
claim_id
PDF locator
section/table/figure/page
result summary
support type
inferential/descriptive status
statistical support
provenance
adjudication authority

不得把source、claim、evidence locator混成同一条记录。

3. Formal Identity + Provenance Contract

设计但不得实际分配：

source_id格式
claim_id格式
evidence_record_id格式

必须定义：
- ID稳定性
- versioning
- duplicate-source resolution
- one source -> many claims
- one working row -> multiple claims
- verification object -> claim candidate mapping
- provenance preservation
- USER_DIRECT / USER_DIRECT_PRIOR_FROZEN / GPT_DELEGATED_BY_USER不得丢失
- SEMANTICALLY_RECOVERED_ONLY不得伪装为historical verbatim

特殊对象必须说明处理方式：

S2E-B3-06A / 06B
S2E-B3-07A / 07B
S2E-B2-10
HOLD-H1
HOLD-H2
以及所有6个HOLD。

4. Pre-admission Readiness Audit Spec

设计下一阶段如何检查40个VERIFIED对象。

每个对象未来只能得到：

READY_FOR_ADMISSION
或具体 BLOCKED_*

定义最小audit字段、统计口径、fail-closed规则、reverse mapping、完整性检查。

不得现在执行40-object audit。

==================================================
D. 必须回答的治理问题
==================================================

报告中明确回答：

1. 40 VERIFIED是否可能少于40 formal claims？为什么？
2. 一个verification object何时可以生成多个formal records？
3. B2-10不在87-row reconstructed baseline，应如何保留？
4. HOLD是否生成formal claim？默认答案必须为NO。
5. descriptive-only与inferential NULL如何隔离？
6. composite treatment如何禁止被拆成单因素因果claim？
7. terminology conflict如何阻断或限制admission？
8. shared dataset family如何防止被统计为独立证据？
9. GPT_DELEGATED_BY_USER provenance如何进入正式记录？
10. semantic-only recovery如何避免被误称原文逐字核验？

==================================================
E. 输出文件
==================================================

仅创建：

1.
stage2f_formal_evidence_admission_protocol_v1.md

2.
stage2f_canonical_source_claim_evidence_schema_v1.md

3.
stage2f_formal_identity_and_provenance_contract_v1.md

4.
stage2f_pre_admission_readiness_audit_spec_v1.md

建议目录：

results_v3/stage2f_formal_admission_design/

如不存在可创建目录。

不得修改任何现有文件。

==================================================
F. 严格禁止
==================================================

NO真正source_id
NO真正claim_id
NO evidence_record_id assignment
NO formal admission
NO修改46-object ledger
NO修改87-row baseline
NO新文献
NO新PDF解释
NO新academic verdict
NO KB/path construction
NO direction selection
NO model selection
NO API/LightRAG/experiment

==================================================
G. Fail-closed
==================================================

如果：

- 46-object权威输入无法确认
- 40 VERIFIED / 6 HOLD不一致
- schema要求依赖新的学术判断
- 设计会丢失Stage2E provenance/boundary
- HOLD可能被自动admit
- semantic-only被当作verbatim
- descriptive与inferential语义无法隔离

则：

ARCHITECTURE_STATUS = FAILED_CLOSED

并说明具体阻断点。

==================================================
H. 成功停止点
==================================================

成功时：

STAGE2F_ADMISSION_ARCHITECTURE_STATUS =
DESIGNED_PENDING_GPT_INDEPENDENT_REVIEW

FORMAL_ADMISSION_PERFORMED = NO
FORMAL_IDS_ASSIGNED = NO
PRE_ADMISSION_AUDIT_PERFORMED = NO

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_REVIEW_ONLY

创建4个设计文件后立即停止。
不得进入pre-admission audit。

最终仅汇报：

INPUT_VERIFICATION_OBJECTS =
INPUT_VERIFIED =
INPUT_HOLD =
DESIGN_FILES_CREATED =
FILES_MODIFIED =
FORMAL_IDS_ASSIGNED =
FORMAL_ADMISSION_PERFORMED =
PRE_ADMISSION_AUDIT_PERFORMED =
ARCHITECTURE_STATUS =
NEXT_READINESS =