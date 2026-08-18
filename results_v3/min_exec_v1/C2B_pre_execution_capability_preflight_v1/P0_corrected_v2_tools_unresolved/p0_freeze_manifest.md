# C2-B P0 Corrected Successor Freeze Manifest v2 — Tools Unresolved

## Identity and lifecycle

```text
manifest_id=DMSV_C2B_P0_CORRECTED_SUCCESSOR_TOOLS_UNRESOLVED@v2
root_id=DMSV_C2B_P0_CORRECTED_ROOT_TOOLS_UNRESOLVED@v2
root_version=2
root_status=CURRENT_FROZEN_PENDING_INDEPENDENT_REVIEW
artifact_root=results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved
artifact_origin=ARTIFICIAL_SYNTHETIC_ONLY
all_frozen_roots_immutable=true
in_place_refreeze_allowed=false
```

## Frozen parents

```text
authoritative_reconciliation_report_raw_sha256=310fa8ebfcd3708fd923a7ec226fe57ca9845b4be25b2363fdbba01f72a401c8
v1_predecessor_manifest_raw_sha256=e4064ceae5b431ddec7679cb0ddfb49d40b38472725607af2a9fdd3168c5f0b9
v1_predecessor_report_raw_sha256=97334df56520c3bbbacc4c2038e1e97f2d4ee6889656434246007dbc0f4876fb
static_issue_plan_raw_sha256=518ad1bd38d70218f00f04eee96285ec00234a11cb30b2366a858ad34873ad15
authority_version_cross_gate_correction_raw_sha256=6024028261f27b8456e5a4566da8956725059caf3ea27796368f90a82f3f7a38
parent_gate=PASS
```

Historical P0 and corrected v1 remain byte-preserved and nonexecutable. This
successor changes no historical file.

## Exact closed-world structure

```text
exact_directory_count=3
exact_file_count=20
exact_20_path_closed_world_set_sha256=58ef73778bcc1f32788c3a530ef6dd51121b565877a2e354a84aaf23ab98fbe9
directory_mode=0555
file_mode=0444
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

## Component identities

```text
expected_matrix_raw_sha256=1b1541e365cd7aba66b7dff06aca65eb3f87a9c0524a08fc5a13b5eddc78e525
fixture_inventory_raw_sha256=0ebb30091bca418366f9561e906b7e4d3ef51cd4767c8cbe1e3df6f354346415
fixture_catalog_raw_sha256=15f5f1e812550790d3f0150d3c64ad82cac8024a48dd0d48bf22a38614902517
executable_module_inventory_sha256=23b256421679b5a561ae1546999349d8ee3d357181bd6625322aa1b64a3f8d97
file_inventory_normalized_self_sha256=7beab7f43811c7ae5a74ea5dca2132f9992bf5bd8c70c08b7bb13bf7c05e80d4
tool_lock_raw_sha256=067e919789d8dffe16b9e9493433af2db9b98c3d77abec4847dc031bc355c4db
authority_bundle_definition=C2B_P0_AUTHORITY_BUNDLE_v2
replacement_manifest_raw_sha256=DETACHED_AFTER_MANIFEST_FREEZE
file_inventory_raw_sha256=DETACHED_AFTER_INVENTORY_FREEZE
authority_bundle_sha256=DETACHED_AFTER_CLOSED_WORLD_FREEZE_RECORDED_IN_EXTERNAL_REPORT
```

The execution entry recomputes actual module and payload bytes. The detached
authority bundle includes the final raw manifest and file-inventory hashes and
all parent/component identities, so neither self-referential raw identity is
accepted from this manifest.

## Case, assertion, bundle, and P4 contract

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
assertion_registry_count=57
assertion_registry_missing_count=0
assertion_registry_extra_count=0
case_runner_assertion_submission_allowed=false
P4_case_count=0
P4_procedure_type=NON_CASE_CAPABILITY_CLOSURE
```

P1, P2, and P3 produce a frozen `PhaseResultBundle` containing phase,
authorization identity, authority-bundle hash, ordered case results, attempted
count, stop identity/reason, remaining `NOT_RUN` count, result-set hash, and
bundle hash. Each result retains canonical evidence and its hash.

The first central `FAIL` stops later cases in that phase, creates explicit
`NOT_RUN` rows for the remainder, and prohibits downstream execution. P4 only
accepts verified phase bundles, verifies their authority/hash/order/stop chain,
fills unexecuted downstream phases with `NOT_RUN`, and closes exactly 57
ordered results.

## Candidate derivation

```text
candidate_count=8
candidate_id_set=C2A_CAND_0001,C2A_CAND_0002,C2A_CAND_0004,C2A_CAND_0005,C2A_CAND_0007,C2A_CAND_0008,C2A_CAND_0009,C2A_CAND_0010
rights_mapping_blocked=C2A_CAND_0002,C2A_CAND_0005,C2A_CAND_0009,C2A_CAND_0010
version_sensitive=C2A_CAND_0007
effective_T07_coverage=0
candidate_technical_status_source=VERIFIED_PHASE_BUNDLES_ONLY
candidate_blocking_reason_source=DETERMINISTIC_FROZEN_FACT_DERIVATION
candidate_effective_readiness_source=DETERMINISTIC_PRIORITY_DERIVATION
all_candidate_readiness=PENDING_PREFLIGHT_VALIDATION
```

No caller-supplied governance ledger, blocking-reason set, technical status, or
effective readiness is accepted. P2 must be fully `PASS`, and P1/P2 writer
identities must agree, before any technical-ready state can be derived.

## Authorization and tool state

```text
authorization_scope=P0_SYNTHETIC_PREFLIGHT_ONLY
allowed_phase_command_set=P1:P1_EXECUTE,P2:P2_EXECUTE,P3:P3_EXECUTE,P4:P4_EXECUTE
expiry_policy=UTC_TIMESTAMP_OR_NO_EXPIRY_EXPLICIT
token_id_format=P0EXEC_PREFIXED_CLOSED_FORMAT
token_commitment_format=SHA256_HEX64
single_use_or_reuse_policy=SINGLE_USE_REQUIRED_BY_FUTURE_SUPERVISOR
single_use_runtime_enforcement=NOT_IMPLEMENTED_NOT_AUTHORIZED
execution_authorization_record_created=false
execution_token_created=false
```

```text
html5lib_status=UNAVAILABLE_NOT_INSTALLED
pdftotext_status=UNAVAILABLE_NOT_INSTALLED
tool_resolution=DEFERRED
HTML_extractor_capability=NOT_RUN_NOT_PROVEN
PDF_extractor_capability=NOT_RUN_NOT_PROVEN
renameatx_np_runtime_capability=NOT_RUN_NOT_PROVEN
```

No alternate parser, extractor, OCR tool, browser DOM, fallback, retry, or
manual repair is authorized or present.

## Changed identity set

```text
changed_logical_file_identity_count=8
changed_logical_file_identity_set=README.md,code/preflight_contracts.py,code/preflight_harness.py,code_tool_inventory.tsv,file_inventory.tsv,p0_freeze_manifest.md,tool_inventory.md,tool_lock.json
unchanged_logical_file_identity_count=12
unchanged_logical_file_identity_set=code/excerpt_lineage_read_coverage.py,code/html_extractor_wrapper.py,code/identity_representation_client.py,code/loopback_http_fixture_server.py,code/macos_atomic_no_replace_writer.py,code/pdf_extractor_wrapper.py,code/repeat_extractor_worker.py,code/synthetic_fixture_materializer.py,code/transient_buffer_boundary.py,expected_results.tsv,fixture_inventory.tsv,fixtures/synthetic_fixture_catalog.json
additional_module_role_count=0
```

Changed/unchanged means raw-byte comparison with corrected v1. All twenty paths
belong to this new v2 authority root.

## Static-only validation and gate state

```text
created_module_AST_parse_count=11
created_module_AST_parse_status=PASS
created_module_import_count=0
created_module_execution_count=0
JSON_schema_parse_status=PASS
TSV_schema_parse_status=PASS
expected_matrix_unique_case_count=57
fixture_inventory_unique_case_count=57
assertion_registry_static_coverage_status=PASS
control_flow_static_check_status=PASS
closed_world_enumeration_status=PASS_AT_FREEZE
forbidden_fallback_static_scan_status=PASS
pycache_created=false
pyc_created=false
```

```text
P0_TEST_ARTIFACT_FREEZE=CORRECTED_V2_SUCCESSOR_FROZEN_TOOLS_UNRESOLVED
P1_HTTP_AND_TRANSIENT=NOT_RUN
P2_ATOMIC_PERSISTENCE=NOT_RUN
P3_EXTRACTOR_DETERMINISM=NOT_RUN
P4_CAPABILITY_CLOSURE=NOT_RUN
real_candidate_access=false
real_C2B_execution_authorized=false
```

## Self identity

```text
manifest_normalized_self_sha256=fd8d0e028fed8c08513b2065eb73d17b745dc103bc7602399904b461806bdaad
```

Normalized-manifest rule: replace only the 64 hexadecimal characters in the
unique `manifest_normalized_self_sha256` field with 64 ASCII zeroes, preserve
every other byte, and compute SHA-256.

Normalized-file-inventory rule: replace only the identity cells for
`file_inventory.tsv` and `p0_freeze_manifest.md` with 64 ASCII zeroes,
preserve every other byte, and compute SHA-256.
