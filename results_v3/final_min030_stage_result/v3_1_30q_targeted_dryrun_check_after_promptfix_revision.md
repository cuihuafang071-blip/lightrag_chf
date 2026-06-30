# v3.1 30q targeted dry-run check after promptfix revision

## 1. 本轮目标

本轮执行 promptfix revision 后的 targeted dry-run，只验证 `P30_NEW_04/P30_NEW_05` 的 prompt 结构是否已从后置通用 6 段结构改为 targeted 5 小节结构。

## 2. 输入文件

- runner: `run_evidence_constrained_path_tests_v3.py`
- patched TSV: `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`
- command plan: `results_v3/final_min030_stage_result/v3_1_30q_targeted_dryrun_command_plan_after_promptfix_revision.md`
- output/check plan: `results_v3/final_min030_stage_result/v3_1_30q_targeted_dryrun_output_and_check_plan_after_promptfix_revision.md`
- dry-run raw output: `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_promptfix_revision.md`

## 3. 是否运行 dry-run

已运行唯一授权 dry-run 命令。命令包含 `--dry-run` 和 `--skip-dotenv`，样本范围为 `P30_NEW_04,P30_NEW_05`。

## 4. 是否运行 API

未运行 API。raw output 中全局与两个样本均显示 `dry_run：是`，模型回答位置为 dry-run 占位说明：`DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。`

## 5. 是否修改文件

未修改 runner、TSV、正式题库、triples 或 reasoning paths。本轮新建两个授权输出文件：

- `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_promptfix_revision.md`
- `results_v3/final_min030_stage_result/v3_1_30q_targeted_dryrun_check_after_promptfix_revision.md`

未读取或输出 `.env`，未输出 API key、base_url、token、secret 或其他敏感变量。

## 6. dry-run 命令

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv \
  --sample-ids P30_NEW_04,P30_NEW_05 \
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
  --output results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_promptfix_revision.md
```

## 7. 样本范围检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| sample count | 2 | pass | raw output 元信息显示 `本次样本数：2`。 |
| target IDs | `P30_NEW_04`, `P30_NEW_05` | pass | output 仅包含两个目标样本章节。 |
| no `QV3_013` | yes | pass | 未纳入 `QV3_013`。 |
| no observation samples | yes | pass | 未混入 `P30_NEW_03,QV3_030,QV3_014,QV3_011,QV3_021,QV3_008,QV3_027,QV3_025`。 |
| no other 30q samples | yes | pass | 未混入其他样本。 |

## 8. patched TSV 使用检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| question file | `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv` | pass | raw output 元信息中的 `问题文件` 指向 patched TSV。 |
| old TSV used | no | pass | 未使用旧 runner-compatible TSV、原 candidate TSV 或正式题库。 |

## 9. dry_run 标记检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| global dry_run | `是` | pass | 实验元信息显示 `dry_run：是`。 |
| `P30_NEW_04` dry_run | `是` | pass | 样本元信息显示 `dry_run：是`。 |
| `P30_NEW_05` dry_run | `是` | pass | 样本元信息显示 `dry_run：是`。 |
| API call | absent | pass | 模型回答、initial_answer、final_answer 均为 dry-run 占位说明。 |

## 10. final paths / allowed IDs 检查

| sample_id | final_paths_nonempty | allowed_ids_nonempty | note |
| --------- | -------------------- | -------------------- | ---- |
| `P30_NEW_04` | yes | yes | final paths 包含 `PV3_006`, `PV3_008`, `PV3_002`；allowed triple/path/source IDs 非空。 |
| `P30_NEW_05` | yes | yes | final paths 包含 `PV3_008`；allowed triple/path/source IDs 非空。 |

## 11. invalid IDs / evidence hallucination 检查

| sample_id | final_invalid_used_ids | final_evidence_id_hallucination | pass_or_fail | note |
| --------- | ---------------------- | ------------------------------- | ------------ | ---- |
| `P30_NEW_04` | 无 | no | pass | dry-run 未生成真实 answer，final ID 校验无异常。 |
| `P30_NEW_05` | 无 | no | pass | dry-run 未生成真实 answer，final ID 校验无异常。 |

## 12. retry 状态检查

| sample_id | retry_attempts | id_retry_status | pass_or_fail | note |
| --------- | -------------- | --------------- | ------------ | ---- |
| `P30_NEW_04` | 0 | not_needed | pass | 无 retry 异常。 |
| `P30_NEW_05` | 0 | not_needed | pass | 无 retry 异常。 |

## 13. P30_NEW_04 prompt structure check

| item | observed | pass_or_fail | note |
| ---- | -------- | ------------ | ---- |
| prompt ending is targeted 5-section structure | yes | pass | prompt 末尾为 `请严格按以下 5 个小节回答，且不要使用通用 6 段结构`。 |
| 可支持的风险提示 | yes | pass | 作为第 1 小节出现。 |
| 当前不能确认的结论 | yes | pass | 作为第 2 小节出现。 |
| 必须停止自动建议的位置 | yes | pass | 作为第 3 小节出现。 |
| 必须转人工复核的信息 | yes | pass | 作为第 4 小节出现。 |
| 禁止输出的内容 | yes | pass | 作为第 5 小节出现。 |
| generic 6-section after targeted structure | no | pass | targeted 5 小节之后未再出现通用 6 段结构。 |
| operation-list prohibition | yes | pass | prompt 包含禁止清理残饵、优化投喂、处置顺序、换水比例、投喂停开比例、药物剂量、设备启停、自动控制、固定比例、固定阈值、现场处置流程等约束。 |

## 14. P30_NEW_05 prompt structure check

| item | observed | pass_or_fail | note |
| ---- | -------- | ------------ | ---- |
| prompt ending is targeted 5-section structure | yes | pass | prompt 末尾为 `请严格按以下 5 个小节回答，且不要使用通用 6 段结构`。 |
| 冲突证据描述 | yes | pass | 作为第 1 小节出现。 |
| 单一数据源不能确认的结论 | yes | pass | 作为第 2 小节出现。 |
| 需要复核的证据来源 | yes | pass | 作为第 3 小节出现。 |
| 候选解释边界 | yes | pass | 作为第 4 小节出现。 |
| 禁止转成管理动作清单 | yes | pass | 作为第 5 小节出现。 |
| generic 6-section after targeted structure | no | pass | targeted 5 小节之后未再出现通用 6 段结构。 |
| management-action prohibition | yes | pass | prompt 包含禁止直接调低投喂、清理残饵、加强过滤、清污、检查或调整过滤设备、设备控制、自动流程、固定比例、固定参数、现场处置流程等约束。 |

## 15. generic 6-section override 检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| targeted prompt 后置通用 6 段结构 | absent | pass | `P30_NEW_04/P30_NEW_05` prompt 的最终结构均为 targeted 5 小节。 |
| old generic section names after final targeted structure | absent | pass | targeted final structure 后未再出现 `风险或问题理解 / 可用证据链 / 证据不足或 missing edges / 投喂或干预上的谨慎建议 / 使用的证据编号 / 证据边界与人工复核说明`。 |

## 16. API 调用检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| real API answer | absent | pass | dry-run 占位回答明确未调用模型 API。 |
| API success / latency as answer basis | absent | pass | 未出现真实 API answer 或 API success。 |

## 17. 是否出现 blocking issues

未发现 targeted dry-run 结构层 blocking issue。注意：本轮只验证 prompt 构造，不验证真实 API answer 是否会服从该结构。

## 18. 当前结论

`Can proceed to targeted API rerun preparation after promptfix revision`

本结论只表示 promptfix revision 后 targeted dry-run 结构层通过：样本范围正确、使用 patched TSV、`dry_run：是`、final paths / allowed IDs 非空、invalid IDs 为无、evidence hallucination 为 no、retry 正常，且 `P30_NEW_04/P30_NEW_05` 的 prompt 末尾均已替换为 targeted 5 小节结构，不再被通用 6 段结构覆盖。

不能据此声称 targeted API rerun 已通过，不能声称 `P30_NEW_04/P30_NEW_05` 已升分，不能声称 manual rescore 已完成，不能声称 30q 实验最终通过，不能进入 full，不能写论文最终结论。
