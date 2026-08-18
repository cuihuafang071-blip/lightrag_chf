# prospective RC3 hold7 API observation persistence primitives interface and module-boundary design

## 1. Stage and goal

```text
stage=prospective_RC3_hold7_API_observation_persistence_primitives_interface_design_only
goal=close_the_persistence_filename_module_boundary_and_public_interface_blocker_only
STOP_AFTER=this_design_document
```

This stage freezes one independent persistence-primitives module and its complete interface. It creates no Python source, run directory, event, mock artifact, harness, validator, or execution command. It performs no import, AST/compile check, test, provider preflight, API, network, retrieval, generation, controller, or validation operation.

## 2. Frozen identities

All five start-gate identities were re-observed from raw file bytes before this document was created. Every value matched.

| Authority | Exact path | Required and observed SHA-256 | Result |
|---|---|---|---|
| runner | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | match |
| architecture design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_architecture_and_partial_persistence_design.md` | `8f06c5d1a953bd51e3f9672bf958c37956c5c6a2fc25bc0496f4f5dd94b11702` | match |
| implementation/no-API plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_implementation_and_no_API_validation_plan.md` | `9ae54c345ae0988b3a594d510595d9ead679c715b4a5a7e5c43547939d723bed` | match |
| runner sink/serializer static review | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_runner_sink_serializer_static_review.md` | `c3753cdb4e7421aec50447da73013a312486a0ddb89fa18bcd894b2e0ca83ac1` | match |
| failed persistence implementation note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_implementation_note.md` | `caeaac95e14c774cebb158377250f08008d9c1c7ea7d9eb31d50524d5ad30245` | match |

Two directly referenced upstream identities were also re-observed:

| Authority | Exact path | Observed SHA-256 | Result |
|---|---|---|---|
| runner implementation note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_implementation_note.md` | `c3a6711674f422568d38f744f50b52a13c80dce2f4b4acc715cbf645572651e5` | match |
| no-API closeout/bounded observation plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_closeout_and_bounded_API_observation_plan.md` | `7b656f6c6147ce9767cb499c0ef34db4480107a103117f37655530e4751bf45c` | match |

## 3. Blocker closure

The prior implementation stopped correctly because three choices were not frozen. This design closes them as follows:

1. It names one independent persistence source file and module in section 4.
2. It places all mechanical journal, binding, exact-byte snapshot commit, and no-replace publication behavior in that module, while reserving orchestration and success/failure reporting for the future harness in section 6.
3. It freezes every public constant, enum, dataclass, protocol/callable, exception, function, class, method, signature, return, and sync/async property in section 5, plus the required private binding/commit interfaces in section 10.

No open naming or ownership choice remains for the next bounded implementation stage.

## 4. Exact module and file decision

The sole persistence-primitives source file is frozen as:

```text
relative_path=results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py
module_name=prospective_rc3_hold7_api_observation_persistence_primitives_v1
```

The module is a sibling of, but is not and must never become, the future full harness:

```text
results_v3/min_exec_v1/execute_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1.py
```

The primitives file has no CLI, main guard, import-time I/O, project-module import, provider configuration, network path, runner import, controller import, dynamic import, or harness entry point. It may import only Python standard-library modules needed for dataclasses/types, JSON decoding/encoding, SHA-256, paths, filesystem operations, enums, and async callable typing.

The future harness must import the sibling module by the exact module name above. It must not copy its implementation into the harness, monkey-patch it, or expose an alternate persistence path.

## 5. Complete public API

### 5.1 Public constants

The module defines and exports exactly these public constants:

| Name | Exact value/type |
|---|---|
| `OBSERVATION_STAGE` | `"bounded_prospective_RC3_hold7_API_observation_v1"` |
| `PERSISTENCE_EVENT_SCHEMA_VERSION` | `"prospective_rc3_persistence_event_v1"` |
| `POST_CONTROLLER_RECORD_SCHEMA_VERSION` | `"prospective_rc3_post_controller_record_v1"` |
| `SNAPSHOT_SCHEMA_VERSION` | `"evidence_question_result_snapshot_v1"` |
| `SOURCE_MAP_VERSION` | `"evidence_question_result_source_map_v1"` |
| `FROZEN_HOLD7_SAMPLE_IDS` | exact `tuple[str, ...]`: `("P30_NEW_01", "QV3_006", "P30_NEW_04", "QV3_013", "P30_NEW_03", "QV3_019", "P30_NEW_05")` |
| `FROZEN_HOLD7_ORDER_SHA256` | `"4a42190803d70e224075f4d48364dd6482a0967613d9c158fff44c68e809197d"`, SHA-256 of canonical UTF-8 bytes `["P30_NEW_01","QV3_006","P30_NEW_04","QV3_013","P30_NEW_03","QV3_019","P30_NEW_05"]` |
| `PROVIDER_ATTEMPT_BUDGET` | exact `int` `7` |
| `RUN_DIRECTORY_PREFIX` | `"prospective_RC3_hook_instrumented_v1_hold7_API_observation_"` |
| `IMMUTABLE_TEMP_SUFFIX` | `".tmp"` |

No other name is public. The literal `__all__` tuple is exactly, in this order:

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
FrozenSampleIdentity
SampleRequestIdentity
Hold7RunLayout
FreshRunDirectoryClaim
ApprovedIdentityHashes
ProviderFailureDisposition
PublicationReceipt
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
Hold7PersistenceSession
hold7_sample_identity
sample_request_identity
plan_fresh_isolated_run_directory
preflight_fresh_isolated_run_directory
activate_runner_created_fresh_run_directory
publish_immutable_bytes_no_replace
build_provider_call_envelope
build_post_controller_record_sink
```

### 5.2 Public enums

All enums inherit `str, Enum`; their member values are exact lowercase strings.

| Enum | Members and exact values |
|---|---|
| `ProviderEventState` | `UNSTARTED="unstarted"`, `INTENT="intent"`, `INVOKING="invoking"`, `RETURNED_RAW="returned_raw"`, `FAILED="failed"`, `UNKNOWN="unknown"` |
| `SinkCommitState` | `TEMP_WRITTEN="temp_written"`, `FINAL_LINK_PUBLISHED="final_link_published"`, `PARENT_FSYNC_CONFIRMED="parent_fsync_confirmed"`, `CALLBACK_ACKNOWLEDGED="callback_acknowledged"` |
| `ProviderTerminalCode` | `DEFINITIVE_FAILURE="provider_definitive_failure"`, `TIMEOUT_UNKNOWN="provider_timeout_unknown"`, `CANCELLATION_UNKNOWN="provider_cancellation_unknown"`, `CONNECTION_UNKNOWN="provider_connection_unknown"`, `ACKNOWLEDGEMENT_UNKNOWN="provider_acknowledgement_unknown"`, `UNCLASSIFIED_UNKNOWN="provider_unclassified_unknown"` |
| `FailurePhase` | `PREFLIGHT="preflight"`, `RUN_DIRECTORY_CREATION="run_directory_creation"`, `INTENT_PUBLICATION="intent_publication"`, `INVOKING_PUBLICATION="invoking_publication"`, `PROVIDER_FAILED="provider_failed"`, `PROVIDER_UNKNOWN="provider_unknown"`, `RAW_TEMP_WRITE="raw_temp_write"`, `RAW_FINAL_LINK="raw_final_link"`, `RAW_PARENT_FSYNC="raw_parent_fsync"`, `RAW_CALLBACK_RETURN="raw_callback_return"`, `CONTROLLER_OR_ANSWER_PROCESSING="controller_or_answer_processing"`, `SNAPSHOT_SERIALIZATION="snapshot_serialization"`, `POST_CONTROLLER_BINDING="post_controller_binding"`, `SINK_TEMP_WRITE="sink_temp_write"`, `SINK_FINAL_LINK="sink_final_link"`, `SINK_PARENT_FSYNC="sink_parent_fsync"`, `SINK_CALLBACK_ACK="sink_callback_ack"`, `RUNNER_FINAL_WRITE="runner_final_write"`, `RUNNER_FINAL_DURABILITY="runner_final_durability"`, `OPERATION_COUNT_VALIDATION="operation_count_validation"`, `TERMINAL_MANIFEST_WRITE="terminal_manifest_write"`, `COMPLETION_MANIFEST_WRITE="completion_manifest_write"` |
| `PersistenceErrorCode` | all exact values listed in section 10.1 |

### 5.3 Public frozen dataclasses

Every dataclass below uses `@dataclass(frozen=True, slots=True)` and performs no I/O in construction.

| Name | Fields in declaration order | Meaning |
|---|---|---|
| `FrozenSampleIdentity` | `sequence: int`, `sample_id: str` | Exact one-based hold7 identity. It is valid only when `1 <= sequence <= 7` and `sample_id == FROZEN_HOLD7_SAMPLE_IDS[sequence - 1]`. |
| `SampleRequestIdentity` | `sample: FrozenSampleIdentity`, `request_fingerprint: str` | Exact join identity below run ID. The fingerprint must be exact lowercase 64-hex and is never synthesized by persistence. |
| `Hold7RunLayout` | `base_directory: Path`, `frozen_run_id: str`, `run_directory: Path`, `events_directory: Path`, `run_opened_path: Path`, `pre_provider_stop_receipt_path: Path` | Deterministic path projection only. `run_directory` is `base_directory / (RUN_DIRECTORY_PREFIX + frozen_run_id)`; events/run-opened are fixed children; receipt is the exact identity-bound sibling described below. |
| `FreshRunDirectoryClaim` | `layout: Hold7RunLayout`, `base_directory_device: int`, `base_directory_inode: int` | Read-only preflight claim created only after the exact run directory and its fixed sibling receipt/path inventory are absent and the base directory is a real non-symlink directory. It does not create the run directory. |
| `ApprovedIdentityHashes` | `runner_sha256: str`, `architecture_design_sha256: str`, `implementation_plan_sha256: str`, `runner_static_review_sha256: str`, `failed_implementation_note_sha256: str`, `interface_design_sha256: str`, `persistence_module_sha256: str`, `harness_sha256: str`, `invocation_manifest_sha256: str`, `hold7_input_sha256: str`, `controller_sha256: str`, `taxonomy_sha256: str`, `evaluation_sha256: str`, `protocol_sha256: str`, `provider_wrapper_sha256: str` | Closed non-secret identity set. Every value is lowercase 64-hex. No environment/configuration value or secret-derived hash is accepted. |
| `ProviderFailureDisposition` | `state: ProviderEventState`, `code: ProviderTerminalCode` | Classifier result. `state` must be exactly `FAILED` or `UNKNOWN`; `DEFINITIVE_FAILURE` is valid only with `FAILED`; every other terminal code is valid only with `UNKNOWN`. |
| `PublicationReceipt` | `final_path: Path`, `final_sha256: str`, `byte_count: int`, `commit_state: SinkCommitState` | Returned only after the final link and both required directory durability points complete. `commit_state` must be `PARENT_FSYNC_CONFIRMED`; callback acknowledgement is outside the generic publisher. |
| `SampleLifecycleView` | `identity: FrozenSampleIdentity`, `provider_state: ProviderEventState`, `sink_commit_state: SinkCommitState | None`, `callback_acknowledged: bool`, `raw_event_sha256: str | None`, `record_snapshot_sha256: str | None` | Immutable live-process view; it is not reconstructed after a crash. |
| `RunLifecycleView` | `samples: tuple[SampleLifecycleView, ...]` | Exact seven-item sequence in frozen order. |

### 5.4 Public protocols and callable aliases

```text
ProviderInvokeOnce = Callable[[], Awaitable[str]]

ProviderCallEnvelope = Callable[
    [str, int, str, ProviderInvokeOnce],
    Awaitable[str],
]

PostControllerRecordSink = Callable[
    [str, int, bytes, str],
    Awaitable[None],
]
```

These three aliases are byte-for-contract compatible with the frozen runner. Their returned callables accept exactly the positional arguments shown; no keyword-only conversion, additional argument, wrapper result object, or widened return type is allowed.

The one public protocol is:

```text
class ProviderExceptionClassifier(Protocol):
    def __call__(
        self,
        exception: BaseException,
        /,
    ) -> ProviderFailureDisposition: ...
```

It is synchronous and positional-only. The future harness owns the provider/SDK-specific classification table. It may return only the closed sanitized disposition above and must never return exception text, `repr`, traceback, endpoint, header, environment value, credential, or secret material.

### 5.5 Public exceptions

The exception hierarchy is exact:

```text
PersistencePrimitiveError(RuntimeError)
├── PersistenceIdentityError
├── PersistenceFreshnessError
├── PersistenceOrderError
├── PersistenceStateConflictError
├── PersistenceHashMismatchError
├── PersistenceBindingError
├── PersistenceSerializationError
├── PersistencePublicationError
└── PersistenceCommitUnknownError
```

Only the base class defines an initializer:

```text
PersistencePrimitiveError(
    *,
    code: PersistenceErrorCode,
    phase: FailurePhase,
    commit_state: SinkCommitState | None = None,
) -> None
```

Every subclass inherits that exact keyword-only initializer unchanged. Public read-only attributes are `code`, `phase`, and `commit_state`. `str(error)` is exactly `code.value`; no arbitrary message, path, sample answer, exception representation, or secret-bearing context is included. Python exception chaining may retain an underlying exception in memory for the outer harness, but no primitive serializes it.

### 5.6 Public functions and class methods

All parameters following `*` are keyword-only. No overload or optional alternate path exists.

| Public API | Exact signature | Sync/async and return | Contract |
|---|---|---|---|
| `hold7_sample_identity` | `(*, sequence: int, sample_id: str) -> FrozenSampleIdentity` | sync | Validates exact type, one-based range, and fixed pair; otherwise raises `PersistenceOrderError`. |
| `sample_request_identity` | `(*, sequence: int, sample_id: str, request_fingerprint: str) -> SampleRequestIdentity` | sync | Builds the exact frozen pair and requires exact lowercase 64-hex fingerprint. No normalization is performed. |
| `plan_fresh_isolated_run_directory` | `(*, base_directory: Path, frozen_run_id: str) -> Hold7RunLayout` | sync, pure path projection | Requires an absolute lexical base path and a run ID matching exact ASCII regex `[a-z0-9][a-z0-9_]{0,127}`. It performs no I/O and does not resolve symlinks. |
| `preflight_fresh_isolated_run_directory` | `(*, layout: Hold7RunLayout) -> FreshRunDirectoryClaim` | sync, read-only filesystem inspection | Requires a real non-symlink base directory and absence of the exact run directory and identity-bound outside-run pre-provider receipt path. It records base device/inode and creates nothing. |
| `activate_runner_created_fresh_run_directory` | `(*, claim: FreshRunDirectoryClaim, stage: str, approved_identity_hashes: ApprovedIdentityHashes) -> Hold7PersistenceSession` | sync, filesystem mutation | Requires `stage == OBSERVATION_STAGE`, unchanged base device/inode, and the exact run directory already created as a real non-symlink directory by the unchanged runner freshness path. It must not create that run directory. It requires all module-owned children absent, exclusively creates only `events/`, durably publishes `run_opened.json`, and returns the sole session. |
| `publish_immutable_bytes_no_replace` | `(*, final_path: Path, temp_path: Path, payload: bytes) -> PublicationReceipt` | sync | Requires exact `bytes`, same parent, `temp_path.name == final_path.name + IMMUTABLE_TEMP_SUFFIX`, and the section-9 publication sequence. It never replaces or selects another name. |
| `build_provider_call_envelope` | `(*, session: Hold7PersistenceSession, exception_classifier: ProviderExceptionClassifier) -> ProviderCallEnvelope` | sync factory returning an async callable | Returns the only provider envelope. The returned async callable has the frozen runner's exact positional signature and state behavior in section 7. |
| `build_post_controller_record_sink` | `(*, session: Hold7PersistenceSession) -> PostControllerRecordSink` | sync factory returning an async callable | Returns an object directly passable as the runner's `post_controller_record_sink`, with the exact positional signature and section-7/10 behavior. |

`Hold7PersistenceSession` is a final, non-dataclass state owner. Direct public construction is forbidden; only `activate_runner_created_fresh_run_directory` may create it. It exposes exactly one public method:

```text
def lifecycle_view(self) -> RunLifecycleView
```

The method is synchronous, performs no filesystem repair or discovery, and returns a copy of current in-memory lifecycle state. It never upgrades a visible final into callback acknowledgement.

The receipt projection in `Hold7RunLayout` is exactly:

```text
base_directory /
("min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_"
 + frozen_run_id
 + "_pre_provider_stop_receipt.json")
```

It is harness-owned. The primitives preflight checks only its absence/non-symlink status and never creates it.

## 6. Ownership boundary

### 6.1 Persistence module owns

- deterministic frozen sample identity and event-path construction;
- freshness claim inspection and binding to the exact runner-created isolated directory;
- creation of the module-owned `events/` tree and immutable `run_opened.json`;
- provider intent/invoking/returned-raw/failed/unknown event construction and atomic publication;
- exactly-one runner-owned thunk invocation inside the returned envelope;
- exact raw returned-string preservation and hashing;
- unique raw-event lookup and request-fingerprint/raw-answer binding;
- exact-byte snapshot SHA verification, minimal structural/version/sample checks, and post-controller artifact byte construction without reserializing the supplied snapshot bytes;
- fixed no-replace publication, file/directory durability, conflict rejection, transition enforcement, and live callback-ack state;
- safe stable persistence errors and immutable lifecycle views.

### 6.2 Runner owns

- provider thunk and the unchanged production route;
- prompt, retrieval, reranking, narrowing, provider wrapper, answer processing, controller, taxonomy-owned structures, citation/alias, typed, relation, scope, semantic-boundary, RC3 occurrence, decision, blocker, and selected/final facts;
- construction and canonical serialization of the complete `EvidenceQuestionResult` snapshot;
- the exact `PostControllerRecordSink` invocation order and eventual result append;
- creation of the output parent/run directory under its existing freshness contract and the final runner Markdown write.

### 6.3 Future full harness alone owns

- CLI and canonical command/invocation manifest;
- pre-import identity gates, source/runtime/SDK retry closure, environment-name presence booleans, and model binding;
- selection of the later frozen run ID and all path-absence authorization;
- provider/SDK-specific exception classification supplied through `ProviderExceptionClassifier`;
- project/runner dynamic import and exactly one `async_main` call;
- runner argv, provider configuration ownership, and outer exception boundary;
- aggregate operation-count projection, terminal failure manifest, completion manifest, execution/pre-provider receipts, bounded result, inventory/SHA report, and final-output durability confirmation;
- deciding clean completion only after seven raw events, seven post-controller durable records, seven live callback acknowledgements, unchanged runner final output, zero prohibited counts, and no terminal failure;
- recording provider response model metadata as unavailable on the unchanged wrapper contract.

The harness may call the public primitives but may not write module-owned event paths itself, reinterpret module errors, infer acknowledgement from files, retry a failed call, repair an event, or reconstruct a missing snapshot.

Neither the persistence module nor harness may call or reproduce controller, taxonomy, citation, typed-support, relation, scope, semantic-boundary, RC3 occurrence, evaluation, answer parser, retrieval, or generation logic to fill an artifact.

## 7. State machines and callback behavior

### 7.1 Provider state

```text
UNSTARTED
-> INTENT
-> INVOKING
-> exactly one of RETURNED_RAW | FAILED | UNKNOWN
```

For the returned provider envelope `(sample_id, sequence, request_fingerprint, invoke_once)`:

1. Validate exact `str`, exact one-based pair, lowercase 64-hex request fingerprint, current expected sequence, no competing claim, and state `UNSTARTED`.
2. Create the fixed sample event directory exclusively, then durably publish `01_intent.json`. Only this durable event consumes the sample's single attempt authorization.
3. Durably publish `02_invoking.json`. If publication fails, do not call the thunk.
4. Call the exact runner-owned `invoke_once` object exactly once and await it exactly once.
5. If it returns, require `type(result) is str` and nonempty content, publish `03_returned_raw.json` durably, then return the exact same string object without copying, transforming, decoding, normalizing, or substituting it.
6. If it raises, call the harness classifier once. Publish exactly `03_failed.json` for a valid definitive disposition or `03_unknown.json` for a valid ambiguous disposition, then re-raise the same provider exception. If classification is invalid, publish `unknown` with `UNCLASSIFIED_UNKNOWN` if safe and raise `PersistenceStateConflictError`; do not continue.
7. If the thunk returns a non-`str` or empty string, publish `03_unknown.json` with `UNCLASSIFIED_UNKNOWN` if safe, then raise `PersistenceStateConflictError(code=PROVIDER_RETURN_INVALID, phase=RAW_CALLBACK_RETURN)`; do not expose the invalid return to the runner.
8. If terminal publication fails or becomes commit-unknown, propagate the persistence exception and do not return raw text to the runner.

No exception path permits a second thunk call, retry, resume, regeneration, fallback, cache substitution, alternate event, or next sample.

### 7.2 Sink state

For the returned post-controller sink `(sample_id, sequence, record_snapshot_json, record_snapshot_sha256)`:

```text
no_sink_commit
-> TEMP_WRITTEN
-> FINAL_LINK_PUBLISHED
-> PARENT_FSYNC_CONFIRMED
-> CALLBACK_ACKNOWLEDGED
```

The sink first validates type/order/SHA/binding before creating its temp. It hashes the exact supplied bytes before UTF-8 decode or JSON decode. After `PARENT_FSYNC_CONFIRMED`, it removes the owned temp, durability-confirms cleanup, updates the live state to `CALLBACK_ACKNOWLEDGED` at the normal coroutine-return boundary, and returns `None`.

`CALLBACK_ACKNOWLEDGED` is live-process evidence only. A process loss after a final appears, including after its parent `fsync`, but without trustworthy observation of the normal callback return, is `post_controller_commit_unknown`, never completed.

### 7.3 Cross-sample order

The session expected sequence begins at 1. Sequence `N+1` may enter provider `INTENT` only after sequence `N` reached `CALLBACK_ACKNOWLEDGED`. A terminal provider failure/unknown, persistence error, controller-before-sink failure observed by the harness, sink failure, or commit-unknown permanently prevents all later identities. No sample may be skipped, duplicated, reordered, or attempted an eighth time.

## 8. Artifact layout and canonical serialization

### 8.1 Exact layout

For a later separately frozen `frozen_run_id`, `plan_fresh_isolated_run_directory` projects:

```text
<base_directory>/
  prospective_RC3_hook_instrumented_v1_hold7_API_observation_<frozen_run_id>/
    run_opened.json
    run_opened.json.tmp
    events/
      001_P30_NEW_01/
        01_intent.json
        01_intent.json.tmp
        02_invoking.json
        02_invoking.json.tmp
        03_returned_raw.json
        03_returned_raw.json.tmp
        03_failed.json
        03_failed.json.tmp
        03_unknown.json
        03_unknown.json.tmp
        04_post_controller_record.json
        04_post_controller_record.json.tmp
      002_QV3_006/
      003_P30_NEW_04/
      004_QV3_013/
      005_P30_NEW_03/
      006_QV3_019/
      007_P30_NEW_05/
    terminal_failure_manifest.json
    completion_manifest.json
    operation_counts.json
    observation_result.md
    final_method_hold7_api_output.md
```

Only `run_opened.json`, `events/`, and the four event positions per attempted sample are module-owned. Temp paths are transient but fixed; if left after failure they consume the run ID. The remaining root files are future-harness or unchanged-runner owned. `terminal_failure_manifest.json` and `completion_manifest.json` are mutually exclusive. The outside-run pre-provider receipt remains harness-owned at the identity-bound sibling path frozen by a later invocation manifest.

Exactly one terminal final and only its matching temp may ever be created for an attempt; the other two final/temp pairs remain absent. There is no alternate directory, filename, suffix, rollover, resume ledger, or repair file.

### 8.2 Canonical event JSON

All module-created JSON except the embedded snapshot value uses exact canonical UTF-8 encoding equivalent to:

```text
json.dumps(
    value,
    ensure_ascii=False,
    sort_keys=True,
    separators=(",", ":"),
    allow_nan=False,
).encode("utf-8")
```

There is no BOM, newline, indentation, nonfinite float, `default=str`, `repr`, arbitrary-object fallback, or non-string object key.

Every event payload is a closed object. `event_payload_sha256` means SHA-256 of the canonical payload object with the `event_payload_sha256` member omitted. The final event is formed by adding that lowercase hash and canonicalizing once. The full-file event SHA is independently SHA-256 of the final bytes returned in `PublicationReceipt` and used by later-event bindings.

`run_opened.json` is also closed and contains exactly: `schema_version=PERSISTENCE_EVENT_SCHEMA_VERSION`, `stage=OBSERVATION_STAGE`, `frozen_run_id`, `event_type="run_opened"`, `approved_nonsecret_identity_hashes`, `frozen_hold7_sample_ids`, `frozen_order_sha256`, `provider_attempt_budget=7`, and `event_payload_sha256` under the same omit-self rule.

All event objects contain: `schema_version`, `stage`, `frozen_run_id`, `sequence`, `sample_id`, `event_type`, `approved_nonsecret_identity_hashes`, and `event_payload_sha256`. Event-specific fields are:

- `intent`: `request_fingerprint`, `provider_attempt_budget=7`, `provider_attempt_count_for_sample=1`, `frozen_order_sha256`;
- `invoking`: `request_fingerprint`, `intent_event_sha256`, `wrapper_invocation_count=1`;
- `returned_raw`: `request_fingerprint`, `intent_event_sha256`, `invoking_event_sha256`, `wrapper_invocation_count=1`, `runner_provider_return_text`, `raw_answer_sha256`;
- `failed` or `unknown`: the prior hashes, request fingerprint, invocation count, and exactly one `provider_terminal_code`; no exception message or representation;
- `post_controller_record`: the exact closed surface in the frozen plan: schema/stage/run/sample identity, request fingerprint, raw-event SHA, raw-answer SHA, snapshot SHA, exact snapshot JSON value, snapshot/source-map versions, sample-scoped observed operation counts, `sample_status="post_controller_record"`, and `failure_phase=null`.

The post-controller file is constructed by canonical byte-splicing: validate the runner bytes, canonicalize the surrounding closed metadata, and insert the original `record_snapshot_json` byte sequence verbatim as the JSON value of `record_snapshot`. Because the runner snapshot is already canonical JSON, this yields canonical whole-file bytes while preserving the snapshot byte sequence exactly. The module must not run `json.dumps` on the parsed snapshot, normalize its text, or replace the supplied bytes.

The embedded sample-scoped `operation_counts` contains only primitive-observed facts. Before callback return, `completed_sample_count` and `controller_processing_count` remain `value=null`, `basis="unknown"`; the file must not claim acknowledgement. Aggregate/static/runner-audit counts belong only to the future harness.

## 9. Atomicity and conflict rules

### 9.1 Exact publication sequence

`publish_immutable_bytes_no_replace` performs exactly:

1. Require `type(payload) is bytes`; require distinct final/temp paths in the same real, non-symlink parent and the fixed `.tmp` naming relation.
2. Use `lstat` to require final and temp both absent. Existing regular files, directories, devices, FIFOs, sockets, or symlinks are conflicts; do not inspect their contents.
3. Exclusively create temp with write-only `O_CREAT|O_EXCL`, mode `0o600`, and no-follow protection available on the approved platform. Never truncate or open an existing path.
4. Write all bytes with a complete-write loop, flush through the owned descriptor, and `fsync` the file.
5. `fstat` the descriptor and re-`lstat` the temp: require a regular file, same device/inode, expected size, one owned temp link, and exact payload SHA. Recheck final absent/non-symlink.
6. Atomically create the final name with same-directory `os.link(temp, final, follow_symlinks=False)`. Never use `os.replace`, `rename`, copy-to-final, or check-then-overwrite.
7. `lstat` final and require the linked regular file has the owned temp's device/inode, expected size, and payload SHA. Transition to `FINAL_LINK_PUBLISHED`.
8. Open the parent directory read-only with directory/no-follow protection and `fsync` it. Only then transition to `PARENT_FSYNC_CONFIRMED` and count the final as durable.
9. Unlink only the owned temp after rechecking its device/inode. `fsync` the parent directory again to confirm cleanup durability.
10. Return `PublicationReceipt`. No error is caught to retry, choose another name, replace, resume, or repair.

If the approved platform cannot prove hard-link no-replace or directory `fsync` semantics, implementation or later static/no-API readiness fails closed.

### 9.2 Rejection and uncertainty

- Any symlink at base, run, events, sample, final, or temp boundary is rejected without following it.
- Any existing final/temp or a race creating final between recheck and `os.link` is a collision. Existing/raced bytes are never treated as owned evidence and are never overwritten.
- A hash mismatch is rejected before decode/publication for snapshots and before later-event binding for existing owned events.
- A sample pair, request fingerprint, next sequence, frozen order, prior-event SHA, raw-answer hash, or state mismatch is rejected before the next artifact temp is created.
- Failure before final link leaves no durable final. The owned temp may remain and consumes the run ID.
- Failure after final-link success but before parent `fsync` is `post_controller_commit_unknown` for a sink final and the equivalent raw commit-unknown for a raw event; visible is not durable.
- Failure after parent `fsync` but before cleanup durability/normal callback return preserves a durable final but remains `post_controller_commit_unknown` for sample completion.
- No review may infer callback acknowledgement from file presence, repair a temp, delete a collision, or resume a partial prefix.

## 10. Stable errors and private binding interfaces

### 10.1 Stable error codes

`PersistenceErrorCode` contains exactly:

```text
INVALID_BASE_DIRECTORY=invalid_base_directory
INVALID_FROZEN_RUN_ID=invalid_frozen_run_id
INVALID_STAGE=invalid_stage
INVALID_IDENTITY_HASH=invalid_identity_hash
RUN_DIRECTORY_NOT_FRESH=run_directory_not_fresh
RUN_DIRECTORY_MISSING=run_directory_missing
RUN_DIRECTORY_SYMLINK=run_directory_symlink
RUN_DIRECTORY_IDENTITY_CHANGED=run_directory_identity_changed
ARTIFACT_FINAL_EXISTS=artifact_final_exists
ARTIFACT_TEMP_EXISTS=artifact_temp_exists
ARTIFACT_SYMLINK=artifact_symlink
SAMPLE_IDENTITY_INVALID=sample_identity_invalid
SEQUENCE_OUT_OF_ORDER=sequence_out_of_order
REQUEST_FINGERPRINT_INVALID=request_fingerprint_invalid
PROVIDER_STATE_CONFLICT=provider_state_conflict
PROVIDER_CLASSIFICATION_INVALID=provider_classification_invalid
PROVIDER_RETURN_INVALID=provider_return_invalid
CANONICAL_SERIALIZATION_FAILED=canonical_serialization_failed
TEMP_CREATE_FAILED=temp_create_failed
TEMP_WRITE_FAILED=temp_write_failed
TEMP_FSYNC_FAILED=temp_fsync_failed
FINAL_LINK_FAILED=final_link_failed
FINAL_LINK_COLLISION=final_link_collision
PARENT_FSYNC_FAILED=parent_fsync_failed
TEMP_CLEANUP_FAILED=temp_cleanup_failed
CLEANUP_PARENT_FSYNC_FAILED=cleanup_parent_fsync_failed
RAW_BINDING_MISSING=raw_binding_missing
RAW_BINDING_DUPLICATE=raw_binding_duplicate
RAW_BINDING_CONSUMED=raw_binding_consumed
RAW_EVENT_HASH_MISMATCH=raw_event_hash_mismatch
RAW_ANSWER_HASH_MISMATCH=raw_answer_hash_mismatch
SNAPSHOT_SHA_INVALID=snapshot_sha_invalid
SNAPSHOT_SHA_MISMATCH=snapshot_sha_mismatch
SNAPSHOT_UTF8_INVALID=snapshot_utf8_invalid
SNAPSHOT_JSON_INVALID=snapshot_json_invalid
SNAPSHOT_SCHEMA_MISMATCH=snapshot_schema_mismatch
SNAPSHOT_SOURCE_MAP_MISMATCH=snapshot_source_map_mismatch
SNAPSHOT_SAMPLE_MISMATCH=snapshot_sample_mismatch
SINK_STATE_CONFLICT=sink_state_conflict
POST_CONTROLLER_COMMIT_UNKNOWN=post_controller_commit_unknown
```

The exception-class mapping is exact:

| Exception class | Allowed codes |
|---|---|
| `PersistenceIdentityError` | `INVALID_FROZEN_RUN_ID`, `INVALID_STAGE`, `INVALID_IDENTITY_HASH`, `REQUEST_FINGERPRINT_INVALID` |
| `PersistenceFreshnessError` | `INVALID_BASE_DIRECTORY`, `RUN_DIRECTORY_NOT_FRESH`, `RUN_DIRECTORY_MISSING`, `RUN_DIRECTORY_SYMLINK`, `RUN_DIRECTORY_IDENTITY_CHANGED`, `ARTIFACT_FINAL_EXISTS`, `ARTIFACT_TEMP_EXISTS`, `ARTIFACT_SYMLINK` |
| `PersistenceOrderError` | `SAMPLE_IDENTITY_INVALID`, `SEQUENCE_OUT_OF_ORDER` |
| `PersistenceStateConflictError` | `PROVIDER_STATE_CONFLICT`, `PROVIDER_CLASSIFICATION_INVALID`, `PROVIDER_RETURN_INVALID`, `RAW_BINDING_CONSUMED`, `SINK_STATE_CONFLICT` |
| `PersistenceHashMismatchError` | `RAW_EVENT_HASH_MISMATCH`, `RAW_ANSWER_HASH_MISMATCH`, `SNAPSHOT_SHA_INVALID`, `SNAPSHOT_SHA_MISMATCH` |
| `PersistenceBindingError` | `RAW_BINDING_MISSING`, `RAW_BINDING_DUPLICATE`, `SNAPSHOT_SCHEMA_MISMATCH`, `SNAPSHOT_SOURCE_MAP_MISMATCH`, `SNAPSHOT_SAMPLE_MISMATCH` |
| `PersistenceSerializationError` | `CANONICAL_SERIALIZATION_FAILED`, `SNAPSHOT_UTF8_INVALID`, `SNAPSHOT_JSON_INVALID` |
| `PersistencePublicationError` | `TEMP_CREATE_FAILED`, `TEMP_WRITE_FAILED`, `TEMP_FSYNC_FAILED`, `FINAL_LINK_FAILED`, `FINAL_LINK_COLLISION` before a final link exists |
| `PersistenceCommitUnknownError` | `PARENT_FSYNC_FAILED`, `TEMP_CLEANUP_FAILED`, `CLEANUP_PARENT_FSYNC_FAILED`, or `POST_CONTROLLER_COMMIT_UNKNOWN` after a final link exists; it carries the greatest reached `commit_state` |

No code maps to two exception classes at the same reached state. A low-level `PARENT_FSYNC_FAILED`, cleanup failure, or process-loss disposition for a sink is externally summarized as the fixed lifecycle state/code `post_controller_commit_unknown`; the lower-level code and greatest commit state remain available in the live exception but are not used to claim completion.

Provider exceptions are not converted into persistence exceptions after a valid failed/unknown event is durable; the same original exception is re-raised. A failure to classify or persist that terminal state raises the fixed persistence error and stops. Sink/persistence exceptions always propagate unchanged through the runner sink boundary. The future harness may catch only at its outer boundary to report the greatest already verified prefix; it may not continue, retry, or downgrade the error.

### 10.2 Required private interfaces

The implementation must use these exact private names/signatures. They are excluded from `__all__` and may be called only inside the module:

| Private interface | Exact signature and role |
|---|---|
| `_canonical_json_bytes` | `(*, value: object) -> bytes`; closed standard-primitive canonical encoder for module metadata/events only, never runner snapshot bytes. |
| `_event_bytes` | `(*, payload_without_event_payload_sha256: dict[str, object]) -> bytes`; computes payload hash under the section-8 rule and returns final canonical event bytes. |
| `_event_paths` | `(*, session: Hold7PersistenceSession, identity: FrozenSampleIdentity, final_name: str) -> tuple[Path, Path]`; returns exact final and fixed temp only. |
| `_publish_event` | `(*, session: Hold7PersistenceSession, identity: FrozenSampleIdentity, final_name: str, payload_without_event_payload_sha256: dict[str, object], phase: FailurePhase) -> PublicationReceipt`; delegates once to the public no-replace publisher. |
| `_load_unique_raw_return_binding` | `(*, session: Hold7PersistenceSession, identity: FrozenSampleIdentity) -> _RawReturnBinding`; requires exactly one durable, closed-schema `03_returned_raw.json`, absent failed/unknown competitors, correct prior hashes/state/fingerprint, and unused binding. |
| `_validate_snapshot_binding` | `(*, binding: _RawReturnBinding, sample_id: str, record_snapshot_json: bytes, record_snapshot_sha256: str) -> _ValidatedSnapshotBinding`; hashes exact bytes first, then requires the top-level keys to be exactly `schema_version`, `source_map_version`, and `record`, checks frozen versions, requires `record` to be an object with exact-string binding values at `record.question_id` and `raw_alias_answer`, and never reserializes. |
| `_build_post_controller_record_bytes` | `(*, session: Hold7PersistenceSession, binding: _RawReturnBinding, validated_snapshot: _ValidatedSnapshotBinding) -> bytes`; canonical-byte-splices the original snapshot bytes into the closed metadata object. |
| `_commit_post_controller_snapshot` | `(*, session: Hold7PersistenceSession, identity: FrozenSampleIdentity, record_snapshot_json: bytes, record_snapshot_sha256: str) -> PublicationReceipt`; performs unique lookup, validation, one publication, and in-memory consumed-binding transition. |
| `_mark_callback_acknowledged` | `(*, session: Hold7PersistenceSession, identity: FrozenSampleIdentity, publication: PublicationReceipt) -> None`; allowed only after cleanup durability and immediately before normal sink return. |

`_RawReturnBinding` and `_ValidatedSnapshotBinding` are private frozen/slots dataclasses. `_RawReturnBinding` contains exact run/sample/request identity, raw-event path/full-file SHA, raw-answer SHA, and exact returned string. `_ValidatedSnapshotBinding` contains that binding, the original snapshot bytes, supplied/recomputed snapshot SHA, and the minimally decoded binding fields. Neither is exported or accepted from the harness.

## 11. Partial prefix, unknown, and clean completion

The immutable event set is the only durable prefix authority:

- `intent` alone proves attempt authorization consumed, not thunk entry;
- `invoking` proves thunk entry was authorized, not outcome;
- `failed` and `unknown` are distinct terminal provider states and never retryable;
- `returned_raw` proves exact raw text durability, not controller success;
- raw present with no post-controller final means `controller_processing_or_interrupted_before_callback`, never controller success or failure unless the harness separately observed the phase;
- post-controller final with uncertain parent durability or callback return is `post_controller_commit_unknown`, never completed;
- `CALLBACK_ACKNOWLEDGED` proves only that sample callback returned normally in the live process; it does not prove runner final output or run success;
- an earlier completed sample remains immutable when a later sample fails; later samples remain `unstarted`;
- a partial seven-sample prefix is never a smaller hold success, clean completion, provider pass, or RC3 stability result.

Only the future harness may declare clean completion, and only after all section-6.3 conditions are simultaneously verified. The primitives module has no `complete`, `success`, `resume`, `repair`, or `retry` API.

## 12. Next implementation file scope

The next stage `bounded_prospective_RC3_hold7_API_observation_persistence_primitives_implementation_only` is allowed to create exactly:

```text
results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_implementation_v2_note.md
```

It may modify, overwrite, or delete no existing file. In particular it must not modify the runner, this design, the prior failed note, runner implementation note, architecture/plan/review, future harness, controller, taxonomy, evaluation, protocol, wrapper, inputs, or historical artifacts.

That implementation stage implements only sections 4–10. It must stop after the two files and raw SHA capture. It must not create the future harness, validator, run directory, fake artifacts, tests, CLI, provider path, receipt, manifest, or execution command, and must not run/import/compile the module.

## 13. Later review and no-API validation boundary

A separately authorized static review may read the frozen inputs, new module, and implementation note; verify raw hashes, exact API inventory, signatures, schemas, forbidden imports/calls, state ordering, exact snapshot-byte splicing, and no-replace source structure; and create only a separately named review report. It must not import or execute the module unless that later authorization explicitly permits a compile-only check. It is not provider/API readiness.

Only after passing static review may a separately designed and authorized no-API validator use fresh validator-local temporary directories and local fake callables to exercise serializer rejection, intent/invoking/terminal prefixes, seven-order uniqueness, exact same-object raw return, raw binding, snapshot-byte identity, all atomic failure points, symlink/collision/race rejection, commit-unknown, and stop-at-N behavior. It must not create the prospective observation run directory, inspect secrets/environment values, import/call the provider wrapper, access network, run retrieval/generation, use project dry-run/replay, or populate an API artifact. Any validator execution requires its own one-shot path, receipt, case state, result, hashes, and later read-only completion review.

No static review or no-API validation occurs in this stage.

## 14. Prohibited actions

- no Python source creation or modification in this design stage;
- no project import, module execution, AST, compile, `py_compile`, test, validator, harness, dry-run, replay, API, provider, network, retrieval, generation, or secret/environment inspection;
- no full API harness or CLI inside the persistence module;
- no controller, taxonomy, citation, typed, relation, scope, semantic-boundary, RC3 occurrence, evaluation, answer-parser, or method-operation call or reimplementation;
- no answer-text parsing to fill fields and no runner snapshot reserialization;
- no third-party dependency;
- no retry, resume, repair, overwrite, alternate naming, regeneration, fallback, cache substitution, or second provider attempt;
- no change to `ProviderCallEnvelope` or `PostControllerRecordSink`;
- no action code and no expansion to full hold, frozen30, baseline, manual scoring, stability, or generalization claims;
- no execution-stage run ID freeze, provider preflight, or automatic progression into implementation.

## 15. Blocking findings

No blocking finding remains for the narrowly bounded persistence-primitives implementation stage defined in section 12.

Runtime proof of filesystem hard-link/no-replace and directory-`fsync` behavior, runtime serializer/snapshot binding, failure injection, and provider-specific exception classification remain intentionally unvalidated downstream items. They do not authorize widening implementation. If the next implementation cannot express this exact design with standard-library-only code and no forbidden behavior, it must fail closed rather than revise the interface.

## 16. Readiness

```text
ready_for_bounded_prospective_RC3_hold7_API_observation_persistence_primitives_implementation_only
```

This readiness authorizes only creation of the two exact files in section 12 under a new explicit implementation task. It is not persistence validation, harness readiness, provider/API readiness, hold7 success, RC3 stability, fresh-provider success, or authorization for API execution.
