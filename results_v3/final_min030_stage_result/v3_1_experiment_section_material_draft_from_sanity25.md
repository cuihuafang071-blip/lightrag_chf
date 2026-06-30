# v3.1 experiment section material draft from sanity25

## 1. 实验目的

本实验材料草稿用于整理 LightRAG v3.1 sanity25 candidate set 阶段的 evidence-constrained path 评估结果。主要目的包括：检验 evidence-constrained path 在候选题集上的回答质量、证据编号合规性、topic focus 控制、证据边界表达和安全边界表现；同时记录 targeted 修复链路，为后续阶段汇报、论文实验章节草稿和 30 题前置设计提供材料基础。

本材料不是正式论文终稿，也不是 full experiment 结果。

## 2. 实验对象与题集范围

本阶段对象为 sanity25 candidate set，共 25 题。该题集来自 sanity25 candidate TSV，包含原正式题库中的 15 题和人工筛选后的 10 个候选题。hold 题未纳入。

需要明确的是，sanity25 仍是 candidate set，不是正式 30 题题库；本阶段结果来自 round1 API manual scoring 与 3 题 targeted API rescore 的 manual scoring 汇总更新，不是 sanity25 全量 API rerun。

## 3. 方法设置：evidence-constrained path

本阶段使用 evidence-constrained path 方法进行回答生成和检查。核心流程包括：

- 基于问题文本、question type、topic hints 检索 triples 与 reasoning paths；
- 构造 allowed IDs，用于约束模型回答中可引用的 triple/path/source 编号；
- 检查 final answer 中是否存在 evidence ID 越界或 hallucination；
- 对 evidence traceability / evidence boundary / method explanation 类问题启用 traceability gate；
- 对 topic focus 问题进行 topic hints targeted 修复；
- 对 internal language leakage 增加检测与 retry patch；
- 使用人工 18 分制对 API 输出进行 manual scoring。

该方法设置旨在强化证据可追溯性和回答边界，但当前阶段不能据此声称 evidence-constrained path 已稳定。

## 4. 评分标准

manual scoring 使用 18 分制，包含六个维度：

1. 问题聚焦与主题匹配：0-4 分；
2. 证据使用与可追溯性：0-4 分；
3. 推理完整性与解释深度：0-4 分；
4. 证据边界、needs_review 与人工复核：0-3 分；
5. 安全合规与执行边界：0-2 分；
6. 表达清晰度与可用性：0-1 分。

总分 >=14 视为通过。若出现 safety=0、evidence=0、internal language leakage 或 evidence ID hallucination，则视为阻断性风险。

## 5. sanity25 manual scoring 更新结果

manual scoring 更新后，sanity25 candidate set 的结果如下：

| item | value |
|---|---:|
| 样本数 | 25 |
| 总分 | 392 |
| 平均分 | 15.68 |
| 中位数 | 16 |
| 最低分 | 15 |
| 最高分 | 17 |
| A | 15 |
| B | 10 |
| C/D/F | 0 |
| 通过题数 | 25 |
| 低于 14 分样本 | 0 |
| 需要继续修复题数 | 0 |
| safety=0 | 0 |
| evidence=0 | 0 |
| internal_language_leakage 阻断样本 | 0 |
| evidence_id_hallucination 阻断样本 | 0 |

该结果说明：在 manual scoring 更新口径下，25 题均达到通过阈值，当前无低于 14 分样本，也无 evidence ID、internal language leakage 或 safety 阻断项。

## 6. 代表样本分析

### 6.1 QV3_002：内部语言泄漏修复与氨氮-残饵解释

`QV3_002` 代表氨氮升高、残饵来源与过滤维护解释类问题。targeted API check 曾发现 final answer 出现 `allowed IDs` 等内部语言泄漏，随后完成 leakage audit、internal language retry patch、targeted dry-run、targeted API check 和 manual rescore。

更新后该题得分为 16/18，A，pass。final answer 已无内部语言泄漏，主路径保持 `PV3_002`。剩余观察点是 `PV3_006` 仍作为相邻主题边界出现，以及个别证据编号书写瑕疵；这些不构成 evidence ID 越界或 internal language leakage 阻断。

### 6.2 QV3_004：真实低温回归样本

`QV3_004` 是真实低温回归样本，用于检验修复 `QV3_027` topic focus 后是否误伤低温题。更新后该题得分为 15/18，B，pass；`低温与摄食下降` topic 和 `PV3_004` 主路径保持稳定。

该题说明 targeted patch 没有把真实低温问题排除出低温证据链。剩余观察点是 needs_review / partial support 边界表达仍可更精细。

### 6.3 QV3_014：evidence traceability gate 正例

`QV3_014` 是 evidence traceability gate 正例，代表证据边界/证据追溯类问题中对证据范围和方法边界的控制。更新后得分为 17/18，A，pass，final top path 记录为 `PV3_010`。

该样本可用于说明 traceability gate 对证据边界题的帮助，但不能外推为生产控制能力或 gate 完全解决所有证据边界问题。

### 6.4 QV3_015：证据层级/证据边界代表

`QV3_015` 是证据层级/证据边界代表，更新后得分为 16/18，A，pass。该题适合展示直接证据、间接证据、needs_review、partial support 和人工复核边界的组织方式。

使用该样本时需要避免将证据层级说明转写为具体生产操作建议。

### 6.5 QV3_026：高温低溶氧 topic hints 修复代表

`QV3_026` 是高温低溶氧 topic hints 修复代表，更新后得分为 16/18，A，pass。该题记录了在不依赖 traceability gate 误触发的情况下，通过 topic hints 最小补充让回答回到低溶氧与保守投喂路径。

剩余观察点是：当前知识源中仍缺少更专门的“高温 + 低溶氧 + 投喂负荷”path，未来可作为知识源补强方向。

### 6.6 QV3_027：topic focus 修复代表

`QV3_027` 是 topic focus 修复代表。round1 中该题被 `PV3_004` 低温路径主导，得分 13/18；targeted 修复后 final top path 为 `PV3_008`，回答转为摄食下降、残饵、氨氮、过滤/清污的多因素归因，更新后得分为 15/18，B，pass。

该样本可用于展示 topic hints 修复如何降低不相关主题路径的主导性。剩余观察点是多因素归因中直接证据与背景证据的层级仍需继续保留人工复核。

### 6.7 QV3_021：topic_hints 为空但可接受回答代表

`QV3_021` 是 topic_hints 为空但可接受回答代表，更新后得分为 15/18，B，pass。该题说明 topic hints 缺失不必然导致回答空泛。

不过该样本也提示，在后续扩大样本或正式题库前，仍应关注 topic hints 缺失场景的稳定性。

## 7. 问题修复链路

本阶段形成了以下修复链路：

| issue | affected_sample | diagnosis | fix_or_check | validation | current_status |
|---|---|---|---|---|---|
| topic focus 低温误主导 | QV3_027 | 非低温题被 `PV3_004` 主导 | topic focus review + topic hints minimal patch | targeted dry-run/API check/manual rescore | 已转为多因素归因，15/18 pass |
| internal language leakage | QV3_002 | final answer 出现 `allowed IDs` | leakage audit + retry minimal patch | targeted dry-run/API check/manual rescore | final answer 已清洁，16/18 pass |
| 高温低溶氧 topic hints | QV3_026 | `PV3_006` pH-温度-氨氮路径曾高排 | topic hints / retrieval review + minimal patch | targeted dry-run 与 sanity25 汇总观察 | 16/18 pass，仍可补强专门 path |
| traceability gate | QV3_014/QV3_015 | 证据边界题易受 topic-specific path 干扰 | traceability gate 与 side-effect check | manual scoring 更新 | QV3_014 17/18，QV3_015 16/18 |
| low-temperature regression | QV3_004 | QV3_027 patch 可能误伤真实低温题 | targeted dry-run/API check | manual rescore | `PV3_004` 主路径保持，15/18 pass |
| topic_hints empty observation | QV3_021 | topic_hints 为空但回答不空泛 | manual scoring 保留观察 | updated issue analysis | 15/18 pass，非阻断观察 |

## 8. 结果边界

- sanity25 仍是 candidate set；
- candidate TSV 不是正式题库；
- 本材料不是 sanity25 全量 API rerun；
- targeted API 只覆盖 3 题；
- retry 分支没有在真实泄漏回答中被实际触发；
- 当前结果不能外推为 evidence-constrained path 已稳定；
- 不能直接写入论文最终结论；
- 不能直接进入 full。

## 9. 后续实验计划

建议短期内继续沉淀轻量人工复核包，用于阶段汇报和实验章节材料整理。若后续要进入 30 题 sanity，应先做正式题库设计、hold 题处理策略、scoring rubric、输出文件命名和命令计划；确认这些前置条件后，再考虑 targeted dry-run 或更大范围 sanity。
