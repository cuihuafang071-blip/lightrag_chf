# prospective RC3 hold7 API observation persistence primitives no-API validator design

## 1. Stage and scope

```text
stage=bounded_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_design_only
goal=freeze_one_standard_library_validator_local_one_shot_no_API_validator
python_creation_or_modification=prohibited_in_this_stage
validator_execution=prohibited_in_this_stage
STOP_AFTER=this_design_document
```

This document designs only a validator for the frozen persistence primitives. It creates no validator source, temporary root, case directory, case artifact, receipt, result, inventory, harness, or API observation. It does not import, parse with AST, compile, or execute Python. The validator described here may later establish only bounded local persistence behavior under synthetic fixtures and controlled local filesystem faults. It cannot establish provider/API behavior, real prospective hold7 success, or RC3 success.

## 2. Frozen input gate

All seven frozen files were rehashed from exact raw bytes before this document was created.

| Identity | Exact path | Required and observed SHA-256 | Result |
|---|---|---|---|
| corrected persistence module | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `66481b1aebb00d05f52302534d164d431e808298388b2f0c841a80d8fdfe4f05` | MATCH |
| source correction note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_source_correction_note.md` | `6b985bf038b025e0745cf700e775ca11b429b97c048dbeed634f73d272a7a2d9` | MATCH |
| static review v3 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_complete_static_review_v3.md` | `99ecdcc9cec66a0bc61940daa7fdb29a02207098977b538d9f38016633d6edba` | MATCH |
| exception mapping plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_correction_plan.md` | `b0d69b26da29521031ee7f73f5e381d048dc84dfeb68ca71cfde6c87acaebd17` | MATCH |
| directory-fsync clarification | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_directory_fsync_error_contract_design_clarification.md` | `abb2dcc404c79fb96834b78506dc4306f83077faf2b67531fccb1b672ee72a2a` | MATCH |
| controlling Correction v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design_correction_v2.md` | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` | MATCH |
| runner, identity/read-only timing authority only | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | MATCH |

The sole output path for this stage was absent. A mismatch at any gate would have required the failed-stop readiness without creating this document.

## 3. Frozen future file topology

### 3.1 Validator source and module

The only future validator source is:

```text
path=results_v3/min_exec_v1/validate_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_v1.py
module_name=validate_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_v1
```

It is a one-shot executable validator, not a reusable library, test suite, pytest file, harness, provider wrapper, or project runtime module. It accepts only these three required identity arguments and no others:

```text
--expected-validator-sha256
--expected-validator-design-sha256
--expected-validator-static-review-sha256
```

Each value must be lowercase 64-hex. The later execution authorization must freeze the exact values. The validator computes all three before claiming its one-shot root and fails closed on mismatch. The design SHA is the raw SHA of this document as created; the implementation note must freeze it. The source SHA is frozen by the implementation note and static review. The static-review SHA is frozen by the later execution authorization.

### 3.2 Stage documents and execution artifacts

The exact future paths are:

| Role | Exact path |
|---|---|
| implementation note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_implementation_note.md` |
| validator static review | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_static_review.md` |
| fixed validator-local one-shot root | `results_v3/min_exec_v1/prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_v1_01` |
| case directory parent | `results_v3/min_exec_v1/prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_v1_01/cases` |
| case-state | `results_v3/min_exec_v1/prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_v1_01/case_state.json` |
| aggregate result | `results_v3/min_exec_v1/prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_v1_01/validator_result.json` |
| artifact inventory | `results_v3/min_exec_v1/prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_v1_01/artifact_inventory.json` |
| one-shot run/completion receipt | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_one_shot_run_receipt.json` |
| read-only completion review | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_completion_review.md` |

Every JSON final has one exact sibling temporary path formed by appending `.tmp`. No alternate suffix, retry name, rollover, timestamped root, or second run number is permitted.

The fixed root itself is the one-shot claim. Execution must require the root, its aggregate artifacts/temps, and the outside receipt/temp all absent, then create the root with one exclusive `os.mkdir(..., 0o700)`. If root creation succeeds, the attempt is consumed even if the process later fails. The validator never deletes or reuses the root. An existing root or receipt is a failed-stop precondition, not authorization to resume.

## 4. Import, dependency, and prohibited-operation boundary

The validator source may import only Python standard-library modules and exactly:

```python
import prospective_rc3_hold7_api_observation_persistence_primitives_v1 as persistence
```

The standard-library allowlist is closed to modules needed for: `argparse`, `asyncio`, `builtins`, `contextlib`, `dataclasses`, `hashlib`, `json`, `math`, `os`, `pathlib`, `socket`, `stat`, `sys`, `threading`, `time`, and typing helpers. An implementation may use a smaller subset but may not add another module.

It must not import or dynamically load the runner, controller, taxonomy, evaluation, protocol, provider wrapper, retrieval/generation code, any other project module, pytest, or any third-party package. It may hash the seven exact frozen files before import, but it may not execute or import six of them. The runner is a raw-byte identity input only.

The validator must install a process-local standard-library audit guard before the persistence import. It fails closed and increments a prohibited-attempt counter on socket connect/bind/listen, subprocess/process launch, shell execution, or dynamic code execution outside normal import. It must not call `os.getenv`, access `os.environ`, load dotenv, inspect configuration, read credentials, resolve provider endpoints, or serialize an arbitrary exception message, representation, traceback, or local absolute environment value.

The validator has no provider/API/network/retrieval/generation capability. Every provider thunk and classifier is a validator-local callable defined in the validator source. No fake callable is shared with production code or written outside the validator root.

## 5. Validator-local root and runner-order fixture model

### 5.1 Case isolation

There are exactly 99 cases in section 10. Their directories are deterministic:

```text
<one-shot-root>/cases/<three-digit-global-ordinal>_<case-id>/
```

Thus the first is `cases/001_A001/` and the last is `cases/099_F007/`. Each case directory is created once with mode `0o700`. Its persistence base is `<case-directory>/base`; its frozen run ID is `validator_<lowercase-case-id>`. No case reads another case directory. No setup, collision, failure, or success directory is reused. Later case directories are not created after a first failure.

The validator does not use the prospective API observation directory prefix outside these case-local bases, does not read or write historical run artifacts, and does not clean case artifacts. All inventory paths are relative to the one-shot root; absolute paths are never serialized.

### 5.2 Exact simulated runner construction order

Every owner/callback case uses this order without substitution:

```text
create case/base as a real directory
-> plan_fresh_isolated_run_directory(base_directory=case/base, frozen_run_id=...)
-> preflight_fresh_isolated_run_directory(layout=...) while run_directory is absent
-> create_deferred_persistence_callbacks(claim=..., stage=OBSERVATION_STAGE,
                                         approved_identity_hashes=fixture,
                                         exception_classifier=local classifier)
-> obtain envelope and sink from the owner
-> validator creates exactly layout.run_directory with mode 0o700
   to simulate the runner-owned fresh output-parent creation
-> first valid provider envelope performs deferred activation
```

Cases whose purpose is missing/symlink/nonfresh behavior stop or alter this order only at the explicitly named step. The validator never calls private activation directly. Private helper calls are allowed only for isolated generic-publisher, directory-helper, raw-binding, snapshot-validation cases, and the single B009 reentrant-owner probe explicitly identified below.

### 5.3 Fixed non-secret identity fixture

`ApprovedIdentityHashes` is populated with its exact 15 fields. Each value is `sha256(("validator-local:" + field_name).encode("utf-8")).hexdigest()`, except `runner_sha256` and `persistence_module_sha256`, which use their frozen observed values. These are synthetic non-secret identities only. No environment/configuration/provider value enters the fixture.

## 6. Synthetic provider and snapshot fixtures

### 6.1 Provider fakes

Every successful thunk is a validator-local async function with a private integer invocation counter and returns one preconstructed nonempty `str` object:

```text
validator-local-raw-answer:<case-id>:<sequence>
```

The pass condition requires invocation count exactly one and `envelope_result is returned_object`. Failure thunks raise one preconstructed local exception object; pass requires the same object to be re-raised where the contract requires provider-exception identity. There is no retry callable and no second provider attempt.

The local classifier has an explicit closed table:

| Local exception tag | Disposition |
|---|---|
| `definitive` | `FAILED / DEFINITIVE_FAILURE` |
| `timeout` | `UNKNOWN / TIMEOUT_UNKNOWN` |
| `cancellation` | `UNKNOWN / CANCELLATION_UNKNOWN` |
| `connection` | `UNKNOWN / CONNECTION_UNKNOWN` |
| `acknowledgement` | `UNKNOWN / ACKNOWLEDGEMENT_UNKNOWN` |
| `unclassified` | `UNKNOWN / UNCLASSIFIED_UNKNOWN` |

These tags/classes are validator-local and contain no provider text or configuration. Separate cases make the classifier raise a local sentinel exception or return `object()`.

### 6.2 Synthetic snapshot

The validator does not import/copy/run the runner serializer or controller. It defines the exact frozen 66-key record projection locally from the governing design. Values follow the frozen JSON categories only:

- object fields are `{}`, except nested `record` is `{"question_id": sample_id}`;
- array fields are `[]`;
- string fields are stable `"validator_local"`, except `raw_alias_answer` is the exact returned raw string;
- Boolean fields are `false`;
- integer/count fields are `0` with bool excluded;
- `min_rerank_score` is `null`, `elapsed_seconds` is `0.0`, and `rc1_generation_audit` is `null`.

The top level is exactly `schema_version`, `source_map_version`, and `record`. Canonical bytes are produced with UTF-8 `json.dumps(..., ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)`. This fixture validates persistence shape and binding only. It is not represented as a real controller result, runner-serializer equivalence, method output, or hold7 evidence.

## 7. Expected visible-prefix vocabulary

Every case records an exact `lstat` inventory and must reject unlisted module-owned names. The matrix uses these abbreviations:

| Prefix | Required visible case-local prefix |
|---|---|
| `Q0` | case scaffolding only; no planned persistence run directory |
| `R0` | simulated runner-owned run directory only; no `events/` or `run_opened.json` |
| `E0` | `R0` plus real `events/` and durable `run_opened.json`, with no temp |
| `I1` | `E0` plus sample-1 directory and durable `01_intent.json` |
| `V1` | `I1` plus durable `02_invoking.json` |
| `RR1` | `V1` plus durable `03_returned_raw.json`, no competing terminal/temp |
| `PF1` | `V1` plus only durable `03_failed.json` |
| `PU1` | `V1` plus only durable `03_unknown.json` |
| `ACKn` | exact samples 1 through n each have returned-raw and durable post-controller final, no temps, and live `CALLBACK_ACKNOWLEDGED`; later samples are unstarted |
| `RR1*` | an intentionally corrupted case-local returned-raw fixture remains visible and is marked invalid; it is never counted durable/complete |
| `GT` | isolated generic publisher has only its owned temp |
| `GL` | generic temp and final are visible after link; parent durability is unknown |
| `GDT` | generic final is parent-fsync-confirmed but temp cleanup/durability is incomplete |
| `GD` | generic final is durable, temp absent, cleanup parent fsync confirmed |

An expected collision or symlink is listed in addition to the nearest prefix. “Durable” in this vocabulary is allowed only after the relevant successful parent `fsync` returned in the local process. A visible final at `GL` is never upgraded by visibility.

## 8. Failure-injection mechanism

Failure injection is permitted only inside the validator process and only while one case is active. A single context manager stores the exact original object and temporarily replaces one existing low-level callable referenced as `persistence.os.<name>`, limited to `open`, `write`, `read`, `fsync`, `lstat`, `link`, `unlink`, or `mkdir`.

Each wrapper:

1. delegates all non-target calls to the saved original;
2. identifies its target by validator-local path and, where necessary, descriptor type or target ordinal;
3. records total calls, target matches, and injected actions;
4. performs exactly one injected action;
5. fails the case if the target is not reached exactly once or is reached more than once;
6. is restored in `finally`, verifying that the installed wrapper is still the active attribute before restoration;
7. permits no result writer, case setup, cleanup, or next case while installed.

The concurrency gates may use `threading.Event` and bounded monotonic deadlines, but only a patched target `os.mkdir` may pause the activation path. Timeout, nondeterministic ordering, inability to distinguish the target descriptor/path, missing hard-link/symlink/directory-fsync support, or restoration failure is an unexpected validator failure and causes `FAILED_STOP`; no case is skipped.

Injection may raise a validator-local `OSError`, return one deliberately short positive write once, create one competing final with the saved original link, or return/raise one deterministic target `lstat` observation. It may not replace a persistence function, exception class, owner method, controller, runner, provider, serializer, or project source; modify source bytes; touch a production/historical artifact; or remain installed across cases.

## 9. Per-case result contract

Every manifest entry and observed record has these closed fields:

```text
ordinal
case_id
family
purpose
case_directory_relative
expected_exception_class
expected_code
expected_phase
expected_commit_state
expected_propagated_local_exception_tag
expected_visible_prefix
expected_owner_activation_state
expected_provider_state
expected_sink_state
expected_callback_acknowledged
expected_injection_target_hits
pass_predicates
observed (same stable fields, artifact inventory refs, and integer counters only)
status = PASS | FAILED | NOT_RUN
```

`None` is written as JSON null. No arbitrary exception text/repr/traceback is recorded. For no-exception cases the four exception fields are null. A provider-exception case names only its local stable tag.

## 10. Fixed case manifest and order

The global ordinal is the row order below. Any unexpected observation stops immediately; remaining rows are `NOT_RUN` and their directories remain absent.

Exception-class shorthand in the tables is exact: `Identity`=`PersistenceIdentityError`, `Freshness`=`PersistenceFreshnessError`, `Order`=`PersistenceOrderError`, `StateConflict`=`PersistenceStateConflictError`, `HashMismatch`=`PersistenceHashMismatchError`, `Binding`=`PersistenceBindingError`, `Serialization`=`PersistenceSerializationError`, `Publication`=`PersistencePublicationError`, and `CommitUnknown`=`PersistenceCommitUnknownError`. Every listed injection case has `expected_injection_target_hits=1`; every non-injection case has `0`.

### A. Identity and layout — ordinals 001–014

| Ordinal / ID | Action | Expected exception `(class, code, phase, commit)` | Prefix / required pass condition |
|---|---|---|---|
| 001 `A001` | verify exact seven pairs, tuple order, canonical order SHA, budget 7 | none | `Q0`; every public identity equals its fixed pair and order SHA is `4a42190803d70e224075f4d48364dd6482a0967613d9c158fff44c68e809197d` |
| 002 `A002` | plan with relative base | Freshness, `INVALID_BASE_DIRECTORY`, `PREFLIGHT`, null | `Q0` |
| 003 `A003` | plan with absolute lexical base containing `..` | Freshness, `INVALID_BASE_DIRECTORY`, `PREFLIGHT`, null | `Q0` |
| 004 `A004` | plan with invalid run ID | Identity, `INVALID_FROZEN_RUN_ID`, `PREFLIGHT`, null | `Q0` |
| 005 `A005` | request identity with non-lowercase/non-64 fingerprint | Identity, `REQUEST_FINGERPRINT_INVALID`, `PREFLIGHT`, null | `Q0` |
| 006 `A006` | wrong sequence/sample pair | Order, `SAMPLE_IDENTITY_INVALID`, `PREFLIGHT`, null | `Q0` |
| 007 `A007` | fresh base preflight | none | run and receipt absent; claim device/inode equal base `lstat`; no creation |
| 008 `A008` | pre-create planned run directory before preflight | Freshness, `RUN_DIRECTORY_NOT_FRESH`, `PREFLIGHT`, null | collision remains; no module child |
| 009 `A009` | base path is symlink to validator-local real directory | Freshness, `ARTIFACT_SYMLINK`, `PREFLIGHT`, null | symlink unchanged |
| 010 `A010` | outside-run pre-provider receipt path is symlink | Freshness, `ARTIFACT_SYMLINK`, `PREFLIGHT`, null | receipt symlink unchanged; run absent |
| 011 `A011` | factory and callback accessors while run absent | none | byte-for-byte `lstat` inventory before/after equal; owner `UNACTIVATED`; all samples unstarted |
| 012 `A012` | first valid envelope while runner directory remains absent | Freshness, `RUN_DIRECTORY_MISSING`, `RUN_DIRECTORY_CREATION`, null | no thunk; owner `FAILED`; run absent |
| 013 `A013` | replace simulated runner directory with symlink before first envelope | Freshness, `RUN_DIRECTORY_SYMLINK`, `RUN_DIRECTORY_CREATION`, null | no thunk; symlink unchanged; owner `FAILED` |
| 014 `A014` | exact runner order then successful first envelope | none | `RR1`; one activation, one thunk; owner `ACTIVE` |

### B. Deferred owner and concurrency — ordinals 015–025

| Ordinal / ID | Action | Expected exception/state | Prefix / required pass condition |
|---|---|---|---|
| 015 `B001` | call both accessors repeatedly before activation | none | `Q0`; each accessor returns the identical stored callable object; both `__self__` are the same owner |
| 016 `B002` | activate through envelope and inspect callback/session ownership | none | `RR1`; one private session only; both callbacks still bind same owner |
| 017 `B003` | invoke sink before activation | StateConflict, `SINK_BEFORE_ACTIVATION`, `POST_CONTROLLER_BINDING`, null | no run creation; owner `FAILED`; thunk zero |
| 018 `B004` | first provider call is frozen sequence 2 | Order, `SEQUENCE_OUT_OF_ORDER`, `INTENT_PUBLICATION`, null | `R0`; no activation/thunk; owner `FAILED` |
| 019 `B005` | repeat sample-1 provider after its returned-raw | StateConflict, `PROVIDER_STATE_CONFLICT`, `INTENT_PUBLICATION`, null | `RR1`; first thunk count stays one; owner `FAILED` |
| 020 `B006` | call sample 2 after sample-1 raw but before sink ack | Order, `SEQUENCE_OUT_OF_ORDER`, `INTENT_PUBLICATION`, null | `RR1`; sample 2 unstarted; owner `FAILED` |
| 021 `B007` | call sample-1 sink twice | second call: Order, `SEQUENCE_OUT_OF_ORDER`, `POST_CONTROLLER_BINDING`, null | `ACK1`; first ack unchanged; no second temp |
| 022 `B008` | two first envelopes; patched events `mkdir` blocks first until second observes in-progress | second: StateConflict `DEFERRED_ACTIVATION_CONCURRENT`; first: StateConflict `DEFERRED_OWNER_FAILED`; both `RUN_DIRECTORY_CREATION`, null | no thunk; owner `FAILED`; target gate hit once; at most honest events-directory prefix |
| 023 `B009` | patched first events `mkdir` calls `owner._ensure_active_from_provider(identity=first_identity)` once reentrantly before delegating to saved `mkdir` | inner `DEFERRED_ACTIVATION_CONCURRENT`; outer `DEFERRED_OWNER_FAILED`; `RUN_DIRECTORY_CREATION`, null | no thunk; events may remain; run-opened/intent absent; owner `FAILED` |
| 024 `B010` | inject one activation `mkdir` OSError | Publication, `TEMP_CREATE_FAILED`, `RUN_DIRECTORY_CREATION`, null | `R0`; owner lifecycle retains exact first failure; no thunk |
| 025 `B011` | cause missing-run activation failure, then call either callback again | first Freshness `RUN_DIRECTORY_MISSING`; later StateConflict `DEFERRED_OWNER_FAILED` with `RUN_DIRECTORY_CREATION`, null | no I/O on later call; lifecycle still records original missing-run code |

### C. Provider lifecycle — ordinals 026–039

| Ordinal / ID | Action | Expected outcome | Prefix / required pass condition |
|---|---|---|---|
| 026 `C001` | seven provider+sink pairs in exact frozen order | no exception | `ACK7`; exactly seven thunks, seven raw finals, seven post-controller finals; no later/alternate name |
| 027 `C002` | after intent returns, target the invoking-temp exclusive `os.open`, assert durable intent final/no intent temp, then raise once | Publication, `TEMP_CREATE_FAILED`, `INVOKING_PUBLICATION`, null | `I1`; invoking final/temp absent; thunk zero; reaching the target proves intent publication returned before invoking began |
| 028 `C003` | one successful provider with preconstructed raw string | no exception | `RR1`; thunk count 1; returned object identity is exact; no retry |
| 029 `C004` | local definitive exception | same `definitive` exception object | `PF1`; owner `FAILED/PROVIDER_FAILED`; only failed terminal; samples 2–7 unstarted |
| 030 `C005` | local timeout exception | same `timeout` object | `PU1`; terminal code `TIMEOUT_UNKNOWN`; owner failure phase `PROVIDER_UNKNOWN` |
| 031 `C006` | local cancellation exception | same `cancellation` object | `PU1`; `CANCELLATION_UNKNOWN` |
| 032 `C007` | local connection exception | same `connection` object | `PU1`; `CONNECTION_UNKNOWN` |
| 033 `C008` | local acknowledgement exception | same `acknowledgement` object | `PU1`; `ACKNOWLEDGEMENT_UNKNOWN` |
| 034 `C009` | local unclassified exception with valid classifier result | same `unclassified` object | `PU1`; `UNCLASSIFIED_UNKNOWN` |
| 035 `C010` | provider raises; classifier raises local sentinel | StateConflict, `PROVIDER_CLASSIFICATION_INVALID`, `PROVIDER_UNKNOWN`, null | `PU1` with fallback `UNCLASSIFIED_UNKNOWN`; owner failure code is classification-invalid; no retry |
| 036 `C011` | provider raises; classifier returns `object()` | StateConflict, `PROVIDER_CLASSIFICATION_INVALID`, `PROVIDER_UNKNOWN`, null | same fallback `PU1`; no raw/failed competitor |
| 037 `C012` | thunk returns empty string | StateConflict, `PROVIDER_RETURN_INVALID`, `RAW_CALLBACK_RETURN`, null | fallback `PU1`; thunk one; no returned-raw |
| 038 `C013` | thunk returns non-string local object | StateConflict, `PROVIDER_RETURN_INVALID`, `RAW_CALLBACK_RETURN`, null | fallback `PU1`; thunk one; no returned-raw |
| 039 `C014` | definitive terminal plus explicit terminal/name/counter audit | same local exception | exactly intent, invoking, failed; unknown/raw and all temps absent; no retry; samples 2–7 unstarted |

### D. Raw and snapshot binding — ordinals 040–068

All failing D cases begin from an independent valid `RR1` unless stated otherwise. They expect `POST_CONTROLLER_BINDING` and null commit state.

| Ordinal / ID | Mutation/action | Expected exception | Prefix / required pass condition |
|---|---|---|---|
| 040 `D001` | read and independently canonical-check returned-raw bytes | none | `RR1`; full-file SHA, omit-self payload SHA, fingerprint, prior hashes, exact string and raw-answer SHA all equal |
| 041 `D002` | remove case-local returned-raw before sink | Binding, `RAW_BINDING_MISSING` | intent/invoking remain; no snapshot temp |
| 042 `D003` | copy exact raw event into another frozen sample path to duplicate identity | Binding, `RAW_BINDING_DUPLICATE` | duplicate remains; no snapshot temp |
| 043 `D004` | add competing `03_failed.json` | Binding, `RAW_BINDING_DUPLICATE` | competing final remains |
| 044 `D005` | add competing `03_unknown.json` | Binding, `RAW_BINDING_DUPLICATE` | competing final remains |
| 045 `D006` | add one terminal `.tmp` | Freshness, `ARTIFACT_TEMP_EXISTS` | temp remains; no sink temp |
| 046 `D007` | replace returned-raw with validator-local symlink | Freshness, `ARTIFACT_SYMLINK` | symlink unchanged; no follow |
| 047 `D008` | change returned-raw bytes without changing session SHA | HashMismatch, `RAW_EVENT_HASH_MISMATCH` | `RR1*`; failure before JSON binding |
| 048 `D009` | canonical rewrite request fingerprint and self hash; update only private file SHA to reach binding check | HashMismatch, `RAW_EVENT_HASH_MISMATCH` | `RR1*`; stored request identity wins |
| 049 `D010` | canonical rewrite returned string with inconsistent raw-answer SHA; update only private file SHA | HashMismatch, `RAW_EVENT_HASH_MISMATCH` | `RR1*`; raw-answer integrity check rejects |
| 050 `D011` | snapshot SHA is uppercase/non-64 | HashMismatch, `SNAPSHOT_SHA_INVALID` | `RR1`; no snapshot temp |
| 051 `D012` | valid lowercase supplied SHA differs from exact bytes | HashMismatch, `SNAPSHOT_SHA_MISMATCH` | `RR1`; hash checked before decode |
| 052 `D013` | invalid UTF-8 snapshot with matching SHA | Serialization, `SNAPSHOT_UTF8_INVALID` | `RR1` |
| 053 `D014` | malformed JSON with matching SHA | Serialization, `SNAPSHOT_JSON_INVALID` | `RR1` |
| 054 `D015` | duplicate JSON key | Serialization, `SNAPSHOT_JSON_INVALID` | `RR1` |
| 055 `D016` | JSON `NaN`/nonfinite constant | Serialization, `SNAPSHOT_JSON_INVALID` | `RR1` |
| 056 `D017` | valid non-object JSON top level | Serialization, `SNAPSHOT_JSON_INVALID` | `RR1` |
| 057 `D018` | top-level key missing/extra | Binding, `SNAPSHOT_SCHEMA_MISMATCH` | `RR1` |
| 058 `D019` | wrong snapshot schema version | Binding, `SNAPSHOT_SCHEMA_MISMATCH` | `RR1` |
| 059 `D020` | wrong source-map version | Binding, `SNAPSHOT_SOURCE_MAP_MISMATCH` | `RR1` |
| 060 `D021` | wrong nested question ID/callback sample binding | Binding, `SNAPSHOT_SAMPLE_MISMATCH` | `RR1` |
| 061 `D022` | one frozen record field missing | Binding, `SNAPSHOT_SCHEMA_MISMATCH` | `RR1` |
| 062 `D023` | one extra record field | Binding, `SNAPSHOT_SCHEMA_MISMATCH` | `RR1` |
| 063 `D024` | exact field set serialized in non-sorted insertion order | Binding, `SNAPSHOT_SCHEMA_MISMATCH` | `RR1` |
| 064 `D025` | `raw_alias_answer` differs from durable raw | HashMismatch, `RAW_ANSWER_HASH_MISMATCH` | `RR1` |
| 065 `D026` | after successful sink, directly request the consumed raw binding | StateConflict, `RAW_BINDING_CONSUMED` | `ACK1`; no second temp/final |
| 066 `D027` | invoke sink again after successful ack | Order, `SEQUENCE_OUT_OF_ORDER` | `ACK1`; no second write |
| 067 `D028` | valid sink; locate exact snapshot byte segment in outer bytes | none | `ACK1`; exact supplied snapshot occurs once immediately as `record_snapshot` value; parsed snapshot is never used for output bytes |
| 068 `D029` | valid sink; audit closed schemas | none | `ACK1`; exact 18 outer keys, exact 15 identity keys, exact 7 count keys; three future counts are null/unknown/empty refs |

### E. Atomic filesystem — ordinals 069–092

Isolated generic-publisher cases use the module's private `_POST_CONTROLLER_PHASES` and payload `b"validator-local-payload-v1"`. Directory-helper cases use the stated caller phase.

| Ordinal / ID | Setup/injection | Expected exception `(class, code, phase, commit)` | Visible prefix / pass condition |
|---|---|---|---|
| 069 `E001` | pre-existing generic final | Publication, `ARTIFACT_FINAL_EXISTS`, `SINK_FINAL_LINK`, null | collision unchanged; no temp |
| 070 `E002` | pre-existing generic temp | Publication, `ARTIFACT_TEMP_EXISTS`, `SINK_TEMP_WRITE`, null | temp unchanged; no final |
| 071 `E003` | generic parent is symlink | Publication, `ARTIFACT_SYMLINK`, `SINK_TEMP_WRITE`, null | symlink unchanged; no child creation |
| 072 `E004` | generic temp path is symlink | Publication, `ARTIFACT_SYMLINK`, `SINK_TEMP_WRITE`, null | symlink unchanged |
| 073 `E005` | generic final path is symlink | Publication, `ARTIFACT_SYMLINK`, `SINK_FINAL_LINK`, null | symlink unchanged; no temp |
| 074 `E006` | events path is symlink before activation | Freshness, `ARTIFACT_SYMLINK`, `RUN_DIRECTORY_CREATION`, null | run plus symlink; run-opened absent |
| 075 `E007` | run-opened final is symlink before activation | Freshness, `ARTIFACT_SYMLINK`, `RUN_DIRECTORY_CREATION`, null | symlink unchanged; events absent because activation prechecks precede mkdir |
| 076 `E008` | run-opened temp is symlink before activation | Freshness, `ARTIFACT_SYMLINK`, `RUN_DIRECTORY_CREATION`, null | symlink unchanged; events absent |
| 077 `E009` | events `mkdir` wrapper plants sample-directory symlink before first intent | Freshness, `ARTIFACT_SYMLINK`, `INTENT_PUBLICATION`, null | `E0` plus sample symlink; no intent/thunk |
| 078 `E010` | `os.link` wrapper creates one competing final, then delegates | Publication, `FINAL_LINK_COLLISION`, `SINK_FINAL_LINK`, `TEMP_WRITTEN` | `GT` plus competing final; target injection once |
| 079 `E011` | target exclusive temp `os.open` raises | Publication, `TEMP_CREATE_FAILED`, `SINK_TEMP_WRITE`, null | no temp/final |
| 080 `E012` | first target `os.write` returns one short positive count, then delegates | none | `GD`; exactly one short-write injection and complete payload SHA |
| 081 `E013` | first target `os.write` raises | Publication, `TEMP_WRITE_FAILED`, `SINK_TEMP_WRITE`, null | temp may remain; final absent |
| 082 `E014` | regular-file target `os.fsync` raises | Publication, `TEMP_FSYNC_FAILED`, `SINK_TEMP_WRITE`, null | temp remains; final absent |
| 083 `E015` | post-write target temp `lstat` raises once | Publication, `TEMP_WRITE_FAILED`, `SINK_TEMP_WRITE`, null | temp remains; final absent |
| 084 `E016` | target `os.link` raises before link | Publication, `FINAL_LINK_FAILED`, `SINK_FINAL_LINK`, `TEMP_WRITTEN` | `GT`; final absent |
| 085 `E017` | link succeeds; first target final `lstat` raises | CommitUnknown, `FINAL_LINK_FAILED`, `SINK_FINAL_LINK`, `FINAL_LINK_PUBLISHED` | `GL` |
| 086 `E018` | first target directory `fsync` after final link raises | CommitUnknown, `PARENT_FSYNC_FAILED`, `SINK_PARENT_FSYNC`, `FINAL_LINK_PUBLISHED` | `GL`; visible is not durable |
| 087 `E019` | first target temp `unlink` raises after parent fsync | CommitUnknown, `TEMP_CLEANUP_FAILED`, `SINK_CALLBACK_ACK`, `PARENT_FSYNC_CONFIRMED` | `GDT` |
| 088 `E020` | second target directory `fsync` (cleanup durability) raises | CommitUnknown, `CLEANUP_PARENT_FSYNC_FAILED`, `SINK_CALLBACK_ACK`, `PARENT_FSYNC_CONFIRMED` | final durable; temp already absent; cleanup durability unknown |
| 089 `E021` | directory-helper target `os.mkdir` raises | Publication, `TEMP_CREATE_FAILED`, `RUN_DIRECTORY_CREATION`, null | target absent |
| 090 `E022` | directory `mkdir` succeeds; parent `fsync` raises with run-directory phase | CommitUnknown, `PARENT_FSYNC_FAILED`, `RUN_DIRECTORY_CREATION`, null | new directory visible; no cleanup/retry |
| 091 `E023` | same as E022 with intent phase | CommitUnknown, `PARENT_FSYNC_FAILED`, `INTENT_PUBLICATION`, null | new sample directory visible; no cleanup/retry |
| 092 `E024` | generic publisher without injection | none | `GD`; exact inode/SHA/size receipt, final only, both parent fsync points returned |

### F. Completion boundaries — ordinals 093–099

| Ordinal / ID | Action | Expected boundary | Pass condition |
|---|---|---|---|
| 093 `F001` | isolated final-link failure | `TEMP_WRITTEN` | Publication/`FINAL_LINK_FAILED`; temp only; no durability/completion claim |
| 094 `F002` | isolated parent-fsync failure after link | `FINAL_LINK_PUBLISHED` | CommitUnknown/`PARENT_FSYNC_FAILED`; visible final not upgraded |
| 095 `F003` | isolated cleanup failure after first parent fsync | `PARENT_FSYNC_CONFIRMED` | CommitUnknown cleanup code; durable final but no callback acknowledgement |
| 096 `F004` | one successful provider+sink | `CALLBACK_ACKNOWLEDGED` | `ACK1`; acknowledgement occurs only after publisher return and immediately before normal sink return |
| 097 `F005` | sink publication parent-fsync failure | owner `FAILED`, sink `FINAL_LINK_PUBLISHED`, ack false | lifecycle view preserves commit-unknown; repeated view/file visibility never upgrades state |
| 098 `F006` | definitive provider failure at sample 1 | valid expected partial case | case may be `PASS` because expected failure matched; prefix is not success, hold7 pass, provider pass, or RC3 pass; samples 2–7 unstarted |
| 099 `F007` | independent seven-sample success fixture | validator case pass only | `ACK7`; aggregate language remains `PASS` for this local validator, never hold7/provider/RC3 passed |

## 11. Fail-closed execution and stop rules

1. Before import, verify the exact seven frozen SHA values, the three required command-line identity hashes, source/design/static-review files, and absence of every fixed root/final/temp output.
2. Install prohibited-operation audit counters, then import only the corrected persistence module.
3. Recheck the corrected module's loaded `__file__` by exact path and raw SHA without importing another project module.
4. Exclusively create the fixed one-shot root and `cases/`; root creation consumes the attempt.
5. Execute cases strictly 001 through 099. A case begins only after its fresh directory exists and no injection is installed.
6. A case passes only when every exception field, local exception identity, lifecycle state, call count, injection count, and exact visible-prefix inventory matches.
7. On the first unexpected result, restore the active injection in `finally`, record one sanitized first failure, mark all later cases `NOT_RUN`, and execute no further case logic.
8. Do not repair, clean, resume, retry, rerun, or reinterpret the failed case. Do not use a second owner/run ID/root.
9. Serialize the stopped/completed observation once. An artifact-output failure is terminal and leaves the root without a completion receipt; it is never retried.
10. Overall result is exactly `PASS` only if all 99 cases are `PASS` and all prohibited-operation counts are zero. Otherwise it is exactly `FAILED_STOP`.

Expected exceptions are successful validator observations only when every frozen field and prefix matches. An expected persistence failure is never counted as production success.

## 12. Result and inventory contract

### 12.1 Canonical JSON

All four execution JSON artifacts use exact canonical UTF-8 JSON:

```text
ensure_ascii=False
sort_keys=True
separators=(",", ":")
allow_nan=False
no BOM, newline, indentation, default=str, repr, or arbitrary fallback
```

### 12.2 Artifact inventory

`artifact_inventory.json` inventories only the validator root's `cases/` tree after case execution stops. Every entry is closed to:

```text
relative_path
kind = directory | regular_file | symlink
mode
byte_count (regular file only)
sha256 (regular file only, no-follow exact bytes)
symlink_target_relative (symlink only; must remain validator-local)
case_id
```

Entries are lexicographically sorted by relative path. No symlink is followed. Any socket/device/FIFO, absolute symlink target, path escape, unknown file, or inventory read race causes `FAILED_STOP`. Aggregate JSON files are excluded to avoid self-reference; their hashes are carried by the final receipt.

### 12.3 Case-state and aggregate result

`case_state.json` contains the exact 99-entry manifest, per-case expected/observed records, statuses, first-failure boundary, and not-run suffix.

Its exact schema version is `prospective_rc3_persistence_primitives_no_api_validator_case_state_v1`. The inventory schema version is `prospective_rc3_persistence_primitives_no_api_validator_artifact_inventory_v1`.

`validator_result.json` is closed to:

```text
schema_version = prospective_rc3_persistence_primitives_no_api_validator_result_v1
stage = bounded_prospective_RC3_hold7_API_observation_persistence_primitives_one_shot_no_API_validation_v1
result = PASS | FAILED_STOP
frozen_input_sha256s
validator_source_sha256
validator_module_name
validator_design_sha256
validator_static_review_sha256
persistence_module_sha256
case_manifest_sha256
case_state_sha256
artifact_inventory_sha256
operation_counts
prohibited_operation_counts
first_failure = null | closed sanitized object
claims
```

`claims` is fixed to local statements only: persistence validator case count, matched expected failures, and runtime-unvalidated limitations. It contains no provider/hold7/RC3 pass statement.

`operation_counts` contains exact integers for planned/started/passed/failed/not-run cases, owner constructions, provider-envelope calls, sink calls, local thunk calls, classifier calls, snapshot constructions, generic publisher calls, directory-helper calls, injection wrappers installed/restored, injection target hits, and inventory files hashed.

`prohibited_operation_counts` contains exactly these integer keys, every one required to equal zero for `PASS`:

```text
provider_api_calls
network_calls
retrieval_calls
generation_calls
runner_imports
controller_imports
taxonomy_imports
evaluation_imports
protocol_imports
provider_wrapper_imports
other_project_module_imports
third_party_imports
environment_value_reads
secret_reads
historical_artifact_reads
historical_artifact_writes
prospective_API_run_directory_creations
source_file_mutations
repair_attempts
resume_attempts
retry_attempts
pytest_invocations
subprocess_or_shell_calls
```

`first_failure` is null for `PASS`; otherwise it contains only `case_id`, `assertion_id`, stable expected fields, stable observed fields, and a validator-owned failure category. No arbitrary exception text is permitted.

### 12.4 Atomic no-replace writer and receipt

The validator's aggregate writer is independent standard-library code and runs only with no failure injection installed. For each JSON final it requires real non-symlink parent and absent final/temp, opens temp with `O_WRONLY|O_CREAT|O_EXCL` plus available no-follow and mode `0o600`, writes completely, file-fsyncs, verifies temp inode/size/SHA, hard-links no-replace to final, verifies final inode/size/SHA, parent-fsyncs, verifies/unlinks owned temp, and parent-fsyncs cleanup. It never replaces, renames, overwrites, cleans on failure, or retries.

Output order is fixed:

```text
artifact_inventory.json
-> case_state.json
-> validator_result.json
-> outside one-shot run/completion receipt last
```

The receipt is the sole completion marker. Its schema is `prospective_rc3_persistence_primitives_no_api_validator_one_shot_receipt_v1` and its stage is the exact result stage above. It is closed canonical JSON containing `result=PASS|FAILED_STOP`, relative root, case count/status counts, all frozen/source/design/static-review identities, and exact SHA/byte count for the three aggregate JSON files. It is written by the same atomic no-replace algorithm. Receipt presence means the one-shot attempt closed and its aggregate files were durably published; it does not mean `PASS`. Root present with receipt absent means interrupted/incomplete and permanently non-rerunnable.

## 13. Protected surfaces

The validator may not:

- modify the corrected module, runner, any design/note/review, controller, taxonomy, evaluation, protocol, wrapper, input, historical artifact, or provider configuration;
- import or call the runner/controller/taxonomy/evaluation/protocol/provider wrapper;
- copy or execute controller logic or the runner serializer;
- use a prospective observation run directory or historical artifact as a fixture;
- access environment values, dotenv, secrets, credentials, endpoint/base URL, model configuration, or network;
- use pytest, unittest discovery, third-party libraries, subprocesses, harnesses, dry-runs, replays, retrieval, or generation;
- patch anything except the listed persistence-module-referenced low-level filesystem callables in one scoped case;
- patch the controller/runner/provider, modify source bytes, repair/resume/retry a case, skip an unsupported case, or continue after first failure;
- describe a visible final, partial prefix, expected-failure match, callback acknowledgement, or 99-case PASS as a provider/hold7/RC3 pass.

## 14. Exact downstream stage sequence and file scope

The only permitted progression is:

```text
validator implementation only
-> validator static review
-> one-shot no-API execution
-> read-only completion review
-> only then may a separate task consider complete API harness design
```

The stage scopes are closed:

1. `bounded_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_implementation_only` may create only the validator Python file and implementation note in section 3; it must not import/execute/compile/test the validator or create the root.
2. `prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_static_review_only` may create only the static-review document; it may perform separately authorized read-only AST/compile-only checks but may not import/execute the validator or create artifacts.
3. `bounded_prospective_RC3_hold7_API_observation_persistence_primitives_one_shot_no_API_validation_execution_only` may execute exactly once with frozen identity arguments and create only the fixed root/case artifacts/three aggregate JSON files and final receipt. It must stop after receipt or interrupted failed-stop.
4. `prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validation_completion_review_only` may read the frozen inputs and one-shot artifacts and create only the completion-review document. It may not import/execute/retry/repair/delete.
5. No API harness design is authorized by this document. It requires a successful separately frozen completion review and a new explicit task.

## 15. Blocking findings

No blocking design ambiguity remains within this validator-only scope. Runtime filesystem capability is intentionally made a fail-closed case condition: inability to deterministically exercise a required symlink, hard-link, directory-fsync, concurrency gate, or injection target produces `FAILED_STOP`, never a skip or inferred pass.

## 16. Readiness

```text
ready_for_bounded_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_implementation_only
```

This readiness authorizes only the exact validator source and implementation note. It does not authorize validator import/execution, case artifacts, a harness, provider/API/network access, or any hold7/provider/RC3 result.
