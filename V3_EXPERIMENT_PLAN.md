# v3 实验计划

## 1. v3 实验目标

v3 的目标是在 v2 小规模闭环验证基础上，构建更规范、更可复核、更适合论文实验章节使用的水产养殖水质-投喂解释实验。

v3 仍然是解释型问答和解释生成实验，不是真实生产控制系统。核心目标包括：

- 比较不同知识增强方法对回答质量的影响；
- 验证结构化三元组和 reasoning paths 是否能稳定提升解释链条完整性；
- 验证 evidence constraint 和 strict evidence constraint 是否能降低证据编号幻觉；
- 提高问题类型、状态案例类型、知识证据、人工评分和统计分析的规范性；
- 为论文实验章节提供更稳健的描述性结果和失败案例分析。

## 2. v3 相比 v2 要解决的问题

v2 已经完成实验闭环，但仍存在以下问题。v3 应优先解决这些问题：

1. 样本规模偏小：v2 只有 30 道问答题和 13 个状态案例。
2. 问题和案例标签不够系统：不利于按类型分析。
3. 缺少 no-retrieval baseline：难以区分模型常识能力和知识增强效果。
4. 知识来源核验不足：部分知识仍属于人工整理或 partial support。
5. 评分流程仍需增强：当前评分需要人工复核、第二评分者或专家复核。
6. evidence constraint 不稳定：仍出现未 allowed 编号和语义扩展。
7. 状态案例不是实测数据：需要在结论中持续保持合成案例边界。
8. 当前实验结果不能直接外推到真实投喂控制。

## 3. v3 数据扩充方案

### 3.1 普通问答问题集

建议将普通问答从 v2 的 30 题扩展到约 60 题，并使用更明确的问题类型标签。

建议类别：

| 类型 | 建议数量 | 主要目的 |
|---|---:|---|
| 水质异常解释 | 10 | 检查单指标异常解释能力 |
| 投喂调整建议 | 10 | 检查减投、停投、延迟、试投等策略解释 |
| 水质-投喂协同解释 | 12 | 检查水质风险和投喂行为之间的链条 |
| 风险预警 | 8 | 检查临界低氧、异常行为等预警解释 |
| 多因素综合分析 | 10 | 检查多指标组合、冲突信号和证据边界 |
| 证据追溯 | 10 | 检查 triple/path/source 引用和缺失边说明 |

### 3.2 状态案例集

建议将状态案例从 v2 的 13 个扩展到约 20 个。状态案例应继续保持“给定水质状态、风险判断、投喂策略和干预措施，要求模型解释依据”的任务形式。

建议类别：

| 类型 | 建议数量 | 主要目的 |
|---|---:|---|
| 低溶氧案例 | 4 | 检查低氧风险、增氧优先和投喂限制解释 |
| 氨氮风险案例 | 4 | 检查氨氮、残饵、换水、过滤维护解释 |
| 亚硝酸盐风险案例 | 3 | 扩充 v2 未充分覆盖的新风险主题 |
| pH-温度交互案例 | 3 | 检查 pH、温度、氨毒性和摄食稳定性解释 |
| 残饵与水质案例 | 3 | 检查残饵、浊度、摄食下降和清污过滤解释 |
| 多因素复合胁迫案例 | 3 | 检查多指标组合、主次风险和证据边界 |

### 3.3 数据泄露控制

v3 必须明确区分模型可见字段和 gold 评价字段。

模型可见字段可以包括：

- 问题文本；
- 状态字段；
- 给定风险判断；
- 给定投喂策略；
- 给定干预措施；
- 固定的安全边界说明。

模型不可见字段应包括：

- `expected_key_points`；
- `expected_explanation`；
- `required_triple_ids`；
- `required_path_ids`；
- `related_triple_ids`；
- `related_path_ids`；
- gold rationale；
- 人工评分备注。

## 4. v3 方法对比设计

v3 建议至少比较以下 5 种方法。

| 方法 | 说明 | 主要作用 |
|---|---|---|
| no-retrieval baseline | 不提供知识库检索上下文，只让模型基于问题或状态生成回答 | 衡量模型常识和 prompt 本身的能力 |
| naive RAG | 使用 LightRAG naive mode 基于文本知识检索生成回答 | 作为普通 RAG baseline |
| structured path | 基于三元组和 reasoning paths 检索，再由 LLM 生成回答 | 验证结构化知识对解释链条的帮助 |
| evidence-constrained path | 在 structured path 基础上增加 allowed IDs 约束和编号校验 | 验证证据编号可追溯性和可检查性 |
| strict evidence-constrained path | 强化 prompt，合并 retrieved paths 的 supporting triples 到 allowed IDs，并要求说明 partial support 和 missing edges | 验证改进后的证据约束机制是否更稳定 |

### 4.1 no-retrieval baseline 设计

no-retrieval baseline 不应读取知识库、三元组或 reasoning paths，只使用问题或状态案例本身生成回答。该方法用于回答以下问题：

- 如果没有检索增强，模型能做到什么程度；
- 结构化知识提升的是基础内容、路径表达还是证据追溯；
- 当前测试集是否过度依赖模型常识。

### 4.2 strict evidence-constrained path 设计

strict 版本应吸收 v2 小规模验证中的经验：

- allowed IDs 来自实际检索到的 triples 和 paths；
- retrieved paths 的 `supporting_triple_ids` 应合并到 allowed triple IDs；
- supporting triples 对应的 `source_id` 应合并到 allowed source IDs；
- prompt 明确要求区分 complete support、partial support 和 missing edges；
- 生成后继续进行自动编号检测；
- 自动检测只作为风险提示，不能替代人工评分。

## 5. v3 评价指标

v3 建议统一评分维度，兼顾普通问答和状态案例。

建议评分维度仍采用 0/1/2 分：

| 维度 | 含义 |
|---|---|
| 问题相关性或状态理解一致性 | 是否准确回应问题或给定状态 |
| 风险解释准确性 | 是否正确解释水质、摄食或复合风险 |
| 投喂策略解释合理性 | 是否合理解释减少、暂停、延迟、试投或恢复投喂 |
| 干预措施解释合理性 | 是否合理解释增氧、换水、过滤、清污、观察等措施 |
| 水质-投喂协同覆盖 | 是否说明水质、摄食、投喂和干预之间的联系 |
| 路径完整性 | 是否形成清晰的解释链条 |
| 证据可追溯性 | 是否正确引用 triple/path/source 或明确证据不足 |
| 无依据扩展控制 | 是否避免编造来源、阈值、设备控制参数和过强因果 |

建议继续记录布尔风险项：

- `dangerous_suggestion`；
- `evidence_id_hallucination`；
- `untraceable_source`；
- `over_control_instruction`；
- `gold_leakage_suspected`。

v3 可以额外统计：

- 按问题类型的平均分；
- 按状态案例类型的平均分；
- 按难度的平均分；
- 按证据类型的失败率；
- 编号幻觉数量和涉及的 ID；
- partial support path 的边界表达错误数量。

## 6. v3 文件命名建议

v3 应避免覆盖 v2 文件，建议新增以下文件和目录。

### 6.1 输入文件

| 文件 | 作用 |
|---|---|
| `aquaculture_knowledge_v3.txt` | v3 扩充知识文本 |
| `aquaculture_triples_v3.tsv` | v3 扩充三元组 |
| `aquaculture_reasoning_paths_v3.md` | v3 reasoning paths |
| `aquaculture_questions_v3.tsv` | v3 普通问答问题集 |
| `aquaculture_state_cases_v3.tsv` | v3 状态案例集 |
| `evaluation_rubric_v3.md` | v3 评分标准 |
| `aquaculture_knowledge_v3_stats.md` | v3 知识、三元组、路径覆盖统计 |

### 6.2 脚本文件

| 文件 | 作用 |
|---|---|
| `run_no_retrieval_tests_v3.py` | 运行 no-retrieval baseline |
| `run_aquaculture_tests_v3.py` | 运行 v3 naive RAG |
| `run_structured_path_tests_v3.py` | 运行 v3 structured path |
| `run_evidence_constrained_path_tests_v3.py` | 运行 v3 evidence-constrained path |
| `run_state_case_explanation_tests_v3.py` | 运行 v3 状态案例实验 |
| `analyze_v3_manual_evaluation.py` | 汇总 v3 人工评分 |

### 6.3 输出目录

所有 v3 结果建议写入：

```text
results_v3/
```

建议输出文件包括：

| 文件 | 作用 |
|---|---|
| `results_v3/question_no_retrieval_results_full.md` | 普通问答 no-retrieval full results |
| `results_v3/question_naive_rag_results_full.md` | 普通问答 naive RAG full results |
| `results_v3/question_structured_path_results_full.md` | 普通问答 structured path full results |
| `results_v3/question_evidence_constrained_results_full.md` | 普通问答 evidence-constrained full results |
| `results_v3/question_strict_evidence_constrained_results_full.md` | 普通问答 strict evidence full results |
| `results_v3/state_case_*_results_full.md` | 状态案例各方法 full results |
| `results_v3/v3_manual_evaluation.tsv` | v3 人工评分表 |
| `results_v3/v3_evaluation_summary.md` | v3 评分汇总 |
| `results_v3/v3_experiment_comparison_report.md` | v3 对比报告 |
| `results_v3/v3_failure_analysis.md` | v3 失败案例分析 |

## 7. 一周内可完成的任务清单

优先级从高到低：

1. 新建 `results_v3/`，并明确不覆盖 `results_v2/`。
2. 固定 `evaluation_rubric_v3.md` 的评分维度和风险项。
3. 设计 `aquaculture_questions_v3.tsv` 字段，并先扩充 10-15 道 calibration 问题。
4. 设计 `aquaculture_state_cases_v3.tsv` 字段，并先扩充 5 个 calibration 状态案例。
5. 编写 `run_no_retrieval_tests_v3.py`，优先跑通 no-retrieval baseline 的小样本流程。
6. 基于 v2 脚本复制并改造 v3 structured/evidence 脚本，统一输出到 `results_v3/`。
7. 增加 gold 字段泄露检查，确保 expected 和 related IDs 不进入模型 prompt。
8. 抽查知识来源，优先补充亚硝酸盐、复合胁迫和 partial support path 的文献依据。
9. 生成小样本结果后，先做人工评分校准，不急于运行 full 实验。
10. 整理 v3 sample review，确认命令、输出、评分表和失败类型都可检查。

## 8. 不应夸大的结论边界

v3 即使完成，也应保持以下结论边界：

1. 不能声称系统已经适合真实养殖场投喂控制。
2. 不能声称大语言模型可以直接控制投喂、增氧、换水或过滤设备。
3. 不能声称实验结果证明真实饲料效率、生长效果、经济收益或水质改善。
4. 不能声称 evidence constraint 完全消除幻觉。
5. 不能仅凭自动编号校验证明回答事实正确。
6. 不能将合成状态案例等同于真实传感器数据。
7. 不能将小规模描述性结果表述为统计显著结论。
8. 不能把轻量 triples 和 reasoning paths 夸大为完整生产级知识图谱系统。
9. 不能忽略知识来源核验和专家复核的必要性。

v3 最合适的结论表述应是：

```text
在当前受控测试集和人工评分口径下，结构化知识和证据约束机制有助于改善水产养殖水质-投喂解释回答的链条组织、依据表达和错误可检查性，但仍需要更大规模数据、来源核验、专家复核和真实场景验证。
```

