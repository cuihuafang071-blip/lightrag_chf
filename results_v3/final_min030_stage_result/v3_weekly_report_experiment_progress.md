# 本周实验进展：v3 calibration 小样本实验与 evidence ID retry 补充验证

## 一、本周完成工作

本周主要完成了 LightRAG / 结构化知识增强的大语言模型水产养殖水质—投喂协同解释实验的 v3 calibration 小样本阶段整理工作。当前已经将 `topic-rerank + min_rerank_score=0.30` 配置下的阶段结果归档到 `results_v3/final_min030_stage_result/`，并补充了总 README、retry 说明文档、阶段性分析文件和中文写作稿。

实验部分已经完成 `structured_path_min030` 与 `evidence_constrained_min030` 两种方法在 `QV3_001` 至 `QV3_005` 共 5 个 calibration 问题上的小样本对比。两种方法均使用 v3 结构化知识源、topic rerank 和 `min_rerank_score=0.30` 过滤配置，用于观察结构化 triples、reasoning paths 和 evidence-constrained 机制在水质—投喂协同解释中的作用。

同时，本周完成了 10 行人工评分整理。评分对象包括 structured path 和 evidence-constrained path 各 5 条回答，评分维度覆盖问题相关性、风险解释、投喂建议合理性、水质—投喂协同覆盖、证据追溯和安全边界等方面。

在结果整理过程中，还对 QV3_005 中出现的 evidence ID 编号越界问题进行了定位，并补充实现和验证了 evidence ID retry 后处理机制。相关结果已单独归档在 `retry_id_check/` 子文件夹中。

## 二、主要实验结果

本阶段小样本评分结果显示，`structured_path_min030` 与 `evidence_constrained_min030` 的平均分均为 17.0。也就是说，在当前 5 个 calibration 问题上，evidence-constrained 方法没有表现出平均分上的优势，因此不能表述为 evidence-constrained 显著优于 structured path。

不过，evidence-constrained 的价值主要不在平均分提升，而在可检查性增强。它会显式记录 allowed IDs、answer_used_ids、invalid_used_ids 和 evidence_id_hallucination，也更容易检查 missing edges、partial support 和 needs_review 边界。这使得模型回答中的证据编号使用问题和结构化知识边界更容易被发现。

从具体样本看，QV3_003 的亚硝酸盐问题在 v3 知识源和 min030 过滤后能够更集中地检索到相关路径，减少了低氧、低温或多因素胁迫等弱相关路径干扰。QV3_004 中，模型能够围绕低温摄食下降和残饵风险展开解释，并保留 partial path 和 missing edges 的说明。QV3_005 中，模型能够识别增氧后不宜立即恢复正常投喂，并保留 `PV3_005` 和 `TV3_041` 的证据边界。

## 三、发现的问题与处理

本周重点发现的问题是 QV3_005 在原始 evidence-constrained min030 结果中曾出现未 allowed 的 `TV3_010` 编号引用，导致 `evidence_id_hallucination=yes`。这个问题说明，仅在 prompt 中给出 allowed IDs 仍不能完全避免模型在生成阶段引用语义相近但未授权的证据编号。

为处理这个问题，已为 `run_evidence_constrained_path_tests_v3.py` 增加可选的编号越界 retry 后处理机制，主要参数包括：

- `--retry-on-invalid-ids`
- `--max-id-retry`

机制逻辑是：先保存 initial answer，并检测 `answer_used_ids`、`invalid_used_ids` 和 `evidence_id_hallucination`；如果 `invalid_used_ids` 不为空，则构造 retry prompt，要求模型删除所有未 allowed 编号，只保留 allowed IDs 中的证据编号，并重新生成回答。输出文件中会同时保存 initial 与 final 的回答、ID 校验结果、`retry_attempts` 和 `id_retry_status`。

补充验证结果显示，retry_ids 真实 limit=5 复测未发现编号幻觉，QV3_005 没有再次出现旧结果中的 `TV3_010`，其 `final_invalid_used_ids` 为“无”，`final_evidence_id_hallucination` 为 `no`，`id_retry_status` 为 `not_needed`。不过，本次真实样本中没有实际触发 retry，因此该机制在真实越界样本中的稳定性还需要后续继续观察。合成测试中人为加入未 allowed 的 `TV3_999` 后，retry 路径可以触发并修复，说明代码路径本身可工作。

## 四、当前阶段性结论

当前阶段可以得到以下几个谨慎结论。

第一，v3 结构化知识源比临时 v2 知识源更适合 v3 calibration 问题，尤其是在亚硝酸盐、低温摄食下降、增氧后少量试投等主题上，能够提供更贴合问题的 triples 和 reasoning paths。

第二，topic rerank 与 `min_rerank_score=0.30` 在当前小样本中能够减少弱相关 reasoning paths 进入 prompt，同时没有造成核心路径为空。这个配置可以作为当前 v3 calibration 阶段的推荐检索设置。

第三，structured path 与 evidence-constrained path 的平均人工评分相同，均为 17.0。因此，当前不能说 evidence-constrained 在效果上显著优于 structured path。更准确的说法是，evidence-constrained 增强了证据编号、missing edges、partial support 和编号越界风险的可检查性。

第四，retry 后处理机制已经完成接入和小样本补充验证，但真实 limit=5 样本没有实际触发 retry，因此后续仍需要在更多真实触发样本中观察其稳定性。

第五，本阶段实验仍然是解释型回答和候选建议生成验证，不能外推为真实生产中的自动投喂控制或设备控制能力。

## 五、下周计划

下周计划主要围绕知识边界核验和写作整理推进。

1. 继续核验 v3 知识源中的 `needs_review` triples 和 `partial` reasoning paths，优先处理亚硝酸盐、pH—温度—氨氮交互、增氧后少量试投、多因素复合胁迫这几类主题。
2. 对 `PV3_003`、`PV3_005` 以及多因素复合胁迫相关路径逐条检查 supporting triples、missing edges 和 verification notes，明确哪些边可以保留为候选解释，哪些需要进一步文献或专家核验。
3. 基于当前归档结果继续整理周报和论文实验章节，重点写清楚 v3 知识源、topic rerank、min030 过滤、evidence-constrained 可检查性和 retry 补充验证之间的关系。
4. 暂时不扩大样本、不运行 full 实验，也不把 retry 机制设为默认开启。后续如果出现真实编号越界样本，再记录 initial/final ID 检查结果，用于继续评估 retry 后处理的稳定性。
