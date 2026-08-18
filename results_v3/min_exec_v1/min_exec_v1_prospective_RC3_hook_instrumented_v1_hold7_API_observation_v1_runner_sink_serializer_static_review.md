# RC3 runner sink serializer static review

## 1. Stage

```text
stage=prospective_RC3_hold7_API_observation_runner_sink_serializer_static_review_only
APPROVED_STAGE=prospective_RC3_hold7_API_observation_runner_sink_serializer_static_review_only
APPROVED_OLD_RUNNER_SHA=5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce
APPROVED_NEW_RUNNER_SHA=dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e
APPROVED_NOTE_SHA=c3a6711674f422568d38f744f50b52a13c80dce2f4b4acc715cbf645572651e5
APPROVED_PLAN_SHA=9ae54c345ae0988b3a594d510595d9ead679c715b4a5a7e5c43547939d723bed
APPROVED_ARCHITECTURE_SHA=8f06c5d1a953bd51e3f9672bf958c37956c5c6a2fc25bc0496f4f5dd94b11702
STOP_AFTER=runner_sink_serializer_static_review_report
```

This was a read-only static source review followed by creation of this one report. It did not import the runner or a project module, execute a compiled code object, run a test, harness, validator, dry-run, replay, provider, API, network, retrieval, generation, controller, taxonomy, evaluation, or protocol path, or inspect environment/configuration secrets.

## 2. Files/operations

Content reads were limited to these approved exact paths:

- `run_evidence_constrained_path_tests_v3.py`
- `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_implementation_note.md`
- `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_implementation_and_no_API_validation_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_architecture_and_partial_persistence_design.md`
- `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_closeout_and_bounded_API_observation_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_completion_review_v2.md`

Permitted metadata and static operations used were exact-path/directory-path `stat`, `shasum -a 256`, `git status`, exact-runner `git diff`/`git diff --check`, exact-file text selection, standard-library read-only source analysis, `ast.parse`, `compile(source, path, "exec")` without executing the returned code object, and in-memory reverse reconstruction/SHA computation. No glob, `find .`, full-repository `rg`, `git grep`, project import, `py_compile`, or source mutation was used.

Created by this review:

- `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_runner_sink_serializer_static_review.md`

Modified, overwritten, or deleted by this review: none. The runner was already modified relative to repository HEAD and the approved input documents were already untracked; this review did not change them.

## 3. Identity checks

| Item | Observed SHA-256 | Approved/frozen identity | Result |
|---|---|---|---|
| new runner | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | approved new runner | match |
| implementation note | `c3a6711674f422568d38f744f50b52a13c80dce2f4b4acc715cbf645572651e5` | approved note | match |
| implementation/no-API validation plan | `9ae54c345ae0988b3a594d510595d9ead679c715b4a5a7e5c43547939d723bed` | approved plan | match |
| architecture design | `8f06c5d1a953bd51e3f9672bf958c37956c5c6a2fc25bc0496f4f5dd94b11702` | approved architecture | match |
| closeout plan | `7b656f6c6147ce9767cb499c0ef34db4480107a103117f37655530e4751bf45c` | plan/note upstream frozen identity | match |
| no-API completion review v2 | `41a371ad536c6d9999a92c310ac388447f7724b4847a84dc36553e474b2d5d23` | architecture/plan upstream frozen identity | match |

`git diff --check -- run_evidence_constrained_path_tests_v3.py` produced no output.

## 4. Reverse reconstruction and old-SHA proof

The approved predecessor was reconstructed only in memory from the new runner's decoded source, then re-encoded as UTF-8. The inverse was limited to the authorized stage delta:

1. Remove the single `math` import.
2. Restore `from dataclasses import asdict, dataclass` by removing only `fields, is_dataclass`.
3. Remove the single `Enum` import.
4. Remove the single `PostControllerRecordSink` alias while preserving the predecessor's two blank lines between `ProviderCallEnvelope` and `DEFAULT_OUTPUT`.
5. Remove the one frozen 66-field tuple and one serializer definition.
6. Remove exactly two final sink parameters and one unchanged-object passthrough binding.
7. Restore the one inline `results.append(EvidenceQuestionResult(...))` form from `sample_result`, removing only the conditional serialize/hash/await block and the replacement append.

Every inverse fragment had its expected unique count: imports/type/serializer/passthrough/constructor/sink block each occurred once, and the sink parameter occurred exactly twice. No other bytes were changed in memory.

```text
new runner bytes=331468
reconstructed predecessor bytes=325982
reconstructed predecessor SHA-256=5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce
approved predecessor SHA-256=5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce
result=exact raw-byte SHA match
```

This exact cryptographic match proves that the new runner differs from the approved predecessor only by the inverse-listed authorized bytes. The broader working-tree diff against repository HEAD contains earlier RC3 changes and is not used as this stage's delta authority.

## 5. Syntax/top-level safety

- `ast.parse(source, filename=path)`: pass.
- `compile(source, path, "exec")`: pass; the returned code object was not executed.
- The newly added top-level forms are standard-library imports, a callable type alias, a literal tuple assignment, and a function definition. They add no top-level call, file operation, network operation, controller call, or project call.
- Existing top-level `Path(...)` and `re.compile(...)` calls are predecessor content. The exact reverse proof leaves them byte-identical and adds none.
- `parse_args` is AST-identical to the approved reconstructed predecessor, so this stage adds no CLI argument.
- The one main guard remains AST-identical and textually remains `if __name__ == "__main__": main()`.
- There is no assignment to a global `post_controller_record_sink`, no monkey patch, and no second sink/method path.

## 6. Serializer contract

Result: pass for the requested static contract.

- `EvidenceQuestionResult` declares exactly 66 dataclass fields. `_EVIDENCE_QUESTION_RESULT_SNAPSHOT_FIELDS` contains exactly 66 string members. Membership and declaration order are exactly equal.
- Before projection, the serializer obtains `tuple(field.name for field in fields(EvidenceQuestionResult))` and requires exact tuple equality. It also requires `type(result) is EvidenceQuestionResult`.
- The payload literal has exactly the keys `schema_version`, `source_map_version`, and `record`, with values `evidence_question_result_snapshot_v1`, `evidence_question_result_source_map_v1`, and `project(result)`.
- Recursive branch order is `None`; `Enum` instance via recursively projected `.value`; dataclass instance via all declared fields and `getattr`; exact `dict` with exact-string keys; exact `list`; exact `tuple` projected to an array; exact `str`; exact `bool`; exact `int`; exact finite `float`; final closed rejection.
- `dict`, `list`, and `tuple` use `type(value) is ...`. Dictionary keys use `type(key) is str`. The exact-bool branch precedes the exact-int branch. Floats require `math.isfinite(value)`.
- Dataclass class objects are rejected before projection. Enum class objects and all unsupported/unknown values reach the fixed `TypeError` rejection. Thus `Path`, `bytes`, `bytearray`, `memoryview`, `set`, `frozenset`, generators, iterators, arbitrary mapping/sequence implementations, container subclasses, class objects, and non-string dictionary keys fail closed.
- The source contains no `default=str`, `repr` fallback, string fallback, field dropping, semantic list/tuple sorting, set conversion, answer parsing, answer reconstruction, or natural-language repair.
- Canonical output is exactly `json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")`.
- The serializer's call surface is limited to built-ins/type inspection, `dataclasses.fields`/`is_dataclass`, recursive `project`, `getattr`, `math.isfinite`, dictionary iteration, `json.dumps`, UTF-8 encoding, and `TypeError`. It contains no `Path` reference, I/O attribute, controller, retrieval, provider, parser, or project-function call.

## 7. Sink signature/passthrough/order

Result: pass for the requested static contract.

- `run_records` has no positional parameters; `post_controller_record_sink` is its final keyword-only parameter and its default AST value is `None`.
- `async_main` has no positional parameters; the sink is likewise its final keyword-only parameter with default `None`.
- `async_main` contains exactly one `run_records` keyword binding `post_controller_record_sink=post_controller_record_sink`; the same object is passed unchanged.
- `run_records` contains one `EvidenceQuestionResult` construction with 66 keywords, one serializer call site, one sink call site, and one `results.append` call site. The sink conditional contains one snapshot SHA call.
- The old and new constructor calls have exactly the same 66 keyword names, AST value expressions, and order.
- In the record-loop direct body, the relevant consecutive statement order is: capture `elapsed` (line 6643), assign the complete `sample_result` (line 6644), enter the sink conditional (line 6751), and append `sample_result` (line 6764).
- Inside the sink conditional the order is: serialize (line 6752), compute `hashlib.sha256(record_snapshot_json).hexdigest()` (line 6755), then await the sink (line 6758).
- The sole sink call arguments are exactly `sample_result.record.question_id`, `run_index`, `record_snapshot_json`, and `record_snapshot_sha256`.
- The record loop is `enumerate(records, start=1)`, so `run_index` is one-based.
- The sink call is directly awaited. Neither the sink call nor append has an enclosing `try`; no `except` swallows serializer/sink errors and no `finally` performs append.
- Append is after normal return from the awaited sink. Because the loop cannot reach its body end or next iteration before that await returns and append completes, a serializer/sink failure prevents current append and prevents the next sample from starting.

## 8. Sink-None analysis

Result: pass as static reachability/equivalence evidence only.

- The sole new runtime block is guarded by the exact AST condition `post_controller_record_sink is not None`. With `None`, snapshot serialization, the snapshot-specific SHA, and callback invocation are unreachable.
- No new I/O exists outside that conditional. The sink receives bytes rather than the live result object when enabled.
- The complete constructor still evaluates exactly once. Its 66 argument names, values, and order are AST-identical to the reconstructed approved predecessor, and the resulting object is appended exactly once.
- `elapsed = time.perf_counter() - started` remains before construction and before the conditional sink, so sink latency is excluded from `elapsed_seconds`.
- The exact reverse proof leaves the existing return path, `RC1ObservationState` completion check, `write_results`, provider envelope/controller route, prompt, retrieval, rendering, and validation-layer route unchanged.
- No runtime equivalence test was run; this is conditional-reachability plus exact-predecessor source/AST evidence.

## 9. Unauthorized-change audit

- The exact old-SHA reconstruction is the controlling incremental-scope proof. Reversing only the authorized imports, type alias, tuple/serializer, two parameters, one passthrough, and constructor/sink/append shape produces the approved predecessor byte-for-byte.
- No CLI addition, global sink storage, monkey patch, alternative provider/controller path, second serializer/sink call path, main-guard change, constructor-field change, or unrelated byte change remains after that inverse.
- No existing file was edited during this review. No persistence primitive, harness, validator, run directory, API artifact, or provider action was created or started.

## 10. Note consistency

- The note's runner, plan, architecture, and closeout identities agree with independently observed raw hashes. Its stated new runner SHA agrees exactly.
- The note's claimed implementation surface agrees with source and the exact reverse proof: one existing runner changed, one implementation note created, four standard-library import additions, one sink type, one serializer/frozen tuple, two final sink parameters, one passthrough, and one constructor/sink/append ownership refactor.
- Its 66-field list and serializer envelope/recursion/canonical JSON statements agree with the AST/source review.
- Its sink call order, one-based index, single call, exception propagation, no-finally-append, and sink-None statements agree with the AST/source review.
- The reported static-shell total is arithmetically consistent: `2 + 3 + 4 + 11 + 3 + 1 = 24`. The reported six `shasum` file hashes across three invocations also agrees with its stated four gate inputs plus changed runner plus note accounting.
- Historical implementation-stage command counts and the claim that no other stage file was touched cannot be independently replayed from current source alone. They are internally consistent attestations and are not contradicted by the exact runner-delta proof or current artifact identities.
- The note correctly states that its implementation stage performed no Python, AST, compile, serializer execution, test, or sink runtime validation. This review subsequently performed AST parsing and compile-only checking, but still performed no runtime validation. Neither compile-only nor AST inspection is described as execution validation.
- The note's readiness `ready_for_prospective_RC3_hold7_API_observation_runner_sink_serializer_static_review_only` correctly leads only to this static-review stage and makes no provider/API claim.

## 11. Blocking findings

None for the bounded next stage named in section 13.

## 12. Interpretation limits

- This report proves syntax, source structure, exact predecessor identity, serializer contract shape, and sink reachability/order statically.
- It does not execute the serializer against the live nested dataclass surface, call a sink, demonstrate runtime sink-None equivalence, test exception behavior, or validate filesystem persistence primitives.
- It does not authorize or claim harness/validator execution, provider preflight, API/network access, fresh provider behavior, hold7 success, RC3 stability, manual-scoring readiness, full-hold readiness, frozen30 readiness, or baseline readiness.
- Persistence publication, durability, callback acknowledgement artifacts, failure injection, and harness lifecycle remain separately bounded future implementation/validation work.

## 13. Readiness

```text
ready_for_bounded_prospective_RC3_hold7_API_observation_persistence_primitives_implementation_only
```

