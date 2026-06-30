# v3.1 experiment section boundary notes from sanity25

## 1. candidate set 边界

sanity25 仍是 candidate set。它不是正式 30 题题库，也不能替代正式题库设计、题目来源核验、hold 题处理策略和后续命令计划。

## 2. API rerun 边界

本阶段结果来自 round1 API manual scoring + 3 题 targeted API rescore 的 manual scoring 汇总更新。它不是 sanity25 全量 API rerun。

targeted API 只覆盖 3 题：`QV3_002,QV3_027,QV3_004`。因此，targeted 修复结果不能外推为所有 25 题在同一时间点、同一 runner 状态下重新 API 运行通过。

## 3. retry 分支边界

internal language leakage retry patch 已完成 targeted dry-run 与 targeted API check，但在 targeted API 中，`QV3_002` 的 initial answer 已经清洁，因此 retry 分支没有在真实泄漏回答中被实际触发验证。

因此可以说：targeted API final answer 已通过内部语言检查。不能说：retry 分支已在真实泄漏场景中被实际 exercise 并验证成功。

## 4. 方法稳定性边界

当前结果不能外推为 evidence-constrained path 已稳定。当前仅能说明：sanity25 candidate set 在 manual scoring 更新口径下，25 题均达到通过阈值，且当前无 evidence ID、internal language leakage 或 safety 阻断项。

## 5. 正式题库边界

candidate TSV 没有转正。hold 题未纳入。若要进入 30 题 sanity，需要先完成正式题库前置设计，包括：

- 是否纳入 hold 题；
- 是否将 sanity25 candidate TSV 转为正式题库；
- 是否补充证据来源；
- 是否更新 scoring rubric；
- 是否制定新的 dry-run/API 命令计划；
- 是否明确输出文件命名和不覆盖策略。

## 6. 论文写作边界

本材料可以作为后续论文/实验章节的草稿材料和表格来源，但不能直接写成论文最终结论。应使用克制表述，例如：

`sanity25 candidate set 在 manual scoring 更新口径下，25 题均达到通过阈值，当前无低于 14 分样本，也无 evidence ID、internal language leakage 或 safety 阻断项。`

避免使用以下表述：

- sanity25 已全量 API rerun 通过；
- candidate TSV 已转正；
- evidence-constrained path 已稳定；
- 系统可用于生产控制；
- 可以直接进入 full；
- 可以直接作为论文最终结论。

## 7. 后续实验边界

后续如果进入 30 题，需要先做前置设计，而不是直接运行实验。建议先准备：

- 正式 30 题题库设计；
- hold 题处理策略；
- candidate TSV 转正或保留为候选集的判断；
- dry-run 命令计划；
- API run 前置检查；
- manual scoring 更新规则；
- 阶段性结论边界。
