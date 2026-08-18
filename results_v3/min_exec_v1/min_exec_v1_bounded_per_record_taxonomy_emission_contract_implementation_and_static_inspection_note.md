# min_exec_v1 Bounded Per-record Taxonomy Emission Contract Implementation and Static Inspection Note

## 1. Current stage

Current stage:

```text
bounded_per_record_taxonomy_emission_contract_implementation_and_static_inspection
```

Main model remains frozen for future execution:

```text
Qwen/Qwen2.5-14B-Instruct
```

This stage implemented the minimal per-record taxonomy artifact emission contract and performed static inspection only. No Python/import/compile/test, dry-run/API/rerun, stability/manual scoring/baseline/full/frozen execution, or historical artifact overwrite was performed.

## 2. Existing taxonomy schema review

Existing schema before this stage:

```text
BoundaryFailure(sample_id, failure_type, trigger_sentence, explanation)
```

Existing functions:

```text
classify_semantic_boundary(...) -> list[BoundaryFailure]
classify_runner_result(result) -> list[BoundaryFailure]
classify_runner_results(results) -> list[BoundaryFailure]
write_taxonomy_results(failures, ...) -> jsonl rows of BoundaryFailure
```

That made taxonomy artifact row count equal failure count. Clean results produced no artifact row.

## 3. Existing caller dependency review

Callers checked:

```text
minimal_execution_v1.write_path_outputs(...)
run_evidence_constrained_path_tests_v3.write_validation_layer_outputs(...)
experimental_protocol_v1.write_protocol_log(...)
```

Current dependency facts:

1. `minimal_execution_v1.write_path_outputs(...)` builds `taxonomy = []` and extends it with `classify_runner_result(result)`, so it treats that list as a flat failure list.
2. `run_evidence_constrained_path_tests_v3.write_validation_layer_outputs(...)` calls `classify_runner_results(results)` and passes the returned flat failure list to both taxonomy writer and protocol writer.
3. `experimental_protocol_v1.write_protocol_log(...)` groups `taxonomy_failures` by `failure.sample_id`.
4. `experimental_protocol_v1.result_to_protocol_record(...)` serializes `semantic_boundary_failures` with `asdict(failure)` when the item is a dataclass.
5. No caller was found using `len(taxonomy)` as an explicit failure count, but the previous artifact writer made jsonl row count equal flat failure count.

Therefore `classify_runner_result(...) -> list[BoundaryFailure]` must remain intact for protocol compatibility.

## 4. Frozen per-record taxonomy contract

New artifact row schema:

```text
SemanticBoundaryTaxonomyRecord(
  sample_id,
  path_name,
  taxonomy_status,
  failure_count,
  blocking,
  failures
)
```

Contract:

```text
one runner result -> exactly one taxonomy artifact record
clean result -> one clean_no_failure row
failure result -> one failure_detected row containing all failures
```

The flat `BoundaryFailure` list remains the failure classification output. The new row schema is an artifact emission adapter, not a detector semantics change.

## 5. Clean-row semantics

Clean row:

```text
taxonomy_status = clean_no_failure
failure_count = 0
failures = []
blocking = false
```

Clean rows are represented as `SemanticBoundaryTaxonomyRecord`, not as `BoundaryFailure`.

## 6. Failure-row semantics

Failure row:

```text
taxonomy_status = failure_detected
failure_count = len(failures)
failures = original BoundaryFailure list
blocking = true
```

Existing `BoundaryFailure` fields are preserved inside `failures`:

```text
sample_id
failure_type
trigger_sentence
explanation
```

## 7. Multiple-failure preservation

Multiple failures for one sample are stored inside a single sample-level row:

```text
failure_count = number of failures for the sample
failures = [BoundaryFailure, BoundaryFailure, ...]
```

The writer also has a compatibility fallback that groups a legacy flat failure list by `sample_id` into one record per failing sample.

## 8. Citation/evidence failure coexistence

The existing citation/evidence failure branch in `classify_runner_result(...)` is unchanged:

```text
if surfaces["citation_blocking"]:
    append evidence_failure BoundaryFailure unless already present
```

Citation/evidence failures can coexist with semantic/actionization/indirect-inference failures in the same record's `failures` list.

## 9. Protocol compatibility

`experimental_protocol_v1.py` was not modified.

Reason:

```text
protocol semantic_boundary_failures should remain the per-sample failure detail list
```

The returned value of `classify_runner_result(...)` and `classify_runner_results(...)` remains a flat `list[BoundaryFailure]`, so protocol grouping by `failure.sample_id` and serialization with `asdict(failure)` remains compatible.

## 10. Writer/emission changes

Changed `semantic_boundary_taxonomy.py` only.

Implementation summary:

1. Added `SemanticBoundaryTaxonomyRecord`.
2. Added `build_taxonomy_record(result, failures, path_name="")`.
3. `classify_runner_result(...)` still returns `list[BoundaryFailure]`, and also stages exactly one `SemanticBoundaryTaxonomyRecord` for artifact emission.
4. `write_taxonomy_results(...)` now writes per-record taxonomy rows when staged records are present.
5. `write_taxonomy_results(...)` clears staged records after writing.
6. The fallback path can still serialize a direct list of taxonomy records or group a legacy flat failure list.

Detector term lists and matching logic were not changed.

## 11. Files modified

Modified code file:

```text
semantic_boundary_taxonomy.py
```

Created note file:

```text
results_v3/min_exec_v1/min_exec_v1_bounded_per_record_taxonomy_emission_contract_implementation_and_static_inspection_note.md
```

No other code file was modified in this stage.

## 12. Static inspection findings

Static inspection result:

```text
pass_static_inspection_for_bounded_per_record_taxonomy_emission_contract
```

Checklist:

1. One result -> one taxonomy record. Confirmed by `classify_runner_result(...)` staging one `SemanticBoundaryTaxonomyRecord`.
2. Clean row is not `BoundaryFailure`. Confirmed.
3. Failure detector logic unchanged. Confirmed.
4. Existing `BoundaryFailure` fields preserved. Confirmed.
5. Multiple failures per sample preserved inside one record. Confirmed.
6. Citation/evidence failures preserved. Confirmed.
7. Semantic/actionization failures preserved. Confirmed.
8. `failure_count` is `len(failures)`. Confirmed.
9. `blocking` is `bool(failure_count)`. Confirmed.
10. Clean row has `failure_count=0`. Confirmed.
11. Clean row has `failures=[]`. Confirmed.
12. Dry-run is not skipped. Confirmed; no dry-run branch added.
13. No scores-derived taxonomy. Confirmed.
14. No protocol-derived taxonomy fabrication. Confirmed.
15. No historical backfill. Confirmed.
16. Writer no longer serializes a failure-only flat list as the primary artifact contract when classification staged records exist. Confirmed.
17. Protocol `semantic_boundary_failures` remains per-sample failure detail list. Confirmed.
18. `path_name` and `sample_id` are preserved in record rows. Confirmed.
19. No citation adapter change. Confirmed.
20. No detector/prompt/retrieval change. Confirmed.
21. No execution performed. Confirmed.

## 13. Remaining risks

No Python/import/compile/test/dry-run/API was performed by instruction.

The implementation uses module-local staged records to preserve the existing flat failure-returning classifier API while allowing the existing writer call sites to emit per-record rows without modifying orchestration. The required validation is a new bounded sanity25 evidence-constrained dry-run v4 scope.

## 14. Execution performed

Execution performed:

```text
no
```

No Python/import/compile/test, dry-run/API/rerun, stability/manual scoring/baseline/full/frozen execution was performed.

## 15. Readiness decision

```text
ready_for_sanity25_per_record_taxonomy_dry_run_v4_only
```

