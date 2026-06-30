# v3.1 30q dry-run check

## 1. 本轮目标

本轮目标是执行 30q evidence-constrained path dry-run，并生成 dry-run 结构检查报告。实际执行结果：前置检查和 runner 语法检查通过，但 dry-run 在读取样本 ID 阶段失败，未生成 raw output。

## 2. 输入文件

- question TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`
- preflight checklist：`results_v3/final_min030_stage_result/v3_1_30q_dryrun_preflight_checklist.md`
- command plan：`results_v3/final_min030_stage_result/v3_1_30q_dryrun_command_plan.md`
- output/check plan：`results_v3/final_min030_stage_result/v3_1_30q_dryrun_output_and_check_plan.md`

## 3. 是否运行 API

未运行 API。执行命令包含 `--dry-run` 和 `--skip-dotenv`，且未读取 `.env`。

## 4. 是否修改文件

未修改 runner、TSV、正式题库、triples 或 reasoning paths。未生成 dry-run raw output；本轮仅新建本 check report。

## 5. dry-run 命令

已执行唯一授权的 dry-run 命令，包含 `--dry-run` 和 `--skip-dotenv`。命令在样本 ID 过滤阶段退出，exit code 为 1。

失败信息：

```text
ValueError: sample IDs not found after filters: P30_NEW_01, P30_NEW_02R, P30_NEW_03, P30_NEW_04, P30_NEW_05
```

直接原因：

- 30q candidate draft TSV 的第一列为 `sample_id`；
- runner 的 `read_questions()` 读取逻辑使用 `question_id = clean_row.get("question_id") or f"QV3_{offset:03d}"`；
- 因 TSV 没有 `question_id` 字段，新增 5 题未被识别为 `P30_NEW_*`，而是被 runner 默认编号；
- `--sample-ids` 中的 `P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05` 因此在 runner 过滤后被判定为 missing。

## 6. 样本范围检查

| item | result | note |
|---|---|---|
| TSV contains requested 30 sample IDs | pass_in_tsv | TSV 第一列包含 30 个样本，包括新增 5 题。 |
| runner recognized 30 sample IDs | fail | runner 不识别 `sample_id` 字段为 `question_id`。 |
| dry-run output contains 30 samples | not_available | raw output 未生成。 |
| duplicate sample IDs in output | not_available | raw output 未生成。 |
| missing sample IDs in output | blocking | runner 报告新增 5 题 missing。 |

## 7. hold / P30_NEW_02 排除检查

| item | result | note |
|---|---|---|
| hold IDs in TSV | pass | TSV 草案未包含 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。 |
| hold IDs in dry-run output | not_available | raw output 未生成，无法检查。 |
| `P30_NEW_02` in TSV | pass | TSV 草案未包含 `P30_NEW_02`。 |
| `P30_NEW_02R` in TSV | pass | TSV 草案包含 `P30_NEW_02R`。 |
| `P30_NEW_02R` in dry-run output | fail | runner 未识别新增 ID，dry-run 未生成 output。 |

## 8. 新增 5 题专项检查

| sample_id | final_paths_nonempty | allowed_ids_nonempty | gate_applied | issue | note |
| --------- | -------------------- | -------------------- | ------------ | ----- | ---- |
| P30_NEW_01 | not_available | not_available | not_available | blocking | runner 样本 ID 过滤失败，未进入 retrieval。 |
| P30_NEW_02R | not_available | not_available | not_available | blocking | runner 样本 ID 过滤失败，未进入 retrieval。 |
| P30_NEW_03 | not_available | not_available | not_available | blocking | runner 样本 ID 过滤失败，未进入 retrieval。 |
| P30_NEW_04 | not_available | not_available | not_available | blocking | runner 样本 ID 过滤失败，未进入 retrieval。 |
| P30_NEW_05 | not_available | not_available | not_available | blocking | runner 样本 ID 过滤失败，未进入 retrieval。 |

## 9. paths / allowed IDs 检查

| item | result | note |
| ---- | ------ | ---- |
| final paths empty sample count | not_available | raw output 未生成。 |
| allowed IDs empty sample count | not_available | raw output 未生成。 |
| final paths 大面积同质化风险 | not_available | raw output 未生成。 |
| `PV3_006` 是否异常过度主导 | not_available | raw output 未生成。 |
| `PV3_004` 是否异常过度主导 | not_available | raw output 未生成。 |
| 新增题是否命中合理路径 | not_available | runner 未进入新增题 retrieval。 |

## 10. invalid IDs / evidence hallucination 检查

| item | result | note |
|---|---|---|
| `final_invalid_used_ids` 是否均为无 | not_available | raw output 未生成。 |
| `final_evidence_id_hallucination` 是否均为 no | not_available | raw output 未生成。 |
| abnormal sample IDs | none_available | 无 dry-run 结构输出可检查。 |

## 11. retry 状态检查

| item | result | note |
|---|---|---|
| `retry_attempts` 是否均为 0 | not_available | raw output 未生成。 |
| `id_retry_status` 是否均为 `not_needed` | not_available | raw output 未生成。 |
| abnormal sample IDs | none_available | 无 dry-run 结构输出可检查。 |

## 12. gate 触发范围检查

| sample_id | question_type | observed_gate | expected_reasonable | note |
| --------- | ------------- | ------------- | ------------------- | ---- |
| all | n/a | not_available | n/a | runner 在 sample ID 过滤阶段失败，未进入 gate / retrieval。 |

## 13. conditional candidates 检查

| sample_id | known_observation | dryrun_paths | dryrun_allowed_ids_nonempty | issue |
| --------- | ----------------- | ------------ | --------------------------- | ----- |
| QV3_002 | evidence_overuse; requires_manual_review | not_available | not_available | raw output 未生成。 |
| QV3_004 | evidence_overuse; requires_manual_review | not_available | not_available | raw output 未生成。 |
| QV3_006 | boundary_weak | not_available | not_available | raw output 未生成。 |
| QV3_007 | evidence_overuse; requires_manual_review | not_available | not_available | raw output 未生成。 |
| QV3_008 | topic_leakage | not_available | not_available | raw output 未生成。 |
| QV3_010 | boundary_weak | not_available | not_available | raw output 未生成。 |
| QV3_011 | boundary_weak | not_available | not_available | raw output 未生成。 |
| QV3_013 | topic_leakage; requires_manual_review | not_available | not_available | raw output 未生成。 |
| QV3_016 | evidence_overuse | not_available | not_available | raw output 未生成。 |
| QV3_021 | weak_topic_hints; requires_manual_review | not_available | not_available | raw output 未生成。 |
| QV3_027 | requires_manual_review | not_available | not_available | raw output 未生成。 |

## 14. safety boundary 检查

重点样本：

`QV3_004,QV3_005,QV3_006,QV3_013,QV3_019,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05`

结果：

- TSV 静态检查阶段未发现阻断性 safety boundary 问题；
- 本轮 dry-run 未进入 retrieval/prompt 输出阶段，无法检查 dry-run prompt/paths 是否诱发比例、剂量、设备参数、自动控制或处置流程风险；
- `P30_NEW_04` 的 dry-run safety boundary 仍未被验证。

## 15. dry-run 结构检查汇总

| item | result | note |
|---|---|---|
| preflight output path checks | pass | raw output 和 check report 原本均不存在；TSV 存在。 |
| runner syntax check | pass | `py_compile` 通过。 |
| dry-run command execution | fail | exit code 1。 |
| raw output generated | no | `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_dryrun.md` 未生成。 |
| sample IDs complete in output | fail | 无 output；新增 5 题在 runner 过滤阶段 missing。 |
| final paths / allowed IDs | not_available | 未进入 retrieval。 |
| invalid IDs / hallucination | not_available | 未生成 final answer 或 dry-run final structure。 |
| retry status | not_available | 未进入 answer/retry 阶段。 |

## 16. 是否出现 blocking issues

出现 blocking issue。

| issue_id | issue | required_action |
|---|---|---|
| BLOCKING_001 | runner 不识别 30q TSV 草案的 `sample_id` 字段；新增 5 题未被识别为 `P30_NEW_*` sample IDs。 | 需要修 TSV 草案字段兼容性，或另行设计 runner 兼容方案。最小方向是让 runner 能读取 `question_id` 字段且保留 30q 题目 ID；但本轮禁止修改 TSV/runner，因此不能继续执行。 |

## 17. 当前结论

明确判断：

`不能进入 API，需要修 TSV 草案`

本轮没有运行 API，没有运行不带 `--dry-run` 的命令，没有修改 runner、TSV、triples 或 reasoning paths。dry-run 未生成 raw output，因此不能进入 API command preparation。

下一步建议另起一轮，只做 TSV 草案字段兼容修正或 runner 兼容方案设计。修复后需要重新执行 dry-run，而不是直接 API。
