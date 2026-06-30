# LightRAG 水产养殖水质-投喂解释实验说明

## 1. 项目实验定位

本项目基于 LightRAG 框架开展水产养殖水质-投喂解释实验。当前项目不是完整的智能投喂控制系统，也不用于直接控制投喂设备、增氧设备、换水设备或其他生产设施。

当前实验更准确的定位是：

```text
水质-投喂协同解释 + RAG/结构化知识增强的实验原型
```

实验关注的是大语言模型在水产养殖水质、摄食状态、投喂策略和干预措施之间生成解释性回答的能力，尤其关注：

- 是否能解释水质异常与投喂风险之间的关系；
- 是否能组织“水质指标 -> 风险状态 -> 投喂策略 -> 干预措施”的解释链条；
- 是否能利用知识库、三元组和 reasoning paths 提高依据组织能力；
- 是否能通过 evidence constraint 提升证据编号的可检查性和可追溯性。

因此，当前结果只能用于方法验证、阶段汇报和论文实验设计讨论，不能表述为真实养殖场投喂效果验证。

## 2. v2 实验目标

v2 阶段的主要目标是验证小规模实验闭环是否可行，而不是形成最终论文级结论。

v2 主要验证以下问题：

1. LightRAG naive RAG 是否能基于水产养殖知识文本完成基础问答和解释生成。
2. 结构化三元组和 reasoning paths 是否有助于提升解释链条完整性。
3. evidence-constrained path 是否有助于增强证据编号的可追溯性和可检查性。
4. 状态案例实验是否比普通问答更接近“水质状态 -> 风险判断 -> 投喂/干预解释”的任务形式。
5. 当前评分标准、人工评分表、统计脚本和对比报告是否能够形成完整实验闭环。

v2 的定位是阶段性方法验证。v2 结果应保留，不应被 v3 实验覆盖或重写。

## 3. 输入文件说明

| 文件 | 作用 | 备注 |
|---|---|---|
| `aquaculture_knowledge_v2.txt` | 水产养殖知识文本库 | 作为 LightRAG naive RAG 的主要文本知识来源，也作为三元组构建的上游材料 |
| `aquaculture_triples_v2.tsv` | 水质-投喂结构化三元组 | 包含 `triple_id`、`source_id`、实体、关系、证据文本、验证状态等字段 |
| `aquaculture_reasoning_paths_v2.md` | reasoning paths 文件 | 将多个三元组组织为解释路径，标记是否完全支持和缺失边 |
| `test_questions_v2.tsv` | 30 题问答测试集 | 覆盖 A-F 六类问题，包括 expected 字段和 required IDs，后者仅用于评价 |
| `water_quality_feeding_cases_v2.tsv` | 13 个水质状态案例 | 给定水质/摄食状态、风险判断、投喂策略和干预措施，要求模型解释依据 |
| `evaluation_rubric_v2.md` | v2 评价标准 | 定义问答实验的评分维度、风险项和评分注意事项 |

## 4. 实验脚本说明

| 脚本 | 作用 | 主要输入 | 主要输出 |
|---|---|---|---|
| `run_aquaculture_tests_v2.py` | 运行 30 题 LightRAG naive RAG baseline | `aquaculture_knowledge_v2.txt`、`test_questions_v2.tsv` | naive RAG full results |
| `run_structured_path_tests_v2.py` | 运行结构化三元组/路径检索实验 | `aquaculture_triples_v2.tsv`、`aquaculture_reasoning_paths_v2.md`、`test_questions_v2.tsv` | structured path full results |
| `run_evidence_constrained_path_tests_v2.py` | 运行 evidence-constrained 结构化路径实验 | 同上 | evidence-constrained full results 和自动编号校验 |
| `run_state_case_explanation_tests_v2_strict.py` | 运行状态案例解释实验 | `water_quality_feeding_cases_v2.tsv`、知识文本、三元组、路径 | 状态案例 naive/structured/evidence/strict 结果 |
| `analyze_v2_manual_evaluation.py` | 汇总 30 题人工评分 | `results_v2/v2_manual_evaluation.tsv` | `v2_evaluation_summary.md`、`v2_evaluation_summary.tsv` |
| `analyze_state_case_manual_evaluation.py` | 汇总状态案例人工评分 | `results_v2/state_case_manual_evaluation.tsv` | `state_case_evaluation_summary.md`、`state_case_evaluation_summary.tsv` |

## 5. v2 运行命令

以下命令用于复现实验，但不要在不确认成本和输出路径的情况下直接运行。它们会调用模型 API，并依赖 `.env` 中的模型配置，例如 API key、base URL、LLM 模型名和 embedding 模型名。

注意：不要输出 `.env` 内容，不要把 API key 写入文档或结果文件。

### 5.1 30 题问答实验

```bash
python run_aquaculture_tests_v2.py \
  --clear-storage \
  --output results_v2/aquaculture_naive_v2_results_full.md
```

```bash
python run_structured_path_tests_v2.py \
  --output results_v2/structured_path_v2_results_full.md
```

```bash
python run_evidence_constrained_path_tests_v2.py \
  --output results_v2/evidence_constrained_path_v2_results_full.md
```

### 5.2 13 个状态案例实验

```bash
python run_state_case_explanation_tests_v2_strict.py \
  --method naive_rag \
  --output results_v2/state_case_naive_v2_results_full.md
```

```bash
python run_state_case_explanation_tests_v2_strict.py \
  --method structured_path \
  --output results_v2/state_case_structured_path_v2_results_full.md
```

```bash
python run_state_case_explanation_tests_v2_strict.py \
  --method evidence_constrained_path \
  --output results_v2/state_case_evidence_constrained_path_v2_results_full.md
```

### 5.3 评分统计

```bash
python analyze_v2_manual_evaluation.py
```

```bash
python analyze_state_case_manual_evaluation.py
```

## 6. 输出结果说明

| 文件 | 作用 | 备注 |
|---|---|---|
| `results_v2/aquaculture_naive_v2_results_full.md` | 30 题 naive RAG full results | 使用 LightRAG naive mode |
| `results_v2/structured_path_v2_results_full.md` | 30 题 structured path full results | 记录检索到的三元组和路径 |
| `results_v2/evidence_constrained_path_v2_results_full.md` | 30 题 evidence-constrained full results | 记录 allowed IDs 和自动编号校验 |
| `results_v2/state_case_naive_v2_results_full.md` | 13 个状态案例 naive RAG full results | 基于文本知识检索解释 |
| `results_v2/state_case_structured_path_v2_results_full.md` | 13 个状态案例 structured path full results | 基于三元组和路径解释 |
| `results_v2/state_case_evidence_constrained_path_v2_results_full.md` | 13 个状态案例 evidence-constrained full results | 含 allowed IDs 和编号校验 |
| `results_v2/v2_manual_evaluation.tsv` | 30 题人工评分表 | 90 行，3 种方法 x 30 题 |
| `results_v2/state_case_manual_evaluation.tsv` | 状态案例评分表 | 39 行，3 种方法 x 13 案例 |
| `results_v2/v2_evaluation_summary.md` | 30 题评分汇总 | 包含方法平均分、维度均值、风险项统计 |
| `results_v2/state_case_evaluation_summary.md` | 状态案例评分汇总 | 包含状态案例方法对比和风险项统计 |
| `results_v2/v2_experiment_comparison_report.md` | 30 题实验对比报告 | 用于阶段性分析 |
| `results_v2/state_case_experiment_comparison_report.md` | 状态案例实验对比报告 | 明确标注小规模、合成案例和评分草稿边界 |
| `results_v2/integrated_experiment_summary.md` | 两条实验线整合总结 | 适合用于组会或论文实验章节讨论 |
| `results_v2/v2_stage_summary.md` | v2 阶段收尾总结 | 明确 v2 与 v3 的阶段边界 |

## 7. 当前结果能说明什么

### 7.1 可以明确说明

- v2 已经形成从知识文本、三元组、路径、问题集、模型结果、人工评分到统计汇总的实验闭环。
- LightRAG naive RAG 能完成基础水产养殖问答和解释生成。
- 结构化三元组和 reasoning paths 在当前小规模实验中有助于组织解释链条和证据依据。
- 状态案例实验比普通问答更接近“水质状态 -> 风险判断 -> 投喂/干预解释”的研究任务形式。

### 7.2 只能初步说明

- 结构化知识增强可能提升水质-投喂协同解释质量。
- evidence constraint 可能提升证据编号的可检查性，并帮助定位编号引用错误。
- 当前 prompt 中的安全边界约束对避免明显危险建议有帮助。
- strict evidence constraint 的 allowed IDs 扩展逻辑可能缓解部分编号幻觉。

### 7.3 目前不能说明

- 不能说明当前系统能用于真实养殖场投喂控制。
- 不能说明 RAG 或结构化路径能提升真实生产效果、饲料效率、生长速度或经济收益。
- 不能说明 evidence-constrained path 整体优于 structured path。
- 不能说明模型回答已经经过专家最终确认。
- 不能说明当前知识库覆盖了真实养殖场所有关键水质和投喂场景。

## 8. 当前主要限制

1. 数据规模偏小：30 道问答题和 13 个状态案例只能支持阶段性验证。
2. 状态案例为合成数据：不是实际养殖场传感器数据或生产记录。
3. naive RAG 证据追溯弱：回答可能出现来源格式污染、旧文件名、泛化来源或不可追溯来源。
4. evidence constraint 仍有编号幻觉：allowed IDs 和生成后校验能发现问题，但不能完全消除问题。
5. 人工评分存在主观性：已有 rubric 和 TSV 评分，但仍需要人工复核、第二评分者或专家复核。
6. 知识来源仍需文献核验：部分知识条目和路径边界仍需要文献或专家确认。
7. 当前不是生产控制系统：不接真实传感器，不控制设备，不输出可直接执行的生产指令。
8. 当前结构化知识不是完整生产级知识图谱：未接 Neo4j，未做 Agent，未做三路检索。

## 9. 后续 v3 计划

v3 应新建独立结果目录，避免覆盖 v2 结果。建议方向如下：

1. 新建 `results_v3/`，所有 v3 full results、评分表和汇总报告写入该目录。
2. 扩充普通问答问题集，从 30 题扩展到约 60 题。
3. 扩充状态案例，从 13 个扩展到约 20 个。
4. 增加 no-retrieval baseline，用于区分模型常识回答和知识增强回答。
5. 完善知识来源核验，尤其处理待文献核验知识和 partial support paths。
6. 增加 gold/reference answer 或更明确的 expected explanation，用于人工评分和错误分析，但不得作为模型输入。
7. 强化 evidence constraint，考虑将 retrieved paths 的 supporting triples 合并进 allowed IDs。
8. 完善人工评分流程，增加抽样复核、第二评分者或专家复核记录。

