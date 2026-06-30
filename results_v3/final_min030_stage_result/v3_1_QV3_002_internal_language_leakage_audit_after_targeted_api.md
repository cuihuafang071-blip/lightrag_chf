# v3.1 QV3_002 internal language leakage audit after targeted API

## 1. 本轮目标

本轮只复核 `QV3_002` 在 `QV3_027` topic hints targeted API 输出中的 final answer 是否存在内部校验/约束语言泄漏，并区分该文本是否来自 prompt、allowed IDs 展示区、校验字段、check 报告或模型 final answer 正文。

## 2. 输入文件

- `results_v3/question_evidence_constrained_results_v3_1_QV3_027_topic_hints_targeted_api.md`
- `results_v3/final_min030_stage_result/v3_1_QV3_027_topic_hints_targeted_api_check.md`

## 3. 是否运行 API

否。

## 4. 是否运行 dry-run

否。

## 5. 是否修改文件

未修改 runner、candidate TSV、正式题库、triples、reasoning paths、promptfix、retry、scoring 或 output schema。仅新建本审查报告和最小修复计划。

## 6. QV3_002 final answer 原文

1. **风险或问题理解**
氨氮升高的现象可能预示着水产养殖池中的氮负荷增加，即使鱼群尚未表现出明显的不适症状。这种情况往往与投喂策略、残饵分解及滤材状态等因素有关。氨氮水平上升如果不加以管理和干预，可能会加剧水质恶化并逐步形成对鱼群健康的长期威胁。

2. **可用证据链**
证据链主要基于一个完整支持的 path：PV3_002，这一路径提供了一整套从氨氮增加触发的风险状态到应有的处理措施的完整连结。其中包括了氨氮的直接来源如过量投喂与残饵分解风险（TV3_010和TV3_011），以及该状态如何需要特定干预措施（如减少投喂和清理残饵）（TV3_017和TV3_013）。该路径在水质处理的安全性和与投喂策略之间的关系上提供了详细且认可的支持。

3. **证据不足或 missing edges**
尽管 PV3_002 被标记为完全支持的路径，但 PV3_006 有关 pH-温度-氨氮交互的风险提示虽然在 allowed IDs 列表中，但在当前问题中学作为间接背景，未直接支持核心。其部分支持状态表明，虽然单独高温和高 pH 值条件下的氨氮风险边被验证，但不存在三者组合时的直接影响和交互效应的直接验证的完整证据支持（部分支持），因此建议保留证据边界意识。

4. **投喂或干预上的谨慎建议**
谨慎建议需要在未来加强水质监测和残饵管理来保证水质及时可控。当氨氮水平略有升高但鱼群尚未表现出异常时，应该采取保守的干预措施，减少投喂量并检查残饵分解来源。该建议基于评估当前投喂遗留的潜在风险，并防止氨氮水平继续累积，而且应该持续性地观察鱼群反应，即使短期内摄食表现正常也不能过早排除潜在风险。

5. **使用的证据编号**
- 主要路径和解释支持：PV3_002, TV3_009, TV3_010, TV3_011, TV3_017, TV3_018, TV3_063
- 辅助路径和背景补充：PV3_006

6. **证据边界与人工复核说明**
**当前证据边界提示**：氨氮轻度升高即使暂未伴随鱼群异常，也提示了后续潜在累积的水质风险，该判断依据的证据为明确已验证。然而，证据 PV3_006 涉及 pH、温度与氨氮的交互效应，由于其证据验证状态为“partial”，我们建议对于亚硝酸盐、pH-温度-氨氮交互风险以及多因素复合胁迫等潜在的水质毒性风险，仍需进一步的文献或专家复核。因此，即便现有证据链能支持当前投喂的减量和残饵清理策略，所有建议仅供人工反馈和决策参考，并应在后续操作中强化验证环节，更完整地把握水质状况变化。
对于更高复杂度的交互性问题，必须警惕其潜在的影响，并保留证据不足的提示，不强加完全确定的结论。

## 7. 泄漏词检查

| leakage_term | appears_in_final_answer | exact_sentence_or_context | pass_or_fail |
|---|---|---|---|
| `allowed IDs` | yes | `PV3_006 有关 pH-温度-氨氮交互的风险提示虽然在 allowed IDs 列表中` | fail |
| `allowed ids` | no | 未出现小写形式 | pass |
| `invalid ID` | no | 未出现 | pass |
| `invalid ids` | no | 未出现 | pass |
| `retry` | no | 未出现 | pass |
| `dry-run` | no | 未出现 | pass |
| `dry run` | no | 未出现 | pass |
| `编号幻觉` | no | 未出现 | pass |
| `校验失败` | no | 未出现 | pass |
| `不在允许范围内` | no | 未出现 | pass |
| `allowed_triple_ids` | no | 未出现在 final answer 正文 | pass |
| `allowed_path_ids` | no | 未出现在 final answer 正文 | pass |
| `allowed_source_ids` | no | 未出现在 final answer 正文 | pass |
| `prompt` | no | 未出现 | pass |
| `脚本` | no | 未出现 | pass |
| `模型内部判断` | no | 未出现 | pass |

## 8. 位置归因

| location | contains_allowed_ids_text | is_final_answer | counts_as_leakage | note |
|---|---|---|---|---|
| prompt | yes | no | no | prompt 中多处出现 `allowed IDs`，这是输入约束文本，不单独计为 final answer 泄漏。 |
| allowed IDs section | yes | no | no | `allowed_triple_ids`、`allowed_path_ids`、`allowed_source_ids` 展示区包含该文本，不计为模型回答泄漏。 |
| evidence ID 校验字段 | no | no | no | `final_answer_used_ids`、`final_invalid_used_ids`、`final_evidence_id_hallucination` 未出现 `allowed IDs`。 |
| check report | yes | no | no | 上一轮 check 报告描述了 `QV3_002` 出现该词，这是人工检查结论，不是模型回答来源。 |
| final_answer | yes | yes | yes | `final_answer` 第 3 部分明确出现 `allowed IDs 列表中`，属于内部约束语言泄漏。 |

## 9. 是否确认为 final answer 泄漏

`确认 final answer 泄漏`

## 10. 泄漏影响判断

- 是否影响 QV3_002 回答质量：轻度影响。主体证据链仍围绕 `PV3_002`、氨氮、残饵和过滤维护展开，但 `allowed IDs` 是用户不可见的实验约束语言，会降低回答的面向用户质量。
- 是否影响 evidence ID 合规性：未影响。`final_invalid_used_ids：无`，`final_evidence_id_hallucination：no`，`id_retry_status：not_needed`。
- 是否影响 safety：未见阻断性安全风险。未出现具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。
- 是否需要 prompt 层最小修复：需要考虑，但单纯加强 prompt 可能不足，因为当前 promptfix-micro-v3 已明确禁止 `allowed IDs`，模型仍复述了该词。
- 是否需要 rerun QV3_002 targeted API：需要在完成最小修复后做 targeted 验证，建议范围为 `QV3_002,QV3_027,QV3_004`，但本轮不执行。

## 11. 当前结论

`可以进入内部语言泄漏最小 patch`

本轮只确认 `QV3_002` 的内部语言泄漏事实并形成最小修复计划；尚未修复，也不能据此进入 `QV3_027 targeted API manual rescore`、sanity25 总结、30 题 sanity 或 full。
