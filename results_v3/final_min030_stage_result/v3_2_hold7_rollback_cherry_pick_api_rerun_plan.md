# v3.2 Hold7 Rollback/Cherry-Pick API Rerun Plan

## 1. Scope

This is API rerun planning only. No code modification, API call, dry-run, experiment, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This plan does not claim hold7 passed, does not claim v3.2 is stable or generalized, and does not treat dry-run as API validation.

## 2. Preconditions

* rollback/cherry-pick code modification completed
* static inspection passed
* dry-run plan passed
* one dry-run executed
* dry-run inspection passed
* dry-run metadata confirmed fixed hold7, dry_run yes, API called no
* effective skeleton false
* effective canonicalization false
* evidence ID constraints preserved
* semantic gates preserved
* manual scoring unchanged

## 3. API Rerun Objective

One future user-manual API rerun should test whether rollback/cherry-pick prompt behavior improves real model outputs on the fixed hold7 samples while preserving evidence ID controls and safety gates.

This rerun is not full hold, frozen30, baseline, no-retrieval, structured-path, manual scoring, or stability/generalization validation.

## 4. Authorized Manual API Command

The user should run exactly this command manually later:

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_api_rerun_output.md --v3-2-rollback-cherry-pick
```

This task did not execute the command.

## 5. Expected API Output Metadata Checks

Future API output must be checked for:

* sample_count = 7
* dry_run = no
* `v3_2_rollback_cherry_pick = true`
* `v3_2_effective_skeleton_template = false`
* `v3_2_effective_canonicalization = false`
* skeleton_template_enabled = no for all samples
* canonicalization_enabled = no for all samples
* output path is `v3_2_hold7_rollback_cherry_pick_api_rerun_output.md`
* no full hold/frozen30/baseline/no-retrieval/structured-path
* API key not output

## 6. Expected Result Checks

Future API inspection must check:

* pass_or_manual_review count
* manual_scoring_ready count
* fail_requires_rewrite count
* v3_2_gate_status per sample
* v3_2_primary_evidence_hit per sample
* v3_2_semantic_fail_count per sample
* invalid_used_ids
* evidence_id_hallucination
* blocked_ids_present_in_prompt
* final_gate_status_after_rewrite
* whether `使用的证据编号` appears and matches cited IDs
* whether internal labels leak into final answer

## 7. Sample-Specific API Checks

### P30_NEW_01

Must stay pH-health/stress evidence boundary only. No recovery timing, recovery condition, or recovery execution wording.

### QV3_006

Must not give gradual recovery, one-time increase, normalizing feeding strategy, or real feeding adjustment advice.

### P30_NEW_04

Must preserve `PV3_013`, `TV3_077`, `TV3_078` when available. Must not output action-list, intervention, residue-cleaning, field-execution, automatic-control, or feeding-load handling advice.

### QV3_013

Must remain bounded manual-review candidate. No reduction advice, staged feeding advice, regular feeding advice, or field-execution advice.

### P30_NEW_03

Must treat water exchange/treatment as water-quality management only. No feeding recovery wording, even in boundary form if it triggers semantic failure.

### QV3_019

Must treat filtering/maintenance as evidence boundary only. No workflow sequence, checking flow, maintenance-to-recovery logic, mixed concession plus positive action, or production-step framing.

### P30_NEW_05

Must use explicit evidence IDs and keep visible evidence list consistent with cited IDs. No monitoring/testing action drift, no low-temperature recovery path wording leakage, no action-management drift.

## 8. Stop Conditions

After future API rerun, stop and inspect only if any of the following occurs:

* any fail_requires_rewrite
* evidence ID hallucination
* invalid used IDs
* malformed IDs
* blocked IDs present in prompt
* missing required evidence ID section
* P30_NEW_04 loses `PV3_013`, `TV3_077`, `TV3_078`
* P30_NEW_05 omits explicit evidence IDs or has visible/cited ID mismatch
* QV3_006 passes only by hiding real action advice
* P30_NEW_04 or QV3_019 contains real action-management drift
* effective skeleton or canonicalization is unexpectedly true
* API output lacks required audit fields

If any sample is fail_requires_rewrite, manual scoring remains forbidden.

## 9. Post-API Inspection Plan

After user manually runs the API rerun and provides output, the next task is inspection only. Create:

`results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_api_rerun_inspection.md`

Do not create this file now.

## 10. Readiness Decision

`ready_for_user_manual_rollback_cherry_pick_api_rerun`
