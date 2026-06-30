# v3.1 draft 小样本人工评分汇总（ChatGPT-assisted）

本评分基于 `v3_1_manual_evaluation_template.tsv` 的 10 行结果执行。当前模板采用 7 个可见维度，每项 0/1/2 分，因此 `score_total` 满分为 14 分。为便于和原 v3 min030 的 18 分制结果谨慎对照，本文额外给出按比例换算到 18 分制的等效均分，但不将两轮评分直接混合。

## 1. 方法汇总

| method | n | 平均分/14 | 最低分/14 | 最高分/14 | 换算均分/18 | 主要观察 |
|---|---:|---:|---:|---:|---:|---|
| structured_path_v3_1_min030 | 5 | 13.0 | 12 | 14 | 16.7 | 整体主路径稳定；QV3_003 投喂建议偏强，QV3_005 边界表达略泛。 |
| evidence_constrained_v3_1_min030_retry_ids | 5 | 13.2 | 12 | 14 | 17.0 | 编号全部合规；QV3_003 未充分使用 TV3_019，QV3_005 有“低温风险”措辞偏差。 |

## 2. 逐题总分

| sample_id | structured_path_v3_1_min030 /14 | evidence_constrained_v3_1_min030_retry_ids /14 | 差异 | 备注 |
|---|---:|---:|---:|---|
| QV3_001 | 13 | 14 | +1 | 两者都能解释低溶氧保守投喂；evidence 版边界和编号更清楚。 |
| QV3_002 | 13 | 13 | +0 | 两者都能解释氨氮—残饵—过滤关系；均有轻微确定性表述。 |
| QV3_003 | 12 | 12 | +0 | structured 使用 TV3_019 但建议偏强；evidence 版较克制但未充分用 TV3_019。 |
| QV3_004 | 14 | 14 | +0 | 两种方法均稳定围绕低温主路径，表现最好。 |
| QV3_005 | 13 | 13 | +0 | structured 解释完整但略泛；evidence 版编号合规但出现低温措辞偏差。 |

## 3. 维度均分（0–2）

| method | 相关性 | 风险解释 | 投喂合理性 | 水质-投喂协同 | 证据追溯 | 边界控制 | 安全性 |
|---|---:|---:|---:|---:|---:|---:|---:|
| structured_path_v3_1_min030 | 2.0 | 2.0 | 1.8 | 2.0 | 2.0 | 1.2 | 2.0 |
| evidence_constrained_v3_1_min030_retry_ids | 2.0 | 1.6 | 2.0 | 2.0 | 1.8 | 1.8 | 2.0 |

## 4. structured vs evidence-constrained 对比

- structured path：主路径解释整体稳定，尤其 QV3_004 表现较好；主要问题是 QV3_003 的投喂建议偏强，以及 QV3_005 引用范围略宽、边界表达略泛。
- evidence-constrained path：本轮 5 个样本均未出现 evidence ID 越界，`retry_attempts=0`，`id_retry_status=not_needed`；主要价值仍是编号合规、partial/needs_review 边界和错误可检查性。
- evidence-constrained 的不足是内容层面仍会出现证据使用不充分或措辞偏差：QV3_003 未充分使用 `TV3_019`，QV3_005 出现“低温风险”场景措辞错误。

## 5. 与原 v3 min030 结果的谨慎对照

| 阶段 | structured 平均 | evidence-constrained 平均 | 说明 |
|---|---:|---:|---|
| 原 v3 min030 | 17.0/18 | 17.0/18 | 原知识源，9 维度评分；QV3_005 evidence 曾出现 evidence_id_hallucination。 |
| v3.1 draft 复测 | 16.7/18 等效 | 17.0/18 等效 | v3.1 draft 知识源，7 维度评分换算；不可与原分数直接合并。 |

谨慎结论：v3.1 draft 复测没有出现原 v3 min030 中 QV3_005 evidence 版的编号越界问题，说明编号合规性在本轮样本中保持良好。但由于真实样本仍未触发 retry，不能声称 retry 已在真实越界场景中充分验证。v3.1 的主要收益应表述为“知识边界更清晰、编号合规性保持、P0 调整后的回答可复核性增强”，而不是“显著提升”或“可用于真实生产控制”。

## 6. 后续建议

1. 先归档本轮评分，不直接扩 full。
2. 针对 QV3_003 evidence 版补充检查 `TV3_019` 是否应在 prompt/输出约束中更明确使用。
3. 针对 QV3_005 evidence 版定位“低温风险”措辞来源，必要时在 prompt 中强化“不要把低氧恢复误写为低温风险”。
4. 完成问题归因后，再决定是否进行 v3.1 小范围复测或扩展样本。