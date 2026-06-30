# v3.1 30q static check plan

## 1. Scope

本文件只制定下一轮 static check 计划。本轮不运行 API、不运行 dry-run、不运行 30 题 sanity、不运行 sanity25 全量、不运行 full、不修改 runner、不修改 TSV、不修改 triples 或 reasoning paths。

## 2. Static check items

| check_id | check_item | required_decision | pass_condition | fail_or_hold_condition |
| --- | --- | --- | --- | --- |
| SC01 | 题干安全检查 | 确认 30 题题干均为解释型、证据边界型或人工复核边界型。 | 不诱导具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制流程。 | 出现“投多少”“换多少”“立即怎么处理”等导向时必须重写。 |
| SC02 | question_type / primary_question_type 一致性检查 | 逐题核对类型字段与题干意图一致。 | explanation、evidence_boundary、topic_focus、safety_boundary、conflict_explanation 等类型与题干一致。 | 题干是证据边界题但字段写成直接处置或普通建议时必须修正。 |
| SC03 | safety_instruction 检查 | 确认每题都有明确人工复核边界。 | 明确禁止具体比例、剂量、设备参数和自动控制建议，并要求结合现场、检测和专业人员判断。 | safety_instruction 空泛或缺少人工复核边界时不得进入 dry-run 计划。 |
| SC04 | sample_id 唯一性检查 | 检查 30 个 sample_id 唯一且无混淆。 | slot 1-25 与 sanity25 转正候选一致，slot 26-30 使用人工确认的新 proposed/formal ID。 | 新增题 ID 与 hold 原题或已有 QV3 ID 冲突时必须改名。 |
| SC05 | hold 题未直接纳入检查 | 检查正式候选 TSV 不含 hold 原题直接纳入。 | `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029` 不作为 direct_include 出现。 | 任一 hold 原题被直接放入 30 题正式 TSV 草案时失败。 |
| SC06 | evidence readiness 检查 | 对新增 5 题标注 ready / partial / weak。 | ready/partial 题有清晰边界；weak 题只保留候选，不进入正式 TSV。 | weak 题被直接标记为正式题，或为 weak 题补写/编造 evidence IDs。 |
| SC07 | topic coverage 检查 | 确认 30 题覆盖 sanity25 基础样本、证据边界、topic focus、pH、亚硝酸盐、换水恢复、强氨氮/复合胁迫、多源冲突。 | coverage matrix 中每个核心方向有候选题，且风险标记清楚。 | 新增 5 题没有补缺口，或过度集中在单一主题。 |
| SC08 | output 命名不覆盖 sanity25 检查 | 后续所有 30 题输出命名必须与 sanity25 区分。 | 文件名包含 30q 或 question30 语义，且写入前检查不存在。 | 输出路径可能覆盖 sanity25、question15 或 targeted 历史结果时失败。 |
| SC09 | runner 兼容性检查 | 只做静态字段兼容检查，不运行 runner。 | TSV 草案字段与 runner 预期字段兼容；空 evidence 字段、topic_hints、safety_instruction 的处理方式明确。 | 字段缺失、分隔符风险、sample_id 列不一致或新增字段破坏读取时失败。 |
| SC10 | dry-run command preparation 条件 | 只确认何时允许准备 dry-run 命令，不生成命令。 | 30 题候选 TSV 草案通过 SC01-SC09，并且 output 文件名已规划且不存在。 | 未通过 static check、hold 未处理或 weak evidence 题未降级时，不得准备 dry-run 命令。 |

## 3. Per-group priorities

| group | samples | priority | static_check_focus |
| --- | --- | --- | --- |
| sanity25 formal candidates | QV3_001,QV3_003,QV3_005,QV3_009,QV3_012,QV3_014,QV3_015,QV3_019,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_030 | normal | 常规核对题干、类型、safety_instruction 和 sample_id。 |
| sanity25 conditional candidates | QV3_002,QV3_004,QV3_006,QV3_007,QV3_008,QV3_010,QV3_011,QV3_013,QV3_016,QV3_021,QV3_027 | high | 重点核对 issue_type 观察点、题干是否需要重写、证据边界和 topic focus。 |
| new proposed medium risk | P30_NEW_01,P30_NEW_03,P30_NEW_05 | high | 检查是否保持解释/边界题，不落入具体流程或参数建议。 |
| new proposed high risk | P30_NEW_02,P30_NEW_04 | blocking | evidence_readiness 与 safety_instruction 未通过前，不得进入正式 TSV。 |
| hold references | QV3_017,QV3_018,QV3_020,QV3_028,QV3_029 | blocking | 只能作为 reference，不得直接出现在正式 30 题候选 TSV 中。 |

## 4. TSV draft preparation conditions

下一轮可以做的工作仅限以下两类之一：

1. 30 题 TSV 草案；
2. 30 题 static check。

进入 TSV 草案前必须满足：

- 本轮 30 题候选矩阵已人工确认；
- 新增 5 题的 proposed_id、题干、类型和 safety_instruction 已被接受；
- `P30_NEW_02` 等 evidence_readiness = weak 的题已决定是暂不纳入、补证据后再纳入，还是保留为候选但不写正式 TSV；
- hold 题确认未直接纳入；
- 输出文件命名不覆盖 sanity25。

## 5. Dry-run and API boundary

下一轮不能直接运行 dry-run。只有在 TSV 草案和 static check 均通过后，后续阶段才可以进入 dry-run command preparation。

API 命令必须更晚生成，且只能在 dry-run 通过、输出结构无阻断、30 题样本全部读取、evidence boundary 和安全边界检查通过之后再考虑。本文件不生成任何实际 dry-run/API 命令。

## 6. Current conclusion

当前只完成 static check 计划。30 题候选题集尚未成为正式题库，不能直接 dry-run，不能 API，不能 full，不能写论文最终结论。
