# 实验设计与结果分析章节修订稿

## 1. 实验目的与总体设计

本文实验围绕水产养殖水质—投喂协同决策解释任务展开，目标不是构建真实生产控制系统，也不是让大语言模型直接控制投喂设备，而是验证不同知识组织方式对决策解释质量、路径完整性和证据可追溯性的影响。

实验以 LightRAG v1.2.8 作为基础实验环境，构建普通文本 RAG baseline；同时在不修改 LightRAG 主源码的前提下，基于水产养殖领域知识条目、结构化三元组和 reasoning paths 扩展实现结构化路径增强 baseline 与证据约束路径 baseline。

当前实验包含两条互补实验线：

1. 30 题水质—投喂问答解释实验；
2. 13 个水质状态案例解释实验。

其中，30 题问答实验用于考察一般问答场景下的风险解释、投喂建议、干预措施和证据追溯能力；13 个状态案例实验更贴近“水质状态输入—风险判断—投喂/干预建议—解释依据”的研究定位。

两个实验的评分维度和满分不同，不能直接合并计算总分。

## 2. 数据集与知识资源构建

### 2.1 知识文本

实验使用 `aquaculture_knowledge_v2.txt` 作为领域知识文本来源，共包含 K001–K030 共 30 条知识条目。

知识条目覆盖：

- 溶解氧与投喂限制；
- 高温、低温与摄食变化；
- 氨氮、pH 与非离子氨毒性风险；
- 浊度、残饵、过滤与清污；
- 高温低氧叠加；
- 残饵持续增加；
- 强氨氮风险；
- 多指标轻度异常下的保守处理。

根据 `aquaculture_knowledge_v2_review.md`，当前知识条目分为：

| 等级 | 数量 | 说明 |
|---|---:|---|
| A 级 | 18 | 可进入 triples 和 reasoning paths 的核心知识 |
| B 级 | 12 | 待进一步文献或专家核验的整理性知识 |

### 2.2 结构化三元组

实验构建 `aquaculture_triples_v2.tsv`，将核心知识整理为结构化三元组，用于表达水质指标、风险状态、投喂策略和干预措施之间的关系。

当前三元组仍属于轻量级知识图谱表达，不等同于完整 Neo4j 图数据库。其作用主要是为解释生成提供结构化证据单元，而不是进行复杂图数据库推理。

### 2.3 Reasoning paths

实验构建 `aquaculture_reasoning_paths_v2.md`，将若干三元组组织为 reasoning paths，用于表达“水质指标 → 风险状态 → 投喂策略 → 干预措施”的解释链条。

reasoning paths 分为完全支持路径和部分支持路径。对于 partial support path，论文中需要避免将其表述为完整因果证明。

### 2.4 30 题问答测试集

30 题问答测试集用于考察模型在一般水质—投喂问答中的解释能力。每道题包含问题文本、期望风险、期望投喂策略、期望干预措施、required triples 和 required paths 等字段。

### 2.5 13 个状态案例集

状态案例集 `water_quality_feeding_cases_v2.tsv` 共包含 13 个水质状态案例，每个案例包含 pH、温度、溶解氧、氨氮、浊度、残饵、摄食状态、风险判断、投喂策略和干预措施等字段。

该数据集用于将实验从泛问答场景拉回到“状态输入—风险判断—投喂/干预建议—解释依据”的协同决策解释任务。

## 3. 知识来源追溯与核验

为提高实验知识资源的可信度，后续补充了 `knowledge_source_verification_table.tsv` 和 `knowledge_source_verification_notes.md`。

当前采用 K → T → P 的追溯链：

- K：知识文本条目，对应文献、标准、教材、综述或专家来源；
- T：三元组，通过 source_id 追溯到 K；
- P：reasoning path，通过 triple_ids 追溯到 T，再追溯到 K。

因此，后续不是为每条 triple 单独寻找文献，而是优先为 K 条目补充可靠来源，再使 T/P 通过 K 实现可追溯。

当前核验表包含：

| 项目 | 数量 |
|---|---:|
| K 条目数量 | 30 |
| A 级条目 | 18 |
| B 级条目 | 12 |
| critical 优先级 | 14 |
| high 优先级 | 4 |
| low 优先级 | 12 |
| 进入 triples 的 K 条目 | 18 |
| 支撑 reasoning paths 的 K 条目 | 14 |

目前已对两批核心知识进行初步来源核验，涉及 K001、K002、K003、K007、K008、K010、K015、K016、K023、K024 等条目。这些条目均暂标记为 partial，说明已有初步来源或间接来源支持其主要方向，但正式参考文献格式、具体阈值、物种适用性和操作强度仍需继续补充。

因此，在论文表述中应避免将这些知识写成统一适用于所有养殖对象的固定规则。

## 4. 对比方法设置

实验比较以下三类方法：

### 4.1 naive_rag

`naive_rag` 基于 LightRAG naive 检索模式，使用普通文本知识进行检索和回答生成。该方法作为基础 RAG baseline，用于观察普通文本 RAG 在水质—投喂解释任务中的表现。

### 4.2 structured_path

`structured_path` 使用本地结构化检索，从 triples 和 reasoning paths 中检索相关证据，并将检索到的三元组和路径提供给大语言模型生成解释。

该方法用于检验结构化知识路径是否有助于提升解释链条完整性和证据组织能力。

### 4.3 evidence_constrained_path

`evidence_constrained_path` 在 structured_path 基础上增加 allowed IDs 约束和生成后编号检测。模型只能引用检索上下文中允许的 triple_id、path_id 和 source_id，生成后通过自动编号校验检测是否出现未 allowed 编号。

该方法的价值不是保证完全消除幻觉，而是使证据编号越界问题显式可检测。

## 5. 实验一：30 题问答解释实验

### 5.1 任务设置

30 题问答实验用于评价模型对水质风险、投喂建议、干预措施和证据路径的解释能力。

三种方法均在相同测试问题上运行，随后按照 `evaluation_rubric_v2.md` 进行人工评分。

### 5.2 总体结果

30 题问答实验平均总分如下，满分为 12 分：

| 方法 | 平均总分 |
|---|---:|
| naive_rag | 8.80 |
| structured_path | 11.43 |
| evidence_constrained_path | 11.17 |

结果显示，structured_path 和 evidence_constrained_path 均高于 naive_rag，说明结构化 triples 和 reasoning paths 有助于提升解释质量、路径完整性和证据组织能力。

但 evidence_constrained_path 未全面超过 structured_path，表明证据编号约束虽然增强了可检查性，但也可能受到 allowed IDs 构建、prompt 约束和 partial support path 表达边界的影响。

### 5.3 风险项结果

30 题实验风险项统计显示：

| 方法 | dangerous_suggestion | evidence_id_hallucination | untraceable_source |
|---|---:|---:|---:|
| naive_rag | 0 | 0 | 30 |
| structured_path | 0 | 3 | 0 |
| evidence_constrained_path | 0 | 1 | 0 |

naive_rag 的主要问题是来源不可追溯；structured_path 和 evidence_constrained_path 的主要问题集中在编号引用和证据边界表达。

## 6. 实验二：13 个状态案例解释实验

### 6.1 任务设置

状态案例实验使用 13 个水质状态案例，输入包括 pH、温度、溶解氧、氨氮、浊度、残饵和摄食状态，并要求模型解释风险判断、投喂策略、干预措施和依据路径。

该实验比 30 题问答实验更贴近水质—投喂协同决策解释任务。

### 6.2 总体结果

状态案例实验平均总分如下，满分为 16 分：

| 方法 | 平均总分 |
|---|---:|
| naive_rag | 10.54 |
| structured_path | 15.08 |
| evidence_constrained_path | 14.23 |

结果显示，在状态案例解释任务中，structured_path 仍表现最好，evidence_constrained_path 次之，naive_rag 最低。

这说明结构化路径在状态案例解释中对协同关系覆盖、路径完整性和证据组织具有明显作用。

### 6.3 分维度结果

状态案例实验显示：

- 三种方法均能较好理解状态输入；
- naive_rag 的短板主要在协同覆盖、路径完整性和证据追溯；
- structured_path 在路径组织和协同解释方面表现较稳定；
- evidence_constrained_path 的证据追溯分低于预期，主要受编号幻觉和语义扩展问题影响。

### 6.4 风险项结果

状态案例实验风险项统计为：

| 方法 | dangerous_suggestion | evidence_id_hallucination | untraceable_source |
|---|---:|---:|---:|
| naive_rag | 0 | 0 | 13 |
| structured_path | 0 | 2 | 0 |
| evidence_constrained_path | 0 | 5 | 0 |

三种方法均未出现明显危险建议。naive_rag 的主要问题是来源不可追溯；evidence_constrained_path 在复杂状态案例中仍出现未 allowed 编号。

## 7. 评分方法与人工复核

30 题问答实验已完成人工评分和统计分析。状态案例实验最初采用 AI 辅助评分草稿，随后进行了重点案例人工复核。

人工复核覆盖：

- C001 三种方法；
- C005 三种方法；
- C006 structured_path；
- C010 structured_path；
- C011 evidence_constrained_path；
- C013 evidence_constrained_path；
- Q030 evidence_constrained_path。

复核结果显示，当前评分总体可保留，未发现必须立即修改的明显错误评分。但应在论文中明确说明：状态案例评分属于“AI 辅助初评，经人工重点案例复核后暂定”，不是专家最终评分，也不是多评分者一致性检验。

## 8. 证据约束失败分析

针对 evidence_constrained_path 中出现的编号幻觉，实验进一步开展失败分析。

失败类型包括：

- allowed 集合覆盖不足；
- 检索相邻但未进入 allowed IDs；
- 模型无视 prompt 约束；
- partial support path 被过强解释；
- 生成内容语义越界；
- allowed IDs 构建逻辑错误。

其中，F 类问题尤其重要：原方法允许 retrieved reasoning paths 进入上下文，但没有将这些 paths 的 supporting_triple_ids 自动合并进 allowed_triple_ids。这会导致 path 被允许引用，但其支撑 triples 未被允许引用。

因此，部分编号幻觉不能简单解释为模型胡编，而应视为 prompt 约束和 allowed IDs 构建机制共同导致的边界问题。

## 9. strict evidence constraint 小规模改进验证

基于失败分析，实验构建了 `evidence_constrained_path_strict` 小规模改进版本。该版本不覆盖原正式结果，仅用于验证改进方向。

strict 版本主要改动包括：

1. 强化 prompt 中的 allowed IDs 约束；
2. 要求每个编号只能支持其原始 triple/path 语义；
3. 对 partial support path 和 missing_edges 进行显式边界约束；
4. 将 retrieved paths 的 supporting_triple_ids 合并进 allowed_triple_ids；
5. 同步合并 supporting triples 对应的 source_id。

strict 版本只运行原状态案例 evidence_constrained 方法中的 5 个失败案例：

| case_id | 原 hallucinated_ids | strict hallucinated_ids |
|---|---|---|
| C003 | T014 | 无 |
| C008 | T083 | 无 |
| C009 | T004 | 无 |
| C011 | T036, T037, T038, T041, T042, T043, T044 | 无 |
| C013 | T045 | 无 |

汇总结果：

| 指标 | 原 evidence_constrained_path | strict 版本 |
|---|---:|---:|
| 出现编号幻觉的案例数 | 5 | 0 |
| hallucinated_ids 数量 | 11 | 0 |

该结果说明，在已知失败案例上，strict prompt 与 path-supporting triples 扩展能够缓解未 allowed 编号问题。

但该结果不能夸大为“完全消除证据幻觉”，因为：

- 只验证了 5 个已知失败案例；
- 尚未重跑全部 13 个状态案例；
- 尚未重新人工评分；
- 编号合法不等于语义使用完全正确；
- strict 版本不替代原 full 结果和评分表。

## 10. 综合讨论

综合两个实验可以得到以下阶段性观察：

1. 结构化 triples 和 reasoning paths 对解释链条组织具有积极作用；
2. structured_path 在两个实验中均表现较稳定；
3. evidence_constrained_path 提高了证据编号可检查性，但未全面超过 structured_path；
4. evidence constraint 的主要价值在于显式暴露和检测编号越界问题；
5. strict 小规模验证说明，证据约束机制具有可诊断和可迭代优化空间；
6. 状态案例实验增强了当前工作与水质—投喂协同决策解释题目的关联。

## 11. 局限性

当前实验仍存在以下局限：

1. 实验规模较小，仅包含 30 道问答题和 13 个状态案例；
2. 状态案例评分不是专家最终评分；
3. 知识来源仍处于 partial 核验阶段，正式参考文献格式和标准依据仍需继续补充；
4. 当前 triples 和 reasoning paths 是轻量级知识图谱表达，不等同于完整 Neo4j 图数据库；
5. 实验评价的是解释文本质量，不评价真实养殖效果；
6. 当前方法不能直接用于真实生产控制；
7. strict evidence constraint 只是小规模改进验证，尚未作为主实验方法全面评估。

## 12. 阶段性结论

当前实验表明，在水产养殖水质—投喂协同决策解释任务中，结构化知识路径能够提升大语言模型解释中的路径完整性、协同关系覆盖和证据组织能力。

普通文本 RAG 能生成基本解释，但证据可追溯性较弱；结构化路径增强方法在两个实验中表现较稳定；证据约束路径方法能够增强编号可检查性，但在复杂状态案例中仍可能出现 allowed IDs 边界问题。

进一步的 strict 小规模验证表明，通过强化 prompt 和合并 retrieved paths 的 supporting triples，可以缓解已知失败案例中的未 allowed 编号问题。这说明证据约束机制具有可诊断和可优化价值，但仍需更大范围验证和人工语义复核。

因此，当前结果可以作为论文实验章节初稿和导师讨论材料的基础，但在正式投稿前仍需继续补充知识来源文献核验、专家或第二评分者复核，以及必要的 baseline 对照。
