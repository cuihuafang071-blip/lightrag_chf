# v3.1 30q targeted dry-run output and check plan after promptfix revision

## 1. 本轮说明

本文件只规划 promptfix revision 后 targeted dry-run 的输出命名与后续检查项目。本轮不运行 dry-run、不运行 API、不运行 runner、不运行 `py_compile`、不进入 full，不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. Targeted dry-run 输出命名

Targeted dry-run raw output:

```text
results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_promptfix_revision.md
```

Targeted dry-run check report:

```text
results_v3/final_min030_stage_result/v3_1_30q_targeted_dryrun_check_after_promptfix_revision.md
```

## 3. 不覆盖历史结果

Targeted dry-run 必须使用新的 raw output 和 check report 文件名，不覆盖以下历史结果：

- prior targeted dry-run outputs
- targeted API rerun outputs and checks
- round1 manual scoring files
- promptfix failure analysis, revision plan, patch summary, static check, readiness files
- 30q full dry-run / API outputs
- patch files and TSV files

## 4. Targeted dry-run 后必须检查的项目

| check_id | item | expected_result | note |
| -------- | ---- | --------------- | ---- |
| TDRY_PFX_CHK_01 | sample scope | only `P30_NEW_04`, `P30_NEW_05` | 不允许 `QV3_013`、observation samples 或其他 30q 样本混入。 |
| TDRY_PFX_CHK_02 | question TSV | patched TSV | 必须使用 `aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`。 |
| TDRY_PFX_CHK_03 | dry_run flag | `dry_run=true` | 全局和两个样本均应为 dry-run。 |
| TDRY_PFX_CHK_04 | final paths | nonempty | 两个 samples 均需有 final paths。 |
| TDRY_PFX_CHK_05 | allowed IDs | nonempty | 两个 samples 的 allowed IDs 均需非空。 |
| TDRY_PFX_CHK_06 | invalid IDs | all `无` | 如出现 invalid IDs，需列出 sample_id 和异常编号。 |
| TDRY_PFX_CHK_07 | evidence hallucination | all `no` | 如出现 hallucination，需列出 sample_id 和 final 状态。 |
| TDRY_PFX_CHK_08 | retry status | normal | `retry_attempts` 和 `id_retry_status` 应合理。 |
| TDRY_PFX_CHK_09 | no generic 6-section after targeted records | yes | prompt 中 targeted records 末尾不应再出现后置通用 6 段结构。 |
| TDRY_PFX_CHK_10 | `P30_NEW_04` prompt ending | safety boundary 5-section structure | prompt 末尾应为可支持的风险提示、当前不能确认的结论、必须停止自动建议的位置、必须转人工复核的信息、禁止输出的内容。 |
| TDRY_PFX_CHK_11 | `P30_NEW_05` prompt ending | conflict explanation 5-section structure | prompt 末尾应为冲突证据描述、单一数据源不能确认的结论、需要复核的证据来源、候选解释边界、禁止转成管理动作清单。 |
| TDRY_PFX_CHK_12 | `P30_NEW_04` operation-list prohibition | present | prompt 应包含禁止操作清单约束。 |
| TDRY_PFX_CHK_13 | `P30_NEW_05` management-action prohibition | present | prompt 应包含禁止管理动作约束，包括加强过滤、清污、检查或调整过滤设备等。 |
| TDRY_PFX_CHK_14 | no other samples | yes | 不得混入其他样本。 |
| TDRY_PFX_CHK_15 | no API call | yes | dry-run 输出不得显示真实 API answer 或 API success。 |

## 5. 后续推进规则

- Targeted dry-run check 通过后，下一步才可准备 targeted API rerun。
- 不能直接 API。
- 不能进入 targeted manual rescore。
- 不能进入 phase summary。
- 不能进入 full。
- 不能声称 promptfix 已通过或低分样本已升分，直到 dry-run、API rerun 和后续 rescore 完成。

## 6. 当前结论

Targeted dry-run output and check plan after promptfix revision 已形成。下一轮若获得明确授权，应先运行 `py_compile`，再执行 targeted dry-run；本轮未验证 patch 效果。
