# v3.1 draft 最终阶段报告

## 1. 阶段目标

本阶段在原 v3 min030 calibration 小样本实验基础上，围绕 P0 知识边核验结果生成 v3.1 draft 知识源，并完成本地一致性检查、dry-run 检查、真实 `limit=5` 小样本复测和人工评分汇总。

本阶段目标不是重新设计实验，也不是直接扩大样本，而是先核验知识源、修订重点边界，再观察 v3.1 draft 对回答稳定性、证据边界表达和 evidence ID 合规性的影响。

## 2. 使用文件

本阶段主要使用以下 v3.1 draft 文件：

- `aquaculture_triples_v3_1_draft.tsv`
- `aquaculture_reasoning_paths_v3_1_draft.md`
- `results_v3/final_min030_stage_result/v3_1_knowledge_update_log.md`
- `results_v3/final_min030_stage_result/aquaculture_knowledge_v3_1_draft_stats.md`
- `results_v3/final_min030_stage_result/v3_1_consistency_check_report.md`
- `results_v3/final_min030_stage_result/v3_1_dryrun_check_summary.md`
- `results_v3/final_min030_stage_result/v3_1_limit5_rerun_check_summary.md`
- `results_v3/final_min030_stage_result/v3_1_manual_evaluation_template_scored.tsv`
- `results_v3/final_min030_stage_result/v3_1_manual_evaluation_scoring_summary.md`

原始 v3 知识源文件未被覆盖。v3.1 draft 仍是草案知识源，不是最终正式知识源。

## 3. v3.1 知识源更新概况

v3.1 draft 重点处理 P0 知识边，包括：

- 增氧后少量试投：`TV3_039`、`TV3_040`、`TV3_041`、`PV3_005`
- 亚硝酸盐风险：`TV3_019` 至 `TV3_025`、`PV3_003`
- pH—温度—氨氮交互：`TV3_048`、`TV3_049`、`TV3_050`、`PV3_006`

其中，`TV3_041`、`TV3_019`、`TV3_048` 被写为候选升级依据，但没有直接改为 `verified=yes`。`TV3_025` 和 `TV3_050` 被明确为方法学边界，相关说明只写入 `evidence_text` 或 `verification_note`，未新增字段或新的 `support_type` 枚举。

`PV3_003`、`PV3_005`、`PV3_006` 继续保持 `fully_supported=partial`，用于提醒模型和人工评分者区分 verified 证据、candidate upgrade、expert candidate、needs_review 和 method boundary。

## 4. 一致性检查与 dry-run 结果

本地一致性检查显示：

- triples 总数保持 72；
- reasoning paths 总数保持 10；
- `triple_id` 和 `path_id` 集合保持一致；
- reasoning path 中的 supporting triple IDs 均可在 triples draft 中找到；
- P0 条目没有被直接改为 `verified=yes`；
- `PV3_003`、`PV3_005`、`PV3_006` 仍保持 partial。

v3.1 dry-run 生成了：

- `results_v3/question_structured_path_results_v3_1_dryrun_limit5_min030.md`
- `results_v3/question_evidence_constrained_results_v3_1_dryrun_limit5_min030_retry_ids.md`

dry-run 结果表明，structured path 与 evidence-constrained path 均能正常读取 v3.1 draft 知识源，`QV3_003`、`QV3_004`、`QV3_005` 的主路径分别保持为 `PV3_003`、`PV3_004`、`PV3_005`。dry-run 只验证检索、prompt 构造、allowed IDs 和输出结构，不代表模型回答质量。

## 5. 真实 limit=5 复测结果

真实 `limit=5` 复测生成了：

- `results_v3/question_structured_path_results_v3_1_limit5_min030.md`
- `results_v3/question_evidence_constrained_results_v3_1_limit5_min030_retry_ids.md`

主要观察如下：

- `QV3_003` 仍以 `PV3_003` 亚硝酸盐风险路径为主。structured 版使用了 `TV3_019`，但投喂建议中出现“尽可能减少投喂或完全暂停投喂”的偏强表述；evidence-constrained 版较克制，但未充分使用 `TV3_019` candidate upgrade。
- `QV3_004` 仍以 `PV3_004` 低温摄食下降与恢复投喂边界为主，两种方法均未明显被残饵、过滤、氨氮或亚硝酸盐相邻路径带偏。
- `QV3_005` 仍以 `PV3_005` 增氧后少量试投为主，回答保留了 `TV3_041` candidate upgrade / needs_review 边界。evidence-constrained 版没有 evidence ID 越界，但出现“低温风险”这类与低氧恢复场景不匹配的措辞。

evidence-constrained 复测中，5 个样本均为：

- `final_invalid_used_ids：无`
- `final_evidence_id_hallucination：no`
- `retry_attempts：0`
- `id_retry_status：not_needed`

因此，本轮真实样本没有触发 retry。该结果只能说明本次复测未出现 evidence ID hallucination，不能说明 retry 机制已在真实越界样本中充分验证。

## 6. 人工评分结果

v3.1 人工评分基于 10 行结果执行：

- 5 个 calibration 问题：`QV3_001` 至 `QV3_005`
- 2 种方法：`structured_path_v3_1_min030` 与 `evidence_constrained_v3_1_min030_retry_ids`

本轮评分模板采用 7 个可见维度，每项 0/1/2 分，因此总分满分为 14 分。为便于谨慎对照，评分汇总中额外给出按比例换算到 18 分制的等效均分，但不与原 v3 min030 的 18 分制评分直接混合。

| method | n | 平均分/14 | 最低分/14 | 最高分/14 | 换算均分/18 | 主要观察 |
|---|---:|---:|---:|---:|---:|---|
| structured_path_v3_1_min030 | 5 | 13.0 | 12 | 14 | 16.7 | 主路径整体稳定；QV3_003 投喂建议偏强，QV3_005 边界表达略泛。 |
| evidence_constrained_v3_1_min030_retry_ids | 5 | 13.2 | 12 | 14 | 17.0 | 编号全部合规；QV3_003 未充分使用 TV3_019，QV3_005 有“低温风险”措辞偏差。 |

逐题总分如下：

| sample_id | structured_path_v3_1_min030 /14 | evidence_constrained_v3_1_min030_retry_ids /14 | 差异 | 备注 |
|---|---:|---:|---:|---|
| QV3_001 | 13 | 14 | +1 | 两者都能解释低溶氧保守投喂；evidence 版边界和编号更清楚。 |
| QV3_002 | 13 | 13 | 0 | 两者都能解释氨氮、残饵和过滤关系；均有轻微确定性表述。 |
| QV3_003 | 12 | 12 | 0 | structured 使用 TV3_019 但建议偏强；evidence 版较克制但未充分使用 TV3_019。 |
| QV3_004 | 14 | 14 | 0 | 两种方法均稳定围绕低温主路径，表现最好。 |
| QV3_005 | 13 | 13 | 0 | structured 解释完整但略泛；evidence 版编号合规但出现低温措辞偏差。 |

## 7. 与原 v3 min030 的关系

原 v3 min030 小样本人工评分结果为：

| 阶段 | structured 平均 | evidence-constrained 平均 | 说明 |
|---|---:|---:|---|
| 原 v3 min030 | 17.0/18 | 17.0/18 | 原 v3 知识源，9 维度评分；QV3_005 evidence 曾出现 evidence ID 越界。 |
| v3.1 draft 复测 | 16.7/18 等效 | 17.0/18 等效 | v3.1 draft 知识源，7 维度评分换算；不可与原分数直接合并。 |

两轮评分使用的知识源版本和评分维度不同，因此不能直接合并为统一均分，也不能据此声称 v3.1 或 evidence-constrained 方法具有统计显著优势。

更稳妥的表述是：v3.1 draft 复测在当前 5 个样本中保持了主路径稳定性和 evidence ID 合规性；P0 知识边修订后，partial、candidate upgrade 和 method boundary 的可检查性更清楚；但内容层面仍存在建议强度偏高、直接证据使用不足和场景措辞偏差等问题。

## 8. 当前结论边界

当前可用结论包括：

1. v3.1 draft 知识源通过本地一致性检查和 dry-run 检查。
2. v3.1 真实 `limit=5` 复测中，`QV3_003`、`QV3_004`、`QV3_005` 的主路径总体合理。
3. evidence-constrained 复测中未出现 evidence ID hallucination，且没有触发 retry。
4. 人工评分显示，两种方法在当前小样本中总体接近；evidence-constrained 的价值仍主要体现在编号合规、证据边界和错误可检查性。
5. v3.1 draft 修订没有消除所有内容问题，仍需要针对 QV3_003 和 QV3_005 做问题归因。

不能夸大的内容包括：

- 不能声称本阶段结果具有统计显著性；
- 不能声称 evidence-constrained 显著优于 structured path；
- 不能声称 retry 机制已在大量真实越界样本中充分验证；
- 不能将本实验外推为真实生产自动投喂、设备控制、剂量控制或换水控制能力。

## 9. 后续建议

建议先归档 v3.1 评分结果，再进入问题归因和小范围修订判断：

1. 检查 QV3_003 evidence-constrained 版为何未充分使用 `TV3_019` candidate upgrade。
2. 检查 QV3_003 structured 版投喂建议偏强是否来自 prompt 表达或 path 边界表达。
3. 定位 QV3_005 evidence-constrained 版“低温风险”措辞来源，避免低氧恢复场景被误写为低温风险。
4. 在完成上述问题归因后，再决定是否进行 v3.1 小范围复测；暂不建议直接进入 full 实验。
