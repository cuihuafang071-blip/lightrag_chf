# v3.2 Hold7 Bounded Canonicalization Dry-Run Plan

## 1. Scope

This is bounded dry-run planning and one bounded dry-run only. No API call, code modification, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run is authorized.

The dry-run is not API validation and must not be treated as evidence that hold7 passed or that v3.2 is stable/generalized.

## 2. Preconditions

* Static inspection v2 passed with `pass_static_inspection_for_bounded_dry_run_planning`.
* CLI flag `--v3-2-canonicalize-semantic-fails` exists.
* Fixed hold7 scope guard exists for the seven bounded sample IDs.
* The dry-run command is fixed and must be executed exactly once.
* The input TSV is the fixed hold7 file: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`.
* The output path is the bounded dry-run output file: `results_v3/final_min030_stage_result/v3_2_hold7_bounded_canonicalization_dry_run_output.md`.

## 3. Authorized Command

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_bounded_canonicalization_dry_run_output.md --dry-run --v3-2-canonicalize-semantic-fails
```

## 4. Expected Checks

Expected dry-run checks:

* output metadata reports `dry_run：是`.
* sample count is 7.
* input TSV path matches the fixed hold7 TSV.
* output path matches the authorized dry-run output path.
* metadata reports `v3_2_canonicalize_semantic_fails：是`.
* no API-generated answers are created.
* canonicalization is not falsely reported as an actual rewrite when dry-run has no model answer.
* audit fields are present or safely defaulted.
* evidence ID checks run structurally without evidence ID mutation.
* no malformed IDs or blocked prompt IDs are introduced by the dry-run.
* no historical API output, full hold, frozen30, baseline, no-retrieval, or structured-path output is overwritten.

## 5. Stop Conditions

Stop conditions:

* command attempts a non-dry-run path.
* command calls API or produces API-like model output.
* command writes outside the authorized dry-run output path.
* sample count is not 7.
* output metadata does not report `dry_run：是`.
* output metadata does not report the canonicalization flag as enabled.
* output suggests full hold, frozen30, baseline, no-retrieval, or structured-path execution.
* output indicates evidence ID mutation, malformed IDs, blocked IDs in prompt, or fake rewrite success.
