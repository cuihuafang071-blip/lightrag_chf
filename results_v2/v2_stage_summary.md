# v2 实验阶段总结

## 1. v2 阶段目标

v2 阶段目标是验证 LightRAG 水产养殖水质—投喂解释型问答实验闭环是否可行。该阶段关注从知识整理、结构化 triples、reasoning paths、模型结果、人工评分到统计分析的完整流程，而不是形成最终投稿论文的主实验结论。

v2 成功验证的是实验流程和分析框架，不是最终论文级结论。v2 结果应保留为阶段性验证材料，为 v3 扩充实验提供边界、问题清单和方法依据。

## 2. 已完成的实验闭环

v2 已完成两条互补实验线：

1. 30 题水质—投喂问答解释实验；
2. 13 个水质状态案例解释实验。

两条实验线均覆盖 naive_rag、structured_path、evidence_constrained_path 三种方法，并形成 full 结果、人工评分、评分汇总、风险项统计和对比分析。

此外，v2 还完成了 evidence_constrained_path 的失败案例分析、strict evidence constraint 小规模改进验证、证据约束机制分析和论文实验章节阶段性草稿。

## 3. 已形成的核心材料

v2 阶段形成的核心材料包括：

- `aquaculture_knowledge_v2.txt`：水产养殖知识文本；
- `aquaculture_triples_v2.tsv`：水质—投喂结构化三元组；
- `aquaculture_reasoning_paths_v2.md`：结构化 reasoning paths；
- `test_questions_v2.tsv`：30 题问答测试集；
- `water_quality_feeding_cases_v2.tsv`：13 个状态案例集；
- 三种方法的 full 结果文件；
- `results_v2/v2_manual_evaluation.tsv` 和 `results_v2/state_case_manual_evaluation.tsv`；
- `results_v2/v2_evaluation_summary.md` 和 `results_v2/state_case_evaluation_summary.md`；
- `results_v2/evidence_constraint_failure_analysis.md`；
- `results_v2/evidence_constraint_mechanism_analysis.md`；
- `results_v2/paper_experiment_section_revised_after_validation.md`。

这些材料构成 v2 阶段的实验闭环证据，但不等同于最终论文主实验材料。

## 4. 主要实验结果

30 题问答实验满分为 12 分，平均总分为：

| 方法 | 平均总分 | 样本数 |
|---|---:|---:|
| naive_rag | 8.80 | 30 |
| structured_path | 11.43 | 30 |
| evidence_constrained_path | 11.17 | 30 |

13 个状态案例实验满分为 16 分，平均总分为：

| 方法 | 平均总分 | 样本数 |
|---|---:|---:|
| naive_rag | 10.54 | 13 |
| structured_path | 15.08 | 13 |
| evidence_constrained_path | 14.23 | 13 |

两类实验中，structured_path 平均总分均最高。evidence_constrained_path 高于 naive_rag，但未全面超过 structured_path。因此，v2 不应表述为 evidence_constrained_path 整体效果最好。

## 5. v2 阶段验证成功的内容

v2 阶段验证成功的内容包括：

1. 实验闭环可行：从知识文本到 triples、paths、模型结果、人工评分和统计分析的流程能够跑通。
2. 结构化知识组织有效：structured_path 在两类实验中均明显优于 naive_rag。
3. 证据编号机制具有诊断价值：allowed IDs 和生成后编号检测能够暴露未 allowed 编号和证据边界问题。
4. 状态案例实验能够增强任务贴合度：13 个状态案例更接近“状态输入—风险判断—投喂/干预建议—解释依据”的研究定位。
5. 失败分析能够指导后续改进：v2 已识别 prompt 约束、partial support path 表达和 allowed IDs 构建逻辑问题。

## 6. v2 阶段仍存在的不足

v2 阶段仍存在以下不足：

1. 样本规模偏小，仅包含 30 道问答题和 13 个状态案例。
2. 问题类型标签不够系统，尚不适合做稳定的分类型统计。
3. 知识库、三元组和 reasoning paths 的覆盖与统计支撑仍需扩充。
4. 知识来源核验仍处于 partial 阶段，正式参考文献格式和适用边界仍需补充。
5. 状态案例评分虽已重点复核，但仍不是专家最终评分或多评分者一致性检验。
6. evidence_constrained_path 在复杂状态案例中仍存在证据匹配和引用稳定性不足。
7. 当前 triples 和 paths 是轻量结构化知识，不是完整生产级知识图谱系统。

## 7. v2 与 v3 的阶段边界

v2 的定位是实验闭环流程验证成功。v2 结果应保留为阶段性验证材料，不覆盖、不重跑、不重新评分。

v3 的定位是论文级扩充实验。v3 需要在样本规模、问题类型标签、知识库与 triples 统计、人工评分规范和分类型结果统计方面进行系统扩充。

v3 初期仍保持工程边界：

- 暂不接 Neo4j；
- 暂不做 Agent；
- 暂不做三路检索；
- 暂不修改 LightRAG 主源码；
- 不覆盖 v2 full 结果和评分表。

## 8. v3 下一阶段重点

v3 下一阶段重点包括：

1. 设计更系统的问题类型标签和状态案例标签；
2. 扩充问答题和状态案例规模；
3. 扩充和核验知识库、triples 与 reasoning paths；
4. 明确训练外、测试外和人工评分流程边界；
5. 制定更规范的人工评分表和复核流程；
6. 增加按问题类型、风险类型、证据类型的分组统计；
7. 在不覆盖 v2 结果的前提下，验证 strict prompt 和 allowed IDs 生成逻辑改进是否稳定。
