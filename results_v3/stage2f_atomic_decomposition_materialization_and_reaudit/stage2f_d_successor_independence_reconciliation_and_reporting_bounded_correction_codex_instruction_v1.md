你现在执行：

STAGE2F_D_SUCCESSOR_INDEPENDENCE_RECONCILIATION_AND_REPORTING_BOUNDED_CORRECTION_ONLY

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

OUTPUT_DIR:
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/

目标：
基于Stage2F-D v1及GPT独立审查，仅修正Davidson 2017 independence-cluster不一致和summary统计口径，生成完整v2 package。

不得执行新的学术判断、formal admission、KB、模型或实验。

==================================================
1. 只读输入
==================================================

读取但不得修改Stage2F-D v1：

- stage2f_d_parent_supersession_ledger_v1.tsv
- stage2f_d_parent_child_materialization_map_v1.tsv
- stage2f_d_successor_pre_admission_candidate_ledger_v1.tsv
- stage2f_d_successor_pre_admission_readiness_ledger_v1.tsv
- stage2f_d_successor_locator_association_map_v1.tsv
- stage2f_d_successor_reverse_map_v1.tsv
- stage2f_d_successor_pre_admission_blocker_register_v1.tsv
- stage2f_d_materialization_and_successor_reaudit_summary_v1.md

同时只读：
- Stage2F-A v2.1权威架构
- Stage2F-B v2权威包
- Stage2F-C v2权威包
- stage2f_gpt_independent_materialization_and_successor_reaudit_review_v1.md

不得覆盖v1文件。

==================================================
2. 强制修正A：Davidson cluster统一
==================================================

dataset_family_id：

DAVIDSON_2017_NITRATE

当前错误地对应两个cluster：

- carried-forward记录：
  DAVIDSON_2017_NITRATE

- 8条decomposed children：
  INDEPENDENCE_CLUSTER_DAVIDSON_2017_NITRATE

采用carried-forward canonical值：

independence_cluster =
DAVIDSON_2017_NITRATE

只修改以下8条children：

- S2E-B1-15的5条
- S2E-B2-13的3条

要求：

- 不修改dataset_family_id
- 不修改factor/outcome/polarity/support/locator/conclusion/boundary
- 重新计算8条child/pre-admission fingerprints
- 同步更新所有引用这些fingerprints的表
- Davidson family-to-cluster cardinality必须为1

==================================================
3. 强制修正B：summary统计分层
==================================================

summary必须分别报告：

A. DECOMPOSED_CHILD_SCOPE

DECOMPOSED_CHILD_CANDIDATES = 77
DECOMPOSED_CHILD_INFERENTIAL_NULL = 56
DECOMPOSED_CHILD_DATASET_FAMILIES = 8
DECOMPOSED_CHILD_INDEPENDENCE_CLUSTERS = 8
DECOMPOSED_CHILD_COUNT_ELIGIBLE_CLUSTERS = 7

B. CARRIED_FORWARD_SCOPE

CARRIED_FORWARD_CANDIDATES = 27
CARRIED_FORWARD_INFERENTIAL_NULL = 7
CARRIED_FORWARD_DATASET_FAMILIES = 11
CARRIED_FORWARD_INDEPENDENCE_CLUSTERS = 11
CARRIED_FORWARD_COUNT_ELIGIBLE_CLUSTERS = 10

C. ACTIVE_SUCCESSOR_GLOBAL_SCOPE

ACTIVE_SUCCESSOR_CANDIDATES = 104
ACTIVE_SUCCESSOR_INFERENTIAL_NULL = 63
ACTIVE_SUCCESSOR_DATASET_FAMILIES = 18
ACTIVE_SUCCESSOR_INDEPENDENCE_CLUSTERS = 18
ACTIVE_SUCCESSOR_COUNT_ELIGIBLE_CLUSTERS = 16
ACTIVE_SUCCESSOR_UNRESOLVED_DO_NOT_COUNT_CLUSTERS = 2

不得把child-only统计冒充104条active successor总体统计。

继续保留：

- LI_2019_SHARED_LOOP_FLOW = UNRESOLVED_DO_NOT_COUNT
- SEA8_SENEGALESE_SOLE_OPERATIONAL_DATA_FAMILY = UNRESOLVED_DO_NOT_COUNT

==================================================
4. 全表一致性检查
==================================================

修正后必须复核：

- parent supersession rows = 13
- materialized child rows = 77
- successor candidate rows = 104
- readiness rows = 104
- reverse-map rows = 104
- locator associations = 208
- blocker rows = 0
- 每个candidate恰好1个result locator和1个method/boundary locator
- candidate/readiness/reverse-map key集合完全一致
- 104 fingerprints唯一
- 104 readiness仍须逐条静态复核

若没有新问题：

READY_FOR_ADMISSION = 104
BLOCKED_CANDIDATES = 0
AUDIT_STATUS = COMPLETED

若发现其他真实漂移，不得强行维持104 READY，必须FAILED_CLOSED并报告。

==================================================
5. 输出
==================================================

仅创建：

1. stage2f_d_parent_supersession_ledger_v2.tsv
2. stage2f_d_parent_child_materialization_map_v2.tsv
3. stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv
4. stage2f_d_successor_pre_admission_readiness_ledger_v2.tsv
5. stage2f_d_successor_locator_association_map_v2.tsv
6. stage2f_d_successor_reverse_map_v2.tsv
7. stage2f_d_successor_pre_admission_blocker_register_v2.tsv
8. stage2f_d_successor_independence_reconciliation_and_reporting_bounded_correction_summary_v1.md

v2 blocker register在0 blocker时保留表头。

==================================================
6. 严格禁止
==================================================

NO修改v1
NO新增或删除candidate
NO新学术裁决
NO修改claim语义
NO formal SRC/CLM/EVR IDs
NO formal admission
NO KB/path
NO web/download/OCR
NO model/API/LightRAG/experiment
NO Git操作

==================================================
7. 停止点
==================================================

完成8个v2文件和全表一致性检查后立即停止。

ACTUAL_ATOMIC_DECOMPOSITION仍为YES，
但本轮不得再次物化或新增children。

成功状态：

STAGE2F_D_CORRECTION_STATUS =
COMPLETED_PENDING_GPT_FINAL_REVIEW

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_D_FINAL_RECONCILIATION_ONLY

最终仅汇报：

PARENTS_SUPERSEDED =
CHILDREN_MATERIALIZED =
ACTIVE_SUCCESSOR_CANDIDATES =
READY_FOR_ADMISSION =
BLOCKED_CANDIDATES =
DECOMPOSED_CHILD_INFERENTIAL_NULL =
ACTIVE_SUCCESSOR_INFERENTIAL_NULL =
ACTIVE_SUCCESSOR_DATASET_FAMILIES =
ACTIVE_SUCCESSOR_INDEPENDENCE_CLUSTERS =
ACTIVE_SUCCESSOR_COUNT_ELIGIBLE_CLUSTERS =
ACTIVE_SUCCESSOR_UNRESOLVED_CLUSTERS =
DAVIDSON_DATASET_FAMILY_TO_CLUSTER_CARDINALITY =
DAVIDSON_CHILD_FINGERPRINTS_RECOMPUTED =
LOCATOR_ASSOCIATIONS =
FILES_CREATED =
FILES_MODIFIED =
FORMAL_IDS_ASSIGNED =
FORMAL_ADMISSION_PERFORMED =
CORRECTION_STATUS =
NEXT_READINESS =