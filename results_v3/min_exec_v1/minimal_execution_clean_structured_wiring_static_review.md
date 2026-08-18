# minimal_execution_v1 Clean Structured Wiring Static Review

## 1. Non-execution Confirmation

This review used static file reading only.

No experiment, API call, dry-run, 3-run, stability-run, runner execution, `minimal_execution_v1.py` execution, manual scoring, new evaluation score generation, or baseline comparison execution was performed.

No triples, reasoning paths, question TSV files, or protected data files were modified.

## 2. Wiring Verification

Static review target:

- `minimal_execution_v1.py`
- `run_structured_path_tests_v3.py`
- v3.2 definition lock and existing compliance notes

Findings:

- `use_clean_structured_baseline` defaults to `True` in `run_path(...)`.
- `use_clean_structured_baseline` also defaults to `True` in `run_all(...)`.
- When `path == "structured-path"`, `minimal_execution_v1.py` explicitly calls `run_structured_path(...)` with:

```python
structured_lexical_baseline_lock=use_clean_structured_baseline
```

- Because the orchestration default is `use_clean_structured_baseline=True`, the default structured-path branch is equivalent to passing `structured_lexical_baseline_lock=True`.
- The no-retrieval branch remains:

```python
return run_no_retrieval(dataset, dry_run=dry_run, skip_dotenv=skip_dotenv)
```

- The evidence-constrained branch remains:

```python
return run_evidence_constrained(dataset, dry_run=dry_run, skip_dotenv=skip_dotenv)
```

- No no-retrieval or evidence-constrained wiring change was detected.
- No CLI option was added that would route users into the legacy contaminated structured-path branch.
- No default fallback to legacy structured-path was detected.

Residual note:

- A programmatic caller could still explicitly pass `use_clean_structured_baseline=False`. That is not the default path and is not exposed through the current CLI. If ever used, it should be treated as contaminated legacy observation, not clean baseline comparison.

## 3. Summary Metadata Verification

Future `summary.json` construction now includes the required v3.2 audit fields.

Expected default future summary metadata:

```json
{
  "structured_path_mode": "clean_lexical_baseline",
  "structured_lexical_baseline_lock": true,
  "legacy_structured_path_used": false,
  "definition_lock_version": "v3_2",
  "compliance_status_before_execution": "DEFINITION_COMPLIANT"
}
```

Static verification:

- `STRUCTURED_PATH_MODE = "clean_lexical_baseline"` is defined.
- `DEFINITION_LOCK_VERSION = "v3_2"` is defined.
- `COMPLIANCE_STATUS_BEFORE_EXECUTION = "DEFINITION_COMPLIANT"` is defined.
- `summary["structured_path_mode"]` resolves to `"clean_lexical_baseline"` under the default clean setting.
- `summary["structured_lexical_baseline_lock"]` records the clean-mode boolean.
- `summary["legacy_structured_path_used"]` records the inverse of the clean-mode boolean and is therefore `false` by default.
- `summary["definition_lock_version"]` records `"v3_2"`.
- `summary["compliance_status_before_execution"]` records `"DEFINITION_COMPLIANT"`.

## 4. Execution Risk Review

Static execution-risk checks:

- `--skip-stability` default logic was not changed. `run_all(...)` still defaults to `run_stability=True`, and CLI still passes `run_stability=not args.skip_stability`.
- `DATASETS` remains `["hold7", "sanity25"]`.
- `PATHS` remains `["no-retrieval", "structured-path", "evidence-constrained"]`.
- `OUTPUT_ROOT` remains `Path("results_v3/min_exec_v1")`.
- Evaluation, taxonomy, and protocol calls were not changed.
- No automatic compliance checker invocation was added.
- No automatic runner/API/dry-run trigger was added.
- No new execution path was added beyond the existing orchestration functions.

Current compliance basis from the existing report:

```json
{
  "structured_path.clean_mode_detected": true,
  "structured_path.clean_mode_isolation_ready": true,
  "structured_path.legacy_mode_contaminated": true,
  "global_status": "PASS",
  "final_decision": "DEFINITION_COMPLIANT"
}
```

Interpretation:

- Future default `minimal_execution_v1.py` orchestration is wired to the clean lexical structured baseline.
- Legacy structured-path remains contaminated and must not be treated as clean baseline.
- This static review does not claim baseline comparison or empirical validation.

## 5. Remaining Blockers

Before any execution stage:

- This static review must be manually reviewed.
- A separate explicit authorization is required before entering dry-run planning.
- Dry-run planning is not direct execution.
- Any future dry-run or execution instruction must preserve the v3.2 definition lock and must not silently use legacy structured-path.

## 6. Readiness Decision

`ready_for_min_exec_dry_run_planning_only`
