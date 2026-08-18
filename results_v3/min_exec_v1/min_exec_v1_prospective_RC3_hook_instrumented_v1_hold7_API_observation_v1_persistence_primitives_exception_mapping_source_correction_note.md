# prospective RC3 hold7 API observation persistence primitives exception-mapping source correction note

## 1. Stage

```text
stage=bounded_prospective_RC3_hold7_API_observation_persistence_primitives_exception_mapping_source_correction_only
scope=exception_mapping_plan_M1_through_M6_plus_directory_fsync_class_only
module_executed=false
validation_performed=false
```

This stage implements the complete approved exception-mapping correction once and stops. It is not a static-review or validation result.

## 2. Frozen inputs

All required identities matched before modification:

| Frozen input | Exact path | Required and observed SHA-256 |
|---|---|---|
| current module | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `833bfb0a23e7bb21576b07746b86b2c9be149bc355e290297951825baf8038ad` |
| exception-mapping plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_correction_plan.md` | `b0d69b26da29521031ee7f73f5e381d048dc84dfeb68ca71cfde6c87acaebd17` |
| directory-fsync clarification | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_directory_fsync_error_contract_design_clarification.md` | `abb2dcc404c79fb96834b78506dc4306f83077faf2b67531fccb1b672ee72a2a` |
| original design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design.md` | `b2a0849f85c27094a93c094378cf54b63b17f397d03323babab962d8c1f81f4c` |
| controlling Correction v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design_correction_v2.md` | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` |
| static review v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_complete_static_review_v2.md` | `0531447f392dc0a9945ca060b43199d206ff8ba3a23f7e6b56bc902d8c319628` |
| implementation v2 note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_implementation_v2_note.md` | `1f03ef4887fe6a6d2b66f00646724de84c577491dff6d08492a20fd67f098564` |

The correction-note target was absent before creation.

## 3. Modified and created files

Modified exactly:

```text
results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py
```

Created exactly:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_source_correction_note.md
```

No other existing file was modified, overwritten, or deleted. No other file or directory was created.

## 4. M1–M6 actual modifications

### M1 — `INVALID_BASE_DIRECTORY`

Four direct constructions changed class only:

| Function / corrected-source line | Before | After |
|---|---|---|
| `plan_fresh_isolated_run_directory`, 1113 | `PersistenceIdentityError` | `PersistenceFreshnessError` |
| same, 1118 | `PersistenceIdentityError` | `PersistenceFreshnessError` |
| `_require_exact_layout`, 1146 | `PersistenceIdentityError` | `PersistenceFreshnessError` |
| same, 1155 | `PersistenceIdentityError` | `PersistenceFreshnessError` |

Every code remains `INVALID_BASE_DIRECTORY`; every phase remains `PREFLIGHT`; `commit_state` remains the default `None`.

### M2 — `RUN_DIRECTORY_IDENTITY_CHANGED`

Three direct constructions changed class only:

| Function / corrected-source line | Before | After | Phase preserved |
|---|---|---|---|
| `_activate_runner_created_fresh_run_directory`, 2611 | `PersistenceIdentityError` | `PersistenceFreshnessError` | `RUN_DIRECTORY_CREATION` |
| `create_deferred_persistence_callbacks`, 2719 | `PersistenceIdentityError` | `PersistenceFreshnessError` | `PREFLIGHT` |
| same, 2728 | `PersistenceIdentityError` | `PersistenceFreshnessError` | `PREFLIGHT` |

The code and default `commit_state=None` remain unchanged.

### M3 — direct `RAW_EVENT_HASH_MISMATCH`

Five direct constructions changed from `PersistenceBindingError` to `PersistenceHashMismatchError`:

| Function / corrected-source line | Context |
|---|---|
| `_read_exact_file`, 1636 | opened descriptor identity mismatch |
| same, 1648 | read `OSError` conversion |
| `_load_unique_raw_return_binding`, 1745 | returned-event closed key-set mismatch |
| same, 1787 | returned-event field/binding mismatch |
| same, 1807 | other-sample `lstat` error object |

All retain code `RAW_EVENT_HASH_MISMATCH`, phase `POST_CONTROLLER_BINDING` after caller expansion, existing exception chaining, and existing control flow.

### M4 — `_decode_json_bytes`

The private helper now has the required keyword-only selector:

```python
def _decode_json_bytes(
    *,
    payload: bytes,
    utf8_code: PersistenceErrorCode,
    json_code: PersistenceErrorCode,
    phase: FailurePhase,
    error_class: type[PersistencePrimitiveError],
) -> dict[str, Any]
```

Its three error constructions—UTF-8 failure, JSON/duplicate/nonfinite failure, and non-object top level—now instantiate `error_class` while preserving `utf8_code`, `json_code`, `phase`, checks, and exception chaining.

All call points are explicit:

| Corrected-source call line | Input role | `error_class` |
|---|---|---|
| 1721 | primary raw event | `PersistenceHashMismatchError` |
| 1818 | other-sample raw event | `PersistenceHashMismatchError` |
| 1866 | runner snapshot | `PersistenceSerializationError` |

No decode order, duplicate-key rejection, nonfinite rejection, or top-level-object check changed.

### M5 — `_require_real_directory`

The private helper now has exactly two required keyword-only selectors:

```python
missing_error_class: type[PersistencePrimitiveError]
symlink_error_class: type[PersistencePrimitiveError]
```

The preconstructed `lstat` error and both missing/non-directory raises use `missing_error_class`; the symlink raise uses `symlink_error_class`. All call points are explicit:

| Corrected-source call line | Role | Missing/non-directory class | Symlink class |
|---|---|---|---|
| 856 | generic immutable publisher parent | `PersistencePublicationError` | `PersistencePublicationError` |
| 1167 | preflight base | `PersistenceFreshnessError` | `PersistenceFreshnessError` |
| 1244 | directory helper parent | `PersistencePublicationError` | `PersistenceFreshnessError` |
| 2616 | activation base | `PersistenceFreshnessError` | `PersistenceFreshnessError` |
| 2634 | activation run directory | `PersistenceFreshnessError` | `PersistenceFreshnessError` |

The supplied codes, phases, `lstat`, missing/non-directory distinction, symlink check, and returned `stat_result` are unchanged.

### M6 — `_require_absent`

The private helper now has exactly one required keyword-only selector:

```python
error_class: type[PersistencePrimitiveError]
```

Its preconstructed `lstat` error, symlink raise, and exists raise all instantiate that class. All call points are explicit:

| Corrected-source call line(s) | Role | `error_class` |
|---|---|---|
| 864, 870 | generic publisher temp/final precheck | `PersistencePublicationError` |
| 1175, 1181 | preflight run/receipt | `PersistenceFreshnessError` |
| 1252 | directory helper target | `PersistenceFreshnessError` |
| 1489, 1495 | mutually exclusive terminal final/temp checks | `PersistenceFreshnessError` |
| 1684 | raw-terminal temp uniqueness check | `PersistenceFreshnessError` |
| 2643, 2649, 2655 | activation module-owned path checks | `PersistenceFreshnessError` |

The exists codes, `ARTIFACT_SYMLINK` code, phases, absence logic, and no-follow behavior are unchanged.

## 5. Directory-fsync actual modification

In `_create_directory_no_replace`, after successful `os.mkdir(path, 0o700)` and failure of `_fsync_directory(parent)`, the corrected construction at line 1289 is:

```python
raise PersistenceCommitUnknownError(
    code=PersistenceErrorCode.PARENT_FSYNC_FAILED,
    phase=phase,
) from exc
```

Only the class changed from `PersistencePublicationError` to `PersistenceCommitUnknownError`. The code, caller phase, implicit `commit_state=None`, exception chaining, and control flow are unchanged. No cleanup, retry, state operation, second `mkdir`, or second `fsync` was added.

## 6. Private helper signatures and call-point closure

The only signature changes are the M4–M6 required private keyword-only parameters. The exact call counts are:

```text
_decode_json_bytes:       3 calls = 2 HashMismatch + 1 Serialization
_require_real_directory: 5 calls = exact M5 matrix above
_require_absent:         11 calls = 2 Publication + 9 Freshness
```

No public signature or callback signature changed. No default was added to any selector, so every internal class choice is explicit.

## 7. Protected unchanged surfaces

Text-level diff inspection confirmed no approved change outside exception-class selection and required private selector plumbing. In particular, unchanged:

- `PersistencePrimitiveError` and every subclass constructor;
- all error codes, phases, and explicit commit states;
- public API, `__all__`, enums, dataclasses, protocols, and callback contracts;
- deferred activation and provider/sink state machines;
- filesystem calls and their order, flags, modes, link/fsync/cleanup operations;
- snapshot SHA-before-decode order, decoder checks, schema, byte splicing, and artifact layout;
- hold7 IDs/order/order SHA, runner, controller, taxonomy, evaluation, and provider logic.

The `_read_exact_file()` loop remains byte-structurally unchanged apart from preceding line-number displacement caused by approved parameter lines:

```python
while True:
    chunk = os.read(fd, 1024 * 1024)
    if not chunk:
        break
    chunks.append(chunk)
```

Its indentation, fd handling, `finally`, close, and returned bytes were not modified. Only the two approved surrounding exception classes changed under M3.

## 8. New module SHA

```text
66481b1aebb00d05f52302534d164d431e808298388b2f0c841a80d8fdfe4f05
```

The corrected module is 95,664 bytes and 2,753 lines.

## 9. Reverse reconstruction of old SHA

A read-only standard-library text procedure held the corrected source in memory, reversed only:

- M1's four class selections;
- M2's three class selections;
- M3's five direct class selections;
- M4's selector signature/body and three call arguments;
- M5's two selector parameters, four helper constructor selections, and all five call-site pairs;
- M6's selector parameter, three helper constructor selections, and all eleven call arguments;
- the one directory-fsync class selection.

It created no reverse file. The reconstructed in-memory bytes were exactly 94,270 bytes and 2,725 lines, with SHA-256:

```text
833bfb0a23e7bb21576b07746b86b2c9be149bc355e290297951825baf8038ad
```

This exactly equals the frozen old module identity. The exact in-memory unified diff contained only the approved closure.

## 10. Items not executed

- No module import or execution.
- No AST, `compile`, `py_compile`, test, pytest, validator, fake callable, or failure injection.
- No harness, dry-run, replay, provider/API/network/retrieval/generation operation.
- No run directory, persistence artifact, mock artifact, receipt, or manifest.
- No environment variable, `.env`, secret, credential, endpoint, or provider configuration read.
- No formatting, refactor, controller/snapshot/callback/publisher-flow change, or automatic static-review transition.

Checks were limited to exact-path SHA/stat/status/diff/diff-check, source text inspection, modification-point counts, new-module SHA, and in-memory reverse reconstruction.

## 11. Blocking findings

No blocker was found within the strictly bounded source-correction stage. The applied text diff is closed to M1–M6 plus the clarified directory-fsync class-only correction, and the old SHA was reconstructed exactly in memory.

This finding does not claim syntax, import, runtime, filesystem, state-machine, or validation correctness. Those remain for a separately authorized complete static review v3 and later stages.

## 12. Readiness

```text
ready_for_prospective_RC3_hold7_API_observation_persistence_primitives_complete_static_review_v3_only
```

Stop after this note. Do not enter static review automatically.
