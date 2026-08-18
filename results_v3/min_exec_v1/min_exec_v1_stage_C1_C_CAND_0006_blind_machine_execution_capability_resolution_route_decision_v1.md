# C1A_CAND_0006 Blind Machine Execution Capability Resolution Route Decision v1

## 1. Stage, scope, and hard stop

```text
stage=LightRAG_stage_C1_C_CAND_0006_blind_machine_execution_capability_resolution_route_decision_v1_only
candidate_id=C1A_CAND_0006
decision_id=DMSV_C1A_CAND_0006_EXECUTION_CAPABILITY_RESOLUTION_ROUTE_DECISION@v1
scope=ROUTE_COMPARISON_AND_DECISION_ONLY
code_written_or_modified=false
broker_created=false
reviewer_started=false
model_or_API_called=false
network_enabled=false
source_access_attempt_count=0
access_log_appended=false
reviewer_artifact_created=false
```

This stage selects a capability-resolution route. It does not implement or authorize that route and does not change CAND_0006 lifecycle state.

## 2. Frozen input gate

### 2.1 Current capability and pre-review chain

| input | observed raw SHA-256 | result |
|---|---|---|
| reviewer launch and execution capability plan v1 | `5448e4c8501709ce782c871d874bd35bbff5464c1a9531119ad45f0b6135fb3e` | PASS |
| pre-review input manifest v2 | `46c90cb966504a7af56c88f00da3cb8c2641a82836ca6ddf498a77a7969a5057` | PASS |
| reviewer-visible permit projection v1 | `0f6a888a7f100c8277eb03f8aefff4845f62a73ec47cc76750c93610042208d6` | PASS |
| neutral template v2 | `6f4886d2ef9184181f9885a2a4eec490db57b2783c5bad7cf822b02bea85a901` | PASS |
| workspace inventory v1 | `57673bab5ddee070008e03713721457d81c24d9c2827d38908e130d292be48c3` | PASS |
| environment pre-start attestation v1 | `2219ffb391977092f6b8ec011baf7df41fca4adc84eed8282c3d649608fe1c97` | PASS |
| access-log seed v1 | `b1d17ddd2a94b3914756e1eb8d602946bf9fa696a71b95eef19ae0bb78d78ac3` | PASS |
| workspace preflight report v1 | `f454a5fa0a54d5d99be19011127902f490b040bdfb7d0d8eb942f71d41515b30` | PASS |
| timezone/access-log root-binding correction | `dfaf8c2055438526f1cfd46974dae4b97bfa4f706df94183b3df90f81aae7789` | PASS |

```text
base_execution_capability_status=BLOCKED_NOT_EXECUTABLE
access_log_chain_head=c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f
next_event_id=0009
effective_timezone=Asia/Singapore
```

### 2.2 Reviewer-visible projections

```text
candidate_identity_projection_raw=afe279d27d2f4064ad05ce92dbbabee2bfa1b6269638fa6aac3bd16c11353c8e
C0_normative_projection_raw=fe51d5e9e3df609cdeeefbd3b83966ab453a4b116fabd6a846948437e5d85d50
amendment_normative_projection_raw=ca1775bf97b910d9857e179174b32c6c172845d9356a3de660d4d23002ebf5f8
reviewer_visible_projection_gate=PASS
```

### 2.3 Rereview and formal amendment chain

| input | observed raw SHA-256 | result |
|---|---|---|
| blind exact-source rereview plan v1 | `9a0b978f61a3ebffc6d6ae796143020f7ce316ba0987d9349e2eb06a4889a1fb` | PASS |
| rereview plan amendment/projection correction | `f2e5da37d42c1f3d7c7259ea347f12f4d3f919cc6241d657fda3c4e3b033a2f0` | PASS |
| formal C0 amendment v1 | `fe665809ed13437301d3a33175ead5e3e0baa1468131fbcf86ecf8b599e14e8b` | PASS |
| formal C0 amendment authorization-timezone correction | `32cbb66925ebcaf6b1bc77f54871990ad43af597da22adc21a7db72f6716c978` | PASS |
| amendment drafting plan v1 | `86b78a83574721f61600dc06f1e23a35f4bd8c5c2ca764573739e2a0678c6c89` | PASS |
| drafting-plan correction v1 | `bb8cbd03e080386c1a0b74e744a6075586f9ef201c8ab20d74a712f754d83feb` | PASS |
| drafting-plan replacement correction v2 | `0c92d3afdbad764c6521bad9156c0ec90926a9abe401dcf3829cdac46269e96a` | PASS |
| v1 integrity-provenance correction | `3fa2cc3f54e498073f137a00816e1a59361f78aff4661fc9256e8ddfc00f9c0b` | PASS |

The formal amendment chain preserves:

```text
CAND_0006=SOURCE_PENDING_C
current_chains_eligible_for_DUAL_MACHINE_QUALIFICATION=false
ready_for_admission=false
```

The formal amendment review status is not treated as execution authority. All route decisions remain pre-execution and fail-closed.

```text
frozen_input_gate=PASS
unique_output_preexisting=false
```

## 3. Confirmed capability baseline

### 3.1 Pre-start controls

The frozen package confirms five payload files, a main-project read-denial profile, pre-start network denial, an eight-event audit seed, and an actual `uappnd` root binding. Those controls establish a valid pre-start package, not an executable reviewer.

```text
five_payload_prestart_control=PASS
sandbox_filesystem_prestart_control=PASS
sandbox_network_prestart_control=PASS
access_log_root_binding=PASS
fresh_reviewer_context=NOT_PROVEN
exact_URL_network_enforcement=NOT_IMPLEMENTED
audit_append_writer=NOT_TESTED
atomic_reviewer_output_freeze=NOT_TESTED
```

### 3.2 Existing stateless API invocation structure

Read-only code inspection confirms an existing OpenAI-compatible one-shot completion path with these properties:

```text
existing_one_shot_entry=openai_complete_rc_uncached_no_retry
cache_path=false
provider_retry_count=0
history_messages_can_be_empty=true
stream=false
response_count=1
second_invocation_guard_present=true
model_name_explicitly_bound=true
generation_parameters_explicitly_bound=true
request_fingerprint_present=true
wrapper_source_hash_bound=true
```

The existing call site constructs an empty history list, hashes prompt/system/history and generation parameters, hashes the wrapper source, and rejects a second provider invocation. This is direct evidence that exactly one client-side request can be constructed without current conversation history.

Existing persistence primitives also demonstrate canonical serialization, SHA-256 binding, `O_EXCL`, `O_NOFOLLOW`, no-replace publication, file `fsync`, and directory `fsync`. They are evidence of reusable implementation patterns, not proof that the blind-review audit and freeze contracts are already implemented.

Unproven API-route properties are:

```text
immutable_provider_model_revision=NOT_PROVEN
complete_blind_review_request_envelope_hash=NOT_IMPLEMENTED
complete_provider_response_envelope_hash=NOT_IMPLEMENTED
exact_source_fetch_controller=NOT_IMPLEMENTED
reviewer_specific_audit_append=NOT_IMPLEMENTED
reviewer_specific_atomic_freeze=NOT_IMPLEMENTED
opaque_credential_boundary=NOT_PROVEN
```

No provider configuration or secret value was read for this decision.

## 4. Unresolved blockers

The following blockers apply before any route can execute:

1. A reviewer identity must be fresh and independently auditable.
2. The two official source locations require a technical exact-URL fetch controller; reviewer instructions alone are insufficient.
3. The actual `uappnd` seed must be continued in place with a tested append-only writer.
4. Reviewer output requires one-shot, same-directory atomic freeze and post-freeze hash verification.
5. The reviewer must not receive project files, current conversation, memory, prior results, browser state, or credentials.
6. A remote API route must bind an immutable provider revision or fail closed if only a mutable alias is available.
7. Every route requires separate execution authorization after implementation and independent review.

## 5. Route A — Stateless API reviewer

### 5.1 Confirmed feasibility

The existing uncached/no-retry wrapper and guarded call site provide a bounded base for exactly one request:

```text
exactly_one_history_free_request=SUPPORTED_BY_EXISTING_STRUCTURE
explicit_model_name_binding=SUPPORTED
immutable_model_version_binding=NOT_YET_PROVEN
five_payload_plus_brokered_source_bytes=SUPPORTED_BY_REQUEST_SHAPE_NOT_YET_PACKAGED
request_input_hashing=PARTIALLY_SUPPORTED
output_hashing=IMPLEMENTABLE_FROM_EXISTING_PRIMITIVES
reviewer_direct_local_filesystem=false
reviewer_direct_source_network=false
```

The remote reviewer would receive one canonical request containing only:

1. the blind reviewer system contract;
2. the five frozen reviewer-visible payloads;
3. source bytes and metadata returned by the exact-URL fetch controller;
4. a fixed response schema derived from neutral template v2.

No retrieval tool, browser, filesystem tool, source-fetch tool, conversation history, project memory, or retry capability would be attached to the model request.

### 5.2 Required additions

Route A still requires:

- a canonical blind-review request packager;
- a narrowly scoped exact-URL fetch controller;
- a wrapper around the existing one-shot API call that records the immutable model/deployment identity;
- a request/response evidence binder;
- an in-place `uappnd` audit appender;
- a one-shot output validator/freezer;
- a small supervisor that enforces ordering and fail-closed gates.

The API caller is the only component allowed to hold an opaque provider authorization capability. The request packager, reviewer payload, audit log, and artifact must never contain that value. Error serialization must be independently checked for accidental disclosure.

### 5.3 Risks and boundedness

| risk | disposition |
|---|---|
| mutable model alias | require immutable provider deployment/revision evidence or abort Route A |
| provider-side hidden history or tools | require a plain tool-free stateless completion endpoint and retain the complete request hash |
| provider credential exposure | isolate API transport; reviewer receives request content only |
| source network overreach | reviewer has no network; audited fetch controller accepts only the two exact locations |
| retry or duplicate review | reuse invocation-count guard; request count must equal one |
| incomplete provider metadata | fail closed; do not infer version |
| audit/freeze mismatch | execution remains blocked until exact production implementations pass |

Estimated bounded workload:

```text
new_or_adapted_implementation_modules=6_to_8
test_and_evidence_files=8_to_12
gated_stages=6_to_8
API_required=true
external_reviewer_platform_required=false
new_runtime_dependency_preferred=false
mainline_diversion_risk=MEDIUM
```

Route A is feasible only under a hard cap. If it exceeds eight implementation modules, eight gated stages, requires a general-purpose browser/proxy platform, or cannot bind an immutable model revision, it terminates into Route D rather than expanding into Route C.

## 6. Route B — External independent reviewer platform

No currently inspected artifact proves an external platform with all of these properties:

```text
fresh_context_attestation=UNKNOWN
no_current_conversation=UNKNOWN
no_project_memory=UNKNOWN
no_prior_results=UNKNOWN
input_allowlist_enforcement=UNKNOWN
exact_URL_network_enforcement=UNKNOWN
output_freeze_evidence=UNKNOWN
complete_audit_export=UNKNOWN
```

Creating a nominally separate task does not by itself prove the absence of inherited context, platform memory, hidden tools, browser state, or provider-side retries. The current macOS filesystem sandbox also cannot govern remote platform tools.

Estimated workload cannot be bounded until a concrete platform publishes and demonstrates the required controls:

```text
local_integration_files=3_to_6_if_platform_proven
evidence_and_review_files=6_to_10
gated_stages=5_to_7
API_required=PLATFORM_DEPENDENT
external_reviewer_platform_required=true
new_dependency_or_service_required=true
mainline_diversion_risk=MEDIUM_HIGH
route_status=NOT_SELECTABLE_ON_CURRENT_EVIDENCE
```

Only proved platform features may be credited. No such proof is present, so Route B is not recommended.

## 7. Route C — Local custom broker stack

Route C would implement the full architecture from the launch plan:

- exact-URL network broker;
- append-only audit writer;
- payload read broker;
- reviewer launcher and fresh-context attestation;
- environment/secret denial;
- one-shot output broker and atomic freezer;
- lifecycle supervisor;
- policy compiler and evidence collector.

In principle this route can provide strong local control, but the current machine has no confirmed container/VM runtime and no exact-URL proxy. A macOS sandbox and packet filter alone cannot enforce the complete HTTPS host/path/redirect/subresource policy.

Estimated workload:

```text
new_implementation_modules=10_to_16
test_and_evidence_files=14_to_22
gated_stages=9_to_13
API_required=POSSIBLY
external_platform_required=false
new_dependencies_required=true
mainline_diversion_risk=HIGH
route_status=TECHNICALLY_POSSIBLE_BUT_NOT_BOUNDED_FOR_THIS_PILOT
```

This route would turn a single source-verification pilot into a security-broker engineering subproject. It is disproportionate to the LightRAG experiment mainline and is not recommended.

## 8. Route D — Fail-closed pilot closure

Route D performs no reviewer execution and preserves:

```text
CAND_0006=SOURCE_PENDING_C
qualification_created=false
admission_created=false
reviewer_artifact_created=false
pilot_result=ENVIRONMENT_EXECUTION_CAPABILITY_BLOCKED
```

It records the negative capability outcome, closes this dual-machine pilot branch, and returns effort to Stage C source discovery, dataset extension, or other experiment-mainline work.

Estimated workload:

```text
implementation_modules=0
control_and_closure_files=1_to_3
gated_stages=2_to_3
API_required=false
external_platform_required=false
new_dependency_required=false
mainline_diversion_risk=LOW
route_status=IMMEDIATELY_SAFE_AND_AUDITABLE
```

Route D is the mandatory fallback if Route A cannot satisfy its hard bounds. It is preferable to silently weakening any protocol gate or defaulting to a local custom stack.

## 9. Comparative matrix

Scores describe current evidence and bounded resolution potential, not already completed capability.

| decision criterion | Route A: stateless API | Route B: external platform | Route C: local stack | Route D: close pilot |
|---|---|---|---|---|
| reviewer independence | high potential; one request and empty history evidenced | unknown | high potential, unimplemented | not applicable; no reviewer |
| evidence traceability | high potential using existing fingerprint/persistence patterns | unknown | high potential | high for negative closure |
| secret non-disclosure | medium; dedicated API boundary required | unknown | medium-high potential; large attack surface | high; no secret use |
| fail-closed behavior | strong if wrapper/controller gates added | unknown | strong but extensive | strongest |
| implementation workload | medium | unknown/medium-high | very high | minimal |
| experiment-mainline relevance | medium-high; directly resolves machine reviewer | uncertain | low | high; returns to mainline |
| reproducibility | medium; immutable provider revision required | unknown | high potential | high for closure result |
| exact-URL controller still required | yes | platform must prove equivalent | yes | no |
| API or service required | existing API-compatible path | external platform | optional API plus local stack | none |
| new dependency risk | low-to-medium | high/unknown | high | none |
| current selectability | conditional | no | no | yes |

Priority-ordered outcome:

1. Route A is the only execution route with concrete existing evidence for a fresh, exactly-once, history-free request and bounded reuse of current persistence patterns.
2. Route B lacks proof.
3. Route C exceeds a reasonable pilot and thesis-mainline boundary.
4. Route D remains the unconditional safe fallback.

## 10. Mainline and workload assessment

Route A is not “free”: its exact-source, audit, freeze, provider-identity, and credential-boundary controls require dedicated implementation and independent review. However, it avoids the largest Route C components: a local model/reviewer launcher, general broker platform, and custom isolated runtime.

The bounded Route A work must remain reviewer-specific and must not alter LightRAG retrieval, KB, registry, questions, triples, or experiment logic. Reusable persistence primitives may be adapted only through a separately reviewed module boundary; existing experimental files must not be repurposed in place.

Route A exits to Route D if any of these occurs:

```text
immutable_provider_revision_unavailable=true
exact_URL_controller_requires_general_browser_or_unbounded_proxy=true
opaque_credential_boundary_unprovable=true
actual_uappnd_append_test_fails=true
atomic_freeze_test_fails=true
fresh_stateless_request_not_provable=true
implementation_module_count_exceeds_8=true
gated_stage_count_exceeds_8=true
mainline_files_require_modification=true
```

There is no automatic Route A-to-C escalation.

## 11. Recommended route

```text
recommended_route=ROUTE_A_STATELESS_API_REVIEWER
recommendation_scope=BOUNDED_CAPABILITY_RESOLUTION_ONLY
recommendation_confidence=CONDITIONAL_ON_HARD_GATES
fallback_route=ROUTE_D_FAIL_CLOSED_PILOT_CLOSURE
route_B_selected=false
route_C_selected=false
```

Rationale:

- exactly-one, no-cache, no-retry, empty-history request structure already exists;
- request fingerprint and immutable-publication patterns already exist;
- the reviewer can be tool-free and receive only canonical bytes;
- the remaining work is substantial but can be capped and independently reviewed;
- if the cap or any protocol gate fails, Route D closes the pilot without weakening evidence standards.

## 12. Go/no-go decision

```text
decision=PROCEED_WITH_BOUNDED_ROUTE_A_STATELESS_API_REVIEWER_CAPABILITY_RESOLUTION
go_no_go_decision=GO_FOR_ROUTE_A_CAPABILITY_DESIGN_IMPLEMENTATION_AND_NO_NETWORK_VALIDATION_ONLY
blind_review_execution_decision=NO_GO
network_execution_decision=NO_GO
model_or_API_invocation_decision=NO_GO
separate_implementation_authorization_required=true
separate_network_authorization_required=true
separate_single_review_execution_authorization_required=true
```

This GO authorizes nothing by itself. It is a project-lead route recommendation only. Blind execution remains `BLOCKED_NOT_EXECUTABLE` until every Route A capability is implemented, independently reviewed, and explicitly authorized.

If any Route A exit condition is met, the required decision becomes:

```text
decision=CLOSE_CAND_0006_DUAL_MACHINE_PILOT_AS_EXECUTION_CAPABILITY_BLOCKED
```

## 13. State unchanged

```text
CAND_0006=SOURCE_PENDING_C
execution_capability_status=BLOCKED_NOT_EXECUTABLE
workspace_modified=false
payload_modified=false
access_log_seed_modified=false
access_log_event_count=8
access_log_chain_head=c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f
next_event_id=0009
reviewer_started=false
network_enabled=false
source_access_attempt_count=0
model_or_API_called=false
reviewer_artifact_created=false
qualification_created=false
admission_created=false
seal_created=false
snapshot_created=false
```

## 14. Prohibited actions

This route decision does not permit code creation or modification, broker/sandbox/writer/launcher creation, model/API invocation, network access, DOI/PLOS access, access-log append, reviewer launch, reviewer-artifact creation, qualification, admission, sealing, snapshotting, registry/KB/question/triple/path/data changes, or reading/disclosing secret configuration.

## 15. File changes

```text
created_file=results_v3/min_exec_v1/min_exec_v1_stage_C1_C_CAND_0006_blind_machine_execution_capability_resolution_route_decision_v1.md
other_created_file_count=0
existing_file_modified_count=0
```

## 16. Identity and readiness

```text
decision_file_raw_sha256=reported_out_of_band_after_final_write
readiness=ready_for_project_lead_review_of_CAND_0006_execution_capability_resolution_route_decision_only
```

Stop condition reached.
