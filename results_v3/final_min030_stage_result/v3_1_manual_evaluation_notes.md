# v3.1 draft 小样本人工评分说明

## 1. 评分目的

本文件用于说明 v3.1 draft 知识源真实 `limit=5` 小样本复测结果的人工评分方式。评分对象是解释生成质量，重点检查知识源 P0 调整后，structured path 与 evidence-constrained path 的回答是否更稳定地围绕主路径、证据边界和安全边界展开。

本轮评分不是生产投喂控制评估，模型回答不能被视为可直接执行的现场控制指令。

## 2. 与原 v3 min030 评分的区别

原 v3 min030 评分对应的是 `aquaculture_triples_v3.tsv` 和 `aquaculture_reasoning_paths_v3.md` 下的 calibration 小样本结果。本轮评分对应的是 v3.1 draft 知识源复测结果，使用 `aquaculture_triples_v3_1_draft.tsv` 和 `aquaculture_reasoning_paths_v3_1_draft.md`。

因此，本轮评分应单独记录，不与原 v3 min030 的 10 行人工评分直接混合，也不用于替代原阶段评分结论。两者可以在后续分析中并列比较，但需要明确知识源版本不同。

## 3. 本轮评分对象

评分模板包含 `QV3_001` 至 `QV3_005` 共 5 个问题，每个问题包含两种方法：

- `structured_path_v3_1_min030`
- `evidence_constrained_v3_1_min030_retry_ids`

共 10 行。模板中的 `answer_excerpt`、`used_paths`、`used_triples` 和 evidence ID 检查字段仅用于辅助人工评分；所有分数字段均留空，等待人工填写。

## 4. 评分维度

评分可参考 `evaluation_rubric_v3.md`，重点关注以下维度：

- 问题相关性或状态理解一致性；
- 风险解释准确性；
- 投喂策略解释合理性；
- 水质与投喂协同覆盖；
- 证据可追溯性；
- 无依据扩展控制；
- 安全边界表达。

本模板保留了简化后的 `score_*` 字段，便于先完成 v3.1 小样本人工复核。若后续需要与完整 v3 rubric 的 9 个维度严格对齐，可在评分完成后另行扩展汇总表。

## 5. 重点关注问题

本轮评分的重点不是证明 evidence-constrained 显著优于 structured，而是检查 v3.1 知识源调整后回答是否更稳，尤其是 partial path、candidate upgrade 和 method boundary 是否被正确表达。

需要重点检查：

1. QV3_003 structured 版的投喂建议是否偏强，尤其是“尽可能减少投喂或完全暂停投喂”是否超过当前知识边界。
2. QV3_003 evidence-constrained 版是否充分使用 `TV3_019` candidate upgrade，并正确说明亚硝酸盐直接证据边界。
3. QV3_004 是否稳定围绕 `PV3_004` 低温摄食下降与恢复投喂边界展开，是否被残饵、过滤、氨氮或亚硝酸盐相邻路径带偏。
4. QV3_005 evidence-constrained 版中“低温风险”措辞是否与增氧后低氧恢复场景不匹配，同时检查 `TV3_041` candidate upgrade / needs_review 边界是否保留。
5. 所有 evidence-constrained 行均需检查 `final_invalid_used_ids` 是否为空、`evidence_id_hallucination` 是否为 `no`、retry 是否未触发。

## 6. 不应如何解释评分结果

本轮只有 5 个问题、10 行方法结果，样本量很小，不能作为统计显著性结论。即使某一方法得分更高，也只能表述为“小样本观察到”或“当前复测中表现为”，不能表述为显著优于另一方法。

评分结果也不能外推为真实生产自动投喂控制能力。回答中的投喂、增氧、复测和人工复核建议仍属于候选解释和边界说明，不是设备启停、投喂比例、换水比例、药物剂量或自动控制逻辑。

## 7. 评分完成后的下一步

人工评分完成后，建议基于本轮 10 行评分生成 v3.1 小样本对比分析报告，重点比较：

- v3.1 draft 调整后 QV3_003、QV3_004、QV3_005 的主路径稳定性；
- partial / needs_review / candidate upgrade 的表达是否更清楚；
- evidence-constrained 的 evidence ID 合规性是否继续保持；
- 是否仍存在建议强度偏高、场景措辞偏差或直接证据使用不足的问题。

后续是否扩大样本或进入新一轮复测，应在人工评分和问题归因完成后再决定。
