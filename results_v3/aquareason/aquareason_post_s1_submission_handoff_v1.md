# AquaReason S1 后投稿准备交接 V1

本交接在 `s1_observation_evidence_formal_verification_v1/closure.md` 确认独立审查 PASS 后生效。科学结果以 Stage8 frozen primary、E3 diagnostic、E2 bounded secondary 为准；S1仅提供C1补充契约验证。

## 当前材料入口

- 主稿：`aquareason_stage9f_full_manuscript_draft_v2.md`。
- 投稿缺口：`aquareason_stage9f_final_submission_gap_check_v1.md`。
- S1技术报告：`s1_observation_evidence_formal_verification_v1/formal_verification_report.md`。
- S1补充表：`s1_observation_evidence_formal_verification_v1/supplementary_verification_matrix.csv`。
- S1独立审查及停止门：同目录 `independent_review.md`、`closure.md`。

## 后续顺序与完成标准

| 工作 | 下一步 | 完成标准 |
|---|---|---|
| 论文整合 | 在方法/可复现性部分引用S1，在补充材料放入七维矩阵；保留Stage8、E2、E3各自位置 | 正文明确49项测试、8内部case和288 trace记录的不同单位；不把S1列为新主实验，不声称完全独立loader/hash或traceability因果收益 |
| 选刊 | 按既有稿件范围筛选期刊，实时核验官方aims/scope、文章类型、版式、数据政策与费用；再确定目标刊 | 有可追溯的主投/备选比较与稿件适配理由，不凭旧分区或未核验费用定刊 |
| 图表 | 用既有冻结数据完成主稿四处figure占位及图注、panel、正文交叉引用；保留Stage8与E2区分 | 出图前确定Python或R；每张图有来源和分母、可复跑导出、视觉QA，不新增实验数据 |
| 引用 | 核验已有正文占位与reference候选，按目标期刊格式补齐 | DOI/元数据与被支持命题逐项匹配；无占位或虚构参考文献 |
| 投稿声明与工程材料 | 按既有gap check补齐Data/Code Availability、rights路径、伦理与作者声明、代码版本/环境/命令 | 使用已核实的真实信息，完成可分享范围核对，不把S1 PASS当作投稿就绪或公开发布授权 |

## 实验停止边界

停止新模型、新数据集、新case/gold、新prompt、S2 controller ablation、S3 stress cases、S4 external validation与新的性能统计假设。后续图表和论文可读冻结结果与运行排版/一致性检查；这不重开实验设计。

目前只完成阶段交接，未宣称主稿占位、选刊、最终图、引文与投稿声明均已处理。已有投稿前事项仍按原gap check完成。
