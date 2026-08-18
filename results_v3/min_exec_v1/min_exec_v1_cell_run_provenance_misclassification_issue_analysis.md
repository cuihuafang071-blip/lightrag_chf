# min_exec_v1 Cell-run Provenance Misclassification Issue Analysis

## 1. Current stage and non-goals

Current stage:

```text
cell_run_provenance_misclassification_issue_analysis_only
```

This document analyzes why a fresh bounded dry-run cell was marked as a failed partial API-run recovery artifact.

It does not modify code, run Python/import/compile/test, execute runner/dry-run/API, run sanity25, run stability/manual scoring/baseline/full/frozen/benchmark, modify citation constraint, modify validation adapter, modify semantic detector, modify prompt/retrieval, overwrite or delete v1/v2 artifacts, or claim citation validation/stability/method superiority.

The current blocking issue is provenance only:

```text
fresh bounded dry-run cell
-> recovery_from = failed_partial_api_run
-> source_failed_run_status = exit_130
-> note = Cell-run recovery artifact
```

Do not proceed to sanity25 dry-run or API until this provenance issue is fixed.

## 2. Observed fresh cell-run facts

Requested artifact path in the prompt:

```text
results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v2/summary.json
```

was not present in the workspace at analysis time.

Observed available fresh bounded dry-run artifact:

```text
results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v1/summary.json
```

Its summary records:

```json
{
  "run_scope": "cell_run",
  "dataset": "hold7",
  "path": "evidence-constrained",
  "recovery_from": "failed_partial_api_run",
  "source_failed_run_status": "exit_130",
  "dry_run": true,
  "stability_enabled": false,
  "note": "Cell-run recovery artifact. No stability or aggregation performed."
}
```

This is internally contradictory:

- `dataset = hold7`;
- `path = evidence-constrained`;
- `dry_run = true`;
- current stage intent was fresh bounded citation/adapter dry-run;
- recovery fields identify a failed partial API run and `exit_130`.

Additional artifact inconsistency observed:

- the available v1 summary's `outputs` values point to a `citation_adapter_dry_run_hold7_evidence_constrained_v2` scope;
- the actual files were present under the v1 directory.

This reinforces the need for explicit run ID/output-scope provenance, but the confirmed root cause for the recovery labels is in `minimal_execution_v1.py`.

## 3. Confirmed citation/adapter structural results

The provenance issue must not be misclassified as citation constraint or validation adapter failure.

Observed structural result for the fresh hold7 bounded dry-run:

```text
7/7 citation_constraint_version = local_alias_canonical_v1
7/7 citation status = not_evaluated_dry_run
7/7 citation blocking = false
0 alias-map construction errors
0 prompt global-ID leakage
7/7 validation_adapter_version = citation_validation_adapter_v1
7/7 evaluation text surface = raw_alias_answer
7/7 evidence surface = canonical_citations
```

Interpretation:

```text
citation constraint + validation adapter structural wiring passed for the bounded dry-run cell
```

This does not validate model citation behavior, because dry-run placeholders are not model answers and API was not executed.

## 4. Provenance mismatch

Mismatch:

```text
execution intent = fresh bounded dry-run cell
summary provenance = failed partial API-run recovery
```

The summary fields imply that every cell-run is a recovery artifact. That is false.

`run_scope = cell_run` should mean only:

```text
one dataset/path cell was executed
```

It should not imply:

```text
this cell was executed to recover a failed full run
```

The current summary conflates execution granularity with recovery intent.

## 5. Exact code origin

Exact code origin is in `minimal_execution_v1.py`.

Constants:

```python
RECOVERY_FROM = "failed_partial_api_run"
SOURCE_FAILED_RUN_STATUS = "exit_130"
```

Function:

```python
run_cell(...)
```

The `summary` dict in `run_cell(...)` unconditionally writes:

```python
"run_scope": "cell_run",
"dataset": dataset,
"path": path,
"outputs": {dataset: {path: cell_outputs}},
"recovery_from": RECOVERY_FROM,
"source_failed_run_status": SOURCE_FAILED_RUN_STATUS,
"dry_run": dry_run,
...
"note": "Cell-run recovery artifact. No stability or aggregation performed.",
```

Therefore:

```text
all cell-runs are currently marked as failed_partial_api_run recovery artifacts
```

because there is no execution-intent parameter, no provenance enum, and no branch that distinguishes fresh cell-run from recovery cell-run.

## 6. Fresh cell vs recovery cell semantics

The system needs to distinguish at least four cases.

### Fresh bounded cell-run

Meaning:

```text
intentional one-cell execution for bounded structural or scoped validation
```

Example:

```text
hold7 | evidence-constrained | dry_run=true | citation adapter structural check
```

Expected provenance:

```text
run_scope = cell_run
cell_run_intent = fresh_bounded_cell
recovery_from = null or absent
source_failed_run_status = null or absent
```

### Failed-run recovery cell

Meaning:

```text
one-cell execution intended to recover a known failed/incomplete full run cell
```

Observed true recovery comparison:

```text
results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api/summary.json
```

records:

```text
dataset = sanity25
path = evidence-constrained
dry_run = false
recovery_from = failed_partial_api_run
source_failed_run_status = exit_130
```

This was a real recovery because the root-cause inventory records a failed full API run:

```text
python3 minimal_execution_v1.py --skip-stability
exit status: 130
failed point: sanity25 | evidence-constrained
```

So `sanity25 | evidence-constrained | dry_run=false` in the recovery scope was linked to a known interrupted full API run.

### Dry-run cell

Meaning:

```text
cell execution with dry_run=true; no model/API answer compliance is evaluated
```

Dry-run is orthogonal to recovery:

- a dry-run can be fresh;
- a dry-run can theoretically be a recovery rehearsal;
- dry-run status should not imply recovery.

### API cell

Meaning:

```text
cell execution with dry_run=false
```

API is also orthogonal to recovery:

- a fresh API cell can be run deliberately;
- a recovery API cell can fill a failed cell;
- API status should not be guessed from dataset/path alone.

## 7. Metadata ownership and intent model

Provenance metadata should be owned by explicit execution intent, not inferred from dataset/path.

Do not infer recovery from:

- `run_scope = cell_run`;
- `dataset = sanity25`;
- `path = evidence-constrained`;
- `dry_run = false`;
- output directory name alone.

Recommended intent model:

```text
cell_run_intent enum:
  fresh_bounded_cell
  failed_run_recovery
  exploratory_cell
  other_explicit_cell
```

Minimum needed now:

```text
fresh_bounded_cell
failed_run_recovery
```

Recommended additional fields:

```text
cell_run_intent
is_recovery
recovery_from
source_failed_run_status
source_failed_run_id
source_failed_cell
provenance_note
```

`recovery_from` and `source_failed_run_status` should be set only when `cell_run_intent == failed_run_recovery`.

For non-recovery cells, prefer:

```text
recovery_from = null
source_failed_run_status = null
```

over empty strings, because `null` is machine-readable and distinguishes "not applicable" from "unknown but string-valued".

Absent fields are also acceptable for backward compatibility, but explicit `null` is clearer for consumers that expect a stable summary schema.

## 8. Option comparison

### Option A: keep current unconditional recovery fields

Pros:

- no code change.

Cons:

- every fresh cell-run is mislabeled as recovery;
- dry-run artifacts can look like failed API recovery artifacts;
- downstream provenance review cannot distinguish structural dry-run from recovery completion;
- blocks clean execution planning.

Decision:

```text
reject
```

### Option B: infer recovery from dataset/path/output directory

Pros:

- small code change.

Cons:

- dataset/path do not encode execution intent;
- a future fresh `sanity25 | evidence-constrained` cell would be mislabeled;
- output directory naming is not a robust provenance contract;
- risks retroactive reinterpretation of historical artifacts.

Decision:

```text
reject
```

### Option C: infer recovery from `dry_run`

Pros:

- can avoid labeling dry-run as API recovery.

Cons:

- API cell is not always recovery;
- dry-run can still be part of a recovery rehearsal;
- does not encode source failed run metadata.

Decision:

```text
insufficient
```

### Option D: explicit cell-run provenance parameter/enum

Pros:

- separates cell granularity from recovery intent;
- supports fresh bounded dry-run, fresh API cell, and failed-run recovery cell;
- prevents dataset/path guessing;
- can preserve previous recovery artifacts without retroactive reinterpretation;
- minimal code surface is `minimal_execution_v1.py`.

Cons:

- requires one bounded CLI/summary change.

Decision:

```text
recommended
```

## 9. Recommended minimal fix

Recommended future fix scope:

```text
minimal_execution_v1.py only
```

No validation/citation/runner changes are needed.

Minimal design:

1. Add explicit CLI argument for cell-run provenance intent:

```text
--cell-run-intent fresh_bounded_cell | failed_run_recovery
```

Default for cell-run should be:

```text
fresh_bounded_cell
```

2. Add optional recovery metadata arguments:

```text
--recovery-from
--source-failed-run-status
```

3. In `run_cell(...)`, accept:

```text
cell_run_intent
recovery_from
source_failed_run_status
```

4. Write recovery metadata conditionally:

```text
if cell_run_intent == failed_run_recovery:
  is_recovery = true
  recovery_from = provided value, default failed_partial_api_run only if explicitly requested
  source_failed_run_status = provided value, default exit_130 only if explicitly requested
  note = Cell-run recovery artifact. No stability or aggregation performed.
else:
  is_recovery = false
  recovery_from = null
  source_failed_run_status = null
  note = Fresh bounded cell-run artifact. No stability or aggregation performed.
```

5. Continue to write:

```text
run_scope = cell_run
dataset
path
dry_run
stability_enabled = false
```

This keeps cell-run summary shape stable while fixing intent semantics.

Exact future code file:

```text
minimal_execution_v1.py
```

Files not needed:

- `run_evidence_constrained_path_tests_v3.py`;
- `evaluation_engine_v1.py`;
- `semantic_boundary_taxonomy.py`;
- `experimental_protocol_v1.py`;
- citation helper/prompt/retrieval/data files.

## 10. Historical artifact policy

Do not overwrite, delete, or rewrite existing artifacts.

Previous true recovery artifact:

```text
results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api/summary.json
```

should remain as historical recovery evidence because it is linked to the known failed full API run at:

```text
sanity25 | evidence-constrained
exit_130
```

The fresh hold7 dry-run artifact should also be preserved as provenance-defective evidence:

```text
results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v1/
```

If a v2 scope exists outside the currently visible workspace state, preserve it too.

Do not retroactively reinterpret historical artifacts. Instead, future corrected runs should use new output scopes, such as:

```text
results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v3
```

or the next available versioned suffix.

## 11. Taxonomy dry-run lexical artifact note

The taxonomy file contains:

```text
7/7 actionization
```

Classification:

```text
dry-run placeholder lexical taxonomy artifact
```

Reason:

- the trigger sentence is the dry-run placeholder text:

```text
无 API 结果，不能得出投喂、换水、剂量、设备或自动控制结论。
```

- this is not a real model answer;
- it must not be treated as true model actionization;
- it must not be used to relax the detector;
- it must not be treated as citation/adapter failure.

The detector should remain unchanged.

## 12. Stop conditions

Stop before sanity25 dry-run or API if:

- fresh cell-run summary still writes `recovery_from = failed_partial_api_run`;
- fresh cell-run summary still writes `source_failed_run_status = exit_130`;
- fresh cell-run note still says `Cell-run recovery artifact`;
- summary lacks explicit fresh vs recovery intent after the fix;
- the fix modifies citation constraint, validation adapter, semantic detector, prompt/retrieval, or data;
- previous recovery artifacts would need to be overwritten;
- dry-run taxonomy placeholder actionization is treated as real model failure;
- provenance issue is misreported as citation/adapter structural failure.

## 13. Next-step decision

Recommended next step:

```text
bounded_cell_run_provenance_fix_plan_only
```

After the provenance fix is implemented and statically inspected:

1. rerun the hold7 fresh bounded dry-run into a new versioned scope, e.g. `citation_adapter_dry_run_hold7_evidence_constrained_v3`;
2. verify the new summary records fresh bounded cell intent and no recovery metadata;
3. only then proceed to the second bounded dry-run for `sanity25 | evidence-constrained`.

Do not proceed directly to sanity25 dry-run from the provenance-defective hold7 artifact, because the current blocker is summary provenance, not citation/adapter wiring.

Do not proceed to API consideration until both bounded evidence-constrained dry-run cells have clean structural wiring and correct provenance.

## 14. Readiness decision

```text
ready_for_bounded_cell_run_provenance_fix_plan_only
```
