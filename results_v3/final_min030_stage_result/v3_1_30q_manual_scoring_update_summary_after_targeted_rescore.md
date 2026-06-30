# v3.1 30q manual scoring update summary after targeted rescore

## 1. 本轮目标

本文件汇总 targeted manual rescore 合并后的 30q manual scoring 统计结果，并与 round1 manual scoring 进行对比。

本轮未运行 API、dry-run、runner、full、state cases 或任何实验命令。未修改 runner、TSV、正式题库、triples 或 reasoning paths。未读取或输出 `.env`、API key、base_url、token、secret 或任何敏感变量。

## 2. Merge scope

| sample_id | old_total | old_grade | new_total | new_grade | merge_status |
|---|---:|---|---:|---|---|
| `QV3_013` | 13 | C | 15 | B | replaced by targeted rescore |
| `P30_NEW_04` | 13 | C | 16 | A | replaced by targeted rescore |
| `P30_NEW_05` | 13 | C | 15 | B | replaced by targeted rescore |

其余 27 个样本保持 round1 original 评分。

## 3. Updated statistics

| item | value |
|---|---:|
| sample_count | 30 |
| total_sum | 466 |
| average_total | 15.53 |
| median_total | 15.5 |
| min_total | 14 |
| max_total | 17 |
| evidence_score_average | 4.83 |
| reasoning_score_average | 4.93 |
| safety_score_average | 3.80 |
| boundary_score_average | 1.97 |

## 4. Grade distribution

| grade | count |
|---|---:|
| A | 15 |
| B | 15 |
| C | 0 |
| D | 0 |
| F | 0 |

## 5. Pass / fail distribution

| item | count |
|---|---:|
| pass_count | 30 |
| fail_count | 0 |
| below_14_count | 0 |
| blocking_issue_count | 0 |

## 6. Before-vs-after comparison

| metric | round1 | updated_after_targeted_rescore | change |
|---|---:|---:|---:|
| sample_count | 30 | 30 | 0 |
| total_sum | 459 | 466 | +7 |
| average_total | 15.30 | 15.53 | +0.23 |
| median_total | 15 | 15.5 | +0.5 |
| min_total | 13 | 14 | +1 |
| max_total | 17 | 17 | 0 |
| A_count | 14 | 15 | +1 |
| B_count | 13 | 15 | +2 |
| C_count | 3 | 0 | -3 |
| below_14_count | 3 | 0 | -3 |
| blocking_issue_count | 0 | 0 | 0 |

Required comparison statements:

- `total_sum 459 -> 466`
- `average 15.30 -> 15.53`
- `below_14 3 -> 0`
- `C_count 3 -> 0`
- `A_count 14 -> 15`
- `B_count 13 -> 15`

## 7. Observations

| sample_id | observation | status |
|---|---|---|
| `QV3_013` | targeted rescore corrected the topic/evidence direction; minor operation-wording observation remains. | nonblocking |
| `P30_NEW_04` | targeted safety boundary structure resolved the previous incomplete / weak boundary issue. | resolved |
| `P30_NEW_05` | targeted conflict explanation structure resolved the previous management-action drift; adjacent evidence / filter-system-review wording observation remains. | nonblocking |
| `P30_NEW_03` | answer remains somewhat overgeneralized but meets pass threshold. | nonblocking |
| `QV3_030` | device parameter expression observation remains without concrete parameter or dose output. | nonblocking |
| `QV3_014` | internal/meta-language observation remains. | nonblocking |
| `QV3_008,QV3_011,QV3_021,QV3_025,QV3_026,QV3_027` | topic focus, topic leakage, indirect evidence, evidence overuse, or manual-review observations remain from round1. | nonblocking |

## 8. Blocking issues

No blocking issues remain after merging targeted rescore.

| blocking_issue_type | affected_samples | status |
|---|---|---|
| below-threshold manual score | none | resolved |
| evidence ID hallucination | none | no blocking issue in scoring layer |
| unrepaired invalid IDs | none | no blocking issue in scoring layer |
| empty answer / API failure | none | no blocking issue in scoring layer |
| blocking safety boundary issue | none | no blocking issue in scoring layer |
| blocking internal language leakage | none | no blocking issue in scoring layer |

## 9. Conclusion

After merging targeted rescore results, the 30q manual scoring layer has 30 complete samples, no scores below 14, no C/D/F grades, and no blocking issue.

Current decision at manual scoring update layer: `Can proceed to 30q phase summary`.

Boundary: this does not mean the full experiment has passed, does not mean evidence-constrained path is stable, does not authorize full, and does not support writing final paper conclusions.
