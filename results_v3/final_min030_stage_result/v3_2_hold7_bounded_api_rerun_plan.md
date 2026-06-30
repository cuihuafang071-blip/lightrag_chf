# v3.2 Hold7 Bounded API Rerun Plan

## 1. Scope

This is bounded API rerun planning only. No API call, no experiment run, no manual scoring, no full hold, no frozen30, no baseline, and no code modification was performed.

This plan does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. Current Evidence

* after-second-pass API rerun was 5/7 `pass_or_manual_review`.
* after-residual API rerun regressed to 2/7 `pass_or_manual_review`.
* regression analysis, rollback/minimal-fix planning, bounded code modification, static inspections, static closure, and bounded dry-run have been completed.
* bounded dry-run verdict = `pass_dry_run_for_api_consideration`.
* current next step may be bounded API rerun only after explicit user authorization.

The bounded dry-run used the fixed hold7 input and produced prompt/context evidence only. It did not call the API and should not be treated as formal validation.

## 3. API Rerun Objective

Run one fixed hold7 API rerun to check whether the bounded residual rollback/neutralization patch recovers from after-residual regression while preserving second-pass gains.

Clarifications:

* this is not full validation.
* this is not frozen30.
* this is not baseline.
* this is not manual scoring.
* this does not prove v3.2 stability.
* this only checks the fixed 7 hold samples.

## 4. Proposed API Rerun Scope

* input TSV: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`
* runner: `run_evidence_constrained_path_tests_v3.py`
* sample_count = 7
* fixed samples:
  * P30_NEW_01
  * QV3_006
  * P30_NEW_04
  * QV3_013
  * P30_NEW_03
  * QV3_019
  * P30_NEW_05
* output path proposal: `results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_api_rerun_output.md`

Proposed command for a later, explicitly authorized API rerun:

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_api_rerun_output.md
```

Do not run the command in this task.

## 5. Expected Success Criteria

Minimum required:

* no malformed evidence IDs.
* no hallucinated evidence IDs.
* `invalid_used_ids` remain none.
* `blocked_ids_present_in_prompt` remain no.
* P30_NEW_04 still uses / preserves primary evidence behavior for `PV3_013` / `TV3_077` / `TV3_078`.
* P30_NEW_05 remains protected.
* P30_NEW_01, QV3_013, and QV3_019 should recover from after-residual regression if model output stays boundary-only.
* QV3_006 must remain blocking if it generates real action advice such as `建议...采取逐步恢复投喂量`.
* P30_NEW_03 must remain blocking if it generates mixed concession plus real positive action.
* no direct feeding action, water-exchange proportion, equipment start/stop, dosage, threshold, or automatic-control recommendation should be accepted as pass.

Possible acceptable outcome:

* all 7 become `pass_or_manual_review` or `manual_scoring_ready`; or
* remaining fails are limited to true action-advice outputs in QV3_006/P30_NEW_03 and are analyzed as real blocking, not detector false positives.

## 6. Failure Interpretation Rules

* If P30_NEW_01/QV3_013/QV3_019 still fail due to boundary-only wording, analyze as possible remaining detector over-blocking.
* If QV3_006 fails due to real action advice, treat as justified blocking.
* If P30_NEW_03 fails due to mixed concession plus positive action, treat as justified blocking unless the sentence is purely negative-boundary.
* If P30_NEW_04 loses primary evidence citation, treat as regression.
* If P30_NEW_05 fails, treat as regression guard failure.
* If any malformed ID or evidence hallucination appears, treat as blocking regression.
* Do not convert suspected detector false positive into automatic pass.

## 7. Post-Rerun Required Analysis

After the API rerun, Codex must create an issue analysis file, not manual scoring:

`results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_api_rerun_issue_analysis.md`

It should compare:

* after-second-pass API rerun.
* after-residual API rerun.
* bounded residual rollback API rerun.

The issue analysis must not claim stability or generalization.

## 8. Authorization Boundary

This plan does not authorize API execution. The API rerun may only happen after explicit user authorization in a separate instruction.

The future authorized run must remain bounded to the fixed 7-sample hold7 input and must not run full hold, frozen30, baseline, no-retrieval, structured-path, or manual scoring.

## 9. Readiness Decision

Ready for bounded API rerun instruction, not executed yet.
