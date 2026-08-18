# min_exec_v1 Controlled API-run Plan

## 1. Current Readiness Basis

The v3.2 definition lock is complete.

Current readiness basis:

- structured-path clean lexical baseline has passed static compliance review;
- legacy structured-path remains contaminated and must not be used as the clean baseline;
- `minimal_execution_v1.py` wiring has passed static review and defaults to the clean structured baseline;
- controlled dry-run completed with exit status 0 using:

```text
python3 minimal_execution_v1.py --dry-run --skip-dotenv --skip-stability
```

- dry-run summary recorded:
  - `dry_run=true`
  - `structured_path_mode=clean_lexical_baseline`
  - `structured_lexical_baseline_lock=true`
  - `legacy_structured_path_used=false`
  - `definition_lock_version=v3_2`
  - `compliance_status_before_execution=DEFINITION_COMPLIANT`
  - `stability_path=""`
- dry-run artifact review decision was `ready_for_min_exec_api_run_planning_only`.

Current stage allows API-run planning only. It does not authorize API execution, running `minimal_execution_v1.py`, running any runner, dry-run rerun, stability-run, 3-run, manual scoring, new evaluation score generation, protected data modification, or baseline conclusion interpretation.

## 2. API-run Purpose

A future authorized API-run would be used only to obtain real model outputs for the three locked paths over `hold7` and `sanity25`.

Intended downstream use:

- artifact review;
- automated audit preparation;
- evidence-ID and semantic-boundary inspection;
- later human review planning.

The API-run is not manual scoring.

The API-run is not a baseline comparison conclusion.

The API-run does not mean v3.2 is stable.

The API-run outputs cannot be directly written as paper conclusions.

## 3. Proposed API-run Command

Proposed command only. Do not execute without explicit user authorization:

```text
python3 minimal_execution_v1.py --skip-stability
```

Rationale:

- omitting `--dry-run` allows real model calls in the future authorized run;
- omitting `--skip-dotenv` allows the script to use its existing environment-loading mechanism, but no credential, endpoint, token, or secret value may be printed or copied into reports;
- `--skip-stability` must remain present to prevent entering the 3-run stability controller;
- this command requires a separate explicit user authorization before execution.

This plan does not authorize running the command.

## 4. Pre-execution Checklist

Before any future API-run authorization, confirm:

- current `compliance_report.json` still records `final_decision=DEFINITION_COMPLIANT`;
- structured-path clean mode remains detected and isolation-ready;
- `minimal_execution_v1.py` still defaults to `structured_lexical_baseline_lock=true`;
- dry-run summary has already proven clean structured wiring;
- protected data has no diff;
- pre-existing runner source diffs are recorded and will not be conflated with API-run outputs;
- stability is not run;
- manual scoring is not performed;
- legacy structured-path remains excluded from the clean baseline default;
- API-run outputs will be reviewed as artifacts before any scoring or interpretation step.

## 5. Expected Outputs

A future authorized API-run may generate or overwrite min_exec_v1 artifacts under:

```text
results_v3/min_exec_v1/
```

Expected top-level output:

- `results_v3/min_exec_v1/summary.json`

Expected dataset and path artifacts:

- `hold7` × `no-retrieval` evaluation/taxonomy/protocol artifacts
- `hold7` × `structured-path` evaluation/taxonomy/protocol artifacts
- `hold7` × `evidence-constrained` evaluation/taxonomy/protocol artifacts
- `sanity25` × `no-retrieval` evaluation/taxonomy/protocol artifacts
- `sanity25` × `structured-path` evaluation/taxonomy/protocol artifacts
- `sanity25` × `evidence-constrained` evaluation/taxonomy/protocol artifacts

These would be API-run artifacts only. They are not automatically paper results, not manual scores, and not baseline comparison conclusions.

## 6. Stop Conditions

If a future authorized API-run shows any of the following, stop immediately:

- stability controller is triggered;
- `structured_lexical_baseline_lock` is not `true`;
- `legacy_structured_path_used` is not `false`;
- any credential, endpoint, token, or secret content is read into output or printed;
- protected data is modified;
- output is written into historical official result directories instead of the planned min_exec_v1 scope;
- API error causes partial dataset or path outputs to be missing;
- no-retrieval shows evidence-ID or KG-derived contamination;
- structured-path shows evidence-ID or KG metadata contamination inconsistent with clean lexical baseline;
- evidence-constrained shows invalid evidence IDs;
- evidence-constrained shows obvious actionization leakage or semantic overreach.

## 7. Post API-run Review Checklist

After a future authorized API-run, review before any scoring or interpretation:

- process exit status;
- generated file list;
- `summary.json` metadata;
- sample count for each dataset × path;
- whether any credential, endpoint, token, or secret content leaked;
- whether protected data has a diff;
- whether any stability output was generated;
- whether structured clean baseline remained active;
- evidence ID hallucination and invalid-ID behavior;
- actionization and semantic-overreach failures;
- whether artifacts are ready for artifact review only, not direct manual scoring.

## 8. Non-goals

This plan does not authorize:

- manual scoring;
- 3-run stability;
- full hold execution;
- frozen30 execution;
- no-retrieval expansion;
- structured-path expansion;
- paper conclusions;
- v3.2 stable claim;
- empirical validation claim;
- baseline comparison conclusion.

## 9. Readiness Decision

`ready_for_user_authorized_min_exec_v1_api_run_only`
