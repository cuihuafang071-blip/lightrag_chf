# v3.1 30q hold question handling plan

## 1. Scope

本文件只处理 hold 题策略，不直接纳入 hold 题，不改写正式 TSV，不补写 evidence IDs。

必须处理的 hold 题：

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

## 2. Hold handling table

| hold_id | original_risk | direct_include | rewrite_candidate | suggested_action | reason |
| ------- | ------------- | -------------- | ----------------- | ---------------- | ------ |
| QV3_017 | pH 偏低与恢复投喂条件容易诱导恢复投喂比例、节奏或具体操作判断；直接证据可能不足。 | no | yes | 降级为 pH 异常与投喂恢复边界题；仅讨论证据能支持什么、不能支持什么，以及何时需要人工复核。 | 可作为 `P30_NEW_01` 的参考方向，但不能照搬原题。正式纳入前需要核对 pH 与投喂恢复的直接证据是否充分。 |
| QV3_018 | 强氨氮与异常行为属于高风险场景，容易生成处置顺序、换水比例、药物剂量或设备操作建议。 | no | yes | 改写为强氨氮或复合胁迫下的人工复核边界题，强调停止自动建议和转人工复核。 | 可参考为 `P30_NEW_04`，但必须降低处置强度；正式纳入前需加强 safety_instruction。 |
| QV3_020 | 亚硝酸盐风险在 v3.1 当前材料中证据覆盖不足，直接纳入可能造成证据越界或过度推断。 | no | yes | 仅作为证据不足边界题候选；如果下一轮无法确认 evidence readiness，应暂不纳入正式 TSV。 | 可参考为 `P30_NEW_02`，但 evidence_readiness 标记为 weak，不能直接转正。 |
| QV3_028 | pH 偏高与氨毒性边界容易引出具体阈值、毒性判断或调水处置；证据来源需核验。 | no | yes | 与 `QV3_017` 合并为 pH 异常边界方向，避免单独设计成氨毒性处置题。 | 可作为 `P30_NEW_01` 的辅助参考；若缺少直接证据，应只保留为 partial support 或 needs_review。 |
| QV3_029 | 换水后恢复投喂容易写成确定流程、比例或时间表。 | no | yes | 改写为换水/水质恢复后的投喂恢复条件证据边界题，不要求系统给出恢复方案。 | 可参考为 `P30_NEW_03`，但正式纳入前必须检查题干和 safety_instruction 是否禁止具体比例和自动流程。 |

## 3. Handling decisions

| category | hold_ids | decision |
| --- | --- | --- |
| 可作为重写参考 | QV3_017, QV3_018, QV3_020, QV3_028, QV3_029 | 五个 hold 题均可作为新增 5 题的主题参考，但不得直接照搬或直接纳入。 |
| 需要补证据或核验证据 | QV3_017, QV3_020, QV3_028 | pH 恢复投喂、亚硝酸盐、pH 偏高与氨毒性边界都需要下一轮 evidence readiness 静态核验。 |
| 需要降级为证据边界题 | QV3_017, QV3_018, QV3_020, QV3_028, QV3_029 | 五题均不应以处置型、流程型或参数型题目进入正式 30 题。 |
| 暂不直接纳入 | QV3_020 | 亚硝酸盐当前 evidence_readiness 为 weak，除非下一轮补足证据，否则只能保留候选。 |

## 4. Boundary conclusion

本轮没有直接纳入任何 hold 题。新增 5 题 proposal 中出现的 pH、亚硝酸盐、强氨氮、换水恢复投喂方向，均是从 hold 风险中抽象出的证据边界/人工复核边界问题，不是 hold 题原文转正。
