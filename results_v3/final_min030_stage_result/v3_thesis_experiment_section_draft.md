# v3 calibration 小样本实验结果与分析

## 1. 实验目的

本阶段实验旨在验证 LightRAG / 结构化知识增强方法在水产养殖水质—投喂协同解释任务中的阶段性效果，重点考察 v3 结构化知识源、topic rerank 检索优化、structured path 回答方式以及 evidence-constrained 证据约束机制对模型解释质量和证据可检查性的影响。

该实验属于 calibration 小样本实验，主要用于方法校准、流程检查和问题定位，不用于证明统计显著性，也不能外推为真实生产中的自动投喂控制能力。

## 2. 实验数据与知识源

本阶段使用 `QV3_001` 至 `QV3_005` 共 5 个 v3 calibration 问题。问题覆盖低溶氧保守投喂、氨氮升高与残饵来源、亚硝酸盐风险、低温摄食下降与残饵边界、增氧后少量试投等水质—投喂协同场景。

结构化知识源主要包括：

- `aquaculture_triples_v3.tsv`
- `aquaculture_reasoning_paths_v3.md`
- `aquaculture_knowledge_v3_stats.md`
- `v3_knowledge_gap_report.md`

其中，triples 提供水质状态、摄食状态、风险状态和干预建议之间的结构化关系；reasoning paths 用于组织多步解释链条，并记录 supporting triples、fully supported 状态、missing edges 和 verification notes。v3 知识源中保留了 `verified=needs_review` 和 `fully_supported=partial` 信息，这些内容用于标记当前知识边界，而不应简单视为错误。

## 3. 对比方法

本阶段重点比较两种方法：

1. `structured_path_min030`：将检索到的结构化三元组和 reasoning paths 提供给模型，引导模型围绕结构化证据生成解释。
2. `evidence_constrained_min030`：在 structured path 的基础上进一步提供 allowed IDs，并在输出后检测 `answer_used_ids`、`invalid_used_ids` 和 `evidence_id_hallucination`。

两种方法均使用 v3 结构化知识源、topic rerank 和 `min_rerank_score=0.30`。其中，evidence-constrained 方法的设计重点不是直接提高平均分，而是增强证据编号使用、missing edges、partial support 和人工复核边界的可检查性。

## 4. 检索优化设置

早期检索结果显示，部分相邻主题的 reasoning paths 会进入 prompt，从而干扰模型回答。例如，亚硝酸盐问题可能混入低氧或多因素复合胁迫路径，低温残饵问题可能混入亚硝酸盐路径，增氧后少量试投问题也可能混入低温或 pH—温度—氨氮交互路径。

为降低这类 topic 噪声，本阶段加入 topic rerank，并比较不同 `min_rerank_score` 设置。经过 dry-run 对比后，最终采用：

```bash
--min-rerank-score 0.30
```

作为当前 v3 calibration 的推荐配置。当前观察到，该配置能够减少弱相关 path 进入 prompt，并在 `QV3_001` 至 `QV3_005` 中保留主要相关路径，未造成核心路径为空。

## 5. 人工评价指标

本阶段对 10 条回答进行人工评分，包括 structured path 和 evidence-constrained path 各 5 条。评分采用 18 分制，参考 9 个维度，每个维度 0/1/2 分。

评价维度包括：

- 问题相关性
- 风险解释准确性
- 投喂策略合理性
- 干预措施解释
- 水质—投喂协同覆盖
- 路径完整性
- 证据可追溯性
- 无依据扩展控制
- 安全边界表达

该评分属于 calibration 阶段的人工辅助粗评，可用于小样本分析，但不等同于专家正式评价。

## 6. 小样本实验结果

样本级评分结果如下：

| sample_id | structured_path_min030 | evidence_constrained_min030 | 主要观察 |
|---|---:|---:|---|
| QV3_001 | 17 | 18 | evidence 版证据边界表达更完整 |
| QV3_002 | 17 | 17 | 两者表现接近，均有轻微泛化 |
| QV3_003 | 18 | 18 | 亚硝酸盐问题主题集中，边界说明较好 |
| QV3_004 | 16 | 17 | evidence 版对 partial/missing edges 表达更稳 |
| QV3_005 | 17 | 15 | evidence 版原始结果出现未 allowed 的 TV3_010 编号越界 |

方法平均分如下：

| 方法 | 平均分 |
|---|---:|
| structured_path_min030 | 17.0 |
| evidence_constrained_min030 | 17.0 |

小样本结果显示，两种方法的平均分相同。因此，当前不能认为 evidence-constrained 在平均分上优于 structured path，更不能表述为显著优于 structured path。

但是，平均分相同并不代表 evidence-constrained 没有价值。相反，evidence-constrained 的主要作用体现在错误可发现性和证据边界可检查性上。通过 allowed IDs、invalid IDs、evidence_id_hallucination、partial support 和 missing edges 等字段，实验能够更明确地发现模型是否引用了未授权证据编号，以及是否正确保留了结构化知识中的边界信息。

从具体样本看，`QV3_003` 在 v3 知识源和 min030 过滤后能够集中到亚硝酸盐相关路径，减少弱相关主题干扰。`QV3_004` 中，evidence-constrained 版本对 partial support 和 missing edges 的表达更稳定。`QV3_005` 中，evidence-constrained 原始结果虽然能够围绕增氧后少量试投和 `TV3_041` 的待核验关系展开解释，但出现了未 allowed 的 `TV3_010` 编号引用，导致证据可追溯性扣分。

## 7. 编号越界问题与 retry 后处理机制

QV3_005 中的 `TV3_010` 越界是本阶段 evidence-constrained 方法边界的重要发现。该问题说明，即使 prompt 中明确列出 allowed IDs，模型仍可能在生成阶段引用语义相近但未授权的证据编号。因此，单纯依靠 prompt 约束不足以完全避免 evidence ID hallucination。

针对该问题，本阶段为 `run_evidence_constrained_path_tests_v3.py` 增加了可选 retry 后处理机制。新增参数包括：

- `--retry-on-invalid-ids`
- `--max-id-retry`

当启用该机制后，脚本会先保存 initial answer，并检测 `answer_used_ids`、`invalid_used_ids` 和 `evidence_id_hallucination`。如果 `invalid_used_ids` 不为空，则构造 retry prompt，要求模型删除所有未 allowed 编号，只保留 allowed IDs 中的证据编号，并重新生成回答。输出文件中同时保存 initial 与 final 的回答和编号校验结果，包括 `retry_attempts` 与 `id_retry_status`。

在 retry_ids 补充验证中，真实 limit=5 复测未再发现编号幻觉。QV3_005 未复现旧结果中的 `TV3_010` 越界，`final_invalid_used_ids` 为“无”，`final_evidence_id_hallucination` 为 `no`，`id_retry_status` 为 `not_needed`。同时，QV3_005 最终回答仍保留了 `PV3_005` 和 `TV3_041`，并保留了 `TV3_041` 的 needs_review 与证据不足边界。

需要注意的是，本次真实样本中没有实际触发 retry，因此 retry 机制还需要更多真实触发样本验证。另一个不调用 API 的合成测试中，人为构造首答包含未 allowed 的 `TV3_999`，结果触发 1 次 retry，并最终将 `invalid_used_ids` 修正为空，`id_retry_status` 为 `fixed`。这说明 retry 代码路径可工作，但不能证明其已经在大量真实越界样本中充分验证。

## 8. 阶段性结论

阶段性结果表明，v3 结构化知识源提高了 v3 calibration 问题与证据路径的匹配度，尤其是在亚硝酸盐风险、低温摄食下降、增氧后少量试投等主题上，比临时 v2 知识源更适合当前问题集。

当前观察到，topic rerank 与 `min_rerank_score=0.30` 能够减少弱相关 reasoning paths 进入 prompt，并在 5 个 calibration 样本中保留主要相关路径。因此，该设置可作为当前 v3 calibration 阶段的推荐检索过滤配置。

structured path 与 evidence-constrained path 在当前小样本中的平均分相同，均为 17.0。evidence-constrained 的主要贡献不在平均分提升，而在于增强证据使用过程的可检查性，使编号越界、missing edges、partial support 和人工复核边界更容易被发现和记录。

编号越界 retry 后处理机制已经完成接入，并通过 dry-run、真实 limit=5 复测和合成越界测试完成初步验证。但由于真实样本未触发 retry，其在更多真实越界样本中的稳定性仍需后续观察。现阶段更适合将 retry 作为 evidence-constrained 实验中的显式可选后处理配置，而不是默认开启。

## 9. 局限性

本阶段实验仅包含 5 个 calibration 问题，样本量较小，不能作为统计显著性结论。人工评分属于阶段性人工辅助粗评，不代表专家正式评价。

v3 知识源中仍包含 `verified=needs_review` triples 和 `fully_supported=partial` reasoning paths。此类内容反映当前知识源的边界和待核验关系，不应被简单视为错误，也不应被模型写成已验证事实或完整支持路径。

retry_ids 补充验证属于机制接入验证，不是新的方法对比实验。由于真实 limit=5 中没有样本实际触发 retry，当前不能声称 retry 机制已在大量真实越界样本中充分验证。

最后，本阶段实验面向解释型回答和候选建议生成，不能外推为真实生产中的自动投喂控制能力。相关结果不应被解释为可直接输出设备控制参数、药物剂量、具体阈值、换水比例或自动控制逻辑。
