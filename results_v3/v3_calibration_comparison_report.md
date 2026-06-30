# v3 Calibration 五方法阶段性对比报告

## 1. 实验范围说明

本报告整理 v3 calibration 普通问答前 5 个样本的阶段性结果，覆盖 `QV3_001` 至 `QV3_005`。当前结果仅用于小样本方法检查和实验流程校准，不能表述为统计显著结论，也不能直接作为生产控制系统效果证明。

本轮对比依据以下结果文件：

- `results_v3/question_no_retrieval_results_prompt_v2_limit5.md`
- `results_v3/question_structured_path_results_v3_limit5_using_v2_knowledge.md`
- `results_v3/question_evidence_constrained_results_v3_limit5_using_v2_knowledge.md`
- `results_v3/question_structured_path_results_v3_limit5_using_v3_knowledge.md`
- `results_v3/question_evidence_constrained_results_v3_limit5_using_v3_knowledge.md`

相关评分依据为 `evaluation_rubric_v3.md`，但本报告不写入正式人工评分，只记录阶段性观察。

## 2. 五类方法说明

| 方法 | 说明 | 当前作用 |
|---|---|---|
| no_retrieval | 不提供知识库、三元组或路径，只输入题目可见字段 | 作为无知识增强基础基线 |
| structured_path_using_v2_knowledge | 使用 v2 triples/path 做结构化路径增强 | 检查旧知识源迁移到 v3 问题时的覆盖不足 |
| evidence_constrained_using_v2_knowledge | 在 v2 知识源上加入 allowed IDs 和 missing edges 约束 | 检查证据编号约束和边界表达是否有价值 |
| structured_path_using_v3_knowledge | 使用 v3 triples/path 做结构化路径增强 | 检查 v3 专题知识是否改善问题覆盖 |
| evidence_constrained_using_v3_knowledge | 使用 v3 知识源，同时限制 allowed IDs 并强制说明 missing edges | 当前最接近 v3 目标方法 |

## 3. 为什么 no-retrieval 是基础基线

no-retrieval 只反映模型在没有外部知识增强时的基础回答能力。它可以观察模型是否能给出一般性的水质-投喂解释、安全边界和人工复核提示。

但 no-retrieval 无法证明回答有可追溯依据，也无法区分模型回答来自题目、常识还是编造。因此它适合作为基础基线，不适合作为证据增强方法的替代。

## 4. structured path 的作用和问题

structured path 的主要作用是把检索到的 triples 和 reasoning paths 放入 prompt，使回答能够围绕结构化证据组织解释链条。

观察到的优点：

- 回答更容易形成“水质状态 -> 摄食/残饵表现 -> 风险判断 -> 投喂策略 -> 干预边界”的链条。
- 可以显式引用 `T/P/K` 或 `TV3/PV3/KV3` 编号。
- v3 知识源下，QV3_003、QV3_004、QV3_005 能检索到更贴题的专题路径。

仍存在的问题：

- structured path 本身不强制 allowed IDs 校验。
- 对 `needs_review` 和 `fully_supported=partial` 的边界表达不稳定。
- 检索 top-k 仍有 topic 噪声，例如 QV3_005 检索到 `PV3_006`。
- 个别回答会出现偏强建议，例如 QV3_003 structured-v3 中出现“立即暂停或大幅减少投喂量”。

## 5. evidence-constrained path 的作用和问题

evidence-constrained 的主要作用是把结构化证据进一步约束为可检查的 allowed IDs，并要求模型显式说明 missing edges 和 partial support。

观察到的优点：

- 能区分 `evidence_id_detected` 和 `evidence_id_hallucination`。
- using_v3_knowledge 的 5 条 evidence-constrained 结果中，`invalid_used_ids` 均为“无”，`evidence_id_hallucination` 均为 `no`。
- 对 `fully_supported=partial`、`needs_review` 和 missing edges 的表达明显优于普通 structured path。
- QV3_005 能明确说明 `PV3_005` 为 partial，并指出 `TV3_041` 仍需文献或专家核验。

仍存在的问题：

- allowed IDs 只能约束编号越界，不能完全阻止内容层面的无依据扩展。
- QV3_004 evidence-v3 仍出现“蒸腾”等无关扩展。
- 如果检索 top-k 混入不相关 path，evidence-constrained 仍可能在 allowed IDs 内引用弱相关证据。

## 6. using_v2_knowledge 与 using_v3_knowledge 的区别

using_v2_knowledge 是把 v2 triples/path 临时用于 v3 calibration。它适合验证方法机制，但不适合代表完整 v3 知识库实验。

using_v3_knowledge 使用新建的 `aquaculture_triples_v3.tsv` 和 `aquaculture_reasoning_paths_v3.md`。它补充了亚硝酸盐、低温恢复投喂、增氧后少量试投、pH-温度-氨氮交互、多因素复合胁迫等 v3 主题。

关键区别：

- v2 知识源对 QV3_003 亚硝酸盐覆盖不足，容易检索到低氧、残饵或摄食下降相邻证据。
- v3 知识源能直接检索到 `PV3_003`，减少相邻证据补链。
- v3 知识源中明确存在 `needs_review` 和 partial path，因此结果解释必须保留证据边界。

## 7. v3 知识源带来的改善

- QV3_003：v3 知识源直接覆盖亚硝酸盐风险，明显改善 using_v2_knowledge 阶段的主题错配问题。
- QV3_004：v3 知识源提供 `PV3_004`，改善低温、摄食下降和残饵之间的解释链条。
- QV3_005：v3 知识源提供 `PV3_005`，能显式说明增氧后少量试投的 partial support 和 missing edges。
- evidence-v3 能更稳定地输出 allowed IDs、missing edges 和人工复核边界。

## 8. 仍存在的问题

- 当前仍是 calibration 小样本观察，样本量不足以支撑统计显著结论。
- v3 知识源中有 25 条 `needs_review` triples 和 6 条 partial paths。
- 亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫仍需文献或专家核验。
- 检索存在 topic 噪声，例如问题与主路径相关，但 top-k 中混入弱相关 path。
- structured path 对 `needs_review` 的边界表达不稳定。
- evidence-constrained 仍不能完全避免内容层面的无依据扩展。

## 9. 五方法对比总表

| sample_id | no_retrieval_observation | structured_v2_observation | evidence_v2_observation | structured_v3_observation | evidence_v3_observation | main_conclusion |
|---|---|---|---|---|---|---|
| QV3_001 | 能解释低溶氧下保守投喂，但证据不可追溯 | 解释链条更完整，编号可见 | 编号边界更清楚，但仍依赖 v2 低氧知识 | 使用 v3 编号，但检索混入低温恢复投喂证据，topic 有漂移 | 编号合规，能说明 needs_review，但仍有 topic 噪声 | 低溶氧主题本身覆盖较好，后续需优化检索重排 |
| QV3_002 | 能说明氨氮、残饵和减投关系，但缺少证据来源 | v2 氨氮证据覆盖较好 | 证据编号合规，边界表达较 structured-v2 稳定 | v3 structured 出现氨毒性/pH 表述不严谨和来源过度确认 | evidence-v3 能说明 partial pH-温度-氨氮交互边界 | 氨氮基础主题较成熟，但复合交互仍需核验 |
| QV3_003 | 能一般性说明亚硝酸盐风险，但无证据支撑 | v2 知识覆盖不足，检索到低氧/残饵/摄食下降相邻证据 | 能承认证据不足，但仍受 v2 覆盖限制 | 命中 `PV3_003`，亚硝酸盐直接覆盖改善，但建议偏强 | 明确 `TV3_019-TV3_024` 为 needs_review，未写成 verified | v3 知识源明显改善亚硝酸盐覆盖，仍需文献核验 |
| QV3_004 | 能解释低温摄食下降和残饵，但无证据追溯 | v2 structured 曾出现不可见编号问题 | v2 evidence 消除编号越界，但出现内容扩展 | 命中 `PV3_004`，解释低温残饵更贴题，无不可见编号 | 说明 `PV3_004` partial 和 needs_review，但出现“蒸腾”等无关扩展 | v3 知识源改善明显，但需控制内容扩展 |
| QV3_005 | 能说明增氧后仍需少量试投，但缺少证据边界 | v2 structured 对 `P013` partial support 说明不足 | v2 evidence 明确 missing edges，表现较好 | 命中 `PV3_005`，但混入 `PV3_006` 等弱相关路径 | 明确 `PV3_005` partial 和 `TV3_041` 待核验 | evidence-v3 最适合该题，但仍需 topic filter/rerank |

## 10. 是否建议继续扩大 API 调用

暂不建议立即扩大 API 调用。

理由：

- 当前已暴露出主要方法差异和知识覆盖问题。
- v3 知识源仍有 `needs_review` 和 partial path，直接扩大调用会放大未核验知识的不确定性。
- 检索 top-k 存在 topic 噪声，应先做 topic filter / rerank 小修。
- 需要先建立人工评分流程，避免继续产生难以评价的结果文件。

## 11. 下一步建议

优先级建议：

1. 完成人工评分表填写，至少由 1 名 reviewer 按 `evaluation_rubric_v3.md` 对 25 条记录评分。
2. 小修 structured/evidence 检索逻辑，加入 topic filter 或 rerank。
3. 对 `needs_review` 主题做文献或专家核验，优先处理亚硝酸盐、pH-温度-氨氮交互、增氧后少量试投。
4. 重新 dry-run 检查 topic filter / rerank 是否减少弱相关 path。
5. 再考虑运行 v3 structured/evidence `limit=5` 或扩展到 calibration full。

## 12. 阶段性结论边界

当前可以谨慎表述：

> 面向水产养殖水质-投喂协同解释任务，已构建无检索、结构化路径和证据约束路径的 calibration 对比框架。小样本结果显示，v3 结构化知识源、allowed IDs 与 missing edges 显式约束有助于提升解释链条的证据可追溯性、边界表达能力和错误可检查性。

当前不能表述：

- 不能说 evidence-constrained 在统计意义上显著优于其它方法。
- 不能说 v3 知识源已经完成文献核验。
- 不能说当前系统可以用于真实投喂控制。
- 不能把 `needs_review` triples 或 partial paths 当作 verified 生产知识。
