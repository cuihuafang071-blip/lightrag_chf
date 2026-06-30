# v3.1 30q dry-run command preparation readiness

## 1. Static check result summary

30q candidate TSV draft completed static check with no blocking issues.

| item | result | note |
|---|---|---|
| line_count | pass | 31 lines including header. |
| field_count_and_order | pass | Required 12 fields present in required order. |
| sample_id_uniqueness | pass | 30 unique sample IDs. |
| hold_originals | pass | No `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029` sample_id present. |
| P30_NEW_02_replacement | pass | `P30_NEW_02` absent; `P30_NEW_02R` present. |
| P30_NEW_04_rewrite | pass | Rewritten as risk-warning/manual-review boundary. |
| conditional_notes | pass | 11 conditional candidates retain issue/static-check notes. |
| safety_instruction | pass | 30/30 non-empty. |
| evidence_readiness | pass | Only `ready` and `partial`; no `weak`. |
| status_fields | pass | source_status, review_status and risk_level values are within allowed ranges. |
| blocking_issues | none | No blocking issues found. |
| non_blocking_observations | present | Soft wording and semantic type notes should be carried forward. |

## 2. 是否可以进入 dry-run command preparation

明确判断：

`可以进入 30q dry-run command preparation`

This means only a later command preparation document can be drafted. It does not authorize running dry-run.

## 3. 如果可以进入，下一轮仍然不能做的事情

- 下一轮只能生成 dry-run command plan；
- 下一轮仍不能直接运行 dry-run；
- 下一轮不能运行 API；
- API 命令必须更晚生成；
- 不能进入 full；
- 不能运行 runner；
- 不能读取或输出 `.env`；
- 不能输出 API key、base_url、token 或 secret；
- 不能把 TSV 草案写成正式题库。

## 4. 当前边界

本轮只说明 30q candidate TSV 草案通过静态检查，且没有发现阻断 dry-run command preparation 的静态问题。它不表示 30 题正式题库已确定，不表示可以直接运行 dry-run，不表示可以运行 API，不表示 evidence-constrained path 已稳定，也不能写入论文最终结论。
