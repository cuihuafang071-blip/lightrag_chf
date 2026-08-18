# Bounded prospective RC3 hold7 API observation persistence primitives implementation v2 note

## 1. Stage and stop point

- Task: `bounded prospective RC3 hold7 persistence primitives implementation v2`.
- Sole stage: `bounded_prospective_RC3_hold7_API_observation_persistence_primitives_implementation_only`.
- Scope completed here: one independent persistence-primitives Python module and this implementation note only.
- Stop point: immediately after creation and permitted static file/text checks. No static review, validation, import, compilation, harness construction, provider/API call, or execution follows from this note.
- This is an implementation handoff, not a validation or clean-completion claim.

## 2. Frozen input identities checked before creation

All seven required SHA-256 identities were rechecked before the source file was created and matched exactly:

| Frozen input | Required and observed SHA-256 |
|---|---|
| runner (`run_evidence_constrained_path_tests_v3.py`) | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` |
| architecture design | `8f06c5d1a953bd51e3f9672bf958c37956c5c6a2fc25bc0496f4f5dd94b11702` |
| implementation/no-API plan | `9ae54c345ae0988b3a594d510595d9ead679c715b4a5a7e5c43547939d723bed` |
| runner sink/serializer static review | `c3753cdb4e7421aec50447da73013a312486a0ddb89fa18bcd894b2e0ca83ac1` |
| failed implementation note | `caeaac95e14c774cebb158377250f08008d9c1c7ea7d9eb31d50524d5ad30245` |
| original interface design | `b2a0849f85c27094a93c094378cf54b63b17f397d03323babab962d8c1f81f4c` |
| controlling Correction v2 | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` |

Correction v2 controls every conflict with the original interface design. At runtime, `ApprovedIdentityHashes.interface_design_sha256` is required to equal the Correction v2 SHA-256, `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e`; it does not represent the original interface-design SHA.

## 3. Created files and source identity

Only these two previously absent files were created:

1. `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py`
   - final implementation SHA-256: `833bfb0a23e7bb21576b07746b86b2c9be149bc355e290297951825baf8038ad`
2. `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_implementation_v2_note.md`
   - this note's SHA-256 is intentionally reported in the external handoff after the file is closed; embedding its own digest would be self-referential.

No existing file was modified, overwritten, or deleted.

## 4. Module identity and ownership boundary

- Exact module file: `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py`.
- Module name when a future authorized harness imports it: `results_v3.min_exec_v1.prospective_rc3_hold7_api_observation_persistence_primitives_v1`.
- The module is a small independent persistence layer. It is not, and must not become, the future complete API harness.
- It owns only: frozen hold7 identity checks; fresh-run planning/preflight claim representation; deferred binding to the runner-created directory; provider lifecycle event persistence; raw-return lookup and unique binding; exact snapshot-byte commitment; canonical outer artifact construction; atomic no-replace publication; lifecycle views; stable persistence errors.
- It does not own provider configuration, provider selection, exception policy, request construction, request-fingerprint computation, runner invocation, controller processing, answer parsing, completion/terminal manifests, clean-completion adjudication, receipt production, validation, retry, resume, repair, or execution orchestration.
- It neither calls nor reimplements controller, taxonomy, citation, typed, relation, scope, semantic-boundary, RC3 occurrence, evaluation, retrieval, provider-wrapper, or answer-parser logic.

## 5. Complete public API

### 5.1 Public constants

| Name | Type and frozen value |
|---|---|
| `OBSERVATION_STAGE` | `str = "bounded_prospective_RC3_hold7_API_observation_v1"` |
| `PERSISTENCE_EVENT_SCHEMA_VERSION` | `str = "prospective_rc3_persistence_event_v1"` |
| `POST_CONTROLLER_RECORD_SCHEMA_VERSION` | `str = "prospective_rc3_post_controller_record_v1"` |
| `SNAPSHOT_SCHEMA_VERSION` | `str = "evidence_question_result_snapshot_v1"` |
| `SOURCE_MAP_VERSION` | `str = "evidence_question_result_source_map_v1"` |
| `FROZEN_HOLD7_SAMPLE_IDS` | `tuple[str, ...] = ("P30_NEW_01", "QV3_006", "P30_NEW_04", "QV3_013", "P30_NEW_03", "QV3_019", "P30_NEW_05")` |
| `FROZEN_HOLD7_ORDER_SHA256` | `str = "4a42190803d70e224075f4d48364dd6482a0967613d9c158fff44c68e809197d"` |
| `PROVIDER_ATTEMPT_BUDGET` | `int = 7` |
| `RUN_DIRECTORY_PREFIX` | `str = "prospective_RC3_hook_instrumented_v1_hold7_API_observation_"` |
| `IMMUTABLE_TEMP_SUFFIX` | `str = ".tmp"` |

### 5.2 Public enums

- `ProviderEventState(str, Enum)`: `UNSTARTED="unstarted"`, `INTENT="intent"`, `INVOKING="invoking"`, `RETURNED_RAW="returned_raw"`, `FAILED="failed"`, `UNKNOWN="unknown"`.
- `SinkCommitState(str, Enum)`: `TEMP_WRITTEN="temp_written"`, `FINAL_LINK_PUBLISHED="final_link_published"`, `PARENT_FSYNC_CONFIRMED="parent_fsync_confirmed"`, `CALLBACK_ACKNOWLEDGED="callback_acknowledged"`.
- `ProviderTerminalCode(str, Enum)`: `DEFINITIVE_FAILURE="provider_definitive_failure"`, `TIMEOUT_UNKNOWN="provider_timeout_unknown"`, `CANCELLATION_UNKNOWN="provider_cancellation_unknown"`, `CONNECTION_UNKNOWN="provider_connection_unknown"`, `ACKNOWLEDGEMENT_UNKNOWN="provider_acknowledgement_unknown"`, `UNCLASSIFIED_UNKNOWN="provider_unclassified_unknown"`.
- `DeferredActivationState(str, Enum)`: `UNACTIVATED="unactivated"`, `ACTIVE="active"`, `FAILED="failed"`.
- `FailurePhase(str, Enum)`: `PREFLIGHT`, `RUN_DIRECTORY_CREATION`, `INTENT_PUBLICATION`, `INVOKING_PUBLICATION`, `PROVIDER_FAILED`, `PROVIDER_UNKNOWN`, `RAW_TEMP_WRITE`, `RAW_FINAL_LINK`, `RAW_PARENT_FSYNC`, `RAW_CALLBACK_RETURN`, `CONTROLLER_OR_ANSWER_PROCESSING`, `SNAPSHOT_SERIALIZATION`, `POST_CONTROLLER_BINDING`, `SINK_TEMP_WRITE`, `SINK_FINAL_LINK`, `SINK_PARENT_FSYNC`, `SINK_CALLBACK_ACK`, `RUNNER_FINAL_WRITE`, `RUNNER_FINAL_DURABILITY`, `OPERATION_COUNT_VALIDATION`, `TERMINAL_MANIFEST_WRITE`, and `COMPLETION_MANIFEST_WRITE`, with each value equal to its lowercase name.
- `PersistenceErrorCode(str, Enum)`: `INVALID_BASE_DIRECTORY`, `INVALID_FROZEN_RUN_ID`, `INVALID_STAGE`, `INVALID_IDENTITY_HASH`, `RUN_DIRECTORY_NOT_FRESH`, `RUN_DIRECTORY_MISSING`, `RUN_DIRECTORY_SYMLINK`, `RUN_DIRECTORY_IDENTITY_CHANGED`, `ARTIFACT_FINAL_EXISTS`, `ARTIFACT_TEMP_EXISTS`, `ARTIFACT_SYMLINK`, `SAMPLE_IDENTITY_INVALID`, `SEQUENCE_OUT_OF_ORDER`, `REQUEST_FINGERPRINT_INVALID`, `PROVIDER_STATE_CONFLICT`, `PROVIDER_CLASSIFICATION_INVALID`, `PROVIDER_RETURN_INVALID`, `CANONICAL_SERIALIZATION_FAILED`, `TEMP_CREATE_FAILED`, `TEMP_WRITE_FAILED`, `TEMP_FSYNC_FAILED`, `FINAL_LINK_FAILED`, `FINAL_LINK_COLLISION`, `PARENT_FSYNC_FAILED`, `TEMP_CLEANUP_FAILED`, `CLEANUP_PARENT_FSYNC_FAILED`, `RAW_BINDING_MISSING`, `RAW_BINDING_DUPLICATE`, `RAW_BINDING_CONSUMED`, `RAW_EVENT_HASH_MISMATCH`, `RAW_ANSWER_HASH_MISMATCH`, `SNAPSHOT_SHA_INVALID`, `SNAPSHOT_SHA_MISMATCH`, `SNAPSHOT_UTF8_INVALID`, `SNAPSHOT_JSON_INVALID`, `SNAPSHOT_SCHEMA_MISMATCH`, `SNAPSHOT_SOURCE_MAP_MISMATCH`, `SNAPSHOT_SAMPLE_MISMATCH`, `SINK_STATE_CONFLICT`, `POST_CONTROLLER_COMMIT_UNKNOWN`, `DEFERRED_ACTIVATION_CONCURRENT`, `DEFERRED_OWNER_FAILED`, and `SINK_BEFORE_ACTIVATION`, with each value equal to its lowercase name.

### 5.3 Public immutable dataclasses

All are `@dataclass(frozen=True, slots=True)`:

| Class | Exact fields |
|---|---|
| `FrozenSampleIdentity` | `sequence: int`; `sample_id: str` |
| `SampleRequestIdentity` | `sample: FrozenSampleIdentity`; `request_fingerprint: str` |
| `Hold7RunLayout` | `base_directory: Path`; `frozen_run_id: str`; `run_directory: Path`; `events_directory: Path`; `run_opened_path: Path`; `pre_provider_stop_receipt_path: Path` |
| `FreshRunDirectoryClaim` | `layout: Hold7RunLayout`; `base_directory_device: int`; `base_directory_inode: int` |
| `ApprovedIdentityHashes` | `runner_sha256: str`; `architecture_design_sha256: str`; `implementation_plan_sha256: str`; `runner_static_review_sha256: str`; `failed_implementation_note_sha256: str`; `interface_design_sha256: str`; `persistence_module_sha256: str`; `harness_sha256: str`; `invocation_manifest_sha256: str`; `hold7_input_sha256: str`; `controller_sha256: str`; `taxonomy_sha256: str`; `evaluation_sha256: str`; `protocol_sha256: str`; `provider_wrapper_sha256: str` |
| `ProviderFailureDisposition` | `state: ProviderEventState`; `code: ProviderTerminalCode` |
| `SampleLifecycleView` | `identity: FrozenSampleIdentity`; `provider_state: ProviderEventState`; `sink_commit_state: SinkCommitState | None`; `callback_acknowledged: bool`; `raw_event_sha256: str | None`; `record_snapshot_sha256: str | None` |
| `RunLifecycleView` | `activation_state: DeferredActivationState`; `owner_failure_code: PersistenceErrorCode | None`; `owner_provider_terminal_code: ProviderTerminalCode | None`; `owner_failure_phase: FailurePhase | None`; `owner_failure_commit_state: SinkCommitState | None`; `samples: tuple[SampleLifecycleView, ...]` |

### 5.4 Public callable types and protocol

```text
ProviderInvokeOnce = Callable[[], Awaitable[str]]
ProviderCallEnvelope = Callable[[str, int, str, ProviderInvokeOnce], Awaitable[str]]
PostControllerRecordSink = Callable[[str, int, bytes, str], Awaitable[None]]

class ProviderExceptionClassifier(Protocol):
    def __call__(
        self,
        exception: BaseException,
        /,
    ) -> ProviderFailureDisposition: ...
```

The produced sink therefore directly satisfies the frozen runner contract `Callable[[str, int, bytes, str], Awaitable[None]]`. Callback positional arguments are not changed and no adapter is inserted into the runner.

### 5.5 Public exception hierarchy

`PersistencePrimitiveError(RuntimeError)` has keyword-only constructor `(*, code: PersistenceErrorCode, phase: FailurePhase, commit_state: SinkCommitState | None = None) -> None` and read-only properties `code`, `phase`, and `commit_state`. Its direct public subclasses are:

- `PersistenceIdentityError`
- `PersistenceFreshnessError`
- `PersistenceOrderError`
- `PersistenceStateConflictError`
- `PersistenceHashMismatchError`
- `PersistenceBindingError`
- `PersistenceSerializationError`
- `PersistencePublicationError`
- `PersistenceCommitUnknownError`

### 5.6 Public owner and functions

| API | Sync/async | Exact signature and result |
|---|---|---|
| `DeferredHold7PersistenceCallbacks.provider_call_envelope` | sync, no I/O | `(self) -> ProviderCallEnvelope`; returns the same stored bound callback on every call |
| `DeferredHold7PersistenceCallbacks.post_controller_record_sink` | sync, no I/O | `(self) -> PostControllerRecordSink`; returns the same stored bound callback on every call |
| `DeferredHold7PersistenceCallbacks.lifecycle_view` | sync, in-memory only | `(self) -> RunLifecycleView`; valid before activation, while active, and after failure |
| produced provider envelope | async | `(sample_id: str, sequence: int, request_fingerprint: str, invoke_once: ProviderInvokeOnce) -> str` |
| produced post-controller sink | async | `(sample_id: str, sequence: int, record_snapshot_json: bytes, record_snapshot_sha256: str) -> None` |
| `hold7_sample_identity` | sync | `(*, sequence: int, sample_id: str) -> FrozenSampleIdentity` |
| `sample_request_identity` | sync | `(*, sequence: int, sample_id: str, request_fingerprint: str) -> SampleRequestIdentity` |
| `plan_fresh_isolated_run_directory` | sync, pure/no I/O | `(*, base_directory: Path, frozen_run_id: str) -> Hold7RunLayout` |
| `preflight_fresh_isolated_run_directory` | sync, read-only I/O | `(*, layout: Hold7RunLayout) -> FreshRunDirectoryClaim` |
| `create_deferred_persistence_callbacks` | sync, no filesystem I/O | `(*, claim: FreshRunDirectoryClaim, stage: str, approved_identity_hashes: ApprovedIdentityHashes, exception_classifier: ProviderExceptionClassifier) -> DeferredHold7PersistenceCallbacks` |

Direct owner construction is deliberately blocked by a private factory token. The public construction path is only `create_deferred_persistence_callbacks(...)`.

### 5.7 Exact `__all__`

```text
OBSERVATION_STAGE
PERSISTENCE_EVENT_SCHEMA_VERSION
POST_CONTROLLER_RECORD_SCHEMA_VERSION
SNAPSHOT_SCHEMA_VERSION
SOURCE_MAP_VERSION
FROZEN_HOLD7_SAMPLE_IDS
FROZEN_HOLD7_ORDER_SHA256
PROVIDER_ATTEMPT_BUDGET
RUN_DIRECTORY_PREFIX
IMMUTABLE_TEMP_SUFFIX
ProviderEventState
SinkCommitState
ProviderTerminalCode
FailurePhase
PersistenceErrorCode
DeferredActivationState
FrozenSampleIdentity
SampleRequestIdentity
Hold7RunLayout
FreshRunDirectoryClaim
ApprovedIdentityHashes
ProviderFailureDisposition
SampleLifecycleView
RunLifecycleView
ProviderInvokeOnce
ProviderCallEnvelope
PostControllerRecordSink
ProviderExceptionClassifier
PersistencePrimitiveError
PersistenceIdentityError
PersistenceFreshnessError
PersistenceOrderError
PersistenceStateConflictError
PersistenceHashMismatchError
PersistenceBindingError
PersistenceSerializationError
PersistencePublicationError
PersistenceCommitUnknownError
DeferredHold7PersistenceCallbacks
hold7_sample_identity
sample_request_identity
plan_fresh_isolated_run_directory
preflight_fresh_isolated_run_directory
create_deferred_persistence_callbacks
```

## 6. Deferred activation implementation mapping

The implementation resolves the runner timing cycle without modifying the runner:

1. A future authorized harness computes the pure layout and performs the read-only fresh-directory preflight before runner invocation.
2. It calls `create_deferred_persistence_callbacks(...)` before `async_main()`. The factory validates only in-memory types/identities and performs no filesystem I/O.
3. The owner captures one claim, one exception classifier, and one pair of stable bound callbacks. Both callbacks share the same owner and eventual private `_Hold7PersistenceSession`.
4. The future harness obtains `owner.provider_call_envelope()` and `owner.post_controller_record_sink()` before calling `async_main()`.
5. Inside `async_main()`, the unchanged runner creates the output/run directory through its existing fresh-output preparation.
6. Only the first frozen sample's first provider-envelope call may transition `UNACTIVATED` toward activation. It verifies the base directory device/inode claim, requires the runner-created run directory, rejects symlinks/collisions, creates only the fixed `events` child, durably publishes `run_opened.json`, creates the single private session, and transitions to `ACTIVE`.
7. The same provider call then durably publishes intent before proceeding to invoking.

Activation states are exactly `UNACTIVATED`, `ACTIVE`, and `FAILED`. There is no path from `FAILED`, no second session, and no retry/resume/repair method. A non-first identity, duplicate/reentrant activation, or concurrent first activation latches permanent failure. Concurrent first activation uses stable code `DEFERRED_ACTIVATION_CONCURRENT` at phase `RUN_DIRECTORY_CREATION`. Any later owner use after a latched failure raises `DEFERRED_OWNER_FAILED` with the retained failure phase/commit state. Sink use while unactivated latches `SINK_BEFORE_ACTIVATION` at `POST_CONTROLLER_BINDING`; the sink never activates.

`lifecycle_view()` is usable at all times. Before activation it returns seven `UNSTARTED` sample views; while active it reflects the private session; after failure it exposes the latched code or provider terminal code, phase, commit state, and sample prefix without I/O.

## 7. Provider and sink state/order implementation

For each one-based sample identity in the fixed hold7 tuple, provider flow is strictly:

```text
UNSTARTED
  -> durable 01_intent.json -> INTENT
  -> durable 02_invoking.json -> INVOKING
  -> exactly one await invoke_once()
  -> exactly one mutually exclusive terminal:
       durable 03_returned_raw.json -> RETURNED_RAW -> return identical str
       durable 03_failed.json       -> FAILED       -> re-raise provider exception
       durable 03_unknown.json      -> UNKNOWN      -> re-raise/fail closed
```

- Intent is durable before invoking; invoking is durable before the thunk.
- `invoke_once` is awaited exactly once and is never retried or regenerated.
- The returned raw value must be a nonempty exact `str`; it is not normalized, transformed, replaced, or parsed.
- Before any terminal publish, all three terminal final/temp names are checked absent. Returned/failed/unknown are mutually exclusive.
- A failed or unknown provider terminal permanently closes the owner and cannot advance to another sample.
- The next provider sequence advances only after the current post-controller sink has reached `CALLBACK_ACKNOWLEDGED`.

Sink flow is strictly:

```text
durable RETURNED_RAW binding required
  -> exact input bytes SHA check
  -> UTF-8/JSON/schema/source-map/sample/raw-answer binding checks
  -> canonical outer record built by raw byte-splicing
  -> TEMP_WRITTEN
  -> FINAL_LINK_PUBLISHED
  -> PARENT_FSYNC_CONFIRMED
  -> CALLBACK_ACKNOWLEDGED
  -> next one-based sample enabled
```

The sink cannot activate, cannot operate without durable `returned_raw`, cannot consume a raw binding twice, and cannot acknowledge before parent fsync confirmation.

## 8. Snapshot binding and canonical byte-splicing

The sink first requires `record_snapshot_json` to be exact `bytes` and the supplied digest to be a lowercase 64-hex SHA-256. It recomputes SHA-256 over the exact input bytes before any UTF-8 decode or JSON parsing and fails closed on mismatch. Only then does it reject malformed UTF-8, duplicate JSON keys, non-finite constants, non-object JSON, schema/source-map mismatch, record key-set/order mismatch, sample mismatch, and raw-answer mismatch.

The module does not reserialize the runner snapshot. The exact `record_snapshot_json` bytes are inserted as the value of top-level key `record_snapshot` by `_json_object_with_raw_value_bytes`. All other outer keys are canonical JSON (`ensure_ascii=False`, sorted keys, compact separators, no NaN), and `event_payload_sha256` is computed over the canonical outer object without that field while retaining the identical raw snapshot bytes.

The post-controller artifact has this exact closed top-level field set:

```text
approved_nonsecret_identity_hashes: object
event_payload_sha256: lowercase SHA-256 string
event_type: fixed "post_controller_record"
failure_phase: null
frozen_run_id: string
operation_counts: object
raw_answer_sha256: lowercase SHA-256 string
raw_event_sha256: lowercase SHA-256 string
record_snapshot: exact runner-supplied JSON bytes as a JSON object value
record_snapshot_sha256: lowercase SHA-256 string
request_fingerprint: lowercase SHA-256 string
sample_id: frozen string
sample_status: fixed "post_controller_record"
schema_version: fixed POST_CONTROLLER_RECORD_SCHEMA_VERSION
sequence: one-based integer
snapshot_schema_version: fixed SNAPSHOT_SCHEMA_VERSION
source_map_version: fixed SOURCE_MAP_VERSION
stage: fixed OBSERVATION_STAGE
```

`approved_nonsecret_identity_hashes` is the exact 15-key object represented by `ApprovedIdentityHashes`. `operation_counts` is the exact seven-key closed object below; every child has exactly `value`, `basis`, `scope`, and `evidence_refs`, and `scope` is fixed to `"sample"`:

| Key | value | basis | evidence_refs |
|---|---:|---|---|
| `provider_attempt_count` | `1` | `"observed_event"` | `events/{sequence:03d}_{sample_id}/01_intent.json` |
| `provider_invocation_count` | `1` | `"observed_event"` | `events/{sequence:03d}_{sample_id}/02_invoking.json` |
| `returned_generation_count` | `1` | `"observed_event"` | `events/{sequence:03d}_{sample_id}/03_returned_raw.json` |
| `raw_durable_count` | `1` | `"observed_event"` | `events/{sequence:03d}_{sample_id}/03_returned_raw.json` |
| `post_controller_durable_count` | `null` | `"unknown"` | empty list |
| `completed_sample_count` | `null` | `"unknown"` | empty list |
| `controller_processing_count` | `null` | `"unknown"` | empty list |

The three null values remain unknown inside the artifact being published; the module does not infer its own completed durability, controller work, or sample completion.

## 9. Artifact layout, atomic publisher, phases, and error mapping

Fixed layout:

```text
{base_directory}/
  prospective_RC3_hook_instrumented_v1_hold7_API_observation_{frozen_run_id}/
    run_opened.json
    run_opened.json.tmp
    events/
      {sequence:03d}_{sample_id}/
        01_intent.json
        01_intent.json.tmp
        02_invoking.json
        02_invoking.json.tmp
        03_returned_raw.json | 03_failed.json | 03_unknown.json
        corresponding terminal .tmp
        04_post_controller_record.json
        04_post_controller_record.json.tmp
  min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_{frozen_run_id}_pre_provider_stop_receipt.json
```

The receipt path is represented for the future harness boundary; this primitives module does not write the receipt. No alternate names exist.

For every immutable file publisher call, the order is fixed:

1. require a real nonsymlink parent and absent fixed temp/final paths;
2. open the fixed temp with exclusive create and no-follow where available;
3. write all bytes; fsync the file; confirm owned regular-file identity, length, link count, and SHA;
4. hard-link temp to final with no replace and no symlink following;
5. verify final and temp are the same owned inode and verify final length/SHA;
6. fsync the parent directory;
7. verify the temp is still the owned inode, unlink only that owned temp;
8. fsync the parent directory again.

There is no rename/replace, overwrite, repair, resume, collision acceptance, or unowned-temp cleanup. Existing final/temp, symlinks, identity changes, races, and hash changes fail closed.

The private generic publisher accepts only a private `_PublicationPhases` bundle; callers cannot guess a phase. Frozen bundles are:

| Publisher | temp write | final link | parent fsync | cleanup/cleanup-fsync |
|---|---|---|---|---|
| run opened | `RUN_DIRECTORY_CREATION` | `RUN_DIRECTORY_CREATION` | `RUN_DIRECTORY_CREATION` | `RUN_DIRECTORY_CREATION` |
| intent | `INTENT_PUBLICATION` | `INTENT_PUBLICATION` | `INTENT_PUBLICATION` | `INTENT_PUBLICATION` |
| invoking | `INVOKING_PUBLICATION` | `INVOKING_PUBLICATION` | `INVOKING_PUBLICATION` | `INVOKING_PUBLICATION` |
| returned raw | `RAW_TEMP_WRITE` | `RAW_FINAL_LINK` | `RAW_PARENT_FSYNC` | `RAW_CALLBACK_RETURN` |
| failed terminal | `PROVIDER_FAILED` | `PROVIDER_FAILED` | `PROVIDER_FAILED` | `PROVIDER_FAILED` |
| unknown terminal | `PROVIDER_UNKNOWN` | `PROVIDER_UNKNOWN` | `PROVIDER_UNKNOWN` | `PROVIDER_UNKNOWN` |
| post-controller | `SINK_TEMP_WRITE` | `SINK_FINAL_LINK` | `SINK_PARENT_FSYNC` | `SINK_CALLBACK_ACK` |

Responsibility is separated as follows:

- generic publisher maps low-level exclusive-open/write/file-fsync/hard-link/final-verification/parent-fsync/owned-cleanup failures to stable publication or commit-unknown error codes using the supplied frozen phase bundle and exposes the reached `SinkCommitState`;
- event publisher owns canonical event serialization and fixed event path selection, then delegates bytes and the fixed phase bundle without remapping ambiguous phases;
- callback owner maps identity/order/state/binding/classifier failures, permanently latches persistence failures, records provider terminal disposition separately, and never swallows a raised exception.

Before the final link, a known failure is a failed/partial prefix. Once the final link may exist, verification or durability failure is `PersistenceCommitUnknownError` with the last known commit state. Parent-fsync confirmation does not imply callback acknowledgement. No partial prefix, failed/unknown provider terminal, or commit-unknown state is represented as clean completion; clean completion remains solely a future harness/closeout adjudication after all seven callbacks and runner final durability.

## 10. Correction v2 item-by-item correspondence

| Correction v2 control | Implementation correspondence |
|---|---|
| single deferred owner before runner call | `create_deferred_persistence_callbacks` returns one factory-token-protected `DeferredHold7PersistenceCallbacks` |
| construction requires no run directory and performs no I/O | factory performs only type/value checks and stores the claim/callbacks |
| runner creates directory inside `async_main` | activation only requires and adopts the already-created run directory; it never precreates it |
| first provider call activates then publishes intent | `_ensure_active_from_provider` permits only sequence 1, activation publishes `run_opened`, then provider publishes intent |
| envelope and sink share owner/session | both stored bound methods close over the same owner; only one `_session` slot exists |
| permanent activation failure | `UNACTIVATED -> FAILED` latching, no reverse transition, retry, or second-session API |
| sink cannot activate or bypass raw return | explicit `SINK_BEFORE_ACTIVATION`; sink requires `RETURNED_RAW` and unique durable raw binding |
| concurrent/reentrant first call rejected | nonblocking activation flag and callback lock latch stable failure |
| lifecycle view timing | in-memory view is available before activation, during active prefix, and after failure |
| corrected complete public surface | exact Correction v2 `__all__`, types, factory, accessors, aliases, and errors implemented |
| publisher phase ambiguity removed | generic publisher is private and requires private `_PublicationPhases`; seven fixed bundles are used |
| exact post-controller closed schema | fixed top-level fields, 15-key identity object, seven-key operation counts, fixed/null rules implemented |
| harness-to-first-intent order | claim/factory/accessors before `async_main`; runner directory creation; first envelope activation; durable run-opened; durable intent |
| fixed hold7 identity/order | frozen tuple, one-based dataclass validation, order hash, expected sequence gate |
| provider exactly once/no retry | durable intent/invoking precede one `await invoke_once()`; no retry surface exists |
| snapshot exactness and raw binding | SHA-before-decode, unique raw event revalidation, exact raw answer hash, byte-spliced snapshot |
| atomic no-replace and conflicts | exclusive temp, hard-link no-replace, inode/SHA verification, two parent fsyncs, symlink/collision rejection |
| ownership isolation | no project import or controller/taxonomy/evaluation/provider logic; no answer parsing |

## 11. Prohibited actions not executed

During this stage:

- the new module was not imported or executed;
- no AST parse, `compile`, `py_compile`, test, pytest, validator, or failure injection was run;
- no harness, CLI, main guard, dry-run, replay, execution command, provider configuration, retry, resume, or regeneration was created;
- no provider/API/network/retrieval/generation path was invoked;
- no environment value, `.env`, key, token, base URL, endpoint, credential, or secret was read;
- no observation run directory, fake artifact, receipt, or manifest was created;
- no runner, controller, taxonomy, evaluation engine, protocol, provider wrapper, knowledge source, TSV, report, or historical artifact was modified;
- no static review or no-API validation was performed.

Permitted checks were limited to the seven exact input SHA-256 checks before creation, exact-path `stat`/`shasum`, exact-path Git status/diff/diff-check, and read-only static text inspection. The source itself was never evaluated.

## 12. Blocking findings

No implementation blocker was found after applying Correction v2. The prior timing cycle is closed by the single forward-only deferred owner. This finding is limited to implementation readiness for a separate static-review stage; it is not runtime or validation evidence.

## 13. Readiness

`ready_for_prospective_RC3_hold7_API_observation_persistence_primitives_static_review_only`

This readiness does not claim that persistence primitives are validated, that a harness or provider/API path is ready, that hold7 passed, that RC3 is stable, or that API execution may begin.
