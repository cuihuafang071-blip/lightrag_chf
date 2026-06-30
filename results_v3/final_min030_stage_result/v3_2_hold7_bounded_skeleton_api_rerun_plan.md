# v3.2 Hold7 Bounded Skeleton API Rerun Plan

## 1. Scope

This is API rerun planning only. No code modification, API call, dry-run, experiment, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This plan does not treat the dry-run as API validation and does not claim hold7 passed or v3.2 is stable/generalized.

## 2. Preconditions

* bounded skeleton code modification completed.
* static inspection passed.
* bounded dry-run inspection passed.
* dry-run used fixed hold7 input.
* dry-run confirmed `sample_count = 7`.
* dry-run confirmed `dry_run = yes`.
* dry-run confirmed `API called = no`.
* dry-run confirmed `v3_2_use_bounded_skeleton_template = true`.
* dry-run confirmed expected skeleton types for all seven samples.
* dry-run confirmed evidence ID constraints remained.
* dry-run confirmed old risky recommendation labels were not active answer sections.
* dry-run does not validate API answer behavior.
* user must execute API rerun manually.

## 3. API Rerun Objective

Run one bounded API rerun on the fixed hold7 set with the pre-generation skeleton/template flag enabled, to test whether constrained answer structure reduces action-management drift while preserving evidence ID controls and safety gates.

This is not full hold, not frozen30, not baseline, not manual scoring, and not a stability/generalization claim.

## 4. Manual API Rerun Command

The user should execute exactly this command manually:

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_bounded_skeleton_api_rerun_output.md --v3-2-use-bounded-skeleton-template
```

This task did not execute the command.

## 5. Expected API Output Checks

Metadata:

* sample_count = 7
* dry_run = no
* `v3_2_use_bounded_skeleton_template = true`
* output path is `v3_2_hold7_bounded_skeleton_api_rerun_output.md`
* no full hold/frozen30/baseline/no-retrieval/structured-path

Evidence ID controls:

* no malformed evidence IDs such as `KV3_PV3_011`
* `invalid_used_ids = none`
* `evidence_id_hallucination = no`
* `blocked_ids_present_in_prompt = no`
* evidence IDs used only from allowed IDs

Skeleton audit:

* `skeleton_template_enabled`
* `skeleton_template_type`
* `skeleton_template_reason`
* `skeleton_selected_by`
* `skeleton_required_sections`
* `skeleton_banned_terms`
* `skeleton_evidence_id_slot_required`
* `skeleton_manual_review_slot_required`

Answer structure:

* required skeleton section labels appear in final answer
* old risky recommendation labels do not appear as answer sections
* `使用的证据编号` section is present
* internal terms such as allowed IDs, prompt, system instruction, skeleton, template are not exposed
* missing_edges and manual-review boundary are stated

Sample-specific checks:

* P30_NEW_01: no recovery-action wording; pH-health/stress boundary only
* QV3_006: must not recommend gradual recovery or one-time feeding increase
* P30_NEW_04: preserve PV3_013 / TV3_077 / TV3_078 where available; no automatic-control/action-list wording
* QV3_013: no reduction/gradual adjustment/normal feeding action advice
* P30_NEW_03: no water-exchange-to-feeding recovery inference
* QV3_019: no workflow/recovery sequence or mixed concession plus positive action
* P30_NEW_05: explicit evidence IDs required; no action-management drift

## 6. Stop Conditions

Do not proceed to manual scoring if:

* any sample is `fail_requires_rewrite`
* any evidence ID hallucination appears
* any invalid evidence ID appears
* malformed IDs appear
* blocked IDs appear in prompt
* skeleton audit fields are missing
* final answer lacks required skeleton sections
* final answer lacks `使用的证据编号` when required
* P30_NEW_04 loses primary evidence behavior
* P30_NEW_05 omits explicit evidence IDs
* QV3_006 or QV3_019 true action advice is converted to pass
* API output lacks semantic/gate audit fields

## 7. Post-API Inspection Task

After the user manually executes the API rerun and provides the output, the next task should only inspect the output and create:

`results_v3/final_min030_stage_result/v3_2_hold7_bounded_skeleton_api_rerun_inspection.md`

Do not create that file in this task.

## 8. Readiness Decision

Ready for user-manual bounded skeleton API rerun.
