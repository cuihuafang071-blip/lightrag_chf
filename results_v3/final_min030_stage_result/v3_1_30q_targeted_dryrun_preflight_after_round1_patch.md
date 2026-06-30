# v3.1 30q targeted dry-run preflight after round1 patch

## 1. 本轮边界

本文件只记录 targeted dry-run 执行前置检查清单。本轮不运行 dry-run、不运行 API、不运行 runner、不进入 full，不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. 输入依据

- patched TSV: `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`
- patch summary: `results_v3/final_min030_stage_result/v3_1_30q_targeted_minimal_patch_summary_after_round1.md`
- patch static check: `results_v3/final_min030_stage_result/v3_1_30q_targeted_minimal_patch_static_check_after_round1.md`
- post-patch validation readiness: `results_v3/final_min030_stage_result/v3_1_30q_post_patch_validation_readiness_after_round1.md`
- runner: `run_evidence_constrained_path_tests_v3.py`

## 3. Preflight checklist

| check_id | item | required_before_dryrun_execution | note |
| -------- | ---- | -------------------------------- | ---- |
| TDRY_PRE_01 | patched TSV exists | yes | `aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv` exists and is the only TSV planned for targeted dry-run. |
| TDRY_PRE_02 | patch static check passed | yes | Previous static check concluded the targeted minimal patch is structurally ready for targeted dry-run preparation. |
| TDRY_PRE_03 | runner patch completed | yes | Runner contains the round1 targeted promptfix hook for the patched low-score cases. |
| TDRY_PRE_04 | retrieval/rerank/parser/validation/retry/output schema unchanged | yes | Patch documentation states the change is limited to targeted prompt construction; no retrieval, rerank, parser, validation, retry, or output schema change is planned. |
| TDRY_PRE_05 | targeted sample IDs fixed | yes | Targeted sample IDs are exactly `QV3_013,P30_NEW_04,P30_NEW_05`. |
| TDRY_PRE_06 | targeted sample IDs exist in patched TSV | yes | `QV3_013`, `P30_NEW_04`, and `P30_NEW_05` are present in the patched TSV. |
| TDRY_PRE_07 | targeted dry-run raw output file does not exist | yes | Required before execution: `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_round1_patch.md` must not already exist. |
| TDRY_PRE_08 | targeted dry-run check report file does not exist | yes | Required before execution: `results_v3/final_min030_stage_result/v3_1_30q_targeted_dryrun_check_after_round1_patch.md` must not already exist. |
| TDRY_PRE_09 | next-round py_compile required | yes | The execution round must run `.venv/bin/python -m py_compile run_evidence_constrained_path_tests_v3.py` before dry-run execution. This preparation round does not run it. |
| TDRY_PRE_10 | do not read `.env` | yes | Targeted dry-run command must include `--skip-dotenv`; Codex must not read, print, copy, grep, cat, or echo `.env`. |
| TDRY_PRE_11 | do not output sensitive variables | yes | Do not output API key, base_url, token, secret, or any sensitive environment variable. |
| TDRY_PRE_12 | do not run API | yes | The next validation step is targeted dry-run only, not API. |
| TDRY_PRE_13 | do not enter full | yes | full run remains out of scope. |

## 4. 当前结论

Targeted dry-run preflight checklist 已形成。下一轮只有在用户明确授权时，才可按计划准备并执行 targeted dry-run；本轮未验证低分问题是否已修复。
