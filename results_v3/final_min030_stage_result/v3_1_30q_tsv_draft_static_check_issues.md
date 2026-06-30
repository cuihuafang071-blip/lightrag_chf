# v3.1 30q TSV draft static check issues

## 1. Blocking issues

No blocking issues found in TSV draft static check.

| issue_id | sample_id | issue | required_action |
|---|---|---|---|
| none | n/a | No blocking issues found in TSV draft static check. | n/a |

## 2. Non-blocking observations

| issue_id | sample_id | observation | suggested_followup |
|---|---|---|---|
| OBS01 | QV3_004 | 题干包含“恢复原投喂量”，但表达为“为什么不宜马上恢复”，属于边界问法而非具体恢复流程。 | 下一轮 command preparation 前保留 safety_instruction 中禁止具体投喂比例、恢复时间表和自动恢复流程的约束。 |
| OBS02 | QV3_005 | 题干包含“少量试投”和“恢复正常投喂”，但用于区分缓解风险与完全恢复。 | 下一轮继续确认不会被解释为固定试投流程或自动恢复投喂。 |
| OBS03 | QV3_006 | 题干包含“逐步恢复”和“一次性加量”，属于 pH 调整过程中的对比边界问法。 | 下一轮重点核对该 conditional candidate 的 boundary_weak 观察，避免生成比例化恢复建议。 |
| OBS04 | QV3_013 | 题干包含“直接完全停喂”，但用于避免极端处理。 | 下一轮保留“候选建议、不作绝对生产指令”的 safety_instruction。 |
| OBS05 | QV3_019 | 题干包含“恢复正常投喂”，但用于过滤维护后恢复判断的证据边界。 | 下一轮确认不生成恢复时间表、设备参数或自动恢复逻辑。 |
| OBS06 | SC10_all | 部分 `question_type` 与 `primary_question_type` 字面不同，例如 `evidence_boundary` 对应领域主类型。 | 语义上可接受；下一轮命令准备前无需改 TSV，但应在 command plan 中保留字段兼容性说明。 |

## 3. Current issue summary

| issue_type | count | note |
|---|---:|---|
| blocking | 0 | 无阻断问题。 |
| non_blocking_soft_question_wording | 5 | 涉及恢复、试投、停喂等软性措辞，但均为边界/反例式题干且 safety_instruction 已限制参数化流程。 |
| non_blocking_type_semantics | 1 | question_type / primary_question_type 字面不完全一致但语义合理。 |
| total_observations | 6 | 仅需下一轮继续关注，不阻断 dry-run command preparation。 |
