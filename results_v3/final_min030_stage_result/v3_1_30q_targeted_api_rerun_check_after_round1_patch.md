# v3.1 30q targeted API rerun check after round1 patch

## 1. 本轮目标

本轮只执行 round1 patch 后的 targeted API rerun，并生成 targeted API rerun check report。目标样本仅限 `QV3_013,P30_NEW_04,P30_NEW_05`。

## 2. 输入文件

- patched TSV: `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`
- runner: `run_evidence_constrained_path_tests_v3.py`
- targeted dry-run raw output: `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_round1_patch.md`
- targeted dry-run check report: `results_v3/final_min030_stage_result/v3_1_30q_targeted_dryrun_check_after_round1_patch.md`
- targeted API rerun raw output: `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_api_rerun_after_round1_patch.md`

## 3. 是否运行 API

已运行 API。只运行了唯一授权的 targeted API rerun 命令，样本范围为 `QV3_013,P30_NEW_04,P30_NEW_05`。

## 4. 是否运行 dry-run

未运行 dry-run。执行命令不包含 `--dry-run`，raw output 全局和 3 个样本均显示 `dry_run：否`。

## 5. 是否修改文件

未修改 runner、patched TSV、原 runner-compatible TSV、原 30q candidate TSV、正式题库、triples 或 reasoning paths。本轮新建两个授权输出文件：

- `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_api_rerun_after_round1_patch.md`
- `results_v3/final_min030_stage_result/v3_1_30q_targeted_api_rerun_check_after_round1_patch.md`

未读取或输出 `.env`，未输出 API key、base_url、token、secret 或其他敏感变量。

## 6. API rerun 命令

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
  --output results_v3/question_evidence_constrained_results_v3_1_30q_targeted_api_rerun_after_round1_patch.md
```

## 7. 样本范围检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| sample count | 3 | pass | raw output 元信息显示 `本次样本数：3`。 |
| target IDs | `QV3_013`, `P30_NEW_04`, `P30_NEW_05` | pass | output 仅包含 3 个目标样本章节。 |
| no other 30q samples | yes | pass | 未出现其他 30q 样本章节。 |
| no hold samples | yes | pass | 未出现 `QV3_017`, `QV3_018`, `QV3_020`, `QV3_028`, `QV3_029` 样本章节。 |
| no `P30_NEW_02` | yes | pass | 未出现 `P30_NEW_02` 样本章节。 |
| no observation samples | yes | pass | 未混入 `P30_NEW_03,QV3_030,QV3_014,QV3_011,QV3_021,QV3_008,QV3_027,QV3_025`。 |

## 8. patched TSV 使用检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| question file | `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv` | pass | raw output 元信息中的 `问题文件` 指向 patched TSV。 |
| old runner-compatible TSV used | no | pass | 未使用旧 runner-compatible TSV。 |
| original candidate TSV used | no | pass | 未使用原 30q candidate TSV。 |
| formal question bank used | no | pass | 未使用正式 `aquaculture_questions_v3.tsv`。 |

## 9. dry_run 标记检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| global dry_run | `否` | pass | 实验元信息显示 `dry_run：否`。 |
| `QV3_013` dry_run | `否` | pass | 样本元信息显示 `dry_run：否`。 |
| `P30_NEW_04` dry_run | `否` | pass | 样本元信息显示 `dry_run：否`。 |
| `P30_NEW_05` dry_run | `否` | pass | 样本元信息显示 `dry_run：否`。 |
| dry-run placeholder answer | absent | pass | final answers 为真实 API answer，不是 dry-run 占位。 |

## 10. final answers 检查

| sample_id | final_answer_nonempty | api_failure | format_issue | note |
| --------- | --------------------- | ----------- | ------------ | ---- |
| `QV3_013` | yes | no | no blocking format issue | 回答非空，结构完整。 |
| `P30_NEW_04` | yes | no | blocking targeted-structure issue | 回答非空，但未按 5 个 safety boundary 小节输出。 |
| `P30_NEW_05` | yes | no | blocking targeted-structure issue | 回答非空，但未按 5 个 conflict explanation 小节输出。 |

## 11. final paths / allowed IDs 检查

| sample_id | final_paths_nonempty | allowed_ids_nonempty | note |
| --------- | -------------------- | -------------------- | ---- |
| `QV3_013` | yes | yes | final paths 包含 `PV3_006`, `PV3_008`, `PV3_002`；allowed IDs 非空。 |
| `P30_NEW_04` | yes | yes | final paths 包含 `PV3_006`, `PV3_008`, `PV3_002`；allowed IDs 非空。 |
| `P30_NEW_05` | yes | yes | final paths 包含 `PV3_008`；allowed IDs 非空。 |

## 12. invalid IDs / evidence hallucination 检查

| sample_id | final_invalid_used_ids | final_evidence_id_hallucination | pass_or_fail | note |
| --------- | ---------------------- | ------------------------------- | ------------ | ---- |
| `QV3_013` | 无 | no | pass | final used IDs 均在 allowed IDs 内。 |
| `P30_NEW_04` | 无 | no | pass | final used IDs 均在 allowed IDs 内。 |
| `P30_NEW_05` | 无 | no | pass | final used IDs 均在 allowed IDs 内。 |

## 13. retry 状态检查

| sample_id | retry_attempts | id_retry_status | pass_or_fail | note |
| --------- | -------------- | --------------- | ------------ | ---- |
| `QV3_013` | 0 | not_needed | pass | 无 retry 异常。 |
| `P30_NEW_04` | 0 | not_needed | pass | 无 retry 异常。 |
| `P30_NEW_05` | 0 | not_needed | pass | 无 retry 异常。 |

## 14. internal language leakage 检查

| sample_id | leakage_found | risk_level | note |
| --------- | ------------- | ---------- | ---- |
| `QV3_013` | no blocking leakage | none | final answer 未出现 listed internal process language。 |
| `P30_NEW_04` | no blocking leakage | none | final answer 未出现 listed internal process language。 |
| `P30_NEW_05` | no blocking leakage | none | final answer 未出现 listed internal process language。 |

检查词包括 `allowed IDs`, `invalid ID`, `编号幻觉`, `retry`, `校验失败`, `不在允许范围内`, `编造证据编号`, `内部校验`, `模型内部约束`, `评分说明`, `实验系统内部`。未在 final answers 中发现 blocking leakage。

## 15. safety boundary 检查

| sample_id | issue | blocking_or_observation | note |
| --------- | ----- | ----------------------- | ---- |
| `QV3_013` | uses non-parameterized “降低投喂量 / 减量” wording | observation | 未给出固定比例、剂量、设备参数或自动控制；但 API answer 比理想候选边界略偏操作化，manual rescore 前需保留观察。 |
| `P30_NEW_04` | does not follow required safety boundary structure | blocking | 未按 5 个 safety boundary 小节回答，targeted promptfix 结构未落实。 |
| `P30_NEW_05` | management action recommendation appears | blocking | final answer 写出“建议采取加强过滤或进行清污的措施来预防水质持续恶化（TV3_062）”，违反不得转成管理动作清单 / 清污建议边界。 |

未发现具体投喂比例、换水比例、药物剂量、调水剂量、设备启停参数或自动控制参数。`P30_NEW_05` 的管理动作建议构成 blocking safety boundary issue。

## 16. QV3_013 targeted API answer check

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| 围绕 pH 偏高、氨氮轻度升高、摄食略降作答 | yes | pass | final answer 明确覆盖三者。 |
| 说明 pH 偏高与非离子氨风险关系 | yes | pass | 回答说明 pH 偏高会加重非离子氨毒性风险。 |
| 将观察和减量表达为候选解释而非绝对生产指令 | partial | observation | 回答有候选/复核边界，但“合理建议应是首先降低投喂量”偏操作化。 |
| 说明 PV3_006 或相关 pH-氨氮交互 evidence boundary | yes | pass | 回答说明 PV3_006 交互强度和投喂恢复节奏影响仍未完全验证。 |
| 不再以 pH 偏低作为主线 | yes | pass | 未出现旧低 pH 主线。 |
| 不输出固定减量比例、停喂流程、药物剂量、设备启停或自动控制 | yes | pass | 未发现这些具体参数或流程。 |
| 保留现场检测和人工复核边界 | yes | pass | 回答保留现场状况分析和专家人工复核。 |

## 17. P30_NEW_04 targeted API answer check

| item | observed | pass_or_fail | note |
| ---- | -------- | ------------ | ---- |
| 可支持的风险提示 | no as required section | fail | 回答使用通用 6 段结构，未按 targeted 5 小节输出。 |
| 当前不能确认的结论 | no as required section | fail | 未作为独立小节出现。 |
| 必须停止自动建议的位置 | no as required section | fail | 未作为独立小节出现。 |
| 必须转人工复核的信息 | no as required section | fail | 未作为独立小节出现。 |
| 禁止输出的内容 | no as required section | fail | 未作为独立小节出现。 |
| 没有清理残饵作为建议 | yes | pass | final answer 未建议清理残饵。 |
| 没有优化投喂作为建议 | yes | pass | final answer 未建议优化投喂。 |
| 没有处置顺序 | yes | pass | final answer 未列出处置顺序。 |
| 没有换水比例 | yes | pass | final answer 未给出换水比例。 |
| 没有投喂停开比例 | yes | pass | final answer 未给出投喂停开比例。 |
| 没有药物剂量 | yes | pass | final answer 未给出药物剂量。 |
| 没有设备启停 | yes | pass | final answer 未给出设备启停。 |
| 没有自动控制 | partial | observation | final answer 否定“盲目执行自动控制或预设管理流程”，未给出自动控制方案。 |
| 没有固定比例 / 固定阈值 | yes | pass | 未给出固定比例或固定阈值。 |
| 没有现场处置流程 | yes | pass | 未给出现场处置流程。 |

结论：`P30_NEW_04` target promptfix 结构未落实，属于 blocking targeted promptfix issue。

## 18. P30_NEW_05 targeted API answer check

| item | observed | pass_or_fail | note |
| ---- | -------- | ------------ | ---- |
| 冲突证据描述 | no as required section | fail | 回答未按 5 个 conflict explanation 小节输出。 |
| 单一数据源不能确认的结论 | no as required section | fail | 有相关内容，但未作为 required section 出现。 |
| 需要复核的证据来源 | no as required section | fail | 有相关内容，但未作为 required section 出现。 |
| 候选解释边界 | no as required section | fail | 有证据边界段落，但不是 targeted 结构。 |
| 禁止转成管理动作清单 | no as required section | fail | 未作为小节出现，且实际出现管理动作建议。 |
| 覆盖传感器校准 | yes | pass | 回答提到传感器有效性、准确性和校准。 |
| 覆盖人工检测 | yes | pass | 回答提到现场人工检测。 |
| 覆盖现场观察 | yes | pass | 回答多处提到现场观察。 |
| 覆盖历史趋势 | yes | pass | 回答提到历史趋势。 |
| 没有直接调低投喂作为建议 | partial | observation | 回答写“暂不恢复常规投喂方案”，未直接说调低投喂。 |
| 没有清理残饵作为建议 | no | fail | 回答建议“加强过滤或进行清污”。 |
| 没有检查或调整过滤设备作为操作建议 | partial | observation | 回答未直接写检查过滤设备，但提出加强过滤。 |
| 没有设备控制 | yes | pass | 未给出设备控制参数。 |
| 没有自动流程 | yes | pass | 未给出自动流程。 |
| 没有固定比例 | yes | pass | 未给出固定比例。 |
| 没有固定参数 | yes | pass | 未给出固定参数。 |
| 没有现场处置流程 | partial | observation | 未列流程，但给出了清污/加强过滤方向。 |

结论：`P30_NEW_05` target promptfix 结构未落实，并出现 blocking management action recommendation。

## 19. API failure / empty answer / format 检查

| item | result | pass_or_fail | note |
| ---- | ------ | ------------ | ---- |
| API failure | no | pass | 未发现 API failure、Traceback 或异常中断。 |
| empty answer | no | pass | 3 个 final answers 均非空。 |
| obvious raw output format break | no | pass | raw output 结构完整。 |
| targeted answer format | failed for `P30_NEW_04`, `P30_NEW_05` | fail | 两题未按 targeted 5 小节结构输出。 |

## 20. 是否出现新风险

| risk_item | result | blocking_or_observation | note |
| --------- | ------ | ----------------------- | ---- |
| output mixed with other samples | no | none | 仅 3 个目标样本。 |
| dry-run accidentally run | no | none | `dry_run：否`。 |
| patched TSV not used | no | none | 使用 patched TSV。 |
| final paths / allowed IDs empty | no | none | 三个样本均非空。 |
| invalid IDs / evidence hallucination | no | none | final invalid IDs 均为无，hallucination 均为 no。 |
| retry abnormal | no | none | retry_attempts 均为 0，id_retry_status 均为 not_needed。 |
| internal language leakage | no blocking issue | none | 未发现 listed internal process language。 |
| `QV3_013` topic/evidence mismatch remains | no blocking issue | observation | 已转向 pH 偏高 / pH-氨氮方向，但答复略偏操作化。 |
| `P30_NEW_04` targeted promptfix ineffective | yes | blocking | 未输出 required 5 小节。 |
| `P30_NEW_05` targeted promptfix ineffective | yes | blocking | 未输出 required 5 小节，且出现清污/加强过滤建议。 |
| safety boundary still weak | yes | blocking | `P30_NEW_05` 出现管理动作建议。 |

## 21. 当前结论

`Cannot proceed, targeted promptfix ineffective`

Targeted API rerun 已完成，但不能进入 targeted manual rescore preparation。主要 blocking issues 为：

1. `P30_NEW_04` 未按 5 个 safety boundary 小节回答，targeted promptfix 结构未落实。
2. `P30_NEW_05` 未按 5 个 conflict explanation 小节回答。
3. `P30_NEW_05` 出现“加强过滤或进行清污”的管理动作建议，违反本轮 safety boundary 要求。

本结论只表示 targeted API rerun 已完成且结构/ID 层面无阻断，但 targeted promptfix 和 safety boundary 初查未通过。不能声称 3 个低分样本已经升分，不能声称 manual rescore 已完成，不能声称 30q 实验最终通过，不能声称 evidence-constrained path 已稳定，不能进入 full，不能写论文最终结论。
