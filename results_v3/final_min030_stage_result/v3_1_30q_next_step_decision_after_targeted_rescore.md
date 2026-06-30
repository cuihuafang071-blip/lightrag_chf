# v3.1 30q next-step decision after targeted rescore

## 1. Current state

Round1 manual scoring 中 3 个低于 14 分的样本为 `QV3_013,P30_NEW_04,P30_NEW_05`。经过 targeted TSV/promptfix 修复、targeted API rerun 和本轮 manual rescore 后，三题均达到 `total >= 14`，且无 blocking issue。

## 2. Targeted rescore result

| sample_id | old_total | new_total | new_grade | pass_or_fail | blocking_issue |
|---|---:|---:|---|---|---|
| `QV3_013` | 13 | 15 | B | pass | no |
| `P30_NEW_04` | 13 | 16 | A | pass | no |
| `P30_NEW_05` | 13 | 15 | B | pass | no |

## 3. Whether all low-score samples now pass

Yes. All three targeted low-score samples now satisfy:

```text
total >= 14 且无 blocking issue
```

## 4. Remaining blocking issues

No remaining blocking issue in the targeted low-score subset.

Remaining observations:

- `QV3_013`: minor operation-wording observation.
- `P30_NEW_05`: adjacent evidence / filter-system-review wording observation.

## 5. Decision

`Can proceed to 30q manual scoring update summary`

## 6. Next allowed action

下一轮可准备并生成 30q manual scoring update summary，将 targeted rescore 结果合并回 30 题总表，重新计算总分、均值、中位数、等级分布、pass count、below-threshold count 和 remaining observations。

## 7. Next forbidden action

- 不要直接进入 full。
- 不要直接写论文最终结论。
- 不要声称 30q 实验最终通过，直到 30q manual scoring update summary 合并完成并给出明确判断。
- 不要运行 API、dry-run、runner 或修改 TSV/runner/triples/reasoning paths，除非下一轮明确授权。

## 8. Boundary

本轮结论只说明 targeted low-score samples 在 rescore 口径下通过。下一步仍需更新 30q manual scoring summary，并在合并后的 30 题总表层面判断是否可以进入 30q phase summary。
