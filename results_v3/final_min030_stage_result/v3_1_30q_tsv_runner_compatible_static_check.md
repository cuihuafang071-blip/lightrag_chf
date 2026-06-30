# v3.1 30q TSV runner-compatible static check

## 1. Scope

本文件只检查 runner-compatible TSV 的字段兼容性和关键安全边界。本轮未运行 runner、dry-run、API、30 题 sanity、sanity25 全量或 full；未修改 runner、原 TSV、正式题库、triples 或 reasoning paths。

检查对象：

`results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv`

## 2. Static check table

| check_id | check_item | result | pass_or_fail | note |
| -------- | ---------- | ------ | ------------ | ---- |
| SC01 | 行数是否为 31 行 | 31 lines | pass | 1 行 header + 30 个题目。 |
| SC02 | 字段数是否为 12 | all rows have 12 fields | pass | 未发现字段数异常行。 |
| SC03 | 第一列是否为 `question_id` | first field is `question_id` | pass | header 已从 `sample_id` 改为 `question_id`。 |
| SC04 | 是否不存在 `sample_id` 作为唯一 ID 字段 | no `sample_id` field in header | pass | 为降低 runner 字段读取风险，新 TSV 不保留 `sample_id` 字段。 |
| SC05 | `question_id` 是否 30 个唯一值 | 30 unique IDs | pass | 无重复。 |
| SC06 | `question_id` 是否包含原 30 个 sample IDs | all 30 retained | pass | 原 TSV 第一列 30 个 ID 全部保留。 |
| SC07 | 是否包含新增 5 题 | all present | pass | 包含 `P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05`。 |
| SC08 | 是否不包含 hold 原题 | none present | pass | 不包含 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。 |
| SC09 | 是否不包含 `P30_NEW_02` | absent | pass | 原 weak/high 题未出现。 |
| SC10 | 是否包含 `P30_NEW_02R` | present | pass | 替换题保留。 |
| SC11 | `P30_NEW_04` 是否仍为改写后版本 | retained | pass | 正文未修改；仍为风险提示、停止自动建议和人工复核边界题。 |
| SC12 | safety_instruction 是否 30/30 非空 | 30/30 non-empty | pass | 未发现空 safety_instruction。 |
| SC13 | evidence_readiness 是否不含 weak | no weak | pass | 仅保留 ready / partial。 |
| SC14 | 11 个 conditional candidates notes 是否保留 | all retained | pass | `QV3_002,QV3_004,QV3_006,QV3_007,QV3_008,QV3_010,QV3_011,QV3_013,QV3_016,QV3_021,QV3_027` 均保留 issue/static check notes。 |
| SC15 | 字段是否满足 runner `read_questions()` 对 `question_id` 的读取要求 | compatible at field level | pass | runner 可通过 `clean_row.get("question_id")` 读取新增题 ID。 |
| SC16 | 是否没有修改 runner | not modified | pass | 本轮未编辑 runner。 |
| SC17 | 是否没有运行 dry-run/API | not run | pass | 本轮只做 TSV 兼容修正和静态检查。 |
| SC18 | 正文是否与原 TSV 一致 | identical excluding header | pass | 除 header 第一列字段名外，正文 diff 为空。 |

## 3. Current static check summary

| item | value | note |
|---|---:|---|
| blocking issues | 0 | 未发现阻断重新 dry-run 的 TSV 字段兼容问题。 |
| total rows including header | 31 | 符合 30q candidate draft 规模。 |
| question_id count | 30 | 唯一。 |
| new question IDs retained | 5 | 新增 5 题全部保留。 |
| hold original IDs | 0 | 未混入。 |
| weak evidence rows | 0 | 未出现 weak。 |
| empty safety_instruction rows | 0 | 未出现空值。 |

## 4. Current conclusion

runner-compatible TSV 静态检查通过。该结论只说明 TSV 字段与 runner 的 `question_id` 读取逻辑兼容；不表示 dry-run 已通过，不表示可以进入 API，不表示 30 题正式题库已最终确定。
