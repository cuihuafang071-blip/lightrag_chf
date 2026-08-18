你现在执行：

STAGE2F_FILE_GOVERNANCE_BOUNDED_COPY_AND_STAGE2F_C_LOCAL_EVIDENCE_INPUT_PREFLIGHT_ONLY

PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

本任务包含两个模块：
A. 13个已批准Stage2F文件的安全复制
B. 13个BLOCKED_ATOMICITY对象的本地证据位置预检

不得执行Stage2F-C学术assessment、实际拆分、admission、KB或实验。

==================================================
一、权威依据
==================================================

只读：

results_v3/stage2f_file_governance/
- stage2f_project_file_inventory_v1.tsv
- stage2f_authoritative_artifact_and_proposed_location_map_v1.tsv
- stage2f_directory_organization_plan_v1.md

Stage2F-B权威输入：

results_v3/stage2f_pre_admission_audit/
- stage2f_pre_admission_readiness_ledger_v2.tsv
- stage2f_pre_admission_source_identity_candidates_v2.tsv
- stage2f_pre_admission_locator_candidates_v2.tsv
- stage2f_pre_admission_reverse_map_v2.tsv
- stage2f_pre_admission_blocker_register_v2.tsv

==================================================
二、模块A：13文件安全复制
==================================================

SOURCE_DIR:
results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/

复制到 results_v3/stage2f_formal_admission_design/：

1. stage2f_architecture_v2_1_support_semantics_normalization_codex_instruction_v1.md
2. stage2f_formal_admission_architecture_codex_instruction_v1.md
3. stage2f_formal_admission_architecture_stage_decision_v1.md
4. stage2f_gpt_independent_architecture_v2_1_final_freeze_review_v1.md
5. stage2f_gpt_independent_architecture_v2_review_v1.md

复制到 results_v3/stage2f_pre_admission_audit/：

6. stage2f_gpt_independent_pre_admission_audit_final_reconciliation_v1.md
7. stage2f_gpt_independent_pre_admission_audit_review_v1.md
8. stage2f_pre_admission_audit_bounded_correction_codex_instruction_v1.md
9. stage2f_pre_admission_audit_bounded_correction_execution_decision_v1.md
10. stage2f_pre_admission_readiness_audit_codex_instruction_v1.md
11. stage2f_pre_admission_readiness_audit_execution_method_decision_v1.md

复制到 results_v3/stage2f_atomicity_decomposition_assessment/：

12. stage2f_atomicity_decomposition_assessment_codex_instruction_v1.md
13. stage2f_atomicity_decomposition_assessment_execution_decision_v1.md

以下文件目标副本已存在，不复制、不覆盖：

stage2f_architecture_bounded_correction_codex_instruction_v1.md

复制规则：

- 原文件全部保留
- 禁止move/delete/rename
- 复制前计算source SHA-256
- 若inventory中有冻结SHA，必须一致
- 使用no-overwrite语义
- 若target不存在，执行复制
- 复制后source和target SHA-256必须完全一致
- 若target已存在且hash相同，记录TARGET_ALREADY_IDENTICAL
- 若target已存在但hash不同，立即FAILED_CLOSED
- 不修改文件内容、时间戳以外的项目语义或Git状态

==================================================
三、模块B：本地证据位置预检
==================================================

固定population exactly 13：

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

依据Stage2F-B source、locator、reverse-map和blocker文件，递归只读搜索：

/Users/cuihuafang/projects/LightRAG

排除：
.git
系统缓存
虚拟环境
第三方依赖
生成式实验输出中与来源无关的缓存副本

查找可能的：

- PDF全文
- 已有TXT/Markdown全文
- HTML全文
- 已有合法文本提取物
- 与标题、DOI、作者、source fingerprint或工作记录明确匹配的文件

允许：
- 读取文件名、路径、大小、SHA-256
- 检查文件是否可打开
- 检查PDF页数或文本可访问性
- 使用已存在的文本提取材料
- 检查冻结result/method locator是否能在本地材料中定位

禁止：
- web/CNKI/Scholar/Crossref
- 下载新文件
- OCR
- 新建学术证据
- 判断child claim能否成立
- 改写Stage2E结论
- 提出atomic decomposition
- 判断NULL、因果或显著性语义

每个parent必须记录：

parent_object_id
source_candidate_reference
source_title_or_fingerprint
frozen_result_locator
frozen_method_locator
local_evidence_path
evidence_file_type
file_exists
file_readable
raw_sha256
matching_basis
result_locator_access_status
method_locator_access_status
input_readiness_status
notes

input_readiness_status只能为：

READY_FOR_STAGE2F_C_REVIEW
PARTIAL_LOCAL_INPUT
MISSING_LOCAL_INPUT
AMBIGUOUS_MULTIPLE_MATCHES

多个parent允许指向同一来源文件，但必须保留各自locator。

==================================================
四、输出
==================================================

仅创建：

results_v3/stage2f_file_governance/
1. stage2f_bounded_copy_execution_ledger_v1.tsv
2. stage2f_c_local_evidence_input_preflight_v1.tsv
3. stage2f_bounded_copy_and_local_evidence_input_preflight_summary_v1.md

复制后的13个目标副本不计入上述报告文件数。

总结必须报告：

- 13项逐项复制状态
- 实际复制数量
- 已存在相同目标数量
- source-target hash核验
- 13个parent输入状态分布
- 找到的唯一来源文件数
- 缺失或歧义对象清单
- 本轮未执行Stage2F-C assessment

==================================================
五、严格禁止
==================================================

NO move
NO delete
NO rename
NO overwrite
NO deduplication
NO Git add/commit/reset/clean
NO Stage2F-C academic assessment
NO proposed child candidates
NO readiness transition
NO formal ID/admission
NO KB/path
NO model/API/LightRAG/experiment

==================================================
六、停止点
==================================================

完成13文件安全复制、13对象本地输入预检和3个报告后立即停止。

成功状态：

COPY_GOVERNANCE_STATUS =
COMPLETED_PENDING_GPT_REVIEW

INPUT_PREFLIGHT_STATUS =
COMPLETED_PENDING_GPT_REVIEW

STAGE2F_C_ASSESSMENT_PERFORMED = NO

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_COPY_AND_INPUT_PREFLIGHT_REVIEW_ONLY

最终仅汇报：

COPY_ITEMS_AUTHORIZED =
FILES_ACTUALLY_COPIED =
TARGETS_ALREADY_IDENTICAL =
COPY_HASH_VERIFICATION_PASS =
COPY_FAILURES =
PARENTS_PREFLIGHTED =
READY_FOR_STAGE2F_C_REVIEW =
PARTIAL_LOCAL_INPUT =
MISSING_LOCAL_INPUT =
AMBIGUOUS_MULTIPLE_MATCHES =
UNIQUE_LOCAL_EVIDENCE_FILES =
REPORT_FILES_CREATED =
EXISTING_FILES_MODIFIED =
FILES_MOVED =
FILES_DELETED =
FILES_RENAMED =
FILES_OVERWRITTEN =
STAGE2F_C_ASSESSMENT_PERFORMED =
COPY_GOVERNANCE_STATUS =
INPUT_PREFLIGHT_STATUS =
NEXT_READINESS =