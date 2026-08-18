# C2-B P0 Corrected Successor Freeze Manifest v1 — Tools Unresolved

## Identity and lifecycle

```text
manifest_id=DMSV_C2B_P0_CORRECTED_SUCCESSOR_TOOLS_UNRESOLVED@v1
root_id=DMSV_C2B_P0_CORRECTED_ROOT_TOOLS_UNRESOLVED@v1
root_version=1
root_status=CURRENT_FROZEN_PENDING_INDEPENDENT_REVIEW
artifact_root=results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved
artifact_origin=ARTIFICIAL_SYNTHETIC_ONLY
all_frozen_roots_immutable=true
in_place_refreeze_allowed=false
```

## Predecessor and correction parents

```text
predecessor_root_id=DMSV_C2B_P0_SYNTHETIC_TEST_ARTIFACT_FREEZE@v1
predecessor_manifest_raw_sha256=c3d2b1748dd8b0e41851e465446e4db8f39a700b4cc993ee099b4a090d2875b5
predecessor_report_raw_sha256=02c67e7defdfdd027a54c8dcc7f7aa4d0016096e3ca756e17e3b8c46065a1ef3
predecessor_status=HISTORICAL_RETAINED_NONEXECUTABLE
static_issue_plan_raw_sha256=518ad1bd38d70218f00f04eee96285ec00234a11cb30b2366a858ad34873ad15
authority_version_cross_gate_correction_raw_sha256=6024028261f27b8456e5a4566da8956725059caf3ea27796368f90a82f3f7a38
parent_gate=PASS
```

The predecessor remains byte-preserved. Its additional `.DS_Store` evidence was
not copied, removed, renamed, or changed.

## Exact closed-world structure

```text
exact_directory_count=3
exact_file_count=20
exact_20_path_closed_world_set_sha256=58ef73778bcc1f32788c3a530ef6dd51121b565877a2e354a84aaf23ab98fbe9
dotfile_ignore_policy=NO_IGNORES
symlink_allowed=false
hard_link_allowed=false
special_file_allowed=false
case_or_Unicode_collision_allowed=false
```

Exact directories:

```text
DIRECTORY .
DIRECTORY code
DIRECTORY fixtures
```

Exact files:

```text
FILE README.md
FILE code/excerpt_lineage_read_coverage.py
FILE code/html_extractor_wrapper.py
FILE code/identity_representation_client.py
FILE code/loopback_http_fixture_server.py
FILE code/macos_atomic_no_replace_writer.py
FILE code/pdf_extractor_wrapper.py
FILE code/preflight_contracts.py
FILE code/preflight_harness.py
FILE code/repeat_extractor_worker.py
FILE code/synthetic_fixture_materializer.py
FILE code/transient_buffer_boundary.py
FILE code_tool_inventory.tsv
FILE expected_results.tsv
FILE file_inventory.tsv
FILE fixture_inventory.tsv
FILE fixtures/synthetic_fixture_catalog.json
FILE p0_freeze_manifest.md
FILE tool_inventory.md
FILE tool_lock.json
```

Any extra, missing, type-replaced, symlinked, hard-linked, case-colliding,
normalization-colliding, size-mismatched, or hash-mismatched path is a
failed-stop before phase action.

## Frozen aggregate identities

```text
expected_matrix_raw_sha256=1b1541e365cd7aba66b7dff06aca65eb3f87a9c0524a08fc5a13b5eddc78e525
fixture_inventory_raw_sha256=0ebb30091bca418366f9561e906b7e4d3ef51cd4767c8cbe1e3df6f354346415
fixture_catalog_raw_sha256=15f5f1e812550790d3f0150d3c64ad82cac8024a48dd0d48bf22a38614902517
executable_module_inventory_sha256=ac33e916fe63c46e09cd3a7398a9b7da57adc8d7e4741827bbba6eff5b24f2a9
file_inventory_raw_sha256=6bdb9ea970efe674174c426e202c71a98e77557ef18ddfbf38a0e34b37601bbf
tool_lock_raw_sha256=661b9931f58f7687892becd089a49bd736f63c767b184b242c06835319613bf2
authority_component_set_sha256=7a151d7a80e500b5bf55e22d3d9df160206005c386d5d8e5632e4c29fc0af681
canonical_P0_payload_sha256=caa79a061c58807337dbb540af56ac19f4eaef4449ad8a9364a5766fdc82f585
```

The non-recursive final authority bundle requires this manifest's final raw
SHA-256. Therefore it is not self-embedded:

```text
replacement_manifest_raw_sha256=DETACHED_AFTER_MANIFEST_FREEZE
authority_bundle_sha256=DETACHED_AFTER_MANIFEST_FREEZE_RECORDED_IN_EXTERNAL_REPORT
authority_bundle_definition=C2B_P0_AUTHORITY_BUNDLE_v1
execution_authorization_record_created=false
execution_token_created=false
```

The future independently reviewed execution authorization record must bind the
final manifest raw hash, exact path-set hash, executable inventory, matrix,
catalog, tool lock, authority bundle, phase, command, and opaque-token
commitment.

## Case and phase contract

```text
HTTP_case_count=14
TRANSIENT_case_count=6
ATOMIC_case_count=10
HTML_case_count=10
PDF_case_count=7
LINEAGE_case_count=3
COVERAGE_case_count=3
MUTATION_case_count=2
REPEAT_case_count=2
total_case_count=57
additional_case_count=0
P4_case_count=0
P4_procedure_type=NON_CASE_CAPABILITY_CLOSURE
```

```text
expected_disposition_and_assertion_unified_evaluator=true
case_to_gate_mapping_frozen_in_code=true
repeat_worker_independent_authority_recheck=true
P1_writer_use=TRANSIENT_INTEGRATION_OBSERVATION_ONLY
P1_writer_use_implies_P2_PASS=false
P2_full_independent_execution_required=true
P4_exact_result_count=57
P4_real_C2B_execution_authorized=false
```

## Tool state

```text
html5lib_status=UNAVAILABLE_NOT_INSTALLED
pdftotext_status=UNAVAILABLE_NOT_INSTALLED
tool_capability_resolution_status=DEFERRED_TO_SEPARATE_STAGE
in_place_tool_resolution_allowed=false
HTML_extractor_capability=NOT_RUN_NOT_PROVEN
PDF_extractor_capability=NOT_RUN_NOT_PROVEN
renameatx_np_runtime_capability=NOT_RUN_NOT_PROVEN
```

No alternate parser, extractor, OCR tool, browser DOM, fallback, or manual
repair is present. Any later tool identity requires a new successor root.

## Changed and unchanged identities

```text
changed_logical_file_identity_count=20
changed_logical_file_identity_set=ALL_20_SUCCESSOR_ROLES
unchanged_logical_file_identity_count=0
unchanged_external_identity_set=PYTHON_BINARY,MACOS_RENAMEATX_NP_SYMBOL_INVENTORY,HISTORICAL_PARENT_HASHES
additional_module_role_count=0
```

All 20 successor files have new version-specific identities because corrected
code, matrix, catalog, inventories, tool lock, documentation, and this manifest
form one closed authority set. “Unchanged” refers only to explicitly inherited
external inventory identities, not to successor file bytes.

## Static-only checks

```text
created_module_AST_parse_count=11
created_module_AST_parse_status=PASS
created_module_import_count=0
created_module_execution_count=0
JSON_schema_parse_status=PASS
TSV_schema_parse_status=PASS
expected_matrix_unique_case_count=57
expected_matrix_duplicate_case_count=0
closed_world_enumeration_status=PASS_AT_FREEZE
forbidden_fallback_static_scan_status=PASS
pycache_created=false
pyc_created=false
```

These checks are static identity/structure checks, not capability execution.

## Gate and candidate state

```text
P0_TEST_ARTIFACT_FREEZE=CORRECTED_SUCCESSOR_FROZEN_TOOLS_UNRESOLVED
P1_HTTP_AND_TRANSIENT=NOT_RUN
P2_ATOMIC_PERSISTENCE=NOT_RUN
P3_EXTRACTOR_DETERMINISM=NOT_RUN
P4_CAPABILITY_CLOSURE=NOT_RUN
candidate_count=8
all_candidate_readiness=PENDING_PREFLIGHT_VALIDATION
effective_T07_coverage=0
real_C2B_execution_authorized=false
```

The exact candidate IDs exist only in the P4 governance validator/ledger
boundary. They do not appear in fixtures or P1-P3 inputs.

## Self identity

```text
manifest_normalized_self_sha256=3a4d3bcc8f43cd342489ec82b8b39a14912b523823270de4665a3badbdd1d7b7
```

Normalized-self rule: replace only the 64 hexadecimal characters in the unique
`manifest_normalized_self_sha256` field with 64 ASCII zeroes, preserve every
other byte, and compute SHA-256.
