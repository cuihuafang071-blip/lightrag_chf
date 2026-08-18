# min_exec_v1 Bounded Taxonomy Explicit Per-record Emission Revision and Static Inspection Note

## 1. Current stage

Current stage:

```text
bounded_taxonomy_explicit_per_record_emission_revision_and_static_inspection
```

Main model remains frozen for future execution:

```text
Qwen/Qwen2.5-14B-Instruct
```

This stage revised the per-record taxonomy artifact emission implementation to remove hidden module-local staging. Static inspection only was performed. No Python/import/compile/test, dry-run/API/rerun, stability/manual scoring/baseline/full/frozen execution, or historical artifact overwrite was performed.

## 2. Actual-code review blocker

The previous schema direction was correct:

```text
one runner result -> one SemanticBoundaryTaxonomyRecord
clean rows are not BoundaryFailure
failure rows preserve BoundaryFailure details
```

The implementation blocker was:

```text
_PENDING_TAXONOMY_RECORDS
```

That module-local hidden staging made writer output depend on classifier side effects rather than explicit writer input.

## 3. Hidden-state contamination risk

Risk removed:

```text
cross-cell stale taxonomy records
duplicate writer output after repeated classification
writer output depending on unseen module state
path_name patched onto staged records after classification
```

The revision deletes:

```text
_PENDING_TAXONOMY_RECORDS
append to pending records
writer pending-record priority branch
pending clear logic
```

No replacement module-global, context-global, thread-local, or hidden cache was added.

## 4. Frozen explicit emission contract

Preserved classifier contract:

```text
classify_runner_result(result) -> list[BoundaryFailure]
```

New explicit emission contract:

```text
classify_runner_results_with_records(results, path_name)
-> (taxonomy_records, taxonomy_failures)
```

`taxonomy_records`:

```text
list[SemanticBoundaryTaxonomyRecord]
one record per input result
same order as input results
```

`taxonomy_failures`:

```text
flat list[BoundaryFailure]
used by protocol semantic_boundary_failures
```

## 5. New classification/emission flow

Flow:

```text
for result in results:
    sample_failures = classify_runner_result(result)
    taxonomy_records.append(build_taxonomy_record(result, sample_failures, path_name))
    taxonomy_failures.extend(sample_failures)
return taxonomy_records, taxonomy_failures
```

Clean result row:

```text
taxonomy_status = clean_no_failure
failure_count = 0
failures = []
blocking = false
```

Failure result row:

```text
taxonomy_status = failure_detected
failure_count = len(sample_failures)
failures = sample_failures
blocking = true
```

## 6. Caller revisions

`minimal_execution_v1.write_path_outputs(...)` now explicitly obtains:

```text
taxonomy_records, taxonomy_failures = classify_runner_results_with_records(
    results,
    path_name=f"{dataset}_{path}",
)
```

It writes:

```text
write_taxonomy_results(taxonomy_records, ...)
write_protocol_log(..., taxonomy_failures=taxonomy_failures, ...)
```

`run_evidence_constrained_path_tests_v3.write_validation_layer_outputs(...)` uses the same explicit flow:

```text
taxonomy_records, taxonomy_failures = classify_runner_results_with_records(
    results,
    path_name="evidence-constrained",
)
```

## 7. Protocol compatibility

`experimental_protocol_v1.py` was not modified.

Reason:

```text
protocol semantic_boundary_failures remains a per-sample flat BoundaryFailure detail list
```

The protocol still groups by:

```text
failure.sample_id
```

and serializes failure details with:

```text
asdict(failure)
```

Because the protocol receives `taxonomy_failures`, not `taxonomy_records`, no serialization compatibility blocker exists.

## 8. Writer contract

`write_taxonomy_results(...)` now accepts only explicit records:

```text
write_taxonomy_results(records: list[SemanticBoundaryTaxonomyRecord], ...)
```

Writer behavior:

```text
output rows are exactly the explicit records supplied
empty records -> 0 rows
no side effects
no hidden staging
no path_name retrofitting onto stale records
```

`path_name` is set when records are constructed by `classify_runner_results_with_records(...)`.

## 9. Files modified

Modified code files:

```text
semantic_boundary_taxonomy.py
minimal_execution_v1.py
run_evidence_constrained_path_tests_v3.py
```

Not modified:

```text
experimental_protocol_v1.py
evaluation_engine_v1.py
```

Created note file:

```text
results_v3/min_exec_v1/min_exec_v1_bounded_taxonomy_explicit_per_record_emission_revision_and_static_inspection_note.md
```

## 10. Static inspection findings

Static inspection result:

```text
pass_static_inspection_for_explicit_per_record_taxonomy_emission_revision
```

Checklist:

1. No hidden taxonomy state. Confirmed.
2. One input result -> one explicit taxonomy record. Confirmed.
3. Input/result order preserved by single ordered loop. Confirmed.
4. Duplicate classifier invocation cannot duplicate writer output unless duplicate results are explicitly included in input to `classify_runner_results_with_records(...)`. Confirmed.
5. Writer only uses explicit records argument. Confirmed.
6. No stale cross-cell contamination from taxonomy staging. Confirmed.
7. `path_name` is explicit at record construction. Confirmed.
8. Clean/failure schema preserved. Confirmed.
9. Multiple failures preserved inside `failures`. Confirmed.
10. Protocol still receives flat `BoundaryFailure`. Confirmed.
11. Citation/evidence failure coexistence preserved. Confirmed.
12. Detector logic unchanged. Confirmed.
13. Citation adapter unchanged. Confirmed.
14. Prompt/retrieval/gate unchanged. Confirmed.
15. Historical artifacts untouched. Confirmed.
16. No execution performed. Confirmed.

## 11. Remaining risks

No Python/import/compile/test/dry-run/API was performed by instruction.

The next validation must be a new bounded sanity25 evidence-constrained dry-run v4 scope that verifies:

```text
protocol = 25
scores = 25
taxonomy = 25
prompt leakage = 0/25 remains true
```

## 12. Execution performed

Execution performed:

```text
no
```

No Python/import/compile/test, dry-run/API/rerun, stability/manual scoring/baseline/full/frozen execution was performed.

## 13. Readiness decision

```text
ready_for_sanity25_explicit_per_record_taxonomy_dry_run_v4_only
```

