# v3.2 Hold7 Bounded Skeleton Dry-Run Plan

## 1. Scope

This is dry-run planning only. No code modification, API call, dry-run, experiment, manual scoring, full hold, frozen30, or baseline was run.

This plan does not treat static inspection as API validation and does not claim hold7 passed or v3.2 is stable/generalized.

## 2. Preconditions

* skeleton code modification completed.
* static inspection passed with `pass_static_inspection_for_bounded_dry_run_planning`.
* flag exists: `--v3-2-use-bounded-skeleton-template`.
* flag default is off.
* fixed hold7 scope guard exists.
* evidence ID checks are preserved.
* semantic gates are preserved.
* retrieval/rerank is unchanged.
* knowledge source and question TSV are unchanged.
* manual scoring is unchanged.

## 3. Dry-Run Objective

Run one future dry-run to verify prompt plumbing, metadata, skeleton selection, skeleton prompt injection, required section labels, banned recommendation labels removal, and fixed hold7 scope.

Dry-run must not validate API answer quality, semantic recovery, manual-scoring readiness, hold7 pass status, or v3.2 stability.

## 4. Authorized Future Dry-Run Command

Future authorized command:

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_bounded_skeleton_dry_run_output.md --dry-run --v3-2-use-bounded-skeleton-template
```

This task did not execute the command.

## 5. Expected Dry-Run Checks

Metadata:

* sample_count = 7
* dry_run = yes
* API called = no
* `v3_2_use_bounded_skeleton_template = true`
* output path correct
* no full hold/frozen30/baseline/no-retrieval/structured-path

Per-sample skeleton audit:

* `skeleton_template_enabled`
* `skeleton_template_type`
* `skeleton_template_reason`
* `skeleton_selected_by`
* `skeleton_required_sections`
* `skeleton_banned_terms`
* `skeleton_evidence_id_slot_required`
* `skeleton_manual_review_slot_required`

Prompt checks:

* required skeleton sections appear.
* old `投喂或干预上的谨慎建议` / `操作建议` / `处理建议` / `管理建议` / `谨慎建议` labels are absent.
* evidence ID constraints remain.
* final answer citation label is `使用的证据编号`.
* no malformed-ID permission is introduced.
* no internal labels are requested in final answer.

Sample-specific checks:

* P30_NEW_01 and QV3_006 use `ph_health_stress_boundary`.
* P30_NEW_04 and QV3_013 use `ammonia_management_boundary`.
* P30_NEW_03 uses `water_exchange_recovery_boundary`.
* QV3_019 uses `filtering_maintenance_boundary`.
* P30_NEW_05 uses `conflict_evidence_boundary_guard`.

## 6. Stop Conditions

Do not proceed beyond dry-run planning if:

* command would call API.
* command lacks `--dry-run`.
* command lacks `--v3-2-use-bounded-skeleton-template`.
* output path overwrites API output.
* input is not fixed hold7.
* skeleton metadata is missing.
* skeleton prompt does not appear.
* old risky recommendation labels remain.
* evidence ID constraints disappear.
* any full hold/frozen30/baseline/no-retrieval/structured-path appears.

## 7. Post-Dry-Run Inspection Plan

After a future dry-run is explicitly authorized and executed, inspect only the output and create:

`results_v3/final_min030_stage_result/v3_2_hold7_bounded_skeleton_dry_run_inspection.md`

Do not create that file in this task.

## 8. Readiness Decision

`ready_for_explicit_bounded_skeleton_dry_run_instruction`
