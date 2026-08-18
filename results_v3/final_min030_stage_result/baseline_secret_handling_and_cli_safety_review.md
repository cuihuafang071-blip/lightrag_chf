# Baseline Secret-handling and CLI Safety Review

## 1. Phase and Scope

Current phase: `baseline secret-handling and CLI safety review only`.

This file performs a static review of runner CLI options and secret-handling risks before any bounded baseline comparison execution.

This is not baseline execution, not API execution, not dry-run, not manual scoring, not code modification, not source data modification, and not a runner invocation.

This document only inspects allowed files read-only and decides whether a minimal CLI safety patch plan is needed.

## 2. Files Inspected

Read-only files inspected:

- `results_v3/final_min030_stage_result/bounded_baseline_comparison_instruction.md`
- `results_v3/final_min030_stage_result/baseline_execution_readiness_check.md`
- `run_no_retrieval_tests_v3.py`
- `run_structured_path_tests_v3.py`
- `run_evidence_constrained_path_tests_v3.py`

Files not read:

- `.env`
- API key files
- base_url files
- token files
- secret files
- any credential-bearing file

No API key, base_url, token, secret, or `.env` content was read or output.

## 3. Runner CLI Verification

### A. `run_no_retrieval_tests_v3.py`

CLI findings:

- `--task`: present.
- `--input`: present.
- `--output`: present.
- `--skip-dotenv`: not present.
- `--dry-run`: present.

Secret-handling findings:

- non-dry-run branch calls `load_dotenv()`.
- non-dry-run branch then calls `require_env()`.
- API client construction depends on environment variables including model, API key, and base URL via `os.getenv(...)`.

Conclusion:

- CLI matches the bounded instruction for input/output/task.
- Secret-handling is blocked under strict no-`.env` policy because there is no `--skip-dotenv` escape hatch.

### B. `run_structured_path_tests_v3.py`

CLI findings:

- `--questions`: present.
- `--triples`: present.
- `--paths`: present.
- `--output`: present.
- `--top-k-triples`: present.
- `--top-k-paths`: present.
- `--skip-dotenv`: not present.
- `--dry-run`: present.

Secret-handling findings:

- non-dry-run branch calls `load_dotenv()`.
- non-dry-run branch then calls `require_env()`.
- API client construction depends on environment variables including model, API key, and base URL via `os.getenv(...)`.

Conclusion:

- CLI matches the bounded instruction for questions/triples/paths/output/top-k options.
- Secret-handling is blocked under strict no-`.env` policy because there is no `--skip-dotenv` escape hatch.

### C. `run_evidence_constrained_path_tests_v3.py`

CLI findings:

- `--questions`: present.
- `--triples`: present.
- `--paths`: present.
- `--output`: present.
- `--top-k-triples`: present.
- `--top-k-paths`: present.
- `--v3-4-use-conservative-skeleton-template`: present.
- `--skip-dotenv`: present.
- `--dry-run`: present.

Secret-handling findings:

- non-dry-run branch checks `if not args.skip_dotenv` before calling `load_dotenv()`.
- `--skip-dotenv` can skip `load_dotenv()`.
- runner still calls `require_env()` after the optional dotenv load, so required environment variables must already be present through a non-secret-printing mechanism.

Conclusion:

- CLI matches the bounded instruction.
- Secret-handling is compatible with strict no-`.env` policy when `--skip-dotenv` is used, assuming required environment variables are already available without reading `.env`.

## 4. Secret-handling Risk Analysis

Runners that automatically call `load_dotenv()` in non-dry-run:

- `run_no_retrieval_tests_v3.py`
- `run_structured_path_tests_v3.py`

Runner that has `--skip-dotenv`:

- `run_evidence_constrained_path_tests_v3.py`

Runners without `--skip-dotenv`:

- `run_no_retrieval_tests_v3.py`
- `run_structured_path_tests_v3.py`

Current six baseline command risk:

- no-retrieval regular 30q: blocked under strict no-`.env` policy.
- structured path regular 30q: blocked under strict no-`.env` policy.
- evidence-constrained regular 30q: not blocked by dotenv if `--skip-dotenv` is used.
- no-retrieval hold7: blocked under strict no-`.env` policy.
- structured path hold7: blocked under strict no-`.env` policy.
- evidence-constrained hold7: not blocked by dotenv if `--skip-dotenv` is used.

Can the six-command baseline comparison be directly executed under strict no-`.env` policy?

No.

Reason:

- four of six commands rely on runners that call `load_dotenv()` in non-dry-run and lack `--skip-dotenv`;
- executing only the evidence-constrained commands would not be a fair three-path baseline comparison;
- user authorization for baseline execution has not been given;
- this phase does not permit execution anyway.

## 5. Command Template Safety Review

| Command template | CLI parameters match | output path unique | source modification risk | secret-handling risk | execution status |
|---|---|---:|---|---|---|
| no-retrieval regular 30q | yes | yes | no | blocked | not executed |
| structured path regular 30q | yes | yes | no | blocked | not executed |
| evidence-constrained regular 30q | yes | yes | no | none if `--skip-dotenv` and env is pre-provided | not executed |
| no-retrieval hold7 | yes | yes | no | blocked | not executed |
| structured path hold7 | yes | yes | no | blocked | not executed |
| evidence-constrained hold7 | yes | yes | no | none if `--skip-dotenv` and env is pre-provided | not executed |

Notes:

- "output path unique" means the instruction template uses distinct output filenames. Actual future execution must still check that those files do not already exist.
- "none if `--skip-dotenv` and env is pre-provided" does not authorize API execution; it only means the runner has a CLI mechanism to avoid reading `.env`.

## 6. Blocking Issues

Blocking issue 1:

- `run_no_retrieval_tests_v3.py` has no `--skip-dotenv` flag.
- Its non-dry-run branch calls `load_dotenv()`.
- Under strict no-`.env` policy, the no-retrieval regular 30q and hold7 baseline commands are blocked.

Blocking issue 2:

- `run_structured_path_tests_v3.py` has no `--skip-dotenv` flag.
- Its non-dry-run branch calls `load_dotenv()`.
- Under strict no-`.env` policy, the structured path regular 30q and hold7 baseline commands are blocked.

Blocking issue 3:

- A fair three-path baseline comparison cannot proceed with only evidence-constrained commands.
- Evidence-constrained-only execution would not support the planned baseline comparison.

These are execution-blocking issues, not code changes in this phase.

## 7. Route Options

### Option A: `minimal_cli_safety_patch_planning`

Scope:

- plan a minimal CLI safety patch for `run_no_retrieval_tests_v3.py`;
- plan a minimal CLI safety patch for `run_structured_path_tests_v3.py`;
- add `--skip-dotenv`;
- guard `load_dotenv()` with `if not args.skip_dotenv`;
- do not directly modify code in this phase;
- do not execute any runner.

Assessment:

- recommended.
- It preserves the strict no-`.env` policy while enabling future fair three-path execution planning.

### Option B: `user_explicitly_allows_dotenv_loading_for_baseline_execution`

Scope:

- possible only if the user explicitly allows runners to read `.env` while still not outputting secrets.

Assessment:

- not selected by default.
- Current task explicitly prohibits reading `.env`, API key, base_url, token, or secret.

### Option C: `evidence-constrained-only execution`

Scope:

- execute only evidence-constrained commands that already support `--skip-dotenv`.

Assessment:

- not recommended.
- It would not be a fair baseline comparison because no-retrieval and structured path would be omitted.
- It cannot support baseline comparison claims.

## 8. Recommended Route

recommended_route: `recommend_minimal_cli_safety_patch_planning_only`

Rationale:

- no-retrieval and structured path runners lack `--skip-dotenv`;
- both call `load_dotenv()` in non-dry-run;
- four of six planned baseline commands are blocked under strict no-`.env` policy;
- a fair three-path baseline comparison requires all three paths;
- the next safe step is a planning-only minimal CLI safety patch plan, not baseline execution.

## 9. Conditional Patch Plan Status

`baseline_minimal_cli_safety_patch_plan.md` was created.

Reason:

- the safety review confirms blocking secret-handling risk in `run_no_retrieval_tests_v3.py` and `run_structured_path_tests_v3.py`;
- both need a planned `--skip-dotenv` escape hatch before strict no-`.env` baseline execution can be considered;
- this task permits conditional creation of the patch plan but does not permit implementation.

## 10. Explicit Non-claims

This review does not support the following claims:

- baseline execution ready;
- baseline superiority proven;
- hold7 passed;
- v3.4 stable;
- semantic-boundary solved;
- manual scoring allowed;
- full hold/frozen30 allowed;
- `.env` safe without review;
- evidence-constrained-only execution is a fair baseline comparison.

## 11. Readiness Decision

readiness_decision: ready_for_minimal_cli_safety_patch_planning_only
