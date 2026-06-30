# v3.2 Hold7 Rollback/Cherry-Pick Dry-Run Plan

## 1. Scope

This is dry-run planning only. No code modification, API call, dry-run, experiment, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This plan does not claim hold7 passed, does not claim v3.2 is stable or generalized, and does not recommend manual scoring or direct API rerun.

## 2. Preconditions

* rollback/cherry-pick code modification completed
* static inspection passed
* static verdict was `pass_static_inspection_for_dry_run_planning`
* `--v3-2-rollback-cherry-pick` exists and defaults off
* effective skeleton is disabled in rollback mode
* effective canonicalization is disabled in rollback mode
* semantic gates preserved
* evidence ID checks preserved
* manual scoring unchanged
* knowledge sources and question TSV unchanged

## 3. Dry-Run Objective

One future dry-run should verify prompt plumbing, metadata, effective flag precedence, fixed hold7 sample coverage, neutral evidence-boundary sections, absence of active skeleton/canonicalization prompt stacking, and preservation of evidence ID constraints.

Dry-run does not validate API answer behavior, semantic pass status, hold7 stability, or manual scoring readiness.

## 4. Authorized Future Dry-Run Command

Future authorized command, not executed in this task:

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_dry_run_output.md --dry-run --v3-2-rollback-cherry-pick
```

## 5. Expected Dry-Run Metadata Checks

The future dry-run output should be checked for:

* sample_count = 7
* dry_run = yes
* API called = no
* `v3_2_rollback_cherry_pick = true`
* `v3_2_effective_skeleton_template = false`
* `v3_2_effective_canonicalization = false`
* no full hold/frozen30/baseline/no-retrieval/structured-path
* output path is `v3_2_hold7_rollback_cherry_pick_dry_run_output.md`

## 6. Expected Prompt Checks

For each of the seven samples, check:

* evidence ID constraints remain
* malformed-ID prohibition remains
* no `allowed IDs` / internal labels requested in final answer
* `使用的证据编号` is required
* old active recommendation section `投喂或干预上的谨慎建议` is absent
* skeleton section labels and visible banned-term lists are not injected
* canonicalization instructions are not injected
* prompt uses neutral evidence-boundary language
* manual-review parts are information-only, not operational checks

## 7. Sample-Specific Dry-Run Checks

### P30_NEW_01

pH-health/stress only; no recovery timing, recovery condition, recovery execution wording.

### QV3_006

pH health/welfare boundary only; no gradual recovery, one-time increase, or normalizing feeding strategy wording.

### P30_NEW_04

Preserves `PV3_013`, `TV3_077`, `TV3_078` when available; no action-list, intervention, residue-cleaning, field-execution, automatic-control wording as target output.

### QV3_013

Manual-review candidate boundary only; no reduction, staged feeding, regular feeding, or field-execution advice.

### P30_NEW_03

Water exchange/treatment as water-quality management only; no feeding recovery wording.

### QV3_019

Filtering/maintenance as evidence boundary only; no workflow sequence, checking flow, maintenance-to-recovery logic, or production step wording.

### P30_NEW_05

Explicit evidence IDs required; visible evidence ID list must be consistent with cited IDs; no monitoring/testing action drift; no low-temperature recovery path wording leakage.

## 8. Stop Conditions

Do not proceed beyond planning if the proposed command:

* lacks `--dry-run`
* lacks `--v3-2-rollback-cherry-pick`
* uses wrong input TSV
* writes to an API output path
* includes skeleton or canonicalization flag unnecessarily
* targets full hold/frozen30/baseline/no-retrieval/structured-path

After future dry-run, do not proceed to API planning if:

* effective skeleton/canonicalization are not false
* rollback metadata is missing
* prompt still injects skeleton banned-term lists
* old active recommendation section remains
* evidence ID constraints are missing
* any sample prompt contains obvious recovery/action wording as desired output

## 9. Post-Dry-Run Inspection Plan

After a future dry-run is explicitly authorized and executed, inspect only the dry-run output and create:

`results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_dry_run_inspection.md`

Do not create that inspection file in this task.

## 10. Readiness Decision

`ready_for_explicit_rollback_cherry_pick_dry_run_instruction`
