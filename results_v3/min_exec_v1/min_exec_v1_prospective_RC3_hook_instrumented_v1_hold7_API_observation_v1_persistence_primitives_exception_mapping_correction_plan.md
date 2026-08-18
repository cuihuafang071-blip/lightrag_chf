# prospective RC3 hold7 API observation persistence primitives exception-mapping correction plan

## 1. Stage

```text
stage=prospective_RC3_hold7_API_observation_persistence_primitives_exception_mapping_correction_plan_only
scope=exhaustive_read_only_PersistenceError_construction_and_propagation_mapping_audit
python_source_modified=false
patch_created=false
module_imported=false
module_compiled=false
module_executed=false
```

This document is a correction plan only. It does not authorize or perform the source correction.

## 2. Frozen SHA and file gate

All required identities matched before the audit:

| Input | Exact path | Required and observed SHA-256 |
|---|---|---|
| module | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `833bfb0a23e7bb21576b07746b86b2c9be149bc355e290297951825baf8038ad` |
| implementation v2 note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_implementation_v2_note.md` | `1f03ef4887fe6a6d2b66f00646724de84c577491dff6d08492a20fd67f098564` |
| original design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design.md` | `b2a0849f85c27094a93c094378cf54b63b17f397d03323babab962d8c1f81f4c` |
| controlling Correction v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design_correction_v2.md` | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` |
| static review v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_complete_static_review_v2.md` | `0531447f392dc0a9945ca060b43199d206ff8ba3a23f7e6b56bc902d8c319628` |
| discrepancy closure | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_source_correction_discrepancy_closure.md` | `88d79dd4169f89e92c7715c9da5fbb9d6306305242ce3122b01294e8e546f263` |

This plan path was absent before creation. Existing unrelated worktree changes were preserved. No existing file was modified, overwritten, or deleted.

## 3. Governing mapping matrix

The only authorities used are original design section 10.1 and the explicit Correction v2 overrides.

### 3.1 Base class/code matrix from original design section 10.1

| Exception class | Allowed code set |
|---|---|
| `PersistenceIdentityError` | `INVALID_FROZEN_RUN_ID`, `INVALID_STAGE`, `INVALID_IDENTITY_HASH`, `REQUEST_FINGERPRINT_INVALID` |
| `PersistenceFreshnessError` | `INVALID_BASE_DIRECTORY`, `RUN_DIRECTORY_NOT_FRESH`, `RUN_DIRECTORY_MISSING`, `RUN_DIRECTORY_SYMLINK`, `RUN_DIRECTORY_IDENTITY_CHANGED`, `ARTIFACT_FINAL_EXISTS`, `ARTIFACT_TEMP_EXISTS`, `ARTIFACT_SYMLINK` |
| `PersistenceOrderError` | `SAMPLE_IDENTITY_INVALID`, `SEQUENCE_OUT_OF_ORDER` |
| `PersistenceStateConflictError` | `PROVIDER_STATE_CONFLICT`, `PROVIDER_CLASSIFICATION_INVALID`, `PROVIDER_RETURN_INVALID`, `RAW_BINDING_CONSUMED`, `SINK_STATE_CONFLICT` |
| `PersistenceHashMismatchError` | `RAW_EVENT_HASH_MISMATCH`, `RAW_ANSWER_HASH_MISMATCH`, `SNAPSHOT_SHA_INVALID`, `SNAPSHOT_SHA_MISMATCH` |
| `PersistenceBindingError` | `RAW_BINDING_MISSING`, `RAW_BINDING_DUPLICATE`, `SNAPSHOT_SCHEMA_MISMATCH`, `SNAPSHOT_SOURCE_MAP_MISMATCH`, `SNAPSHOT_SAMPLE_MISMATCH` |
| `PersistenceSerializationError` | `CANONICAL_SERIALIZATION_FAILED`, `SNAPSHOT_UTF8_INVALID`, `SNAPSHOT_JSON_INVALID` |
| `PersistencePublicationError` | `TEMP_CREATE_FAILED`, `TEMP_WRITE_FAILED`, `TEMP_FSYNC_FAILED`, `FINAL_LINK_FAILED`, `FINAL_LINK_COLLISION` before final-link success |
| `PersistenceCommitUnknownError` | `PARENT_FSYNC_FAILED`, `TEMP_CLEANUP_FAILED`, `CLEANUP_PARENT_FSYNC_FAILED`, `POST_CONTROLLER_COMMIT_UNKNOWN` after final-link success, with greatest reached `SinkCommitState` |

### 3.2 Explicit Correction v2 additions and state-sensitive overrides

1. `DEFERRED_ACTIVATION_CONCURRENT`, `DEFERRED_OWNER_FAILED`, and `SINK_BEFORE_ACTIVATION` map only to `PersistenceStateConflictError`.
2. Activation validation errors use their specific original codes and phase `RUN_DIRECTORY_CREATION`; a later call after a latch uses `DEFERRED_OWNER_FAILED` with the latched phase and commit state.
3. Inside private `_publish_immutable_bytes_no_replace`, Correction v2 section 8.3 controls the original matrix by reached state:
   - before final-link success, publisher failures are `PersistencePublicationError` with the exact supplied step phase;
   - after final-link success, any loss of trustworthy verification, durability, or cleanup is `PersistenceCommitUnknownError` with the greatest reached state.
4. Therefore `FINAL_LINK_FAILED` is valid in two different classes only at different reached states: publication error before link success; commit-unknown after link success. This is not an ambiguity because Correction v2 explicitly makes reached state controlling.
5. Correction v2 does not specify the class/commit-state treatment for a newly created directory whose parent `fsync` fails in `_create_directory_no_replace`; that helper is outside the hard-link publisher and has no final-link transition.

### 3.3 Phase and reached-state rules used

The seven frozen publisher phase bundles are:

| Artifact | temp | final link | first parent fsync | cleanup |
|---|---|---|---|---|
| `run_opened` | `RUN_DIRECTORY_CREATION` | `RUN_DIRECTORY_CREATION` | `RUN_DIRECTORY_CREATION` | `RUN_DIRECTORY_CREATION` |
| `intent` | `INTENT_PUBLICATION` | `INTENT_PUBLICATION` | `INTENT_PUBLICATION` | `INTENT_PUBLICATION` |
| `invoking` | `INVOKING_PUBLICATION` | `INVOKING_PUBLICATION` | `INVOKING_PUBLICATION` | `INVOKING_PUBLICATION` |
| `returned_raw` | `RAW_TEMP_WRITE` | `RAW_FINAL_LINK` | `RAW_PARENT_FSYNC` | `RAW_CALLBACK_RETURN` |
| `failed` | `PROVIDER_FAILED` | `PROVIDER_FAILED` | `PROVIDER_FAILED` | `PROVIDER_FAILED` |
| `unknown` | `PROVIDER_UNKNOWN` | `PROVIDER_UNKNOWN` | `PROVIDER_UNKNOWN` | `PROVIDER_UNKNOWN` |
| `post_controller` | `SINK_TEMP_WRITE` | `SINK_FINAL_LINK` | `SINK_PARENT_FSYNC` | `SINK_CALLBACK_ACK` |

`TEMP_WRITTEN`, `FINAL_LINK_PUBLISHED`, and `PARENT_FSYNC_CONFIRMED` are reached states. `CALLBACK_ACKNOWLEDGED` is separate live-process acknowledgement and is not created by the generic publisher.

## 4. Exhaustive construction inventory

### 4.1 Method and completeness

The module was read as text and passed only to `ast.parse(source, filename)`. No compile or execution occurred. The AST contains exactly 122 direct calls whose callee name is `Persistence*Error`. Every such call is listed below, grouped only when class, code source, phase source, reached state, and classification are identical. Parameterized helper calls are then expanded across every caller in section 4.3.

Classification abbreviations:

- `C`: conforming;
- `M`: definite source mismatch;
- `A`: design ambiguity;
- `D`: unreachable/defensive only;
- `E`: classification supplied by exhaustive caller expansion in section 4.3.

`none` means the keyword is omitted and the constructor default is `None`. “literal” includes a literal enum member; “parameter” means the value arrives through a helper parameter; “derived” means a fixed state variable or conditional at that source point.

### 4.2 All direct constructor sites

| Line(s) / function | Exception class | Code and source | Phase and source | commit/reached state | Class |
|---|---|---|---|---|---|
| 231 `FrozenSampleIdentity.__post_init__` | `PersistenceOrderError` | `SAMPLE_IDENTITY_INVALID`, literal | `PREFLIGHT`, literal | none / no artifact | C |
| 244 `SampleRequestIdentity.__post_init__` | `PersistenceOrderError` | `SAMPLE_IDENTITY_INVALID`, literal | `PREFLIGHT`, literal | none | C |
| 249 `SampleRequestIdentity.__post_init__` | `PersistenceIdentityError` | `REQUEST_FINGERPRINT_INVALID`, literal | `PREFLIGHT`, literal | none | C |
| 293, 298 `ApprovedIdentityHashes.__post_init__` | `PersistenceIdentityError` | `INVALID_IDENTITY_HASH`, literal | `PREFLIGHT`, literal | none | C |
| 318 `ProviderFailureDisposition.__post_init__` | `PersistenceStateConflictError` | `PROVIDER_CLASSIFICATION_INVALID`, literal | `PROVIDER_UNKNOWN`, literal | none | C |
| 554 `_sha256_utf8_text` | `PersistenceSerializationError` | `code`, parameter | `phase`, parameter | none | E |
| 567 `_sha256_utf8_binding_text` | `PersistenceHashMismatchError` | `code`, parameter | `phase`, parameter | none | E |
| 608 `_canonical_json_bytes` | `PersistenceSerializationError` | `CANONICAL_SERIALIZATION_FAILED`, literal | `PREFLIGHT`, literal; translated by enclosing event/splice helper where applicable | none | C |
| 623, 635 `_event_bytes` | `PersistenceSerializationError` | `CANONICAL_SERIALIZATION_FAILED` literal or `exc.code` derived | `phase`, parameter | before publication | E |
| 654, 675, 680 `_json_object_with_raw_value_bytes` | `PersistenceSerializationError` | `CANONICAL_SERIALIZATION_FAILED`, literal | `phase`, parameter | before publication | E |
| 709, 726, 731 `_decode_json_bytes` | `PersistenceSerializationError` | `utf8_code` or `json_code`, parameter | `phase`, parameter | before sink temp | E |
| 760, 763, 765, 767 `_require_real_directory` | `PersistenceFreshnessError` | `missing_code` or `symlink_code`, parameter | `phase`, parameter | caller-dependent | E |
| 779, 784, 788 `_require_absent` | `PersistenceFreshnessError` | `exists_code` parameter or `ARTIFACT_SYMLINK` literal | `phase`, parameter | caller-dependent | E |
| 834 `_publish_immutable_bytes_no_replace` | `PersistencePublicationError` | `TEMP_CREATE_FAILED`, literal | `PREFLIGHT`, literal | none | D: private phase-carrier type guard |
| 846 same | `PersistencePublicationError` | `TEMP_CREATE_FAILED`, literal | `phases.temp_write_phase`, parameter | none | D: private fixed-call path/bytes guard |
| 877 same | `PersistencePublicationError` | `TEMP_CREATE_FAILED`, literal | temp phase | none | C |
| 893, 907, 916, 926, 939, 946, 951 same | `PersistencePublicationError` | `TEMP_WRITE_FAILED`, literal | temp phase | temp not yet accepted | C |
| 900 same | `PersistencePublicationError` | `TEMP_FSYNC_FAILED`, literal | temp phase | temp not yet accepted | C |
| 959 same | `PersistencePublicationError` | `FINAL_LINK_FAILED`, literal | final-link phase | `TEMP_WRITTEN` | C |
| 966 same, symlink branch | `PersistencePublicationError` | `ARTIFACT_SYMLINK`, derived conditional | final-link phase | `TEMP_WRITTEN`, before link | C under Correction v2 publisher override |
| 966 same, nonsymlink branch | `PersistencePublicationError` | `FINAL_LINK_COLLISION`, derived conditional | final-link phase | `TEMP_WRITTEN` | C |
| 978 same | `PersistencePublicationError` | `FINAL_LINK_COLLISION`, literal | final-link phase | `TEMP_WRITTEN` | C |
| 984 same | `PersistencePublicationError` | `FINAL_LINK_FAILED`, literal | final-link phase | `TEMP_WRITTEN` | C |
| 993, 1007, 1015, 1021 same | `PersistenceCommitUnknownError` | `FINAL_LINK_FAILED`, literal | final-link phase | `FINAL_LINK_PUBLISHED` | C under explicit Correction v2 after-link override |
| 1029 same | `PersistenceCommitUnknownError` | `PARENT_FSYNC_FAILED`, literal | parent-fsync phase | `FINAL_LINK_PUBLISHED` | C |
| 1038, 1050, 1058 same | `PersistenceCommitUnknownError` | `TEMP_CLEANUP_FAILED`, literal | cleanup phase | `PARENT_FSYNC_CONFIRMED` | C |
| 1066 same | `PersistenceCommitUnknownError` | `CLEANUP_PARENT_FSYNC_FAILED`, literal | cleanup phase | `PARENT_FSYNC_CONFIRMED` | C |
| 1105, 1110 `plan_fresh_isolated_run_directory` | `PersistenceIdentityError` | `INVALID_BASE_DIRECTORY`, literal | `PREFLIGHT` | none | M |
| 1115 same | `PersistenceIdentityError` | `INVALID_FROZEN_RUN_ID`, literal | `PREFLIGHT` | none | C |
| 1138, 1147 `_require_exact_layout` | `PersistenceIdentityError` | `INVALID_BASE_DIRECTORY`, literal | `PREFLIGHT` | none | M |
| 1246 `_create_directory_no_replace` | `PersistenceFreshnessError` | `ARTIFACT_FINAL_EXISTS`, literal | `phase`, parameter | no owned directory created | E/C |
| 1251, 1257, 1267 same | `PersistencePublicationError` | `TEMP_CREATE_FAILED`, literal | `phase`, parameter | directory not trustworthy | E/C |
| 1274 same | `PersistencePublicationError` | `PARENT_FSYNC_FAILED`, literal | `phase`, parameter | directory exists; no final link; no representable sink commit state | A |
| 1305 `_event_paths` | `PersistenceStateConflictError` | `PROVIDER_STATE_CONFLICT`, literal | `PREFLIGHT` | none | D: all internal names are fixed closed members |
| 1369 `_publish_intent` | `PersistenceStateConflictError` | `PROVIDER_STATE_CONFLICT`, literal | `INTENT_PUBLICATION` | pre-intent | C |
| 1417 `_publish_invoking` | `PersistenceStateConflictError` | `PROVIDER_STATE_CONFLICT`, literal | `INVOKING_PUBLICATION` | durable intent | C |
| 1460 `_terminal_base_payload` | `PersistenceStateConflictError` | `PROVIDER_STATE_CONFLICT`, literal | `phase`, parameter | durable invoking required | E/C |
| 1507 `_publish_returned_raw` | `PersistenceStateConflictError` | `PROVIDER_RETURN_INVALID`, literal | `RAW_CALLBACK_RETURN` | invoked, no valid terminal | C |
| 1548, 1561 `_publish_provider_terminal` | `PersistenceStateConflictError` | `PROVIDER_CLASSIFICATION_INVALID`, literal | `PROVIDER_UNKNOWN` | invoked, no terminal | first C; second D after exact disposition guard |
| 1587, 1598, 1606 `_read_exact_file` | `PersistenceBindingError` | `RAW_BINDING_MISSING`, literal | `phase`, parameter | no new artifact | E/C |
| 1593 same | `PersistenceFreshnessError` | `ARTIFACT_SYMLINK`, literal | `phase`, parameter | no new artifact | E/C |
| 1619, 1631 same | `PersistenceBindingError` | `RAW_EVENT_HASH_MISMATCH`, literal | `phase`, parameter | no new artifact | M |
| 1647 `_load_unique_raw_return_binding` | `PersistenceStateConflictError` | `RAW_BINDING_CONSUMED`, literal | `POST_CONTROLLER_BINDING` | raw already consumed | C |
| 1672, 1680 same | `PersistenceBindingError` | `RAW_BINDING_DUPLICATE`, literal | `POST_CONTROLLER_BINDING` | no sink temp | C |
| 1689 same | `PersistenceBindingError` | `RAW_BINDING_MISSING`, literal | `POST_CONTROLLER_BINDING` | no sink temp | C |
| 1699, 1737 same | `PersistenceHashMismatchError` | `RAW_EVENT_HASH_MISMATCH`, literal | `POST_CONTROLLER_BINDING` | no sink temp | C |
| 1726, 1768, 1788 same | `PersistenceBindingError` | `RAW_EVENT_HASH_MISMATCH`, literal | `POST_CONTROLLER_BINDING` | no sink temp | M |
| 1809 same | `PersistenceBindingError` | `RAW_BINDING_DUPLICATE`, literal | `POST_CONTROLLER_BINDING` | no sink temp | C |
| 1831, 1836 `_validate_snapshot_binding` | `PersistenceHashMismatchError` | `SNAPSHOT_SHA_INVALID`, literal | `POST_CONTROLLER_BINDING` | SHA gate, before decode/temp | C |
| 1842 same | `PersistenceHashMismatchError` | `SNAPSHOT_SHA_MISMATCH`, literal | `POST_CONTROLLER_BINDING` | SHA gate, before decode/temp | C |
| 1853, 1858, 1869, 1874 same | `PersistenceBindingError` | `SNAPSHOT_SCHEMA_MISMATCH`, literal | `POST_CONTROLLER_BINDING` | after SHA, before temp | C |
| 1863 same | `PersistenceBindingError` | `SNAPSHOT_SOURCE_MAP_MISMATCH`, literal | `POST_CONTROLLER_BINDING` | after SHA, before temp | C |
| 1887 same | `PersistenceBindingError` | `SNAPSHOT_SAMPLE_MISMATCH`, literal | `POST_CONTROLLER_BINDING` | after SHA, before temp | C |
| 1900 same | `PersistenceHashMismatchError` | `RAW_ANSWER_HASH_MISMATCH`, literal | `POST_CONTROLLER_BINDING` | after SHA/schema, before temp | C |
| 1979 `_build_post_controller_record_bytes` | `PersistenceBindingError` | `RAW_BINDING_MISSING`, literal | `POST_CONTROLLER_BINDING` | before temp | D: private validated binding identity guard |
| 2035 `_commit_post_controller_snapshot` | `PersistenceStateConflictError` | `SINK_STATE_CONFLICT`, literal | `POST_CONTROLLER_BINDING` | pre-sink commit | C |
| 2091 `_mark_callback_acknowledged` | `PersistenceStateConflictError` | `SINK_STATE_CONFLICT`, literal | `SINK_CALLBACK_ACK` | parent fsync/cleanup required | C |
| 2116 `_identity_for_phase` | `PersistenceOrderError` | `SAMPLE_IDENTITY_INVALID`, literal | `phase`, parameter | none | E/C |
| 2136 `_request_identity_for_phase` | `PersistenceIdentityError` | `REQUEST_FINGERPRINT_INVALID`, literal | `phase`, parameter | none | E/C |
| 2175 `DeferredHold7PersistenceCallbacks.__init__` | `PersistenceStateConflictError` | `DEFERRED_OWNER_FAILED`, literal | `PREFLIGHT` | owner not constructed | D: private token guard |
| 2243 `_failed_error_locked` | `PersistenceStateConflictError` | `DEFERRED_OWNER_FAILED`, literal | latched phase or defensive `RUN_DIRECTORY_CREATION` | latched commit state | C |
| 2286 `_assert_activation_open`, 2299 `_assert_owner_active`, 2316/2341/2354/2365 `_ensure_active_from_provider` | `PersistenceStateConflictError` | `DEFERRED_OWNER_FAILED`, literal | `RUN_DIRECTORY_CREATION` | none unless later latched wrapper is used | C; line 2341 is D control guard |
| 2324 `_ensure_active_from_provider` | `PersistenceOrderError` | `SEQUENCE_OUT_OF_ORDER`, literal | `INTENT_PUBLICATION` | unactivated | C |
| 2331 same | `PersistenceStateConflictError` | `DEFERRED_ACTIVATION_CONCURRENT`, literal | `RUN_DIRECTORY_CREATION` | activation in progress | C |
| 2382 `_acquire_callback_operation` | `PersistenceStateConflictError` | `PROVIDER_STATE_CONFLICT`, literal | `phase`, parameter | owner active, competing callback | E/C |
| 2410 `_provider_call_envelope_impl` | `PersistenceStateConflictError` | `PROVIDER_STATE_CONFLICT`, literal | `INTENT_PUBLICATION` | pre-intent | C |
| 2425 same | `PersistenceOrderError` | `SEQUENCE_OUT_OF_ORDER`, literal | `INTENT_PUBLICATION` | pre-intent | C |
| 2449, 2468 same | `PersistenceStateConflictError` | `PROVIDER_CLASSIFICATION_INVALID`, literal | `PROVIDER_UNKNOWN` | after provider raise | C |
| 2502 same | `PersistenceStateConflictError` | `PROVIDER_RETURN_INVALID`, literal | `RAW_CALLBACK_RETURN` | invoking durable, invalid return | C |
| 2533 `_post_controller_record_sink_impl` | `PersistenceStateConflictError` | `SINK_BEFORE_ACTIVATION`, literal | `POST_CONTROLLER_BINDING` | unactivated | C |
| 2542 same | `PersistenceStateConflictError` | `SINK_STATE_CONFLICT`, literal | `POST_CONTROLLER_BINDING` | active flag without session | C |
| 2561 same | `PersistenceOrderError` | `SEQUENCE_OUT_OF_ORDER`, literal | `POST_CONTROLLER_BINDING` | pre-sink temp | C |
| 2590 `_activate_runner_created_fresh_run_directory` | `PersistenceIdentityError` | `RUN_DIRECTORY_IDENTITY_CHANGED`, literal | `RUN_DIRECTORY_CREATION` | activation validation | M |
| 2607 same | `PersistenceFreshnessError` | `RUN_DIRECTORY_IDENTITY_CHANGED`, literal | `RUN_DIRECTORY_CREATION` | activation validation | C |
| 2691, 2700 `create_deferred_persistence_callbacks` | `PersistenceIdentityError` | `RUN_DIRECTORY_IDENTITY_CHANGED`, literal | `PREFLIGHT` | no I/O/owner | M class; phase is consistent with factory preflight rather than activation |
| 2705 same | `PersistenceIdentityError` | `INVALID_STAGE`, literal | `PREFLIGHT` | no owner | C |
| 2710 same | `PersistenceIdentityError` | `INVALID_IDENTITY_HASH`, literal | `PREFLIGHT` | no owner | C |
| 2715 same | `PersistenceStateConflictError` | `PROVIDER_CLASSIFICATION_INVALID`, literal | `PREFLIGHT` | no owner | C |

### 4.3 Complete expansion of parameterized code/phase constructors

#### `_sha256_utf8_text` and `_sha256_utf8_binding_text`

| Helper source / caller | Expanded class/code/phase | reached state | Class |
|---|---|---|---|
| 554 via call 1517 | `PersistenceSerializationError(CANONICAL_SERIALIZATION_FAILED, RAW_TEMP_WRITE)` | before raw temp | C |
| 567 via call 1762 | `PersistenceHashMismatchError(RAW_EVENT_HASH_MISMATCH, POST_CONTROLLER_BINDING)` | raw binding check | C |
| 567 via call 1893 | `PersistenceHashMismatchError(RAW_ANSWER_HASH_MISMATCH, POST_CONTROLLER_BINDING)` | snapshot/raw-answer check | C |

#### `_decode_json_bytes`

Each call can construct at line 709 for UTF-8 failure, line 726 for JSON/duplicate/nonfinite failure, or line 731 for non-object top level.

| Caller(s) | Expanded source class/code/phase | Required class | Class |
|---|---|---|---|
| 1703 and 1799 raw-event decode | `PersistenceSerializationError(RAW_EVENT_HASH_MISMATCH, POST_CONTROLLER_BINDING)` for all three branches | `PersistenceHashMismatchError` | M |
| 1846 snapshot decode, UTF-8 branch | `PersistenceSerializationError(SNAPSHOT_UTF8_INVALID, POST_CONTROLLER_BINDING)` | same | C |
| 1846 snapshot decode, JSON/duplicate/nonfinite/non-object branches | `PersistenceSerializationError(SNAPSHOT_JSON_INVALID, POST_CONTROLLER_BINDING)` | same | C |

#### `_require_real_directory`

Lines 760/763/767 use `missing_code`; line 765 uses `symlink_code`. Line 760 constructs the supplied error object before `lstat`, even when it is not ultimately raised, so it is included.

| Caller | Expanded class/code/phase | reached state | Class |
|---|---|---|---|
| 1159 preflight base | `PersistenceFreshnessError(INVALID_BASE_DIRECTORY or ARTIFACT_SYMLINK, PREFLIGHT)` | inspection only | C |
| 1232 from directory creation at 1374 | missing/non-directory: `PersistenceFreshnessError(TEMP_CREATE_FAILED, INTENT_PUBLICATION)` | before sample directory create | M; required `PersistencePublicationError` |
| 1232 from directory creation at 2635 | missing/non-directory: `PersistenceFreshnessError(TEMP_CREATE_FAILED, RUN_DIRECTORY_CREATION)` | before events directory create | M; required `PersistencePublicationError` |
| same two 1232 expansions, symlink branch | `PersistenceFreshnessError(ARTIFACT_SYMLINK, INTENT_PUBLICATION or RUN_DIRECTORY_CREATION)` | before directory create | C under base matrix; helper is outside generic hard-link publisher |
| 852 generic publisher, all seven phase bundles, missing/non-directory | `PersistenceFreshnessError(TEMP_CREATE_FAILED, temp phase)` | before temp | M; Correction v2 requires publisher `PersistencePublicationError` |
| 852 generic publisher, all seven phase bundles, parent symlink | `PersistenceFreshnessError(ARTIFACT_SYMLINK, temp phase)` | before temp | M; Correction v2 publisher override requires `PersistencePublicationError` |
| 2595 activation base | `PersistenceFreshnessError(RUN_DIRECTORY_IDENTITY_CHANGED or ARTIFACT_SYMLINK, RUN_DIRECTORY_CREATION)` | activation validation | C |
| 2611 activation run directory | `PersistenceFreshnessError(RUN_DIRECTORY_MISSING or RUN_DIRECTORY_SYMLINK, RUN_DIRECTORY_CREATION)` | activation validation | C |

#### `_require_absent`

Lines 779/788 construct `PersistenceFreshnessError(exists_code, phase)` and line 784 constructs `PersistenceFreshnessError(ARTIFACT_SYMLINK, phase)`.

| Caller(s) | Expanded code/phase | reached state | Class |
|---|---|---|---|
| 858 generic temp precheck, all seven bundles | `ARTIFACT_TEMP_EXISTS` or `ARTIFACT_SYMLINK`, temp phase | before temp | M: generic publisher override requires `PersistencePublicationError` |
| 863 generic final precheck, all seven bundles | `ARTIFACT_FINAL_EXISTS` or `ARTIFACT_SYMLINK`, final-link phase | before temp/link | M: generic publisher override requires `PersistencePublicationError` |
| 1165, 1170 preflight | `RUN_DIRECTORY_NOT_FRESH` or `ARTIFACT_FINAL_EXISTS`, with symlink becoming `ARTIFACT_SYMLINK`, `PREFLIGHT` | inspection only | C |
| 1238, expanded through 1374 and 2635 | `ARTIFACT_FINAL_EXISTS` or `ARTIFACT_SYMLINK`, `INTENT_PUBLICATION` or `RUN_DIRECTORY_CREATION` | before directory create | C |
| 1474/1479 returned-raw path | `ARTIFACT_FINAL_EXISTS`, `ARTIFACT_TEMP_EXISTS`, or `ARTIFACT_SYMLINK`, `RAW_CALLBACK_RETURN` | invoking durable, before terminal | C |
| 1474/1479 failed/unknown paths | same code family, `PROVIDER_FAILED` or `PROVIDER_UNKNOWN` | invoking durable, before terminal | C |
| 1667 | `ARTIFACT_TEMP_EXISTS` or `ARTIFACT_SYMLINK`, `POST_CONTROLLER_BINDING` | before snapshot temp | C |
| 2618, 2623, 2628 | `ARTIFACT_FINAL_EXISTS`, `ARTIFACT_TEMP_EXISTS`, or `ARTIFACT_SYMLINK`, `RUN_DIRECTORY_CREATION` | activation validation | C |

#### Remaining phase parameters and fixed caller expansions

| Direct site | Complete phase expansion | Class |
|---|---|---|
| 623/635 `_event_bytes` | `RUN_DIRECTORY_CREATION`, `INTENT_PUBLICATION`, `INVOKING_PUBLICATION`, `RAW_TEMP_WRITE`, `PROVIDER_FAILED`, `PROVIDER_UNKNOWN` according to the exact caller; code remains `CANONICAL_SERIALIZATION_FAILED` | C |
| 654/675/680 raw-byte splicer | `POST_CONTROLLER_BINDING` at calls 2004 and 2014 | C |
| 1246/1251/1257/1267 directory helper | `INTENT_PUBLICATION` through call 1374; `RUN_DIRECTORY_CREATION` through call 2635 | C, apart from separate line-1274 ambiguity |
| 1460 terminal state guard | `RAW_CALLBACK_RETURN`, `PROVIDER_FAILED`, or `PROVIDER_UNKNOWN` | C |
| 1587/1593/1598/1606/1619/1631 `_read_exact_file` | only `POST_CONTROLLER_BINDING`, through calls 1693 and 1795 | C for missing/symlink; M for lines 1619/1631 as listed |
| 2116 `_identity_for_phase` | `INTENT_PUBLICATION` through 2130/2403; `POST_CONTROLLER_BINDING` through 2548 | C |
| 2136 `_request_identity_for_phase` | `INTENT_PUBLICATION` through 2403 | C |
| 2382 callback lock conflict | `INTENT_PUBLICATION` at 2420; `POST_CONTROLLER_BINDING` at 2556 | C |

### 4.4 Construction totals by disposition

The inventory proves all 122 direct constructor calls were considered. Grouped mismatch families are enumerated in section 6; the sole unresolvable reached-state ambiguity is section 7. Defensive-only sites are still mapped and are not silently omitted. No constructor is treated as conforming merely because syntax or AST parsing succeeded.

## 5. Exhaustive propagation inventory

These are all persistence-specific translation, unchanged propagation, latching, and later-call reconstruction points. Ordinary low-level exceptions that are immediately converted at the direct constructor sites above are not separate persistence constructors.

| Lines / function | Propagation behavior | Mapping assessment |
|---|---|---|
| 634–638 `_event_bytes` | catches `PersistenceSerializationError`, reconstructs same code with caller phase | conforming translation; already counted at line 635 |
| 674–678 `_json_object_with_raw_value_bytes` | catches any `PersistencePrimitiveError`, translates to serialization/canonical failure at supplied phase | conforming for this closed serialization helper; counted at 675 |
| 747–748 `_lstat_optional` | raises the exact preconstructed `error` from `OSError` | class/code correctness depends entirely on expanded caller object; no remap |
| 868–869 `_publish_immutable_bytes_no_replace` | bare re-raise of precheck persistence errors | preserves the helper mismatch in generic prechecks; does not cure it |
| 1628–1629 `_read_exact_file` | bare re-raise of persistence identity/hash check | unchanged |
| 2066–2069 `_commit_post_controller_snapshot` | records non-null greatest commit state, then bare re-raises | conforming acknowledgement separation |
| 2249–2257 owner latch | stores the first code/phase/commit state without remap | conforming |
| 2263–2279 provider-terminal latch | stores sanitized terminal code and failed/unknown phase | conforming; not a persistence exception construction |
| 2284, 2294, 2313, 2350, 2363, 2379, 2401, 2540 | later calls raise newly constructed `DEFERRED_OWNER_FAILED` from `_failed_error_locked` | conforming Correction v2 behavior; constructor counted at 2243 |
| 2321, 2329, 2336, 2370, 2387, 2473, 2507, 2538, 2547 | raise a just-constructed and usually latched persistence object | unchanged object |
| 2347–2352 activation persistence catch | latches original and bare re-raises; if a concurrent failure already won, returns later-call `DEFERRED_OWNER_FAILED` | conforming |
| 2353–2359 activation `BaseException` catch | constructs/latches `DEFERRED_OWNER_FAILED` and raises it from the arbitrary exception | defensive fail-closed path; constructor counted at 2354 |
| 2417–2419, 2439–2441, 2516–2518 | latches caught persistence exception and bare re-raises | unchanged propagation |
| 2465–2467, 2481–2483, 2499–2501 | latches persistence failure and raises the same object from provider exception or unchanged | conforming stop path |
| 2472–2473, 2506–2507 | latches and raises fixed classification/return error | conforming; direct constructor already counted |
| 2484–2485 | latches valid provider terminal and bare re-raises the same provider exception | conforming; no persistence conversion |
| 2553–2555, 2576–2578 | sink latches caught persistence exception and bare re-raises | unchanged propagation |

No persistence exception is swallowed to continue a sample. The propagation audit does not validate runtime scheduling or filesystem behavior.

## 6. Definite source mismatches and uniquely determined correction set

The following changes are uniquely determined by the frozen mapping contract. They are a plan, not a patch. No code, phase, commit state, control flow, artifact path, or non-exception logic may change.

### M1 — four confirmed `INVALID_BASE_DIRECTORY` points

| Function / lines | Current | Required minimal replacement |
|---|---|---|
| `plan_fresh_isolated_run_directory`, 1105 and 1110 | `PersistenceIdentityError(INVALID_BASE_DIRECTORY, PREFLIGHT)` | `PersistenceFreshnessError(INVALID_BASE_DIRECTORY, PREFLIGHT)` |
| `_require_exact_layout`, 1138 and 1147 | same | same class-only replacement |

These are the four static-review-v2 blocker constructions. Code, phase, and default `commit_state=None` remain unchanged.

### M2 — `RUN_DIRECTORY_IDENTITY_CHANGED`

| Function / lines | Current | Required minimal replacement |
|---|---|---|
| `_activate_runner_created_fresh_run_directory`, 2590 | `PersistenceIdentityError(RUN_DIRECTORY_IDENTITY_CHANGED, RUN_DIRECTORY_CREATION)` | `PersistenceFreshnessError`, same code/phase/commit state |
| `create_deferred_persistence_callbacks`, 2691 and 2700 | `PersistenceIdentityError(RUN_DIRECTORY_IDENTITY_CHANGED, PREFLIGHT)` | `PersistenceFreshnessError`, same code/phase/commit state |

The factory phase remains `PREFLIGHT`: Correction v2 defines it as an in-memory pre-run factory; its “activation failures always use `RUN_DIRECTORY_CREATION`” rule applies to the private activation function, not the preflight factory.

### M3 — direct `RAW_EVENT_HASH_MISMATCH` class errors

| Function / lines | Current | Required minimal replacement |
|---|---|---|
| `_read_exact_file`, 1619 and 1631 | `PersistenceBindingError(RAW_EVENT_HASH_MISMATCH, phase)` | `PersistenceHashMismatchError`, same code and expanded phase `POST_CONTROLLER_BINDING` |
| `_load_unique_raw_return_binding`, 1726, 1768, 1788 | same binding class/code family | `PersistenceHashMismatchError`, same code/phase |

No code change is permitted: the frozen raw-event contract has no separate raw-event schema code, and section 10.1 assigns `RAW_EVENT_HASH_MISMATCH` uniquely to `PersistenceHashMismatchError`.

### M4 — raw-event decode helper class

`_decode_json_bytes` currently hardcodes `PersistenceSerializationError` at 709/726/731. Snapshot callers require that class, while raw-event callers require `PersistenceHashMismatchError` for their supplied `RAW_EVENT_HASH_MISMATCH` code.

Minimal closed change, if source correction later becomes authorized:

1. Add one required private keyword parameter selecting the error class for this helper only; do not change decode logic or codes.
2. At raw-event calls 1703 and 1799, select `PersistenceHashMismatchError`.
3. At snapshot call 1846, select `PersistenceSerializationError`.
4. Use the selected class at only lines 709/726/731.

No base-class enforcement, new code, schema change, or decode-order change is allowed.

### M5 — `_require_real_directory` mixed mapping

The helper hardcodes `PersistenceFreshnessError`, but callers require different classes. Minimal closed change is to add required private class selectors for `missing_code` and `symlink_code`, with every call site explicit:

- 1159: freshness/freshness;
- 1232: publication for `TEMP_CREATE_FAILED`, freshness for `ARTIFACT_SYMLINK`;
- 852 inside generic publisher: publication/publication under Correction v2;
- 2595 and 2611: freshness/freshness.

Only constructor class selection may change. Code, phase, `lstat`, directory checks, and caller ordering stay unchanged.

### M6 — `_require_absent` inside versus outside generic publisher

Add one required private class selector to `_require_absent`; use:

- `PersistencePublicationError` only for generic-publisher calls 858 and 863, as required by Correction v2 section 8.3 before final-link success;
- `PersistenceFreshnessError` at every other call: 1165, 1170, 1238, 1474, 1479, 1667, 2618, 2623, and 2628.

Use that selected class at direct construction lines 779, 784, and 788. Preserve the supplied code, exact phase, absence logic, and no-follow behavior.

## 7. Design ambiguities and blocking finding

### A1 — created-directory parent fsync failure has no uniquely legal class/state

At `_create_directory_no_replace` lines 1271–1277:

```text
reached state: os.mkdir succeeded; the new directory is visible
failed operation: parent-directory fsync
current exception: PersistencePublicationError
current code: PARENT_FSYNC_FAILED
phase: caller phase (INTENT_PUBLICATION or RUN_DIRECTORY_CREATION)
commit_state: None
```

The frozen requirements cannot be simultaneously satisfied:

1. Original section 10.1 assigns `PARENT_FSYNC_FAILED` only to `PersistenceCommitUnknownError` after a final link exists and requires the greatest `SinkCommitState`.
2. This path has no final link: it creates `events/` or a sample directory with `os.mkdir`.
3. `SinkCommitState` has no directory-created/parent-fsync-unknown state. `TEMP_WRITTEN`, `FINAL_LINK_PUBLISHED`, and `PARENT_FSYNC_CONFIRMED` describe the immutable-file publisher and would misstate this reached state.
4. Correction v2's before/after-final-link override is explicitly about `_publish_immutable_bytes_no_replace`; it does not define directory-publication uncertainty for `_create_directory_no_replace`.
5. Keeping `PersistencePublicationError` violates the original class/code matrix. Changing only the class to `PersistenceCommitUnknownError` would imply an unavailable final-link/commit-state fact. Changing the code would require choosing or inventing semantics not authorized by either frozen design.

This is a design ambiguity and a blocker. It requires an explicit controlling design amendment choosing the class, code, phase, and representation of the greatest reached directory state. This plan must not invent a new error code or reuse a sink commit state.

### A2 — constructor-level class/code enforcement is not authorized

`PersistencePrimitiveError.__init__` accepts a code, phase, and optional commit state without checking that the concrete subclass permits the code. The frozen design defines an exact mapping but does not require or specify runtime enforcement mechanics, subclass introspection, a lookup table, constructor rejection code/phase, or behavior for an illegal direct public construction.

Therefore:

- absence of runtime enforcement does not excuse any source mismatch;
- adding enforcement to the base class or subclasses is not part of the minimal correction set;
- it may be considered only by a later explicit design choice, not inferred in source correction.

A2 alone need not block class-only source corrections, but A1 already blocks readiness.

## 8. Focused determinations

- `INVALID_BASE_DIRECTORY`: four definite class mismatches; M1.
- `RUN_DIRECTORY_IDENTITY_CHANGED`: three definite identity-versus-freshness class mismatches and one conforming freshness construction at line 2607; M2.
- `RAW_EVENT_HASH_MISMATCH`: direct binding-versus-hash mismatches plus raw-decode serialization-versus-hash mismatches; M3/M4. Hash-class constructions at 567/1699/1737 are conforming.
- `ARTIFACT_SYMLINK`: freshness is correct outside the generic publisher; publication is correct inside the generic publisher before final-link success under Correction v2. Current helper reuse makes generic prechecks mismatched; M5/M6. The raced-final branch at line 966 is conforming.
- `PARENT_FSYNC_FAILED`: generic publisher line 1029 is conforming with `FINAL_LINK_PUBLISHED`; directory helper line 1274 is unresolved A1.
- `FINAL_LINK_FAILED` after final link: lines 993/1007/1015/1021 correctly use `PersistenceCommitUnknownError`, final-link phase, and `FINAL_LINK_PUBLISHED` under Correction v2. No source change.
- Cleanup: `TEMP_CLEANUP_FAILED` and `CLEANUP_PARENT_FSYNC_FAILED` correctly use commit-unknown, cleanup phase, and `PARENT_FSYNC_CONFIRMED`. No source change.
- Snapshot: SHA-invalid/mismatch, UTF-8, JSON/duplicate/nonfinite/non-object, schema/source-map/sample, and raw-answer bindings all use the class/code/phase required by section 10.1. No snapshot error mapping change.
- No definite phase mismatch was found among uniquely governed sites. No definite commit-state mismatch was found in the hard-link publisher. A1 is a reached-state design gap, not a uniquely repairable commit-state typo.

## 9. Minimal correction set and protected unchanged surfaces

### 9.1 Conditionally permitted exception-only source points

If and only if a later controlling design amendment resolves A1 and a separate stage authorizes source correction, the Python modification closure is limited to:

```text
1105, 1110, 1138, 1147
2590, 2691, 2700
1619, 1631, 1726, 1768, 1788
_decode_json_bytes signature and constructor selection at 709, 726, 731
raw decode call sites 1703, 1799; snapshot call site 1846
_require_real_directory signature and constructor selection at 760, 763, 765, 767
its call sites 852, 1159, 1232, 2595, 2611
_require_absent signature and constructor selection at 779, 784, 788
its call sites 858, 863, 1165, 1170, 1238, 1474, 1479, 1667, 2618, 2623, 2628
1274 only after the controlling design supplies an exact class/code/phase/commit-state decision
```

Changes are limited to exception-class selection and the minimal private selector plumbing required because shared helpers serve more than one contract class. No exception code or phase may change in M1–M6.

### 9.2 Protected unchanged surfaces

The following are explicitly outside correction scope:

- controller, taxonomy, evaluation, snapshot schema and 66-field set;
- callback API, deferred-owner API, callback order, activation algorithm, provider logic, classifier behavior, and thunk behavior;
- artifact layout, filenames, canonical serialization, exact snapshot-byte splicing, raw-answer binding, hold7 order and order SHA;
- filesystem operations, no-replace algorithm, hard-link order, fsync order, cleanup order, and lifecycle acknowledgement logic;
- public `__all__`, constants, enums, dataclass fields, protocols, and function signatures;
- implementation note, designs, static review, closure note, runner, harness, and all existing artifacts;
- `PersistencePrimitiveError` and subclass constructors unless a later design explicitly authorizes enforcement.

`_read_exact_file()` lines 1623–1627 are authoritative and correct:

```python
while True:
    chunk = os.read(fd, 1024 * 1024)
    if not chunk:
        break
    chunks.append(chunk)
```

The loop indentation, read behavior, chunk accumulation, `finally`, and return bytes are not in the repair scope. Only the exception-class names at lines 1619 and 1631 are conditionally listed in M3.

## 10. Next-file scope

Because A1 is unresolved, no Python source correction is currently authorized. The next permissible action must be a separately authorized controlling design clarification limited to `_create_directory_no_replace` parent-fsync failure after successful `mkdir`.

After such a design identity is frozen, a later source-correction stage may modify exactly one existing source file:

```text
results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py
```

and only the closed points in section 9.1. It may create only whatever correction note is separately and explicitly authorized at that time. It may not modify an existing design/note during a source-only stage and may not enter validation automatically.

## 11. Blocking findings

One blocking design ambiguity remains: frozen design does not uniquely map `PARENT_FSYNC_FAILED` after successful directory creation but before any final-link state, and no existing `SinkCommitState` represents that reached state. A one-shot source correction cannot be both minimal and contract-derived until the authority resolves A1.

The uniquely determined M1–M6 changes remain useful as a closed future correction list, but they do not override this blocker and are not authorization to edit Python.

## 12. Readiness

```text
prospective_RC3_hold7_API_observation_persistence_primitives_exception_mapping_correction_plan_failed_stop
```

Stop after this plan. Do not modify the module, create a patch, run validation, or enter source correction.
