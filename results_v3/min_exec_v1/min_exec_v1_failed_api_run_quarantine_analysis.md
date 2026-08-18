# min_exec_v1 Failed API-run Quarantine Analysis

## 1. Failure Status

Command executed:

```text
python3 minimal_execution_v1.py --skip-stability
```

Failure status:

- exit status: `130`
- interrupted during `sanity25 | evidence-constrained`
- repeated async client cleanup errors were observed during the run
- API-run is incomplete
- readiness remains failed/blocked

Current decision state:

```text
api_run_failed_stop_required
```

This failed API-run must not be treated as a completed min_exec_v1 run.

## 2. Artifact Classification

### A. valid partial API-run artifacts

The following artifacts may be treated only as partial API-run artifacts:

- `hold7 | no-retrieval`: `7/7`
- `hold7 | structured-path`: `7/7`
- `hold7 | evidence-constrained`: `7/7`
- `sanity25 | no-retrieval`: `25/25`
- `sanity25 | structured-path`: `25/25`

These are not sufficient for full min_exec_v1 completion, scoring, comparison, or conclusions.

### B. invalid/stale artifacts

The following artifacts are invalid for this API-run completion claim:

- `sanity25 | evidence-constrained`: existing 25-line artifact is stale prior dry-run output, not valid completed API output from the failed API-run.
- `summary.json`: stale prior dry-run summary because it still records `dry_run=true`.

These must not be merged with the partial API artifacts as if they came from the same completed API-run.

### C. unavailable artifacts

The following expected API-run artifacts are unavailable:

- completed API summary for the full run
- completed `sanity25 | evidence-constrained` API output

## 3. Summary.json Risk

`results_v3/min_exec_v1/summary.json` exists, but it is not a valid API-run summary.

Risk basis:

- `summary.json` still records `dry_run=true`;
- therefore it belongs to the previous dry-run state;
- it was not rewritten by the failed API-run;
- it cannot be used as API-run completion evidence.

Any downstream review must treat `summary.json` as stale for the failed API-run context.

## 4. Completeness Assessment

The dataset × path matrix is incomplete.

Incomplete cell:

- `sanity25 | evidence-constrained`

Consequences:

- full min_exec_v1 API-run is not complete;
- no baseline comparison can be performed;
- no manual scoring can start;
- no paper conclusion can be drawn;
- no v3.2 stable or empirical validation claim is supported.

## 5. Async Cleanup Error Note

Repeated async client cleanup errors occurred after or around the interruption.

Interpretation constraints:

- these cleanup errors should not be interpreted as evidence about model output quality;
- they do not validate or invalidate any path behavior;
- they indicate execution/runtime cleanup fragility around async HTTP client lifecycle and interrupted requests;
- bounded recovery planning is required before any retry.

No quality conclusion should be inferred from the cleanup stack traces.

## 6. Safety Check

Recorded safety state:

- stability was not generated;
- manual scoring was not performed;
- protected data was not modified;
- no secret leak was reported;
- `.env` loading was implied by the authorized API command because `--skip-dotenv` was intentionally omitted;
- secrets must not be printed, copied, or included in any report.

This analysis did not run another command and did not inspect or output secrets.

## 7. Quarantine Recommendation

Recommended label:

```text
failed_partial_api_run
```

Quarantine rules:

- do not treat this as a complete API-run;
- do not merge stale dry-run artifacts with partial API artifacts;
- do not use stale `summary.json` as completion evidence;
- do not overwrite or delete files yet;
- do not start scoring;
- do not start baseline comparison;
- do not cite these artifacts as final results.

Future recovery should write to a new timestamped or explicitly named recovery output scope, or use a resume-safe mechanism only after planning.

## 8. Recovery Options

### Option A: resumable API-run mode for only missing `sanity25 | evidence-constrained`

Description:

- add a bounded resume mechanism that targets only the missing cell;
- preserve existing partial API artifacts as quarantined inputs;
- write recovered output to a clearly named recovery scope.

Risks:

- requires code changes and static review before execution;
- could accidentally mix stale dry-run and partial API artifacts if metadata is not strict;
- must avoid turning recovery into manual scoring or baseline interpretation.

Assessment:

- lowest API cost and smallest execution scope;
- safest only if output provenance is explicit and resume metadata is strong.

### Option B: rerun full min_exec_v1 API-run into a fresh output directory after fixing hang/cleanup issue

Description:

- do not rerun in-place;
- create a fresh output directory or timestamped run scope;
- rerun the full hold7 + sanity25 × three-path matrix only after addressing the hang/cleanup risk.

Risks:

- highest API cost;
- repeats completed path calls;
- longer execution window increases failure blast radius;
- requires code/output-root planning and static review.

Assessment:

- cleanest provenance if fully completed;
- not recommended as an immediate direct rerun.

### Option C: split API-run by dataset × path to reduce failure blast radius

Description:

- execute each dataset × path cell separately under explicit output scopes;
- collect artifacts after each bounded cell completes;
- reduce the amount lost when a path hangs.

Risks:

- requires orchestration changes or wrapper planning;
- more operational steps;
- summary aggregation must avoid mixing stale and fresh artifacts;
- each cell still requires explicit authorization before execution.

Assessment:

- best containment model for unstable API/runtime behavior;
- suitable for a controlled recovery design after planning.

Direct in-place rerun is not recommended.

## 9. Recommended Next Step

```text
bounded recovery planning only
```

## 10. Readiness Decision

`ready_for_bounded_api_recovery_planning_only`
