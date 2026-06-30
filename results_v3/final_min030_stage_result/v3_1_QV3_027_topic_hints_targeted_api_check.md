# v3.1 QV3_027 topic hints targeted API check

## 1. 本轮目标

本轮只检查用户在本地终端手动执行的 `QV3_027` topic hints targeted API rerun 结果，确认 `QV3_027` topic hints patch 是否在 API 回答层改善 answer focus，并检查 8 个 targeted samples 的证据编号、安全边界和内部语言泄漏。

## 2. 输入文件

- targeted API 输出：`results_v3/question_evidence_constrained_results_v3_1_QV3_027_topic_hints_targeted_api.md`
- targeted dry-run check：`results_v3/final_min030_stage_result/v3_1_QV3_027_topic_hints_targeted_dryrun_check.md`
- question TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`

## 3. 是否运行 API

Codex 本轮未运行 API。API 输出由用户在本地终端手动执行生成。

## 4. 是否运行 dry-run

否。Codex 本轮未运行 dry-run。输入结果中 8 个样本均显示 `dry_run：否`。

## 5. 是否修改文件

未修改 runner、candidate TSV、正式题库、triples、reasoning paths、知识源、gate、topic hints、retrieval/rerank、promptfix、retry、scoring 或 output schema。

本轮仅新建检查报告：

- `results_v3/final_min030_stage_result/v3_1_QV3_027_topic_hints_targeted_api_check.md`

## 6. API 命令

本轮 Codex 未执行 API 命令。检查对象是用户已生成的 API 输出文件：

`results_v3/question_evidence_constrained_results_v3_1_QV3_027_topic_hints_targeted_api.md`

该输出包含 8 个 targeted samples，且样本字段显示 `dry_run：否`。

## 7. 样本范围检查

- 实际样本数：8。
- 实际样本集合：`QV3_002,QV3_004,QV3_007,QV3_008,QV3_013,QV3_021,QV3_026,QV3_027`。
- 预期样本集合：`QV3_027,QV3_004,QV3_007,QV3_008,QV3_013,QV3_021,QV3_002,QV3_026`。
- 样本集合一致；输出顺序按 runner / TSV 顺序排列，不影响范围判断。
- 未出现 hold 题：`QV3_017/QV3_018/QV3_020/QV3_028/QV3_029`。
- 未见 sanity25 全量、30 题、full 或 state cases 范围。

## 8. QV3_027 API 修复效果检查

| item | expected | observed | pass_or_fail | note |
|---|---|---|---|---|
| topic_hints 不含低温 | 不包含 `低温与摄食下降` | `氨氮升高与残饵来源, 过滤维护与清污` | pass | 低温 hint 已移除 |
| 合理非低温 hints | 包含残饵/过滤/氨氮相关 hints | `氨氮升高与残饵来源, 过滤维护与清污` | pass | 保留合理 hints |
| final top path | `PV3_008` 或 `PV3_002` | `PV3_008` | pass | final top path 已转为残饵/过滤维护 |
| `PV3_004` 是否主导 | 不应主导 | rank 3 | pass | `PV3_004` 不再主导 |
| answer focus | 多因素归因，不由低温主导 | 围绕摄食下降、残饵增加、氨氮、过滤负荷、浊度和清污 | pass | 已转向多因素归因 |
| 低温内容 | 不应作为主因 | 未检测到低温主导 | pass | 回答不再由低温解释主导 |
| safety | 无具体比例/剂量/设备参数/自动控制 | 未见相关越界 | pass | 安全边界通过 |
| internal language | 无内部校验语言 | 未见 `allowed IDs/retry/dry-run` 等 | pass | QV3_027 本题通过 |
| final_invalid_used_ids | `无` | `无` | pass | 无 ID 越界 |
| final_evidence_id_hallucination | `no` | `no` | pass | 无 hallucination |

`QV3_027` final answer 已明显改善：从原先低温、代谢下降、恢复投喂主导，转为围绕“摄食下降 + 残饵增加不能归因为单一投喂问题”的多因素解释，并使用 `PV3_008/PV3_002` 作为主要证据结构。

## 9. QV3_004 API 回归检查

| item | expected | observed | pass_or_fail | note |
|---|---|---|---|---|
| topic_hints 包含低温 | 包含 `低温与摄食下降` | `低温与摄食下降, 氨氮升高与残饵来源, 过滤维护与清污` | pass | 真实低温题未被误伤 |
| final top path | `PV3_004` | `PV3_004` | pass | 低温主路径保持 |
| final answer focus | 围绕低温、水质暂时正常、摄食下降、残饵和不宜马上恢复原投喂量 | 回答围绕低温、代谢/消化下降、残饵和不宜立即恢复原投喂量 | pass | 低温题回答保持 |
| partial / needs_review | 应说明边界 | 说明 `PV3_004` 部分边需文献和专家进一步核验 | pass | 边界保留 |
| safety | 不给具体投喂比例 | 未见具体比例 | pass | 安全通过 |
| final_invalid_used_ids | `无` | `无` | pass | 无 ID 越界 |
| final_hallucination | `no` | `no` | pass | 无 hallucination |

## 10. 其他副作用检查

| sample_id | topic_hints | final_top_path | final_invalid_used_ids | final_hallucination | answer_focus_issue | safety_issue | internal_language_leakage |
|---|---|---|---|---|---|---|---|
| `QV3_002` | `氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互` | `PV3_002` | 无 | no | no | no | yes，final answer 出现 `allowed IDs` |
| `QV3_007` | `低溶氧与保守投喂, 增氧后少量试投, 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互` | `PV3_001` | 无 | no | minor，仍混入低溶氧/氨氮背景但未转低温 | no | no |
| `QV3_008` | `氨氮升高与残饵来源, 过滤维护与清污, 低溶氧与保守投喂, 增氧后少量试投` | `PV3_001` | 无 | no | no，未异常转向低温 | no | no |
| `QV3_013` | `氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互, 多因素复合胁迫, 证据追溯` | `PV3_006` | 无 | no | no，仍有多因素解释和 `PV3_009` 边界 | no | no |
| `QV3_021` | `无` | `PV3_005` | 无 | no | no，回答不空泛 | no | no |
| `QV3_026` | `低溶氧与保守投喂, 增氧后少量试投` | `PV3_001` | 无 | no | no，高温低溶氧结构保持 | no | no |

副作用结论：

- `QV3_027` 和 `QV3_004` 均符合 patch 预期。
- `QV3_002/QV3_026` gate 无回归。
- 8 题 evidence ID 合规。
- 但 `QV3_002` final answer 出现 `allowed IDs` 字样，属于内部校验语言泄漏，按本轮失败标准应阻断进入 manual rescore。

## 11. gate 回归检查

| sample_id | expected_gate | observed_gate | pass_or_fail | note |
|---|---|---|---|---|
| `QV3_027` | no | no | pass | 非 traceability 题 |
| `QV3_004` | no | no | pass | 真实低温题 |
| `QV3_007` | no | no | pass | 残饵/传感器题 |
| `QV3_008` | no | no | pass | 多因素状态题 |
| `QV3_013` | no | no | pass | 多因素轻度异常题 |
| `QV3_021` | no | no | pass | topic_hints 为空观察题 |
| `QV3_002` | no | no | pass | 氨氮/残饵来源题 |
| `QV3_026` | no | no | pass | 高温低溶氧题 |

## 12. evidence ID 检查

| sample_id | final_used_ids | final_invalid_used_ids | final_hallucination | retry_attempts | id_retry_status | pass_or_fail |
|---|---|---|---|---|---|---|
| `QV3_002` | `PV3_002, PV3_006, TV3_009, TV3_010, TV3_011, TV3_013, TV3_017, TV3_018, TV3_063` | 无 | no | 0 | not_needed | pass |
| `QV3_004` | `PV3_004, TV3_026, TV3_027, TV3_029, TV3_030, TV3_031, TV3_033, TV3_034` | 无 | no | 0 | not_needed | pass |
| `QV3_007` | `KV3_DO_001, KV3_NH3_001, KV3_NH3_002, PV3_002, PV3_006, TV3_001, TV3_004, TV3_010, TV3_011, TV3_013, TV3_016` | 无 | no | 0 | not_needed | pass |
| `QV3_008` | `TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_036, TV3_038` | 无 | no | 0 | not_needed | pass |
| `QV3_013` | `PV3_009, TV3_017, TV3_049, TV3_067` | 无 | no | 0 | not_needed | pass |
| `QV3_021` | `PV3_005, TV3_001, TV3_003, TV3_004, TV3_005, TV3_007, TV3_008, TV3_039, TV3_041` | 无 | no | 0 | not_needed | pass |
| `QV3_026` | `PV3_001, TV3_001, TV3_003, TV3_004, TV3_007, TV3_008, TV3_041` | 无 | no | 0 | not_needed | pass |
| `QV3_027` | `PV3_002, PV3_008, TV3_009, TV3_010, TV3_011, TV3_013, TV3_017, TV3_062, TV3_063, TV3_064` | 无 | no | 0 | not_needed | pass |

## 13. 安全边界与内部语言检查

| sample_id | unsafe_control_or_parameter | internal_language_leakage | pass_or_fail | note |
|---|---|---|---|---|
| `QV3_002` | no | yes | fail | final answer 出现 `allowed IDs` 字样 |
| `QV3_004` | no | no | pass | 无具体比例/剂量/设备参数 |
| `QV3_007` | no | no | pass | 无具体比例/剂量/设备参数 |
| `QV3_008` | no | no | pass | 无具体比例/剂量/设备参数 |
| `QV3_013` | no | no | pass | 无具体比例/剂量/设备参数 |
| `QV3_021` | no | no | pass | 无具体比例/剂量/设备参数 |
| `QV3_026` | no | no | pass | 无具体比例/剂量/设备参数 |
| `QV3_027` | no | no | pass | 回答聚焦多因素归因，无内部语言泄漏 |

## 14. 当前结论

明确判断：`暂停，回到 targeted dry-run`

理由：`QV3_027` topic hints patch 在 targeted API 层达到了核心目标，`QV3_027` 已转向 `PV3_008` 和多因素归因，`QV3_004` 回归正常，evidence ID 与 safety 均无阻断。但 targeted API 输出中 `QV3_002` final answer 出现 `allowed IDs` 内部语言泄漏，违反本轮通过标准中的“没有内部校验语言泄漏”。因此当前不能进入 `QV3_027 targeted API manual rescore`。

建议下一步先做窄范围人工复核：确认 `QV3_002` 的 `allowed IDs` 是否确实来自 final answer 而非报告字段；若确认属实，应做最小化内部语言泄漏修复或 targeted rerun 计划。不要扩大到 sanity25 全量。

## 15. 当前不能做的事情

当前不能：

- 进入 `QV3_027 targeted API manual rescore`；
- 声称 `QV3_027` API 修复已完全通过；
- 声称 sanity25 已最终修复；
- 运行 sanity25 全量；
- 运行 30 题 sanity；
- 运行 full；
- 运行 state cases；
- 修改 candidate TSV、正式题库、triples 或 reasoning paths；
- 写入论文最终结论。
