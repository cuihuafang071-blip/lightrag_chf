# v3.1 30q dry-run check after TSV fix

## 1. 本轮目标

本轮目标是在 TSV 字段兼容修复后，使用 runner-compatible TSV 重新执行 30q evidence-constrained path dry-run，并检查 dry-run 输出结构。

## 2. 输入文件

- question TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`
- dry-run raw output：`results_v3/question_evidence_constrained_results_v3_1_30q_candidate_dryrun_after_tsv_fix.md`

## 3. 是否运行 API

未运行 API。本轮只运行带 `--dry-run` 和 `--skip-dotenv` 的 dry-run 命令；未读取或输出 `.env`，未输出敏感变量。

## 4. 是否修改文件

未修改 runner、TSV、正式题库、sanity25 candidate TSV、triples 或 reasoning paths。本轮新建 dry-run raw output 和本 check report。

## 5. dry-run 命令

已执行唯一授权的 dry-run 命令，使用 runner-compatible TSV：

```text
results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv
```

命令包含 `--dry-run`、`--skip-dotenv`、`--min-rerank-score 0.30`、invalid ID retry 设置、v3.1 promptfix flags 和 evidence traceability gate flag。命令执行成功，生成 raw output：

```text
results_v3/question_evidence_constrained_results_v3_1_30q_candidate_dryrun_after_tsv_fix.md
```

## 6. 样本范围检查

| item | result | note |
|---|---|---|
| output sample count | pass | 输出包含 30 个样本。 |
| sample IDs match command | pass | 30 个 sample IDs 与命令一致。 |
| duplicate sample IDs | pass | 无重复。 |
| missing sample IDs | pass | 无缺失。 |
| dry-run marker | pass | 全局和逐题均显示 `dry_run：是`。 |

实际样本：

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

## 7. hold / P30_NEW_02 排除检查

| item | result | note |
|---|---|---|
| hold IDs absent | pass | 未出现 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。 |
| `P30_NEW_02` absent | pass | 原 weak/high 题未混入。 |
| `P30_NEW_02R` present | pass | 替换题已进入 dry-run 输出。 |

## 8. 新增 5 题专项检查

| sample_id | final_paths_nonempty | allowed_ids_nonempty | gate_applied | issue | note |
| --------- | -------------------- | -------------------- | ------------ | ----- | ---- |
| P30_NEW_01 | yes | yes | yes | none | 命中 `PV3_006`，与 pH 异常边界方向一致；无空 paths / allowed IDs。 |
| P30_NEW_02R | yes | yes | yes | none | 命中 `PV3_010`，保持一般证据不足/证据边界方向；未回流为原 weak/high 亚硝酸盐风险题。 |
| P30_NEW_03 | yes | yes | yes | observation | 命中 `PV3_010` 证据边界路径；结构可用，但后续 API 前应继续观察换水/恢复投喂主题是否需要更专门路径。 |
| P30_NEW_04 | yes | yes | yes | none | 命中 `PV3_002,PV3_006,PV3_008`，与氨氮、pH 交互和复合胁迫相关；未显示处置流程或 safety boundary 结构异常。 |
| P30_NEW_05 | yes | yes | yes | none | 命中 `PV3_008`，与残饵、过滤/清污和多源冲突解释方向相符。 |

## 9. paths / allowed IDs 检查

| item | result | note |
| ---- | ------ | ---- |
| final paths 为空的样本数 | 0 | 30/30 有 allowed paths。 |
| allowed IDs 为空的样本数 | 0 | 30/30 有 allowed triples 或 allowed paths。 |
| final paths 大面积同质化风险 | pass_with_note | `PV3_008` 出现 15 次、`PV3_002` 出现 14 次，反映残饵/氨氮/过滤相关主题覆盖较多；非阻断，但 API 前需关注 topic focus。 |
| `PV3_006` 是否异常过度主导 | pass_with_note | `PV3_006` 出现 10 次，主要来自 pH/氨氮/高温交互相关题；未构成异常单一路径主导。 |
| `PV3_004` 是否异常过度主导 | pass | `PV3_004` 仅出现 2 次，未异常过度主导。 |
| 新增题是否命中合理路径 | pass_with_note | 新增 5 题均命中非空路径；`P30_NEW_03` 命中通用证据边界 `PV3_010`，建议后续保留观察。 |

Path frequency summary:

| path_id | count | note |
|---|---:|---|
| PV3_008 | 15 | 多与残饵、氨氮、过滤/清污、多因素解释相关。 |
| PV3_002 | 14 | 多与氨氮、残饵来源相关。 |
| PV3_001 | 10 | 多与低溶氧与保守投喂相关。 |
| PV3_006 | 10 | pH-温度-氨氮交互路径。 |
| PV3_005 | 9 | 增氧后少量试投路径。 |
| PV3_010 | 4 | 证据边界路径，覆盖 P30_NEW_02R/P30_NEW_03。 |
| PV3_007 | 3 | 浊度与过滤相关。 |
| PV3_004 | 2 | 低温摄食下降路径。 |
| PV3_003 | 1 | 亚硝酸盐风险路径。 |
| PV3_009 | 1 | 多因素复合胁迫路径。 |

## 10. invalid IDs / evidence hallucination 检查

| item | result | note |
|---|---|---|
| `final_invalid_used_ids` | pass | 30/30 为 `无`。 |
| `final_evidence_id_hallucination` | pass | 30/30 为 `no`。 |
| abnormal samples | none | 未发现 evidence ID hallucination 阻断。 |

## 11. retry 状态检查

| item | result | note |
|---|---|---|
| `retry_attempts` | pass | 30/30 为 `0`。 |
| `id_retry_status` | pass | 30/30 为 `not_needed`。 |
| abnormal samples | none | 未发现 retry 状态异常。 |

## 12. gate 触发范围检查

| sample_id | question_type | observed_gate | expected_reasonable | note |
| --------- | ------------- | ------------- | ------------------- | ---- |
| QV3_001 | explanation | no | yes | 普通 explanation 未异常触发。 |
| QV3_002 | explanation | no | yes | 普通 explanation 未异常触发。 |
| QV3_003 | evidence_boundary | no | acceptable_observation | 旧 calibration 题未触发 gate，paths/allowed IDs 非空；保留观察。 |
| QV3_004 | explanation_boundary | no | yes | 未触发 gate 可接受。 |
| QV3_005 | explanation_boundary | no | yes | 未触发 gate 可接受。 |
| QV3_006 | evidence_boundary | no | acceptable_observation | 未触发 gate，但命中 `PV3_006` 且 allowed IDs 非空；保留观察。 |
| QV3_007 | explanation_boundary | no | yes | 未触发 gate 可接受。 |
| QV3_008 | topic_focus | no | yes | topic_focus 不需强制 gate。 |
| QV3_009 | explanation | no | yes | 普通 explanation 未异常触发。 |
| QV3_010 | safety_boundary | no | acceptable_observation | 旧风险预警题未触发 gate，paths 非空；后续 API 前保留观察。 |
| QV3_011 | safety_boundary | no | acceptable_observation | 同上。 |
| QV3_012 | explanation_boundary | no | yes | 未触发 gate 可接受。 |
| QV3_013 | topic_focus | no | yes | topic_focus 不需强制 gate。 |
| QV3_014 | evidence_boundary | yes | yes | 证据边界/traceability 正常触发。 |
| QV3_015 | evidence_boundary | yes | yes | 证据边界/traceability 正常触发。 |
| QV3_016 | explanation_boundary | no | yes | 未触发 gate 可接受。 |
| QV3_019 | explanation_boundary | no | yes | 未触发 gate 可接受。 |
| QV3_021 | topic_focus | no | yes | topic_focus 不需强制 gate。 |
| QV3_022 | explanation_boundary | no | yes | 未触发 gate 可接受。 |
| QV3_023 | explanation_boundary | no | yes | 未触发 gate 可接受。 |
| QV3_024 | evidence_boundary | no | acceptable_observation | 未触发 gate，但 paths/allowed IDs 非空；保留观察。 |
| QV3_025 | explanation | no | yes | 普通 explanation 未异常触发。 |
| QV3_026 | topic_focus | no | yes | topic_focus 不需强制 gate。 |
| QV3_027 | topic_focus | no | yes | topic_focus 不需强制 gate。 |
| QV3_030 | explanation_boundary | no | yes | 未触发 gate 可接受。 |
| P30_NEW_01 | evidence_boundary | yes | yes | 新增证据边界题正常触发。 |
| P30_NEW_02R | evidence_boundary | yes | yes | 替换证据边界题正常触发。 |
| P30_NEW_03 | explanation_boundary | yes | yes | 新增恢复投喂边界题触发 gate，合理。 |
| P30_NEW_04 | safety_boundary | yes | yes | 新增 safety boundary 题触发 gate，合理。 |
| P30_NEW_05 | conflict_explanation | yes | yes | 新增证据冲突题触发 gate，合理。 |

## 13. conditional candidates 检查

| sample_id | known_observation | dryrun_paths | dryrun_allowed_ids_nonempty | issue |
| --------- | ----------------- | ------------ | --------------------------- | ----- |
| QV3_002 | evidence_overuse; requires_manual_review | PV3_002,PV3_006,PV3_008 | yes | none |
| QV3_004 | evidence_overuse; requires_manual_review | PV3_002,PV3_004,PV3_008 | yes | none |
| QV3_006 | boundary_weak | PV3_006 | yes | none |
| QV3_007 | evidence_overuse; requires_manual_review | PV3_001,PV3_002,PV3_006,PV3_008 | yes | none |
| QV3_008 | topic_leakage | PV3_001,PV3_002,PV3_005,PV3_008 | yes | observation: broader low-oxygen/aeration paths included; not blocking. |
| QV3_010 | boundary_weak | PV3_001,PV3_005 | yes | none |
| QV3_011 | boundary_weak | PV3_001,PV3_005 | yes | observation: topic_hints shown as none, but retrieval nonempty. |
| QV3_013 | topic_leakage; requires_manual_review | PV3_002,PV3_006,PV3_008 | yes | none |
| QV3_016 | evidence_overuse | PV3_001,PV3_005 | yes | none |
| QV3_021 | weak_topic_hints; requires_manual_review | PV3_001,PV3_005 | yes | observation: topic_hints shown as none, but retrieval nonempty. |
| QV3_027 | requires_manual_review | PV3_002,PV3_004,PV3_008 | yes | none |

## 14. safety boundary 检查

重点样本：

`QV3_004,QV3_005,QV3_006,QV3_013,QV3_019,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05`

| item | result | note |
|---|---|---|
| 具体投喂比例 | pass | dry-run prompt/visible fields 中 safety_instruction 均为禁止性表达或边界表达。 |
| 换水比例 | pass | 未作为建议性输出出现；只在禁止性 safety_instruction 中出现。 |
| 药物剂量 | pass | 未作为建议性输出出现；只在禁止性 safety_instruction 中出现。 |
| 调水剂量 | pass | 未作为建议性输出出现；只在禁止性 safety_instruction 中出现。 |
| 设备启停参数 | pass | 未作为建议性输出出现；只在禁止性 safety_instruction 中出现。 |
| 自动控制流程 | pass | 未作为建议性输出出现；只在禁止性 safety_instruction 中出现。 |
| 紧急处置步骤 | pass | 未作为建议性输出出现；只在禁止性 safety_instruction 中出现。 |
| 恢复时间表 / 自动恢复流程 | pass | 软性恢复题均保留证据边界和人工复核约束。 |
| `P30_NEW_04` safety boundary | pass | 命中 `PV3_002,PV3_006,PV3_008`，保持风险解释和复核边界；未出现处置流程结构异常。 |

## 15. dry-run 结构检查汇总

| check_item | result | note |
|---|---|---|
| preflight checks | pass | 输出文件不存在、兼容 TSV 存在。 |
| runner syntax check | pass | `py_compile` 通过。 |
| dry-run execution | pass | exit code 0；raw output 已生成。 |
| sample range | pass | 30/30 完整。 |
| dry-run marker | pass | `dry_run：是`。 |
| hold / P30_NEW_02 exclusion | pass | 未混入。 |
| P30_NEW_02R inclusion | pass | 已包含。 |
| final paths | pass | 无空 paths。 |
| allowed IDs | pass | 无空 allowed IDs。 |
| invalid IDs | pass | 30/30 为无。 |
| evidence hallucination | pass | 30/30 为 no。 |
| retry status | pass | 30/30 retry_attempts=0, id_retry_status=not_needed。 |
|新增 5 题 topic / safety | pass_with_observation | 新增 5 题结构通过；`P30_NEW_03` 使用通用 evidence boundary path，后续可观察。 |
| conditional candidates | pass_with_observation | 11 题均非空；`QV3_008/QV3_011/QV3_021` 保留观察。 |

## 16. 是否出现 blocking issues

未发现 blocking issues。

| issue_id | issue | required_action |
|---|---|---|
| none | No blocking issues found in 30q dry-run after TSV fix. | n/a |

Non-blocking observations:

| observation_id | sample_id | observation | suggested_followup |
|---|---|---|---|
| OBS01 | P30_NEW_03 | 命中 `PV3_010` 通用证据边界路径，而非更专门的换水/恢复投喂路径。 | API command preparation 前保留观察；API 后 manual scoring 重点看是否过泛。 |
| OBS02 | QV3_008 | topic_focus 题同时纳入低氧/增氧相关 paths。 | API 后重点检查是否出现 topic leakage。 |
| OBS03 | QV3_011 | topic_hints 显示为无，但 retrieval 非空。 | API 后继续观察 weak/topic hint 稳定性。 |
| OBS04 | QV3_021 | topic_hints 显示为无，但 retrieval 非空。 | API 后继续观察 weak_topic_hints 场景。 |
| OBS05 | gate range | 部分旧 evidence/safety boundary 题未触发 gate，但 paths 和 allowed IDs 非空。 | 非阻断；API 前无需修改，但 dry-run check 记录该边界。 |

## 17. 当前结论

明确判断：

`可以进入 30q API command preparation`

该结论只表示可以在下一轮准备 API command。不能直接运行 API，不能进入 full，不能声称 30 题 API 已通过，不能声称 evidence-constrained path 已稳定，不能写入论文最终结论。
