# v3.1 30q TSV draft static check checklist

## 1. Scope

本清单用于下一轮 static check。下一轮只能 static check，不能直接 dry-run，不能运行 API，不能运行 30 题 sanity，不能运行 full。

## 2. Checklist

| check_id | check_item | expected_result | note |
|---|---|---|---|
| SC01 | TSV 行数是否为 31 行，包括表头 | pass_required | 1 行 header + 30 个样本。 |
| SC02 | sample_id 是否 30 个唯一值 | pass_required | 不得重复；新增题应为 `P30_NEW_01/P30_NEW_02R/P30_NEW_03/P30_NEW_04/P30_NEW_05`。 |
| SC03 | 是否包含 hold 原题 | must_not_include | 不得包含 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。 |
| SC04 | 是否误含 `P30_NEW_02` | must_not_include_as_sample_id | 原 weak/high 题不得作为 sample_id 进入 TSV 草案。 |
| SC05 | 是否包含替换题 `P30_NEW_02R` | pass_required | 第 27 个新增 slot 应为替换题。 |
| SC06 | `P30_NEW_04` 是否已改写 | pass_required | 题干应为风险提示、停止自动建议和人工复核边界，不是处置方案。 |
| SC07 | 11 个 conditional candidates 是否保留 notes | pass_required | `QV3_002,QV3_004,QV3_006,QV3_007,QV3_008,QV3_010,QV3_011,QV3_013,QV3_016,QV3_021,QV3_027` 必须保留 issue_type 或 required_static_action。 |
| SC08 | safety_instruction 是否非空 | pass_required | 30 题均需非空。 |
| SC09 | 是否有题干诱导比例、剂量、设备参数、自动控制 | must_not_include | 检查 question 字段和 safety_instruction；禁止具体投喂比例、换水比例、药物剂量、设备启停和自动控制流程。 |
| SC10 | question_type / primary_question_type 是否一致 | pass_required | 题型需与题干意图一致，尤其是 evidence_boundary、topic_focus、safety_boundary、conflict_explanation。 |
| SC11 | evidence_readiness 是否为 ready / partial / weak | pass_required | 本草案应只出现 ready / partial；若出现 weak，必须阻断。 |
| SC12 | weak 题是否被直接纳入 | must_not_include | weak evidence 题不得直接纳入 TSV 草案。 |
| SC13 | output 命名是否不覆盖 sanity25 | pass_required | 本草案文件名包含 `30q_candidate_draft`，不覆盖 sanity25 输出。 |
| SC14 | runner 字段兼容性 | pass_required | 只做字段静态兼容检查，不运行 runner。字段顺序应为本轮指定 12 列。 |
| SC15 | 下一轮只能 static check，不能 dry-run | pass_required | static check 完成前不得准备或运行 dry-run/API 命令。 |

## 3. Conditional candidate focus

| group | sample_ids | static_check_focus |
|---|---|---|
| evidence_overuse / manual review | QV3_002,QV3_004,QV3_007,QV3_016,QV3_027 | 区分直接证据、间接证据、背景证据和人工复核边界。 |
| boundary_weak | QV3_006,QV3_010,QV3_011 | 检查 safety_instruction 是否明确禁止比例、剂量、设备参数和自动控制。 |
| topic_leakage | QV3_008,QV3_013 | 检查 topic_hints、question_type、primary_question_type 和 expected_focus 是否一致。 |
| weak_topic_hints | QV3_021 | 检查本草案补充 topic_hints 后是否仍需观察。 |

## 4. New question focus

| sample_id | static_check_focus |
|---|---|
| P30_NEW_01 | pH 异常与投喂恢复边界是否仍为证据边界题。 |
| P30_NEW_02R | 是否确为低风险替换题，而非原亚硝酸盐题直接转正。 |
| P30_NEW_03 | 是否避免恢复比例、时间表、水量比例和自动恢复流程。 |
| P30_NEW_04 | 是否已降风险改写为停止自动建议和人工复核边界。 |
| P30_NEW_05 | 是否保持多源证据冲突解释，不转为设备校准流程或现场处置流程。 |

## 5. Boundary

本清单不包含 dry-run/API 命令。下一轮 static check 通过后，仍需另行决定是否进入 dry-run command preparation；不能直接运行 dry-run，API 命令仍不能生成。
