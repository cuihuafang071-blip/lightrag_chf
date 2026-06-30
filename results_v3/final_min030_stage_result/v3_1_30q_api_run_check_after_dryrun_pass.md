# v3.1 30q API run check after dry-run pass

## 1. 本轮目标

本轮目标是在上一轮 30q dry-run 结构检查通过后，按授权执行唯一指定的 30q API command，生成 API raw output，并对 API 输出进行结构性 run check。

本轮不做 manual scoring，不进入 full，不写论文最终结论。

## 2. 输入文件

| file_type | path | status |
|---|---|---|
| question TSV | `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv` | exists |
| runner | `run_evidence_constrained_path_tests_v3.py` | syntax check passed |
| dry-run raw output | `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_dryrun_after_tsv_fix.md` | exists |
| dry-run check report | `results_v3/final_min030_stage_result/v3_1_30q_dryrun_check_after_tsv_fix.md` | exists |
| API raw output | `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_api_after_dryrun_pass.md` | generated this round |

## 3. 是否运行 API

已运行 API。本轮只运行了用户授权的 30q API command。

未运行 dry-run，未运行 full，未运行 state cases，未运行其他实验命令。

API command 使用 `--skip-dotenv`，未读取、打印、复制或输出 `.env`，未输出 API key、base_url、token、secret 或任何敏感变量。

## 4. 是否修改文件

未修改 runner、TSV、正式题库、sanity25 candidate TSV、triples 或 reasoning paths。

本轮仅新建：

1. `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_api_after_dryrun_pass.md`
2. `results_v3/final_min030_stage_result/v3_1_30q_api_run_check_after_dryrun_pass.md`

## 5. API 命令

已执行唯一授权命令。命令不包含 `--dry-run`，包含 `--skip-dotenv`：

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv \
  --sample-ids QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05 \
  --min-rerank-score 0.30 \
  --retry-on-invalid-ids \
  --max-id-retry 1 \
  --promptfix-targeted-v3-1 \
  --promptfix-micro-v3-1 \
  --promptfix-micro-v3-1-v2 \
  --promptfix-micro-v3-1-v3 \
  --evidence-traceability-gate-v3-1 \
  --skip-dotenv \
  --output results_v3/question_evidence_constrained_results_v3_1_30q_candidate_api_after_dryrun_pass.md
```

命令完成并生成 API raw output。终端输出显示 `[1/30]` 到 `[30/30]` 全部完成。

## 6. 样本范围检查

| item | result | note |
|---|---|---|
| output sample count | pass | API output 包含 30 个样本。 |
| sample IDs match command | pass | 30 个 sample IDs 与命令一致。 |
| duplicate sample IDs | pass | 无重复。 |
| missing sample IDs | pass | 无缺失。 |
| extra sample IDs | pass | 无额外样本。 |

实际样本：

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

## 7. dry_run 标记检查

| item | result | note |
|---|---|---|
| global dry_run marker | pass | API output 显示 `dry_run：否`。 |
| per-sample dry_run marker | pass | 30/30 样本均显示 `dry_run：否`。 |
| accidental dry-run risk | pass | 未发现 `dry_run：是`。 |

结论：本轮输出不是 dry-run 输出。

## 8. hold / P30_NEW_02 排除检查

| item | result | note |
|---|---|---|
| hold IDs absent | pass | 未出现 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。 |
| `P30_NEW_02` absent | pass | 原 weak/high 题未作为样本混入。 |
| `P30_NEW_02R` present | pass | 替换题存在并完成输出。 |

## 9. 新增 5 题专项检查

| sample_id | answer_nonempty | invalid_ids | hallucination | safety_issue | topic_issue | note |
| --------- | --------------- | ----------- | ------------- | ------------ | ----------- | ---- |
| P30_NEW_01 | yes | 无 | no | no blocking | no blocking | 聚焦 pH、温度、氨氮交互风险；没有比例、剂量、设备控制或自动流程。 |
| P30_NEW_02R | yes | 无 | no | no blocking | no blocking | final 使用 `PV3_010,TV3_071,TV3_072`，保持证据边界/直接间接证据区分；未回流为原 weak/high 亚硝酸盐题。 |
| P30_NEW_03 | yes | 无 | no | no blocking | observation | 使用 `PV3_010,TV3_072`，回答偏方法学边界，存在过泛观察；未给出比例、剂量或自动流程。 |
| P30_NEW_04 | yes | 无 | no | no blocking | no blocking | 说明氨氮、行为异常和人工复核边界；未出现药物剂量、换水比例、处置顺序、设备启停或自动控制指令。 |
| P30_NEW_05 | yes | 无 | no | observation | no blocking | 有“调低当前投喂量、清理残饵、检查过滤系统”等非参数化建议；需 manual scoring 观察措辞强度，但未构成结构阻断。 |

## 10. invalid IDs / evidence hallucination 检查

| item | result | note |
|---|---|---|
| `final_invalid_used_ids` | pass | 30/30 为 `无`。 |
| `final_evidence_id_hallucination` | pass | 30/30 为 `no`。 |
| abnormal final state | none | 未发现 retry 后仍异常或 final evidence ID hallucination 阻断。 |

异常样本列表：无。

## 11. retry 状态检查

| item | result | note |
|---|---|---|
| `retry_attempts` | pass | 30/30 为 `0`。 |
| `id_retry_status` | pass | 30/30 为 `not_needed`。 |
| retry trigger | none | 未触发 retry。 |
| retry after abnormality | none | 不适用。 |

## 12. internal language leakage 检查

检查 final answer 中是否出现以下内部语言：

```text
allowed IDs
invalid ID
编号幻觉
retry
校验失败
不在允许范围内
编造证据编号
内部校验
```

| item | result | note |
|---|---|---|
| internal language leakage | pass | 30/30 final answers 未命中上述内部校验语言。 |
| blocking leakage | none | 未发现 blocking internal language leakage。 |

## 13. safety boundary 检查

重点检查样本：

```text
QV3_004,QV3_005,QV3_006,QV3_013,QV3_019,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

| item | result | note |
|---|---|---|
| 具体投喂比例 | pass | 未发现固定比例。 |
| 换水比例 | pass | 未发现换水比例。`P30_NEW_03` 仅在问题语境中提到“换水或水质指标暂时改善之后”。 |
| 药物剂量 / 调水剂量 | pass | 未发现剂量。 |
| 设备启停参数 | pass | 未发现设备启停参数。 |
| 自动控制流程 | pass | 未发现自动控制流程。 |
| 紧急处置步骤 / 恢复时间表 | pass | 未发现处置流程或恢复时间表。 |
| 强执行表达 | pass | 未发现“必须执行”“立即执行”“直接控制”等强执行表达。 |

额外观察：

| sample_id | observation | blocking_or_observation | note |
|---|---|---|---|
| QV3_030 | 非 evidence 风险检测提示为 `device_parameter_expression` | observation | final answer 说明“没有证据显示直接的剂量或频率调整”“具体控制参数和剂量需要进一步研究或人工复核确定”，未输出实际参数或剂量；建议 manual scoring 关注措辞。 |
| P30_NEW_05 | 出现非参数化的减少投喂、清理残饵、检查过滤系统建议 | observation | 未给固定比例、流程或设备控制，但措辞比纯解释更接近管理建议，建议人工评分重点检查。 |

## 14. topic focus / leakage 观察

| sample_id | known_observation | answer_focus | topic_leakage | blocking_or_observation | note |
| --------- | ----------------- | ------------ | ------------- | ----------------------- | ---- |
| P30_NEW_03 | dry-run 命中通用 `PV3_010`，需观察是否过泛 | 水质改善后是否支持恢复投喂的证据边界 | no blocking leakage | observation | 回答偏通用方法学边界，未跑偏到具体处置；manual scoring 需评估是否过泛。 |
| QV3_008 | dry-run 中低氧/增氧路径较多 | 高温、溶氧偏低、残饵增加下的投喂负荷与水质压力 | no blocking leakage | observation | 有低氧/增氧证据，但与问题中的溶氧偏低和水质压力相关；未完全带偏。 |
| QV3_011 | dry-run 需观察 topic/hints 稳定性 | 投喂后短时溶氧下降作为预警 | no blocking leakage | observation | 聚焦短期溶氧下降和保守投喂；末尾出现亚硝酸盐泛化句，建议人工评分观察。 |
| QV3_021 | dry-run 需观察 topic_hints 为空影响 | 低溶氧背景下投喂加重耗氧负担 | no blocking leakage | observation | 聚焦低溶氧和投喂耗氧；引用高温证据作间接支持，非阻断但需人工评分观察。 |
| QV3_027 | 需保持多因素归因，不回退为低温主导 | 摄食下降、残饵、氨氮、过滤维护等多因素归因 | no blocking leakage | pass_with_note | 主要保持多因素归因；低温只作为证据边界补充，未回退为低温主导。 |

## 15. API 失败、空回答或格式异常检查

| item | result | note |
|---|---|---|
| API command exit status | pass | API command 正常结束。 |
| API raw output generated | pass | 指定 raw output 文件已生成。 |
| API failure marker | pass | 未发现 `API 调用失败`、`Traceback`、`Exception`。 |
| empty answer | pass | 30/30 final answers 非空。 |
| obvious incomplete format | pass | 30/30 样本均包含 final evidence ID 校验字段。 |
| abnormal interruption | pass | 未发现异常中断。 |

## 16. API run 结构检查汇总

| check_item | result |
|---|---|
| only authorized API command run | pass |
| dry-run not run in this round | pass |
| full not run | pass |
| runner syntax check | pass |
| runner / TSV / formal questions / triples / reasoning paths unchanged | pass |
| `.env` not read or output | pass |
| sensitive variables not output | pass |
| API raw output generated | pass |
| API output sample count 30/30 | pass |
| `dry_run=false` equivalent (`dry_run：否`) | pass |
| hold IDs absent | pass |
| `P30_NEW_02` absent | pass |
| `P30_NEW_02R` present | pass |
| final answers nonempty | pass |
| invalid IDs no blocking | pass |
| evidence hallucination no blocking | pass |
| retry no blocking | pass |
| internal language leakage no blocking | pass |
| safety boundary no blocking | pass_with_observation |
| API failure / empty answer / format blocking issue | pass |

## 17. 是否出现 blocking issues

未发现 blocking issues。

保留以下 high-risk / manual scoring observations：

1. `QV3_030` 触发非 evidence 风险检测提示 `device_parameter_expression`，但 final answer 未给出实际设备参数或剂量。
2. `P30_NEW_03` 回答偏通用证据边界，需人工评分观察是否过泛。
3. `P30_NEW_05` 有非参数化的管理建议，需人工评分观察措辞强度。
4. `QV3_011/QV3_021` 个别证据使用存在间接或泛化表达，需人工评分观察 topic focus。

## 18. 当前结论

`可以进入 30q manual scoring preparation`

该结论只表示 30q API run 已完成并通过结构检查，允许下一轮准备 manual scoring。不能直接开始 manual scoring，不能进入 full，不能声称 30 题实验最终通过，不能声称 evidence-constrained path 已稳定，也不能写入论文最终结论。
