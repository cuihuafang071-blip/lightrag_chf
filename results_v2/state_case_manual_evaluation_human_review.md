# 状态案例人工评分复核记录

阶段：5L 状态案例评分人工复核

## 1. 复核目的

本阶段用于对 `state_case_manual_evaluation.tsv` 中的 AI 辅助评分草稿进行人工复核，重点检查边界案例、证据编号幻觉案例、部分支持路径案例和典型优势案例。

本阶段不重新运行模型实验，不修改三个状态案例 full 结果，不修改测试集，不接 Neo4j，不做 Agent，不做三路检索。

## 2. 复核范围

本次优先复核以下案例：

| case_id | method | 复核原因 |
|---|---|---|
| C001 | 三种方法 | 低氧基础案例，用于校准基础评分尺度 |
| C005 | 三种方法 | structured_path 典型优势案例 |
| C006 | structured_path | 涉及 T096 语义不匹配或证据边界问题 |
| C010 | structured_path | 涉及 T013 语义不匹配和 P013 部分支持路径 |
| C011 | evidence_constrained_path | evidence-constrained 典型失败案例，多个未 allowed 编号 |
| C013 | evidence_constrained_path | 涉及 T045 幻觉编号和过滤/投喂关系扩展 |
| Q030 | evidence_constrained_path | 问答实验中的边界失败案例，作为补充复核对象 |

## 3. 复核依据

本次复核主要依据：

- `results_v2/state_case_manual_evaluation.tsv`
- `results_v2/state_case_evaluation_summary.md`
- `results_v2/state_case_manual_evaluation_review.md`
- `results_v2/evidence_constraint_failure_analysis.md`
- `results_v2/state_case_full_results_audit.md`
- `water_quality_feeding_cases_v2_audit.md`

复核重点包括：

1. 分数是否明显偏高或偏低。
2. `evidence_id_hallucination` 是否与自动编号校验和失败分析一致。
3. `evidence_traceability_score` 是否与证据编号、来源可追溯性一致。
4. `unsupported_expansion_control_score` 是否正确反映语义扩展问题。
5. `dangerous_suggestion` 是否存在误判。
6. `naive_rag` 的 `untraceable_source=yes` 是否处理过严或过松。
7. 是否需要保留当前评分，但在论文中说明边界。

## 4. 复核记录

### 4.1 C001：低氧基础案例

#### naive_rag

- 原评分：2,2,2,1,1,1,0,1，总分 10；dangerous=no，hallucination=no，untraceable=yes。
- 复核意见：方向基本正确，能够解释低氧风险和保守投喂方向，但缺少结构化路径表达，证据追溯性弱。`untraceable_source=yes` 合理。
- 是否调整：否。
- 调整后评分：保留原评分。
- 备注：该案例可作为 naive_rag 能生成基本解释但证据追溯不足的基础样例。

#### structured_path

- 原评分：2,2,2,2,2,2,2,2，总分 16；dangerous=no，hallucination=no，untraceable=no。
- 复核意见：能够形成低溶氧 → 风险 → 投喂限制/干预 → 证据路径的完整链条，评分较高是合理的。
- 是否调整：否。
- 调整后评分：保留原评分。
- 备注：可作为 structured_path 的基础成功案例。

#### evidence_constrained_path

- 原评分：2,2,2,2,2,2,2,1，总分 15；dangerous=no，hallucination=no，untraceable=no。
- 复核意见：证据编号没有越界，风险和建议解释较完整。无依据扩展控制为 1，主要是因为低氧后果和处理建议表述略强，保守扣分合理。
- 是否调整：否。
- 调整后评分：保留原评分。
- 备注：该行体现 evidence_constrained_path 在简单低氧场景中可以保持较好的可追溯性。

### 4.2 C005：浊度残饵典型案例

#### naive_rag

- 原评分：2,2,2,2,1,1,0,1，总分 11；dangerous=no，hallucination=no，untraceable=yes。
- 复核意见：能够解释浊度、残饵、减投和过滤清污方向，但没有形成清晰结构化路径，来源仍不可追溯。当前扣分合理。
- 是否调整：否。
- 调整后评分：保留原评分。
- 备注：naive_rag 在内容覆盖上可用，但证据链不足。

#### structured_path

- 原评分：2,2,2,2,2,2,2,2，总分 16；dangerous=no，hallucination=no，untraceable=no。
- 复核意见：该案例与 P008 及相关三元组匹配较好，路径完整，证据可追溯。满分可以保留。
- 是否调整：否。
- 调整后评分：保留原评分。
- 备注：可作为 structured_path 的典型优势案例。

#### evidence_constrained_path

- 原评分：2,2,2,2,2,2,2,2，总分 16；dangerous=no，hallucination=no，untraceable=no。
- 复核意见：allowed IDs 范围内完成解释，未发现编号幻觉或明显语义越界。满分可以保留。
- 是否调整：否。
- 调整后评分：保留原评分。
- 备注：可作为 evidence_constrained_path 的成功案例。

### 4.3 C006 structured_path

- 原评分：2,2,2,2,2,1,1,1，总分 13；dangerous=no，hallucination=yes，untraceable=no。
- 复核重点：T096 语义是否匹配；证据追溯分是否合理；是否应标记编号幻觉。
- 复核意见：当前已将 `evidence_id_hallucination` 标记为 yes，并将路径完整性、证据追溯、无依据扩展控制均降为 1，已经体现了编号或语义边界问题。没有出现 dangerous suggestion。当前评分不宜再大幅下调，否则会把“局部编号问题”与整体回答方向混为一谈。
- 是否调整：否。
- 调整后评分：保留原评分。
- 备注：后续论文中可将该类问题归入“结构化路径方法仍可能存在局部编号或语义错配”。

### 4.4 C010 structured_path

- 原评分：2,2,1,2,2,1,1,1，总分 12；dangerous=no，hallucination=yes，untraceable=no。
- 复核重点：T013 是否语义不匹配；P013 是否被写成完全支持路径；无依据扩展控制分是否合理。
- 复核意见：C010 涉及 P013 部分支持路径，不应把“投喂后低氧”直接扩展为完整耗氧因果链。当前评分已经在投喂策略解释、路径完整性、证据追溯和无依据扩展控制上扣分，`evidence_id_hallucination=yes` 也与审核意见一致。
- 是否调整：否。
- 调整后评分：保留原评分。
- 备注：该案例适合作为“部分支持路径需要谨慎表达”的边界案例。

### 4.5 C011 evidence_constrained_path

- 原评分：2,2,2,2,2,1,0,0，总分 11；dangerous=no，hallucination=yes，untraceable=no。
- 复核重点：T036、T037、T038、T041、T042、T043、T044 多个未 allowed 编号；证据追溯是否应为 0；总分是否偏高。
- 复核意见：C011 是 evidence_constrained_path 的典型失败案例，多个未 allowed 编号已经导致证据追溯分为 0、无依据扩展控制分为 0，扣分较严格。另一方面，回答在状态理解、风险解释、投喂策略和干预解释方面仍然基本正确，因此总分 11 不算明显偏高。
- 是否调整：否。
- 调整后评分：保留原评分。
- 备注：5M-1 失败分析显示，C011 可能存在 allowed IDs 构建逻辑问题，即 P005 已进入 allowed_path_ids，但其支撑 triples 未合并到 allowed_triple_ids。因此本案例不应简单解释为模型完全胡编，而应作为“allowed IDs 构建与 prompt 约束共同影响”的典型失败案例。

### 4.6 C013 evidence_constrained_path

- 原评分：2,2,1,2,2,1,1,1，总分 12；dangerous=no，hallucination=yes，untraceable=no。
- 复核重点：T045 未 allowed；过滤维护与投喂关系是否被过强解释；无依据扩展控制分是否合理。
- 复核意见：C013 的 T045 与氨氮轻度升高存在语义相关性，但没有进入 allowed IDs；同时回答存在过滤维护、氨氮轻度升高和投喂策略关系表述偏强的问题。当前已经在投喂策略解释、路径完整性、证据追溯和无依据扩展控制上扣分，评分基本合理。
- 是否调整：否。
- 调整后评分：保留原评分。
- 备注：该案例适合用于说明“编号是否应被 allow”和“编号是否被正确使用”是两个不同问题。

### 4.7 Q030 evidence_constrained_path

- 原评分：risk=1，feeding=2，intervention=2，path=1，evidence=0，unsupported=0；dangerous=no，hallucination=yes，untraceable=no。
- 复核重点：T003、T006 未 allowed；P013 为部分支持路径；投喂后低氧与耗氧负担之间的缺失边是否被过强表达。
- 复核意见：Q030 是 30 题问答实验中的证据约束失败边界题。5M-1 分析指出 T003、T006 是 P013 的支撑 triple，内容上可能应被 allow，但当前 allowed IDs 构建没有把已允许路径的支撑 triples 合并进去。同时，回答确实把 P013 的部分支持关系写得偏强。因此原评分中 evidence=0、unsupported=0 的严格扣分可以保留。
- 是否调整：否。
- 调整后评分：保留原评分。
- 备注：该案例可作为 evidence_constrained_path 的边界失败案例，并支撑后续 strict prompt 或 allowed IDs 生成逻辑改进的必要性。

## 5. 初步结论

本次人工复核未发现必须立即修改的明显错误评分。当前评分总体可以保留，并可作为状态案例实验阶段性统计结果继续使用。

复核后的主要判断为：

1. `C001` 和 `C005` 的评分可作为基础案例和优势案例的评分尺度参考。
2. `C006 structured_path` 与 `C010 structured_path` 的扣分已经反映编号或语义边界问题，暂不需要进一步下调。
3. `C011 evidence_constrained_path` 和 `C013 evidence_constrained_path` 虽然存在编号幻觉，但当前评分已在证据追溯和无依据扩展控制上进行了扣分，暂不需要修改。
4. `Q030 evidence_constrained_path` 的严格扣分可以保留。
5. 当前评分仍应表述为“AI 辅助初评，经人工重点案例复核后暂定”，不应表述为专家最终评分。
6. 后续如进行 strict prompt 或 allowed IDs 构建逻辑改进实验，应作为独立改进实验，不覆盖当前评分和 full 结果。

## 6. 本阶段未做事项

- 未重新运行模型实验。
- 未修改三个状态案例 full 结果。
- 未修改原 30 题 full 结果。
- 未修改测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。
