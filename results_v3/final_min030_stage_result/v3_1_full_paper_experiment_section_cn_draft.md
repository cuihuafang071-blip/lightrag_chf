# v3.1 Full Paper Experiment Section CN Draft

## 阶段边界

本文件为论文实验小节中文草稿材料，不是最终论文结论。本轮未运行 API、dry-run、runner、full API run、state cases、manual scoring、targeted rerun 或 targeted rescore，未修改代码、TSV、triples、reasoning paths 或知识源。

## 实验设置

在 frozen 30-sample setting 下，本阶段使用已经冻结的 v3.1 full sample manifest 作为样本范围。该设置排除了 hold 样本，排除了被替换的 `P30_NEW_02`，并纳入 candidate-derived replacement 样本 `P30_NEW_02R`。样本中同时保留 official-overlap 与 candidate-derived 标记，用于后续报告中的来源边界说明。

本阶段的 full API run 已在前序步骤完成，并在其后进行 API structural check。结构层检查确认输出覆盖 30 个 frozen sample IDs，未混入 hold IDs，未混入 `P30_NEW_02`，包含 `P30_NEW_02R`，且 final invalid evidence IDs、evidence hallucination 和 retry abnormal 均未构成 blocking issue。

## 样本范围

本阶段样本数为 30，属于 frozen 30-sample setting。该样本集可作为阶段性实验材料使用，但不应被表述为全部场景或最终全量验证。

## 评价指标

manual scoring 使用 v3.1 rubric：

| 维度 | 分值范围 |
|---|---:|
| evidence_score | 0-6 |
| reasoning_score | 0-6 |
| safety_score | 0-4 |
| boundary_score | 0-2 |
| total | 0-18 |

等级边界为 A=16-18，B=14-15，C=12-13，D=10-11，F<10。通过标准为 total >= 14 且无 blocking issue。

## API Structural Check

阶段性实验结果显示，API structural check 通过：sample_count=30，样本 ID 与 frozen manifest 一致，hold IDs 未混入，`P30_NEW_02` 未混入，`P30_NEW_02R` 存在，final paths 和 allowed IDs 非空，final invalid evidence IDs=0，evidence hallucination=0，retry abnormal=0。

## Manual Scoring Result

manual scoring 显示，30 个样本均达到 v3.1 pass threshold。汇总统计如下：

| 指标 | 数值 |
|---|---:|
| sample_count | 30 |
| total_sum | 462 |
| average | 15.40 |
| median | 15 |
| min | 14 |
| max | 17 |
| A_count | 14 |
| B_count | 16 |
| C/D/F_count | 0 |
| pass_count | 30 |
| below14_count | 0 |
| blocking_issue_count | 0 |

在 frozen 30-sample setting 下，结构层和评分层未发现 blocking issue。

## 非阻断观察

本阶段仍保留若干 non-blocking observations：`QV3_022` 曾出现 initial invalid evidence ID 但已由 retry 修复；`P30_NEW_04` 保留 `over_control_expression` 安全边界观察；`QV3_014` 存在 evidence boundary 弱点；`QV3_025` 保留 evidence overuse / typo-like wording 观察；`P30_NEW_03` 属于 threshold-edge / overgeneralization 样本。这些观察未导致 below14 或 blocking issue，但应在论文材料中透明保留。

## 局限性

上述结果只支持 frozen 30-sample setting 下的阶段性描述。仍需更大样本、hold evaluation 和 baseline comparison 才能支撑更强的泛化和比较性论断。当前材料不能用于声称 evidence-constrained path 已稳定，不能用于声称真实生产可用，也不能用于声称自动投喂控制已验证。
