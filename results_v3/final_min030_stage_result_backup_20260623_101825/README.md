# v3 min030 阶段结果包说明

本文件夹用于归档 LightRAG / 结构化知识增强的大语言模型水产养殖水质—投喂协同解释实验中，v3 calibration 小样本阶段在 `topic-rerank + min_rerank_score=0.30` 配置下形成的阶段性结果、分析文档和编号越界 retry 补充验证材料。

本结果包的主分析文件为：

- `v3_stage_experiment_results_analysis_with_retry.md`

后续写论文、周报或阶段总结时，优先以该 `with_retry` 版本为准。原 `v3_stage_experiment_results_analysis.md` 可以保留作为 retry 补充验证前的阶段分析版本。

## 1. 文件夹内容

当前结果包包含：

- `v3_stage_experiment_results_analysis_with_retry.md`：加入编号越界 retry 补充验证后的最终阶段分析版。
- `retry_id_check/`：保存 retry_ids 补充验证结果，包括 dry-run、真实 limit=5 复测结果和说明文档。
- `README.md`：本文件，作为整个阶段结果包的总说明。

人工评分文件当前保存在 `results_v3/` 根目录：

- `v3_question_manual_evaluation_template_min030_scored.tsv`
- `v3_question_manual_evaluation_template_min030_scored.xlsx`
- `v3_question_manual_evaluation_min030_scoring_summary.md`

这些评分文件对应原 min030 小样本方法对比，不因 retry_ids 补充验证而重新评分。

## 2. 原 min030 对比结果

本阶段在 v3 calibration 问题 `QV3_001` 至 `QV3_005` 上，对比了：

- `structured_path_min030`
- `evidence_constrained_min030`

核心配置为：

- v3 结构化知识源
- topic rerank
- `--min-rerank-score 0.30`
- limit=5 calibration 小样本

阶段性观察包括：

- v3 知识源比临时 v2 知识源更适合 v3 问题。
- topic rerank 与 `min_rerank_score=0.30` 能减少弱相关 reasoning paths 进入 prompt。
- QV3_003 亚硝酸盐问题在 v3 知识源和 min030 过滤后更加集中到相关路径。
- QV3_004、QV3_005 中的 `partial`、`needs_review` 和 missing edges 仍需保留为证据边界，而不应视为错误。

## 3. 人工评分结果

10 条回答的人工评分仍以原 min030 小样本评分表为准，不对 retry_ids 复测结果重新评分。

评分结果摘要：

| 方法 | n | 平均分 | 最低分 | 最高分 | 风险说明 |
|---|---:|---:|---:|---:|---|
| structured_path_min030 | 5 | 17.0 | 16 | 18 | 未标记编号越界风险 |
| evidence_constrained_min030 | 5 | 17.0 | 15 | 18 | QV3_005 出现 `evidence_id_hallucination=yes` |

逐题观察中，`evidence_constrained_min030` 在 QV3_001 和 QV3_004 的证据边界表达更清楚，但在 QV3_005 因引用未 allowed 的 `TV3_010` 被扣分。总体上，两种方法在当前 5 个 calibration 样本中的平均分相同，不能据此声称 evidence-constrained 方法在分数上显著优于 structured path。

## 4. retry_ids 补充验证

`retry_id_check/` 子文件夹保存编号越界 retry 后处理机制的补充验证结果。

新增机制包括：

- `--retry-on-invalid-ids`
- `--max-id-retry`
- initial/final answer 与 ID 校验字段
- `id_retry_status`: `not_enabled` / `not_needed` / `fixed` / `still_invalid`

本次补充验证结果：

- dry-run limit=5 通过。
- 真实 API limit=5 完成。
- `retry_on_invalid_ids：是`
- `max_id_retry：1`
- 检测到风险或编号幻觉的样本数：0
- QV3_005 未复现旧结果中的 `TV3_010` 越界。
- QV3_005 的 `final_invalid_used_ids：无`。
- QV3_005 的 `final_evidence_id_hallucination：no`。
- QV3_005 的 `id_retry_status：not_needed`。
- 真实样本中没有触发 retry。
- 合成测试中人为加入未 allowed 的 `TV3_999` 后，retry 可触发并修复，`id_retry_status=fixed`。

retry_ids 本轮结果应理解为机制补充验证，不是新的方法对比实验。因此暂时不重评 10 行人工评分表，也不将 retry_ids 结果合并为新的方法平均分。

## 5. 当前可用结论

当前可以使用的阶段性结论包括：

1. v3 结构化知识源提升了 v3 calibration 问题与证据路径的匹配度。
2. topic rerank 与 `min_rerank_score=0.30` 在当前小样本中降低了弱相关 path 进入 prompt 的概率。
3. `structured_path_min030` 与 `evidence_constrained_min030` 在 5 个 calibration 样本上的平均人工评分均为 17.0。
4. evidence-constrained path 的主要价值不体现在平均分提升，而体现在 allowed IDs、invalid IDs、missing edges、partial support 和 evidence ID hallucination 的可检查性。
5. 编号越界 retry 后处理机制已完成接入、dry-run、真实 limit=5 复测和合成越界路径验证。
6. 本次真实 limit=5 没有实际触发 retry，因此 retry 的真实越界修复稳定性仍需后续样本继续观察。

## 6. 不能夸大的内容

后续写作时需要避免以下表述：

- 不要声称本实验具有统计显著性。
- 不要声称 evidence-constrained 方法在平均分上显著优于 structured path。
- 不要把 retry_ids 补充验证写成新的大规模方法对比实验。
- 不要声称 retry 机制已在大量真实越界样本中充分验证。
- 不要把 `needs_review` 或 `partial` path 当作错误；它们是当前知识边界的一部分。
- 不要把本阶段结果外推为真实生产自动投喂、设备控制、剂量控制或换水控制能力。
- 不要输出具体阈值、药物剂量、换水比例、设备启停参数或自动控制逻辑。

## 7. 后续使用建议

后续论文或周报写作建议优先引用：

- `results_v3/final_min030_stage_result/v3_stage_experiment_results_analysis_with_retry.md`
- `results_v3/v3_question_manual_evaluation_min030_scoring_summary.md`
- `results_v3/final_min030_stage_result/retry_id_check/README_retry_ids.md`

当前阶段可以进入“v3 calibration 小样本实验结果与分析”的写作整理。retry 机制建议继续作为 evidence-constrained 的显式可选后处理配置，暂不设为默认开启。
