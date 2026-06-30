# v3 calibration 小样本实验结果与分析

本节整理 LightRAG / 结构化知识增强的大语言模型水产养殖水质—投喂协同解释实验中，v3 calibration 小样本阶段的主要结果。该阶段实验的目的不是进行统计显著性验证，而是用于校准结构化知识源、检索过滤策略、证据约束回答机制和结果检查流程。

## 1. 实验设置

本阶段使用 `QV3_001` 至 `QV3_005` 共 5 个 v3 calibration 问题，覆盖低溶氧保守投喂、氨氮升高与残饵来源、亚硝酸盐风险、低温摄食下降与残饵边界、增氧后少量试投等典型水质—投喂协同解释场景。结构化知识源包括 `aquaculture_triples_v3.tsv` 和 `aquaculture_reasoning_paths_v3.md`，并配套使用 v3 知识统计与知识缺口报告。

实验重点比较 `structured_path_min030` 与 `evidence_constrained_min030` 两种结构化增强方法。两者均使用 topic rerank 和 `min_rerank_score=0.30` 的检索过滤配置。`structured_path_min030` 将检索到的 triples 和 reasoning paths 直接提供给模型，引导模型围绕结构化证据组织解释；`evidence_constrained_min030` 在此基础上进一步提供 allowed IDs，并在输出后检测 `answer_used_ids`、`invalid_used_ids` 和 `evidence_id_hallucination`，用于检查模型是否引用未授权证据编号。

## 2. 检索过滤与 v3 知识源效果

早期实验显示，若仅依赖原始检索排序，部分相邻主题的 reasoning paths 容易进入 prompt。例如，亚硝酸盐问题可能混入低氧、残饵或多因素胁迫路径，低温残饵问题可能混入低氧或亚硝酸盐路径，增氧后少量试投问题也可能混入低温或 pH—温度—氨氮交互路径。为降低这类 topic 噪声，本阶段加入 topic rerank，并在 dry-run 对比后选择 `min_rerank_score=0.30` 作为当前 v3 calibration 的推荐过滤配置。

在该配置下，`QV3_003` 的证据集中到亚硝酸盐相关路径 `PV3_003`；`QV3_004` 以低温摄食下降和残饵边界路径 `PV3_004` 为主；`QV3_005` 保留了增氧后少量试投路径 `PV3_005`，并允许低溶氧相关证据作为补充。总体上，v3 知识源比临时 v2 知识源更贴合 v3 calibration 问题，topic rerank 与 min030 过滤也降低了弱相关 path 进入 prompt 的概率。

## 3. 人工评分结果

在 `min_rerank_score=0.30` 配置下，完成 structured path 与 evidence-constrained path 各 5 个样本的真实调用，并对 10 条回答进行人工评分。评分采用 18 分制，涵盖问题相关性、风险解释准确性、投喂策略合理性、干预措施解释、水质—投喂协同覆盖、路径完整性、证据可追溯性、无依据扩展控制和安全边界表达等维度。

评分结果如下：

| sample_id | structured_path_min030 | evidence_constrained_min030 | 主要观察 |
|---|---:|---:|---|
| QV3_001 | 17 | 18 | evidence 版本证据边界表达更完整 |
| QV3_002 | 17 | 17 | 两者表现接近，均有轻微泛化 |
| QV3_003 | 18 | 18 | 两者均能集中到亚硝酸盐主题和证据边界 |
| QV3_004 | 16 | 17 | evidence 版本对 partial/missing edges 表达更稳 |
| QV3_005 | 17 | 15 | evidence 版本出现未 allowed 的 `TV3_010` 编号越界 |

两种方法的平均分均为 17.0。该结果说明，在当前 5 个 calibration 样本中，evidence-constrained path 尚未体现为平均分优势。它的主要价值在于提高回答的可检查性，尤其是 allowed IDs、invalid IDs、partial support、missing edges 和 evidence ID hallucination 的显式记录。

## 4. 典型样本观察

`QV3_003` 是 v3 知识源和 min030 过滤效果较明显的样本。模型主要围绕亚硝酸盐相关路径生成解释，能够将 needs_review 关系表达为候选证据，而不是写成已验证事实，也避免了过强的生产控制指令。

`QV3_004` 关注低温、摄食下降和少量残饵条件下是否应恢复原投喂量。使用 min030 后，模型主要围绕低温摄食下降路径展开，能够说明低温导致代谢和消化能力下降、摄食积极性下降及残饵风险增加，同时保留恢复投喂节奏相关边仍需核验的边界。

`QV3_005` 关注增氧后是否可以立即恢复正常投喂。structured path 版本能够说明少量试投、观察反馈和 `TV3_041` 的待核验关系。evidence-constrained 版本也能说明 `PV3_005` 为 partial support，并提示投喂后残留分解加重耗氧压力仍需核验。但原 min030 evidence-constrained 结果中引用了未 allowed 的 `TV3_010`，导致 `evidence_id_hallucination=yes`，暴露出生成阶段可能出现证据编号越界的问题。

## 5. 编号越界 retry 补充验证

针对 QV3_005 的编号越界问题，本阶段为 `run_evidence_constrained_path_tests_v3.py` 增加了可选后处理机制：`--retry-on-invalid-ids` 和 `--max-id-retry`。当初始回答中存在 `invalid_used_ids` 时，脚本会保存 initial answer，构造 retry prompt，要求模型删除未 allowed 编号，只使用 allowed IDs，并重新生成回答。输出文件同时记录 initial 与 final 的回答、ID 校验结果、`retry_attempts` 和 `id_retry_status`。

补充验证在同样的 `topic-rerank + min_rerank_score=0.30` 配置下进行。dry-run limit=5 通过；真实 API limit=5 完成。本次真实运行中未检测到风险或编号幻觉样本，QV3_005 没有复现旧结果中的 `TV3_010` 越界，`final_invalid_used_ids` 为“无”，`final_evidence_id_hallucination` 为 `no`，`id_retry_status` 为 `not_needed`。同时，QV3_005 最终回答仍保留了 `PV3_005` 和 `TV3_041`，并保留了 `TV3_041` 的 needs_review 与证据不足边界。

需要强调的是，本次真实 limit=5 中没有样本实际触发 retry，因此该结果不能说明 retry 机制已经在大量真实越界样本中充分验证。另一个不调用 API 的合成测试中，人为构造首答包含未 allowed 的 `TV3_999`，结果触发 1 次 retry，并最终将 `invalid_used_ids` 修正为空，`id_retry_status` 为 `fixed`。因此，更稳妥的结论是：retry 机制已经完成接入和小样本补充验证，代码路径可工作，但其在更多真实越界样本中的稳定性仍需后续观察。

## 6. 阶段性结论

本阶段可以得到以下结论。

第一，v3 结构化知识源提高了 v3 calibration 问题与结构化证据之间的匹配度，尤其是在亚硝酸盐风险、低温摄食下降、增氧后少量试投等 v3 新增或强化主题上，比临时 v2 知识源更适合当前问题集。

第二，topic rerank 与 `min_rerank_score=0.30` 能够在当前小样本中减少弱相关 reasoning paths 进入 prompt，同时未造成核心路径为空。该配置可以作为当前 v3 calibration 阶段的推荐检索过滤设置。

第三，structured path 与 evidence-constrained path 在 5 个 calibration 样本上的平均人工评分相同，均为 17.0。因此，不能将 evidence-constrained 的价值表述为平均分显著提升。更准确的表述是，evidence-constrained 增强了证据使用过程的可检查性，使编号越界、missing edges、partial support 和人工复核边界更容易被发现和记录。

第四，编号越界仍是 evidence-constrained 方法需要控制的关键风险。新增 retry 后处理机制已经提供了可选修复路径，但由于真实 limit=5 中没有实际触发 retry，当前只能说明该机制完成接入和初步验证，不能声称其已在大量真实越界样本中充分验证。

## 7. 局限性

本阶段实验仅包含 5 个 calibration 问题，不能作为统计显著性结论。人工评分属于阶段性人工辅助粗评，不等同于专家正式评价。v3 知识源中仍包含 `verified=needs_review` 的三元组和 `fully_supported=partial` 的 reasoning paths，这些内容应作为知识边界和待核验信息保留，而不应简单视为错误。

此外，本阶段实验面向解释型回答和候选建议生成，不能外推为真实生产中的自动投喂控制能力。后续写作中不应输出具体设备控制参数、药物剂量、阈值、换水比例或自动控制逻辑，也不应声称系统可直接用于真实养殖生产控制。

## 8. 后续工作

后续工作可以沿三个方向推进。首先，继续核验 `needs_review` triples 和 `partial` reasoning paths，尤其是亚硝酸盐风险、pH—温度—氨氮交互、增氧后少量试投和多因素复合胁迫相关知识。其次，在保留 `--retry-on-invalid-ids` 为显式可选配置的前提下，继续记录更多真实触发样本中的 `initial_invalid_used_ids`、`final_invalid_used_ids`、`retry_attempts` 和 `id_retry_status`。最后，在知识源和编号越界处理机制进一步稳定后，再考虑扩大 calibration 样本，而不是直接将当前小样本结果外推到 full 实验或生产控制场景。
