# min_exec_v1 Bounded API Recovery Plan

## 1. Current Blocked State

The failed partial API-run has been quarantined.

Current blocked state:

- full min_exec_v1 API-run is not complete;
- `summary.json` is stale because it still belongs to the previous dry-run state and records `dry_run=true`;
- `sanity25 | evidence-constrained` is stale because the existing artifact is prior dry-run output, not completed API output;
- partial API artifacts must not be treated as a complete baseline;
- stale dry-run artifacts must not be treated as API artifacts;
- current stage allows recovery planning only.

Quarantined partial API artifacts:

- `hold7 | no-retrieval`: `7/7`
- `hold7 | structured-path`: `7/7`
- `hold7 | evidence-constrained`: `7/7`
- `sanity25 | no-retrieval`: `25/25`
- `sanity25 | structured-path`: `25/25`

Missing valid API artifact:

- `sanity25 | evidence-constrained`

## 2. Recovery Goal

The recovery goal is limited to one of the following:

- obtain a valid `sanity25 | evidence-constrained` API artifact;
- or establish a safer split cell-run recovery mechanism.

This recovery plan does not authorize:

- scoring;
- comparison;
- paper conclusion;
- stability-run;
- empirical validation claim;
- v3.2 stable claim.

## 3. Option Comparison

### Option A: single missing-cell recovery

Description:

- recover only `sanity25 | evidence-constrained`;
- use a separate output directory or strong provenance metadata;
- keep existing quarantined partial API artifacts separate from stale dry-run artifacts.

Risks:

- stale dry-run artifact could be accidentally mixed with recovered API output;
- requires strong metadata proving the cell is API-run output, not dry-run output;
- requires an output scope that does not overwrite the original stale artifact;
- still vulnerable to the same evidence-constrained hang or async cleanup issue.

Assessment:

- efficient and targeted;
- acceptable only with strict output isolation and provenance fields.

### Option B: full fresh API-run into new output directory

Description:

- rerun the full `hold7 + sanity25` × three-path matrix into a new output directory;
- avoid reusing or overwriting the failed main `results_v3/min_exec_v1/` artifacts.

Risks:

- highest API cost;
- longest runtime;
- large failure blast radius if the run hangs again;
- repeats already completed partial cells;
- still requires output-root changes and static review before any execution.

Assessment:

- clean provenance if completed successfully;
- not suitable as the immediate recovery strategy because it increases cost and failure exposure.

### Option C: split dataset × path cell-run recovery

Description:

- run one dataset × path cell at a time;
- prioritize the missing `sanity25 | evidence-constrained` cell;
- record cell-level provenance and completion metadata;
- aggregate only after manual artifact review.

Risks:

- requires minimal orchestration/CLI support or a dedicated wrapper;
- future aggregation must prevent mixing stale dry-run, partial API-run, and recovered API-run artifacts;
- each cell-run still requires separate explicit user authorization;
- static review is required before any recovery execution.

Assessment:

- smallest failure blast radius;
- best provenance control;
- best fit for recovering the missing cell without contaminating existing artifacts.

## 4. Recommended Strategy

Recommended strategy: Option C, split dataset × path cell-run recovery.

Rationale:

- failure blast radius is minimal;
- the missing `sanity25 | evidence-constrained` cell can be recovered independently;
- each cell can carry explicit provenance metadata;
- stale dry-run artifacts are not mixed into recovered API artifacts;
- partial API artifacts remain quarantined and are not overwritten.

This recommendation is planning only.

Current stage does not implement the recovery mechanism.

The next stage may design a minimal cell-run patch. After that patch, only static review should occur first. Any execution must wait for a separate user-authorized unique command.

## 5. Proposed Future Output Scope

Future recovery output should not write back into the original main directory as if it were a normal full min_exec_v1 run.

Recommended output scope:

```text
results_v3/min_exec_v1/recovery_sanity25_evidence_constrained_api/
```

Alternative output scope:

```text
results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api/
```

Output-scope rules:

- do not overwrite the stale `sanity25 | evidence-constrained` artifact;
- do not overwrite partial API artifacts;
- output directory name must explicitly mark `recovery`, `cell-run`, and `API`;
- recovered output must be manually reviewed before any aggregation.

## 6. Minimal Future Code Change Needed

Planning only. Do not implement in this stage.

A future minimal patch may add the following controls to `minimal_execution_v1.py`:

```text
--dataset sanity25
--path evidence-constrained
--output-scope results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api
```

Future recovery execution must also force:

```text
--skip-stability
```

Future cell-run summary metadata should record:

```json
{
  "run_scope": "cell_run",
  "dataset": "sanity25",
  "path": "evidence-constrained",
  "recovery_from": "failed_partial_api_run",
  "source_failed_run_status": "exit_130",
  "dry_run": false,
  "stability_enabled": false
}
```

Additional metadata should preserve the existing definition-lock fields:

```json
{
  "definition_lock_version": "v3_2",
  "compliance_status_before_execution": "DEFINITION_COMPLIANT"
}
```

## 7. Stop Conditions for Future Recovery

Future recovery execution must stop if any of the following occurs:

- output writes into the original main directory and overwrites stale artifacts;
- stability is triggered;
- dataset is not `sanity25`;
- path is not `evidence-constrained`;
- API output is missing;
- secret leak is detected;
- protected data diff appears;
- invalid evidence IDs appear in large volume;
- obvious actionization leakage appears;
- async cleanup error causes incomplete output.

## 8. Non-goals

This plan does not authorize:

- direct in-place rerun;
- full hold;
- frozen30;
- manual scoring;
- baseline conclusion;
- stability;
- paper conclusion;
- empirical validation claim;
- v3.2 stable claim.

## 9. Next Step

```text
minimal cell-run recovery patch instruction only
```

## 10. Readiness Decision

`ready_for_minimal_cell_run_recovery_patch_instruction_only`
