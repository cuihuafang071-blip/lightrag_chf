# v3.1 sanity25 weekly report text

本周主要完成了 LightRAG v3.1 中 sanity25 candidate set 的阶段性收口整理。当前 sanity25 仍是候选题集，不是正式 30 题题库，也不是 full experiment。本阶段基于 round1 API manual scoring 和 3 个 targeted rescore 样本，对 25 题结果进行了人工评分汇总更新。更新后 25 题均达到通过阈值，最低分为 15/18，当前没有低于 14 分样本，也没有 evidence ID、internal language leakage 或 safety 阻断项。

本周重点处理了几个 targeted 问题：`QV3_027` 原先存在 topic focus 偏移，低温路径误主导非低温题，经过 topic hints 修复后转为多因素归因；`QV3_002` 曾出现 `allowed IDs` 等内部语言泄漏，经过审查和最小 retry 机制 patch 后，本轮 targeted API final answer 已无内部语言；`QV3_004` 作为真实低温回归样本，确认低温主路径保持稳定。与此同时，也整理了 `QV3_014/QV3_015` traceability gate、`QV3_026` 高温低溶氧 topic hints、`QV3_021` topic_hints 为空但回答可接受等代表样本。

目前已形成 sanity25 轻量人工复核包、代表样本复核表和修复链路与边界摘要。下一步建议暂不扩大实验范围，先将这些材料整理为实验章节所需的评分统计、代表案例和边界说明；如果后续要进入 30 题 sanity，应先做正式题库设计和命令计划，而不是直接运行实验。
