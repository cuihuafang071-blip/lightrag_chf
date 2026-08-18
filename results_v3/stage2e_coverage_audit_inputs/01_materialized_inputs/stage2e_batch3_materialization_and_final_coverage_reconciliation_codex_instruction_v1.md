你现在执行：

STAGE2E_BATCH3_RESULT_MATERIALIZATION_AND_FINAL_COVERAGE_RECONCILIATION_ONLY

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

本任务为确定性结果落盘、ledger合并、coverage重算和Stage2E结构性收口判断。

不得重新解释论文。
不得改变GPT已经冻结的Batch3学术判定。
不得开展Batch4。
不得进入formal evidence admission。

==================================================
A. AUTHORITATIVE EXISTING INPUTS
==================================================

只读：

1.
results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/
stage2e_working_candidate_records_source_reconstructed_v1.tsv

要求：
87 working rows
不得修改。

2.
results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/
stage2e_verification_objects_final_33_semantically_recovered_v3.tsv

要求：
33 verification objects
28 VERIFIED
5 HOLD
不得修改。

3.
results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/
stage2e_working_candidate_coverage_ledger_v1.tsv

旧coverage：
COVERED=28
PARTIALLY_COVERED=7
NOT_COVERED=52
UNCERTAIN=0

4.
stage2e_verification_object_reverse_map_v1.tsv

5.
stage2e_candidate_type_coverage_summary_v1.tsv

6.
stage2e_remaining_working_candidate_coverage_and_next_batch_scope_decision_v1.md

上述文件均为只读。

==================================================
B. FROZEN BATCH3 ACADEMIC VERDICTS
==================================================

Batch3 selected working rows = 10

SRCREC-011
SRCREC-013
SRCREC-014
SRCREC-044
SRCREC-062
SRCREC-028
SRCREC-031
SRCREC-023
SRCREC-070
SRCREC-082

Batch3 atomic verification objects = 12

不得合并以下已经原子化的对象：
SRCREC-028 -> 07A + 07B
SRCREC-023 -> 06A + 06B

--------------------------------
B3 V1 — direct user verdicts
--------------------------------

S2E-B3-01
working_row = SRCREC-011
status = VERIFIED
adjudication_authority = USER_DIRECT
semantic scope =
COMPOSITE_WASTE_ACCUMULATION_PROGRAM
-> hepatopancreas histopathological abnormality
critical boundary =
causal_isolation=NO;
not ammonia-alone or nitrite-alone causal evidence

S2E-B3-02
working_row = SRCREC-013
status = VERIFIED
adjudication_authority = USER_DIRECT
semantic scope =
NH4+-N exposure
-> selected antioxidant disturbance/recovery
critical boundary =
recovery is indicator-dependent;
no claim of complete recovery;
no production threshold

S2E-B3-03
working_row = SRCREC-014
status = VERIFIED
adjudication_authority = USER_DIRECT
semantic scope =
NH4+-N exposure
-> selected ACP/AKP immune-enzyme response/recovery
critical boundary =
selected measured enzymes only;
not overall immune-function recovery

S2E-B3-04
working_row = SRCREC-044
status = VERIFIED
adjudication_authority = USER_DIRECT
semantic scope =
cyclic/diurnal DO treatment
-> selected hemolymph biochemical outcomes NULL
critical boundary =
NULL limited to specified measured outcomes;
survival conflict remains localized to survival

--------------------------------
B3 V2/V3 — GPT delegated by user
--------------------------------

S2E-B3-05
working_row = SRCREC-062
status = HOLD
adjudication_authority = GPT_DELEGATED_BY_USER
reason =
TEMPERATURE_COMPLETELY_CONFOUNDED_WITH_RAS_SYSTEM_IDENTITY
semantic scope =
temperature-associated RAS groups
-> feeding-click activity
critical boundary =
clicks are feeding-behavior/acoustic proxy;
clicks != feed intake;
no independent temperature causal effect

S2E-B3-07A
working_row = SRCREC-028
status = VERIFIED
adjudication_authority = GPT_DELEGATED_BY_USER
semantic scope =
sequential turbidity treatment-period/group
-> feeding latency
critical boundary =
latency != feed intake;
causal_isolation=NO;
treatment_order_confounded=YES;
body_size/time_cohort_confounded=YES;
shared_RAS_loop=YES

S2E-B3-07B
working_row = SRCREC-028
status = VERIFIED
adjudication_authority = GPT_DELEGATED_BY_USER
semantic scope =
sequential turbidity treatment-period/group
-> total feeding time
critical boundary =
feeding duration != feed intake;
same sequential/shared-loop/time-cohort limitations as 07A

S2E-B3-08
working_row = SRCREC-031
status = VERIFIED
adjudication_authority = GPT_DELEGATED_BY_USER
support_statement_type = CONSTRAINT_ONLY
semantic scope =
mortality prediction / feature importance
!= mortality causal identification
critical boundary =
prediction != causality;
feature importance != intervention effect;
VARIABLE_IDENTITY_STATUS=TERMINOLOGY_CONFLICT;
shared_dataset_risk remains HIGH where applicable

S2E-B3-06A
working_row = SRCREC-023
status = VERIFIED
adjudication_authority = GPT_DELEGATED_BY_USER
semantic scope =
feeding frequency
-> biofilter ammonia removal
comparison_support_type =
DESCRIPTIVE_COMPARISON
critical boundary =
FF2 had highest observed mean;
inferential treatment-effect test NOT_LOCATED;
significance claim NOT_ALLOWED;
component evidence != whole-RAS management rule;
source temperature-context inconsistency retained

S2E-B3-06B
working_row = SRCREC-023
status = VERIFIED
adjudication_authority = GPT_DELEGATED_BY_USER
semantic scope =
feeding frequency
-> biofilter nitrite removal
comparison_support_type =
DESCRIPTIVE_COMPARISON
critical boundary =
FF2 had highest observed mean;
inferential treatment-effect test NOT_LOCATED;
significance claim NOT_ALLOWED;
component evidence != whole-RAS management rule;
source temperature-context inconsistency retained

S2E-B3-09
working_row = SRCREC-070
status = VERIFIED
adjudication_authority = GPT_DELEGATED_BY_USER
semantic scope =
temperature
-> TAN removal by RAS-derived bio-elements
critical boundary =
component-level batch-reactor evidence;
not whole-RAS performance;
6->30 C increase followed by decline at 36 C;
no monotonic "higher temperature is better" rule;
no production temperature recommendation

S2E-B3-10
working_row = SRCREC-082
status = VERIFIED
adjudication_authority = GPT_DELEGATED_BY_USER
result_direction = CONDITION_DEPENDENT
semantic scope =
hydraulic loading
-> trickling-biofilter N-TAN removal
critical boundary =
4 lower than 8/11 under studied conditions;
8 vs 11 overall not significantly different;
interaction with TAN loading retained;
no monotonic "higher loading is better" rule

==================================================
C. REQUIRED BATCH3 COUNTS
==================================================

Programmatically verify:

BATCH3_SELECTED_WORKING_ROWS = 10
BATCH3_ATOMIC_OBJECTS = 12

USER_DIRECT_OBJECTS = 4
GPT_DELEGATED_BY_USER_OBJECTS = 8

BATCH3_VERIFIED = 11
BATCH3_HOLD = 1
BATCH3_NARROWING_REQUIRED = 0
BATCH3_REJECTED = 0

The sole Batch3 HOLD must be:

S2E-B3-05

==================================================
D. MATERIALIZE BATCH3 LEDGER
==================================================

Create:

stage2e_batch3_verification_objects_final_12_v1.tsv

At minimum include:

verification_object_id
working_candidate_reference
source_reference
candidate_type
factor
outcome
support_polarity_or_statement_type
final_verdict
adjudication_authority
comparison_support_type
result_direction
causal_isolation
experimental_unit_or_system_scope
critical_boundary
allowed_conclusion
forbidden_extrapolation
semantic_key_for_coverage
provenance_note

Do not invent unknown historical verbatim text.

Set provenance as appropriate:
GPT_RECONSTRUCTED_OR_REVIEWED_SEMANTIC_BINDING
NOT_HISTORICAL_VERBATIM

==================================================
E. CREATE 45-OBJECT STAGE2E LEDGER
==================================================

Create a NEW merged ledger:

stage2e_verification_objects_final_45_post_batch3_v1.tsv

It must contain:

existing 33 objects
+
Batch3 12 objects
=
45 unique verification_object_ids

Required counts:

TOTAL_OBJECTS = 45
VERIFIED = 39
HOLD = 6
NARROWING_REQUIRED = 0
REJECTED = 0

Do NOT rewrite the semantic content of the previous 33 objects.

Preserve their existing verdict provenance.

Do not relabel prior objects as GPT delegated.

==================================================
F. RECOMPUTE 87-ROW COVERAGE
==================================================

Using the same frozen coverage contract:

coverage_status =
COVERED
PARTIALLY_COVERED
NOT_COVERED
UNCERTAIN

mapping_relation =
ONE_TO_ONE
ONE_OBJECT_TO_MULTI_ROW
MULTI_OBJECT_TO_ONE_ROW
MANY_TO_MANY
UNMAPPED

Rules:

COVERED requires compatible:
source/context
factor
outcome
polarity/statement type
critical method boundary

HOLD is a completed verification attempt:
HOLD != NOT_COVERED
HOLD != REJECTED

Do not loosen previous mapping standards.

Special expected updates:

SRCREC-011:
PARTIALLY_COVERED -> COVERED

SRCREC-013:
NOT_COVERED -> COVERED

SRCREC-014:
NOT_COVERED -> COVERED

SRCREC-044:
NOT_COVERED -> COVERED

SRCREC-062:
NOT_COVERED -> COVERED
because exact HOLD verification attempt exists;
preserve HOLD status and system confounding

SRCREC-028:
NOT_COVERED -> COVERED
through TWO atomic objects:
S2E-B3-07A
S2E-B3-07B
mapping_relation should reflect multi-object-to-one-row if schema is row-centric

SRCREC-031:
NOT_COVERED -> COVERED

SRCREC-023:
NOT_COVERED -> COVERED
through TWO atomic objects:
S2E-B3-06A
S2E-B3-06B

SRCREC-070:
NOT_COVERED -> COVERED

SRCREC-082:
NOT_COVERED -> COVERED

Do not alter unrelated rows.

Expected aggregate coverage, subject to programmatic confirmation:

COVERED = 38
PARTIALLY_COVERED = 6
NOT_COVERED = 43
UNCERTAIN = 0

38+6+43=87

If recomputation produces different counts:
DO NOT force expected counts.
Report exact discrepancy and fail closed if semantic/mapping cause is unresolved.

==================================================
G. REVERSE MAP + TYPE SUMMARY
==================================================

Create new:

stage2e_verification_object_reverse_map_post_batch3_v1.tsv

Exactly 45 object rows.

Also create:

stage2e_candidate_type_coverage_summary_post_batch3_v1.tsv

All counts must derive programmatically from the new 87-row ledger.

==================================================
H. STAGE2E CLOSURE ASSESSMENT
==================================================

Create:

stage2e_batch3_result_materialization_and_final_coverage_reconciliation_v1.md

This report must distinguish:

1. factual ledger reconciliation;
2. remaining structural gaps;
3. closure recommendation.

Do NOT use raw NOT_COVERED count alone to justify Batch4.

For the remaining NOT_COVERED/PARTIAL rows, summarize by:

candidate_type
domain
source family
redundancy
structural novelty
likely publication relevance

Classify remaining gaps only as:

STRUCTURALLY_NECESSARY
USEFUL_BUT_REDUNDANT
LOW_PRIORITY_SUPPLEMENT
DEFER_METHOD_MODEL
ADJACENT_OR_OUT_OF_SCOPE

Batch4 is allowed to be recommended ONLY if at least one
STRUCTURALLY_NECESSARY gap remains that is not already represented
by the 45-object verification ledger.

Otherwise recommend:

STAGE2E_EVIDENCE_VERIFICATION_SUFFICIENT_FOR_CURRENT_RESEARCH_SCOPE

Do NOT itself start Batch4.

==================================================
I. REQUIRED OUTPUT FILES
==================================================

Create only:

1.
stage2e_batch3_verification_objects_final_12_v1.tsv

2.
stage2e_verification_objects_final_45_post_batch3_v1.tsv

3.
stage2e_working_candidate_coverage_ledger_post_batch3_v1.tsv

4.
stage2e_verification_object_reverse_map_post_batch3_v1.tsv

5.
stage2e_candidate_type_coverage_summary_post_batch3_v1.tsv

6.
stage2e_batch3_result_materialization_and_final_coverage_reconciliation_v1.md

Use directory:

results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/

FILES_MODIFIED must remain NONE.

==================================================
J. FAIL-CLOSED CONDITIONS
==================================================

Stop with FAILED_CLOSED if:

- working baseline !=87
- existing object ledger !=33
- existing verdict count !=28 VERIFIED +5 HOLD
- Batch3 atomic count !=12
- Batch3 verdict count !=11 VERIFIED +1 HOLD
- total merged object ledger !=45
- merged verdict count !=39 VERIFIED +6 HOLD
- any existing object content/verdict is silently changed
- any Batch3 frozen verdict is changed
- 07A/07B are merged
- 06A/06B are merged
- B3-05 HOLD becomes VERIFIED
- HOLD is treated as NOT_COVERED
- coverage counts cannot be programmatically reconciled
- academic re-interpretation is required
- new PDF/literature judgment is required

==================================================
K. STRICTLY FORBIDDEN
==================================================

NO web search
NO new PDF adjudication
NO new claim extraction
NO changing academic verdicts
NO Batch4 execution
NO formal source_id
NO formal claim_id
NO evidence admission
NO KB construction
NO path construction
NO direction scoring
NO shrimp-vs-RAS final choice
NO model selection
NO LightRAG/API/experiment

==================================================
L. STOP CONDITION
==================================================

After creating the six files and completing static validation:

STOP.

Do not enter the recommended next stage automatically.

Final terminal summary must report:

BATCH3_SELECTED_WORKING_ROWS =
BATCH3_ATOMIC_OBJECTS =
BATCH3_VERIFIED =
BATCH3_HOLD =
USER_DIRECT_OBJECTS =
GPT_DELEGATED_BY_USER_OBJECTS =

STAGE2E_TOTAL_OBJECTS =
STAGE2E_VERIFIED =
STAGE2E_HOLD =

POST_BATCH3_COVERED =
POST_BATCH3_PARTIALLY_COVERED =
POST_BATCH3_NOT_COVERED =
POST_BATCH3_UNCERTAIN =

STRUCTURALLY_NECESSARY_GAPS =
BATCH4_RECOMMENDED =

FILES_CREATED =
FILES_MODIFIED =
MATERIALIZATION_STATUS =
NEXT_READINESS =

完成后立即停止。