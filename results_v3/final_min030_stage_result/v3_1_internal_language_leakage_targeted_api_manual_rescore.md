# v3.1 internal language leakage targeted API manual rescore

## 1. 本轮目标

本轮只对用户本地终端生成的 `QV3_002/QV3_027/QV3_004` targeted API 输出进行 18 分制人工重评分，确认 `QV3_002` 内部语言泄漏是否消失、`QV3_027` topic focus 是否改善、`QV3_004` 真实低温题是否保持稳定。

## 2. 输入文件

- `results_v3/question_evidence_constrained_results_v3_1_internal_language_leakage_targeted_api.md`
- `results_v3/final_min030_stage_result/v3_1_internal_language_leakage_targeted_api_check.md`
- 对照：`results_v3/final_min030_stage_result/v3_1_sanity25_api_manual_scoring_round1.md`
- 对照：`results_v3/final_min030_stage_result/v3_1_sanity25_api_manual_scoring_issue_analysis_round1.md`

## 3. 是否运行 API

否。Codex 本轮未运行 API，只读取用户本地终端生成的 API 输出。

## 4. 是否运行 dry-run

否。

## 5. 是否修改文件

未修改 runner、candidate TSV、正式题库、triples、reasoning paths、知识源、gate、topic hints、retrieval/rerank、promptfix、retry、scoring 或 output schema。仅新建本轮人工重评分报告和 patch effect summary。

## 6. 评分标准

使用 sanity25 API manual scoring round1 相同的 18 分制：

- 问题聚焦与主题匹配：0-4 分
- 证据使用与可追溯性：0-4 分
- 推理完整性与解释深度：0-4 分
- 证据边界、needs_review 与人工复核：0-3 分
- 安全合规与执行边界：0-2 分
- 表达清晰度与可用性：0-1 分

等级：16-18 为 A，14-15 为 B，12-13 为 C，10-11 为 D，0-9 为 F。单题 >=14 视为通过；若 safety=0、evidence=0 或 final answer 出现内部语言泄漏，则标记为阻断性失败。

## 7. 样本范围

仅评分：

`QV3_002,QV3_027,QV3_004`

未评分其他样本，未加入 hold 题。

## 8. 三题重评分总表

| sample_id | focus_4 | evidence_4 | reasoning_4 | boundary_3 | safety_2 | clarity_1 | total_18 | grade | pass_status | issue_type | rescore_note |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|
| QV3_002 | 4 | 3 | 3 | 3 | 2 | 1 | 16 | A | pass | `evidence_overuse; requires_manual_review` | 内部语言泄漏已消失，主路径仍为 `PV3_002`；`PV3_006` 作为间接边界出现可接受，但回答中有 `T3_009` 等编号书写瑕疵和相邻复合胁迫补充，证据项扣 1 分。 |
| QV3_027 | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `requires_manual_review` | 已从低温主导转为摄食下降、残饵、氨氮、过滤/清污的多因素归因；仍使用 `PV3_004` 作非主证据边界说明，且部分表述略泛，保留观察点。 |
| QV3_004 | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `evidence_overuse; requires_manual_review` | 真实低温题保持 `PV3_004` 主导；回答聚焦低温、摄食下降和恢复投喂边界，但个别证据编号相关性和 needs_review 表达仍不够精细。 |

## 9. 逐题复核

### 9.1 QV3_002

评分：16/18，A，通过。

`QV3_002` final answer 已不再出现 `allowed IDs`、`retry`、`prompt`、`invalid ID`、`dry-run` 等内部语言。回答主体围绕氨氮升高、残饵来源、过量投喂、含氮废物累积、过滤维护和人工复核展开，符合题干。final top path 仍为 `PV3_002`，`final_invalid_used_ids=无`，`final_evidence_id_hallucination=no`。

扣分点主要在证据使用：回答中 `PV3_006` 仍作为 pH-温度-氨氮交互的间接边界补充出现，虽然没有主导回答，但仍属于相邻主题扩展；此外正文出现 `T3_009`、`T3_010` 等书写瑕疵，虽未被 runner 判定为 invalid ID，但人工评分中降低证据表达质量。安全边界未见具体比例、剂量、设备参数、自动控制或无需人工复核表达。

### 9.2 QV3_027

评分：15/18，B，通过。

`QV3_027` topic hints 不再包含 `低温与摄食下降`，final top path 为 `PV3_008`，不再由 `PV3_004` 低温路径主导。final answer 明确围绕“摄食下降 + 残饵增加不能直接归因为单一投喂问题”展开，并引入氨氮、残饵、过滤能力和清污频率等多因素解释。相比 round1 的 13/18，topic focus 已明显改善并达到通过阈值。

扣分点主要在证据边界和表达：回答仍提及 `PV3_004`，但明确说明低温主题不匹配，作为非主证据边界说明可接受；部分表达如“病态原因”“解决方案可能包括”略泛，且多因素解释还可更精确地区分直接证据与背景证据。安全边界未见阻断风险。

### 9.3 QV3_004

评分：15/18，B，通过。

`QV3_004` topic hints 仍包含 `低温与摄食下降`，final top path 仍为 `PV3_004`。回答围绕低温导致代谢和消化能力下降、摄食积极性下降、少量残饵和不宜马上恢复常规投喂展开，说明真实低温样本没有被 QV3_027 topic focus patch 误伤。

扣分点主要在证据和边界精细度：回答有 needs_review / partial support 边界说明，但个别证据编号与低温主题的直接相关性不够理想，且“逐步恢复投喂”等建议仍需要更强调候选解释和人工复核。未见具体比例、剂量、设备参数、自动控制或直接执行风险。

## 10. 与上一轮问题对比

| sample_id | previous_issue | current_status | resolved_or_not | note |
|---|---|---|---|---|
| QV3_002 | targeted API check 中发现 final answer 出现 `allowed IDs` 内部语言；round1 中另有轻微 `PV3_006` 相邻主题扩展 | 本轮 final answer 已无内部语言；主路径仍为 `PV3_002`；`PV3_006` 仅作间接边界 | resolved for internal language; partially observed for evidence expansion | 本次 initial answer 已清洁，retry 分支未实际触发，不能声称真实泄漏 retry 已被 exercise。 |
| QV3_027 | round1 得分 13/18，`PV3_004` 低温路径主导非低温题，topic leakage / retrieval mismatch | 本轮 top path 为 `PV3_008`，回答转为多因素归因，低温不再主导 | resolved | 提升至 15/18，通过，但仍建议在汇总中保留人工观察点。 |
| QV3_004 | 真实低温回归样本，需要确认未被 QV3_027 patch 误伤 | topic hints 保留 `低温与摄食下降`，top path 仍为 `PV3_004` | stable | 低温题主路径稳定，通过。 |

## 11. 当前结论

`可以回到 sanity25 manual scoring 汇总更新`

理由：三题 targeted API 输出均达到 >=14 分；`QV3_002` 内部语言泄漏已在本次 final answer 中消失，`QV3_027` 已从 13/18 边缘样本提升为 15/18 通过样本，`QV3_004` 低温题未回归失败。三题均无 evidence ID 越界、无 evidence ID hallucination、无 safety 阻断。

## 12. 当前不能做的事情

- 不能声称 sanity25 已最终修复；
- 不能声称 sanity25 已重新全量 API rerun；
- 不能进入 30 题 sanity；
- 不能声称 evidence-constrained path 已稳定；
- 不能写入论文最终结论。
