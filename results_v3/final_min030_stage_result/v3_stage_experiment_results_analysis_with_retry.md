# 阶段性实验结果与分析

## 1. 实验目的与范围

为验证结构化知识增强和证据约束机制在水产养殖水质—投喂协同解释任务中的作用，本阶段基于 v3 calibration 问题集开展了小样本对比实验。实验对象为 `QV3_001` 至 `QV3_005` 共 5 个问题，覆盖低溶氧保守投喂、氨氮升高与残饵来源、亚硝酸盐风险、低温摄食下降与残饵边界、增氧后少量试投等典型场景。

本阶段实验主要用于方法校准、流程验证和问题暴露，不作为统计显著性验证，也不能外推为真实养殖生产中的自动投喂控制能力证明。

---

## 2. 实验数据与知识源

本阶段使用 v3 问题集、状态案例和结构化知识源，主要包括：

| 文件/数据 | 作用 |
|---|---|
| `aquaculture_questions_v3.tsv` | v3 普通问答问题集 |
| `aquaculture_state_cases_v3.tsv` | v3 状态案例数据 |
| `aquaculture_triples_v3.tsv` | v3 结构化三元组知识 |
| `aquaculture_reasoning_paths_v3.md` | v3 reasoning paths |
| `aquaculture_knowledge_v3_stats.md` | v3 知识统计结果 |
| `v3_knowledge_gap_report.md` | v3 知识缺口与待核验说明 |

v3 知识源覆盖低溶氧与保守投喂、氨氮升高与残饵来源、亚硝酸盐风险、低温摄食下降、增氧后少量试投、pH—温度—氨氮交互、多因素复合胁迫等主题。与临时使用 v2 知识源相比，v3 知识源更直接地覆盖了 v3 calibration 问题。

---

## 3. 对比方法

本阶段主要比较以下方法：

| 方法 | 说明 | 作用 |
|---|---|---|
| no-retrieval | 不提供结构化知识，仅输入问题可见字段 | 观察模型基础解释能力 |
| structured path | 提供检索到的 triples 和 reasoning paths | 引导模型围绕结构化证据组织解释链条 |
| evidence-constrained path | 在 structured path 基础上加入 allowed IDs、missing edges 和编号校验 | 增强证据引用可检查性和边界表达 |

其中，后续重点对比 `structured_path_min030` 与 `evidence_constrained_min030` 两种方法。

---

## 4. 检索优化过程

初始 v3 检索结果中存在 topic 噪声，即部分弱相关 reasoning paths 会进入 prompt，并可能被模型作为依据引用。为减少弱相关证据干扰，本阶段加入 topic rerank 和 `--min-rerank-score` 过滤机制。

经过 `min020`、`min030`、`min020_topk3` 等多组 dry-run 对比，最终选择：

```bash
--min-rerank-score 0.30
```

作为当前 v3 calibration 的推荐配置。

该配置的效果如下：

| sample_id | 原始/较宽设置中的问题 | min030 后变化 |
|---|---|---|
| QV3_003 | 亚硝酸盐问题混入 pH—温度—氨氮、低温、多因素复合胁迫等相邻路径 | 最终集中到 `PV3_003` |
| QV3_004 | 低温残饵问题混入低氧和亚硝酸盐路径 | 保留 `PV3_004` 为主路径，弱相关路径减少 |
| QV3_005 | 增氧后少量试投问题混入低温和 pH—温度—氨氮路径 | 保留 `PV3_005` 与低溶氧补充路径，去除弱相关路径 |

总体来看，topic rerank 与 min030 过滤能够降低弱相关 path 进入 prompt 的概率，提高问题与证据路径之间的匹配度。

---

## 5. 人工评分结果

在 `--min-rerank-score 0.30` 配置下，完成 structured path 与 evidence-constrained path 各 5 个样本的真实调用，并对 10 条回答进行人工评分。评分采用 18 分制，评价维度包括问题相关性、风险解释准确性、投喂策略合理性、干预措施解释、水质—投喂协同覆盖、路径完整性、证据可追溯性、无依据扩展控制和安全边界表达等。

### 5.1 样本级评分结果

| sample_id | structured_path_min030 | evidence_constrained_min030 | 主要观察 |
|---|---:|---:|---|
| QV3_001 | 17 | 18 | evidence 版证据边界表达更完整 |
| QV3_002 | 17 | 17 | 两者表现接近，均有轻微泛化 |
| QV3_003 | 18 | 18 | 亚硝酸盐问题主题集中，边界说明较好 |
| QV3_004 | 16 | 17 | evidence 版对 partial/missing edges 表达更稳 |
| QV3_005 | 17 | 15 | evidence 版出现未 allowed 的 `TV3_010` 编号越界 |

### 5.2 方法平均分

| 方法 | 平均分 |
|---|---:|
| structured_path_min030 | 17.0 |
| evidence_constrained_min030 | 17.0 |

从平均分看，两种方法在当前 5 个 calibration 样本中的总体表现接近，尚不能说明 evidence-constrained 在分数上显著优于 structured path。

---

## 6. 重点样本分析

### 6.1 QV3_003：亚硝酸盐风险

`QV3_003` 是本阶段改善最明显的样本。使用 v2 临时知识源时，该问题容易检索到低氧、残饵或摄食下降等相邻证据。使用 v3 知识源和 min030 过滤后，模型主要围绕 `PV3_003` 生成回答，能够说明亚硝酸盐相关关系仍为待核验候选证据，避免将其写成已验证事实，也未出现“立即暂停投喂”或“大幅减少投喂量”等偏强生产指令。

该结果说明，v3 知识源与 topic 过滤机制能够提升新专题问题的证据匹配度。

### 6.2 QV3_004：低温摄食下降与残饵边界

`QV3_004` 关注低温、摄食下降与少量残饵情况下是否应恢复原投喂量。实验结果显示，模型能够以 `PV3_004` 为主路径，解释低温导致代谢和消化能力下降、摄食积极性减弱以及残饵风险增加的关系，并提示恢复投喂节奏相关边仍需文献或专家核验。

相比早期结果，本轮未出现“硅酸盐”“蒸腾”等明显无关扩展，说明 min030 对 topic 噪声具有一定控制效果。

### 6.3 QV3_005：增氧后少量试投

`QV3_005` 关注增氧后是否可以立即恢复正常投喂。structured-min030 能够说明 `PV3_005` 中的少量试投、观察反馈和 `TV3_041` 待核验关系。evidence-min030 也能说明 `PV3_005` 为 partial，并提示投喂后残留分解加重耗氧压力仍需核验。

但 evidence-min030 在该题中引用了未 allowed 的 `TV3_010`，导致 `evidence_id_hallucination=yes`。这说明，即使 allowed IDs 已经收缩，模型仍可能在生成中越界引用语义相近编号。后续需要增加编号越界检测后的重试或后处理机制。

---

## 7. 阶段性结论

本阶段实验可以得出以下结论：

1. **v3 结构化知识源能够提升问题与证据路径的匹配度。**  
   相比临时使用 v2 知识源，v3 知识源更好地覆盖了亚硝酸盐、低温残饵、增氧后少量试投等 v3 calibration 问题。

2. **topic rerank 与 `min_rerank_score=0.30` 能够减少弱相关路径进入 prompt。**  
   min030 在当前 5 个样本中没有造成 path 为空，同时明显降低了 QV3_003 和 QV3_005 的 topic 噪声。

3. **structured path 与 evidence-constrained path 的总体评分接近。**  
   当前 5 个样本中，两种方法平均分均为 17.0，尚不能说明 evidence-constrained 在平均分上优于 structured path。

4. **evidence-constrained path 的主要价值在于可检查性，而不只是平均分。**  
   它能够记录 allowed IDs、invalid_used_ids 和 evidence_id_hallucination，更容易暴露编号越界和证据引用问题。

5. **编号越界仍是 evidence-constrained 方法的主要风险。**  
   QV3_005 中出现未 allowed 的 `TV3_010`，说明后续需要增加编号越界检测后的重试或后处理机制。

---

## 8. 局限性

当前实验仍存在以下局限：

- 样本量仅为 5 个 calibration 问题，不能作为统计显著结论。
- v3 知识源中仍包含 `verified=needs_review` 的三元组和 `fully_supported=partial` 的 reasoning paths。
- 亚硝酸盐风险、pH—温度—氨氮交互、增氧后少量试投、多因素复合胁迫等主题仍需文献或专家核验。
- evidence-constrained path 虽能检测编号越界，但不能完全阻止模型生成未 allowed 编号。
- 本阶段实验仅用于解释型回答和候选建议生成，不能外推为真实生产中的自动投喂控制能力。

---

## 9. 下一步工作

后续建议按以下顺序推进：

1. **整理最终结果文件夹。**  
   将 min030 阶段性报告、评分表和评分总结单独保存，作为当前 calibration 结果归档。

2. **完善编号越界后处理机制。**  
   当检测到 `invalid_used_ids` 不为空时，自动触发重试或后处理，要求模型删除未 allowed 编号并重新生成证据编号部分。

3. **继续核验 needs_review triples 和 partial paths。**  
   优先核验亚硝酸盐、pH—温度—氨氮交互、增氧后少量试投和多因素复合胁迫相关知识。

4. **在评分流程稳定后扩大样本。**  
   后续可扩展到更多 calibration 样本，但不建议在编号越界机制修复前直接扩大 full 实验。

5. **形成论文实验小节。**  
   当前结果可作为“calibration 小样本实验结果与分析”的基础内容，用于说明 v3 知识源、topic rerank、min030 过滤和 evidence-constrained 机制的阶段性作用。

---

## 10. 编号越界后处理机制补充验证

在原始 min030 evidence-constrained 小样本实验中，QV3_005 曾出现未 allowed 的 `TV3_010` 编号引用，导致 `evidence_id_hallucination=yes`。该现象说明，即使 prompt 中提供 allowed IDs，模型仍可能在生成阶段引用语义相近但未授权的证据编号。因此，本阶段在 `run_evidence_constrained_path_tests_v3.py` 中增加了可选的编号越界 retry 后处理机制。

新增机制通过 `--retry-on-invalid-ids` 和 `--max-id-retry` 控制。当启用该机制后，脚本会先保存 initial answer，并检测 `answer_used_ids`、`invalid_used_ids` 和 `evidence_id_hallucination`。如果 `invalid_used_ids` 不为空，则构造 retry prompt，要求模型删除所有未 allowed 编号，只保留 allowed IDs 中的证据编号，并重新生成回答。输出文件中同时保存 initial 与 final 的回答和编号校验结果，包括 `retry_attempts` 与 `id_retry_status`。

本次补充验证在 `topic-rerank + min_rerank_score=0.30` 配置下，对 evidence-constrained path 重新进行了 limit=5 真实运行。结果显示，本次真实运行未检测到风险或编号幻觉样本，QV3_005 未复现旧结果中的 `TV3_010` 越界，`final_invalid_used_ids` 为“无”，`final_evidence_id_hallucination` 为 `no`，`id_retry_status` 为 `not_needed`。同时，QV3_005 最终回答仍保留了 `PV3_005` 和 `TV3_041`，并保留了 `TV3_041` 的 needs_review 与证据不足边界。

需要注意的是，本次真实 limit=5 中没有样本实际触发 retry，因此不能说明 retry 机制已经在大量真实越界样本中充分验证。另一个不调用 API 的合成测试中，人为构造首答包含未 allowed 的 `TV3_999`，结果触发 1 次 retry，并最终将 `invalid_used_ids` 修正为空，`id_retry_status` 为 `fixed`。这说明新增 retry 代码路径可工作，但其在更多真实样本中的稳定性仍需后续观察。

因此，当前阶段性结论应更新为：evidence-constrained path 已具备编号越界检测与可选 retry 后处理能力；本次小样本复测未再出现 evidence ID hallucination；但由于真实样本未触发 retry，后续仍需在更多真实越界样本中继续验证该机制的有效性。现阶段不建议将 retry 设置为默认开启，更适合作为 evidence-constrained 实验中的显式可选后处理配置。
