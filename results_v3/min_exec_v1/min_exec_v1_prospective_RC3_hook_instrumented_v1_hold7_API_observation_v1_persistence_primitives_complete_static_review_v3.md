# prospective RC3 hold7 API observation persistence primitives complete static review v3

## 1. Stage and decision boundary

```text
stage=prospective_RC3_hold7_API_observation_persistence_primitives_complete_static_review_v3_only
review_kind=complete_independent_static_review_from_corrected_frozen_bytes
source_modification=prohibited
module_import_or_execution=prohibited
validator_or_runtime_validation=prohibited
STOP_AFTER=this_report
```

This review started from the corrected module bytes and did not inherit the old `_read_exact_file()` indentation claim. The authoritative source lines and raw source text were inspected afresh. No source defect or controlling-design ambiguity that blocks the bounded next stage was found. This is a static-readiness result only; it is not evidence that filesystem runtime semantics, callback scheduling, provider/API behavior, hold7 behavior, or RC3 behavior passed.

## 2. Frozen identity and output gate

All nine frozen files were hashed from their exact raw bytes. The historical old-module identity was separately reconstructed in memory from the corrected bytes.

| Identity | Exact file / derivation | Required SHA-256 | Observed | Result |
|---|---|---|---|---|
| corrected module | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `66481b1aebb00d05f52302534d164d431e808298388b2f0c841a80d8fdfe4f05` | same; 95,664 bytes, 2,753 lines | MATCH |
| source correction note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_source_correction_note.md` | `6b985bf038b025e0745cf700e775ca11b429b97c048dbeed634f73d272a7a2d9` | same | MATCH |
| exception mapping plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_correction_plan.md` | `b0d69b26da29521031ee7f73f5e381d048dc84dfeb68ca71cfde6c87acaebd17` | same | MATCH |
| directory-fsync clarification | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_directory_fsync_error_contract_design_clarification.md` | `abb2dcc404c79fb96834b78506dc4306f83077faf2b67531fccb1b672ee72a2a` | same | MATCH |
| original interface design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design.md` | `b2a0849f85c27094a93c094378cf54b63b17f397d03323babab962d8c1f81f4c` | same | MATCH |
| controlling Correction v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design_correction_v2.md` | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` | same | MATCH |
| static review v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_complete_static_review_v2.md` | `0531447f392dc0a9945ca060b43199d206ff8ba3a23f7e6b56bc902d8c319628` | same | MATCH |
| discrepancy closure | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_source_correction_discrepancy_closure.md` | `88d79dd4169f89e92c7715c9da5fbb9d6306305242ce3122b01294e8e546f263` | same | MATCH |
| runner | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | same | MATCH |
| old module, in-memory reconstruction only | corrected bytes with only the approved correction closure reversed | `833bfb0a23e7bb21576b07746b86b2c9be149bc355e290297951825baf8038ad` | same; 94,270 bytes, 2,725 lines | MATCH |

The sole authorized report path did not exist at the start of review. Exact-path status/diff checks observed pre-existing repository changes, including the already-created corrected module and correction note; this review did not alter them. No existing file was modified, overwritten, or deleted.

## 3. Static parsing, compilation, imports, and module boundary

- `ast.parse(source, filename)`: PASS.
- `compile(source, path, "exec")`: PASS; the returned code object was discarded and never executed.
- No import of the persistence module occurred.
- Imports are standard-library only: `hashlib`, `json`, `math`, `os`, `re`, `stat`, `threading`, `dataclasses`, `enum`, `pathlib`, and `typing`, plus `__future__.annotations`.
- There is no top-level expression call, filesystem I/O at import time, dynamic/project/runner/controller/provider import, CLI, or `__main__` guard.
- Static name/call inspection found no controller, taxonomy, evaluation, retrieval, generation, or provider-wrapper implementation and no alternate persistence implementation path. Identity-field names such as `controller_sha256` are data only.

No `py_compile`, module execution, test, validator, fake callable, failure injection, harness, dry-run, replay, provider/API/network/retrieval/generation, environment read, or secret read was performed.

## 4. Corrected-to-old reverse reconstruction

The corrected source was held in memory and only the following approved changes were reversed:

- M1: four `INVALID_BASE_DIRECTORY` class selections;
- M2: three previously incorrect `RUN_DIRECTORY_IDENTITY_CHANGED` class selections, retaining the fourth already-conforming freshness construction;
- M3: five direct `RAW_EVENT_HASH_MISMATCH` class selections, retaining the two already-conforming hash constructions;
- M4: three selector constructor uses, one required private parameter, and three explicit call arguments;
- M5: four selector constructor uses, two required private parameters, and ten explicit call arguments across five calls;
- M6: three selector constructor uses, one required private parameter, and eleven explicit call arguments;
- directory-fsync: the single class selection after successful `mkdir` and failed parent `fsync`.

The in-memory result was exactly 94,270 bytes / 2,725 lines and hashed to the frozen old SHA `833bfb0a23e7bb21576b07746b86b2c9be149bc355e290297951825baf8038ad`. No reverse file was created. This proves that corrected-to-old source displacement is confined to the approved closure; it does not prove runtime behavior.

## 5. Public and private static surface

### 5.1 Public surface

The literal `__all__` has exactly 44 entries in the exact Correction-v2 order. It contains the ten constants, five original enums plus `DeferredActivationState`, the eight public frozen dataclasses, three callable aliases, one protocol, the base persistence exception and nine subclasses, `DeferredHold7PersistenceCallbacks`, and the five corrected public functions. Removed eager/session/publisher public names have no compatibility alias.

Static values match the frozen contract:

- `FROZEN_HOLD7_SAMPLE_IDS == ("P30_NEW_01", "QV3_006", "P30_NEW_04", "QV3_013", "P30_NEW_03", "QV3_019", "P30_NEW_05")`;
- canonical order SHA recomputes to and equals `4a42190803d70e224075f4d48364dd6482a0967613d9c158fff44c68e809197d`;
- `PROVIDER_ATTEMPT_BUDGET == 7`;
- the stage, schema/version, path-prefix, and temp-suffix literals match the governing design.

All public enums inherit `str, Enum`. Member counts and values match: provider state 6, sink state 4, provider terminal 6, failure phase 22, persistence code 43, and deferred activation 3. The seven public dataclasses are `frozen=True, slots=True`; `ApprovedIdentityHashes` has exactly 15 ordered fields, and `RunLifecycleView` has the corrected six-field owner-aware shape. `ProviderExceptionClassifier.__call__` remains synchronous/positional-only. The two callback types remain the runner-compatible positional async signatures.

The exception hierarchy is exactly one `PersistencePrimitiveError(RuntimeError)` base plus the nine direct frozen subclasses. Only the base defines the keyword-only `(code, phase, commit_state=None)` initializer and exposes the three read-only properties; subclasses do not override it.

### 5.2 Required private selector signatures

The corrected signatures are required keyword-only and have no defaults:

```text
_decode_json_bytes(*, payload, utf8_code, json_code, phase, error_class)
_require_real_directory(*, path, missing_code, symlink_code, phase,
                        missing_error_class, symlink_error_class)
_require_absent(*, path, exists_code, phase, error_class)
```

No public or callback signature changed. The generic publisher remains private and receives an explicit four-phase `_PublicationPhases` object.

## 6. Exhaustive exception-construction audit

### 6.1 Complete 122-point inventory

AST enumeration found exactly 122 construction source points: 112 concrete `Persistence*Error(...)` calls and 10 dynamic selector calls. The complete function/line inventory is:

| Function | Count | Corrected-source lines |
|---|---:|---|
| public dataclass `__post_init__` methods | 6 | 231, 244, 249, 293, 298, 318 |
| `_sha256_utf8_text` / `_sha256_utf8_binding_text` | 2 | 554, 567 |
| `_canonical_json_bytes` / `_event_bytes` / `_json_object_with_raw_value_bytes` | 6 | 608, 623, 635, 654, 675, 680 |
| `_decode_json_bytes` selectors | 3 | 710, 727, 732 |
| `_require_real_directory` selectors | 4 | 763, 766, 768, 770 |
| `_require_absent` selectors | 3 | 783, 788, 792 |
| `_publish_immutable_bytes_no_replace` | 24 | 838, 850, 885, 901, 908, 915, 924, 934, 947, 954, 959, 967, 974, 986, 992, 1001, 1015, 1023, 1029, 1037, 1046, 1058, 1066, 1074 |
| path planning/layout | 5 | 1113, 1118, 1123, 1146, 1155 |
| `_create_directory_no_replace` | 5 | 1261, 1266, 1272, 1282, 1289 |
| event path/state/publication helpers | 7 | 1320, 1384, 1432, 1475, 1524, 1565, 1578 |
| `_read_exact_file` | 6 | 1604, 1610, 1615, 1623, 1636, 1648 |
| `_load_unique_raw_return_binding` | 10 | 1664, 1690, 1698, 1707, 1717, 1745, 1756, 1787, 1807, 1829 |
| `_validate_snapshot_binding` | 10 | 1851, 1856, 1862, 1874, 1879, 1884, 1890, 1895, 1908, 1921 |
| record commit/ack helpers | 3 | 2000, 2056, 2112 |
| phase identity helpers | 2 | 2137, 2157 |
| owner construction/latch/assert/activation/callback methods | 26 | 2196, 2264, 2307, 2320, 2337, 2345, 2352, 2362, 2375, 2386, 2403, 2431, 2446, 2470, 2489, 2523, 2554, 2563, 2582, 2611, 2630, 2719, 2728, 2733, 2738, 2743 |

The inventory sums to 122. Dynamic `code`, `utf8_code`, `json_code`, `missing_code`, `symlink_code`, `exists_code`, conditional raced-final code, and `exc.code` inputs were expanded through every call site; they were not treated as an unanalyzed “dynamic” category.

### 6.2 Governing class/code matrix

The following matrix applies the original section 10.1, the Correction-v2 contextual publisher/state additions, and the narrow directory-fsync clarification:

| Exception class | Statically permitted code set / context |
|---|---|
| `PersistenceIdentityError` | `INVALID_FROZEN_RUN_ID`, `INVALID_STAGE`, `INVALID_IDENTITY_HASH`, `REQUEST_FINGERPRINT_INVALID` |
| `PersistenceFreshnessError` | `INVALID_BASE_DIRECTORY`, `RUN_DIRECTORY_NOT_FRESH`, `RUN_DIRECTORY_MISSING`, `RUN_DIRECTORY_SYMLINK`, `RUN_DIRECTORY_IDENTITY_CHANGED`, `ARTIFACT_FINAL_EXISTS`, `ARTIFACT_TEMP_EXISTS`, `ARTIFACT_SYMLINK` |
| `PersistenceOrderError` | `SAMPLE_IDENTITY_INVALID`, `SEQUENCE_OUT_OF_ORDER` |
| `PersistenceStateConflictError` | the five original state codes plus `DEFERRED_ACTIVATION_CONCURRENT`, `DEFERRED_OWNER_FAILED`, `SINK_BEFORE_ACTIVATION` |
| `PersistenceHashMismatchError` | `RAW_EVENT_HASH_MISMATCH`, `RAW_ANSWER_HASH_MISMATCH`, `SNAPSHOT_SHA_INVALID`, `SNAPSHOT_SHA_MISMATCH` |
| `PersistenceBindingError` | `RAW_BINDING_MISSING`, `RAW_BINDING_DUPLICATE`, `SNAPSHOT_SCHEMA_MISMATCH`, `SNAPSHOT_SOURCE_MAP_MISMATCH`, `SNAPSHOT_SAMPLE_MISMATCH` |
| `PersistenceSerializationError` | `CANONICAL_SERIALIZATION_FAILED`, `SNAPSHOT_UTF8_INVALID`, `SNAPSHOT_JSON_INVALID` |
| `PersistencePublicationError` | publication codes before final-link success; Correction v2 also governs generic-publisher artifact exists/symlink prechecks as publication failures |
| `PersistenceCommitUnknownError` | post-link `FINAL_LINK_FAILED`, `PARENT_FSYNC_FAILED`, cleanup codes, and `POST_CONTROLLER_COMMIT_UNKNOWN`; directory clarification additionally permits post-`mkdir` `PARENT_FSYNC_FAILED` with `commit_state=None` |

All 112 concrete calls conform after expanding two conditional/dynamic direct cases into 114 class/code cases. All 10 selector source points conform after expansion through 19 explicit helper calls and 62 possible selector-construction branches. No class/code mismatch remains.

### 6.3 M1–M6 and directory-fsync result

| Change | Corrected source result | Static result |
|---|---|---|
| M1 | lines 1113, 1118, 1146, 1155 use `PersistenceFreshnessError(INVALID_BASE_DIRECTORY, PREFLIGHT)` | PASS |
| M2 | lines 2611, 2719, 2728 use freshness for `RUN_DIRECTORY_IDENTITY_CHANGED`; line 2630 remains the independently conforming freshness construction | PASS |
| M3 | lines 1636, 1648, 1745, 1787, 1807 use `PersistenceHashMismatchError(RAW_EVENT_HASH_MISMATCH)`; the two pre-existing conforming points remain hash errors | PASS |
| M4 | raw calls at 1721 and 1818 select `PersistenceHashMismatchError`; snapshot call at 1866 selects `PersistenceSerializationError`; the three decoder raises use the selector | PASS |
| M5 | five calls select Publication/Publication, Freshness/Freshness, Publication/Freshness, Freshness/Freshness, Freshness/Freshness exactly as frozen | PASS |
| M6 | publisher prechecks at 864/870 select Publication; the other nine calls select Freshness; all three helper raises use the selector | PASS |
| directory-fsync | line 1289 uses `PersistenceCommitUnknownError(PARENT_FSYNC_FAILED, phase=phase)` with omitted/default `commit_state=None` | PASS |

The decoder body still performs UTF-8 decode, duplicate-key rejection, nonfinite rejection, recursive JSON-value validation, and top-level-object rejection in the same order. Selector plumbing changes only exception-class selection.

### 6.4 Phase, reached state, and commit state

| Reached point | Class/code | Phase | Commit state | Result |
|---|---|---|---|---|
| before verified temp / temp create-write-file-fsync | Publication with exact temp code | artifact `temp_write_phase` | omitted/default `None` | PASS |
| verified temp, before final link | Publication with final-link/collision or contextual artifact code | artifact `final_link_phase` | `TEMP_WRITTEN` | PASS |
| final link created; final identity/size/SHA uncertain | CommitUnknown / `FINAL_LINK_FAILED` | artifact `final_link_phase` | `FINAL_LINK_PUBLISHED` | PASS |
| final link created; first parent fsync fails | CommitUnknown / `PARENT_FSYNC_FAILED` | artifact `parent_fsync_phase` | `FINAL_LINK_PUBLISHED` | PASS |
| first parent fsync confirmed; temp identity/unlink/cleanup-fsync fails | CommitUnknown / exact cleanup code | artifact `cleanup_phase` | `PARENT_FSYNC_CONFIRMED` | PASS |
| `mkdir` succeeds; directory parent fsync fails | CommitUnknown / `PARENT_FSYNC_FAILED` | sample: `INTENT_PUBLICATION`; events: `RUN_DIRECTORY_CREATION` | default `None` | PASS under narrow clarification |
| later owner call after a latched error | StateConflict / `DEFERRED_OWNER_FAILED` | original latched phase | original latched commit state | PASS |

The directory helper has exactly two callers, yielding the two clarified phases. It contains no cleanup, unlink, retry, second `mkdir`, second `fsync`, recovery, or continuation branch. The exception propagates to the owner latch; the owner becomes permanently `FAILED`, and the visible directory remains an honest consumed-run partial prefix rather than durable/completed/acknowledged evidence.

## 7. Factory, deferred owner, callbacks, and state machines

- `create_deferred_persistence_callbacks` performs only type/value/callability checks, deterministic layout equality, and owner construction. Its transitive layout helpers use lexical `Path` operations only; no filesystem call occurs.
- One owner stores `self._provider_call_envelope_impl` and `self._post_controller_record_sink_impl` exactly once. Accessors return those same stored bound objects; both close over the same owner and can expose only its single private session.
- The runner source creates its fresh output parent at `prepare_rc1_fresh_output` before `run_records`; callbacks are passed unchanged into `run_records`. The first valid provider callback performs the only activation, after the runner-created run directory exists.
- Activation states are exactly `UNACTIVATED`, `ACTIVE`, and terminal `FAILED`. `_activation_in_progress` is private and never published as success.
- A nonblocking callback lock rejects concurrent/reentrant callback operations. A concurrent first activation latches `DEFERRED_ACTIVATION_CONCURRENT`; activation rechecks the latch after directory creation and run-opened publication and before exposing the session/intent.
- Duplicate/reordered provider calls, duplicate/reordered sink calls, next-sample-before-ack, and sink-before-activation all raise stable state/order errors and latch the first failure. `FAILED` never returns to `ACTIVE` or `UNACTIVATED`.
- Provider flow is statically `intent publication -> invoking publication -> exactly one syntactic await of invoke_once() -> exactly one of returned_raw / failed / unknown`. Terminal file names are mutually prechecked, provider terminal states are mutually exclusive, and no retry/regeneration path exists.
- A valid provider exception is classified into the closed failed/unknown disposition, durably recorded, latched as terminal, and the same provider exception is re-raised. Classifier/persistence failures stop through the frozen persistence path.
- The sink cannot activate. It requires the same active session, exact expected sequence, provider state `RETURNED_RAW`, a unique durable raw binding, and no prior sink state/ack before it creates a snapshot temp.

These are source-structure conclusions. Actual cross-thread/event-loop scheduling and runtime exception identity remain validator/runtime properties.

## 8. Raw event, snapshot, and exact-byte contracts

### 8.1 `_read_exact_file()` authoritative source finding

The source loop at corrected lines 1640–1644 is:

```python
while True:
    chunk = os.read(fd, 1024 * 1024)
    if not chunk:
        break
    chunks.append(chunk)
```

`chunks.append(chunk)` is inside the loop and outside the `if not chunk` block. The descriptor is opened no-follow, checked by `fstat` against the prior `lstat`, fully read, closed in `finally`, and joined only after the loop. The previous indentation claim was incorrect; `_read_exact_file()` is correct and is not a blocker.

### 8.2 Raw returned-event binding

Static order is exact final-file read -> full-file SHA check -> UTF-8/JSON decode -> exact closed key set -> canonical event reconstruction and payload-hash check -> run/sample/request/prior-event/invocation bindings -> exact returned string and UTF-8 raw-answer SHA -> other frozen sample paths scanned for duplicate identity. Failed/unknown competitors and every terminal temp are rejected. The raw event remains unique and its request fingerprint/raw answer are not synthesized.

### 8.3 Snapshot validation and byte splicing

- `record_snapshot_json` exact bytes and lowercase supplied SHA are checked first; recomputed SHA equality precedes decode.
- UTF-8 errors map to snapshot serialization/UTF-8; JSON syntax, duplicate keys, nonfinite constants, unsupported JSON values, and non-object top level map to snapshot serialization/JSON.
- The decoded top level is exactly the three keys `schema_version`, `source_map_version`, `record`.
- The record key set equals the frozen 66-field tuple and its encoded insertion order equals the sorted frozen order.
- `record.record.question_id` binds to the callback/frozen sample, and `record.raw_alias_answer` binds by exact UTF-8 SHA to the durable raw answer.
- The outer record has exactly 18 keys. Its `approved_nonsecret_identity_hashes` object is projected from exactly the 15 dataclass fields. Its `operation_counts` object has exactly seven keys: provider attempt, provider invocation, returned generation, raw durable, post-controller durable, completed sample, and controller processing.
- `post_controller_durable_count`, `completed_sample_count`, and `controller_processing_count` remain `{value:null,basis:"unknown",scope:"sample",evidence_refs:[]}` inside the artifact.
- `_json_object_with_raw_value_bytes` is called twice with `validated_snapshot.record_snapshot_json` as the raw value: once for omit-self payload hashing and once for final construction. The parsed snapshot is never passed to `json.dumps`; exact snapshot bytes are spliced verbatim.

## 9. Fixed paths and immutable publication

Static source inspection confirms:

1. absolute lexical base path, no `..`, strict run-ID regex, fixed run/events/sample/artifact names, and fixed `.tmp` relation;
2. `lstat`-based real-directory/absence checks and symlink rejection at base, run, events/sample parent, temp, and final boundaries;
3. exclusive temp creation with `O_WRONLY|O_CREAT|O_EXCL`, available no-follow flag, and mode `0o600`;
4. complete `os.write` loop, file `fsync`, descriptor `fstat`, temp `lstat`, regular-file/device/inode/size/link-count checks, and temp payload SHA;
5. final absence recheck and same-directory `os.link(..., follow_symlinks=False)` no-replace publication;
6. final `lstat`, device/inode/size and exact SHA verification;
7. first parent-directory `fsync`, then transition to `PARENT_FSYNC_CONFIRMED`;
8. owned-temp device/inode recheck, unlink, cleanup parent-directory `fsync`, then receipt return.

There is no `replace`, rename, truncate-existing, overwrite, alternate name, cleanup-on-failure, retry, resume, repair, or final reserialization path. A pre-link failure is not durable completion; a post-link failure is commit-unknown with the greatest applicable file state; post-controller durability and callback acknowledgement are distinct state transitions.

Static inspection cannot establish that the host filesystem actually implements the required hard-link no-replace, inode, symlink, or directory-`fsync` semantics under races or crash/power-loss conditions.

## 10. Notes, ownership, and second-path consistency

The source correction note matches the actual corrected file in SHA, size, line count, M1–M6 point counts, selector signatures/call matrices, directory-fsync delta, protected unchanged surfaces, and in-memory old-SHA reconstruction. The pre-correction implementation facts remain reconcilable with the corrected source through that exact closed delta; no additional implementation change was observed.

The module contains no controller, taxonomy, evaluation, retrieval, provider wrapper, runner serializer, harness, CLI, provider configuration, or alternate provider/persistence route. It accepts runner-owned snapshot bytes and closed identity hashes without reimplementing their producers. Runner inspection confirms snapshot serialization occurs before the sink call and the result is appended only after the awaited sink returns.

No module path can label a partial or unknown prefix as `complete`, `success`, hold7 pass, provider pass, or RC3 pass. `RETURNED_RAW`, `PARENT_FSYNC_CONFIRMED`, and `CALLBACK_ACKNOWLEDGED` remain distinct; even callback acknowledgement does not assert runner final-output durability or overall completion.

## 11. Required-check disposition

| # | Required item | Static disposition |
|---:|---|---|
| 1 | frozen identities and sole new report | PASS |
| 2 | AST, compile-only, imports/top-level/CLI | PASS |
| 3 | corrected-to-old approved-only reverse | PASS |
| 4 | `__all__`, constants, enums, dataclasses, protocol, hierarchy, signatures | PASS |
| 5 | M1–M6 and directory-fsync | PASS |
| 6 | all 122 points plus selector expansion, phase/state/commit | PASS |
| 7 | raw-vs-snapshot decode class and unchanged checks | PASS |
| 8 | real-directory/absence selector matrices | PASS |
| 9 | post-`mkdir` parent-fsync contract and no recovery | PASS |
| 10 | deferred factory no filesystem I/O | PASS |
| 11 | shared unique owner/session and stable callbacks | PASS |
| 12 | runner-created directory then single activation | PASS |
| 13 | owner states, concurrency, duplicate/reentrant rejection | PASS statically |
| 14 | provider intent/invoking/one thunk/mutually exclusive terminal | PASS statically |
| 15 | sink depends on durable returned raw | PASS statically |
| 16 | `_read_exact_file()` authoritative loop | PASS |
| 17 | raw uniqueness/SHA/fingerprint/raw-answer binding | PASS statically |
| 18 | snapshot SHA/decode/schema/66 fields/bindings | PASS statically |
| 19 | exact snapshot-byte splicing/no reserialization | PASS |
| 20 | 18/15/7 closed key sets | PASS |
| 21 | fixed paths and symlink/collision/race rejection | PASS in source; runtime semantics unvalidated |
| 22 | exclusive temp through cleanup-fsync order | PASS in source; runtime semantics unvalidated |
| 23 | partial/unknown/ack/complete separation | PASS in source |
| 24 | implementation/correction note consistency | PASS |
| 25 | no copied logic or second persistence/provider path | PASS |

## 12. Finding classification and limitations

### Source defects

None found in the fully reviewed static scope.

### Design ambiguities

The governing documents define the class/code matrix but do not authorize constructor-level runtime enforcement inside `PersistencePrimitiveError` or its subclasses. The base constructor therefore does not prevent an external caller from manually instantiating an illegal subclass/code combination. Adding enforcement would require a separate explicit design decision; it is not part of this review or the approved source correction. This is non-blocking here because every module-owned construction and selector expansion is statically conforming and no public API internally relies on an illegal pairing.

The earlier directory-parent-fsync ambiguity is closed by the frozen clarification and is not an outstanding ambiguity.

### Runtime-unvalidated properties

Real filesystem durability, crash consistency, directory-`fsync` support, hard-link/no-replace behavior, symlink/inode race behavior, concurrent callback scheduling, exception identity under actual runner execution, serializer behavior on runtime objects, and all provider/API behavior remain unvalidated. They must not be inferred from AST/compile success or this static decision.

## 13. Blocking findings

No definite source blocker or unresolved controlling-design blocker was found after completing all required static items. The runtime-unvalidated properties above do not become PASS claims and require a separately authorized no-API validator design stage.

## 14. Readiness

```text
ready_for_bounded_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_design_only
```

This readiness authorizes only the named bounded no-API validator design stage. It does not authorize validator execution, harness execution, provider/API/network access, a prospective observation, or any hold7/provider/RC3 pass claim.
