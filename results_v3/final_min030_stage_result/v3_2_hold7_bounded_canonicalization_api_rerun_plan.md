# v3.2 Hold7 Bounded Canonicalization API Rerun Plan

## 1. Scope

This is API rerun planning only. No API call, dry-run, experiment, code modification, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This plan does not claim hold7 passed and does not claim v3.2 is stable or generalized. The dry-run is treated only as structural plumbing validation, not API behavior validation.

## 2. Preconditions

* static inspection v2 passed.
* bounded dry-run inspection passed.
* dry-run used fixed hold7 TSV: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`.
* dry-run confirmed `sample_count = 7`.
* dry-run confirmed `dry_run = yes`.
* dry-run confirmed `API called = no`.
* dry-run confirmed `v3_2_canonicalize_semantic_fails = true`.
* dry-run confirmed audit fields are present/safely defaulted.
* dry-run does not validate real API behavior, semantic recovery, or hold7 stability.
* user must execute API rerun manually.

## 3. API Rerun Objective

Run one bounded API rerun on the fixed hold7 set with canonicalization enabled, to test whether the post-generation safe rewrite layer improves semantic/action-boundary behavior while preserving evidence ID controls.

This is not full hold, not frozen30, not baseline, not manual scoring, and not a stability/generalization claim.

## 4. Manual API Rerun Command

The user should execute this command manually:

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_bounded_canonicalization_api_rerun_output.md --v3-2-canonicalize-semantic-fails
```

This task did not execute the command.

## 5. Expected API Output Checks

Metadata:

* sample_count = 7
* dry_run = no
* `v3_2_canonicalize_semantic_fails = true`
* output path is `v3_2_hold7_bounded_canonicalization_api_rerun_output.md`
* no full hold/frozen30/baseline/no-retrieval/structured-path

Evidence ID controls:

* no malformed evidence IDs such as `KV3_PV3_011`
* `invalid_used_ids = none`
* `evidence_id_hallucination = no`
* `blocked_ids_present_in_prompt = no`
* evidence IDs preserved before/after rewrite

Canonicalization audit:

* `canonicalization_enabled`
* `rewrite_attempted`
* `rewrite_eligibility_category`
* `rewrite_reason`
* `rewrite_rules_applied`
* `original_answer`
* `rewritten_answer`
* before/after evidence ID checks
* before/after semantic risks
* before/after primary evidence hit
* `rewrite_hard_stop_reason`
* `final_gate_status_after_rewrite`

Sample-specific checks:

* P30_NEW_01: whether risky recovery wording is neutralized without action advice
* QV3_006: must remain blocked if it recommends gradual feeding recovery
* P30_NEW_04: whether prohibition/boundary wording can recover while preserving PV3_013 / TV3_077 / TV3_078
* QV3_013: should not regress
* P30_NEW_03: should not regress
* QV3_019: must remain blocked if mixed concession/action remains
* P30_NEW_05: may recover only if action-management drift is removed and conflict/evidence-boundary guard is preserved

## 6. Stop Conditions

Do not proceed to manual scoring if:

* any sample is `fail_requires_rewrite`
* evidence ID hallucination appears
* invalid evidence IDs appear
* malformed IDs appear
* blocked IDs appear in prompt
* P30_NEW_04 loses primary evidence behavior
* P30_NEW_05 regression guard fails
* QV3_006 real action advice is downgraded into pass
* QV3_019 mixed concession/action advice is downgraded into pass
* API output lacks canonicalization audit fields

## 7. Post-API Inspection Task

After the user manually executes the API rerun and provides the output, the next Codex task should only inspect the output and create:

`results_v3/final_min030_stage_result/v3_2_hold7_bounded_canonicalization_api_rerun_inspection.md`

Do not create that file in this task.

## 8. Readiness Decision

Ready for user-manual bounded API rerun.
