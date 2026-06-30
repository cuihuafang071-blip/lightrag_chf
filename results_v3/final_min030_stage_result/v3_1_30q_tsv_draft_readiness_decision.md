# v3.1 30q TSV draft readiness decision

## 1. 当前状态

30 题候选集已经完成静态复核与新增 5 题纳入判定：

- sanity25 25 题可作为前 25 个 slot 来源；
- 14 个 sanity25 formal candidates 可进入 TSV 草案基础静态核对；
- 11 个 sanity25 conditional candidates 可条件性进入 TSV 草案，但需保留重写、safety_instruction 强化或观察动作；
- `P30_NEW_01/P30_NEW_03/P30_NEW_05` 可作为新增候选进入 TSV 草案；
- `P30_NEW_04` 必须改写后才可作为新增候选进入 TSV 草案；
- `P30_NEW_02` 不得直接进入 TSV 草案，建议替换或 hold for evidence；
- hold 原题 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029` 仍不得直接纳入。

## 2. TSV 草案前置条件检查

| item | status | note |
|---|---|---|
| 25 个 sanity25 来源 slot | pass_with_conditions | 可以作为 TSV 草案前 25 个候选 slot，但不能自动转正式题库。 |
| 14 个 formal candidates | pass | 可进入 TSV 草案基础核对，仍需检查题干、类型和 safety_instruction。 |
| 11 个 conditional candidates | pass_with_conditions | 必须带入本轮逐题 required_static_action，尤其是 boundary_weak 和 topic_leakage 题。 |
| P30_NEW_01 | pass_with_conditions | 可进入 TSV 草案候选；需保留 pH 异常证据边界与人工复核要求。 |
| P30_NEW_02 | block | weak/high，不得直接进入 TSV 草案；需替换或 hold for evidence。 |
| P30_NEW_03 | pass_with_conditions | 可进入 TSV 草案候选；需禁止恢复比例、时间表、水量比例和自动恢复流程。 |
| P30_NEW_04 | rewrite_required | partial/high，必须改写题干和 safety_instruction 后才可进入 TSV 草案候选。 |
| P30_NEW_05 | pass_with_conditions | 可进入 TSV 草案候选；需保持证据冲突解释边界。 |
| hold 原题未直接纳入 | pass | `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029` 只能作为参考，不作为 direct_include。 |
| evidence_readiness=weak 处理 | pass_with_blocker | 已明确 `P30_NEW_02` 不直接进入 TSV 草案；若要满 30 题，需替换题。 |
| 安全边界 | pass_with_conditions | 所有新增题仍需 safety_instruction 静态检查；高风险题不得含比例、剂量、设备参数或自动控制。 |
| dry-run/API 边界 | pass | 本轮不生成实际 dry-run/API 命令；下一轮也不能直接 dry-run。 |

## 3. 是否可以进入 TSV 草案

明确判断：

`可以进入 30q TSV 草案，但必须排除或替换 high-risk weak evidence 题`

具体含义：

- 可以进入 TSV 草案的题：sanity25 25 题、`P30_NEW_01`、`P30_NEW_03`、`P30_NEW_05`；
- 条件性进入 TSV 草案的题：11 个 sanity25 conditional candidates、改写后的 `P30_NEW_04`；
- 必须排除、替换或 hold 的题：`P30_NEW_02`；
- 不得直接纳入的题：hold 原题 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。

如果下一轮需要形成 30 个完整 slot，建议使用低风险替换题替代 `P30_NEW_02`；如果暂不替换，则只能形成 29 个明确候选 + 1 个待定 slot 的 TSV 草案设计，不应强行写成正式 30 题。

## 4. 下一步建议

下一轮可以做：

1. 30q TSV 草案，但需排除或替换 `P30_NEW_02`，并先改写 `P30_NEW_04`；
2. 或继续做 30q static check，专门核对 11 个 conditional candidates、`P30_NEW_04` 改写稿和 `P30_NEW_02` 替换题。

下一轮仍不能直接 dry-run。TSV 草案完成后还必须做 static check，确认 sample_id、question_type / primary_question_type、safety_instruction、hold 未直接纳入、evidence_readiness 和输出命名。API 命令仍不能生成，full 也不能进入。
