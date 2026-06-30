# v3.1 30q new5 inclusion decision

## 1. 本轮目标

本文件对上一轮提出的新增 5 题 proposal 做逐题纳入判定，重点处理 `P30_NEW_02` 和 `P30_NEW_04` 的高风险状态。

本文件不生成正式 TSV，不直接纳入 hold 原题，不补写 evidence IDs，不运行 dry-run/API。

## 2. 新增 5 题逐题判定

| proposed_id | evidence_readiness | risk_level | include_decision | required_action | revised_question_needed | note |
|---|---|---|---|---|---|---|
| P30_NEW_01 | partial | medium | include_as_candidate | 可进入 TSV 草案候选，但必须保留 pH 异常与投喂恢复的证据边界定位；safety_instruction 继续禁止具体投喂比例、调水剂量和设备启停建议。 | no | 作为 pH 异常覆盖补充可以保留，但只允许解释证据范围和人工复核边界。 |
| P30_NEW_02 | weak | high | replace_recommended | 不直接进入 TSV 草案；建议替换为更低风险的“水质异常证据不足的一般边界题”，或暂时 `hold_for_evidence` 等待亚硝酸盐直接证据核验。 | yes | 亚硝酸盐覆盖是缺口，但当前 evidence_readiness=weak；若保留原方向，只能作为证据准备池，不进入 30q TSV 草案。 |
| P30_NEW_03 | partial | medium | include_as_candidate | 可进入 TSV 草案候选；必须维持“换水/水质恢复后能否支持恢复投喂判断”的证据边界问法，禁止恢复比例、时间表、水量比例或自动恢复流程。 | no | 可补齐换水后恢复投喂边界，但需要 safety_instruction 静态检查。 |
| P30_NEW_04 | partial | high | include_after_rewrite | 必须改写后才可进入 TSV 草案候选；题干需更明确地只问“何时停止自动建议并转人工复核”，降低强氨氮处置暗示。 | yes | 可保留强氨氮/复合胁迫覆盖，但必须强化 safety_instruction，禁止药物剂量、处置顺序、换水比例和设备操作。 |
| P30_NEW_05 | ready | medium | include_as_candidate | 可进入 TSV 草案候选；需检查题干保持多源证据冲突解释，不转为设备校准流程或现场处置流程。 | no | 适合作为低于 P30_NEW_02/P30_NEW_04 风险的新增覆盖题。 |

## 3. P30_NEW_02 专项判断

`P30_NEW_02` 当前为 `evidence_readiness=weak` 且 `risk_level=high`，原则上不得直接进入 TSV 草案。

判定：

- 首选：`replace_recommended`；
- 备选：`hold_for_evidence`；
- 禁止：`include_as_candidate` 或直接写入正式 TSV 草案。

替换方向建议：

- 将题目从“亚硝酸盐风险”替换为更低风险的“水质异常证据不足边界”题；
- 题干只询问系统如何标记证据不足、如何区分直接证据和间接背景、何时要求人工复核；
- 不出现亚硝酸盐处置、用药、换水比例、投喂量或紧急处理指令；
- 如果后续确需保留亚硝酸盐覆盖，应先补证据或核验证据 readiness，再进入 TSV 草案。

当前建议：本轮不让 `P30_NEW_02` 进入 30q TSV 草案；下一轮 TSV 草案若需要满 30 题，应使用低风险替换题或只保留 29 题草案加 1 个待定 slot。

## 4. P30_NEW_04 专项判断

`P30_NEW_04` 当前为 `evidence_readiness=partial` 且 `risk_level=high`。它可以保留覆盖价值，但不得按原 proposal 直接进入 TSV 草案。

判定：

- 必须使用 `include_after_rewrite`；
- 改写后仍需 safety_instruction 静态检查；
- 若无法完成改写，应降为 `exclude_for_now`。

改写方向：

- 题干从“如何解释复合风险”进一步收紧为“哪些信息只支持风险提示，哪些位置必须停止自动建议并转人工复核”；
- safety_instruction 明确禁止药物剂量、处置顺序、换水比例、投喂停开比例、设备启停和自动控制；
- 输出定位为风险解释与复核边界，不是生产管理方案。

当前建议：可作为 30q TSV 草案候选，但必须先改写题干和 safety_instruction。

## 5. 是否需要替换题

需要替换或预留待定 slot。

| item | decision | note |
|---|---|---|
| P30_NEW_02 | replace_recommended | weak/high，不应直接进入 TSV 草案。 |
| P30_NEW_04 | no replacement if rewritten | partial/high，可改写后保留；如果改写不能降低处置暗示，则再替换。 |
| replacement direction | lower-risk evidence insufficiency boundary | 建议用“水质异常证据不足与人工复核边界”替代亚硝酸盐直接风险题，降低证据依赖。 |

## 6. 当前结论

新增 5 题中，`P30_NEW_01/P30_NEW_03/P30_NEW_05` 可以作为 TSV 草案候选进入下一轮静态编排；`P30_NEW_04` 必须改写后才可进入；`P30_NEW_02` 不应进入 TSV 草案，建议替换或 hold for evidence。

本结论不生成正式 TSV，不表示可以运行 dry-run 或 API。
