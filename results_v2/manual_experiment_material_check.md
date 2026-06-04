# v2 实验材料手工盘点记录

## 1. 当前实验阶段判断

当前实验已完成两条主要实验线：

1. 30 题水质—投喂问答解释实验；
2. 13 个水质状态案例解释实验。

两条实验线均包含 naive_rag、structured_path、evidence_constrained_path 三种方法结果，并已经形成对应的人工评分汇总文件。因此，当前阶段不再是 baseline 跑通阶段，而是 v2 收尾和 v3 设计准备阶段。

当前阶段判断：

- v2 已完成实验闭环验证，覆盖知识整理、结构化 triples、reasoning paths、模型结果、人工评分、评分汇总、风险项统计、失败案例分析和机制分析。
- v2 不是最终论文级主实验，当前样本规模、标签体系、知识来源核验和评分流程仍不足以支撑最终投稿级结论。
- v2 的主要价值是验证实验流程可行、确认结构化知识组织有效、暴露证据约束机制的边界，并为 v3 扩充实验提供设计依据。

## 2. 30 题问答实验数字核对

根据 `results_v2/v2_evaluation_summary.md` 和 `results_v2/v2_evaluation_summary.tsv`，30 题问答实验平均总分如下：

| 方法 | 平均总分 | 样本数 |
|---|---:|---:|
| naive_rag | 8.80 | 30 |
| structured_path | 11.43 | 30 |
| evidence_constrained_path | 11.17 | 30 |

风险项统计如下：

| 方法 | dangerous_suggestion | evidence_id_hallucination | untraceable_source |
|---|---:|---:|---:|
| naive_rag | 0 | 0 | 30 |
| structured_path | 0 | 3 | 0 |
| evidence_constrained_path | 0 | 1 | 0 |

核对结论：30 题问答实验中，structured_path 的平均总分最高；evidence_constrained_path 的平均总分略低于 structured_path，但 evidence_id_hallucination 次数更少。因此，严格证据约束的优势应主要表述为降低部分证据编号幻觉风险、增强证据引用约束，而不应表述为整体评分最高。

## 3. 13 个状态案例实验数字核对

根据 `results_v2/state_case_evaluation_summary.md` 和 `results_v2/state_case_evaluation_summary.tsv`，13 个状态案例实验平均总分如下：

| 方法 | 平均总分 | 满分 | 样本数 |
|---|---:|---:|---:|
| naive_rag | 10.54 | 16 | 13 |
| structured_path | 15.08 | 16 | 13 |
| evidence_constrained_path | 14.23 | 16 | 13 |

风险项统计如下：

| 方法 | dangerous_suggestion | evidence_id_hallucination | untraceable_source |
|---|---:|---:|---:|
| naive_rag | 0 | 0 | 13 |
| structured_path | 0 | 2 | 0 |
| evidence_constrained_path | 0 | 5 | 0 |

核对结论：状态案例实验中，structured_path 的平均总分最高；evidence_constrained_path 仍明显高于 naive_rag，但低于 structured_path。同时，evidence_constrained_path 的 evidence_id_hallucination 次数高于 structured_path，说明严格证据约束机制在复杂状态案例下仍存在证据匹配和引用稳定性不足的问题。

## 4. 当前论文结论表述边界

根据现有结果，论文中可以稳妥表述：

1. v2 验证了水质—投喂解释型问答实验闭环可行。
2. 结构化知识组织有助于提升解释完整性、路径组织能力和证据可追溯性。
3. structured_path 在两类实验中的平均总分均最高，说明显式结构化推理路径对解释质量提升明显。
4. evidence_constrained_path 在 30 题问答实验中减少了证据编号幻觉，但在 13 个状态案例实验中未表现出同样趋势，说明证据约束机制的效果受案例复杂度和证据匹配方式影响。
5. 证据约束在部分场景中能够减少证据编号幻觉，并使未 allowed 编号更容易被检测和复核。
6. 当前方法适用于解释型问答验证，可作为论文级扩充实验的阶段性基础。

论文中不宜表述：

1. 严格证据约束方法在所有场景下效果最好。
2. evidence_constrained_path 全面优于 structured_path。
3. 当前方法完全消除了幻觉。
4. 本方法已经实现生产级知识图谱推理。
5. 当前三元组文件等同于完整生产级知识图谱系统。
6. 当前方法可以直接用于真实生产控制。
7. 本系统可以直接控制投喂设备或替代养殖专家。
8. 本实验已经证明方法在真实养殖场景中稳定有效。

## 5. v3 扩充原因

v3 需要在 v2 基础上扩充和规范化，主要原因包括：

1. 样本规模偏小：当前仅包含 30 道问答题和 13 个状态案例，适合流程验证，但不足以作为最终论文级主实验。
2. 问题类型标签不够系统：现有类别能够覆盖初步场景，但还需要更规范的问题类型体系，便于分类型统计。
3. 知识库和三元组统计支撑不足：当前 triples 和 reasoning paths 能支撑方法验证，但仍需扩充知识覆盖、来源核验和结构化统计。
4. 人工评分规范性仍需增强：当前已有人工评分和重点复核，但还不是多评分者、一致性检验或专家最终评分流程。
5. 缺少分类型结果统计：现有结果以总体平均分和风险项为主，v3 应按问题类型、风险类型和证据类型进行更细分析。
6. 证据约束机制在复杂状态案例中效果不稳定：v2 已暴露 prompt 约束、partial support path 表达和 allowed IDs 构建逻辑问题，v3 需要在更大样本上验证改进机制。

## 6. 当前收尾判断

v2 可作为阶段性验证材料保留。后续应正式进入 v3 实验设计与扩充阶段，但 v3 初期仍应遵守以下边界：

- 暂不接 Neo4j；
- 暂不做 Agent；
- 暂不做三路检索；
- 暂不修改 LightRAG 主源码；
- 不覆盖 v2 full 结果和评分表。
