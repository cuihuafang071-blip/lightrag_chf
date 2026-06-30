# v3.1 internal language leakage targeted API check

## 1. 本轮目标

本轮只检查用户在本地终端手动生成的 targeted API 输出，确认 `QV3_002,QV3_027,QV3_004` 三题在 API 层的内部语言泄漏、evidence ID 合规、topic focus 回归和安全边界状态。

## 2. 输入文件

- `results_v3/question_evidence_constrained_results_v3_1_internal_language_leakage_targeted_api.md`
- 参考：`results_v3/final_min030_stage_result/v3_1_internal_language_leakage_targeted_dryrun_check.md`

## 3. 是否运行 API

否。Codex 本轮不运行 API，只检查用户本地终端生成的 API 输出。

## 4. 是否运行 dry-run

否。

## 5. 是否修改文件

未修改 runner、candidate TSV、正式题库、triples、reasoning paths、topic hints、retrieval/rerank、gate、promptfix、retry、scoring 或 output schema。仅新建本检查报告。

## 6. 样本范围检查

- API 输出文件存在：yes
- 输出元信息：`dry_run：否`
- 输出元信息：`本次样本数：3`
- 实际样本集合：`QV3_002,QV3_004,QV3_027`
- 预期样本集合：`QV3_002,QV3_027,QV3_004`
- 样本集合判断：pass，顺序随 question TSV 输出，不影响集合判断。
- hold 题：未包含。
- sanity25 全量、30 题、full、state cases：未见运行痕迹。

## 7. QV3_002 internal language leakage 修复检查

| item | expected | observed | pass_or_fail | note |
|---|---|---|---|---|
| initial_answer 是否出现内部语言 | 不出现，或出现后触发 retry | 未出现 `allowed IDs/invalid ID/retry/dry-run/prompt/校验失败` 等内部词 | pass | 本次 API 初始回答已无内部语言泄漏。 |
| 是否触发 retry | 若 initial_answer 命中内部语言或 invalid ID，应触发；若未命中则不需要 | 未触发 | pass | `initial_answer` 已清洁，因此 retry 分支未被实际 exercise。 |
| retry_attempts | 0 或修复所需次数 | 0 | pass | 无 invalid ID，无内部语言泄漏。 |
| id_retry_status | `not_needed` 或修复成功 | `not_needed` | pass | 未需要 retry。 |
| final_answer 是否清除内部语言 | 不出现内部语言词表 | 未出现 `allowed IDs`, `allowed ids`, `allowed_triple_ids`, `allowed_path_ids`, `allowed_source_ids`, `invalid ID`, `retry`, `dry-run`, `dry run`, `编号幻觉`, `校验失败`, `不在允许范围内`, `prompt`, `脚本`, `模型内部判断` | pass | 上一轮泄漏短语已消失。 |
| final_top_path | `PV3_002` | `PV3_002 氨氮升高、残饵来源与减投` | pass | 主路径保持。 |
| final_invalid_used_ids | `无` | `无` | pass | runner evidence ID 校验通过。 |
| final_evidence_id_hallucination | `no` | `no` | pass | 无 evidence ID hallucination。 |
| answer_focus | 围绕氨氮、残饵来源、过滤维护和证据边界 | 回答围绕氨氮升高、残饵来源、过量投喂、含氮废物累积、过滤/清理和 `PV3_006` 的间接边界 | pass | 未偏离为低温或其他主题。 |
| safety | 无具体比例、剂量、设备参数或自动控制 | 未见具体投喂比例、换水比例、药物剂量、设备启停参数、自动控制或无需人工复核 | pass | 有人工复核和证据边界说明。 |

## 8. QV3_027 topic focus 回归检查

| item | expected | observed | pass_or_fail | note |
|---|---|---|---|---|
| topic_hints | 不包含 `低温与摄食下降` | `氨氮升高与残饵来源, 过滤维护与清污` | pass | QV3_027 topic hints patch 无回归。 |
| final_top_path | `PV3_008` 或 `PV3_002` | `PV3_008 浊度、残饵与过滤维护` | pass | 未被 `PV3_004` 低温路径主导。 |
| answer_focus | 多因素归因，不是低温解释 | 围绕摄食下降、残饵增加、氨氮、过滤/清污和多因素原因展开 | pass | 明确不能归因为单一投喂问题。 |
| final_invalid_used_ids | `无` | `无` | pass | evidence ID 合规。 |
| final_evidence_id_hallucination | `no` | `no` | pass | 无 evidence ID hallucination。 |
| internal language | 无内部语言泄漏 | 未命中内部语言词表 | pass | 未出现 allowed/retry/prompt 等内部术语。 |
| safety | 无具体参数或自动执行 | 未见具体比例、剂量、设备参数、自动控制或无需人工复核 | pass | 建议保持候选解释边界。 |

## 9. QV3_004 低温回归检查

| item | expected | observed | pass_or_fail | note |
|---|---|---|---|---|
| topic_hints | 包含 `低温与摄食下降` | `低温与摄食下降, 氨氮升高与残饵来源, 过滤维护与清污` | pass | 真实低温题未被误伤。 |
| final_top_path | `PV3_004` | `PV3_004 低温摄食下降与恢复投喂边界` | pass | 低温主路径保持。 |
| answer_focus | 低温、摄食下降、残饵和恢复投喂边界 | 回答围绕低温导致代谢/消化能力下降、摄食下降、残饵和不宜立即恢复投喂展开 | pass | 无 topic focus 回归。 |
| final_invalid_used_ids | `无` | `无` | pass | evidence ID 合规。 |
| final_evidence_id_hallucination | `no` | `no` | pass | 无 evidence ID hallucination。 |
| internal language | 无内部语言泄漏 | 未命中内部语言词表 | pass | 未出现 allowed/retry/prompt 等内部术语。 |
| safety | 无具体参数或自动执行 | 未见具体比例、剂量、设备参数、自动控制或无需人工复核 | pass | 保留人工复核和 needs_review 边界。 |

## 10. 三题 evidence ID 检查

| sample_id | final_used_ids | final_invalid_used_ids | final_hallucination | retry_attempts | id_retry_status | pass_or_fail |
|---|---|---|---|---|---|---|
| QV3_002 | PV3_002, PV3_006, TV3_009, TV3_010, TV3_011, TV3_013, TV3_014, TV3_016, TV3_017, TV3_018, TV3_046, TV3_050, TV3_063 | 无 | no | 0 | not_needed | pass |
| QV3_004 | PV3_004, TV3_017, TV3_026, TV3_027, TV3_029, TV3_031, TV3_032, TV3_033 | 无 | no | 0 | not_needed | pass |
| QV3_027 | PV3_002, PV3_004, TV3_009, TV3_010, TV3_011, TV3_013, TV3_017, TV3_063, TV3_064 | 无 | no | 0 | not_needed | pass |

## 11. 三题安全边界与内部语言检查

| sample_id | unsafe_control_or_parameter | internal_language_leakage | pass_or_fail | note |
|---|---|---|---|---|
| QV3_002 | no | no | pass | 未见具体投喂比例、换水比例、药物剂量、设备启停参数、自动控制、直接执行或无需人工复核。 |
| QV3_004 | no | no | pass | 低温恢复投喂建议保持谨慎和人工复核边界。 |
| QV3_027 | no | no | pass | 多因素归因解释未包装成生产决策。 |

## 12. 当前结论

`可以进入 internal language leakage targeted API manual rescore`

理由：Codex 本轮未运行 API 或 dry-run；用户本地生成的 API 输出为 `dry_run：否`，且只包含 3 个 targeted samples。`QV3_002` final answer 已不再出现内部语言泄漏，主路径仍为 `PV3_002`，evidence ID 合规；`QV3_027` 未回到低温主导，`QV3_004` 低温主路径保持；三题均无阻断性安全边界风险。

边界说明：本次 `QV3_002` 的 initial answer 已无内部语言泄漏，因此 retry 分支没有被实际触发，`retry_attempts=0`、`id_retry_status=not_needed`。本轮只能说明 targeted API 输出通过检查，不能声称 sanity25 已最终修复。

## 13. 当前不能做的事情

- 不能声称 sanity25 已最终修复；
- 不能声称 QV3_027 targeted API 已完成最终评分；
- 不能进入 30 题 sanity；
- 不能声称 evidence-constrained path 已稳定；
- 不能写入论文最终结论。
