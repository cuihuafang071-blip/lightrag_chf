# LightRAG 水产养殖实验项目导航

更新日期：2026-08-18

当前实验分支：`aquaculture-v2-experiments`

整理原则：保留冻结产物原路径和原字节，不通过搬移、改名或覆盖来美化目录。

## 1. 项目总目标

本项目研究 LightRAG 与结构化证据约束能否改善南美白对虾水质—摄食/投喂问题的回答质量、证据可追溯性和动作安全边界。项目定位是实验性解释系统，不是生产控制系统，不直接控制投喂、增氧、换水或其他设备。

当前正式比较包含三条路径：

- `NR`：不检索（NO_RETRIEVAL）；
- `SP`：结构化路径（STRUCTURED_PATH）；
- `EC`：证据约束 LightRAG（EVIDENCE_CONSTRAINED_LIGHTRAG）。

## 2. 当前阶段结论

正式实验链已经形成：R2 范围冻结、生成模型选择、正式知识库构建、最终方法冻结、三路径执行、稳定性分析、双评分者人工评价、cluster 统计和结果综合均已有对应产物。

正式快照 `aquaculture-formal-three-path-v1.0.0` 已完成独立干净克隆复现。RC3 合约 44/44 通过，正式 KB 双重重建及 cluster 统计输出均与冻结产物逐字节一致；详见 `results_v3/reproducibility_validation/formal_three_path_v1_0_0_reproducibility_validation_report_v1.md`。

当前最接近论文入口的文件是：

1. `results_v3/formal_three_path/formal_three_path_multi_layer_result_synthesis_and_claim_boundary_review_v2.md`：当前综合结论和 claim boundary；
2. `results_v3/formal_three_path/formal_three_path_cluster_statistical_analysis_report_v1.md`：cluster 统计结果；
3. `results_v3/formal_three_path/thesis_results_and_discussion_bounded_draft_v1.md`：论文 Results/Discussion 有界草稿；
4. `results_v3/formal_three_path/formal_three_path_execution_result_v1.json`：93 个正式 cells 的执行权威结果；
5. `results_v3/final_method/final_evidence_constrained_method_dev_smoke_and_freeze_v5.json`：最终方法最新冻结/验证记录。

以上文件仍必须服从其内部声明的版本、适用范围和限制；“存在结果文件”不等于“所有研究假设均已得到支持”。

## 3. 阶段地图

| 阶段 | 主要目录/文件 | 状态 | 用途与注意事项 |
|---|---|---|---|
| v1/v2 原型与小规模闭环 | `results/`、`results_v2/`、`EXPERIMENT_README.md` | 已完成，历史基线 | 用于说明研究演进，不应替代正式 v3 结论 |
| v3 早期扩展与方法迭代 | `results_v3/` 根目录、`final_min030_stage_result/` | 已完成，历史开发证据 | 文件多且版本密集；通过索引阅读，不移动冻结文件 |
| 证据准入与文件治理 | `stage2e_*`、`stage2f_*`、`stage2g_*` | 已形成审计链 | 证明来源、claim、原子证据和下游接口如何衔接 |
| R2 正式范围冻结 | `r2_formal_experiment_scope/` | 已冻结 | 正式问题与证据范围的入口 |
| 生成模型选择 | `generation_model_selection/` | 已完成 | 包含候选比较、评估器修订、108 条冻结比较及最终选择 |
| 正式知识库 | `formal_lightrag_kb/` | 已构建并验证 | 包含 builder、adapter、freeze manifest 和持久化 workspace |
| 最终 EC 方法 | `final_method/` | 已到 v5 冻结记录 | 包含动作语义边界、结构检查和开发 smoke |
| 三路径正式实验 | `formal_three_path/` | 已完成 | 31 题 × 3 路径，共 93/93 cells；另有稳定性与人工评价 |
| 结果综合与论文写作 | `formal_three_path/*synthesis*`、`thesis_*` | 已有有界草稿，仍需论文级收口 | 必须保留小样本、cluster 数量、评分可靠性和外推限制 |
| 干净环境复现 | `reproducibility_validation/` | 已通过 | 验证确定性离线组件；不宣称外部模型未来响应可逐字复现 |

## 4. 根目录使用规则

- 先读本文件，再读 `results_v3/README.md`。
- `EXPERIMENT_README.md` 主要记录 v2 阶段；不是当前正式结果总览。
- `PROJECT_LOG.md` 是长时间线日志；用于追溯，不作为最终结论入口。
- `V3_EXPERIMENT_PLAN.md` 和较早总体计划用于理解历史规划；如与后续冻结文件冲突，以后续正式冻结和综合报告为准。
- 根目录脚本是跨阶段公共执行入口；阶段专用 runner 保留在对应 `results_v3` 子目录。

## 5. Git 上传边界

默认纳入版本控制：

- Python runner、controller、validator；
- Markdown 方案、审计、报告和论文草稿；
- TSV/JSON/JSONL 数据、manifest、评分与正式输出；
- 正式知识库 workspace 中用于复现的结构化文件；
- 人工评分说明和去标识化评分表。

默认仅保留在本机：

- `.env`、API key、base URL 等凭据；
- `.venv`、缓存、日志和操作系统文件；
- `source fulltexts/` 及 `source/*.pdf` 中可能受版权或再分发限制的全文；
- `results_v3` 中由现有文件重复打包生成的 ZIP；
- `rag_storage*` 等本机运行时存储。

`source/` 中的 README 和文本模板可提交。当前两个 source 工作簿带有本机作者元数据，因此默认不公开；正式证据链使用 `results_v3` 中去标识化的 TSV/JSON/manifest 作为可审计材料。

## 6. 提交前检查

1. 确认 `.env`、全文 PDF、缓存和 ZIP 均不在暂存区；
2. 对三个已修改核心脚本运行语法检查和适用的离线测试；
3. 检查正式 manifest 中引用的冻结文件仍存在且未被整理操作修改；
4. 审查 Git 暂存清单与总体体积；
5. 只推送到本人控制的 fork/仓库，不直接推送到 HKUDS 上游仓库；
6. 推送后记录远端、分支和 commit SHA，作为后续论文复现快照。

## 7. 接下来的研究事项

- 将综合报告中的 `SUPPORTED`、`PARTIALLY_SUPPORTED`、`NOT_SUPPORTED` 和 `INCONCLUSIVE_DUE_TO_LIMITATION` 逐项映射到论文表格与段落；
- 对人工评分可靠性、仅 4 个 eligible clusters、稳定性样本规模和统计功效作显式限制说明；
- 对动作安全评估器已发现的误判边界继续保留人工复核，不把结构化自动指标直接解释为生产安全；
- 以已通过的 v1.0.0 复现报告作为论文方法和结果审计附件；
- 若需要扩大结论强度，再规划独立外部数据、专家评价或真实场景验证，而不是继续在现有样本上反复微调。
