# v3.1 30q targeted dry-run preflight after promptfix revision

## 1. 本轮边界

本文件只记录 promptfix revision 后 targeted dry-run 执行前的准备清单。本轮不运行 dry-run、不运行 API、不运行 runner、不运行 `py_compile`、不进入 full，不修改 TSV、runner、正式题库、triples 或 reasoning paths。

## 2. 输入依据

- failure analysis: `results_v3/final_min030_stage_result/v3_1_30q_targeted_promptfix_failure_analysis_after_api_rerun.md`
- revision plan: `results_v3/final_min030_stage_result/v3_1_30q_targeted_promptfix_revision_plan_after_api_rerun.md`
- patch summary: `results_v3/final_min030_stage_result/v3_1_30q_targeted_promptfix_patch_summary_after_api_rerun.md`
- static check: `results_v3/final_min030_stage_result/v3_1_30q_targeted_promptfix_patch_static_check_after_api_rerun.md`
- readiness: `results_v3/final_min030_stage_result/v3_1_30q_post_promptfix_validation_readiness_after_api_rerun.md`
- runner: `run_evidence_constrained_path_tests_v3.py`
- patched TSV: `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`

## 3. Targeted dry-run preflight checklist

| check_id | item | required_before_dryrun_execution | note |
| -------- | ---- | -------------------------------- | ---- |
| TDRY_PFX_PRE_01 | runner exists | yes | `run_evidence_constrained_path_tests_v3.py` exists. |
| TDRY_PFX_PRE_02 | patched TSV exists | yes | `aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv` exists. |
| TDRY_PFX_PRE_03 | promptfix revision patch summary exists | yes | `v3_1_30q_targeted_promptfix_patch_summary_after_api_rerun.md` exists. |
| TDRY_PFX_PRE_04 | promptfix static check exists | yes | `v3_1_30q_targeted_promptfix_patch_static_check_after_api_rerun.md` exists. |
| TDRY_PFX_PRE_05 | readiness conclusion | yes | Readiness conclusion is `Can proceed to targeted dry-run preparation after promptfix revision`. |
| TDRY_PFX_PRE_06 | targeted sample IDs fixed | yes | Targeted validation sample IDs are exactly `P30_NEW_04,P30_NEW_05`. |
| TDRY_PFX_PRE_07 | targeted dry-run raw output file does not exist | yes | Required before execution: `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_dryrun_after_promptfix_revision.md` must not already exist. |
| TDRY_PFX_PRE_08 | targeted dry-run check report file does not exist | yes | Required before execution: `results_v3/final_min030_stage_result/v3_1_30q_targeted_dryrun_check_after_promptfix_revision.md` must not already exist. |
| TDRY_PFX_PRE_09 | next-round py_compile required | yes | Before executing dry-run in a future authorized execution round, run `.venv/bin/python -m py_compile run_evidence_constrained_path_tests_v3.py`. This preparation round does not run it. |
| TDRY_PFX_PRE_10 | Codex must not read `.env` | yes | Do not read, print, copy, grep, cat, echo, or otherwise expose `.env`. |
| TDRY_PFX_PRE_11 | Codex must not output sensitive variables | yes | Do not output API key, base_url, token, secret, or any sensitive variable. |
| TDRY_PFX_PRE_12 | dry-run command must contain `--dry-run` | yes | The next execution command must be dry-run only. |
| TDRY_PFX_PRE_13 | dry-run command must contain `--skip-dotenv` | yes | The command must not load `.env`. |
| TDRY_PFX_PRE_14 | do not run API | yes | API rerun remains forbidden until targeted dry-run and check pass. |
| TDRY_PFX_PRE_15 | do not enter full | yes | full remains out of scope. |

## 4. Current conclusion

Targeted dry-run preflight checklist after promptfix revision 已形成。本轮未执行 dry-run、API、runner 或 `py_compile`，patch 效果尚未验证。
