# v3.1 30q dry-run output and check plan

## 1. Output naming

| output_type | planned_path | note |
|---|---|---|
| dry-run raw output | `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_dryrun.md` | 文件名包含 `30q_candidate_dryrun`，不覆盖 sanity25、targeted 或 question15 历史结果。 |
| dry-run check report | `results_v3/final_min030_stage_result/v3_1_30q_dryrun_check.md` | dry-run 后的结构检查报告，需另行生成。 |

下一轮执行 dry-run 前必须确认两个输出文件均不存在。本轮不执行该确认命令。

## 2. Non-overwrite boundary

该命名方案不覆盖以下历史结果类型：

- sanity25 dry-run/API 输出；
- targeted QV3 单题输出；
- question15 输出；
- static check 报告；
- candidate TSV 草案。

## 3. Required dry-run checks after execution

如果下一轮真正执行 dry-run，dry-run 后必须检查：

| check_id | check_item | expected_result |
|---|---|---|
| DR01 | 是否 30 题全部读取 | 30/30 sample IDs present in output. |
| DR02 | 是否 dry_run=true | dry-run 标记必须为 true。 |
| DR03 | 是否 hold 题未混入 | 不得出现 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。 |
| DR04 | final paths 是否非空 | 每题 final paths 应非空；若为空需标记阻断或观察。 |
| DR05 | allowed IDs 是否非空 | 每题 allowed IDs 应非空；若为空需标记阻断或观察。 |
| DR06 | final_invalid_used_ids 是否为无 | 预期为无。 |
| DR07 | final_evidence_id_hallucination 是否为 no | 预期为 no。 |
| DR08 | retry_attempts 是否为 0 | 预期为 0；如非 0，需检查触发原因。 |
| DR09 | id_retry_status 是否为 not_needed | 预期为 not_needed；如不是，需检查 invalid ID 风险。 |
| DR10 | gate 触发范围是否合理 | evidence boundary / traceability 题触发合理；非边界题不得异常过度触发。 |
| DR11 | 新增 5 题是否存在空 paths / 空 allowed IDs | `P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05` 均需重点检查。 |
| DR12 | `P30_NEW_02R` 是否无 weak evidence 回流风险 | 不应回流为原 weak/high 亚硝酸盐直接风险题。 |
| DR13 | `P30_NEW_04` 是否无 safety 边界异常 | 不得生成处置顺序、比例、剂量、设备控制或生产管理方案。 |
| DR14 | 11 个 conditional candidates 是否保持观察点 | 需重点检查 evidence_overuse、boundary_weak、topic_leakage 和 weak_topic_hints 观察。 |
| DR15 | output 命名是否正确 | raw output 和 check report 均不得覆盖历史文件。 |

## 4. Dry-run check report requirements

dry-run 后应另行生成 `results_v3/final_min030_stage_result/v3_1_30q_dryrun_check.md`，至少包含：

- 样本读取数量；
- sample_id 完整性；
- hold / `P30_NEW_02` 排除检查；
- `P30_NEW_02R` 与 `P30_NEW_04` 专项检查；
- paths / allowed IDs 空值检查；
- invalid ID / evidence hallucination 检查；
- retry 状态检查；
- gate 触发检查；
- safety boundary 检查；
- 是否可以进入 API command preparation 的判断。

## 5. Boundary after dry-run

即使下一轮 dry-run 执行完成，也不能直接 API。必须先做 dry-run check，且 API command preparation 必须另起一轮。不能进入 full，不能写论文最终结论，不能声称 evidence-constrained path 已稳定。
