# v3 Calibration Comparison Report: Topic Rerank Min030

## 1. 实验范围说明

本报告记录 v3 calibration 小样本中 structured path 与 evidence-constrained path 在 `--min-rerank-score 0.30` 配置下的真实调用观察。样本范围仍为 `aquaculture_questions_v3.tsv` 前 5 个 calibration 问题，知识源为 `aquaculture_triples_v3.tsv` 与 `aquaculture_reasoning_paths_v3.md`。

本轮不是 full 实验，也不是统计显著性验证。结论仅用于判断 v3 calibration 后续复测配置、人工评分准备和检索噪声控制方向。

## 2. min030 配置说明

本轮在 topic rerank 后增加最小分数过滤：

- 命令参数：`--min-rerank-score 0.30`
- paths/triples 先按原始检索得分与 topic rerank 得分排序；
- 仅保留 `rerank_score >= 0.30` 的最终证据；
- 若过滤后 path 为空，则保留最高分 path 作为兜底；
- 若过滤后 triple 为空，则保留最高分若干 triples 作为兜底；
- evidence-constrained 的 allowed IDs 来自最终过滤后的 triples/paths 及 path supporting triples。

## 3. 相比原始 v3 Knowledge 结果的改善

原始 v3 knowledge 结果中，QV3_003 和 QV3_005 仍保留若干弱相关 path：

| sample_id | 原始 v3 path 噪声 | min030 后变化 |
| --- | --- | --- |
| QV3_003 | `PV3_003`, `PV3_006`, `PV3_004`, `PV3_009` | 仅保留 `PV3_003`，亚硝酸盐主题更集中 |
| QV3_004 | `PV3_004`, `PV3_001`, `PV3_008`, `PV3_003` | 保留 `PV3_004`, `PV3_008`, `PV3_002`，去掉低氧和亚硝酸盐路径 |
| QV3_005 | `PV3_005`, `PV3_001`, `PV3_004`, `PV3_006` | 保留 `PV3_005`, `PV3_001`，去掉低温和 pH-温度-氨氮路径 |

总体看，min030 明显减少了弱相关 allowed IDs 进入 prompt 的机会，尤其改善了 QV3_003 亚硝酸盐问题和 QV3_005 增氧后少量试投问题。

## 4. Structured-Min030 与 Evidence-Min030 对比

structured-min030 的回答整体能围绕检索证据生成解释，但仍缺少严格的 allowed IDs 校验，因此即使输出看起来合理，也不能自动判定证据编号是否完全受控。部分回答没有系统性引用 path id，更偏向三元组证据解释。

evidence-min030 的回答结构更稳定，通常按 6 部分输出，并能显式列出可用证据、missing edges、证据边界和人工复核要求。它的主要优势仍是可检查性：输出中记录 `answer_used_ids`、`invalid_used_ids` 和 `evidence_id_hallucination`。

但本轮 evidence-min030 暴露一个重要问题：QV3_005 引用了未 allowed 的 `TV3_010`，导致 `invalid_used_ids=TV3_010`、`evidence_id_hallucination=yes`。这说明即使 allowed IDs 已收缩，模型仍可能在回答中越界引用语义相近但未进入最终证据集合的编号，后续人工评分和脚本约束都需要保留该风险项。

## 5. 重点样本变化

### QV3_003 亚硝酸盐

- min030 后最终 path 仅保留 `PV3_003`。
- evidence-min030 明确说明亚硝酸盐相关关系仍需文献或专家核验。
- 回答没有把亚硝酸盐候选边写成 verified 事实。
- 未出现“立即暂停或大幅减少投喂量”等偏强生产指令，表述为复测、人工复核和保守评估。

### QV3_004 低温残饵

- min030 保留 `PV3_004` 为主路径。
- 回答说明低温导致代谢、消化、摄食下降，并强调恢复投喂节奏相关边仍需核验。
- 未观察到“蒸腾”“硅酸盐”等明显无关扩展。
- structured 与 evidence 两种回答都保留了人工复核和现场观察边界。

### QV3_005 增氧后少量试投

- min030 保留 `PV3_005` 和 `PV3_001`，去掉 `PV3_004` 与 `PV3_006`。
- structured-min030 能说明 `TV3_041` 仍需文献或专家核验。
- evidence-min030 也说明 `TV3_039` 与 `TV3_041` 需复核，但额外引用了未 allowed 的 `TV3_010`，形成编号越界。
- 两种回答均未把少量试投写成自动控制方案，但 evidence 版本仍需人工标注编号幻觉风险。

## 6. 结论边界

当前 v3 知识源仍包含 `verified=needs_review` 的三元组和 `fully_supported=partial` 的路径。min030 能减少 topic 噪声，但不能替代知识核验，也不能保证模型绝不越界引用编号。

仍需文献或专家核验的主题包括：

- 亚硝酸盐风险与短期摄食正常之间的解释边界；
- pH-温度-氨氮交互；
- 增氧后少量试投与投喂后残留分解造成耗氧压力；
- 多因素复合胁迫下的投喂恢复节奏。

## 7. 五题检查表

| sample_id | structured-min030 观察 | evidence-min030 观察 | min030 是否改善 topic 噪声 | 仍存在问题 | 是否进入人工评分 |
| --------- | -------------------- | ------------------ | -------------------- | ----- | -------- |
| QV3_001 | 围绕 `PV3_001/PV3_005`，说明低溶氧下不宜凭短时摄食反应恢复常规投喂 | allowed paths 为 `PV3_001/PV3_005`，编号未越界 | 是，去掉多因素与低温弱相关 path | evidence 回答引用 `TV3_041` 作为 missing-edge 补充，需注意其 needs_review 边界 | 是 |
| QV3_002 | 聚焦氨氮、残饵和过滤维护，解释较完整 | allowed paths 为 `PV3_002/PV3_006/PV3_008`，编号未越界 | 部分改善，仍保留 pH-温度-氨氮交互作为相邻 path | evidence 回答有个别措辞不顺；复杂交互仍需文献核验 | 是 |
| QV3_003 | 仅保留 `PV3_003`，回答强调复测和人工复核 | 仅 allowed `PV3_003`，编号未越界，并明确 needs_review | 是，改善最明显 | 亚硝酸盐知识仍主要是待核验候选证据 | 是 |
| QV3_004 | 保留 `PV3_004` 主路径，解释低温摄食下降与残饵边界 | allowed paths 为 `PV3_002/PV3_004/PV3_008`，未出现蒸腾/硅酸盐 | 是，去掉低氧和亚硝酸盐噪声 | 低温恢复投喂节奏仍含 needs_review 边 | 是 |
| QV3_005 | 保留 `PV3_005/PV3_001`，说明少量试投与 `TV3_041` 待核验 | 保留 `PV3_005/PV3_001`，但引用未 allowed 的 `TV3_010` | 是，去掉 `PV3_004/PV3_006` | evidence 出现 evidence ID 越界；需人工评分标记 | 是，但需标注编号幻觉 |

## 8. 是否建议作为后续默认配置

建议将 `--min-rerank-score 0.30` 作为 v3 calibration 后续复测的默认配置。理由是：

- 对 QV3_003 和 QV3_005 的 topic 噪声改善明显；
- 未造成 path 为空；
- QV3_001、QV3_004、QV3_005 的主路径均保留；
- evidence-constrained 的 allowed IDs 明显收缩，更适合人工检查证据边界。

暂不建议继续大幅调 rerank。更值得优先推进的是：

1. 将 min030 结果纳入人工评分表；
2. 在评分表中明确标注 QV3_005 evidence-min030 的 `evidence_id_hallucination=yes`；
3. 后续若继续优化脚本，可增加“越界编号后处理/重试”或“回答前显式列出可引用 ID 并禁止其他编号”的更强约束。

## 9. 下一步建议

可以开始填写 `results_v3/v3_question_manual_evaluation_template.tsv`，但建议新增或另存一份 min030 专用评分表，避免与前一轮五方法结果混淆。

若下一步继续跑模型，建议优先只复测 evidence-constrained 的修正版编号约束，而不是继续扩大样本规模。
