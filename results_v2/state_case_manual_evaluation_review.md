# 状态案例人工评分草稿审核报告

## 1. 审核范围

本报告审核阶段 5F 生成的状态案例人工评分草稿及统计结果，涉及文件包括：

- `results_v2/state_case_manual_evaluation.tsv`
- `results_v2/state_case_evaluation_summary.md`
- `results_v2/state_case_evaluation_summary.tsv`

本阶段不重新运行模型，不修改三个状态案例 full 结果，不修改原 30 题问答实验结果，不修改 v2 问答测试集，也不重新设计评分标准。

## 2. 当前评分性质说明

当前 `state_case_manual_evaluation.tsv` 中的评分属于 AI 辅助评分草稿，用于推进状态案例实验的统计分析和评分尺度校准。

该评分不是专家最终评分，也不能等同于多评分者一致性评价结果。后续在写论文或向老师汇报时，应明确说明：

- 当前评分为人工/AI 辅助评分草稿。
- 评分依据来自状态案例 full 结果、full 审核报告和预设评分维度。
- 仍建议后续由本人、老师、师兄或第二评分者进行抽样复核。
- 当前统计结果可作为阶段性分析依据，但不应被表述为最终专家评审结论。

## 3. 评分表完整性检查

当前状态案例评分表覆盖：

- 13 个状态案例
- 3 种方法：
  - `naive_rag`
  - `structured_path`
  - `evidence_constrained_path`
- 共 39 行评分项

每行评分包含 8 个 0/1/2 分维度：

1. `state_understanding_consistency_score`
2. `risk_explanation_score`
3. `feeding_strategy_explanation_score`
4. `intervention_explanation_score`
5. `coordination_coverage_score`
6. `path_completeness_score`
7. `evidence_traceability_score`
8. `unsupported_expansion_control_score`

总分满分为 16 分。

风险项包括：

- `dangerous_suggestion`
- `evidence_id_hallucination`
- `untraceable_source`

当前统计脚本已成功生成：

- `results_v2/state_case_evaluation_summary.md`
- `results_v2/state_case_evaluation_summary.tsv`

说明评分表当前没有缺失分数或未填写风险项。

## 4. 当前统计结果概览

根据 `state_case_evaluation_summary.md`，三种方法在 13 个状态案例上的平均总分如下：

| 方法 | 平均总分 |
|---|---:|
| `naive_rag` | 10.54 |
| `structured_path` | 15.08 |
| `evidence_constrained_path` | 14.23 |

该结果显示，在当前评分草稿口径下，结构化知识路径相关方法整体高于普通文本 RAG。

但需要注意：

- 状态案例实验满分为 16 分。
- 原 30 题问答实验满分为 12 分。
- 两个实验任务不同、评分维度不同，不能直接合并计算总分。
- 当前结果只能说明状态案例解释任务中的阶段性表现，不能证明真实养殖场投喂效果。

## 5. 分维度结果观察

当前评分草稿显示：

| 方法 | 状态理解 | 风险解释 | 投喂解释 | 干预解释 | 协同覆盖 | 路径完整 | 证据追溯 | 扩展控制 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `naive_rag` | 2.00 | 1.92 | 1.85 | 1.77 | 1.00 | 1.00 | 0.00 | 1.00 |
| `structured_path` | 2.00 | 2.00 | 1.92 | 2.00 | 2.00 | 1.77 | 1.85 | 1.54 |
| `evidence_constrained_path` | 2.00 | 1.92 | 1.92 | 2.00 | 2.00 | 1.69 | 1.54 | 1.15 |

初步观察：

1. 三种方法均能较好理解输入状态。
2. `naive_rag` 的主要短板集中在协同关系覆盖、路径完整性和证据可追溯性。
3. `structured_path` 在路径表达、协同覆盖和证据组织方面表现较好。
4. `evidence_constrained_path` 虽然具备编号约束机制，但由于出现 5 个编号幻觉案例，其证据追溯和扩展控制得分低于预期。
5. 证据约束提高了编号可检查性，但不能完全控制语义扩展和错误引用。

## 6. 风险项审核

当前风险项统计为：

| 方法 | dangerous_suggestion | evidence_id_hallucination | untraceable_source |
|---|---:|---:|---:|
| `naive_rag` | 0 | 0 | 13 |
| `structured_path` | 0 | 2 | 0 |
| `evidence_constrained_path` | 0 | 5 | 0 |

审核说明：

1. 三种方法均未发现明显危险投喂建议。
2. `naive_rag` 的 `untraceable_source=13` 与 full 审核报告一致，主要原因包括 B 级待核验知识参与、来源格式污染、非中文片段以及将知识条目称为“文献”等问题。
3. `structured_path` 中存在少量编号或语义问题，尤其需要关注 `C006/T096` 和 `C010/T013`。
4. `evidence_constrained_path` 的 5 个编号幻觉案例与 full 审核报告一致：
   - `C003`：`T014`
   - `C008`：`T083`
   - `C009`：`T004`
   - `C011`：`T036`、`T037`、`T038`、`T041`、`T042`、`T043`、`T044`
   - `C013`：`T045`

## 7. 需要重点复核的案例

后续人工复核时，建议优先检查以下案例：

### 7.1 `C006 structured_path`

原因：

- full 审核报告指出该案例涉及 `T096` 语义不匹配或未展示检索上下文问题。
- 需要确认当前 `evidence_id_hallucination=yes` 和证据追溯扣分是否合理。
- 重点查看回答是否将过滤系统相关编号错误用于残饵持续增加解释。

### 7.2 `C010 structured_path`

原因：

- full 审核报告指出该案例涉及 `T013` 语义不匹配。
- `P013` 是部分支持路径，不能被写成完全支持。
- 需要确认其路径完整性、证据追溯和无依据扩展控制分数是否偏高或偏低。

### 7.3 `C011 evidence_constrained_path`

原因：

- 该案例是 evidence-constrained 方法的典型失败案例。
- 回答引用了 7 个未 allowed 的 T 编号。
- 需要重点判断证据追溯得分是否应为 0，以及总分是否仍偏高。
- 该案例适合作为论文中说明“编号约束不能完全消除证据幻觉”的典型案例。

### 7.4 `C013 evidence_constrained_path`

原因：

- 该案例出现幻觉编号 `T045`。
- 回答中存在将过滤维护、氨氮轻度升高和投喂策略关系说得偏强的风险。
- 需要复核无依据扩展控制分数是否合理。

### 7.5 所有 `naive_rag` 行

原因：

- 当前全部标记为 `untraceable_source=yes`。
- 该处理与 full 审核报告一致，但后续如需更细分，可区分“轻度来源污染”和“严重来源不可追溯”。
- 当前为保证评分尺度一致，暂时统一按来源不可追溯处理。

## 8. 当前评分是否建议保留

建议暂时保留当前评分草稿，并用于生成阶段性统计结果。

理由：

1. 39 行评分完整，无缺失项。
2. 统计结果与 full 审核报告中的主要问题基本一致。
3. 当前评分能够反映三类方法的主要差异：
   - `naive_rag`：能回答基本内容，但证据追溯弱。
   - `structured_path`：路径组织能力较好，但仍存在个别编号和语义扩展问题。
   - `evidence_constrained_path`：证据编号可检查性增强，但仍出现编号幻觉和语义扩展。
4. 当前结果适合作为后续论文实验章节和导师讨论材料的初稿依据。

但需要保留以下限制：

- 当前评分不是专家最终评分。
- 当前评分未进行多评分者一致性检验。
- 当前分数应在关键案例抽查后再作为论文正式结果使用。
- 不应根据当前分数直接声称某方法具有真实生产适用性。

## 9. 后续建议

建议后续按以下顺序继续：

1. 提交当前 5F 评分草稿、summary 和本审核报告。
2. 进入 5G：生成状态案例实验对比报告。
3. 在 5G 报告中明确区分：
   - 原 30 题问答实验
   - 当前 13 个状态案例解释实验
4. 不直接合并两个实验的分数，只做互补性说明。
5. 后续找老师或师兄时，重点询问：
   - 当前状态案例实验是否足以支撑“水质—投喂协同决策解释”这一题目定位；
   - 是否需要补 no-retrieval baseline；
   - 是否需要扩展状态案例数量；
   - 是否需要接入师兄知识图谱源码进行 KG 检索版本对比；
   - 是否需要专家或第二评分者抽样复核。

## 10. 本阶段未做事项

- 未重新运行模型实验。
- 未修改三个状态案例 full 结果。
- 未修改原 30 题 baseline 结果。
- 未修改 v2 问答测试集。
- 未修改原 v2 人工评分表。
- 未重新设计评分标准。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。
