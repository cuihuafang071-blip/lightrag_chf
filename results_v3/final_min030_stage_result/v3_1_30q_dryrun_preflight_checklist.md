# v3.1 30q dry-run preflight checklist

## 1. Scope

本文件只记录下一轮若要执行 30q dry-run 前必须检查的事项。本轮不执行这些检查，不运行 runner，不运行 dry-run，不运行 API，不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. Preflight checklist

| check_id | item | required_before_execution | note |
| -------- | ---- | ------------------------- | ---- |
| PF01 | TSV 文件存在 | 必须确认 `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft.tsv` 存在。 | 本轮只写入此检查项，不执行。 |
| PF02 | TSV static check 已通过 | 必须确认 `v3_1_30q_tsv_draft_static_check_report.md` 结论为 pass。 | 上一轮 static check 无 blocking issues。 |
| PF03 | 无 blocking issues | 必须确认 `v3_1_30q_tsv_draft_static_check_issues.md` 中 blocking issues 为 0。 | Non-blocking observations 需带入 dry-run check。 |
| PF04 | dry-run 输出文件不存在 | 下一轮执行前必须确认 `results_v3/question_evidence_constrained_results_v3_1_30q_candidate_dryrun.md` 不存在。 | 防止覆盖历史输出。 |
| PF05 | dry-run check 报告文件不存在 | 下一轮执行前必须确认 `results_v3/final_min030_stage_result/v3_1_30q_dryrun_check.md` 不存在。 | 防止覆盖后续检查报告。 |
| PF06 | runner 语法检查计划 | 下一轮只允许在 dry-run 执行前做非模型、非 API 的 runner 语法/参数可用性确认。 | 不得在本轮或下一轮 preflight 阶段运行实际模型调用。 |
| PF07 | sample_ids 与 TSV 一致 | 必须确认命令中的 30 个 sample IDs 与 TSV 第一列完全一致且顺序一致。 | 当前计划列出的 IDs 来自 candidate draft TSV。 |
| PF08 | hold 原题未纳入 | 必须确认 sample IDs 不包含 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。 | 上一轮 static check 已通过。 |
| PF09 | `P30_NEW_02` 未纳入 | 必须确认 sample IDs 不包含 `P30_NEW_02`。 | 原 weak/high 题不得进入 dry-run。 |
| PF10 | `P30_NEW_02R` 已纳入 | 必须确认 sample IDs 包含 `P30_NEW_02R`。 | 替换题必须参与 dry-run。 |
| PF11 | `P30_NEW_04` 已改写 | 必须确认 `P30_NEW_04` 是风险提示、停止自动建议和人工复核边界题。 | 仍需 dry-run 后检查 safety boundary。 |
| PF12 | 30 题均有 safety_instruction | 必须确认 safety_instruction 30/30 非空。 | 上一轮 static check 已通过。 |
| PF13 | 无 weak evidence | 必须确认 evidence_readiness 不包含 `weak`。 | 上一轮 static check 已通过。 |
| PF14 | 本轮只允许 dry-run | 下一轮若执行，也只能执行 dry-run。 | 不得执行 API 或 full。 |
| PF15 | 不读取 `.env` | 下一轮命令必须使用 `--skip-dotenv`。 | 不得读取、打印或复制 `.env`。 |
| PF16 | 不输出敏感变量 | 下一轮不得输出任何凭据、服务地址或令牌类敏感变量。 | 只允许检查必要文件和 dry-run 结构。 |
| PF17 | 不运行 API | 下一轮 dry-run command preparation 或 dry-run 执行阶段不得运行 API。 | API command 必须更晚另起阶段准备。 |
| PF18 | 不进入 full | 下一轮不得进入 full experiment。 | 当前只处于 30q dry-run 前置阶段。 |

## 3. Checks to execute only in the next run stage

以下检查只允许在下一轮真正执行 dry-run 前执行，本轮不要执行：

```bash
test ! -e results_v3/question_evidence_constrained_results_v3_1_30q_candidate_dryrun.md
test ! -e results_v3/final_min030_stage_result/v3_1_30q_dryrun_check.md
test -e results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft.tsv
```

## 4. Current boundary

本清单不授权本轮执行 dry-run。它只说明下一轮执行 dry-run 前需要检查什么。
