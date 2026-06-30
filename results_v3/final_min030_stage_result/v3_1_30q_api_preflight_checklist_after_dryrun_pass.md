# v3.1 30q API preflight checklist after dry-run pass

## 1. Scope

本文件只记录 30q API 执行前置检查清单。本轮不运行 API、不运行 dry-run、不运行 runner、不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. API preflight checklist

| check_id | item | required_before_api_execution | note |
| -------- | ---- | ----------------------------- | ---- |
| API_PF01 | dry-run raw output 存在 | 必须确认 `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_dryrun_after_tsv_fix.md` 存在。 | 上一轮已生成。 |
| API_PF02 | dry-run check report 存在 | 必须确认 `results_v3/final_min030_stage_result/v3_1_30q_dryrun_check_after_tsv_fix.md` 存在。 | 上一轮已生成。 |
| API_PF03 | dry-run 结构层通过 | dry-run check 当前结论必须为结构层通过。 | 上一轮结论为 `可以进入 30q API command preparation`。 |
| API_PF04 | 无 blocking issues | dry-run check 中 blocking issues 必须为 0。 | 上一轮未发现 blocking issues。 |
| API_PF05 | 30/30 样本完整 | API 前必须确认 dry-run 输出 30 个样本且 sample IDs 完整。 | dry-run check 已通过。 |
| API_PF06 | hold 原题未混入 | 不得包含 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。 | dry-run check 已通过。 |
| API_PF07 | `P30_NEW_02` 未混入 | 原 weak/high 题不得出现。 | dry-run check 已通过。 |
| API_PF08 | `P30_NEW_02R` 存在 | 替换题必须保留。 | dry-run check 已通过。 |
| API_PF09 | final paths 非空 | 30/30 应有非空 paths。 | dry-run check 显示空 paths 数为 0。 |
| API_PF10 | allowed IDs 非空 | 30/30 应有非空 allowed IDs。 | dry-run check 显示空 allowed IDs 数为 0。 |
| API_PF11 | invalid IDs 无阻断 | `final_invalid_used_ids` 应为无。 | dry-run check 显示 30/30 为无。 |
| API_PF12 | evidence hallucination 无阻断 | `final_evidence_id_hallucination` 应为 no。 | dry-run check 显示 30/30 为 no。 |
| API_PF13 | retry 状态无异常 | `retry_attempts=0` 且 `id_retry_status=not_needed`。 | dry-run check 已通过。 |
| API_PF14 | `P30_NEW_03` 人工评分观察 | API 后需重点观察是否回答过泛。 | dry-run 中 `P30_NEW_03` 命中通用证据边界 `PV3_010`，非阻断观察。 |
| API_PF15 | `QV3_008/QV3_011/QV3_021` topic / hints 观察 | API 后需重点检查 topic leakage 或 topic_hints 为空影响。 | dry-run 中三题均为非阻断观察。 |
| API_PF16 | API 输出文件不存在 | API 执行前必须确认 `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_api_after_dryrun_pass.md` 不存在。 | 本轮只写清单，不执行检查。 |
| API_PF17 | API check report 文件不存在 | API 执行前必须确认 `results_v3/final_min030_stage_result/v3_1_30q_api_run_check_after_dryrun_pass.md` 不存在。 | 本轮只写清单，不执行检查。 |
| API_PF18 | 用户本地确认环境变量已配置 | API 执行前由用户本地确认必要环境变量可用。 | 不读取、打印或复制 `.env`。 |
| API_PF19 | 不读取 `.env` | API 命令必须继续包含 `--skip-dotenv`。 | 避免读取 `.env`。 |
| API_PF20 | 不输出敏感变量 | 不输出 API key、base_url、token、secret 或任何敏感变量。 | 只允许检查 present，不输出值；本轮不执行检查。 |
| API_PF21 | 不进入 full | API 前置阶段不得进入 full experiment。 | full 仍禁止。 |

## 3. Human confirmation before API execution

API 执行前需要人工确认：

- 本地运行环境中必要 API 环境变量已配置；
- 不需要读取 `.env`；
- API 输出路径和 API check report 路径均不存在；
- 本轮 dry-run 的 non-blocking observations 已被接受并带入 API run check；
- 仍然只执行 30q API run，不执行 full。

## 4. Current boundary

本文件不授权本轮运行 API。它只说明下一轮若要执行 API 前需要确认什么。
