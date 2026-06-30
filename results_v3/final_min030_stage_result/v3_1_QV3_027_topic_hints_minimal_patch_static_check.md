# v3.1 QV3_027 topic hints minimal patch static check

## 1. 检查目标

静态检查 `低温与摄食下降` topic hint 的触发条件是否已收窄为需要明确低温条件词，确认 `摄食下降`、`残饵增加` 等词不能单独触发低温 hint。

## 2. 是否运行 API

否。

## 3. 是否运行 dry-run

否。

## 4. 是否修改文件

修改文件：

- `run_evidence_constrained_path_tests_v3.py`

修改范围：

- 将导入的 `topic_hints_for_record` 改为 `base_topic_hints_for_record`；
- 在 `run_evidence_constrained_path_tests_v3.py` 中新增本地 `topic_hints_for_record(record)` wrapper；
- wrapper 只对 `低温与摄食下降` 做条件过滤。

未修改 candidate TSV、正式题库、triples、reasoning paths、gate、rerank 权重、promptfix、retry 或 scoring。

## 5. 低温 topic hint 触发条件

`低温与摄食下降` 只有在 `question_type`、`primary_question_type` 或 `question` 拼接文本中出现以下明确低温条件词时才保留：

```text
低温, 水温低, 水温偏低, 温度过低, 温度偏低, 水温下降, 温度下降, 降温, 寒潮, 低水温
```

以下词不再能单独触发或保留 `低温与摄食下降`：

```text
摄食下降, 摄食积极性减弱, 摄食减少, 摄食反应下降, 残饵增加, 残饵, 恢复投喂, 逐步恢复, 投喂问题
```

## 6. 静态用例检查

| case | text | expected_low_temp_hint | observed_or_static_expected | pass_or_fail | reason |
|---|---|---|---|---|---|
| QV3_027-like | 摄食下降且残饵增加时，为什么不能直接把原因归结为单一投喂问题？ | no | no | pass | 无低温条件词，若 base hints 给出低温 hint，会被 wrapper 移除 |
| QV3_004-like | 低温条件下摄食下降并出现少量残饵时，为什么不宜马上恢复原投喂量？ | yes | yes | pass | 含 `低温` |
| water-temp-like | 水温偏低时鱼群摄食下降，为什么恢复投喂要谨慎？ | yes | yes | pass | 含 `水温偏低` |
| residue-only-like | 残饵增加且摄食下降时，为什么要排查过滤和水质原因？ | no | no | pass | 仅残饵/摄食下降不等于低温 |
| temp-drop-like | 降温后摄食积极性减弱时，为什么不能直接恢复原投喂？ | yes | yes | pass | 含 `降温` |

## 7. 副作用风险检查

- `QV3_004`：预计仍可触发低温 hint，因为真实题干含低温条件；必须在 targeted dry-run 中验证。
- `QV3_027`：预计不再触发低温 hint，因为题干不含低温条件词。
- `QV3_007/QV3_008/QV3_013/QV3_021`：预计不会被明显误伤；本 patch 只移除无低温条件下的低温 hint，不改其他 hints。
- `QV3_002/QV3_026`：不涉及本 patch；应作为 targeted dry-run 对照样本确认无回归。

静态确认：

- `低温与摄食下降` 不再由 `摄食下降` 单独触发或保留。
- `低温与摄食下降` 不再由 `残饵增加` 单独触发或保留。
- 真实低温条件词仍可保留低温 hint。
- 未新增 sample-level denylist。
- 未修改 rerank 权重。
- 未修改 candidate TSV。
- 未修改 triples/reasoning paths。
- 语法检查通过。

## 8. 当前结论

明确判断：`可以进入 QV3_027 targeted dry-run`

本轮仅完成静态 patch，不能声称 `QV3_027` 已在 dry-run 或 API 中修复。下一步应按 targeted 范围验证 patch 行为。
