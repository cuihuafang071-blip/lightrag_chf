# LightRAG Stage C2-B P0 Static Issue Analysis Plan Authority Root, Version Chain, and Cross-Gate Boundary Correction

## 1. Correction identity, scope, and hard stop

```text
stage_id=LightRAG_stage_C2_B_P0_static_issue_analysis_plan_authority_root_version_chain_and_cross_gate_boundary_correction_only
record_id=DMSV_C2B_P0_STATIC_ISSUE_PLAN_AUTHORITY_VERSION_CROSS_GATE_CORRECTION@v1
record_type=PROVENANCE_AND_SEMANTIC_BOUNDARY_CORRECTION_OVERLAY
base_plan_modified=false
historical_P0_modified=false
replacement_P0_created=false
authorization_record_created=false
fixture_or_code_created=false
case_execution_count=0
```

This overlay supplements the static issue analysis plan only. It freezes the non-recursive trust root, successor-version rules, the P1/P2 cross-gate interpretation, the narrow P4 candidate-ID exception, and the exact closed-world path contract. It does not implement any control.

## 2. Frozen input gate

All four inputs were read only and their raw SHA-256 values were recomputed:

| Frozen input | Required raw SHA-256 | Recomputed raw SHA-256 | Result |
|---|---|---|---|
| static issue analysis and bounded correction plan v1 | `518ad1bd38d70218f00f04eee96285ec00234a11cb30b2366a858ad34873ad15` | `518ad1bd38d70218f00f04eee96285ec00234a11cb30b2366a858ad34873ad15` | PASS |
| historical P0 implementation/freeze report | `02c67e7defdfdd027a54c8dcc7f7aa4d0016096e3ca756e17e3b8c46065a1ef3` | `02c67e7defdfdd027a54c8dcc7f7aa4d0016096e3ca756e17e3b8c46065a1ef3` | PASS |
| historical P0 freeze manifest | `c3d2b1748dd8b0e41851e465446e4db8f39a700b4cc993ee099b4a090d2875b5` | `c3d2b1748dd8b0e41851e465446e4db8f39a700b4cc993ee099b4a090d2875b5` | PASS |
| C2-B pre-execution capability preflight plan | `01ca006235732c008b5e8a5d7e8bed36551969d8268070c0705a2e0bb1154d0b` | `01ca006235732c008b5e8a5d7e8bed36551969d8268070c0705a2e0bb1154d0b` | PASS |

```text
frozen_input_gate=PASS
output_path_absent_at_gate=true
```

## 3. Non-recursive authority root

The effective future trust anchor is frozen as:

```text
authority_root_type=SEPARATE_INDEPENDENTLY_REVIEWED_EXECUTION_AUTHORIZATION_RECORD
caller_supplied_unbound_hash_allowed=false
harness_embedded_self_raw_hash_allowed=false
authorization_record_self_hash_mode=DETACHED_REVIEWED_RAW_IDENTITY
```

### 3.1 Leaf identities

The corrected successor root must first freeze independent leaf identities:

```text
L_path_set=SHA256(canonical exact relative-path and kind enumeration)
L_module_inventory=SHA256(canonical executable module path,size,raw-hash inventory)
L_matrix=raw SHA256(expected_results.tsv)
L_catalog=raw SHA256(synthetic_fixture_catalog.json)
L_tool_lock=raw SHA256(tool_lock.json)
L_manifest=raw SHA256(replacement p0_freeze_manifest.md after it is frozen)
```

The successor manifest may bind its predecessor, correction parents, payload inventories, leaf hashes, and a normalized-self identity. It must not contain its own raw SHA-256 and must not contain the future authorization-record raw SHA-256.

### 3.2 Authority bundle

After the replacement manifest bytes are frozen, create the canonical authority bundle from already-computable leaves:

```text
authority_bundle_sha256 =
SHA256(canonical_json({
  schema_id,
  replacement_manifest_raw_sha256=L_manifest,
  exact_20_path_closed_world_set_sha256=L_path_set,
  executable_module_inventory_sha256=L_module_inventory,
  expected_matrix_raw_sha256=L_matrix,
  fixture_catalog_raw_sha256=L_catalog,
  tool_lock_raw_sha256=L_tool_lock
}))
```

The bundle is not embedded in any leaf whose bytes it hashes. The authorization record subsequently binds both the component values and `authority_bundle_sha256`.

### 3.3 Authorization payload and detached raw identity

The future authorization record's canonical payload must bind:

```text
replacement_P0_manifest_raw_sha256
exact_20_path_closed_world_set_sha256
executable_module_inventory_sha256
expected_matrix_raw_sha256
fixture_catalog_raw_sha256
tool_lock_raw_sha256
authority_bundle_sha256
allowed_phase
allowed_command
execution_token_id
execution_token_commitment_sha256
authorization_scope
single_use_or_reuse_policy
expiry_or_NO_EXPIRY_EXPLICIT
independent_review_status
```

The raw execution token is an opaque capability and must not be serialized, logged, or stored in the authorization record. Only its identifier and cryptographic commitment are bound.

The authorization record cannot embed its own final raw hash without creating a self-reference. Therefore:

1. Freeze the authorization payload bytes with no self-hash field.
2. Compute `authorization_record_raw_sha256` over those exact bytes.
3. The independent review/launch control approves and pins the tuple:

```text
execution_authority_identity=(
  authorization_record_raw_sha256,
  exact authorization record bytes
)
```

4. The controlled execution supervisor passes the harness a read-only, no-follow authorization capability plus the already reviewed pinned raw identity. The harness recomputes the record hash from that capability and compares it with the pinned identity.
5. A command-line argument, environment value, mutable config file, or caller-chosen `(record, matching hash)` pair is not a trust anchor and must be rejected.

Thus “the authorization record binds its own raw hash” means the reviewed authority identity is the detached pair of exact record bytes and their externally pinned raw SHA-256. It does not mean that the record text recursively embeds that hash.

### 3.4 Harness use of the trust anchor

The harness must:

- receive only a verified authorization capability from the separate supervisor;
- recompute and compare the authorization-record raw hash before any root mutation, socket creation, fixture materialization, subprocess, writer, or extractor action;
- validate the closed authorization schema and exact phase/command/token commitment;
- recompute every bound leaf and the authority bundle from the successor root;
- reject symlinks, caller-substituted paths, unbound hashes, unknown fields, expired/scope-mismatched authorization, and token reuse contrary to the record;
- execute only the single authorized phase and command.

It must not:

- embed the raw hash of its own module;
- embed the authorization-record raw hash;
- accept a caller's arbitrary expected hash;
- infer authority from the replacement manifest, the P0 report, or a successful static review alone.

### 3.5 Why no hash recursion occurs

```text
module_bytes,matrix,catalog,tool_lock,path_set
  -> leaf hashes and executable inventory hash
  -> replacement manifest bytes
  -> replacement manifest raw hash
  -> authority bundle hash
  -> authorization payload bytes
  -> detached authorization record raw hash
  -> independently pinned execution capability
```

No arrow points back into bytes already hashed. Contracts and harness define algorithms and schemas; their raw hashes are leaf entries in the executable inventory. The manifest binds that inventory but not its own raw hash. The authorization record binds the manifest raw hash. Its own raw identity is bound only after freeze by the independent launch control.

```text
manifest_harness_contracts_hash_cycle=false
dynamic_authority_hash_embedded_in_harness=false
non_recursive_authority_root=PASS_BY_DESIGN
implementation_status=NOT_IMPLEMENTED
```

## 4. Frozen successor-version chain

```text
all_frozen_roots_immutable=true
in_place_refreeze_allowed=false
hash_identity_change_requires_new_successor_root=true
authorization_inheritance_across_root_versions=false
```

Any change in tool identity, dependency inventory, code, fixture, expected matrix, catalog, tool lock, file inventory, path set, or manifest bytes creates a new versioned successor root. Recomputing hashes in the same directory and calling the result a “refreeze” is prohibited.

### 4.1 Parent-to-successor relation

Every successor manifest must contain:

```text
root_id
root_version
predecessor_root_id
predecessor_manifest_raw_sha256
predecessor_status
static_issue_plan_raw_sha256
this_correction_overlay_raw_sha256
change_reason
changed_identity_set
unchanged_inherited_identity_set
successor_status
```

After the successor manifest is frozen, its raw SHA-256 becomes the child edge:

```text
parent_manifest_raw_sha256
  -> successor_manifest.parent_manifest_raw_sha256
  -> successor_manifest_raw_sha256
```

The predecessor remains byte-preserved. The successor does not overwrite, rename, clean, or reuse the predecessor directory.

### 4.2 Version status vocabulary

Each root has exactly one effective lifecycle status:

```text
HISTORICAL_RETAINED_NONEXECUTABLE
CURRENT_FROZEN_PENDING_INDEPENDENT_REVIEW
REVIEWED_PENDING_EXECUTION_AUTHORIZATION
AUTHORIZED_FOR_EXACT_PHASE_ONLY
SUPERSEDED_RETAINED_NONEXECUTABLE
REVOKED_RETAINED_NONEXECUTABLE
```

Static review does not equal execution authorization. A root authorized for one exact phase is not authorized for another phase. When a successor becomes effective, all predecessor execution authorizations become non-inheritable and unusable.

### 4.3 Historical and prospective chain

```text
historical_P0_manifest_raw_sha256=
c3d2b1748dd8b0e41851e465446e4db8f39a700b4cc993ee099b4a090d2875b5

historical_P0_status=HISTORICAL_RETAINED_NONEXECUTABLE
historical_P0_static_blockers_preserved=true
historical_P0_extra_path_evidence_preserved=true
```

The first corrected root must name the historical manifest as predecessor and bind both the static issue plan and this overlay as correction parents.

A corrected root reviewed while `html5lib` or `pdftotext` remains unavailable may be retained as a tools-unavailable version, but installation or freezing of either tool must create another successor:

```text
corrected_tools_unavailable_root
  --parent manifest raw hash-->
corrected_tools_frozen_successor_root
```

The tools-unavailable root is then:

```text
status=SUPERSEDED_RETAINED_NONEXECUTABLE
in_place_tool_lock_update=false
prior_authorization_inherited=false
```

The same rule applies to any later code, matrix, catalog, fixture, manifest, or tool change. Each successor requires a new independent review and a new execution authorization record whose manifest and authority-bundle hashes match that successor exactly.

## 5. P1 transient and P2 atomic cross-gate semantics

The five-gate order remains unchanged:

```text
P0_TEST_ARTIFACT_FREEZE
P1_HTTP_AND_TRANSIENT
P2_ATOMIC_PERSISTENCE
P3_EXTRACTOR_DETERMINISM
P4_CAPABILITY_CLOSURE
```

```text
gate_reordering_allowed=false
P1_writer_call_allowed=true
P1_writer_call_scope=TRANSIENT_INTEGRATION_OBSERVATION_ONLY
P1_writer_call_implies_P2_PASS=false
P1_writer_call_implies_atomic_capability_PASS=false
```

### 5.1 P1 evidence

For the frozen synthetic transient integration case, P1 may call the exact frozen writer solely to observe the transition from one approved transient buffer to one synthetic publication attempt. P1 must record:

```text
writer_module_raw_sha256
writer_configuration_sha256
writer_publication_primitive_id
transient_buffer_raw_sha256
rights_gate_result
publication_attempt_count
publication_result
published_target_relative_path
published_target_inode
published_target_mode
published_target_size
published_target_raw_sha256
temporary_path_postcondition
request_count
no_refetch_evidence
P1_integration_evidence_sha256
```

The evidence must bind the exact transient bytes to the exact writer input and resulting synthetic object. It proves only the observed integration path for that case.

### 5.2 P2 independence

P2 must still execute its complete independent atomic matrix, including exclusive creation, existing target, concurrency, real fault injection, fsync boundaries, mismatch handling, process-termination boundaries, and recovery postconditions.

P2 must not:

- treat the P1 publication observation as an ATOMIC case result;
- skip a case because the P1 writer call succeeded;
- reuse P1 success to establish `atomic_no_replace_capability=PASS`;
- rewrite or erase the P1 observation when a P2 result differs.

### 5.3 P4 aggregation

P4 preserves the raw P1 observation and the independent P2 result separately:

```text
P1_transient_integration_observation
P1_atomic_dependent_assertion_set
P2_atomic_capability_status
P2_atomic_evidence_sha256
P1_P2_writer_identity_match
P1_atomic_dependent_assertions_effective
```

If P2 fails, is incomplete, is unauthorized, or uses a writer/configuration identity different from P1:

```text
P1_raw_observation_preserved=true
P1_atomic_dependent_assertions_effective=false
READY_FOR_LATER_C2B_EXECUTION_allowed=false
effective_readiness=highest_priority_applicable_existing_blocker_or_PENDING_PREFLIGHT_VALIDATION
```

No new readiness enum is introduced. P1 may retain its case-level observation, but it cannot contribute to an effective READY result without a complete independent P2 PASS over the same writer/configuration identity.

## 6. P4 frozen candidate-ID narrow exception

The only candidate identifiers permitted anywhere in the P4 governance ledger are the following complete canonical values, in this exact order:

```text
C2A_CAND_0001
C2A_CAND_0002
C2A_CAND_0004
C2A_CAND_0005
C2A_CAND_0007
C2A_CAND_0008
C2A_CAND_0009
C2A_CAND_0010
```

```text
P4_governance_candidate_count=8
P4_candidate_set_expansion_allowed=false
P4_candidate_set_substitution_allowed=false
P4_candidate_alias_allowed=false
```

The narrow exception is limited to P4 governance/readiness records:

- candidate ID as the ledger key;
- `technical_capability_status`;
- `governance_gate_status`;
- `version_gate_status`;
- ordered `blocking_reason_set`; and
- `effective_readiness`.

The governance ledger must be a separately keyed section of the P4 closure input/output. Candidate IDs must not be copied into synthetic case evidence, fixture identities, HTTP headers or bodies, transient buffers, writer payloads, source bytes, derived text, excerpts, extractor inputs, read-coverage data, or P1–P3 inputs/results.

The following remain prohibited throughout fixtures and P1–P3:

```text
candidate_ID_present=false
DOI_present=false
real_source_identifier_present=false
real_source_content_present=false
real_source_bytes_present=false
derived_text_present=false
excerpt_present=false
```

P4 must schema-check the exact eight-value set and reject any additional, missing, shortened, aliased, lower-cased, normalization-altered, or reordered candidate identifier. The P4 exception does not authorize candidate-page access, source access, C2-B execution, admission, or sealing.

## 7. Exact closed-world path contract

### 7.1 Canonical directory set

The corrected successor root must contain exactly these directory entries:

```text
DIRECTORY .
DIRECTORY code
DIRECTORY fixtures
```

No other directory is permitted.

### 7.2 Canonical 20-file set

The exact relative-path and kind enumeration is:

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

`exact_20_path_closed_world_set_sha256` is SHA-256 over canonical UTF-8 JSON containing the exact ordered `{kind, relative_path}` entries, sorted by raw UTF-8 bytes, with no insignificant whitespace and one terminal LF. The root directory itself is not counted among the 20 files.

### 7.3 Enumeration and collision rules

Before any execution, the authority gate must:

1. Enumerate every immediate and recursive directory entry using an API that returns all names, including dotfiles.
2. Use `lstat` on every root component and entry; reject symlinks and any non-regular-file/non-directory type.
3. Require each relative path's raw filename bytes to equal its canonical UTF-8 NFC spelling.
4. Reject two paths whose NFC forms collide.
5. Reject two paths whose NFC Unicode case-folded forms collide.
6. Require every file realpath to remain under the successor root and every governed file to have a unique device/inode pair; hard-linked substitutions fail closed.
7. Compare the observed directory set and 20-file set with the exact enumeration before checking content hashes.
8. Then verify size and raw SHA-256 identities against the bound inventories and authorization record.

There are no ignored names:

```text
ignore_dotfiles=false
ignore_DS_Store=false
ignore_OS_metadata=false
ignore_unknown_directories=false
ignore_unknown_file_types=false
```

Any extra, missing, renamed, case-variant, Unicode-normalization-variant, symlinked, hard-linked, type-replaced, size-mismatched, or hash-mismatched path produces:

```text
closed_world_gate=FAIL
execution=FAILED_STOP_BEFORE_PHASE_ACTION
```

The historical root must not be cleaned or modified to remove its currently observed extra-path evidence. Closed-world evaluation for a successor is performed only on the new immutable successor root.

## 8. Corrected effective interpretation

This overlay corrects and narrows the base plan as follows:

```text
effective_authority_root=DETACHED_RAW_IDENTITY_OF_SEPARATE_INDEPENDENTLY_REVIEWED_EXECUTION_AUTHORIZATION_RECORD
manifest_or_static_review_alone_is_execution_authority=false
caller_selected_hash_is_execution_authority=false
all_frozen_roots_immutable=true
in_place_refreeze_allowed=false
P1_writer_use=INTEGRATION_OBSERVATION_ONLY
P2_independent_execution_required=true
P4_candidate_ID_exception=GOVERNANCE_LEDGER_ONLY_EXACT_8
closed_world_rule=EXACT_3_DIRECTORIES_AND_20_REGULAR_FILES_NO_IGNORES
```

Nothing in this overlay changes the 57-case cardinality, five-gate order, protected `renameatx_np(...,RENAME_EXCL)` requirement, loopback-only boundary, tool-fallback prohibition, or missing-tool fail-closed disposition.

## 9. State unchanged

```text
historical_P0_status=HISTORICAL_FROZEN_ARTIFACT_WITH_STATIC_BLOCKERS
replacement_P0_status=NOT_CREATED
execution_authorization_status=NOT_CREATED_NOT_GRANTED
P1_HTTP_AND_TRANSIENT=NOT_RUN
P2_ATOMIC_PERSISTENCE=NOT_RUN
P3_EXTRACTOR_DETERMINISM=NOT_RUN
P4_CAPABILITY_CLOSURE=NOT_RUN
real_C2B_execution_authorized=false
effective_T07_coverage=0
```

All eight candidates remain:

```text
technical_capability_status=NOT_RUN
governance_gate_status=AS_FROZEN_IN_BASE_PLAN
version_gate_status=NOT_CHECKED
blocking_reason_set=["PENDING_PREFLIGHT_VALIDATION"]
effective_readiness=PENDING_PREFLIGHT_VALIDATION
```

## 10. Prohibited actions

This stage did not and does not authorize:

- creation of a replacement root, fixture, code module, harness, writer, authorization record, or P4 closure artifact;
- import or execution of any P0 module or synthetic case;
- installation, upgrade, discovery, or substitution of `html5lib`, Poppler, or any dependency;
- socket, HTTP, DNS, external network, candidate-page, PDF, HTML-body, or source access;
- C2-B execution, admission, sealing, source-registry, KB, triple, path, question, or tag modification;
- modification, cleanup, refreeze, rename, or deletion of any historical P0 path.

## 11. File changes

```text
created_file_count=1
modified_existing_file_count=0
deleted_file_count=0
historical_P0_change_count=0
created_file=results_v3/min_exec_v1/min_exec_v1_stage_C2_B_P0_static_issue_analysis_plan_authority_root_version_chain_and_cross_gate_boundary_correction.md
```

## 12. Identity and readiness

```text
material_id=DMSV_C2B_P0_STATIC_ISSUE_PLAN_AUTHORITY_VERSION_CROSS_GATE_CORRECTION@v1
material_type=PROVENANCE_AND_SEMANTIC_BOUNDARY_CORRECTION_OVERLAY
authority_root_definition_status=FROZEN_BY_PLAN
version_chain_definition_status=FROZEN_BY_PLAN
cross_gate_boundary_status=FROZEN_BY_PLAN
P4_candidate_boundary_status=FROZEN_BY_PLAN
implementation_status=NOT_IMPLEMENTED
next_gate=INDEPENDENT_REVIEW_OF_THIS_CORRECTION_ONLY
correction_normalized_self_sha256=9709faf1631b1170ba9b816ff93891c69d42c8a0a03f14f771b6b69c4a8f4e6f
readiness=ready_for_independent_LightRAG_stage_C2_B_P0_static_issue_plan_authority_root_version_chain_and_cross_gate_boundary_correction_review_only
```

Normalized-self rule: replace only the 64 hexadecimal characters in the unique `correction_normalized_self_sha256` field with 64 ASCII zeroes, preserve every other byte, and compute SHA-256.
