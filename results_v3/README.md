# results_v3 目录导航

本目录同时保存正式实验资产和方法开发过程中的审计证据。为保护既有 SHA-256、manifest 和路径引用，本次整理不移动、不重命名、不合并冻结文件；本 README 作为统一入口。

## A. 当前正式主链

按阅读和复现顺序：

1. `research_direction_reconciliation/`：研究方向、目标和边界协调；
2. `stage2e_coverage_audit_inputs/`：覆盖审计输入；
3. `stage2f_pre_admission_audit/`、`stage2f_atomicity_decomposition_assessment/`、`stage2f_atomic_decomposition_materialization_and_reaudit/`、`stage2f_formal_evidence_admission/`：证据拆分、审计与正式准入；
4. `stage2g_formal_admitted_evidence_downstream_design/`：正式准入证据的下游设计；
5. `r2_formal_experiment_scope/`：正式问题与证据范围冻结；
6. `generation_model_selection/`：生成模型候选比较、评估器演进和正式选择；
7. `formal_lightrag_kb/`：正式知识库 builder、adapter、freeze manifest 和 workspace；
8. `final_method/`：最终 evidence-constrained 方法的 smoke、结构和语义边界验证；
9. `formal_three_path/`：NR/SP/EC 正式执行、稳定性、人工评分、统计、综合和论文草稿。
10. `reproducibility_validation/`：正式标签的干净克隆、无 API 复现报告和环境冻结清单。

## B. 正式结果入口

| 目的 | 文件 |
|---|---|
| 正式范围 | `r2_formal_experiment_scope/r2_formal_experiment_scope_split_and_freeze_report_v1.md` |
| 生成模型最终选择 | `generation_model_selection/formal_execution_v2/generation_model_formal_comparison_final_unblinded_aggregation_and_model_selection_v1.md` |
| 正式 KB 冻结清单 | `formal_lightrag_kb/formal_lightrag_kb_freeze_manifest_v1.json` |
| 最终方法最新 smoke/freeze | `final_method/final_evidence_constrained_method_dev_smoke_and_freeze_v5.json` |
| 三路径执行结果 | `formal_three_path/formal_three_path_execution_result_v1.json` |
| 自动聚合 | `formal_three_path/formal_three_path_automatic_aggregation_v1.json` |
| 稳定性结果 | `formal_three_path/formal_three_path_stability_result_v1.json` |
| 人工评分描述聚合 | `formal_three_path/formal_three_path_human_scoring_descriptive_aggregation_v1.json` |
| cluster 统计 | `formal_three_path/formal_three_path_cluster_statistical_analysis_report_v1.md` |
| 当前综合报告 | `formal_three_path/formal_three_path_multi_layer_result_synthesis_and_claim_boundary_review_v2.md` |
| 论文有界草稿 | `formal_three_path/thesis_results_and_discussion_bounded_draft_v1.md` |
| 干净环境复现报告 | `reproducibility_validation/formal_three_path_v1_0_0_reproducibility_validation_report_v1.md` |
| 复现环境冻结清单 | `reproducibility_validation/formal_three_path_v1_0_0_environment_freeze.txt` |

## C. 历史与开发审计区

- `final_min030_stage_result/`：v3.3/v3.4、min030、旧 baseline 和阶段收口材料；
- `final_min030_stage_result_backup_20260623_101825/`：历史备份快照；
- `min_exec_v1/`：RC、合规、citation adapter、语义边界和最小执行链的详细审计记录；
- `project_state_reconciliation/`、`formal_experiment_master_plan/`：阶段协调和总计划；
- `stage2f_file_governance/`、`stage2f_formal_admission_design/`、`stage2g_b0_minimal_research_adapter_design/`：文件治理和接口设计材料；
- 本目录根部的大量 `question_*`、`state_case_*` 文件：早期或中期对比结果。

这些材料应保留用于审计和研究演进说明，但不能在未核对版本的情况下替代 B 节正式结果。

## D. 版本判定规则

- 文件名有 `v1`、`v2` 等版本时，不仅按数字大小判断，还要读取文件内的 supersession、authority、freeze 和 limitation 声明；
- `candidate`、`draft`、`plan`、`review`、`provisional` 不自动等于正式结果；
- `formal`、`final`、`freeze` 也不自动代表论文结论，仍需检查输入 identity 和状态字段；
- 任何 manifest 已记录的文件不应被原地修改；修订应新增版本并明确替代关系。

## E. 本地文件与公开仓库边界

- `.DS_Store`、`__pycache__`、`pycache/` 和 ZIP 归档不上传；
- 原始模型响应属于可复现证据，在无凭据泄漏的前提下保留；
- 论文全文不存放在本目录，也不随公开仓库上传；
- 若未来正式产物超过 GitHub 单文件限制，再单独采用 release、对象存储或 Git LFS，不应把整个结果目录无差别迁移到 LFS。

## F. 已知文件名异常

历史产物中存在少量前导空格、文件名内额外空格或 `... 2.md` 形式的文件。这些文件内容并不完全相同，且可能已被旧审计记录引用，因此本次不删除、不改名。它们不是本目录的推荐入口；正式阅读应使用 B 节列出的明确文件。
