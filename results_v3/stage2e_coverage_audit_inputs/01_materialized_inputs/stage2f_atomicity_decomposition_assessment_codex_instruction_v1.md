你现在执行：

STAGE2F_C_BLOCKED_ATOMICITY_BOUNDED_DECOMPOSITION_ASSESSMENT_ONLY

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

目标：
对Stage2F-B最终冻结的13个BLOCKED_ATOMICITY verification objects，
基于现有本地PDF和冻结证据，判断其是否可安全拆分为
SOURCE_SCOPED_ATOMIC_CLAIM proposed child candidates。

本阶段仅ASSESSMENT。
不得真正执行decomposition、readiness transition、formal admission。

==================================================
1. 权威输入
==================================================

只读：

results_v3/stage2f_pre_admission_audit/
- stage2f_pre_admission_readiness_ledger_v2.tsv
- stage2f_pre_admission_source_identity_candidates_v2.tsv
- stage2f_pre_admission_locator_candidates_v2.tsv
- stage2f_pre_admission_reverse_map_v2.tsv
- stage2f_pre_admission_blocker_register_v2.tsv
- stage2f_pre_admission_readiness_audit_bounded_correction_summary_v1.md

Stage2F v2.1 frozen architecture：
results_v3/stage2f_formal_admission_design/
- stage2f_formal_evidence_admission_protocol_v2_1.md
- stage2f_canonical_source_claim_evidence_schema_v2_1.md
- stage2f_formal_identity_and_provenance_contract_v2_1.md
- stage2f_pre_admission_readiness_audit_spec_v2_1.md

如本地存在：
stage2f_gpt_independent_pre_admission_audit_final_reconciliation_v1.md
可只读作为Stage2F-B最终裁决依据。

允许只读项目已有本地PDF/全文。
不得修改任何输入。

==================================================
2. 固定assessment population
==================================================

必须exactly为以下13个parent：

S2E-B1-07A
S2E-B1-07B
S2E-B1-15
S2E-B2-01
S2E-B2-03
S2E-B2-04
S2E-B2-06
S2E-B2-13
S2E-B2-14
S2E-B3-02
S2E-B3-03
S2E-B3-04
S2E-B3-10

13之外不得评估、拆分或修改。

==================================================
3. 每个parent只能得到
==================================================

assessment_decision =
ALLOW_DECOMPOSITION
或
KEEP_BLOCKED

ALLOW_DECOMPOSITION仅当每个proposed child均满足：

- one factor + one outcome
- same canonical source candidate
- source-scoped
- outcome可独立识别
- direct result locator存在
- 必要method/boundary locator存在
- polarity/result class明确
- support_statement_type明确
- inferential_status明确
- causal/confounding/system scope可完整继承
- allowed conclusion不超出冻结Stage2E语义
- 不需要新增学术结论

否则：
KEEP_BLOCKED

若需要新的研究者/GPT学术判断：
KEEP_BLOCKED
REQUIRES_GPT_ACADEMIC_REVIEW = YES

==================================================
4. Multi-outcome处理
==================================================

允许提出：

parent factor -> outcome A
parent factor -> outcome B
...

但仅作为PROPOSED_CHILD_CANDIDATES。

不得：
- 从composite factor拆出单因素因果claim
- 改变parent factor定义
- 弱化confounding
- 扩大causal language
- 用Discussion推断代替direct result

==================================================
5. Mixed significant + NULL处理
==================================================

任何proposed INFERENTIAL_NULL child必须：

support_statement_type = PRIMARY_RESULT
inferential_status = TEST_LOCATED
inferential_null_claim_allowed = YES

并有直接统计检验locator。

以下情况不得产生NULL child：
- absence of significance report
- similar means only
- descriptive-only result
- no direct test located

无法满足则KEEP_BLOCKED。

==================================================
6. 本地PDF权限
==================================================

允许只读：
Methods
Results
Tables
Figures
已有全文文本

仅用于：
locator、outcome、statistical support、unit structure、
duration、comparison、shared loop、confounding核对。

禁止：
NO web
NO Crossref/Scholar/CNKI
NO新下载PDF
NO OCR
NO新来源
NO新Stage2E verdict
NO自行解决新的学术冲突

==================================================
7. Proposed child字段
==================================================

每个child至少记录：

parent_object_id
child_temp_id
source_candidate_fingerprint_sha256
working_candidate_reference
atomic_factor_identity
atomic_outcome_identity
polarity_or_result_class
support_statement_type
inferential_status
inferential_null_claim_allowed
result_locator
method_locator
experimental_unit_structure
causal_isolation
critical_conditions
allowed_conclusion
forbidden_extrapolation
parent_boundary_inheritance
proposed_child_candidate_fingerprint_sha256

child_temp_id不是formal claim ID。

严禁：
SRC-*
CLM-*
EVR-*

==================================================
8. 输出
==================================================

创建目录：
results_v3/stage2f_atomicity_decomposition_assessment/

仅创建：

1. stage2f_atomicity_decomposition_assessment_ledger_v1.tsv
   exactly 13 parent rows

2. stage2f_proposed_atomic_child_candidates_v1.tsv
   one row per proposed child

3. stage2f_parent_child_provenance_map_v1.tsv

4. stage2f_atomicity_decomposition_blocker_register_v1.tsv
   one row per remaining blocker/review requirement

5. stage2f_atomicity_decomposition_assessment_summary_v1.md

不得修改Stage2F-B v2 package。

==================================================
9. Fail-closed
==================================================

整个assessment仅在以下全局问题时FAILED_CLOSED：

- 13-object population不一致
- Stage2F-B frozen blocker set发生漂移
- 输入hash/version异常
- 无法保证read-only
- parent/object provenance丢失
- 输出无法完整reverse-map
- 意外执行decomposition/readiness change
- 意外创建formal ID/record/admission

单个parent无法拆：
KEEP_BLOCKED
不是global failure。

==================================================
10. 严格禁止
==================================================

NO actual atomic decomposition
NO修改13个parent readiness
NO新增Stage2E verification object
NO formal source/claim/evidence IDs
NO canonical materialization
NO formal admission
NO KB/path
NO model/API/LightRAG/experiment

Stage2F-B权威基线必须继续保持：
27 READY_FOR_ADMISSION
13 BLOCKED_ATOMICITY
0 other blockers

==================================================
11. 成功停止点
==================================================

完成13个parent assessment和5个文件后立即停止。

成功时：

PARENTS_ASSESSED = 13
ACTUAL_DECOMPOSITION_PERFORMED = NO
READINESS_TRANSITIONS = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO

STAGE2F_C_ASSESSMENT_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_C_DECOMPOSITION_ASSESSMENT_REVIEW_ONLY

最终仅汇报：

PARENTS_ASSESSED =
ALLOW_DECOMPOSITION =
KEEP_BLOCKED =
PROPOSED_CHILD_CANDIDATES =
PROPOSED_INFERENTIAL_NULL_CHILDREN =
NULL_CHILDREN_WITH_TEST_LOCATED =
REQUIRES_GPT_ACADEMIC_REVIEW =
SOURCE_CANDIDATES_TOUCHED =
RESULT_LOCATORS_USED =
METHOD_LOCATORS_USED =
FILES_CREATED =
FILES_MODIFIED =
ACTUAL_DECOMPOSITION_PERFORMED =
READINESS_TRANSITIONS =
FORMAL_IDS_ASSIGNED =
FORMAL_ADMISSION_PERFORMED =
ASSESSMENT_STATUS =
NEXT_READINESS =