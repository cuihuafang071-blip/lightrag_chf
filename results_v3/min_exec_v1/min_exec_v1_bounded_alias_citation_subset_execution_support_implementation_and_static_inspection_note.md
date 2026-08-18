# min_exec_v1 Bounded Alias Citation Subset Execution Support Implementation and Static Inspection Note

## 1. Current stage

Current stage:

```text
bounded_alias_citation_subset_execution_support_implementation_and_static_inspection
```

This stage implements fixed sample-ID selection support for min-exec cell-runs and performs static inspection only. No Python/import/compile/test, dry-run, API, rerun, stability, baseline, manual scoring, or historical artifact overwrite was performed.

## 2. Approved fixed subset

Approved subset and order from `results_v3/min_exec_v1/min_exec_v1_bounded_alias_citation_api_validation_plan.md`:

1. `QV3_022`
2. `QV3_003`
3. `QV3_005`
4. `QV3_006`
5. `QV3_014`

The exact CLI representation is:

```text
QV3_022,QV3_003,QV3_005,QV3_006,QV3_014
```

## 3. Previous execution-support blocker

The previous blocker was:

```text
minimal_execution_v1.py cell-run could not strictly pass fixed sample IDs to the evidence-constrained callable.
```

Before this stage, `run_evidence_constrained_path_tests_v3.py` had standalone CLI `--sample-ids`, but the min-exec callable path had no `sample_ids` parameter and `minimal_execution_v1.py` had no cell-run CLI plumbing or pre-write exact-order assertion.

## 4. Frozen selection contract

Implemented contract:

- `--sample-ids` is accepted only by min-exec cell-run mode.
- Fixed sample IDs are currently supported only for `dataset=sanity25` and `path=evidence-constrained`.
- Unsupported dataset/path with sample IDs fails before runner execution.
- Empty sample-ID list fails.
- Duplicate requested sample ID fails.
- Unknown/missing requested sample ID fails.
- Requested order is preserved.
- Executed result IDs must exactly match requested IDs before artifact writers run.
- The writer receives exactly selected results after the pre-write assertion.
- No silent filtering, automatic sorting, deduplication, or sample completion is performed.
- `sample_ids=None` preserves the existing full-dataset behavior.

## 5. Existing standalone selection audit

Pre-implementation standalone behavior:

- `--sample-ids` was parsed as a comma-separated string in `async_main`.
- It stripped and dropped empty components.
- It filtered records by set membership, so output order followed the question file order rather than requested order.
- It checked unknown IDs after filtering.
- It did not explicitly fail duplicate requested IDs.
- The callable path had no corresponding sample-selection support.

Post-implementation standalone behavior:

- `async_main` calls `parse_sample_ids_arg(args.sample_ids)`.
- `async_main` calls `select_records_by_sample_ids(records, sample_ids)`.
- Empty values, duplicate requested IDs, duplicate matching records, and missing IDs fail.
- Selection returns records in requested order.
- Standalone CLI and callable now share the same parsing/selection semantics instead of keeping two divergent implementations.

## 6. Shared helper/design decision

Added shared helpers in `run_evidence_constrained_path_tests_v3.py`:

```text
parse_sample_ids_arg(sample_ids_arg)
select_records_by_sample_ids(records, sample_ids)
```

Design decision:

- `parse_sample_ids_arg` owns CLI string parsing and duplicate/empty argument validation.
- `select_records_by_sample_ids` owns record-level fail-closed selection and is used by both standalone CLI and callable flow.
- The selector repeats duplicate-list validation so direct callable use cannot bypass duplicate fail-closed behavior.
- Selection is order-preserving by constructing `selected_records = [records_by_id[sample_id] for sample_id in sample_ids]`.

## 7. CLI plumbing

`minimal_execution_v1.py` now adds:

```text
--sample-ids
```

Static call flow:

```text
parse_args
-> sample_ids_requested = args.sample_ids is not None
-> require cell-run if --sample-ids is present
-> require dataset=sanity25 and path=evidence-constrained
-> parse_sample_ids_arg(...)
-> pass parsed list into run_cell(...)
```

If `--sample-ids` is provided without cell-run `--dataset`/`--path`, parsing fails. If `--sample-ids` is provided for `hold7`, `no-retrieval`, or `structured-path`, parsing fails before runner execution.

## 8. Callable plumbing

`run_evidence_constrained(...)` now has:

```text
sample_ids: list[str] | None = None
```

`minimal_execution_v1.py` passes `sample_ids` through:

```text
main
-> run_cell(..., sample_ids=args.sample_ids)
-> run_path(..., sample_ids=sample_ids)
-> run_evidence_constrained(..., sample_ids=sample_ids)
```

`run_path` and `run_cell` both guard:

```text
sample_ids is not None
and (dataset != "sanity25" or path != "evidence-constrained")
-> ValueError
```

This preserves the current scope as only the approved sanity25 evidence-constrained subset flow.

## 9. Pre-API filtering

Static call flow inside `run_evidence_constrained(...)`:

```text
read_questions(...)
-> select_records_by_sample_ids(records, sample_ids)
-> read_triples(...)
-> read_paths(...)
-> if not dry_run: load_dotenv/require_env
-> run_records(...)
```

Filtering occurs before environment validation and before `run_records(...)`, which is the model-call boundary. Missing, duplicate, or scope-mismatched sample selection therefore fails before any model API call.

Standalone `async_main` now uses the same order:

```text
parse_sample_ids_arg(...)
-> read_questions(...)
-> select_records_by_sample_ids(...)
-> read_triples/read_paths
-> require_env if needed
-> run_records(...)
```

## 10. Pre-write exact-order assertion

`minimal_execution_v1.py` now computes:

```text
executed_sample_ids = [_result_sample_id(result) for result in results]
```

For fixed sample-ID mode:

```text
if sample_ids is not None and executed_sample_ids != sample_ids:
    raise ValueError(...)
```

This check occurs before:

```text
write_path_outputs(...)
```

Therefore result count mismatch, order mismatch, or unexpected sample execution fails before scores/taxonomy/protocol writers run.

## 11. Summary provenance fields

`run_cell` summary now records:

```text
sample_selection_mode
requested_sample_ids
executed_sample_ids
sample_count
```

For fixed subset mode:

```text
sample_selection_mode = fixed_sample_ids
requested_sample_ids = [QV3_022, QV3_003, QV3_005, QV3_006, QV3_014]
executed_sample_ids = exact result order
sample_count = 5
```

For legacy/no-sample-ID mode:

```text
sample_selection_mode = full_dataset
requested_sample_ids = []
executed_sample_ids = result sample IDs
sample_count = len(results)
```

This does not pretend legacy/full-dataset execution is a fixed subset.

## 12. Files modified

Code files modified:

- `minimal_execution_v1.py`
- `run_evidence_constrained_path_tests_v3.py`

New note file:

- `results_v3/min_exec_v1/min_exec_v1_bounded_alias_citation_subset_execution_support_implementation_and_static_inspection_note.md`

No other code file was modified in this stage.

## 13. Static inspection findings

Static inspection results:

1. Exact five IDs can be represented by `--sample-ids QV3_022,QV3_003,QV3_005,QV3_006,QV3_014`.
2. Requested order is preserved by `select_records_by_sample_ids`.
3. Duplicate requested IDs fail in both `parse_sample_ids_arg` and `select_records_by_sample_ids`.
4. Empty sample-ID string or empty component fails in `parse_sample_ids_arg`.
5. Unknown/missing IDs fail in `select_records_by_sample_ids`.
6. Duplicate records matching a requested ID fail in `select_records_by_sample_ids`.
7. Unsupported dataset/path with sample IDs fails in `parse_args`, `run_cell`, and `run_path`.
8. Filtering occurs after `read_questions` and before `read_triples`, `read_paths`, environment validation, and `run_records`.
9. Result-order assertion occurs before `write_path_outputs`.
10. Summary records `sample_selection_mode`, `requested_sample_ids`, `executed_sample_ids`, and `sample_count`.
11. `sample_ids=None` returns records unchanged from `select_records_by_sample_ids`, preserving full-dataset behavior.
12. `run_all` does not pass sample IDs and remains full matrix behavior.
13. No prompt text, retrieval/rerank/gate logic, alias construction, citation detector/blocker, retry behavior, model setting, evaluation, taxonomy, or semantic detector was intentionally changed in this stage.
14. No execution was performed.

## 14. Scope preservation checks

Preserved:

- prompt construction;
- retrieval and reranking;
- evidence gates;
- alias-map construction;
- citation detection and blocking;
- canonical citation mapping;
- evaluation scoring;
- taxonomy classification;
- semantic/actionization detectors;
- model settings;
- retry behavior;
- stability behavior;
- baseline/no-retrieval/structured-path behavior when `sample_ids=None`.

The only intended behavioral change is fixed sample-ID selection support for the approved min-exec sanity25 evidence-constrained cell-run flow.

## 15. Remaining risks

Remaining risks:

- This stage is static-only; syntax and runtime behavior still require actual code review and then a separately authorized bounded run.
- `minimal_execution_v1.py` was already untracked in the worktree before this stage, so repository integration state must be reviewed separately before committing or execution.
- `run_evidence_constrained_path_tests_v3.py` already contained pre-existing uncommitted changes outside this stage; this note only claims the current stage's sample-selection edits.
- No real API citation behavior is validated by this support implementation.

## 16. Future unique API command

Future unique API command, after actual code review approves this support:

```bash
python minimal_execution_v1.py --dataset sanity25 --path evidence-constrained --output-scope results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1 --skip-dotenv --skip-stability --sample-ids QV3_022,QV3_003,QV3_005,QV3_006,QV3_014
```

This command is not executed in this stage.

## 17. Future output scope

Frozen future output scope:

```text
results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1
```

This scope is reserved for the future real API subset run only.

## 18. Execution performed

Execution performed:

```text
no
```

No Python/import/compile/test, dry-run, API, rerun, stability, baseline comparison, or manual scoring was performed.

## 19. Readiness decision

Readiness decision:

```text
ready_for_bounded_alias_citation_api_subset_actual_code_review
```

Rationale: fixed sample-ID support is implemented at the min-exec cell-run boundary, the evidence-constrained callable shares the same selection helper as standalone CLI, fail-closed selection and pre-write exact-order assertion are present, and summary provenance fields are wired. The next authorized step is actual code-level review, not API execution.
