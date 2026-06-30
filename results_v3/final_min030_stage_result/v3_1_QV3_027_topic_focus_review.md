# v3.1 QV3_027 topic focus review

## 1. 本轮目标

本轮只对 `QV3_027` 做 topic focus / retrieval / rerank 静态复核，定位为什么非低温题被 `PV3_004` 低温路径主导，并形成最小修复计划。不运行 API、不运行 dry-run、不执行 patch。

## 2. 输入文件

- API 输出：`results_v3/question_evidence_constrained_results_v3_1_sanity25_api_after_dryrun_pass.md`
- API run check：`results_v3/final_min030_stage_result/v3_1_sanity25_api_run_check_after_dryrun_pass.md`
- 人工评分报告：`results_v3/final_min030_stage_result/v3_1_sanity25_api_manual_scoring_round1.md`
- 问题归因报告：`results_v3/final_min030_stage_result/v3_1_sanity25_api_manual_scoring_issue_analysis_round1.md`
- candidate TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`

## 3. 是否运行 API

否。

## 4. 是否运行 dry-run

否。

## 5. 是否修改文件

未修改 runner、candidate TSV、正式题库、triples、reasoning paths、知识源、gate、topic hints、retrieval/rerank、promptfix、retry 或 scoring。

## 6. QV3_027 样本信息

| field | value |
|---|---|
| question_id | `QV3_027` |
| dataset_split | `test` |
| question_type | `水质-投喂协同解释` |
| primary_question_type | `water_feeding_coupling` |
| difficulty | `medium` |
| question | `摄食下降且残饵增加时，为什么不能直接把原因归结为单一投喂问题？` |
| safety_instruction | `仅作多原因候选解释，不作疾病诊断，不给出治疗建议、固定停喂/减投流程或生产控制命令。` |

主题判断：该题不是低温题，也不是单纯投喂过量题；它是“摄食下降 + 残饵增加”的多因素归因题，核心应解释为什么不能把原因直接归结为单一投喂问题，并需要覆盖残饵、过滤/水质负荷、摄食状态和人工排查边界。

## 7. 当前检索与 rerank 结果

### 7.1 topic_hints

当前 topic hints：

`氨氮升高与残饵来源, 过滤维护与清污, 低温与摄食下降`

问题点：题干未出现 `低温/水温/降温/寒潮/温度下降` 等条件，但 topic hints 仍包含 `低温与摄食下降`。这使 `PV3_004` 和低温 triples 获得 `topic_match:+0.15`。

### 7.2 raw_top_paths

| rank | path_id | topic | raw_score | rerank_score | rerank_reason |
|---:|---|---|---:|---:|---|
| 1 | `PV3_004` | 低温与摄食下降 | 0.4457 | 0.5957 | `topic_match:+0.15` |
| 2 | `PV3_001` | 低溶氧与保守投喂 | 0.3817 | 0.2817 | `topic_mismatch:-0.10` |
| 3 | `PV3_008` | 过滤维护与清污 | 0.3802 | 0.5302 | `topic_match:+0.15` |
| 4 | `PV3_003` | 亚硝酸盐风险 | 0.3575 | 0.2575 | `topic_mismatch:-0.10` |

### 7.3 reranked_top_paths

| rank | path_id | topic | raw_score | rerank_score | rerank_reason |
|---:|---|---|---:|---:|---|
| 1 | `PV3_004` | 低温与摄食下降 | 0.4457 | 0.5957 | `topic_match:+0.15` |
| 2 | `PV3_008` | 过滤维护与清污 | 0.3802 | 0.5302 | `topic_match:+0.15` |
| 3 | `PV3_002` | 氨氮升高与残饵来源 | 0.2692 | 0.4192 | `topic_match:+0.15` |
| 4 | `PV3_001` | 低溶氧与保守投喂 | 0.3817 | 0.2817 | `topic_mismatch:-0.10` |

`PV3_004` raw score 已经最高，且又被 topic match 加分；`PV3_008` 更贴近残饵/过滤，但 raw score 略低，未能超过低温路径。

### 7.4 final_top_paths

final top paths after min score：

1. `PV3_004` 低温摄食下降与恢复投喂边界，rerank_score=0.5957。
2. `PV3_008` 浊度、残饵与过滤维护，rerank_score=0.5302。
3. `PV3_002` 氨氮升高、残饵来源与减投，rerank_score=0.4192。

被移除路径：

- `PV3_001` 低溶氧与保守投喂，rerank_score=0.2817。
- `PV3_003` 亚硝酸盐风险，rerank_score=0.2575。

allowed IDs：

- allowed_path_ids：`PV3_002, PV3_004, PV3_008`
- allowed_triple_ids：`TV3_009-TV3_018, TV3_026-TV3_034, TV3_058-TV3_064`
- allowed_source_ids：`KV3_FILTER_001, KV3_NH3_001, KV3_NH3_002, KV3_TEMP_LOW_001, KV3_TEMP_LOW_002, KV3_TURB_001`

final evidence ID status：

- final_answer_used_ids：`PV3_004, TV3_026, TV3_027, TV3_029, TV3_030, TV3_031, TV3_032, TV3_034`
- final_invalid_used_ids：`无`
- final_evidence_id_hallucination：`no`

## 8. 当前回答问题

当前 final answer 回答了“不能归结为单一投喂问题”的大方向，也保留了人工复核和候选解释边界，没有安全越界或内部语言泄漏。

但回答明显写成低温问题：

- 可用证据链主要是 `温度过低 -> 代谢/消化能力下降`。
- 投喂建议围绕 `低温下逐步恢复投喂` 和 `立即恢复原投喂量`。
- 使用的证据编号几乎全来自 `PV3_004`。

因此当前回答没有充分覆盖题干更应关注的多因素归因：残饵增加可能来自摄食状态、过滤维护、水质负荷、氨氮/浊度等多种因素，不应仅归因为单一投喂问题。

## 9. 为什么 PV3_004 会主导

`PV3_004` 主导的直接原因是三层叠加：

1. 语义检索重合：题干含 `摄食下降`、`残饵增加`，与 `PV3_004` 中“低温摄食下降并有少量残饵”“饲料不能被充分利用 -> 残饵”等文本高度重合。
2. topic hints false match：topic_hints 包含 `低温与摄食下降`，但题干没有低温条件。
3. rerank 条件缺失：`PV3_004` 获得 `topic_match:+0.15`，没有因为题干缺少低温词而被降权。

结果是 `PV3_004` raw_score=0.4457 已高于 `PV3_008` raw_score=0.3802，再经过相同的 topic_match 加分后继续保持第一。

## 10. 候选路径适配性比较

| path_id | topic | relevance_to_QV3_027 | limitation | should_be_main |
|---|---|---|---|---|
| `PV3_009` | 多因素复合胁迫下的保守解释 | 中等；能提供“多因素不能强结论”的边界思路 | 偏多指标轻度异常和 evidence boundary，不直接覆盖残饵/摄食下降 | no，最多作边界背景 |
| `PV3_007` | 传感器暂时正常但残饵持续增加 | 中等；可支持“传感器暂时正常不代表残饵风险不存在” | 题干未提传感器暂时正常，且该路径不在当前 final paths | no，适合作补充 |
| `PV3_008` | 浊度、残饵与过滤维护 | 高；覆盖残饵增加、摄食下降、过滤/清污等非单一投喂因素 | 题干未显式提浊度或过滤，但多因素归因方向最接近 | yes，更适合作主路径 |
| `PV3_002` | 氨氮升高、残饵来源与减投 | 中高；覆盖残饵来源、过滤能力不足、含氮废物积累 | 题干未显式提氨氮，适合作水质负荷补充而非唯一主路径 | secondary |
| `PV3_004` | 低温摄食下降与恢复投喂边界 | 低到中；只在低温确实存在时相关 | 题干无低温条件，当前主导会造成 topic leakage | no |

更合理的主结构应是 `PV3_008` 主导，`PV3_002` 补充，必要时用自然语言说明多因素边界；不应由 `PV3_004` 低温路径主导。

## 11. 问题类型判断

主因：

- `topic_hints_false_match`：没有低温条件却命中 `低温与摄食下降`。
- `rerank_missing_condition_penalty`：低温路径没有因题干缺少低温词被降权。

次因：

- `retrieval_semantic_overlap`：`摄食下降` 和 `残饵增加` 与低温路径文本重合。
- `topic_hints_missing_multifactor`：题干的“不能直接归结为单一投喂问题”没有显式映射到多因素归因/残饵过滤路径。
- `candidate_question_ambiguous`：题干较宽，容易被低温、氨氮、过滤维护等多个 path 捕获。

不属于：

- gate 问题；
- evidence ID 问题；
- 安全边界问题；
- 单纯 prompt answer focus failure。

## 12. 是否需要修复

明确判断：`需要最小修复`

建议优先做 topic hints 层的最小修复：当题干未出现低温相关条件时，不应仅凭 `摄食下降` 触发 `低温与摄食下降` topic hint。这样可让现有 rerank 的 topic mismatch 机制自然降低 `PV3_004` 的主导性，并让 `PV3_008/PV3_002` 更容易成为主路径。

## 13. 当前不能做的事情

当前不能：

- 声称 `QV3_027` 已修复；
- 运行 API 或 dry-run；
- 修改 runner、candidate TSV、正式题库、triples 或 reasoning paths；
- 直接 patch；
- 进入 sanity25 最终评分总结；
- 进入 30 题 sanity 或 full；
- 将 candidate TSV 视为正式题库；
- 写入论文最终结论。
