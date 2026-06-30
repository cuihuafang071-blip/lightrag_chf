# v3.1 30q targeted API rerun preflight after dry-run pass

## 1. 本轮边界

本文件只记录 targeted API rerun execution 前的准备清单。本轮不运行 API、不运行 dry-run、不运行 runner、不进入 full，不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. 输入依据

- targeted dry-run raw output: `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_round1_patch.md`
- targeted dry-run check report: `results_v3/final_min030_stage_result/v3_1_30q_targeted_dryrun_check_after_round1_patch.md`
- patched TSV: `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`
- runner: `run_evidence_constrained_path_tests_v3.py`

## 3. Targeted API rerun preflight checklist

| check_id | item | required_before_api_rerun_execution | note |
| -------- | ---- | ----------------------------------- | ---- |
| TAPI_PRE_01 | patched TSV exists | yes | `aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv` exists and is the planned question file. |
| TAPI_PRE_02 | targeted dry-run raw output exists | yes | `question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_round1_patch.md` exists. |
| TAPI_PRE_03 | targeted dry-run check report exists | yes | `v3_1_30q_targeted_dryrun_check_after_round1_patch.md` exists. |
| TAPI_PRE_04 | targeted dry-run check conclusion | yes | Conclusion is `Can proceed to targeted API rerun preparation`. |
| TAPI_PRE_05 | targeted sample IDs fixed | yes | Targeted API rerun sample IDs are exactly `QV3_013,P30_NEW_04,P30_NEW_05`. |
| TAPI_PRE_06 | targeted API raw output file does not exist | yes | Required before execution: `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_api_rerun_after_round1_patch.md` must not already exist. |
| TAPI_PRE_07 | targeted API check report file does not exist | yes | Required before execution: `results_v3/final_min030_stage_result/v3_1_30q_targeted_api_rerun_check_after_round1_patch.md` must not already exist. |
| TAPI_PRE_08 | next-round py_compile required | yes | The execution round must run `.venv/bin/python -m py_compile run_evidence_constrained_path_tests_v3.py` before API rerun execution. This preparation round does not run it. |
| TAPI_PRE_09 | user confirms local API environment variables | yes | Before execution, the user must confirm required API environment variables are configured in the local shell. |
| TAPI_PRE_10 | Codex must not read `.env` | yes | Do not read, print, copy, grep, cat, echo, or otherwise expose `.env`. |
| TAPI_PRE_11 | Codex must not output sensitive variables | yes | Do not output API key, base_url, token, secret, or any sensitive environment variable. |
| TAPI_PRE_12 | API command must not contain `--dry-run` | yes | The targeted API rerun command must be a real API rerun, not a dry-run command. |
| TAPI_PRE_13 | API command must contain `--skip-dotenv` | yes | API rerun must rely on user-provided shell environment and must not load `.env`. |
| TAPI_PRE_14 | do not enter full | yes | full run remains out of scope. |

## 4. Excluded observation samples

The following samples are not included in the targeted API rerun command plan and remain only for later observation:

```text
P30_NEW_03,QV3_030,QV3_014,QV3_011,QV3_021,QV3_008,QV3_027,QV3_025
```

## 5. 当前结论

Targeted API rerun preflight checklist 已形成。下一轮只有在用户明确授权且本地 API 环境变量已配置后，才可执行 targeted API rerun。
