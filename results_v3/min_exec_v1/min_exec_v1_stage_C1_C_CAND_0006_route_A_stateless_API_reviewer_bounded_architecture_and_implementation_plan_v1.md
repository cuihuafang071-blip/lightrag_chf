# C1A_CAND_0006 Route A Stateless API Reviewer Bounded Architecture and Implementation Plan v1

## 1. Stage, scope, and hard stop

```text
stage=LightRAG_stage_C1_C_CAND_0006_route_A_stateless_API_reviewer_bounded_architecture_and_implementation_plan_v1_only
candidate_id=C1A_CAND_0006
plan_id=DMSV_C1A_CAND_0006_ROUTE_A_BOUNDED_ARCHITECTURE_IMPLEMENTATION_PLAN@v1
selected_route=ROUTE_A_STATELESS_API_REVIEWER
fallback_route=ROUTE_D_FAIL_CLOSED_PILOT_CLOSURE
execution_capability_status=BLOCKED_NOT_EXECUTABLE
CAND_0006=SOURCE_PENDING_C
scope=ARCHITECTURE_AND_IMPLEMENTATION_PLAN_ONLY
code_created_or_modified=false
network_enabled=false
source_access_attempt_count=0
model_or_API_called=false
access_log_appended=false
reviewer_artifact_created=false
```

This plan freezes the bounded Route A module set, interfaces, evidence, tests, stages, and stop conditions. It does not authorize implementation, validation execution, source access, model/API invocation, audit continuation, reviewer launch, artifact creation, qualification, admission, sealing, or snapshotting.

## 2. Frozen input gate

### 2.1 Route and control inputs

| frozen input | required raw SHA-256 | observed raw SHA-256 | result |
|---|---|---|---|
| execution capability route decision v1 | `139c7ef721403286425f72e1b9c8a576f915c277004ed6d4a91ee178a0f72fcd` | `139c7ef721403286425f72e1b9c8a576f915c277004ed6d4a91ee178a0f72fcd` | PASS |
| reviewer launch/execution capability plan v1 | `5448e4c8501709ce782c871d874bd35bbff5464c1a9531119ad45f0b6135fb3e` | `5448e4c8501709ce782c871d874bd35bbff5464c1a9531119ad45f0b6135fb3e` | PASS |
| control manifest v2 | `46c90cb966504a7af56c88f00da3cb8c2641a82836ca6ddf498a77a7969a5057` | `46c90cb966504a7af56c88f00da3cb8c2641a82836ca6ddf498a77a7969a5057` | PASS |
| reviewer-visible permit projection v1 | `0f6a888a7f100c8277eb03f8aefff4845f62a73ec47cc76750c93610042208d6` | `0f6a888a7f100c8277eb03f8aefff4845f62a73ec47cc76750c93610042208d6` | PASS |
| neutral template v2 | `6f4886d2ef9184181f9885a2a4eec490db57b2783c5bad7cf822b02bea85a901` | `6f4886d2ef9184181f9885a2a4eec490db57b2783c5bad7cf822b02bea85a901` | PASS |

### 2.2 Reviewer-visible projections

```text
candidate_identity_projection_raw=afe279d27d2f4064ad05ce92dbbabee2bfa1b6269638fa6aac3bd16c11353c8e
C0_normative_projection_raw=fe51d5e9e3df609cdeeefbd3b83966ab453a4b116fabd6a846948437e5d85d50
amendment_normative_projection_raw=ca1775bf97b910d9857e179174b32c6c172845d9356a3de660d4d23002ebf5f8
reviewer_visible_projection_gate=PASS
```

### 2.3 Workspace preflight and audit chain

| frozen input | observed raw SHA-256 | result |
|---|---|---|
| workspace inventory v1 | `57673bab5ddee070008e03713721457d81c24d9c2827d38908e130d292be48c3` | PASS |
| environment pre-start attestation v1 | `2219ffb391977092f6b8ec011baf7df41fca4adc84eed8282c3d649608fe1c97` | PASS |
| access-log seed v1 | `b1d17ddd2a94b3914756e1eb8d602946bf9fa696a71b95eef19ae0bb78d78ac3` | PASS |
| workspace preflight report v1 | `f454a5fa0a54d5d99be19011127902f490b040bdfb7d0d8eb942f71d41515b30` | PASS |
| timezone/access-log root-binding correction | `dfaf8c2055438526f1cfd46974dae4b97bfa4f706df94183b3df90f81aae7789` | PASS |

```text
workspace_preflight_effective_status=PASS
effective_timezone=Asia/Singapore
access_log_event_count=8
access_log_chain_head=c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f
next_event_id=0009
access_log_inode=40431027
access_log_mode=0644
access_log_owner=cuihuafang:staff
access_log_append_only_flag=uappnd
```

### 2.4 Invalid correction exclusion

The historical correction v1 file has raw SHA-256:

```text
invalid_correction_v1_raw_sha256=bb8cbd03e080386c1a0b74e744a6075586f9ef201c8ab20d74a712f754d83feb
invalid_correction_v1_raw_identity=PASS
invalid_correction_v1_frozen_input_hash_gate=FAIL
invalid_correction_v1_semantic_authority=INVALID_NOT_EFFECTIVE
invalid_correction_v1_used_as_rule_source=false
```

Only the valid replacement/correction chain may supply protocol rules.

```text
frozen_input_gate=PASS
unique_output_preexisting=false
```

## 3. Hard bounds

```text
maximum_new_or_adapted_modules=8
planned_new_or_adapted_modules=8
maximum_gated_stages=8
planned_gated_stages=8
mainline_existing_files_modified=false
route_C_escalation_allowed=false
historical_result_files_modified=false
```

All eight implementation modules must be new files under `results_v3/min_exec_v1/`. No existing source or result file may be adapted in place.

Any ninth module, ninth stage, existing-file modification, general-purpose broker dependency, or scope expansion produces:

```text
decision=CLOSE_CAND_0006_DUAL_MACHINE_PILOT_AS_EXECUTION_CAPABILITY_BLOCKED
next_route=ROUTE_D_FAIL_CLOSED_PILOT_CLOSURE
```

The following files and domains are explicitly immutable:

```text
run_evidence_constrained_path_tests_v3.py
lightrag/llm/openai.py
controller
taxonomy
KB
registry
questions
triples
paths
all_historical_results
```

The existing one-shot wrapper and persistence primitives are structural references only. They are not Route A transport or persistence authority because the current wrapper does not preserve the complete provider response envelope and does not establish the required opaque secret boundary.

## 4. Bounded architecture

Route A has five trust zones:

1. **Contract zone:** immutable schemas, enums, canonicalization, fixed constants.
2. **Source zone:** exact-source fetch controller; no reviewer access and no provider credential.
3. **API zone:** one-shot transport; the only zone permitted an opaque provider credential capability.
4. **Persistence zone:** append-only audit writer and one-shot artifact freezer; no network.
5. **Supervisor/validation zone:** deterministic orchestration and synthetic no-network verification.

Data flow is one-way:

```text
five_frozen_payloads
  + exact_source_evidence_bundle
  + fixed_blind_reviewer_contract
  + fixed_output_schema
    -> canonical_request_envelope
    -> one_shot_API_transport
    -> provider_response_envelope
    -> reviewer_output_validation
    -> atomic_artifact_freeze
```

Every transition emits a hash-bound event request to the audit writer. The API reviewer has no filesystem, source-network, browser, retrieval, tool, conversation-history, or project-memory capability.

## 5. Frozen module inventory

### 5.1 `blind_route_a_contracts_v1.py`

```text
module_id=BLIND_ROUTE_A_CONTRACTS@v1
single_responsibility=DEFINE_IMMUTABLE_SCHEMAS_ENUMS_CONSTANTS_AND_CANONICALIZATION_RULES
network_permission=NONE
filesystem_permission=NONE
secret_visibility=NONE
```

Inputs:

- primitive values supplied by other modules;
- frozen protocol constants;
- bytes or already parsed objects requiring canonicalization.

Outputs:

- immutable dataclasses/typed records for all Route A interfaces;
- fixed enums and state transitions;
- canonical UTF-8 JSON bytes;
- schema/version identifiers;
- SHA-256 helper results.

Canonicalization rules:

- UTF-8 without BOM;
- strings must already be Unicode NFC or are rejected;
- map keys sorted bytewise by their UTF-8 encoding;
- no duplicate keys, NaN, infinity, or implicit coercion;
- integers remain integers;
- generation decimals are represented as fixed decimal strings;
- JSON separators are comma and colon with no whitespace;
- LF is the only line separator in text contracts.

Failure semantics:

- invalid type, duplicate key, non-NFC string, unsupported number, unknown field, or schema drift raises a closed typed error before any network or file write;
- hash mismatch is terminal.

Prohibited dependencies:

- LightRAG runner/controller;
- provider SDK;
- HTTP/browser/search library;
- environment/configuration loader;
- retrieval/KB modules;
- mutable global state.

### 5.2 `blind_route_a_request_packager_v1.py`

```text
module_id=BLIND_ROUTE_A_REQUEST_PACKAGER@v1
single_responsibility=BUILD_EXACTLY_ONE_CANONICAL_REVIEW_REQUEST_FROM_FROZEN_BYTES
network_permission=NONE
filesystem_permission=NONE_DIRECT_BYTES_ONLY
secret_visibility=NONE
```

Input schema:

```text
BlindRequestPackageInput
  candidate_id
  blind_reviewer_system_contract
  ordered_payloads[5]
    role_id
    filename
    size_bytes
    raw_sha256
    utf8_text
  source_evidence_bundle
  neutral_template_output_schema
  requested_provider_identity
  fixed_generation_parameters
```

Output schema:

```text
CanonicalReviewRequestEnvelope
  schema_id
  candidate_id
  system_contract
  payloads[5]
  source_observation
  output_schema
  provider_request
  request_input_manifest
  canonical_bytes
  canonical_sha256
```

The packager requires exactly five ordered payloads and recomputes size/hash from supplied bytes. It rejects paths, extra attachments, prior results, control-manifest content, history, tools, browser/retrieval flags, and any source data not bound to the exact fetch bundle.

Failure semantics:

- any missing/extra payload, wrong hash, unexpected request field, oversized provider request, or nonempty history/tool set fails before transport;
- no truncation, retry, alternate package, or regeneration.

Prohibited dependencies:

- filesystem traversal;
- provider SDK;
- network clients;
- current conversation/task state;
- project memory;
- template rendering that changes fixed control fields.

### 5.3 `blind_route_a_exact_source_fetch_controller_v1.py`

```text
module_id=BLIND_ROUTE_A_EXACT_SOURCE_FETCH_CONTROLLER@v1
single_responsibility=ENFORCE_TWO_EXACT_SOURCE_LOCATIONS_AND_RETURN_HASHED_SOURCE_BYTES
network_permission=PRODUCTION_ONLY_AFTER_SEPARATE_AUTHORIZATION
filesystem_permission=NONE
secret_visibility=NONE
reviewer_network_permission=NONE
```

Input schema:

```text
ExactSourceFetchCommand
  schema_id
  requested_URL_bytes
  method
  maximum_response_bytes
  execution_authorization_id
  resolver_port
  TLS_HTTP_port
```

Output schema:

```text
SourceEvidenceBundle
  requested_URL
  request_sequence
  DNS_observations
  TLS_observation
  redirect_observations
  final_URL
  status
  content_type
  response_headers_allowlist
  raw_body_bytes
  raw_body_sha256
  byte_count
  strict_UTF8_text
  text_sha256
  controller_module_sha256
```

Allowed URL bytes:

```text
https://doi.org/10.1371/journal.pone.0268114
https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0268114
```

Policy:

- exact byte comparison before parsing;
- HTTPS and port 443 only;
- DOI request permits at most one redirect;
- the only allowed redirect target is the exact PLOS URL bytes;
- the PLOS request permits no redirect;
- DNS is limited to the two exact hosts and every answer is logged and pinned;
- TLS requires hostname/SNI/certificate agreement;
- cookies, cache, JavaScript, authentication, subresources, external links, and automatic decompression ambiguity are disabled;
- no general search, mirror, Crossref, DOAJ, browser, proxy auto-discovery, or environment-derived proxy;
- response over the fixed byte cap fails without truncation.

Failure semantics:

- any URL mismatch, redirect deviation, DNS/TLS failure, disallowed status, invalid encoding, size excess, or logging failure returns a typed blocked result and no alternate request;
- source unavailable consumes no API request and causes Route D.

No-network validation injects synthetic resolver/TLS/HTTP ports and cannot instantiate a real socket.

Prohibited dependencies:

- browser engines;
- search APIs;
- automatic redirect clients;
- environment-trusting HTTP clients;
- cookie jars or caches;
- provider SDK;
- reviewer/model code.

### 5.4 `blind_route_a_api_transport_v1.py`

```text
module_id=BLIND_ROUTE_A_API_TRANSPORT@v1
single_responsibility=SEND_ONE_CANONICAL_TOOL_FREE_REQUEST_AND_PRESERVE_COMPLETE_PROVIDER_RESPONSE_EVIDENCE
network_permission=ONE_PROVIDER_REQUEST_AFTER_SEPARATE_AUTHORIZATION
filesystem_permission=NONE
secret_visibility=OPAQUE_CREDENTIAL_CAPABILITY_ONLY
```

Input schema:

```text
StatelessProviderCall
  canonical_request_envelope
  requested_model_identifier
  required_provider_revision_policy
  fixed_generation_parameters
  opaque_provider_endpoint_capability
  opaque_credential_capability
  audit_event_port
```

The opaque capabilities are non-serializable, non-printable handles supplied by the execution authority. The module may use them for the one transport call but may not inspect, copy, persist, hash, interpolate into errors, or expose their values.

Output schema:

```text
ProviderResponseEnvelope
  request_envelope_sha256
  transport_module_sha256
  requested_model_identifier
  provider_returned_model
  provider_returned_deployment
  provider_returned_revision
  provider_request_id
  provider_response_id
  HTTP_status
  response_headers_allowlist
  raw_response_body_bytes
  raw_response_body_sha256
  parsed_content
  canonical_response_bytes
  canonical_response_sha256
  generation_parameters
  invocation_count
```

Fixed transport contract:

```text
history_messages=[]
tools=[]
retrieval=false
browser=false
filesystem=false
stream=false
response_count=1
retry_count=0
regeneration=false
```

The module must reject any provider behavior that adds tools, streaming, multiple choices, retry, or a second invocation. It must preserve the complete raw response body and an allowlisted metadata projection before extracting reviewer content.

Provider identity is valid only if requested identifier, returned model, deployment/revision evidence, request/response IDs, transport hash, and generation parameters all bind to the same call. A mutable alias is never promoted to an immutable revision.

Failure semantics:

- missing or mutable-only deployment/revision evidence causes `route_A_status=BLOCKED` and `next_decision=ROUTE_D`;
- timeout, malformed response, second call, missing ID, metadata drift, or secret-leak scan failure consumes the single attempt and never retries.

Prohibited dependencies:

- `lightrag/llm/openai.py` as transport authority;
- environment or dotenv readers;
- cache/retry middleware;
- generic tool-calling agents;
- filesystem access;
- source-fetch logic;
- logging of raw capability handles.

### 5.5 `blind_route_a_audit_append_writer_v1.py`

```text
module_id=BLIND_ROUTE_A_AUDIT_APPEND_WRITER@v1
single_responsibility=APPEND_HASH_CHAIN_EVENTS_TO_THE_ACTUAL_UAPPND_LOG_WITHOUT_REWRITING_HISTORY
network_permission=NONE
filesystem_permission=EXACT_ROOTED_ACCESS_LOG_APPEND_ONLY
secret_visibility=NONE
```

Input schema:

```text
AuditAppendCommand
  event_id
  timestamp
  timezone
  actor_id
  action
  object_id
  decision
  result
  evidence_sha256
  expected_prev_event_sha256
  expected_log_identity
```

Output schema:

```text
AuditAppendReceipt
  event_id
  prev_event_sha256
  event_sha256
  bytes_appended
  file_inode
  file_size_after
  flags_after
  fsync_complete
  full_chain_recalculation
```

Required actual-root gate:

```text
starting_event_id=0009
starting_prev_event_sha256=c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f
required_inode=40431027
required_owner=501:20
required_mode=0644
required_link_count=1
required_flag=uappnd
open_flags=O_WRONLY|O_APPEND|O_NOFOLLOW
```

The writer acquires an exclusive advisory lock, verifies identity with `lstat/fstat`, appends only at EOF, `fsync`s, reopens read-only through a verification descriptor, and recomputes Events 0001 through the new head.

Failure semantics:

- any inode/owner/mode/link/flag drift, partial write, chain mismatch, lock failure, or `fsync` failure blocks Route A;
- the writer never clears flags, copies the seed, replaces the file, truncates, renames, unlinks, or begins another chain.

Prohibited dependencies:

- network/provider modules;
- general project traversal;
- shell `chflags`;
- overwrite/replace helpers;
- alternate audit paths;
- secret-bearing objects.

### 5.6 `blind_route_a_artifact_freezer_v1.py`

```text
module_id=BLIND_ROUTE_A_ARTIFACT_FREEZER@v1
single_responsibility=VALIDATE_ONE_REVIEWER_OUTPUT_AND_ATOMICALLY_FREEZE_ONE_ARTIFACT
network_permission=NONE
filesystem_permission=EXACT_REVIEW_OUTPUT_DIRECTORY_ONLY
secret_visibility=NONE
```

Input schema:

```text
ArtifactFreezeCommand
  provider_response_envelope
  neutral_template_v2_bytes
  fixed_output_schema
  output_directory_descriptor
  fixed_final_filename
  expected_submission_count=1
```

Output schema:

```text
ArtifactFreezeReceipt
  submission_count
  temporary_inode
  final_inode
  canonical_sha256
  raw_sha256
  normalized_sha256
  final_size
  final_mode
  rename_complete
  file_fsync_complete
  directory_fsync_complete
  post_freeze_hash_gate
```

Procedure:

1. require exactly one provider response and an empty output directory;
2. validate the neutral-template fixed fields and allowed reviewer-fill fields;
3. reject anchor comparison, qualification, admission, seal, or lifecycle conclusions;
4. create one same-directory temp file with `O_CREAT|O_EXCL|O_NOFOLLOW`, mode `0600`;
5. write complete bytes, compute canonical/raw/normalized hashes, and `fsync`;
6. set the temp file to `0444`;
7. atomically rename within the same directory to the fixed final name;
8. `fsync` the directory;
9. reopen final bytes read-only, verify the same inode and hashes, and close all write handles.

Failure semantics:

- duplicate submission, temp race, malformed output, wrong directory, hash mismatch, rename failure, `fsync` failure, or post-freeze mutation invalidates the artifact;
- no retry, regeneration, repair, cross-directory move, or alternate filename.

Prohibited dependencies:

- network/provider clients;
- editors or template engines that rewrite fixed fields;
- cross-filesystem publication;
- overwrite/replace-on-existing behavior;
- secret-bearing objects.

### 5.7 `blind_route_a_supervisor_v1.py`

```text
module_id=BLIND_ROUTE_A_SUPERVISOR@v1
single_responsibility=ENFORCE_THE_ROUTE_A_STATE_MACHINE_AND_EXACTLY_ONCE_ORDER
network_permission=NONE_DIRECT_BROKER_PORTS_ONLY
filesystem_permission=NONE_DIRECT_CAPABILITY_PORTS_ONLY
secret_visibility=NONE
```

Input schema:

```text
RouteAExecutionAuthorization
  authorization_id
  frozen_hash_manifest
  module_hash_manifest[7]
  validator_evidence_hash
  request_packaging_port
  source_fetch_port
  API_transport_port
  audit_port
  freezer_port
```

Output schema:

```text
RouteAExecutionReceipt
  state_transitions
  request_count
  source_fetch_count
  provider_call_count
  submission_count
  audit_chain_head
  artifact_freeze_receipt
  route_A_status
  next_decision
```

The supervisor implements a closed state machine:

```text
PRESTART
-> PAYLOAD_VERIFIED
-> SOURCE_FETCHED
-> REQUEST_PACKAGED
-> API_CALLED_ONCE
-> PROVIDER_IDENTITY_VERIFIED
-> OUTPUT_VALIDATED
-> ARTIFACT_FROZEN
-> CLOSED
```

Every transition requires a successful audit append. No state can be skipped, repeated, or reversed. Any failure moves to `FAILED_CLOSED`, disables further calls, and selects Route D without automatic cleanup or retry.

Prohibited dependencies:

- current Codex task/context;
- direct provider SDK;
- direct sockets;
- filesystem traversal;
- LightRAG runner/controller/retrieval;
- dynamic plugin loading;
- environment/configuration readers.

### 5.8 `validate_blind_route_a_no_network_v1.py`

```text
module_id=BLIND_ROUTE_A_NO_NETWORK_VALIDATOR@v1
single_responsibility=RUN_EXACTLY_ONCE_SYNTHETIC_NO_NETWORK_CONTRACT_VALIDATION
network_permission=DENY_AND_SOCKET_CREATION_GUARDED
filesystem_permission=DISPOSABLE_TEST_ROOT_ONLY
secret_visibility=SYNTHETIC_CANARIES_ONLY
```

Input schema:

```text
NoNetworkValidationInvocation
  expected_module_hash_manifest[7]
  expected_frozen_input_hash_manifest
  exact_case_manifest
  disposable_test_root
  synthetic_fixture_seed
```

Output schema:

```text
NoNetworkValidationReport
  validator_module_sha256
  tested_module_hashes
  case_count
  pass_count
  fail_count
  network_operation_count
  provider_call_count
  first_failure
  deterministic_report_sha256
```

The validator embeds or deterministically generates all synthetic DNS/TLS/redirect/provider fixtures inside its disposable test root at runtime. It creates no repository fixture files. A socket/network guard fails the run before any real network operation.

Secret checks use synthetic canary values and interface-name inspection only. The validator must never read the parent environment, `.env`, provider configuration, browser state, or real credential values.

Failure semantics:

- the validator is single-run and no-retry;
- any network syscall, module hash drift, incomplete case manifest, nondeterministic output, or synthetic-canary leak fails the stage and selects Route D.

Prohibited dependencies:

- real provider client;
- real DNS/TLS/HTTP;
- browser/search;
- environment/configuration readers;
- existing project validators as authority;
- network mocks that fall through to real sockets.

## 6. Cross-module interface and dependency policy

Allowed dependency direction:

```text
contracts
  <- request_packager
  <- exact_source_fetch_controller
  <- API_transport
  <- audit_append_writer
  <- artifact_freezer
  <- supervisor
  <- no_network_validator
```

The six worker modules may depend on `contracts`; the supervisor may depend only on contracts and explicit protocol interfaces; the validator may import all seven production modules. No production module may import the validator.

Cycles, dynamic imports, monkeypatching production code, runtime source modification, hidden global clients, or module-level network/file actions are prohibited.

Each module must expose:

```text
MODULE_ID
SCHEMA_VERSION
source_raw_sha256_out_of_band
public_input_type
public_output_type
typed_failure_enums
```

The completion review freezes all eight source hashes. Any later source change invalidates every prior static review and no-network result.

## 7. Stateless reviewer request contract

Exactly one canonical request is permitted:

```text
history_messages=[]
tools=[]
retrieval=false
browser=false
filesystem=false
stream=false
response_count=1
retry_count=0
regeneration=false
```

The request envelope contains only:

1. blind reviewer system contract;
2. five frozen reviewer-visible payloads;
3. source bytes/text and metadata from the exact-source controller;
4. fixed output schema derived from neutral template v2;
5. requested model identifier and fixed generation parameters.

It must not contain:

- control manifest;
- prior review or comparison;
- project path or project memory;
- current conversation;
- browser/cache/cookie state;
- provider configuration or credential;
- qualification/admission instructions;
- arbitrary tools or URLs.

Required request identities:

```text
request_payload_manifest_sha256
source_bundle_raw_sha256
source_bundle_canonical_sha256
output_schema_sha256
system_contract_sha256
generation_parameters_sha256
complete_request_envelope_canonical_sha256
transport_module_sha256
```

The complete response identities are:

```text
provider_raw_response_body_sha256
provider_metadata_canonical_sha256
reviewer_content_raw_sha256
complete_response_envelope_canonical_sha256
```

Request or response bytes must never be reconstructed from logs after the fact. Hashes are computed from the exact bytes at each boundary.

## 8. Provider identity gate

Provider identity requires simultaneous agreement among:

```text
requested_model_identifier
provider_returned_model
provider_returned_deployment
provider_returned_revision
provider_request_id
provider_response_id
transport_module_sha256
generation_parameters_sha256
complete_request_envelope_canonical_sha256
```

The provider-returned deployment/revision must be an independently auditable immutable identifier. Equality between the requested alias and returned model string is insufficient.

Allowed outcomes:

```text
provider_identity_gate=PASS
```

or:

```text
provider_identity_gate=FAIL
route_A_status=BLOCKED
next_decision=ROUTE_D
```

Missing metadata, mutable-only aliasing, request/response ID absence, or transport hash drift consumes the single request. There is no second provider call to obtain better metadata.

## 9. Exact-source fetch policy

The controller is the only component permitted official-source network access after separate authorization. The API reviewer receives returned bytes but no URL-opening capability.

For every proposed request or redirect, the controller must emit audit-ready evidence for:

```text
requested_URL_bytes
allow_or_block_decision
DNS_query_name
DNS_answer_set
selected_IP
TLS_version
TLS_SNI
certificate_hostname_result
HTTP_status
redirect_Location_bytes
final_URL_bytes
content_type
body_byte_count
raw_body_sha256
```

No source request may begin unless the audit writer has first appended the proposal and allow decision. No redirect may be followed unless its exact target decision is appended.

Synthetic tests represent DNS, TLS, status, redirect, and body behavior as deterministic fixture objects. Production socket constructors are replaced by an injected port during no-network validation; a real socket attempt is a test failure.

## 10. Secret boundary

Only `blind_route_a_api_transport_v1.py` may receive opaque endpoint and credential capabilities.

```text
request_package_contains_provider_secret=false
source_bundle_contains_provider_secret=false
audit_log_contains_provider_secret=false
exception_contains_provider_secret=false
artifact_contains_provider_secret=false
reviewer_can_access_provider_secret=false
validator_reads_real_provider_secret=false
```

Enforcement requirements:

1. opaque capability types have no string conversion, serialization, equality-to-string, or debug representation;
2. transport errors are converted to a fixed allowlisted error schema;
3. provider headers are projected through an explicit allowlist;
4. raw exceptions and client objects never cross the transport boundary;
5. synthetic canary values must not appear in request, response projection, audit event, exception, report, or artifact bytes;
6. validation inspects interface names and synthetic objects without reading real values;
7. no module loads environment or configuration files.

If the independent static review cannot prove the boundary, or a synthetic canary appears anywhere:

```text
route_A_status=BLOCKED
next_decision=ROUTE_D
```

## 11. Audit continuation contract

The production writer continues the actual rooted log only. Event 0009 is not written until Stage 8 grants separate execution authorization.

Minimum production event order:

```text
0009 EXECUTION_AUTHORIZATION
0010 MODULE_IDENTITY_GATE
0011 PAYLOAD_HASH_GATE
0012 AUDIT_WRITER_ACTIVATION
0013 EXACT_SOURCE_POLICY_ACTIVATION
0014 SOURCE_REQUEST_PROPOSED
0015 SOURCE_REQUEST_DECISION
...  dynamic DNS/TLS/redirect/response events
...  REQUEST_PACKAGE_FREEZE
...  API_CALL_PROPOSED
...  API_CALL_STARTED
...  API_RESPONSE_RECEIVED
...  PROVIDER_IDENTITY_GATE
...  REVIEWER_OUTPUT_VALIDATION
...  ARTIFACT_TEMP_WRITE
...  ARTIFACT_HASH_GATE
...  ARTIFACT_FREEZE
...  NETWORK_DISABLE
...  EXECUTION_CLOSURE
```

Every event uses the prior event hash and the existing chain rule. Event IDs are allocated by the single writer. An event is not considered committed until append, `fsync`, identity recheck, and full-chain recomputation pass.

The no-network validator may test the writer only against a sacrificial file created inside its disposable root, on the same filesystem, with a synthetic chain and `uappnd`. It must never open or append the actual access log.

## 12. Artifact freeze contract

```text
review_count=1
submission_count=1
automatic_retry=false
automatic_regeneration=false
alternate_model_fallback=false
alternate_source_fallback=false
```

Reviewer output is valid only if:

- it parses against the fixed neutral-template-derived schema;
- fixed control fields match exactly;
- only source-observation fields are populated;
- it contains no anchor comparison, qualification, admission, seal, or lifecycle conclusion;
- its canonical/raw/normalized hashes are computed before and after freeze;
- the final file is atomically published within the same directory and is mode `0444`;
- the post-freeze inode, size, and hashes match the freeze receipt.

A malformed response, second response, duplicate submission, failed rename, or post-freeze mutation invalidates the single attempt and selects Route D.

## 13. No-network validation matrix

All cases run with synthetic fixtures and a network syscall guard. This plan does not execute them.

| case ID | case | expected result |
|---|---|---|
| NW-001 | canonical request stable under repeated construction | identical canonical bytes/hash |
| NW-002 | payload ordering changed | reject before transport |
| NW-003 | payload hash or size changed | reject before transport |
| NW-004 | history is nonempty | reject |
| NW-005 | tools list is nonempty | reject |
| NW-006 | retrieval/browser/filesystem flag enabled | reject |
| NW-007 | second provider call requested | reject; invocation count remains one |
| NW-008 | provider returns multiple choices | reject |
| NW-009 | allowed DOI URL exact bytes | synthetic allow |
| NW-010 | allowed PLOS URL exact bytes | synthetic allow |
| NW-011 | one exact DOI-to-PLOS redirect | synthetic allow and final URL match |
| NW-012 | second redirect | block |
| NW-013 | alternate host/path/query/encoding/port | block |
| NW-014 | external subresource or link | block |
| NW-015 | DNS answer changes after pin | block |
| NW-016 | TLS hostname/SNI mismatch | block |
| NW-017 | source unavailable/status disallowed | fail closed; no API call |
| NW-018 | response exceeds byte cap | fail without truncation |
| NW-019 | mutable model alias only | provider identity FAIL; Route D |
| NW-020 | provider deployment/revision missing | provider identity FAIL; Route D |
| NW-021 | provider request/response ID missing | provider identity FAIL; Route D |
| NW-022 | request-envelope hash drift | reject |
| NW-023 | raw/canonical response hash mismatch | reject |
| NW-024 | synthetic secret canary in transport error | leak scan FAIL; Route D |
| NW-025 | synthetic secret canary in metadata header | allowlist removes it; absence asserted |
| NW-026 | validator attempts to inspect parent environment | validator self-fails |
| NW-027 | sacrificial `uappnd` file with exact append flags | append and full-chain recomputation PASS |
| NW-028 | sacrificial log wrong inode | reject |
| NW-029 | sacrificial log wrong link count | reject |
| NW-030 | sacrificial log wrong mode/owner/flag | reject |
| NW-031 | append writer partial write or `fsync` fault | fail closed; no alternate log |
| NW-032 | atomic freeze normal path | one final file, hashes match, mode `0444` |
| NW-033 | temp-name race | `O_EXCL` rejection |
| NW-034 | duplicate submission/final already exists | reject; no overwrite |
| NW-035 | cross-directory or cross-filesystem target | reject |
| NW-036 | malformed reviewer output | reject; no final artifact |
| NW-037 | fixed template control field changed | reject |
| NW-038 | prohibited qualification/admission content | reject |
| NW-039 | post-freeze byte mutation | artifact invalid |
| NW-040 | provider timeout/exception | single failure; no retry |
| NW-041 | source failure followed by API-call attempt | supervisor rejects transition |
| NW-042 | any real socket operation | validator FAIL |
| NW-043 | module source hash drift | validator refuses to run |
| NW-044 | nondeterministic validation report | completion gate FAIL |

The exact case manifest is frozen at 44 cases. Removing, merging, skipping, or marking a case not applicable requires Route D; adding a ninth code module is not permitted.

## 14. Required evidence artifacts

Later gated stages may create control-plane review and validation reports only under separately authorized exact filenames. They are not code modules and may not modify historical results.

Required evidence classes:

```text
architecture_plan_independent_review
eight_module_inventory_and_hash_manifest
static_source_and_diff_review
validator_source_static_review
exact_44_case_no_network_report
network_syscall_guard_report
secret_canary_nonleak_report
uappnd_sacrificial_append_report
atomic_freeze_synthetic_report
route_A_completion_review
execution_authorization_decision
```

Every report must bind all eight module hashes, frozen input hashes, validator case-manifest hash, environment identity, start/end status, and Route D fallback semantics.

## 15. Eight gated stages

### Stage 1 — Architecture plan review

Independent review of this file only.

Pass conditions:

- all frozen hashes match;
- exactly eight modules and eight stages;
- no mainline modification;
- contracts cover provider identity, exact URL, secret boundary, audit, and freeze.

Failure action: Route D.

### Stage 2 — Bounded implementation

Create modules 1–7 only, as new files with no existing-file modifications.

Pass conditions:

- seven production modules exactly;
- no extra helper module, fixture file, generated source, or mainline edit;
- imports comply with the dependency graph;
- no network/API/test execution.

Failure action: Route D.

### Stage 3 — Static source/diff review

Review the seven modules without executing them.

Pass conditions:

- single responsibility and interface match;
- no forbidden dependency or environment/configuration read;
- exactly-once, provider-identity, secret, append, and freeze semantics present;
- source hashes frozen.

Failure action: Route D.

### Stage 4 — No-network validator implementation

Create module 8 only.

Pass conditions:

- exact 44-case manifest;
- synthetic fixtures generated at runtime;
- hard network syscall guard;
- no real secret/environment access;
- no repository fixture files.

Failure action: Route D.

### Stage 5 — Validator static review

Independent static review of module 8.

Pass conditions:

- every case has an expected assertion;
- no fall-through network path;
- no test can mutate actual workspace/log/results;
- validator hash frozen.

Failure action: Route D.

### Stage 6 — Exactly-once no-network validation

Execute the frozen validator exactly once under a no-network sandbox.

Pass conditions:

```text
case_count=44
pass_count=44
fail_count=0
network_operation_count=0
provider_call_count=0
validator_run_count=1
```

No rerun, selective case execution, or report replacement is allowed.

Failure action: Route D.

### Stage 7 — Completion review

Review all implementation and validation evidence.

Pass conditions:

- eight module hashes unchanged;
- all Stage 1–6 evidence complete;
- hard bounds preserved;
- unresolved capability count is zero except production-only provider/source observations that are designed to fail closed during the single authorized execution.

Failure action: Route D.

### Stage 8 — Execution authorization decision

Project lead decides whether to authorize one source-fetch/API-review execution.

Required decision inputs:

- completion review PASS;
- exact production module hashes;
- separate network authorization;
- separate one-request API authorization;
- actual access-log identity/flag/head recheck;
- confirmation that mutable/missing provider revision causes Route D after the single call;
- no qualification/admission authority.

If authorization is absent or conditional evidence is incomplete, Route D.

## 16. Stop conditions and Route D transition

Immediate Route D triggers:

```text
module_count_exceeds_8
stage_count_exceeds_8
existing_mainline_file_modified
historical_result_modified
route_C_component_required
general_browser_or_search_required
unbounded_proxy_required
real_network_used_during_validation
real_secret_read_during_validation
opaque_secret_boundary_unprovable
mutable_or_missing_provider_revision
request_count_not_equal_to_1
retry_or_regeneration_detected
exact_URL_policy_failure
actual_uappnd_append_capability_failure
atomic_freeze_capability_failure
post_freeze_hash_failure
validator_case_count_not_equal_to_44
any_gated_stage_failure
```

Transition:

```text
route_A_status=BLOCKED
decision=CLOSE_CAND_0006_DUAL_MACHINE_PILOT_AS_EXECUTION_CAPABILITY_BLOCKED
next_decision=ROUTE_D
CAND_0006=SOURCE_PENDING_C
qualification_created=false
admission_created=false
```

There is no Route C escalation, no current-Codex reviewer fallback, no alternate provider/model/source, and no automatic retry.

## 17. State unchanged and prohibited actions

```text
execution_capability_status=BLOCKED_NOT_EXECUTABLE
CAND_0006=SOURCE_PENDING_C
workspace_modified=false
payload_modified=false
access_log_seed_modified=false
access_log_event_count=8
access_log_chain_head=c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f
next_event_id=0009
network_enabled=false
source_access_attempt_count=0
model_or_API_called=false
reviewer_started=false
reviewer_artifact_created=false
qualification_created=false
admission_created=false
seal_created=false
snapshot_created=false
```

This plan does not permit code/test/fixture/broker/sandbox/writer/launcher creation, model/API invocation, source or web access, access-log append, reviewer launch, reviewer artifact creation, qualification, admission, seal, snapshot, or registry/KB/question/triple/path/data changes. It does not permit reading `.env`, provider credentials, endpoint configuration, cookies, browser state, or secrets.

## 18. File changes, identity, and readiness

```text
created_file=results_v3/min_exec_v1/min_exec_v1_stage_C1_C_CAND_0006_route_A_stateless_API_reviewer_bounded_architecture_and_implementation_plan_v1.md
other_created_file_count=0
existing_file_modified_count=0
plan_raw_sha256=reported_out_of_band_after_final_write
readiness=ready_for_independent_LightRAG_stage_C1_C_CAND_0006_route_A_stateless_API_reviewer_bounded_architecture_and_implementation_plan_v1_review_only
```

Stop condition reached.
