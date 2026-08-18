你现在执行：

STAGE2F_C_DECOMPOSITION_ASSESSMENT_BOUNDED_CORRECTION_ONLY

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

OUTPUT_DIR:
results_v3/stage2f_atomicity_decomposition_assessment/

目标：
基于已完成的Stage2F-C v1 assessment和GPT独立审查裁决，
生成修正后的v2 assessment package。

本任务仍然只是assessment material correction。
不得执行actual decomposition、readiness transition或formal admission。

==================================================
1. 只读权威输入
==================================================

读取但不得修改：

- stage2f_atomicity_decomposition_assessment_ledger_v1.tsv
- stage2f_proposed_atomic_child_candidates_v1.tsv
- stage2f_parent_child_provenance_map_v1.tsv
- stage2f_atomicity_decomposition_blocker_register_v1.tsv
- stage2f_atomicity_decomposition_assessment_summary_v1.md

同时只读：

results_v3/stage2f_pre_admission_audit/
results_v3/stage2f_formal_admission_design/
results_v3/stage2f_file_governance/stage2f_c_local_evidence_input_preflight_v1.tsv
/Users/cuihuafang/projects/LightRAG/source fulltexts/

不得覆盖或修改任何v1文件。

==================================================
2. 强制修正A：B3-02/B3-03的9个恢复期NULL
==================================================

对象：
S2E-B3-02
S2E-B3-03

v1中有9个directional children同时包含：
- 暴露期显著升高/下降；
- 恢复后与对照无显著差异或恢复至对照水平。

必须：

1. 保留原9个directional children；
2. 从其allowed_conclusion中删除独立NULL判断；
3. directional child只保留：
   - 暴露期方向性结果；
   - 非推断性的恢复趋势描述；
4. 为每个对应tissue × marker新增一个独立NULL child，共9个。

新增NULL child必须：

polarity_or_result_class = INFERENTIAL_NULL
support_statement_type = PRIMARY_RESULT
inferential_status = TEST_LOCATED
inferential_null_claim_allowed = YES

factor必须明确为相应恢复时点与control的比较。
不得把“趋势恢复”自动改写为“完全恢复”或因果结论。

==================================================
3. 强制修正B：S2E-B2-13
==================================================

将：

S2E-B2-13
KEEP_BLOCKED

修正为：

ALLOW_DECOMPOSITION

academic_adjudication_authority =
GPT_DELEGATED_BY_USER

只新增以下3个受限NULL children：

1. chronic nitrate exposure
   -> selected tissue histopathology assessment

2. chronic nitrate exposure
   -> fin-quality scores

3. chronic nitrate exposure
   -> Month-2 saprolegniasis prevalence

三条均必须：

polarity_or_result_class = INFERENTIAL_NULL
support_statement_type = PRIMARY_RESULT
inferential_status = TEST_LOCATED
inferential_null_claim_allowed = YES

必须明确禁止：

- chloride NULL
- HCO3/bicarbonate NULL
- all blood chemistry NULL
- cataract inference
- all health indicators unchanged
- universal nitrate safety conclusion

不得新增其他B2-13 children。

==================================================
4. 强制修正C：独立证据计数保护
==================================================

在child和provenance文件中加入并完整填充：

dataset_family_id
independence_cluster
independence_counting_unit

冻结规则：

CHILD_CLAIM_ROW_COUNT
!=
INDEPENDENT_EVIDENCE_COUNT

同一来源、同一实验或共享数据集产生的多个children，
必须共享相同dataset_family_id和independence_cluster。

特别核对：

- S2E-B1-07A / S2E-B1-07B
- S2E-B1-15 / S2E-B2-13
- S2E-B2-03 / S2E-B2-04 / S2E-B3-04
- S2E-B3-02 / S2E-B3-03

S2E-B2-14必须继续保持：

independence_count_eligibility =
UNRESOLVED_DO_NOT_COUNT

不得因拆成多个outcome而增加独立证据数量。

==================================================
5. 修正后固定预期
==================================================

必须达到：

PARENTS_ASSESSED = 13
ALLOW_DECOMPOSITION = 13
KEEP_BLOCKED = 0

PROPOSED_CHILD_CANDIDATES = 77
PROPOSED_INFERENTIAL_NULL_CHILDREN = 56
NULL_CHILDREN_WITH_TEST_LOCATED = 56

REQUIRES_GPT_ACADEMIC_REVIEW = 0
SOURCE_CANDIDATES_TOUCHED = 8

ACTUAL_DECOMPOSITION_PERFORMED = NO
READINESS_TRANSITIONS = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO

若无法达到上述计数，必须FAILED_CLOSED并报告差异，
不得通过复制、重复child或弱化语义凑数。

==================================================
6. 输出
==================================================

仅创建以下新文件：

1.
stage2f_atomicity_decomposition_assessment_ledger_v2.tsv

2.
stage2f_proposed_atomic_child_candidates_v2.tsv

3.
stage2f_parent_child_provenance_map_v2.tsv

4.
stage2f_atomicity_decomposition_blocker_register_v2.tsv

该文件应保留表头；在KEEP_BLOCKED=0时允许0条数据行。

5.
stage2f_atomicity_decomposition_assessment_bounded_correction_summary_v1.md

所有temporary child IDs和fingerprints必须唯一且可复算。
不得生成SRC-*、CLM-*、EVR-*。

==================================================
7. 严格禁止
==================================================

NO修改v1 package
NO actual decomposition
NO修改Stage2F-B readiness
NO创建正式canonical records
NO formal IDs
NO formal admission
NO KB/path
NO model/API/LightRAG/experiment
NO web/download/OCR
NO新增学术裁决
NO扩展到13个parent之外

==================================================
8. 停止点
==================================================

完成5个修正版文件和静态一致性检查后立即停止。

成功状态：

STAGE2F_C_CORRECTION_STATUS =
COMPLETED_PENDING_GPT_FINAL_REVIEW

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_C_FINAL_RECONCILIATION_ONLY

最终仅汇报：

PARENTS_ASSESSED =
ALLOW_DECOMPOSITION =
KEEP_BLOCKED =
PROPOSED_CHILD_CANDIDATES =
PROPOSED_INFERENTIAL_NULL_CHILDREN =
NULL_CHILDREN_WITH_TEST_LOCATED =
B3_02_B3_03_NEW_NULL_CHILDREN =
B2_13_NEW_CHILDREN =
REQUIRES_GPT_ACADEMIC_REVIEW =
DATASET_FAMILY_IDS =
INDEPENDENCE_CLUSTERS =
FILES_CREATED =
FILES_MODIFIED =
ACTUAL_DECOMPOSITION_PERFORMED =
READINESS_TRANSITIONS =
FORMAL_IDS_ASSIGNED =
FORMAL_ADMISSION_PERFORMED =
CORRECTION_STATUS =
NEXT_READINESS =