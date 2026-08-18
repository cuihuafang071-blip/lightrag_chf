你现在执行：

STAGE2F_B_PRE_ADMISSION_AUDIT_BOUNDED_CORRECTION_ONLY

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

目标：
依据已冻结的GPT独立审查结论，对Stage2F-B pre-admission audit v1做一次仅限6个对象的机械修正，并生成完整v2 audit package。

不得重新做学术核验，不得处理13个BLOCKED_ATOMICITY，不得formal admission。

==================================================
1. 权威输入
==================================================

只读：

results_v3/stage2f_pre_admission_audit/
- stage2f_pre_admission_readiness_ledger_v1.tsv
- stage2f_pre_admission_source_identity_candidates_v1.tsv
- stage2f_pre_admission_locator_candidates_v1.tsv
- stage2f_pre_admission_reverse_map_v1.tsv
- stage2f_pre_admission_blocker_register_v1.tsv
- stage2f_pre_admission_readiness_audit_summary_v1.md

Stage2F v2.1 frozen architecture文件。

GPT独立审查：
stage2f_gpt_independent_pre_admission_audit_review_v1.md

不得修改任何v1输入。

==================================================
2. 仅允许修正6个对象
==================================================

A. 以下5个对象保持：
primary_object_result = READY_FOR_ADMISSION

仅收窄allowed_conclusion / candidate envelope：

S2E-B1-14
仅保留：
composite feed-type treatment -> TAN
NO2-N不得进入该claim candidate。

S2E-B3-06A
仅保留：
feeding-frequency treatment -> observed ammonia-removal comparison
DESCRIPTIVE_ONLY；
不得携带nitrite outcome；
不得声明treatment-effect significance。

S2E-B3-06B
仅保留：
feeding-frequency treatment -> observed nitrite-removal comparison
DESCRIPTIVE_ONLY；
不得携带ammonia outcome；
不得声明treatment-effect significance。

S2E-B3-07A
仅保留：
sequential turbidity periods -> feeding latency
不得同时包含total feeding time；
不得使用独立因果措辞。

S2E-B3-07B
仅保留：
sequential turbidity periods -> total feeding time
不得同时包含feeding latency；
不得使用独立因果措辞。

07A/07B必须继续保留：
causal_isolation = NO
sequential treatment order
time/cohort confounding
body-size confounding
shared RAS loop

B. S2E-B3-08

readiness从：
BLOCKED_VARIABLE_IDENTITY

改为：
READY_FOR_ADMISSION

并记录：

variable_identity_gate =
PASS_WITH_BOUNDED_CONFLICT

source_internal_consistency_status =
BOUNDED_TERMINOLOGY_CONFLICT_NON_FATAL_FOR_CONSTRAINT_ONLY

核心candidate只允许：
prediction / feature importance does not establish causal identification

禁止：
NO2 causes mortality
nitrate causes mortality
specific nitrogen feature is causal
feature importance supports intervention/control

保持：
independence_count_eligibility =
UNRESOLVED_DO_NOT_COUNT

REQUIRES_GPT_ACADEMIC_REVIEW = NO
GPT_ACADEMIC_REVIEW_COMPLETED = YES

adjudication basis指向：
stage2f_gpt_independent_pre_admission_audit_review_v1.md

==================================================
3. 13个atomicity blocker冻结
==================================================

必须保持原13个BLOCKED_ATOMICITY对象不变。

NO atomic decomposition
NO split
NO新增claim candidate
NO readiness transition

BLOCKED_ATOMICITY_EXPECTED = 13

==================================================
4. Fingerprint处理
==================================================

对6个修正对象按现有冻结算法确定性重算：

claim_candidate_fingerprint_sha256

如claim fingerprint变化，则同步重算依赖的：

locator_candidate_fingerprint_sha256
reverse-map references

不得人工复制旧hash，也不得为了制造变化而强改hash。

SOURCE_CANDIDATE fingerprints原则上应保持不变；
若程序发现变化，FAIL_CLOSED并报告原因。

==================================================
5. 输出v2 package
==================================================

仅创建：

1. stage2f_pre_admission_readiness_ledger_v2.tsv
2. stage2f_pre_admission_source_identity_candidates_v2.tsv
3. stage2f_pre_admission_locator_candidates_v2.tsv
4. stage2f_pre_admission_reverse_map_v2.tsv
5. stage2f_pre_admission_blocker_register_v2.tsv
6. stage2f_pre_admission_readiness_audit_bounded_correction_summary_v1.md

目录：
results_v3/stage2f_pre_admission_audit/

不得覆盖v1。

==================================================
6. 预期但不得强制的复算结果
==================================================

AUDIT_INPUT_OBJECTS = 46
VERIFIED_AUDITED = 40
HOLD_EXCLUDED = 6

READY_FOR_ADMISSION = 27
BLOCKED_ATOMICITY = 13

BLOCKED_VARIABLE_IDENTITY = 0
BLOCKED_LOCATOR = 0
BLOCKED_SOURCE_IDENTITY = 0
BLOCKED_PROVENANCE = 0
BLOCKED_METHOD_BOUNDARY = 0

SOURCE_CANDIDATES = 18
CLAIM_CANDIDATES = 40
LOCATOR_CANDIDATES = 80
BLOCKER_REGISTER_ROWS = 13

若实际程序结果不同：
不得手工迎合预期；
FAIL_CLOSED并报告差异。

==================================================
7. 严格禁止
==================================================

NO web
NO OCR
NO重新读PDF做新academic judgment
NO Stage2E verdict change
NO处理13 atomicity blockers
NO新增verification object
NO新增claim candidate
NO formal source_id/claim_id/evidence_record_id
NO canonical materialization
NO formal admission
NO KB/path
NO model/API/LightRAG/experiment

FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO

==================================================
8. 成功停止点
==================================================

完成v2 package和静态对账后立即停止。

成功时：

BOUNDED_CORRECTION_STATUS = COMPLETED
OBJECTS_CORRECTED = 6
READY_FOR_ADMISSION = 27
BLOCKED_ATOMICITY = 13
OTHER_BLOCKERS = 0

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_B_FINAL_RECONCILIATION_ONLY

最终仅汇报：

OBJECTS_CORRECTED =
READY_FOR_ADMISSION =
BLOCKED_ATOMICITY =
OTHER_BLOCKERS =
SOURCE_CANDIDATES =
CLAIM_CANDIDATES =
LOCATOR_CANDIDATES =
BLOCKER_REGISTER_ROWS =
CLAIM_FINGERPRINTS_CHANGED =
LOCATOR_FINGERPRINTS_CHANGED =
SOURCE_FINGERPRINTS_CHANGED =
FILES_CREATED =
FILES_MODIFIED =
FORMAL_IDS_ASSIGNED =
FORMAL_ADMISSION_PERFORMED =
BOUNDED_CORRECTION_STATUS =
NEXT_READINESS =