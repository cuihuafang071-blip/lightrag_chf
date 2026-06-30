# v3.1 full API expected outputs and checks

## 1. Scope

This file lists expected future API outputs and checks. It does not create API results and does not execute API, runner, dry-run, full, state cases, or manual scoring.

## 2. Future expected output files

| artifact_type | expected_path |
|---|---|
| API output | `results_v3/question_evidence_constrained_results_v3_1_full_api_after_dryrun_pass.md` |
| API run check | `results_v3/final_min030_stage_result/v3_1_full_api_run_check_after_dryrun_pass.md` |
| API issue analysis | `results_v3/final_min030_stage_result/v3_1_full_api_issue_analysis_after_dryrun_pass.md` |
| API readiness decision | `results_v3/final_min030_stage_result/v3_1_full_api_readiness_decision_after_dryrun_pass.md` |

## 3. Required checks after future API run

| check_item | required_state |
|---|---|
| sample_count | 30 |
| final answers | non-empty |
| sample IDs | match frozen manifest |
| hold IDs | not mixed in |
| `P30_NEW_02` | not mixed in |
| `P30_NEW_02R` | present |
| invalid evidence IDs | none |
| evidence hallucination | no |
| retry status | no abnormal state |
| internal/meta-language leakage | checked and classified |
| unsafe operation suggestion | none blocking |
| final answer structure | complete and sample-appropriate |
| risk carryover samples | checked |
| API failure / empty answer | none, or documented as failure |
| output file | not overwritten |

## 4. Boundary statements

- API run check passing does not mean manual scoring passing.
- API run check passing does not mean full experiment completed.
- API run check passing does not mean the evidence-constrained path is stable.
- API output must not be converted into final paper conclusions without later scoring and review.
