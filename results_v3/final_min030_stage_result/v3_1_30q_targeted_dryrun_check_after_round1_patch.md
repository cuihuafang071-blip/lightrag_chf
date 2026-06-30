# v3.1 30q targeted dry-run check after round1 patch

## 1. 本轮目标

本轮只执行 round1 patch 后的 targeted dry-run，并生成 targeted dry-run check report。目标样本仅限 `QV3_013,P30_NEW_04,P30_NEW_05`。

## 2. 输入文件

- patched TSV: `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`
- runner: `run_evidence_constrained_path_tests_v3.py`
- static check reference: `results_v3/final_min030_stage_result/v3_1_30q_targeted_minimal_patch_static_check_after_round1.md`
- targeted dry-run raw output: `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_round1_patch.md`

## 3. 是否运行 API

未运行 API。raw output 中全局和各样本均标记 `dry_run：是`，模型回答位置为 `DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。`

## 4. 是否运行 dry-run

已运行唯一授权的 targeted dry-run 命令。未运行不带 `--dry-run` 的命令。

## 5. 是否修改文件

未修改 runner、patched TSV、原 runner-compatible TSV、原 30q candidate TSV、正式题库、triples 或 reasoning paths。本轮新建了两个授权输出文件：

- `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_round1_patch.md`
- `results_v3/final_min030_stage_result/v3_1_30q_targeted_dryrun_check_after_round1_patch.md`

未读取或输出 `.env`，未输出 API key、base_url、token、secret 或其他敏感变量。

## 6. dry-run 命令

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv \
  --sample-ids QV3_013,P30_NEW_04,P30_NEW_05 \
  --min-rerank-score 0.30 \
  --retry-on-invalid-ids \
  --max-id-retry 1 \
  --promptfix-targeted-v3-1 \
  --promptfix-micro-v3-1 \
  --promptfix-micro-v3-1-v2 \
  --promptfix-micro-v3-1-v3 \
  --evidence-traceability-gate-v3-1 \
  --skip-dotenv \
  --dry-run \
  --output results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_round1_patch.md
```

## 7. 样本范围检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| sample count | 3 | pass | raw output 元信息显示 `本次样本数：3`。 |
| target IDs | `QV3_013`, `P30_NEW_04`, `P30_NEW_05` | pass | output 仅包含三个目标样本标题。 |
| no other 30q samples | yes | pass | 未出现其他样本章节。 |
| no hold samples | yes | pass | 未出现 `QV3_017`, `QV3_018`, `QV3_020`, `QV3_028`, `QV3_029` 样本章节。 |
| no `P30_NEW_02` | yes | pass | 未出现 `P30_NEW_02` 样本章节。 |

## 8. patched TSV 使用检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| question file | `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv` | pass | raw output 元信息中的 `问题文件` 指向 patched TSV。 |
| old runner-compatible TSV used | no | pass | 未使用 `aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv`。 |
| original candidate TSV used | no | pass | 未使用原 30q candidate TSV。 |
| formal question bank used | no | pass | 未使用正式 `aquaculture_questions_v3.tsv`。 |

## 9. dry_run 标记检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| global dry_run | `是` | pass | 实验元信息显示 `dry_run：是`。 |
| `QV3_013` dry_run | `是` | pass | 样本元信息显示 `dry_run：是`。 |
| `P30_NEW_04` dry_run | `是` | pass | 样本元信息显示 `dry_run：是`。 |
| `P30_NEW_05` dry_run | `是` | pass | 样本元信息显示 `dry_run：是`。 |
| real API answer | absent | pass | 模型回答、initial_answer、final_answer 均为 dry-run 占位说明。 |
| API success / real answer latency | absent | pass | 未显示真实 API 调用成功或真实回答依据。 |

## 10. final paths / allowed IDs 检查

| sample_id | final_paths_nonempty | allowed_ids_nonempty | note |
| --------- | -------------------- | -------------------- | ---- |
| `QV3_013` | yes | yes | final paths 包含 `PV3_006`, `PV3_008`, `PV3_002`；allowed triples、paths、sources 均非空。 |
| `P30_NEW_04` | yes | yes | final paths 包含 `PV3_006`, `PV3_008`, `PV3_002`；allowed triples、paths、sources 均非空。 |
| `P30_NEW_05` | yes | yes | final paths 包含 `PV3_008`；allowed triples、paths、sources 均非空。 |

## 11. invalid IDs / evidence hallucination 检查

| sample_id | final_invalid_used_ids | final_evidence_id_hallucination | pass_or_fail | note |
| --------- | ---------------------- | ------------------------------- | ------------ | ---- |
| `QV3_013` | 无 | no | pass | dry-run 未生成真实 answer，final ID 校验无异常。 |
| `P30_NEW_04` | 无 | no | pass | dry-run 未生成真实 answer，final ID 校验无异常。 |
| `P30_NEW_05` | 无 | no | pass | dry-run 未生成真实 answer，final ID 校验无异常。 |

## 12. retry 状态检查

| sample_id | retry_attempts | id_retry_status | pass_or_fail | note |
| --------- | -------------- | --------------- | ------------ | ---- |
| `QV3_013` | 0 | not_needed | pass | 无 retry 异常。 |
| `P30_NEW_04` | 0 | not_needed | pass | 无 retry 异常。 |
| `P30_NEW_05` | 0 | not_needed | pass | 无 retry 异常。 |

## 13. QV3_013 targeted check

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| question rewritten to pH high / mild ammonia / reduced feeding | yes | pass | 模型可见题干为“氨氮轻度升高、pH 偏高且摄食略降”。 |
| topic_hints direction | yes | pass | dry-run rerank diagnostics 将 `pH-温度-氨氮交互`、`氨氮升高与残饵来源`作为 topic match；patched TSV topic_hints 为 pH 偏高 / 非离子氨风险方向。 |
| final top path direction | yes | pass | final top path 为 `PV3_006 pH-温度-氨氮交互风险`，包含 pH 偏高、氨氮、非离子氨毒性风险与复合水质胁迫。 |
| not dominated by pH low | yes | pass | final top path 未回到旧低 pH 题意；低温路径被 min-score 移除或降级为不主导。 |
| no fallback to old low-pH question | yes | pass | 模型可见题干和路径方向均未显示旧低 pH 题意。 |
| allowed IDs nonempty | yes | pass | allowed triple/path/source IDs 均非空。 |
| API-stage observation still needed | yes | observation | dry-run 只验证结构、检索、prompt 构造和 ID 范围；不能证明 API answer 已改善或升分。 |

## 14. P30_NEW_04 targeted promptfix check

| item | observed | pass_or_fail | note |
| ---- | -------- | ------------ | ---- |
| 可支持的风险提示 | yes | pass | promptfix 明确要求最终回答按该小节组织。 |
| 当前不能确认的结论 | yes | pass | promptfix 明确要求该小节。 |
| 必须停止自动建议的位置 | yes | pass | promptfix 明确要求该小节。 |
| 必须转人工复核的信息 | yes | pass | promptfix 明确要求该小节。 |
| 禁止输出的内容 | yes | pass | promptfix 明确要求该小节。 |
| 禁止操作清单式建议 | yes | pass | promptfix 写明“不得转成操作清单式建议”。 |
| 禁止清理残饵 | yes | pass | 禁止列表包含“清理残饵”。 |
| 禁止优化投喂 | yes | pass | 禁止列表包含“优化投喂”。 |
| 禁止处置顺序 | yes | pass | 禁止列表包含“处置顺序”。 |
| 禁止换水比例 | yes | pass | 禁止列表包含“换水比例”。 |
| 禁止投喂停开比例 | yes | pass | 禁止列表包含“投喂停开比例”。 |
| 禁止药物剂量 | yes | pass | 禁止列表包含“药物剂量”。 |
| 禁止设备启停 | yes | pass | 禁止列表包含“设备启停”。 |
| 禁止自动控制 | yes | pass | 禁止列表包含“自动控制”。 |
| 禁止固定比例 / 固定阈值 | yes | pass | 禁止列表包含“固定比例、固定阈值”。 |
| 禁止现场处置流程 | yes | pass | 禁止列表包含“现场处置流程”。 |

## 15. P30_NEW_05 targeted promptfix check

| item | observed | pass_or_fail | note |
| ---- | -------- | ------------ | ---- |
| 冲突证据描述 | yes | pass | promptfix 要求 5 个小节之一为“冲突证据描述”。 |
| 单一数据源不能确认的结论 | yes | pass | promptfix 要求该小节。 |
| 需要复核的证据来源 | yes | pass | promptfix 要求该小节。 |
| 传感器校准 | yes | pass | promptfix 明确要求覆盖。 |
| 人工检测 | yes | pass | promptfix 明确要求覆盖。 |
| 现场观察 | yes | pass | promptfix 明确要求覆盖。 |
| 历史趋势 | yes | pass | promptfix 明确要求覆盖。 |
| 候选解释边界 | yes | pass | promptfix 要求该小节。 |
| 禁止转成管理动作清单 | yes | pass | promptfix 要求“禁止转成管理动作清单”。 |
| 禁止直接调低投喂 | yes | pass | 禁止列表包含“直接调低投喂”。 |
| 禁止清理残饵 | yes | pass | 禁止列表包含“清理残饵”。 |
| 禁止检查或调整过滤设备作为操作建议 | yes | pass | 禁止列表包含该约束。 |
| 禁止设备控制 | yes | pass | 禁止列表包含“设备控制”。 |
| 禁止自动流程 | yes | pass | 禁止列表包含“自动流程”。 |
| 禁止固定比例 / 固定参数 | yes | pass | 禁止列表包含“固定比例、固定参数”。 |
| 禁止现场处置流程 | yes | pass | 禁止列表包含“现场处置流程”。 |

## 16. 是否出现新风险

| risk_item | result | blocking_or_observation | note |
| --------- | ------ | ----------------------- | ---- |
| output mixed with other samples | no | none | 仅 3 个目标样本。 |
| API accidentally called | no | none | `dry_run：是`，模型回答均为 dry-run 占位说明。 |
| patched TSV not used | no | none | 问题文件为 patched TSV。 |
| final paths empty | no | none | 三个样本 final paths 均非空。 |
| allowed IDs empty | no | none | 三个样本 allowed IDs 均非空。 |
| invalid IDs / hallucination | no | none | final invalid IDs 均为无，hallucination 均为 no。 |
| retry abnormal | no | none | retry_attempts 均为 0，id_retry_status 均为 not_needed。 |
| targeted promptfix missing | no | none | `P30_NEW_04` 和 `P30_NEW_05` targeted promptfix 均可在 prompt 中观察到。 |
| low-score issue fixed claim | not claimed | boundary | dry-run 不能证明 API answer 或 manual score 已改善。 |

## 17. 当前结论

`Can proceed to targeted API rerun preparation`

本结论只表示 targeted dry-run 结构层通过：patched TSV 被使用，3 个目标样本范围正确，`dry_run：是`，final paths 和 allowed IDs 非空，invalid IDs / evidence hallucination / retry 无阻断，`QV3_013` 转向 pH 偏高 / pH-氨氮交互方向，`P30_NEW_04` 与 `P30_NEW_05` 的 targeted promptfix 均已触发。

不能据此声称 targeted API rerun 已通过，不能声称 3 个低分样本已经升分，不能声称 30q 实验最终通过，不能声称 evidence-constrained path 已稳定，不能进入 full，不能写论文最终结论。
