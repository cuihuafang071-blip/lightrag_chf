# v3.1 sanity25 next step plan after phase summary

## 1. 当前状态

sanity25 manual scoring 已基于 round1 + 3 题 targeted rescore 完成汇总更新。更新后 25/25 题达到通过阈值，最低分 15，无低于 14 分样本，无 evidence ID、internal language leakage 或 safety 阻断项。

当前结论仍有边界：这不是 sanity25 全量 API rerun；targeted API 只覆盖 3 题；retry 分支没有在真实泄漏回答中被实际触发验证；candidate TSV 仍不是正式题库。

## 2. 候选路径比较

| option | description | benefit | risk | recommendation |
|---|---|---|---|---|
| 方案 A：进入 sanity25 阶段总结后的轻量人工复核包 | 不跑 API，不改代码；汇总 25 题关键结果；选取代表样本 `QV3_002,QV3_004,QV3_014,QV3_015,QV3_026,QV3_027,QV3_021`；为后续论文或实验章节准备表格材料 | 当前无阻断项，适合沉淀评分表、代表样本、修复链路和结论边界 | 不进一步验证 API 随机性或 remaining observation 的稳定性 | 推荐 |
| 方案 B：做 sanity25 targeted API 复查 | 只针对仍有观察点的题，如 `QV3_002,QV3_004,QV3_006,QV3_010,QV3_011,QV3_021,QV3_027`，不做 full | 可进一步确认观察项是否稳定 | 会继续消耗 API，并可能引入新随机波动；当前无阻断项，收益不如先汇总材料 | 暂不优先 |
| 方案 C：进入 30 题 sanity 前置设计 | 不直接运行 30 题；先设计正式 30 题题库，明确 hold 题是否纳入、candidate TSV 是否转正、rubric 和文件命名 | 为扩大样本做准备，避免直接盲跑 30 题 | 当前 candidate TSV 仍非正式题库，直接推进容易跳过人工沉淀和边界整理 | 可作为后续路径，不作为下一步 |

## 3. 推荐下一步

`进入 sanity25 轻量人工复核包`

## 4. 推荐原因

- 当前 sanity25 manual scoring 已无阻断项；
- 但当前结果不是全量 rerun，也不是正式题库验证；
- 直接进入 30 题或 full 过快；
- 先沉淀代表样本、评分表、问题修复链路和结论边界，更适合当前项目节奏；
- 轻量人工复核包可以为后续论文或实验章节准备表格材料，同时不扩大实验范围。

## 5. 当前不建议做的事情

- 不建议直接进入 full；
- 不建议直接进入 30 题 sanity；
- 不建议把 sanity25 candidate TSV 直接写成正式题库；
- 不建议声称 sanity25 已重新全量 API rerun；
- 不建议声称 retry 分支已在真实泄漏回答中被实际触发验证；
- 不建议写入论文最终结论。

## 6. 如果进入轻量人工复核包，需要准备的内容

- 25 题 updated manual scoring 总表；
- 评分统计摘要：总分、平均分、中位数、最低分、A/B/C/D/F 分布；
- 代表样本表：`QV3_002,QV3_004,QV3_014,QV3_015,QV3_026,QV3_027,QV3_021`；
- 每个代表样本的主题、final top path、证据边界、人工评分、观察点；
- 已解决问题链路：`QV3_027` topic focus、`QV3_002` internal language leakage、`QV3_004` low-temperature regression；
- 当前边界说明：manual scoring 汇总更新、非全量 rerun、非正式题库、非 full、非论文最终结论。
