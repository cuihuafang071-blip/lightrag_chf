# prospective RC3 hold7 API observation persistence primitives directory-fsync error contract design clarification

## 1. Stage

```text
stage=prospective_RC3_hold7_API_observation_persistence_primitives_directory_fsync_error_contract_design_clarification_only
scope=_create_directory_no_replace_mkdir_success_then_parent_fsync_failure_only
python_modified=false
existing_file_modified=false
runtime_action_performed=false
```

This document is a narrow controlling design clarification. It neither performs nor authorizes any action outside the exact exception-contract gap identified below.

## 2. Frozen SHA

All required inputs matched exactly before this document was created:

| Input | Exact path | Required and observed SHA-256 |
|---|---|---|
| module | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `833bfb0a23e7bb21576b07746b86b2c9be149bc355e290297951825baf8038ad` |
| original design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design.md` | `b2a0849f85c27094a93c094378cf54b63b17f397d03323babab962d8c1f81f4c` |
| controlling Correction v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design_correction_v2.md` | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` |
| static review v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_complete_static_review_v2.md` | `0531447f392dc0a9945ca060b43199d206ff8ba3a23f7e6b56bc902d8c319628` |
| exception-mapping correction plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_correction_plan.md` | `b0d69b26da29521031ee7f73f5e381d048dc84dfeb68ca71cfde6c87acaebd17` |
| implementation v2 note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_implementation_v2_note.md` | `1f03ef4887fe6a6d2b66f00646724de84c577491dff6d08492a20fd67f098564` |

This document path was absent before creation. No existing file was modified, overwritten, or deleted.

## 3. Ambiguity being closed

The exception-mapping plan identified one unresolved reached-state contract in `_create_directory_no_replace()`:

```text
os.mkdir(path, 0o700) succeeded
-> the new directory name is visible in the parent namespace
-> _fsync_directory(parent) failed
```

Original design section 10.1 associated `PARENT_FSYNC_FAILED` with `PersistenceCommitUnknownError` after a hard-link final exists and expected the greatest reached `SinkCommitState`. This directory-creation path has no hard-link final and no applicable file/sink commit state. The existing source instead uses `PersistencePublicationError`, leaving class/code and reached-state semantics inconsistent. This clarification closes only that gap.

## 4. Authoritative clarification

For `_create_directory_no_replace()` only, when and only when `os.mkdir(path, 0o700)` has returned successfully and the immediately subsequent `_fsync_directory(parent)` raises:

1. Raise `PersistenceCommitUnknownError`.
2. Use exactly `PersistenceErrorCode.PARENT_FSYNC_FAILED`.
3. Preserve the caller-supplied phase:
   - sample-directory creation: `FailurePhase.INTENT_PUBLICATION`;
   - events-directory creation: `FailurePhase.RUN_DIRECTORY_CREATION`.
4. Set `commit_state=None` by omission or by an explicit semantically identical `None`.
5. `commit_state=None` means that no hard-link/file `SinkCommitState` applies. It does not mean that no namespace mutation occurred.
6. Do not use or synthesize `TEMP_WRITTEN`, `FINAL_LINK_PUBLISHED`, `PARENT_FSYNC_CONFIRMED`, or `CALLBACK_ACKNOWLEDGED` for this directory path.
7. Leave the newly visible directory exactly as it is. Do not unlink, remove, clean, retry `fsync`, call `mkdir` again, repair, resume, or continue the run.
8. The deferred owner must latch `FAILED` through the existing unchanged propagation/latching path.
9. The run ID is consumed permanently.
10. Directory visibility is not evidence of directory durability, sample completion, sink durability, or callback acknowledgement.
11. A future harness may report only the stable disposition `directory_namespace_commit_unknown`, or an explicitly frozen equivalent stable description. It must not report clean completion.

This rule is a narrow explicit override to original design section 10.1:

- after hard-link final publication, `PARENT_FSYNC_FAILED` remains a `PersistenceCommitUnknownError` carrying the greatest reached file/sink state;
- after successful `mkdir` followed by failed parent-directory `fsync`, `PARENT_FSYNC_FAILED` is also a `PersistenceCommitUnknownError`, but `commit_state` must be `None`.

The two cases are distinguished by reached-state domain, not by a new code or class.

## 5. Exception/code/phase/state table

| Applicable operation point | Exception class | Code | Phase | `commit_state` | Reached-state meaning | Required disposition |
|---|---|---|---|---|---|---|
| Sample directory: `mkdir` succeeded, parent `fsync` failed | `PersistenceCommitUnknownError` | `PARENT_FSYNC_FAILED` | `INTENT_PUBLICATION` | `None` | Directory name is visible; namespace durability is unknown; no file/sink state applies | owner `FAILED`; run ID consumed; stop |
| Events directory: `mkdir` succeeded, parent `fsync` failed | `PersistenceCommitUnknownError` | `PARENT_FSYNC_FAILED` | `RUN_DIRECTORY_CREATION` | `None` | Directory name is visible; namespace durability is unknown; no file/sink state applies | owner `FAILED`; run ID consumed; stop |
| Immutable file final link exists, first parent `fsync` failed | `PersistenceCommitUnknownError` | `PARENT_FSYNC_FAILED` | exact frozen publisher parent-fsync phase | `FINAL_LINK_PUBLISHED` | File final name exists; parent durability is unknown | unchanged existing contract |

The third row is shown only to make the narrow section-10.1 override unambiguous. It does not modify the hard-link publisher contract.

## 6. Lifecycle and partial-prefix interpretation

The successful `mkdir` is an irreversible observed namespace step for this run, even though its parent-directory durability is unknown. The honest prefix therefore contains a visible, unresolved directory mutation.

The only permitted interpretation is:

```text
directory_namespace_commit_unknown
```

Consequences:

- the owner transitions to and permanently remains `FAILED` through existing latching;
- the directory is preserved as evidence of the partial/unknown prefix;
- the run ID cannot be retried, reused, repaired, or resumed;
- no later intent, provider invocation, sink action, sample, final result, completion manifest, or callback acknowledgement may be inferred or initiated;
- visibility must not be promoted to durability;
- this state is not partial success, clean completion, a completed sample, a hold7 result, or RC3 readiness.

## 7. Exact future source delta

### 7.1 Line 1274 class-only correction

In `_create_directory_no_replace()`, at the sole construction reached after successful `os.mkdir` and failed `_fsync_directory(parent)`, the later source correction may make exactly this semantic delta:

```text
before:
PersistencePublicationError(
    code=PersistenceErrorCode.PARENT_FSYNC_FAILED,
    phase=phase,
)

after:
PersistenceCommitUnknownError(
    code=PersistenceErrorCode.PARENT_FSYNC_FAILED,
    phase=phase,
)
```

The code remains `PARENT_FSYNC_FAILED`; `phase` remains the caller-provided phase; `commit_state` remains the default `None`; exception chaining and control flow remain unchanged. No cleanup, retry, new branch, state assignment, or filesystem operation may be added.

### 7.2 One-time source-correction closure

The exception-mapping plan's uniquely determined M1–M6 remain valid without alteration:

- M1: four `INVALID_BASE_DIRECTORY` class corrections;
- M2: three `RUN_DIRECTORY_IDENTITY_CHANGED` class corrections;
- M3: direct `RAW_EVENT_HASH_MISMATCH` binding-to-hash class corrections;
- M4: caller-specific raw-event versus snapshot decode exception-class selection;
- M5: caller-specific `_require_real_directory` exception-class selection;
- M6: generic-publisher versus nonpublisher `_require_absent` exception-class selection.

The complete future Python delta is exactly:

```text
exception-mapping-plan M1–M6
+ line 1274 PersistencePublicationError -> PersistenceCommitUnknownError
```

No other Python line, class, code, phase, commit state, propagation path, or behavior is included.

## 8. Protected unchanged surfaces

This clarification and the future source correction must not change:

- any enum, error code, exception class, dataclass field, public API, or `__all__` member;
- `_create_directory_no_replace()` filesystem sequence, `mkdir` mode, parent selection, checks, or propagation flow;
- hard-link publisher steps, file/sink commit-state semantics, temp handling, cleanup, inode/SHA checks, or fsync order;
- callback signatures, shared owner/session design, state-machine transitions, latching implementation, provider thunk, classifier, or provider logic;
- snapshot schema, decoding order, SHA-before-decode rule, byte splicing, raw-answer binding, or post-controller schema;
- artifact paths/layout, hold7 identity/order/order SHA, controller, taxonomy, evaluation, runner, harness, or implementation note;
- any existing source, design, review, plan, note, or artifact in this design-clarification stage.

The correct `_read_exact_file()` loop and its indentation are unrelated and remain outside the source-correction scope except for the already frozen M3 exception-class-only points around it.

## 9. Blocking findings

No blocking ambiguity remains for the narrowly bounded exception-mapping source correction. This clarification uniquely fixes the class/code/phase/commit-state contract for successful directory creation followed by failed parent-directory `fsync` without adding a new public or persistence surface.

This is design readiness only. It does not claim that Python has been corrected, imported, compiled, tested, validated, or executed, and it does not validate filesystem runtime semantics.

## 10. Readiness

```text
ready_for_bounded_prospective_RC3_hold7_API_observation_persistence_primitives_exception_mapping_source_correction_only
```

Stop after this document. Do not enter source correction automatically.
