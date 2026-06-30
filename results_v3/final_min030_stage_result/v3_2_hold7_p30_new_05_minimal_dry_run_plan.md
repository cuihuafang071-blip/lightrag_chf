# v3.2 Hold7 P30_NEW_05 Minimal Dry-Run Plan

## 1. Scope

This is dry-run planning only. No code modification, API call, dry-run, experiment rerun, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This plan does not claim hold7 passed, does not claim v3.2 is stable or generalized, and does not recommend manual scoring or full hold/frozen30/baseline.

## 2. Preconditions

* P30_NEW_05 minimal code modification completed
* static inspection passed
* static verdict was `pass_static_inspection_for_dry_run_planning`
* filtering is scoped to rollback/cherry-pick mode and P30_NEW_05
* `TV3_032` / `PV3_004` filtering occurs before allowed-ID construction
* semantic gates unchanged
* evidence ID checks unchanged
* other six fixed hold7 samples protected

## 3. Dry-Run Objective

One future dry-run should verify prompt plumbing, final prompt evidence, allowed IDs, metadata, and P30_NEW_05-specific filtering behavior.

Dry-run does not validate model answer behavior, semantic pass/fail behavior, hold7 pass status, manual scoring readiness, or v3.2 stability.

## 4. Authorized Future Dry-Run Command

Provide exactly this command for future execution, but do not execute it:

`.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_p30_new_05_minimal_dry_run_output.md --dry-run --v3-2-rollback-cherry-pick`

## 5. Expected Dry-Run Metadata Checks

The future dry-run output should be checked for:

* sample_count = 7
* dry_run = yes
* API called = no
* `v3_2_rollback_cherry_pick = true`
* `v3_2_effective_skeleton_template = false`
* `v3_2_effective_canonicalization = false`
* no full hold/frozen30/baseline/no-retrieval/structured-path
* output path is `v3_2_hold7_p30_new_05_minimal_dry_run_output.md`

## 6. P30_NEW_05 Fix Metadata Checks

For P30_NEW_05, future dry-run output must show:

* `p30_new_05_minimal_fix_applied = yes/true`
* `p30_new_05_filtered_or_demoted_ids` includes `TV3_032` and `PV3_004`
* `p30_new_05_fix_reason` is present
* `TV3_032` absent from final prompt evidence
* `PV3_004` absent from final prompt evidence
* paths carrying `TV3_032` are absent from final prompt evidence
* `TV3_032` absent from allowed_triple_ids
* `PV3_004` absent from allowed_path_ids
* P30_NEW_05 still has sufficient non-recovery conflict/evidence-boundary evidence

## 7. Six-Sample Protection Checks

For the other six samples, future dry-run output must show:

* `p30_new_05_minimal_fix_applied = no/false`
* `p30_new_05_filtered_or_demoted_ids` empty or not applicable
* prompt/retrieval logic unchanged except harmless metadata fields
* no unexpected filtering of their evidence IDs

Check:

* P30_NEW_01
* QV3_006
* P30_NEW_04
* QV3_013
* P30_NEW_03
* QV3_019

## 8. Prompt Checks

For P30_NEW_05, check:

* low-temperature feeding-path evidence is marked outside answer scope
* prompt does not include long visible banned-term lists
* prompt does not repeat high-risk recovery phrases unnecessarily
* prompt constrains answer to multi-source conflict, single-source insufficiency, and evidence-boundary status
* prompt preserves `使用的证据编号`
* prompt prevents monitoring/testing/filtering/residue/feeding evidence from becoming operational recommendations

For all samples, check:

* skeleton/canonicalization prompt stacking absent
* evidence ID constraints preserved
* malformed-ID prohibition preserved
* no internal labels required in final answer

## 9. Stop Conditions

Do not proceed beyond planning if proposed command:

* lacks `--dry-run`
* lacks `--v3-2-rollback-cherry-pick`
* uses wrong input TSV
* writes to an API output path
* includes skeleton or canonicalization flags
* targets full hold/frozen30/baseline/no-retrieval/structured-path

After future dry-run, do not proceed to API planning if:

* P30_NEW_05 still includes `TV3_032` or `PV3_004` in allowed IDs or final prompt evidence
* paths carrying `TV3_032` remain in final prompt evidence
* minimal fix metadata is missing
* other six samples are unexpectedly affected
* skeleton/canonicalization becomes effective
* evidence ID constraints are missing

## 10. Post-Dry-Run Inspection Plan

After a future dry-run is explicitly authorized and executed, inspect only the dry-run output and create:
`results_v3/final_min030_stage_result/v3_2_hold7_p30_new_05_minimal_dry_run_inspection.md`

Do not create that inspection file in this task.

## 11. Readiness Decision

`ready_for_explicit_p30_new_05_minimal_dry_run_instruction`
