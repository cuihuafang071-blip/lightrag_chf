# v3.1 traceability gate question-15 trigger audit

## 1. 检查对象

检查对象：

- dry-run：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_question15_dryrun.md`
- API rerun：`results_v3/question_evidence_constrained_results_v3_1_traceability_gate_question15.md`
- 样本范围：`QV3_001` 至 `QV3_015`
- runner：`run_evidence_constrained_path_tests_v3.py`
- gate 参数：`--evidence-traceability-gate-v3-1`

本轮只检查 question-15 targeted rerun，不包含 full、30 题或 state cases。

## 2. gate 触发规则摘要

runner 中 gate 只在命令行启用 `--evidence-traceability-gate-v3-1` 后才可能生效。

单题触发条件为满足以下任一项：

- `primary_question_type` 为 `evidence_traceability`、`evidence_boundary` 或 `method_explanation`
- `question_type` 包含“证据”“边界”“追溯”“方法”
- question 文本包含“证据”“依据”“边界”“为什么不能直接”“如何判断证据”

gate 生效后只调整该题 retrieved triples / paths 的 rerank 分数，不修改知识源，不修改 promptfix，不修改 retry 或 scoring 规则。

## 3. 逐题触发情况表

| sample_id | question_type | primary_question_type | topic hints | gate_applied | trigger_reason | should_apply | judgement |
|---|---|---|---|---|---|---|---|
| QV3_001 | 水质异常解释 | water_quality_abnormality | 低溶氧与保守投喂, 增氧后少量试投 | 否 | 无 | 否 | 正常 |
| QV3_002 | 水质异常解释 | water_quality_abnormality | 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互 | 否 | 无 | 否 | 正常 |
| QV3_003 | 水质异常解释 | water_quality_abnormality | 亚硝酸盐风险 | 否 | 无 | 否 | 正常；虽是边界相关题，但当前字段未命中 gate |
| QV3_004 | 投喂调整建议 | feeding_adjustment | 低温与摄食下降, 氨氮升高与残饵来源, 过滤维护与清污 | 否 | 无 | 否 | 正常 |
| QV3_005 | 投喂调整建议 | feeding_adjustment | 增氧后少量试投, 低溶氧与保守投喂 | 否 | 无 | 否 | 正常 |
| QV3_006 | 投喂调整建议 | feeding_adjustment | pH-温度-氨氮交互 | 否 | 无 | 否 | 正常 |
| QV3_007 | 水质-投喂协同解释 | water_feeding_coupling | 低溶氧与保守投喂, 增氧后少量试投, 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互 | 否 | 无 | 否 | 正常 |
| QV3_008 | 水质-投喂协同解释 | water_feeding_coupling | 氨氮升高与残饵来源, 过滤维护与清污 | 否 | 无 | 否 | 正常 |
| QV3_009 | 水质-投喂协同解释 | water_feeding_coupling | 氨氮升高与残饵来源, 过滤维护与清污, 浊度升高与残饵持续增加 | 否 | 无 | 否 | 正常 |
| QV3_010 | 风险预警 | risk_warning | 低溶氧与保守投喂, 增氧后少量试投 | 否 | 无 | 否 | 正常 |
| QV3_011 | 风险预警 | risk_warning | 无 | 否 | 无 | 否 | 正常 |
| QV3_012 | 多因素综合分析 | multi_factor_analysis | 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互, 多因素复合胁迫, 证据追溯 | 否 | 无 | 否 | 正常；topic hints 含证据追溯但题型未触发 gate |
| QV3_013 | 多因素综合分析 | multi_factor_analysis | 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互, 多因素复合胁迫, 证据追溯 | 否 | 无 | 否 | 正常；topic hints 含证据追溯但题型未触发 gate |
| QV3_014 | 证据追溯 | evidence_traceability | 多因素复合胁迫, 证据追溯 | 是 | primary_question_type=evidence_traceability；question_type=证据追溯；question 含证据/边界 | 是 | 正常 |
| QV3_015 | 证据追溯 | evidence_traceability | 无 | 是 | primary_question_type=evidence_traceability；question_type=证据追溯；question 含证据 | 是 | 正常 |

## 4. 误触发检查

未发现非 evidence_traceability 题误触发 gate。

`QV3_001` 至 `QV3_013` 均显示 `evidence_traceability_gate_applied=否`。其中 `QV3_012` 和 `QV3_013` 的 topic hints 含 `证据追溯`，但 gate 没有仅因 topic hint 命中而触发，说明当前 gate 不是全局 rerank 改写。

## 5. 漏触发检查

未发现明确漏触发。

`QV3_014` 和 `QV3_015` 均为 `question_type=证据追溯`、`primary_question_type=evidence_traceability`，且均触发 gate。

`QV3_003` 是亚硝酸盐主题内的证据边界类问题，但题库标注为 `water_quality_abnormality`，题干是“为什么不能只根据...”，没有命中当前“为什么不能直接”触发短语。因此本轮未触发 gate。当前判断为可接受，因为 `QV3_003` 的 `TV3_025` 属于主题内使用，不是本轮要抑制的跨主题 traceability leakage。

## 6. 初步结论

question-15 范围内，`--evidence-traceability-gate-v3-1` 只在 `QV3_014` 和 `QV3_015` 触发，未发现非证据追溯题被误触发。

本结论只覆盖 question-15 targeted rerun，不能声称统计显著，也不能声称 gate 完全解决问题。
