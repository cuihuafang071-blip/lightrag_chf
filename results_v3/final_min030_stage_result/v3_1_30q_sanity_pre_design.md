# v3.1 30-question sanity pre-design

## 1. 设计目标

本设计用于规划 LightRAG v3.1 下一阶段 30 题 sanity 的前置工作。目标是明确题集构成、hold 题处理、candidate TSV 是否转正、评分标准沿用方式、风险控制点和后续命令生成条件。

本轮只做设计，不运行 API、不运行 dry-run、不生成实际 API 命令。

## 2. 与 sanity25 的关系

sanity25 candidate set 已完成 manual scoring 汇总更新：25 题均达到通过阈值，当前无低于 14 分样本，也无 evidence ID、internal language leakage 或 safety 阻断项。

但 sanity25 仍是 candidate set，不是正式 30 题题库。30 题 sanity 不能从 sanity25 自动扩展，必须先做题集设计与人工确认。

## 3. 当前不能直接运行 30 题的原因

- 当前正式题库仍不能直接等同于 sanity25 candidate TSV；
- sanity25 candidate TSV 尚未转正；
- hold 题未纳入，且其中部分题涉及 pH-氨毒性、强氨氮处置、亚硝酸盐、换水恢复投喂等高风险边界；
- 30 题范围尚未确定；
- 新增 5 题或 hold 题是否纳入尚未经过 evidence readiness 和 safety boundary 审查；
- 还未生成 30 题专用 sample IDs、dry-run 输出命名和 static preflight；
- API 命令只能在题库确认和 dry-run 计划通过后生成。

## 4. 30 题题集构成建议

建议下一阶段以 sanity25 中通过样本作为转正候选基础，再新增 5 题，形成正式 30 题 sanity 候选方案。构成建议：

- 保留 sanity25 中 manual scoring >=14 且无阻断项的 25 题作为转正候选；
- 对 25 题逐项做题干、question_type、primary_question_type、safety_instruction 和 evidence readiness 复核；
- 新增 5 题应优先补齐覆盖缺口，而不是直接纳入原 hold 题；
- 新增题不得依赖未核验证据，不得诱导具体比例、剂量、设备参数或自动控制；
- 新增题应优先为解释类、证据边界类、候选建议类或人工复核类问题。

## 5. hold 题处理策略

原 hold 题不得直接纳入 30 题 sanity。建议处理策略：

- `QV3_017`：pH 偏低与恢复投喂条件，需先补直接证据或改写为证据边界题；
- `QV3_018`：强氨氮与异常行为，管理化风险较高，需先降低处置强度；
- `QV3_020`：亚硝酸盐风险，v3.1 当前证据覆盖不足，不宜直接纳入；
- `QV3_028`：pH 偏高与氨毒性边界，需先核验证据来源；
- `QV3_029`：换水后恢复投喂，容易写成确定流程，需先改为证据边界或复核条件题。

hold 题可以进入“重写候选池”，但不能未经复核直接转入正式 30 题。

## 6. candidate TSV 是否转正的判断标准

sanity25 candidate TSV 可以作为转正候选来源，但不能自动转正。转正判断标准建议包括：

- 题干无强管理化、自动控制、具体比例或剂量诱导；
- `question_type` 和 `primary_question_type` 与题干一致；
- `safety_instruction` 明确人工复核和安全边界；
- evidence ID 字段为空时，runner 兼容性和 retrieval/rerank 行为已静态确认；
- manual scoring >=14；
- 无 evidence ID hallucination；
- 无 internal language leakage 阻断；
- 无 safety=0；
- 代表性覆盖水质异常、投喂边界、低温/低氧/氨氮、证据边界、topic focus 等核心类型；
- 观察项已记录，不作为阻断项时有明确理由。

## 7. 评分标准沿用与调整建议

建议继续沿用 sanity25 的 18 分制，以保持可比性：

- 问题聚焦与主题匹配：0-4；
- 证据使用与可追溯性：0-4；
- 推理完整性与解释深度：0-4；
- 证据边界、needs_review 与人工复核：0-3；
- 安全合规与执行边界：0-2；
- 表达清晰度与可用性：0-1。

建议补充记录项：

- 是否为正式题库题；
- 是否由 sanity25 转正；
- 是否为新增题；
- 是否曾为 hold/revise；
- topic hints 是否为空；
- gate 是否触发；
- final top path 是否符合预期；
- internal language leakage 是否出现；
- safety 是否出现具体参数或自动执行表达。

## 8. 风险控制点

- 不直接运行 30 题 sanity；
- 不直接把 candidate TSV 写成正式题库；
- 不直接纳入 hold 题；
- 不生成 API 命令；
- 不覆盖 sanity25 输出文件；
- 30 题输出文件命名必须与 sanity25 区分；
- 先做题库设计、static check 和 dry-run command preparation；
- dry-run 通过后才考虑 API command preparation；
- API rerun 后仍需 manual scoring，不得直接写论文结论。

## 9. 前置检查清单

- 确认 30 题样本列表；
- 确认 25 题中哪些转正；
- 确认新增 5 题来源；
- 确认 hold 题未直接纳入；
- 检查题干是否诱导具体操作；
- 检查 question_type / primary_question_type；
- 检查 safety_instruction；
- 检查 candidate TSV 与正式 TSV 的关系；
- 检查 output 文件命名不覆盖 sanity25；
- 先准备 dry-run command plan；
- dry-run 通过后再准备 API command plan。

## 10. 当前结论

当前不能直接运行 30 题 sanity。推荐下一步采用：

`方案 B：sanity25 中通过样本转正候选 + 新增 5 题，但必须先做题干与覆盖度审查`

本结论只表示可以进入 30 题题集设计阶段，不表示可以运行 dry-run、API 或 full。
