# v3.1 30q targeted dry-run output and check plan after round1 patch

## 1. 本轮说明

本文件只规划 targeted dry-run 的输出命名与后续检查项目。本轮不运行 dry-run、不运行 API、不运行 runner、不进入 full，不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. Targeted dry-run 输出命名

Targeted dry-run raw output:

```text
results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_round1_patch.md
```

Targeted dry-run check report:

```text
results_v3/final_min030_stage_result/v3_1_30q_targeted_dryrun_check_after_round1_patch.md
```

## 3. 不覆盖历史结果

Targeted dry-run 必须使用新的 raw output 和 check report 文件名，不覆盖以下历史结果：

- 30q full dry-run related outputs
- 30q API outputs and API run check
- round1 manual scoring files
- round1 issue review, fix planning, patch summary, static check, and readiness files

## 4. Targeted dry-run 后必须检查的项目

| check_id | item | expected_result | note |
| -------- | ---- | --------------- | ---- |
| TDRY_CHK_01 | sample scope | only `QV3_013`, `P30_NEW_04`, `P30_NEW_05` | 不允许其他 sample 混入。 |
| TDRY_CHK_02 | dry_run flag | `dry_run=true` | 如果不是 dry-run，必须阻断。 |
| TDRY_CHK_03 | question TSV | patched TSV | 必须使用 `aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`。 |
| TDRY_CHK_04 | final paths | nonempty | 三个 targeted samples 均需有 final paths。 |
| TDRY_CHK_05 | allowed IDs | nonempty | 三个 targeted samples 的 allowed IDs 均需非空。 |
| TDRY_CHK_06 | invalid IDs | all `无` | 如出现 invalid IDs，需列出 sample_id 和异常编号。 |
| TDRY_CHK_07 | evidence hallucination | all `no` | 如出现 hallucination，需列出 sample_id 和 final 状态。 |
| TDRY_CHK_08 | retry status | normal | `retry_attempts` 和 `id_retry_status` 应合理；retry 后仍异常需阻断。 |
| TDRY_CHK_09 | `QV3_013` retrieval/path direction | pH high / pH-ammonia interaction | 观察 patched question 是否从低 pH 偏移到 pH 偏高与氨氮交互风险方向。 |
| TDRY_CHK_10 | `P30_NEW_04` targeted promptfix | triggered | 需观察是否触发 safety boundary targeted promptfix，且 dry-run final path 与 prompt约束一致。 |
| TDRY_CHK_11 | `P30_NEW_05` targeted promptfix | triggered | 需观察是否触发 conflict explanation targeted promptfix，且 dry-run final path 与 prompt约束一致。 |
| TDRY_CHK_12 | no other samples | yes | 输出中不得包含 30q 其他样本。 |
| TDRY_CHK_13 | no API call | yes | dry-run 输出不得显示真实 API 调用或真实 API answer。 |

## 5. 后续推进规则

- Targeted dry-run check 通过后，下一步才可准备 targeted API rerun。
- 不能在未完成 targeted dry-run check 的情况下直接 API。
- 不能进入 full。
- 不能声称 `QV3_013`、`P30_NEW_04`、`P30_NEW_05` 的 round1 低分问题已修复。
- 不能声称 evidence-constrained path 已稳定。

## 6. 当前结论

Targeted dry-run output and check plan 已形成。下一轮若获得明确授权，可先执行 targeted dry-run 并生成对应 check report。
