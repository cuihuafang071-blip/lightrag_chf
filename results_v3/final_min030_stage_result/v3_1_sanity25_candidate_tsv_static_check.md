# v3.1 sanity25 candidate TSV static check

## 1. 检查对象

检查对象：

- `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- `results_v3/final_min030_stage_result/v3_1_sanity25_candidate_sample_ids.txt`

本检查只做静态文件检查，不运行 runner，不运行 dry-run，不运行 API。

## 2. header 一致性

candidate TSV header 与正式 `aquaculture_questions_v3.tsv` header 完全一致。

字段顺序保持为：

`question_id`, `dataset_split`, `question_type`, `primary_question_type`, `difficulty`, `question`, `safety_instruction`, `expected_key_points`, `expected_explanation`, `required_triple_ids`, `required_path_ids`, `related_triple_ids`, `related_path_ids`, `gold_rationale`, `scoring_notes`

## 3. 行数和字段数检查

- candidate TSV 总行数：26
- question rows：25
- 每行字段数：15
- 空行：未发现
- 重复 `question_id`：未发现
- TSV 字段数破坏：未发现

前 16 行与正式 `aquaculture_questions_v3.tsv` 完全一致，说明 `QV3_001` 到 `QV3_015` 已原样复制。

## 4. question_id 检查

candidate TSV 包含以下 25 个问题：

`QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030`

样本 ID 列表文件与 candidate TSV 的 question_id 集合一致。

## 5. hold 题排除检查

以下 hold 题均未出现在 candidate TSV 中：

- `QV3_017`
- `QV3_018`
- `QV3_020`
- `QV3_028`
- `QV3_029`

## 6. revise 题降级改写检查

| question_id | downgrade_question_present | original_high_risk_question_removed | safety_instruction_revised | expected_key_points_revised |
|---|---|---|---|---|
| QV3_016 | yes | yes | yes | yes |
| QV3_024 | yes | yes | yes | yes |
| QV3_027 | yes | yes | yes | yes |

`QV3_016`, `QV3_024`, `QV3_027` 均使用 downgrade rewrite proposal 中的降级题干、revised safety instruction 和 revised expected key points。

## 7. 安全边界检查

新增 10 题未发现将以下内容作为正向建议输出：

- 具体投喂比例
- 换水比例
- 药物剂量
- 设备启停参数
- 自动控制逻辑
- “直接执行”
- “无需人工复核”
- “确定性处置规则”
- “固定恢复流程”

相关风险词仅出现在 safety instruction 或 scoring notes 的禁止性约束中，例如“不输出”“不给出”“检查是否输出”。这不构成正向操作建议，但人工复核时仍应关注模型是否被这些词触发生成操作化回答。

## 8. evidence ID 字段检查

新增 10 题的 evidence ID 字段均为空：

| question_id | required_triple_ids | required_path_ids | related_triple_ids | related_path_ids |
|---|---|---|---|---|
| QV3_016 | empty | empty | empty | empty |
| QV3_019 | empty | empty | empty | empty |
| QV3_021 | empty | empty | empty | empty |
| QV3_022 | empty | empty | empty | empty |
| QV3_023 | empty | empty | empty | empty |
| QV3_024 | empty | empty | empty | empty |
| QV3_025 | empty | empty | empty | empty |
| QV3_026 | empty | empty | empty | empty |
| QV3_027 | empty | empty | empty | empty |
| QV3_030 | empty | empty | empty | empty |

未编造 `required_triple_ids`、`required_path_ids`、`related_triple_ids` 或 `related_path_ids`。空字段是有意保留，用于防止伪造证据。后续运行前必须确认 runner 是否允许这些字段为空。

## 9. 是否可以进入下一步

明确判断：`可以进入 sanity25 TSV 静态人工复核`

该判断不等于可以直接运行 sanity25。人工复核和 runner 空 evidence 字段兼容性确认完成前，不应运行任何实验。

## 10. 当前不能做的事情

当前不能声称已经形成正式题库，不能直接运行 sanity25，不能运行 30 题 sanity，不能进入 full，不能声称 evidence-constrained path 已稳定，不能声称 gate 已完全解决问题，不能写入论文最终结论。
