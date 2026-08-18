# prospective RC3 hold7 persistence primitives interface/module-boundary correction v2

## 1. Stage and goal

```text
stage=prospective_RC3_hold7_API_observation_persistence_primitives_interface_design_correction_only
goal=remove_the_callback_session_run_directory_activation_cycle_and_close_remaining_interface_ambiguities
STOP_AFTER=this_correction_v2_document
```

This correction changes design only. It creates no Python source, harness, validator, run directory, event, mock artifact, provider configuration, or execution command. It performs no import, AST/compile check, test, dry-run, replay, provider/API/network/retrieval/generation, or environment/secret read.

## 2. Frozen identities

All required identities were re-observed from raw file bytes before this document was created and matched exactly.

| Authority | Exact path | Required and observed SHA-256 | Result |
|---|---|---|---|
| input interface design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design.md` | `b2a0849f85c27094a93c094378cf54b63b17f397d03323babab962d8c1f81f4c` | match |
| runner | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | match |
| architecture design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_architecture_and_partial_persistence_design.md` | `8f06c5d1a953bd51e3f9672bf958c37956c5c6a2fc25bc0496f4f5dd94b11702` | match |
| implementation/no-API plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_implementation_and_no_API_validation_plan.md` | `9ae54c345ae0988b3a594d510595d9ead679c715b4a5a7e5c43547939d723bed` | match |
| runner sink/serializer static review | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_runner_sink_serializer_static_review.md` | `c3753cdb4e7421aec50447da73013a312486a0ddb89fa18bcd894b2e0ca83ac1` | match |
| failed persistence implementation note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_implementation_note.md` | `caeaac95e14c774cebb158377250f08008d9c1c7ea7d9eb31d50524d5ad30245` | match |

## 3. Real runner timing confirmation

Read-only exact-source inspection confirmed the following current runner facts:

1. `async_main` accepts `provider_call_envelope` and `post_controller_record_sink` as final keyword-only parameters. Their objects are therefore fixed by its caller before the coroutine begins.
2. Under the RC1 protocol path, `async_main` calls `prepare_rc1_fresh_output(args.output)` before it calls `run_records`.
3. `prepare_rc1_fresh_output` derives `output_dir = output_file.parent`, rejects if the directory, final output, or fixed output temp already exists, then calls `output_dir.mkdir(parents=True, exist_ok=False)`. Existing output parent/run directory is fail-closed.
4. Only after that creation and subsequent setup does `async_main` call `run_records`, passing the original callback objects unchanged through exactly one keyword binding each.
5. `run_records` passes the envelope into the provider route and later calls the sink. The runner has no callback registry, callback setter, owner/session setter, or mid-run installation hook.
6. The runner cannot accept callbacks that require a pre-existing activated session when those callbacks themselves must be supplied before the runner creates the directory.

Therefore the original eager-activation sequence was not implementable without changing/monkey-patching the runner or pre-creating the directory, both prohibited. This correction freezes deferred activation instead.

## 4. Corrected module decision and supersession rule

The independent small module remains exactly:

```text
relative_path=results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py
module_name=prospective_rc3_hold7_api_observation_persistence_primitives_v1
```

It is not the future full harness and has no CLI, main guard, import-time I/O, project import, provider configuration, network path, dynamic import, controller logic, or execution entry point.

This correction supersedes the input design only where this document explicitly changes deferred activation, public API/`__all__`, lifecycle view, publisher visibility/phase mapping, post-controller closed schema, callback construction order, and error ownership. All preserved invariants in section 12 remain binding. In a conflict, this correction v2 controls.

## 5. Deferred owner and activation state

### 5.1 Exact public class and factory

The single callback/binding owner is:

```text
DeferredHold7PersistenceCallbacks
```

It is a final, non-dataclass class. Direct construction is forbidden. It is created only by this synchronous public factory:

```text
create_deferred_persistence_callbacks(
    *,
    claim: FreshRunDirectoryClaim,
    stage: str,
    approved_identity_hashes: ApprovedIdentityHashes,
    exception_classifier: ProviderExceptionClassifier,
) -> DeferredHold7PersistenceCallbacks
```

The factory validates only in-memory types, exact `stage == OBSERVATION_STAGE`, closed identity hashes, and the claim's deterministic layout fields. It performs no filesystem call, creates no directory/file, does not require `layout.run_directory` to exist, does not import the runner, and does not invoke the classifier. It stores one owner, one private synchronization guard, one private deferred state, and two stable callback objects.

The public activation enum is:

```text
DeferredActivationState.UNACTIVATED = "unactivated"
DeferredActivationState.ACTIVE = "active"
DeferredActivationState.FAILED = "failed"
```

These are the only public activation states. A private `_activation_in_progress: bool` guards the transition without adding an externally reportable `ACTIVATING` state.

### 5.2 Exact callback accessors

The owner exposes exactly:

```text
def provider_call_envelope(self) -> ProviderCallEnvelope

def post_controller_record_sink(self) -> PostControllerRecordSink

def lifecycle_view(self) -> RunLifecycleView
```

All three methods are synchronous, take no arguments beyond `self`, perform no filesystem I/O, and may be called immediately after the factory returns. The first two return the same stored callable object on every access. They do not activate and cannot create independent sessions.

The returned types remain byte-for-contract compatible with the runner:

```text
ProviderCallEnvelope = Callable[
    [str, int, str, ProviderInvokeOnce],
    Awaitable[str],
]

PostControllerRecordSink = Callable[
    [str, int, bytes, str],
    Awaitable[None],
]
```

Both stored callables close over the same `DeferredHold7PersistenceCallbacks` instance. There is no constructor that accepts a session and no way to bind either callback to a different owner.

The owner implements the callables through these exact private async methods:

```text
async def _provider_call_envelope_impl(
    self,
    sample_id: str,
    sequence: int,
    request_fingerprint: str,
    invoke_once: ProviderInvokeOnce,
) -> str

async def _post_controller_record_sink_impl(
    self,
    sample_id: str,
    sequence: int,
    record_snapshot_json: bytes,
    record_snapshot_sha256: str,
) -> None
```

The factory captures each bound private method exactly once in a private field. The public accessors return those stored objects, so envelope and sink identity is stable for the runner call.

### 5.3 Deferred activation algorithm

Only the provider envelope may initiate activation, and only on its first valid call:

1. Acquire the owner's private non-reentrant synchronization guard before reading or changing activation state.
2. Before filesystem activation, validate the first callback's exact argument types, frozen `(sequence=1, sample_id=P30_NEW_01)` identity, lowercase 64-hex request fingerprint, and callable thunk. Any failure latches `FAILED` with the existing exact identity/order/state code and performs no I/O.
3. If state is `FAILED`, raise `PersistenceStateConflictError(code=DEFERRED_OWNER_FAILED, phase=<latched failure phase>)` without I/O, thunk call, or new artifact.
4. If state is `ACTIVE`, reuse the existing private session; never activate again.
5. If state is `UNACTIVATED` and `_activation_in_progress` is already true, latch `FAILED` with `DEFERRED_ACTIVATION_CONCURRENT` and `RUN_DIRECTORY_CREATION`; the competing call fails. The original activation must recheck the owner after each irreversible step and, on observing the latch, fail before intent publication. No thunk is invoked.
6. Otherwise set `_activation_in_progress=true` while holding the guard, release the guard, expose no intermediate session, and call private `_activate_runner_created_fresh_run_directory` exactly once. Releasing the guard here is required so a concurrent first caller can observe the in-progress flag and permanently close the owner rather than silently queue as a second activation.
7. Activation revalidates the original base directory device/inode and deterministic layout, requires the exact runner-created run directory now exists as a real non-symlink directory, and requires all module-owned children/finals/temps absent.
8. It exclusively creates and parent-`fsync`s only `events/`, atomically publishes `run_opened.json`, and returns one private `_Hold7PersistenceSession` only after publication and cleanup durability succeed.
9. Under the guard, if no failure was latched, install that session, clear `_activation_in_progress`, and transition exactly `UNACTIVATED -> ACTIVE`.
10. Any activation validation, directory, publication, cleanup, guard, or post-step state failure transitions exactly `UNACTIVATED -> FAILED`, stores the first stable code/phase/commit state, discards any unexposed session, and propagates the original persistence exception. There is no second activation.
11. Only after state is confirmed `ACTIVE` may the same envelope revalidate and publish the first sample's intent.

The private activation function is uniquely:

```text
def _activate_runner_created_fresh_run_directory(
    *,
    owner: DeferredHold7PersistenceCallbacks,
) -> _Hold7PersistenceSession
```

It reads claim, stage, identity hashes, and guard-check helpers only from that owner. It is not exported, cannot be called by the harness, and invokes an owner failure check after each directory creation or publication durability step and immediately before returning the session.

An activation failure may leave the honest fixed prefix permitted by atomic semantics, such as `events/`, a temp, or commit-unknown `run_opened.json`. Those paths consume the run ID. The owner never deletes, repairs, resumes, or retries them.

### 5.4 Sink behavior before activation

The sink never activates. If called while state is `UNACTIVATED`, it latches `FAILED` and raises `PersistenceStateConflictError(code=SINK_BEFORE_ACTIVATION, phase=POST_CONTROLLER_BINDING)`. If called while `FAILED`, it raises `DEFERRED_OWNER_FAILED` with the latched phase. If `ACTIVE`, it requires the same private session and a unique durable `returned_raw` for the callback's exact sample/sequence before any snapshot temp creation.

### 5.5 Lifecycle view availability

`lifecycle_view()` is available from immediately after owner construction through every later state. It is read-only, synchronization-guarded, performs no filesystem discovery/repair, and returns:

```text
RunLifecycleView(
    activation_state: DeferredActivationState,
    owner_failure_code: PersistenceErrorCode | None,
    owner_provider_terminal_code: ProviderTerminalCode | None,
    owner_failure_phase: FailurePhase | None,
    owner_failure_commit_state: SinkCommitState | None,
    samples: tuple[SampleLifecycleView, ...],
)
```

Rules:

- `UNACTIVATED`: all seven sample views are `UNSTARTED`; all owner failure/terminal fields are `None`.
- While the private in-progress flag is true but no failure is latched, the public view remains `UNACTIVATED`; it never claims activation early.
- `ACTIVE`: sample views are copied from the one private session.
- `FAILED` after an activation/persistence/state error: `owner_failure_code` and `owner_failure_phase` retain the first error; `owner_provider_terminal_code` is null.
- `FAILED` after a durably recorded provider terminal: `owner_failure_code` is null, `owner_provider_terminal_code` contains the exact sanitized provider code, and `owner_failure_phase` is `PROVIDER_FAILED` or `PROVIDER_UNKNOWN`.
- In every `FAILED` form the first fields remain immutable and the greatest already observed in-memory sample prefix is returned; no file presence upgrades it.
- The view is live-process evidence only. It cannot prove callback acknowledgement after process loss and cannot by itself authorize clean completion.

## 6. Corrected public API and exact `__all__`

### 6.1 Removed or privatized original surfaces

The following input-design public surfaces are removed:

| Original public name | Corrected disposition |
|---|---|
| `activate_runner_created_fresh_run_directory` | Removed. Replaced by private deferred `_activate_runner_created_fresh_run_directory`, reachable only from the first provider envelope call. |
| `build_provider_call_envelope` | Removed. Replaced by `DeferredHold7PersistenceCallbacks.provider_call_envelope()`. |
| `build_post_controller_record_sink` | Removed. Replaced by `DeferredHold7PersistenceCallbacks.post_controller_record_sink()`. |
| `Hold7PersistenceSession` | Removed from public API and renamed private `_Hold7PersistenceSession`. |
| `publish_immutable_bytes_no_replace` | Removed from public API and renamed private `_publish_immutable_bytes_no_replace`; it requires an explicit private phase set described in section 8. |
| `PublicationReceipt` | Removed from public API and renamed private `_PublicationReceipt`. |

No compatibility alias is permitted for a removed name.

### 6.2 Corrected public dataclasses/types

All unchanged constants, enums, dataclasses, callable aliases, protocol, and exception types from the input design remain exact except for these corrections:

- add public `DeferredActivationState` from section 5;
- add public final class `DeferredHold7PersistenceCallbacks`;
- add public factory `create_deferred_persistence_callbacks` with the exact signature in section 5.1;
- change `RunLifecycleView` fields, in declaration order, to `activation_state`, `owner_failure_code`, `owner_provider_terminal_code`, `owner_failure_phase`, `owner_failure_commit_state`, `samples` as specified in section 5.5;
- remove public `PublicationReceipt` and `Hold7PersistenceSession`;
- remove the four public functions listed in section 6.1;
- keep `FrozenSampleIdentity`, `SampleRequestIdentity`, `Hold7RunLayout`, `FreshRunDirectoryClaim`, `ApprovedIdentityHashes`, `ProviderFailureDisposition`, and `SampleLifecycleView` unchanged;
- keep `hold7_sample_identity`, `sample_request_identity`, `plan_fresh_isolated_run_directory`, and `preflight_fresh_isolated_run_directory` unchanged.

### 6.3 Complete corrected `__all__`

The module's literal `__all__` is exactly, in this order, and no other name is public:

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

Every public free function is synchronous and keyword-only after `*`. The two runner callbacks returned by the owner are async callables with the exact positional runner signatures. The owner methods are synchronous/no-I/O accessors. No public method or function activates eagerly.

## 7. Complete harness-to-first-intent call order

The only permitted order is:

```text
future harness performs pre-import/read-only freshness and identity gates
-> plan_fresh_isolated_run_directory(...)
-> preflight_fresh_isolated_run_directory(layout=...)
   returns FreshRunDirectoryClaim while run_directory is absent
-> create_deferred_persistence_callbacks(
       claim=claim,
       stage=OBSERVATION_STAGE,
       approved_identity_hashes=...,
       exception_classifier=...,
   )
   returns UNACTIVATED owner without filesystem I/O
-> envelope = owner.provider_call_envelope()
-> sink = owner.post_controller_record_sink()
-> await runner.async_main(
       argv=frozen_argv,
       provider_call_envelope=envelope,
       post_controller_record_sink=sink,
   )
-> runner validates argv/records/protocol
-> runner prepare_rc1_fresh_output(args.output)
   exclusively creates the previously absent output parent/run_directory
-> runner completes its unchanged setup and enters run_records
-> runner retrieval/narrowing/prompt work reaches first llm_complete_rc1
-> runner calls envelope(sample_id, sequence, request_fingerprint, invoke_once)
-> envelope first validates exact callback argument types, frozen first sample/sequence,
   and lowercase request fingerprint without I/O
-> envelope performs the single deferred activation
-> owner verifies the runner-created directory, creates events/, publishes run_opened.json
-> owner transitions UNACTIVATED -> ACTIVE and exposes the one private session internally
-> same envelope rechecks sequence 1/request identity and owner ACTIVE state
-> same envelope publishes 001_P30_NEW_01/01_intent.json durably
-> only afterward may it publish invoking and call invoke_once
```

The harness must not create the run directory, call private activation, delay-install either callback, monkey-patch `async_main`, replace a callback, or call a second owner factory for the same run.

## 8. Publisher phases and exception ownership

### 8.1 Private phase carrier

The generic publisher is private and has exactly:

```text
@dataclass(frozen=True, slots=True)
class _PublicationPhases:
    temp_write_phase: FailurePhase
    final_link_phase: FailurePhase
    parent_fsync_phase: FailurePhase
    cleanup_phase: FailurePhase

def _publish_immutable_bytes_no_replace(
    *,
    final_path: Path,
    temp_path: Path,
    payload: bytes,
    phases: _PublicationPhases,
) -> _PublicationReceipt
```

The generic publisher never guesses a phase. It uses:

- `temp_write_phase` for path/parent/temp validation, exclusive temp creation, write, file `fsync`, and pre-link temp identity/size/hash checks;
- `final_link_phase` for final precheck, hard-link creation, link collision, and linked-inode/size/hash checks;
- `parent_fsync_phase` for first parent open/`fsync` and durability confirmation;
- `cleanup_phase` for owned-temp identity recheck/unlink and cleanup parent `fsync`.

Every raised `PersistencePrimitiveError` therefore has one unambiguous phase. The publisher never sees provider state, sample order, schema, or owner state.

### 8.2 Exact event phase sets

The event publisher alone chooses phase sets:

| Artifact | `temp_write_phase` | `final_link_phase` | `parent_fsync_phase` | `cleanup_phase` |
|---|---|---|---|---|
| `run_opened.json` | `RUN_DIRECTORY_CREATION` | `RUN_DIRECTORY_CREATION` | `RUN_DIRECTORY_CREATION` | `RUN_DIRECTORY_CREATION` |
| `01_intent.json` | `INTENT_PUBLICATION` | `INTENT_PUBLICATION` | `INTENT_PUBLICATION` | `INTENT_PUBLICATION` |
| `02_invoking.json` | `INVOKING_PUBLICATION` | `INVOKING_PUBLICATION` | `INVOKING_PUBLICATION` | `INVOKING_PUBLICATION` |
| `03_returned_raw.json` | `RAW_TEMP_WRITE` | `RAW_FINAL_LINK` | `RAW_PARENT_FSYNC` | `RAW_CALLBACK_RETURN` |
| `03_failed.json` | `PROVIDER_FAILED` | `PROVIDER_FAILED` | `PROVIDER_FAILED` | `PROVIDER_FAILED` |
| `03_unknown.json` | `PROVIDER_UNKNOWN` | `PROVIDER_UNKNOWN` | `PROVIDER_UNKNOWN` | `PROVIDER_UNKNOWN` |
| `04_post_controller_record.json` | `SINK_TEMP_WRITE` | `SINK_FINAL_LINK` | `SINK_PARENT_FSYNC` | `SINK_CALLBACK_ACK` |

`_publish_event` builds/validates the exact event and passes the selected phase set once. It does not catch, translate, retry, repair, or choose a second path. It may add the event receipt to private in-memory state only after the publisher returns normally.

### 8.3 Exception responsibility

| Layer | Responsibility |
|---|---|
| private generic publisher | Maps `lstat/open/write/fsync/link/unlink` and hash/type failures to the stable publication/commit-unknown error code with the exact step phase supplied above. Before final-link success it raises `PersistencePublicationError`; after final-link success any loss of trustworthy durability/cleanup raises `PersistenceCommitUnknownError` with greatest `SinkCommitState`. |
| private event publisher | Selects the artifact's phase set, enforces closed event bytes/path, and lets the generic exception propagate unchanged. Schema or event-binding failures occur before generic publication and use the event's logical phase. |
| deferred callback owner | On any persistence/state/order/binding/activation error, atomically latches the first code/phase/commit state, transitions to `FAILED`, and re-raises the first exception unchanged. Later calls receive `DEFERRED_OWNER_FAILED` with the latched phase. It never retries or remaps the durable prefix. |
| provider exception path | After valid classifier output, the envelope durably publishes `failed` or `unknown`, latches the provider terminal stop, and re-raises the same provider exception. If terminal publication fails, the persistence exception propagates and the owner is `FAILED`. |
| future harness | May catch only at the outer observation boundary to report an already verified prefix. It cannot continue the runner, invoke a second callback, reclassify commit-unknown, or serialize arbitrary exception text. |

## 9. Exact post-controller record closed schema

### 9.1 Top-level fields

`04_post_controller_record.json` contains exactly these 18 top-level keys; no key is optional and no unknown key is accepted:

| Key | Exact type/nullability | Rule/fixed value |
|---|---|---|
| `schema_version` | `str`, non-null | exactly `POST_CONTROLLER_RECORD_SCHEMA_VERSION`, value `prospective_rc3_post_controller_record_v1` |
| `stage` | `str`, non-null | exactly `OBSERVATION_STAGE` |
| `frozen_run_id` | `str`, non-null | exact owner run ID |
| `sequence` | `int`, non-null; `bool` rejected | exact one-based 1–7 |
| `sample_id` | `str`, non-null | exact frozen ID for sequence |
| `event_type` | `str`, non-null | exactly `post_controller_record` |
| `approved_nonsecret_identity_hashes` | closed object, non-null | exact keys/types in section 9.2 |
| `event_payload_sha256` | lowercase 64-hex `str`, non-null | SHA-256 of exact canonical/spliced payload bytes with this member omitted |
| `request_fingerprint` | lowercase 64-hex `str`, non-null | copied from unique durable raw event; never synthesized |
| `raw_event_sha256` | lowercase 64-hex `str`, non-null | SHA-256 of exact final `03_returned_raw.json` bytes |
| `raw_answer_sha256` | lowercase 64-hex `str`, non-null | SHA-256 of exact raw returned string encoded UTF-8 |
| `record_snapshot_sha256` | lowercase 64-hex `str`, non-null | runner-supplied value after equality with recomputed SHA over exact supplied bytes |
| `record_snapshot` | JSON object, non-null | exact runner snapshot byte sequence inserted verbatim as one JSON value; closed nested surface in section 9.3 |
| `snapshot_schema_version` | `str`, non-null | exactly `SNAPSHOT_SCHEMA_VERSION`; must equal nested snapshot value |
| `source_map_version` | `str`, non-null | exactly `SOURCE_MAP_VERSION`; must equal nested snapshot value |
| `operation_counts` | closed object, non-null | exact seven keys in section 9.4 |
| `sample_status` | `str`, non-null | exactly `post_controller_record` |
| `failure_phase` | JSON `null` only | must be null; a post-controller final is not a failure manifest |

The event file itself does not contain a callback-acknowledged/completed boolean and does not claim clean completion.

### 9.2 `approved_nonsecret_identity_hashes`

The nested object contains exactly these keys, each with a lowercase 64-hex `str`, never null:

```text
runner_sha256
architecture_design_sha256
implementation_plan_sha256
runner_static_review_sha256
failed_implementation_note_sha256
interface_design_sha256
persistence_module_sha256
harness_sha256
invocation_manifest_sha256
hold7_input_sha256
controller_sha256
taxonomy_sha256
evaluation_sha256
protocol_sha256
provider_wrapper_sha256
```

No environment, credential, token, header, base URL, endpoint, length, prefix, secret-derived hash, or arbitrary identity key is allowed.

### 9.3 `record_snapshot`

The embedded object has exactly three keys:

| Key | Type/fixed rule |
|---|---|
| `schema_version` | non-null `str`, exactly `evidence_question_result_snapshot_v1` |
| `source_map_version` | non-null `str`, exactly `evidence_question_result_source_map_v1` |
| `record` | non-null JSON object containing the runner serializer's already-frozen complete 66-field projection |

The complete `record_snapshot.record` projection contains exactly these 66 keys and JSON categories; no key may be added, missing, renamed, duplicated, or reordered at the runner serializer authority:

```text
record: object, non-null
triples: array, non-null
paths: array, non-null
topic_hints: array[str], non-null
v3_2_gate_context: array[str], non-null
v3_2_gate_status: str, non-null
v3_2_primary_evidence_hit: bool, non-null
v3_2_semantic_fail_count: int, non-null
v3_2_manual_scoring_ready: bool, non-null
v3_2_hard_narrowing_removed_ids: array[str], non-null
v3_2_direct_prompt_evidence_ids: array[str], non-null
v3_2_blocked_ids_present_in_prompt: bool, non-null
p30_new_05_minimal_fix_applied: bool, non-null
p30_new_05_filtered_or_demoted_ids: array[str], non-null
p30_new_05_fix_reason: str, non-null
raw_top_triples: array[object], non-null
raw_top_paths: array[object], non-null
reranked_top_triples: array[object], non-null
reranked_top_paths: array[object], non-null
min_rerank_score: finite number or null
evidence_traceability_gate_applied: bool, non-null
prompt: str, non-null
answer: str, non-null
citation_constraint_version: str, non-null
raw_citation_constraint_audit: object, non-null
alias_map: object, non-null
raw_alias_answer: str, non-null
detected_aliases: array[str], non-null
valid_aliases: array[str], non-null
invalid_aliases: array[str], non-null
malformed_aliases: array[str], non-null
direct_global_ids_detected: array[str], non-null
canonical_citations: array[str], non-null
canonical_answer: str, non-null
rendered_answer: str, non-null
citation_constraint_status: str, non-null
citation_constraint_blocking: bool, non-null
citation_constraint_failure_reasons: array[str], non-null
citation_format_recoverability_audit_version: str, non-null
citation_format_recoverability_status: str, non-null
citation_format_recoverability_edits: array[object], non-null
recoverable_citation_validation_answer: str, non-null
recoverable_surface_citation_status: str, non-null
recoverable_surface_citation_failure_reasons: array[str], non-null
prompt_global_id_leakage_detected: bool, non-null
prompt_global_id_leakage_terms: array[str], non-null
citation_retry_effective_enabled: bool, non-null
citation_retry_disabled_reason: str, non-null
retry_on_invalid_ids: bool, non-null
max_id_retry: int, non-null
initial_answer: str, non-null
initial_evidence_check: object, non-null
retry_attempts: int, non-null
final_answer: str, non-null
final_evidence_check: object, non-null
id_retry_status: str, non-null
non_evidence_risks: array[str], non-null
evidence_check: object, non-null
skeleton_template_audit: object, non-null
v3_4_skeleton_template_audit: object, non-null
canonicalization_audit: object, non-null
v3_3_boundary_canonicalization_audit: object, non-null
method_controller_audit: object, non-null
elapsed_seconds: finite number, non-null
dry_run: bool, non-null
rc1_generation_audit: object or null
```

Nested objects/array items retain the runner serializer's exact recursive dataclass projection and supplied bytes. Persistence does not define a second semantic schema for those runner-owned structures. It validates only the snapshot's exact three-key top level, the exact 66-key projection membership/order already asserted by the runner serializer contract, and the two binding values at full paths `record_snapshot.record.record.question_id` and `record_snapshot.record.raw_alias_answer`. `record_snapshot.record.record.question_id` must be an exact `str` equal to callback `sample_id`; `record_snapshot.record.raw_alias_answer` must be an exact `str` whose UTF-8 SHA equals `raw_answer_sha256`. It does not revalidate controller meanings, parse answer text, fill fields, drop fields, or run the runner serializer.

The module hashes supplied snapshot bytes before decode, decodes only for closed/version/binding checks, and constructs the outer file by canonical byte-splicing the original snapshot bytes. It never calls `json.dumps` on the parsed snapshot. Both omit-self payload hashing and final event construction use the same verbatim snapshot byte segment.

### 9.4 `operation_counts`

The object contains exactly:

```text
provider_attempt_count
provider_invocation_count
returned_generation_count
raw_durable_count
post_controller_durable_count
completed_sample_count
controller_processing_count
```

Each value is a closed count object with exactly:

```text
value: int | null
basis: "observed_event" | "unknown"
scope: "sample"
evidence_refs: list[str]
```

`bool` is rejected as an integer. Each evidence reference is a relative module-owned event path; absolute paths are forbidden. At file construction the fixed values are:

```text
intent ref   = events/<sequence as zero-padded 3 digits>_<sample_id>/01_intent.json
invoking ref = events/<sequence as zero-padded 3 digits>_<sample_id>/02_invoking.json
raw ref      = events/<sequence as zero-padded 3 digits>_<sample_id>/03_returned_raw.json
```

| Count | `value` | `basis` | `evidence_refs` |
|---|---:|---|---|
| `provider_attempt_count` | `1` | `observed_event` | exact relative `01_intent.json` path |
| `provider_invocation_count` | `1` | `observed_event` | exact relative `02_invoking.json` path |
| `returned_generation_count` | `1` | `observed_event` | exact relative `03_returned_raw.json` path |
| `raw_durable_count` | `1` | `observed_event` | exact relative `03_returned_raw.json` path |
| `post_controller_durable_count` | `null` | `unknown` | empty list |
| `completed_sample_count` | `null` | `unknown` | empty list |
| `controller_processing_count` | `null` | `unknown` | empty list |

The artifact cannot claim its own future parent-`fsync` or callback return. After publication, only live lifecycle state and later harness projection may count post-controller durability/acknowledgement; the immutable file is never rewritten.

## 10. Corrected errors and concurrency rejection

The original stable error enum is preserved and adds exactly:

```text
DEFERRED_ACTIVATION_CONCURRENT=deferred_activation_concurrent
DEFERRED_OWNER_FAILED=deferred_owner_failed
SINK_BEFORE_ACTIVATION=sink_before_activation
```

All three map only to `PersistenceStateConflictError`.

Activation validation failures retain their specific original codes (`RUN_DIRECTORY_MISSING`, `RUN_DIRECTORY_SYMLINK`, `RUN_DIRECTORY_IDENTITY_CHANGED`, `ARTIFACT_FINAL_EXISTS`, `ARTIFACT_TEMP_EXISTS`, `ARTIFACT_SYMLINK`, or the exact publication code) and always use `FailurePhase.RUN_DIRECTORY_CREATION`. `DEFERRED_ACTIVATION_CONCURRENT` also always uses `RUN_DIRECTORY_CREATION`. A later call after any latch uses `DEFERRED_OWNER_FAILED` with the original latched phase; it does not erase the first failure recorded in `lifecycle_view`.

Concurrent first envelope calls are prohibited even if their arguments match. The second observer permanently fails the owner; the first must stop before intent on its next guarded check. Reentrant first envelope invocation, two event loops, two threads, duplicate first provider callback invocation, or a sink racing activation are treated as conflict, never serialization. Repeated calls to the three no-I/O owner accessor methods remain permitted and return the same stored callback/view behavior. After `ACTIVE`, legitimate later callbacks reuse the private session; any repeated sample, same-sequence second provider call, second sink, reordered sequence, or next sample before prior callback acknowledgement uses the existing stable order/state/binding errors and permanently fails the owner.

An activation or callback failure cannot be swallowed. The runner receives the exception through its existing envelope/sink await. No `finally` invokes a provider thunk or acknowledges a sink. No failure path permits second activation, provider retry, later sample, resume, repair, alternate name, or new owner for that run ID.

## 11. State machines and durable-prefix interpretation

The provider state remains:

```text
unstarted -> intent -> invoking -> returned_raw | failed | unknown
```

The sink state remains:

```text
temp_written -> final_link_published -> parent_fsync_confirmed -> callback_acknowledged
```

The owner activation/availability state is:

```text
UNACTIVATED -> ACTIVE
UNACTIVATED -> FAILED
ACTIVE -> FAILED
FAILED is terminal
```

`ACTIVE -> FAILED` occurs only for a callback-owned persistence/state/order/binding failure or a provider failed/unknown terminal durably observed by the envelope. A controller exception outside either callback is reported by the future harness and aborts the runner, but it does not fabricate an owner transition after the fact.

No sink path transitions `UNACTIVATED -> ACTIVE`. A final visible without parent durability or normal callback return remains `post_controller_commit_unknown`. `callback_acknowledged` is live-process evidence only. Raw-only, earlier-completed/later-failed, terminal failed/unknown, temp-only, link-visible/commit-unknown, and full seven-sample clean completion remain strictly distinct. Only the future harness may declare clean completion after seven exact raw events, seven durable post-controller records, seven live acknowledgements, runner final-output success/durability, zero prohibited counts, and absence of terminal failure. No partial prefix is a smaller success, hold7 pass, RC3 stability result, or provider readiness result.

## 12. Preserved boundaries and prohibited responsibilities

This correction preserves without widening:

- independent primitives module and separate future harness;
- fixed one-based hold7 order and lowercase request-fingerprint identity;
- provider intent before exactly one invocation, no retry/regeneration/resume/fallback/cache substitution;
- exact returned string and exact runner snapshot bytes;
- unique raw event/request fingerprint/raw-answer/snapshot binding;
- same-directory exclusive temp, hard-link no-replace, file/parent `fsync`, fixed names, symlink/collision/race rejection;
- fail-closed state/order/SHA/schema conflicts and immediate propagation;
- immutable partial prefixes and strict unknown/completion separation;
- runner ownership of output-parent creation, provider thunk, snapshot serialization, controller facts, and final runner output;
- future harness ownership of CLI, preflight, identity/config-presence/model gates, classifier, runner invocation, terminal/completion manifests, aggregate counts, result, and final-output durability;
- zero persistence ownership of controller, taxonomy, citation, typed, relation, scope, semantic boundary, RC3 occurrence, evaluation, retrieval, provider wrapper, answer parsing, or action codes.

Neither module nor harness may parse an answer to fill a field, reserialize snapshot bytes, call/reimplement method logic, overwrite/repair artifacts, or expand to full hold, frozen30, baseline, manual scoring, stability, or generalization claims.

## 13. Implementation file scope

The next separately authorized implementation stage may create exactly:

```text
results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_implementation_v2_note.md
```

It may modify, overwrite, or delete no existing file. In particular it must not modify the runner, input design, this correction, failed note, architecture/plan/review, controller, taxonomy, protocol, evaluation, wrapper, inputs, historical artifacts, or future harness. It implements the corrected API only and stops. It must not create or execute a harness, validator, run directory, fake artifact, provider path, test, import, AST/compile check, or API preflight.

## 14. Later static review and no-API validation boundary

A separately authorized static review may verify exact raw identities, corrected `__all__`, removed-name absence, deferred owner construction/no-I/O, private one-shot activation, shared callbacks/session, phase-set propagation, exact schema/byte-splicing, state/error latching, forbidden imports/calls, and no runner/harness change. It may create only its approved review report and must not execute the module unless a later authorization explicitly permits a compile-only check.

Only after passing static review may a separately designed one-shot no-API validator use validator-local fresh temporary directories and fake callables to cover: runner-timing simulation, pre-callback missing directory, runner-created directory activation, concurrent/reentrant first calls, activation failure latch, sink-before-active, same-owner callbacks, lifecycle views at all states, phase-specific failure injection, exact closed post-controller schema, byte identity, binding/order, symlink/collision/race rejection, stop-at-N, and commit-unknown. It must not create the prospective observation run directory, call project provider/retrieval/generation/controller paths, inspect environment/secrets, or populate API evidence.

No static review or validation occurs in this correction stage.

## 15. Prohibited actions in this stage

- no Python source creation/modification;
- no original-design or existing-file modification/overwrite/deletion;
- no AST, compile, `py_compile`, import, test, validator, harness, dry-run, replay;
- no provider/API/network/retrieval/generation;
- no `.env`, environment-value, key, token, base URL, endpoint, credential, header, or secret read;
- no run directory, event, receipt, manifest, snapshot, or mock artifact;
- no runner change, callback monkey patch, pre-created output parent, or mid-run callback installation;
- no automatic transition to implementation.

## 16. Blocking findings

No blocking finding remains for the narrowly bounded corrected persistence-primitives implementation stage. The callback/session/directory cycle is closed by a pre-run no-I/O owner and one deferred provider-envelope activation after the unchanged runner creates the directory. Publisher phases, post-controller closed schema, shared callback ownership, concurrency rejection, lifecycle timing, and failure latching are now unique.

Runtime filesystem semantics, failure injection, and provider-specific exception classification remain intentionally unvalidated downstream matters. Any inability to implement the exact correction with standard-library-only code must fail closed rather than widen or reinterpret the design.

## 17. Readiness

```text
ready_for_bounded_prospective_RC3_hold7_API_observation_persistence_primitives_implementation_only
```

This readiness is only for a later explicit task creating the two files in section 13. It is not persistence validation, harness readiness, provider/API readiness, hold7 success, RC3 stability, fresh-provider success, or API execution authorization.
