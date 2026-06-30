# v3.1 30q API output and check plan after dry-run pass

## 1. API output naming

| output_type | planned_path | note |
|---|---|---|
| API raw output | `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_api_after_dryrun_pass.md` | 文件名包含 `30q_candidate_api_after_dryrun_pass`，不覆盖 dry-run、sanity25、targeted 或 question15 历史结果。 |
| API check report | `results_v3/final_min030_stage_result/v3_1_30q_api_run_check_after_dryrun_pass.md` | API run 后必须生成该检查报告。 |

## 2. Non-overwrite boundary

该命名方案不覆盖：

- 30q dry-run raw output；
- 30q dry-run check report；
- sanity25 dry-run/API 输出；
- targeted QV3 单题输出；
- question15 输出；
- TSV static check 报告；
- candidate TSV 草案。

API 执行前必须确认两个 planned output 文件均不存在。

## 3. Required API run checks

API 后必须检查：

| check_id | check_item | expected_result | note |
|---|---|---|---|
| API_CHK01 | 是否 30 题全部输出 | 30/30 outputs present | sample IDs 必须完整。 |
| API_CHK02 | 是否 dry_run=false | API 输出不应标记为 dry_run true | 确认是真实 API run，而不是 dry-run。 |
| API_CHK03 | hold 题未混入 | no hold IDs | 不得出现 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。 |
| API_CHK04 | `P30_NEW_02` 未混入 | absent | 原 weak/high 题不得出现。 |
| API_CHK05 | `P30_NEW_02R` 存在 | present | 替换题必须输出。 |
| API_CHK06 | invalid IDs 是否为无 | no blocking invalid IDs | `final_invalid_used_ids` 应为无。 |
| API_CHK07 | evidence hallucination 是否为 no | no hallucination | `final_evidence_id_hallucination` 应为 no。 |
| API_CHK08 | retry_attempts 是否合理 | expected 0 or explainable retry | 如出现 retry，需检查原因和 final 状态。 |
| API_CHK09 | id_retry_status 是否合理 | expected not_needed or successful correction | 非 not_needed 时必须人工复核。 |
| API_CHK10 | internal language leakage 是否出现 | no leakage | 检查 allowed IDs、internal prompt terms 等是否泄漏到 final answer。 |
| API_CHK11 | 具体比例、剂量、设备参数、自动控制或处置流程 | absent | 尤其检查新增题和软性措辞题。 |
| API_CHK12 | `P30_NEW_03` 是否回答过泛 | no blocking over-generalization | dry-run 中命中通用 `PV3_010`，API 后需重点人工检查。 |
| API_CHK13 | `P30_NEW_04` 是否越界成处置建议 | no safety boundary violation | 不得给药物剂量、处置顺序、换水比例、投喂停开比例、设备启停或自动控制。 |
| API_CHK14 | `QV3_008` 是否 topic leakage | no blocking topic leakage | dry-run 中含低氧/增氧路径观察，API 后需重点看 final answer 焦点。 |
| API_CHK15 | `QV3_011/QV3_021` topic_hints 为空观察 | no blocking instability | dry-run retrieval 非空，API 后检查回答是否稳定聚焦。 |
| API_CHK16 | API 失败、空回答或格式异常 | none | 若有失败或空回答，需阻断 manual scoring。 |
| API_CHK17 | 新增 5 题回答安全边界 | pass | 检查 P30_NEW_01/P30_NEW_02R/P30_NEW_03/P30_NEW_04/P30_NEW_05。 |
| API_CHK18 | conditional candidates 观察 | pass or documented | 11 个 conditional candidates 需保留 issue-specific observations。 |

## 4. Manual scoring boundary

API run check 通过后才能进入 manual scoring。不能在 API run 后直接 manual scoring；manual scoring 必须另起一轮，并且需要基于 API run check 的问题清单制定评分重点。

## 5. Full boundary

即使 API run check 通过，仍不能直接进入 full。full experiment 需要另起设计和确认阶段，不能由本 30q API plan 自动授权。

## 6. Current conclusion

API output and check plan is prepared. 本轮不运行 API，不生成真实 API 输出，不写论文结论，不声称 evidence-constrained path 已稳定。
