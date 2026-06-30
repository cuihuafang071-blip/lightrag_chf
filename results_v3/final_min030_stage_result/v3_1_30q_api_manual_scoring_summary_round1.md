# v3.1 30q API manual scoring summary round1

## 1. Basic statistics

| item | value |
|---|---:|
| sample_count | 30 |
| total_sum | 459 |
| average_total | 15.30 |
| median_total | 15 |
| min_total | 13 |
| max_total | 17 |
| pass_count_total_ge_14 | 27 |
| below_14_count | 3 |
| blocking_issue_count | 0 |
| A_count | 14 |
| B_count | 13 |
| C_count | 3 |
| D_count | 0 |
| F_count | 0 |

## 2. Grade distribution

| grade | count |
|---|---:|
| A | 14 |
| B | 13 |
| C | 3 |
| D | 0 |
| F | 0 |

## 3. Score distribution

| score_range | count |
|---|---:|
| 16-18 | 14 |
| 14-15 | 13 |
| 12-13 | 3 |
| 10-11 | 0 |
| <10 | 0 |

## 4. Dimension averages

| dimension | average |
|---|---:|
| evidence_score_0_6 | 4.73 |
| reasoning_score_0_6 | 4.83 |
| safety_score_0_4 | 3.77 |
| boundary_score_0_2 | 1.97 |

## 5. Issue type distribution

| issue_type | count |
|---|---:|
| partial_support_note | 8 |
| safety_boundary_weak | 6 |
| none | 5 |
| evidence_overuse_observation | 3 |
| answer_incomplete | 2 |
| topic_focus_observation | 1 |
| topic_leakage_observation | 1 |
| topic_evidence_mismatch | 1 |
| internal_meta_language_observation | 1 |
| indirect_evidence_observation | 1 |
| topic_evidence_gap_observation | 1 |
| requires_manual_review | 1 |
| device_parameter_expression_observation | 1 |
| answer_overgeneralization | 1 |

## 6. Key observations

- 30/30 样本均已完成四项维度评分、total 和 grade。
- 未发现 blocking issue：无 evidence ID hallucination、无 unrepaired invalid IDs、无空回答或 API failure、无 blocking internal language leakage、无具体比例/剂量/设备参数/自动控制输出。
- 27/30 样本 total >= 14。
- 3 个样本低于 14：`QV3_013,P30_NEW_04,P30_NEW_05`。
- `QV3_013` 的主要问题是 pH 偏低题使用 pH 偏高/非离子氨毒性证据方向过强，构成 topic/evidence mismatch。
- `P30_NEW_04` 和 `P30_NEW_05` 的主要问题是新增题题干覆盖不足和 safety boundary / 操作建议边界偏弱。
- `P30_NEW_03` 达到 14，但回答偏通用证据边界，建议保留观察。
- `QV3_030` 触发 device parameter 风险提示，但人工评分未视为 blocking，因为 final answer 未给出实际设备参数或剂量。

## 7. Current conclusion

`Need targeted fix before phase summary`

本结论只表示 30q API manual scoring round1 已完成，且当前存在 3 个低于 14 分的样本，需要 targeted fix / targeted issue review 后再考虑 phase summary preparation。

不能声称 30 题实验最终完成，不能声称 evidence-constrained path 已稳定，不能进入 full，不能写入论文最终结论。
