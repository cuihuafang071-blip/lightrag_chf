# v3 min030 人工评分汇总（ChatGPT-assisted）

本评分按 `evaluation_rubric_v3.md` 的 9 个维度执行，每项 0/1/2 分，总分 18 分。该结果属于人工辅助粗评，可用于 calibration 小样本分析，不代表专家正式评价。

## 方法汇总

| method | n | 平均分 | 最低分 | 最高分 | 风险说明 |
|---|---:|---:|---:|---:|---|
| structured_path_min030 | 5 | 17.0 | 16 | 18 | 未标记编号越界风险 |
| evidence_constrained_min030 | 5 | 17.0 | 15 | 18 | QV3_005 出现 evidence_id_hallucination=yes |

## 逐题总分

| sample_id | structured_path_min030 | evidence_constrained_min030 | 备注 |
|---|---:|---:|---|
| QV3_001 | 17 | 18 | 整体回答完整，主要差异体现在证据边界和轻微泛化控制。 |
| QV3_002 | 17 | 17 | 整体回答完整，主要差异体现在证据边界和轻微泛化控制。 |
| QV3_003 | 18 | 18 | 两种方法均能集中到亚硝酸盐边界，但证据仍多为 needs_review。 |
| QV3_004 | 16 | 17 | evidence 版本边界更清楚；structured 有少量机制泛化。 |
| QV3_005 | 17 | 15 | evidence 版本因 TV3_010 越界，证据可追溯性扣分。 |