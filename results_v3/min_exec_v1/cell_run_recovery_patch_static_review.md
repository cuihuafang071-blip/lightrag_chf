# Cell-run Recovery Patch Static Review

## 1. Non-execution Confirmation

This review is static only.

No command was run in this review. No code was modified. No `minimal_execution_v1.py` execution, runner execution, API call, dry-run, stability-run, 3-run, manual scoring, new evaluation score generation, artifact deletion, artifact overwrite, aggregation, or baseline comparison was performed.

No triples, reasoning paths, question TSV files, `.env`, API key, base URL, token, or secret content were read or output.

User-reported prior static checks:

- `python3 -m py_compile minimal_execution_v1.py`: PASS
- `python3 minimal_execution_v1.py --help`: PASS

## 2. CLI Validation Review

The patch adds the following CLI parameters:

```text
--dataset
--path
--output-scope
```

Static review:

- `--dataset` uses `choices=DATASETS`, where `DATASETS = ["hold7", "sanity25"]`.
- `--path` uses `choices=PATHS`, where `PATHS = ["no-retrieval", "structured-path", "evidence-constrained"]`.
- `--output-scope` exists and is parsed as a `Path`.
- If only `--dataset` or only `--path` is provided, `parse_args()` rejects the invocation.
- If cell-run is requested without `--output-scope`, `parse_args()` rejects the invocation.
- If cell-run is requested without `--skip-stability`, `parse_args()` rejects the invocation.

CLI validation assessment: pass.

## 3. Output-scope Isolation Review

The patch rejects an exact output scope equal to:

```text
results_v3/min_exec_v1/
```

Recommended future recovery output:

```text
results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api
```

Isolation assessment:

- exact main output directory is rejected;
- recommended recovery path is under a distinct `cell_runs` scope;
- future recovered `sanity25 | evidence-constrained` output will not overwrite the stale main-directory artifact if the recommended scope is used;
- future recovered output will not overwrite quarantined partial API artifacts if the recommended scope is used.

Residual risk:

- the patch rejects only the exact main output directory. It does not reject every potentially inappropriate sibling or arbitrary path. Human review must ensure the future `--output-scope` is the recommended recovery/cell-run/API directory.

## 4. Cell-run Execution Scope Review

Future candidate command:

```text
python3 minimal_execution_v1.py --dataset sanity25 --path evidence-constrained --output-scope results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api --skip-stability
```

Static scope review:

- `main()` detects both `args.dataset` and `args.path`, then calls `run_cell(...)`.
- `run_cell(...)` calls `run_path(dataset, path, ...)` exactly once.
- For the candidate command, the dataset is `sanity25`.
- For the candidate command, the path is `evidence-constrained`.
- `run_cell(...)` does not iterate through `DATASETS`.
- `run_cell(...)` does not iterate through `PATHS`.
- Therefore it will not traverse `hold7`.
- Therefore it will not run `no-retrieval`.
- Therefore it will not run `structured-path`.
- Therefore it will not run any other path.

Cell-run scope assessment: pass.

## 5. Stability and API Boundary Review

Static review:

- `parse_args()` requires `--skip-stability` for cell-run.
- `run_cell(...)` does not call `run_stability_controller`.
- `run_cell(...)` writes `stability_enabled=false`.
- `run_cell(...)` writes `stability_path=""`.
- No automatic retry was added.
- No automatic aggregation was added.
- No automatic scoring beyond the existing post-run evaluation artifact generation was added.
- No automatic baseline conclusion was added.

Boundary assessment: pass.

Important distinction:

- The future recovery command is an API-run candidate because it does not include `--dry-run`.
- This review does not authorize execution.

## 6. Summary Metadata Review

Future cell-run summary is expected to include:

```json
{
  "run_scope": "cell_run",
  "dataset": "sanity25",
  "path": "evidence-constrained",
  "recovery_from": "failed_partial_api_run",
  "source_failed_run_status": "exit_130",
  "dry_run": false,
  "stability_enabled": false,
  "definition_lock_version": "v3_2",
  "compliance_status_before_execution": "DEFINITION_COMPLIANT",
  "structured_path_mode": "clean_lexical_baseline",
  "structured_lexical_baseline_lock": true,
  "legacy_structured_path_used": false
}
```

Static metadata review:

- `run_scope` is written as `cell_run`.
- `dataset` is written from the selected cell dataset.
- `path` is written from the selected cell path.
- `recovery_from` is written as `failed_partial_api_run`.
- `source_failed_run_status` is written as `exit_130`.
- `dry_run` is written from CLI state and will be `false` for the candidate command.
- `stability_enabled` is written as `false`.
- `definition_lock_version` is written as `v3_2`.
- `compliance_status_before_execution` is written as `DEFINITION_COMPLIANT`.
- `structured_path_mode` defaults to `clean_lexical_baseline`.
- `structured_lexical_baseline_lock` defaults to `true`.
- `legacy_structured_path_used` defaults to `false`.

Summary metadata assessment: pass.

## 7. Risk Review

Residual risks:

- output-scope validation rejects only the exact main directory, so a bad but different output path could still be provided by a user;
- recovered cell-run artifacts still require a separate artifact review;
- recovered artifacts must not be automatically aggregated with partial API artifacts;
- stale dry-run artifacts must remain quarantined and must not be treated as API artifacts;
- API hang or async cleanup errors may still occur during `evidence-constrained`;
- if future recovery fails again, the recovery output scope must be quarantined rather than merged.

These risks do not block static readiness, but they require strict future execution authorization and post-run review.

## 8. Recommended Next Step

```text
user-authorized single-cell recovery API-run only
```

## 9. Readiness Decision

`ready_for_user_authorized_single_cell_recovery_api_run_only`
