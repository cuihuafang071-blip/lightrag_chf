# RC3 runner sink serializer minimal implementation note

## 1. Stage and approved inputs

- Stage: `bounded_prospective_RC3_hold7_API_observation_runner_sink_serializer_minimal_implementation_only`
- `APPROVED_IMPLEMENTATION_PLAN_SHA`: `9ae54c345ae0988b3a594d510595d9ead679c715b4a5a7e5c43547939d723bed`
- Observed implementation plan SHA: `9ae54c345ae0988b3a594d510595d9ead679c715b4a5a7e5c43547939d723bed`
- `APPROVED_ARCHITECTURE_SHA`: `8f06c5d1a953bd51e3f9672bf958c37956c5c6a2fc25bc0496f4f5dd94b11702`
- Observed architecture SHA: `8f06c5d1a953bd51e3f9672bf958c37956c5c6a2fc25bc0496f4f5dd94b11702`
- `APPROVED_CLOSEOUT_PLAN_SHA`: `7b656f6c6147ce9767cb499c0ef34db4480107a103117f37655530e4751bf45c`
- Observed closeout plan SHA: `7b656f6c6147ce9767cb499c0ef34db4480107a103117f37655530e4751bf45c`
- `APPROVED_RUNNER_SHA`: `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce`
- Observed pre-change runner SHA: `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce`
- `STOP_AFTER`: `runner_sink_serializer_change_and_implementation_note`

All four pre-change hashes matched before either authorized file was changed.

## 2. Files changed in this stage

- Modified: `run_evidence_constrained_path_tests_v3.py`
- Created: `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_implementation_note.md`
- No other file was modified or created by this stage.

The worktree contained pre-existing user changes and untracked files before this stage. They were not modified.

## 3. Exact added type, function, and parameters

- Added standard-library imports only: `math`, `Enum`, `dataclasses.fields`, and `dataclasses.is_dataclass`.
- Added `PostControllerRecordSink = Callable[[str, int, bytes, str], Awaitable[None]]` beside `ProviderCallEnvelope`. Its positional values are `(sample_id, sequence, record_snapshot_json, record_snapshot_sha256)`.
- Added pure `serialize_evidence_question_result_snapshot(result: EvidenceQuestionResult) -> bytes` immediately after `EvidenceQuestionResult`.
- Added the final keyword-only `post_controller_record_sink: PostControllerRecordSink | None = None` parameter to `run_records`.
- Added the same final keyword-only parameter to `async_main` and one unchanged-object keyword binding into `run_records`.
- Replaced the inline `results.append(EvidenceQuestionResult(...))` ownership shape with `sample_result = EvidenceQuestionResult(...)`, conditional sink processing, and `results.append(sample_result)`.
- No constructor argument, argument value, or argument order was changed.

## 4. Frozen 66-field closed contract

Before projection, the serializer compares the declaration-order tuple from `fields(EvidenceQuestionResult)` with this exact frozen tuple. Any missing, extra, renamed, duplicated, or reordered top-level field fails closed.

```text
record
triples
paths
topic_hints
v3_2_gate_context
v3_2_gate_status
v3_2_primary_evidence_hit
v3_2_semantic_fail_count
v3_2_manual_scoring_ready
v3_2_hard_narrowing_removed_ids
v3_2_direct_prompt_evidence_ids
v3_2_blocked_ids_present_in_prompt
p30_new_05_minimal_fix_applied
p30_new_05_filtered_or_demoted_ids
p30_new_05_fix_reason
raw_top_triples
raw_top_paths
reranked_top_triples
reranked_top_paths
min_rerank_score
evidence_traceability_gate_applied
prompt
answer
citation_constraint_version
raw_citation_constraint_audit
alias_map
raw_alias_answer
detected_aliases
valid_aliases
invalid_aliases
malformed_aliases
direct_global_ids_detected
canonical_citations
canonical_answer
rendered_answer
citation_constraint_status
citation_constraint_blocking
citation_constraint_failure_reasons
citation_format_recoverability_audit_version
citation_format_recoverability_status
citation_format_recoverability_edits
recoverable_citation_validation_answer
recoverable_surface_citation_status
recoverable_surface_citation_failure_reasons
prompt_global_id_leakage_detected
prompt_global_id_leakage_terms
citation_retry_effective_enabled
citation_retry_disabled_reason
retry_on_invalid_ids
max_id_retry
initial_answer
initial_evidence_check
retry_attempts
final_answer
final_evidence_check
id_retry_status
non_evidence_risks
evidence_check
skeleton_template_audit
v3_4_skeleton_template_audit
canonicalization_audit
v3_3_boundary_canonicalization_audit
method_controller_audit
elapsed_seconds
dry_run
rc1_generation_audit
```

The closed top-level payload is exactly `schema_version`, `source_map_version`, and `record`, with versions `evidence_question_result_snapshot_v1` and `evidence_question_result_source_map_v1`. `rc1_generation_audit` remains required and serializes as JSON `null` when its value is `None`.

## 5. Serializer recursion and rejection rules

The recursive projection order is: `None`; `Enum` instance through recursively projected `.value`; dataclass instance through every declared field using `fields` and `getattr`; exact `dict` with exact-string keys; exact `list`; exact `tuple` converted to a JSON array; exact `str`; exact `bool`; exact `int`; and exact finite `float`.

Dataclass classes, enum classes, non-string dictionary keys, non-finite floats, `set`, `frozenset`, `Path`, `bytes`, `bytearray`, `memoryview`, generators, iterators, arbitrary mappings/sequences, class objects, dictionary/list/tuple subclasses, and all unknown values fail closed with `TypeError` and the fixed projection code `evidence_question_result_snapshot_v1_projection_rejected`. A top-level field-contract mismatch fails with `TypeError` and `evidence_question_result_snapshot_v1_field_contract_mismatch`.

There is no `default=str`, `repr` fallback, string fallback, field dropping, semantic list/tuple sorting, set conversion, answer-text parsing, or answer reconstruction. Canonical output uses `json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")`, without a trailing newline, BOM, indentation, or alternate normalization.

## 6. Sink call order

The runner order is strictly:

```text
controller and selected-answer recheck complete
-> capture elapsed_seconds
-> construct the complete sample_result once
-> when sink is non-None, serialize sample_result
-> compute hashlib.sha256(snapshot_bytes).hexdigest()
-> await the sink exactly once with sample ID, one-based run_index, bytes, and SHA
-> only after normal sink return, append sample_result
-> only after append may the loop advance
```

No serializer or sink exception is caught or swallowed. There is no `finally` append. Failure before sink acknowledgement prevents the current append and propagates before the next sample starts.

## 7. Sink-None zero-difference statement

When `post_controller_record_sink is None`, the conditional body is unreachable: the serializer is not called, no snapshot bytes are created, no snapshot SHA is calculated, no callback or new I/O occurs, and the existing constructor is evaluated once with the same 66 arguments and appended once at the same semantic point. Sink latency cannot enter `elapsed_seconds`. Existing exception propagation, list order, return value, observation state, result writing, rendering, validation reachability, and operation counts are unchanged.

## 8. Explicitly not implemented

This stage did not implement or create a persistence sink, immutable publication, temp files, hard links, file or directory `fsync`, event journal, run ID, run directory, API state machine, API harness, validator, validation result, or result directory. It did not modify prompt, retrieval, reranking, narrowing, controller, taxonomy, evaluation, protocol, wrapper, knowledge sources, hold7 input, or historical results.

## 9. Operation counts

Final stage counts, including the final static self-check commands planned immediately after this note creation:

- File mutations: 2 `apply_patch` operations; 1 existing file modified; 1 note created; 0 other writes.
- Static shell commands: 24 total invocations: 2 `git status`, 3 `shasum`, 4 `rg`, 11 `sed`, 3 `git diff`, and 1 `stat`.
- SHA calculations by `shasum`: 6 file-hash calculations across the three invocations (four gate inputs, the changed runner, and this note).
- Python interpreter: 0.
- Project import: 0.
- AST parsing: 0.
- Compile or `py_compile`: 0.
- Test: 0.
- Harness: 0.
- Dry-run: 0.
- Replay: 0.
- Validator: 0.
- API/provider/network: 0.
- Retrieval/generation: 0.
- Controller/taxonomy/evaluation/protocol execution: 0.
- `.env`, key, token, base URL, endpoint, header, or secret reads: 0.
- Manual scoring, full hold, frozen30, or baseline: 0.

## 10. New runner SHA

- `run_evidence_constrained_path_tests_v3.py`: `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e`

This SHA was captured from raw file bytes after the runner change. No subsequent runner mutation is planned in this stage.

## 11. Git diff scope self-check

- The initial worktree status was recorded before modification.
- The target runner's pre-change raw SHA exactly matched the approved runner SHA despite its pre-existing modified status relative to repository HEAD.
- Static inspection was restricted to the approved plans and target runner.
- `git diff --check -- run_evidence_constrained_path_tests_v3.py` produced no output after the change; the same exact-path check is repeated after this note is created.
- The full exact-path runner diff relative to repository HEAD was inspected. It necessarily contains pre-existing approved RC3 changes already present in the approved runner baseline. The additions belonging to this stage are confined to the allowed imports, sink type, frozen serializer, final keyword-only parameters and passthrough, and the inline constructor/sink/append ownership shape.
- Final exact-path `git status` and `stat` checks are performed for only the runner and this note.
- No staging, commit, branch, reset, checkout, or destructive command occurred.

## 12. Unresolved issues

- By explicit stage prohibition, the serializer has not been run, imported, compiled, AST-checked, or test-validated against the current nested dataclass/type surface. This note does not claim serializer execution or validation success.
- By the same prohibition, sink exception behavior and sink-None equivalence have only been implemented and statically inspected, not executed.
- Persistence, journal binding, durable acknowledgement, harness lifecycle, and validator coverage remain future separately authorized work.

These are downstream validation and unimplemented-scope items, not permission to widen this stage.

## 13. Readiness

`ready_for_prospective_RC3_hold7_API_observation_runner_sink_serializer_static_review_only`
