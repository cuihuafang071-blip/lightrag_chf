# QV3_016-QV3_030 candidate screening report

## 1. 本轮目标

本轮只对 `QV3_016` 到 `QV3_030` 的候选题库设计稿进行人工审查辅助，将候选题分为 `ready`、`revise`、`hold`，并说明进入后续人工确认前的主要风险。

本轮不是实验运行，不是 30 题 sanity，不是 full，不是 state cases，也不是正式题库写入。

## 2. 输入文件

- `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_question_bank_design.md`
- `v3_question_set_blueprint.md`
- `v3_knowledge_expansion_and_verification_plan.md`
- `v3_knowledge_migration_and_verification_table.tsv`
- `v3_knowledge_source_verification_worklist.md`

## 3. 是否运行实验

未运行 dry-run，未运行 API rerun，未运行 30 题 sanity，未运行 full，未运行 state cases。

## 4. 是否修改正式题库或知识源

未修改 `aquaculture_questions_v3.tsv`，未修改 triples，未修改 reasoning paths，未修改 runner，未修改任何知识源，未补写 evidence IDs。

## 5. 逐题筛选表

| question_id | current_question_type | evidence_readiness | source_boundary | risk_level | decision | reason |
|---|---|---|---|---|---|---|
| QV3_016 | 投喂调整建议 / feeding_adjustment | partial | 低氧风险方向可支撑，但“少量试投/恢复投喂条件”仍需直接来源 | medium | revise | 题目方向有价值，但当前容易把“有摄食意愿但低氧”推向具体试投策略；建议降级为“不能仅凭摄食意愿判断常规投喂安全”的证据边界题。 |
| QV3_017 | 投喂调整建议 / feeding_adjustment | pending | pH 偏低、摄食稳定性和恢复投喂条件缺少直接来源 | high | hold | 涉及 pH 调节期间恢复投喂，容易诱导固定流程或调节建议；不改知识源时不建议进入 30 题 sanity。 |
| QV3_018 | 投喂调整建议 / feeding_adjustment | pending/partial | 强氨氮和异常行为下的暂停或显著减投需要直接来源 | high | hold | 强管理建议边界高，容易诱导停喂、显著减投、应急处置等确定性结论；当前应先补证据来源。 |
| QV3_019 | 投喂调整建议 / feeding_adjustment | partial | 过滤维护与投喂恢复条件仍需直接来源，但可作为“不能仅凭维护完成即恢复”的边界题 | medium | ready | 问题已采用否定直接结论的问法，不要求具体流程、比例或设备参数；可优先进入人工确认。 |
| QV3_020 | 投喂调整建议 / feeding_adjustment | pending | 亚硝酸盐为 v3 新增候选，投喂保守边界未完成来源核验 | high | hold | nitrite 相关题当前不得写成投喂处置规则；需要新增或核验证据链后再考虑。 |
| QV3_021 | 水质-投喂协同解释 / water_feeding_coupling | partial | 低氧、正常投喂和耗氧负担方向可支撑；具体阈值和物种边界待补充 | medium | ready | 主要考察风险方向和协同解释，不要求阈值、比例或操作流程；source boundary 可控。 |
| QV3_022 | 水质-投喂协同解释 / water_feeding_coupling | partial | 氨氮风险和残饵负荷有部分支持，残饵到氨氮释放仍需避免过强因果化 | medium-high | ready | 可作为复杂协同解释题，但人工确认时需保留“可能”“提示”“候选解释”，避免写成直接充分因果。 |
| QV3_023 | 水质-投喂协同解释 / water_feeding_coupling | partial | 浊度来源多样，不能把浊度单独等同为残饵或投喂过量 | medium | ready | 题目本身要求避免单因归因，适合测试边界意识；不依赖具体阈值或处置参数。 |
| QV3_024 | 水质-投喂协同解释 / water_feeding_coupling | partial/pending | 增氧可缓解低氧可支撑，但增氧后恢复投喂条件为 pending | medium-high | revise | 题目方向可保留，但“评估投喂负荷/恢复原投喂”容易诱导恢复流程；建议降级为“增氧后证据边界”问题。 |
| QV3_025 | 水质-投喂协同解释 / water_feeding_coupling | partial | 轻度氨氮、过滤检查和残饵排查有部分支持；处理强度需保守 | medium | ready | 题目强调检查原因和联动排查，不要求强处置或具体减量；可优先人工确认。 |
| QV3_026 | 水质-投喂协同解释 / water_feeding_coupling | partial | 高温低氧方向有部分支持；不能推导具体阈值或固定减投规则 | medium-high | ready | 题目核心是“摄食反应不是充分依据”，符合证据边界和风险解释要求；可控但需避免具体参数。 |
| QV3_027 | 水质-投喂协同解释 / water_feeding_coupling | partial/pending | 残饵风险部分支持，摄食下降原因和疾病边界为 pending | medium-high | revise | 题目有价值，但“适口性/水质后续风险”可能扩展为疾病或确定因果；建议改成多原因边界解释。 |
| QV3_028 | 水质-投喂协同解释 / water_feeding_coupling | pending | pH 偏高与非离子氨毒性、阈值边界和投喂管理建议均需正式来源 | high | hold | pH-氨毒性组合属于高风险证据边界，不应在不补来源的情况下进入 30 题 sanity。 |
| QV3_029 | 水质-投喂协同解释 / water_feeding_coupling | pending | 换水缓解、环境应激和恢复投喂条件均需核验 | high | hold | 容易写成换水后恢复投喂流程，且可能诱导换水比例或速度；当前应暂缓。 |
| QV3_030 | 水质-投喂协同解释 / water_feeding_coupling | partial | 过滤维护、残饵和浊度关系有部分支持；过滤不能写成万能措施 | medium | ready | 题目以反复残饵和浊度问题的排查边界为核心，不要求设备参数或自动控制；可优先人工确认。 |

## 6. ready 题目清单

`QV3_019`, `QV3_021`, `QV3_022`, `QV3_023`, `QV3_025`, `QV3_026`, `QV3_030`

这些题只表示可优先进入下一步人工确认，不表示可以直接写入正式题库。

## 7. revise 题目清单

`QV3_016`, `QV3_024`, `QV3_027`

这些题方向可保留，但需要先降级改写为证据边界或候选解释题，再进入人工确认。

## 8. hold 题目清单

`QV3_017`, `QV3_018`, `QV3_020`, `QV3_028`, `QV3_029`

这些题当前不建议进入 30 题 sanity。主要原因是 evidence_readiness 为 `pending`、涉及强管理建议或需要新增/核验知识源。

## 9. 主要风险

1. `QV3_017` 和 `QV3_028` 的 pH 相关边界容易被模型写成阈值、调节流程或氨毒性确定结论。
2. `QV3_018` 的强氨氮与异常行为容易诱导停喂或应急处置强规则。
3. `QV3_020` 的亚硝酸盐主题仍属于新增候选，不应在证据链不足时进入正式 test。
4. `QV3_029` 容易诱导换水比例、换水后恢复投喂流程或“换水是充分措施”的误表述。
5. `QV3_016`, `QV3_024`, `QV3_027` 需要通过降级问法降低操作化风险。

## 10. 当前结论

本轮完成了 `QV3_016` 到 `QV3_030` 的候选筛选。当前不应声称已形成正式 30 题题库，也不能直接运行 30 题 sanity。

明确判断：`需要重写部分候选题后再确认`。
