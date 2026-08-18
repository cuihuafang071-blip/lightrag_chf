# minimal_execution_v1 Clean Structured Wiring Patch Note

## 1. modified files

- `minimal_execution_v1.py`

## 2. created files

- `results_v3/min_exec_v1/minimal_execution_clean_structured_wiring_patch_note.md`

## 3. code modified

yes

## 4. experiment/API/dry-run/stability/manual scoring performed

no

No experiment, API call, dry-run, stability-run, runner execution, baseline comparison execution, or manual scoring was performed.

## 5. protected data modified

no

No triples, reasoning paths, or question TSV files were modified.

## 6. minimal_execution_v1 run

no

`minimal_execution_v1.py` was not executed.

## 7. structured-path explicitly wired to clean mode

yes

`minimal_execution_v1.py` now passes `structured_lexical_baseline_lock=use_clean_structured_baseline` when `path == "structured-path"`.

`use_clean_structured_baseline` defaults to `True`, so future min_exec_v1 orchestration defaults to the clean lexical structured baseline branch.

## 8. legacy structured-path used by min_exec_v1 default

no

The default orchestration value is:

```python
use_clean_structured_baseline: bool = True
```

Legacy structured-path is therefore not used by the min_exec_v1 default path.

## 9. summary metadata added

yes

Future `summary.json` output will include:

```json
{
  "structured_path_mode": "clean_lexical_baseline",
  "structured_lexical_baseline_lock": true,
  "legacy_structured_path_used": false,
  "definition_lock_version": "v3_2",
  "compliance_status_before_execution": "DEFINITION_COMPLIANT"
}
```

## 10. py_compile result

PASS

Allowed static command run:

```text
python3 -m py_compile minimal_execution_v1.py run_structured_path_tests_v3.py
```

## 11. compliance checker result, if checker was run

not run

`v3_2_definition_compliance_checker.py` was not modified in this patch, so the checker was not rerun.

Previous static compliance status remains the pre-wiring basis:

```json
{
  "structured_path.clean_mode_detected": true,
  "structured_path.clean_mode_isolation_ready": true,
  "structured_path.legacy_mode_contaminated": true,
  "global_status": "PASS",
  "final_decision": "DEFINITION_COMPLIANT"
}
```

## 12. readiness decision

`ready_for_minimal_execution_static_review`
