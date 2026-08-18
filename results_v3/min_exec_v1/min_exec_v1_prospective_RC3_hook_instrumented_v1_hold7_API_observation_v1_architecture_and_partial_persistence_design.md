# prospective RC3 hook-instrumented v1 hold7 API observation architecture and partial-persistence design

## 1. Stage

```text
stage=bounded_prospective_RC3_hold7_API_observation_architecture_and_partial_persistence_design_only
APPROVED_STAGE=bounded_prospective_RC3_hold7_API_observation_architecture_and_partial_persistence_design_only
APPROVED_CLOSEOUT_PLAN_SHA=7b656f6c6147ce9767cb499c0ef34db4480107a103117f37655530e4751bf45c
APPROVED_NO_API_COMPLETION_REVIEW_SHA=41a371ad536c6d9999a92c310ac388447f7724b4847a84dc36553e474b2d5d23
APPROVED_RUNNER_SHA=5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce
FROZEN_MODEL=Qwen/Qwen2.5-14B-Instruct
STOP_AFTER=architecture_and_partial_persistence_design_report
```

The three approved identities were observed read-only and matched. This stage performs architecture and partial-persistence design only. It does not modify code or existing artifacts; execute Python/import/AST/test/harness/dry-run/replay; perform API/provider/network/retrieval/generation; inspect `.env`, secrets, tokens, endpoint values, base URL values, or environment values; or create a prospective run directory.

The frozen no-API result and case state remain bounded internal no-API evidence. The v4 result remains a counterfactual replay of immutable RC2 provider output. Neither is a fresh provider result, a hold7 pass, or an RC3 stability result.

## 2. Current lifecycle

### 2.1 Exact current route

Under the planned RC1/RC2/RC3 flags, the current route is:

```text
async_main
-> run_records
-> per-record retrieval, narrowing, alias map, frozen scope, prompt construction
-> llm_complete_rc1
-> request fingerprint construction
-> provider_call_envelope(sample_id, sequence, request_fingerprint, invoke_once)
-> invoke_once
-> openai_complete_rc_uncached_no_retry
-> provider SDK response validation and content extraction
-> runner-owned string return
-> envelope terminal return handling
-> llm_complete_rc1 return-identity checks and observation_state.complete_sample
-> run_records answer processing
-> citation/alias/canonical/rendered and recoverability checks
-> semantic and legacy audit processing
-> run_evidence_constrained_controller
-> selected-answer and selected evidence/non-evidence recheck
-> EvidenceQuestionResult construction
-> results.append
-> next sample
-> run_records return
-> async_main write_results
-> optional validation-layer evaluation/taxonomy/protocol writes
```

The concrete lifecycle facts are:

| Phase | Current authority and boundary |
|---|---|
| provider return | `lightrag/llm/openai.py::openai_complete_rc_uncached_no_retry` validates a non-streaming SDK response, extracts `response.choices[0].message.content`, optionally decodes a literal unicode escape surface, and returns only a nonempty `str`. The SDK response object and its model metadata are discarded. |
| envelope terminal returned | `llm_complete_rc1` gives the harness envelope the runner-owned `invoke_once` thunk plus sample ID, sequence, and request fingerprint. The current historical envelope can mark `returned`, but it does not persist the raw returned answer. The runner verifies exactly one invocation, returned outcome, and object identity. |
| answer processing | The returned string becomes `raw_alias_answer`; the runner computes canonical/rendered answers, citation surfaces, recoverability, evidence checks, semantic risks, and legacy canonicalization surfaces. |
| controller/evaluation | `run_evidence_constrained_controller` consumes the raw answer, frozen evidence scope, citation snapshot, semantic detectors, acceptance version, and RC3 polarity version. It produces structured, scope, typed, relation, boundary, selection, blocker, RC3 occurrence, and automatic-control audits. The separate `evaluation_engine_v1.evaluate_runner_results` is not called inside `run_records`; it is called only after `write_results` when the validation layer is enabled. The prospective frozen vector disables that layer, so a prospective artifact must not claim that external evaluation ran. |
| sample record finalized | After controller selection, the runner recomputes selected evidence/non-evidence fields where needed, measures elapsed time, and constructs the full frozen `EvidenceQuestionResult`. |
| results append | The constructor is currently nested directly inside `results.append(...)` at current runner lines 6499-6607. No callback exists between full construction and append. |
| next sample | The `for` loop advances immediately after append. A later exception loses all in-memory `results` because `run_records` never returns. |
| final write_results | `async_main` receives the list only after all samples and calls `write_results` at current lines 7554-7586. Therefore `write_results` cannot close partial post-controller persistence. |

`RC1ObservationState.complete_sample` at current line 5737 means that the one-shot provider call returned successfully; it does not mean the full controller/audit record was finalized or persisted.

### 2.2 Minimum safe insertion point

The minimum semantics-preserving insertion point is exactly:

```text
after the complete EvidenceQuestionResult value has been constructed
and after selected-answer evidence/non-evidence updates are final
but before results.append(sample_result)
and therefore before the next loop iteration
```

The current inline `results.append(EvidenceQuestionResult(...))` must be refactored only into a local `sample_result`, optional snapshot/sink call, and the existing append. The sink must not be placed before the controller, inside the controller, after the next-sample boundary, or at `write_results`.

## 3. Design blockers

1. The provider envelope observes sample ID, sequence, request fingerprint, and the exact runner-boundary returned string, but not the final controller record.
2. The current runner owns the complete controller record but exposes it only after all samples return. There is no per-sample post-controller callback.
3. `EvidenceQuestionResult` is a frozen dataclass but contains lists and nested objects. Passing the live object to harness code would not provide an immutable boundary.
4. The request fingerprint is local to `llm_complete_rc1`; the post-controller code does not receive it. Deterministic binding must therefore use the harness-owned, already durable attempt journal keyed by exact `(sequence, sample_id)`.
5. The provider wrapper returns only content text. Provider response model metadata is not available on the current route and must not be invented from the requested model.
6. The external evaluation layer is after `write_results` and disabled by the prospective vector. It is not part of the post-controller sample fact set.
7. A single mutable ledger file with `os.replace` can preserve the latest state but cannot simultaneously give strict append-only no-overwrite evidence for every transition. The API bundle should use immutable transition artifacts.
8. Canonical serialization of every nested `EvidenceQuestionResult` field has not been implementation-validated in this design-only stage. It must fail closed before provider authorization if a complete primitive snapshot cannot be proven.

## 4. Option comparison

| Option | Partial detailed audit closure | Semantic risk | Decision |
|---|---|---|---|
| 1. Add an optional post-controller record sink to the runner | Yes. It observes the exact already-finalized runner record before next sample. | Low if default is `None`, serialization is conditional, the sink receives an independent immutable snapshot, and its exception propagates before append/advance. It requires a narrow runner plumbing change but does not duplicate method logic. | Recommended and necessary. |
| 2. Copy or reimplement the controller chain in the API harness | Superficially yes, but the harness result could diverge from runner-selected facts. | Unacceptably high: duplicate citation, structured, scope, typed, relation, boundary, RC3, canonicalization, and selection semantics; version drift; potential second controller execution. | Rejected. |
| 3. Call `async_main` separately for each sample | Each call may finish one output, but it changes the one-process/seven-sample lifecycle. | High: seven protocol constructions and final writes, repeated input loading, output-freshness interactions, broken full-order observation state, altered process/accounting semantics, and opportunities for continuation after failure. | Rejected. |
| 4. Monkey-patch or intercept `write_results` | No. `write_results` is reached only after `run_records` returns the full list. | High fragility plus no closure for a later-sample exception; runtime global replacement is outside the frozen route. | Rejected. |
| 5. Save only the raw answer and omit partial detailed audit | Preserves the provider boundary but not selected/final, blockers, RC3 occurrence, automatic-control, or controller facts. | It avoids method duplication but produces an incomplete and potentially misleading partial artifact. | Rejected as the observation architecture. Raw persistence remains one required layer, not the whole solution. |

Convenience cannot justify a design that changes the method chain. Only option 1 keeps prompt, retrieval, answer processing, controller, and result ownership in the current runner.

## 5. Recommended architecture

Use a two-hook, one-journal architecture:

1. A new versioned, standard-library-first API harness performs every non-generation identity/preflight gate before project import and before creation of the isolated run directory.
2. After successful preflight, it creates the approved run directory exactly once and initializes an append-only attempt/sample journal.
3. The existing `provider_call_envelope` remains the only provider-attempt hook. It persists `intent`, then `invoking`, invokes the runner-owned thunk once, and atomically persists either a raw-return terminal artifact, a definitive failure artifact, or an ambiguous/unknown artifact.
4. A new optional runner `post_controller_record_sink` receives one independent canonical snapshot after the complete `EvidenceQuestionResult` has been finalized and before it is appended or the loop advances.
5. The harness sink requires the unique durable returned-raw event with the same sequence and sample ID, takes its request fingerprint, verifies the raw-answer hash against the snapshot's `raw_alias_answer`, and atomically publishes the complete post-controller sample record.
6. The runner then performs the existing append. A sink failure propagates immediately and prevents any later sample.
7. Full runner `write_results` remains unchanged and is permitted only after all seven records return. It is a full-observation rendering, not the source of partial facts.
8. All partial facts are derived from the append-only event set; no missing controller field is reconstructed from natural language and no controller/retrieval/model call is repeated.

The deterministic association key is:

```text
(frozen_run_id, sequence, sample_id, request_fingerprint)
```

The raw event owns `request_fingerprint` and `runner_provider_return_text`. The post-controller event owns the canonical snapshot. Publication requires exact sequence/sample equality, a unique prior raw event, and equality between `sha256(raw_event.runner_provider_return_text)` and `sha256(snapshot.raw_alias_answer)`.

## 6. Callback contract

### 6.1 Exact proposed runner surface

Add a final keyword-only parameter, with default `None`, in these two current functions:

```text
run_records(...,
            provider_call_envelope: ProviderCallEnvelope | None = None,
            post_controller_record_sink: PostControllerRecordSink | None = None)

async_main(*,
           argv: Sequence[str] | None = None,
           provider_call_envelope: ProviderCallEnvelope | None = None,
           post_controller_record_sink: PostControllerRecordSink | None = None)
```

`async_main` passes the object unchanged to `run_records`. No CLI flag exposes the sink. Existing call sites that do not supply it retain `None`.

The proposed callback shape is:

```text
PostControllerRecordSink(
    sample_id: str,
    sequence: int,
    record_snapshot_json: bytes,
    record_snapshot_sha256: str,
) -> Awaitable[None]
```

The runner-owned pure serializer is:

```text
serialize_evidence_question_result_snapshot(
    result: EvidenceQuestionResult,
) -> bytes
```

It serializes a deep primitive projection of the already-finalized dataclass to canonical UTF-8 JSON. It does not call retrieval, a detector, controller, taxonomy, evaluation, provider, or parser over answer prose. The supplied SHA is computed from those exact bytes. Serialization occurs only when the sink is non-`None`.

### 6.2 Invocation rules

- With sink `None`, no snapshot is built, no callback is invoked, and all existing modes retain the current behavior and return values.
- With a sink, the runner calls it exactly once for each complete `EvidenceQuestionResult`.
- The call is awaited after complete construction and before `results.append` and next-sample advance.
- `sample_id` must equal `sample_result.record.question_id`; `sequence` must equal the current one-based loop index.
- `record_snapshot_json` is an independent immutable byte string. The sink never receives the live result object and cannot mutate the returned record.
- The sink recomputes the snapshot SHA, requires the unique journal entry for the same sequence/sample, and binds the request fingerprint from that entry. The runner need not widen `llm_complete_rc1`'s string return type.
- The sink must not return until its complete sample artifact is durably published.
- A sink exception propagates immediately. The runner does not catch it to continue, does not append the current sample, and does not start the next sample.
- A sink failure never triggers a provider retry, retrieval, controller rerun, regeneration, citation repair, fallback, or cache substitution.
- The sink cannot replace or modify `sample_result`, selected answer, blockers, decision, or the eventual returned list.
- The snapshot and journal contain only approved non-secret request identities and result facts. They contain no credentials, environment values, endpoint/base URL, headers, or secret-derived hashes.

The callback is necessary. Without it, raw answers can be durable but complete post-controller facts remain only in memory until all seven samples finish.

## 7. Partial persistence state machine

### 7.1 Append-only artifact layout

For the proposed frozen run ID from the closeout plan, the future implementation may use this exact versioned layout after a later approval:

```text
results_v3/min_exec_v1/
  prospective_RC3_hook_instrumented_v1_hold7_API_observation_20260718_prospective_rc3_hook_instrumented_v1_hold7_api_obs_01/
    run_opened.json
    events/
      001_P30_NEW_01/
        01_intent.json
        02_invoking.json
        03_returned_raw.json | 03_failed.json | 03_unknown.json
        04_post_controller_record.json
      ...
      007_P30_NEW_05/
        ...
    terminal_failure_manifest.json | completion_manifest.json
    final_method_hold7_api_output.md
```

Each named final file is published once and never overwritten. Mutable state is represented by the ordered presence of immutable events, not by replacing prior facts.

### 7.2 Per-sample transitions

```text
unstarted
-> intent durable
-> invoking durable
-> one of:
     returned_raw durable
     failed durable
     unknown durable

returned_raw durable
-> controller_processing (derived: raw exists, post-controller record absent)
-> post_controller_record durable
-> completed
```

Rules:

- `intent` is written before invoking the thunk and permanently consumes the sample's one-attempt authorization.
- `invoking` is written before entering the thunk.
- `03_returned_raw.json` is a single atomic terminal event containing the exact nonempty string returned at the runner/provider-wrapper boundary. It simultaneously proves `returned` and raw-answer durability.
- A definitive provider exception yields `failed`; timeout, cancellation, connection ambiguity, lost acknowledgement, or an invoking-state process interruption yields `unknown`. Neither is retryable.
- Once raw return is durable and before the post-controller event exists, the honest durable state is `controller_processing_or_interrupted_before_callback`. It does not assert controller success.
- The post-controller file is both the immutable complete snapshot and the `completed` marker. No separate completion rewrite is needed.
- The first failed/unknown/provider/persistence/controller/sink/invariant event stops all later samples. Later IDs remain `unstarted` and have no sample event directory or only no published event.
- Already completed sample records remain immutable. The current sample preserves the greatest durable prefix: intent, invoking, terminal raw/failure/unknown, and post-controller facts only if each was actually published.
- If the process dies after raw persistence but before the sink, the raw answer is retained and controller outcome is unknown. It must not be reconstructed by rerunning the controller.
- If a controller exception is caught by the harness boundary after raw persistence, the terminal failure manifest records `failure_phase=controller_or_answer_processing`; the current sample is `failed`, with raw durable and post-controller absent.
- If a sink publication fails before the final post-controller path exists, the sample is `failed` at `post_controller_sink`; no later sample starts. If publication completed, the sample is completed and any later run-level publication failure does not erase that fact.

### 7.3 Atomic write and no-overwrite

Every immutable event uses this publication contract:

1. require final and fixed sibling temporary path absent and non-symlink;
2. create the temporary path with exclusive creation;
3. write canonical bytes, flush, and `fsync` the file;
4. publish to the absent final path with a same-directory atomic no-replace primitive; the standard-library candidate is a hard-link publication from the owned temp, which fails if final exists;
5. `fsync` the parent directory and remove the owned temp;
6. never retry publication under a different name or replace an existing final.

The later static/fake stage must prove the selected filesystem primitive actually provides atomic no-overwrite semantics on the approved filesystem. If it cannot, implementation readiness stops. A check-then-`os.replace` sequence alone is insufficient for strict race-safe no-overwrite final publication.

### 7.4 Run terminal states and final outputs

| Run/sample condition | Per-sample raw | Per-sample complete record | terminal failure manifest | success completion manifest | runner final output |
|---|---:|---:|---:|---:|---:|
| pre-provider stop | no | no | no run-directory manifest | no | no |
| provider failed/unknown | only if a returned raw event actually exists | no | allowed/required if safe | no | no |
| controller or sink failure | yes | only for earlier completed samples; current only if already durably published | allowed/required if safe | no | no |
| seven post-controller records durable, later final-write failure | yes, 7 | yes, 7 | yes | no | no successful final output |
| all seven complete and `write_results` succeeds | yes, 7 | yes, 7 | no | yes | yes |

`final_method_hold7_api_output.md` and a success `completion_manifest.json` are allowed only when all seven exact ordered samples have durable raw and post-controller records, every attempt is returned exactly once, all retry/fallback/cache counts are zero, and the runner's final write succeeds. A partial bundle is never renamed as a smaller successful result.

## 8. Output schema/source map

The per-sample complete artifact has a closed top-level schema:

```text
schema_version
frozen_run_id
sequence
sample_id
request_fingerprint
raw_event_sha256
record_snapshot_sha256
record_snapshot
source_map_version
operation_counts
sample_status
failure_phase
```

`record_snapshot` is the canonical primitive projection of the one in-memory `EvidenceQuestionResult`. The harness may project review-friendly aliases from that snapshot, but it must preserve the full snapshot and must not parse natural-language answers to recreate missing fields.

| Required output surface | Authoritative source; no recomputation |
|---|---|
| raw provider answer | `03_returned_raw.json.runner_provider_return_text`; must hash-equal `record_snapshot.raw_alias_answer`. This is the exact string returned by the frozen wrapper, not wire bytes. |
| selected answer | `record_snapshot.method_controller_audit.selected_answer`. |
| observation final answer | `record_snapshot.answer`; invariant: equals the controller selected answer. |
| legacy ID-retry final surface | `record_snapshot.final_answer`, explicitly labeled `legacy_id_retry_final_answer`, never confused with the observation final answer. |
| selected/final provenance | `method_controller_audit.selected_answer_provenance`, `canonicalization`, and `attachment_plan`; raw/selected hashes and transformation count come directly from these fields. |
| citation | `raw_citation_constraint_audit`, top-level citation status/blocking/reasons, valid/invalid/malformed aliases, direct global IDs, canonical citations, recoverability audit, and `method_controller_audit.raw_citation`. |
| alias | `alias_map`, detected/valid/invalid/malformed alias lists, direct-global-ID detections, and canonical citation mapping. |
| structured | `method_controller_audit.structured_contract_before` and `.structured_contract_after`, including five-field presence, duplicates, empties, exact body occurrence stream, trace aliases/order, and trace invalidity. |
| ClaimUnits and disclosure | `disclosure_representation_before/after.claim_units` and unbound material units; include field, role, text, alias occurrence stream, bound relation keys, anchors, relation class, material class, and invalid-surface taint. |
| frozen/effective scope | `evidence_scope`, `scope_compliance_before/after`, `active_authority_snapshot`, and `effective_scope_before/after`. |
| typed support | `support_state_before/after`, including active obligation resolution, ClaimUnit binding audits, promotion audits, stable blocker codes, and failure reasons. |
| relation | `relation_scope_before/after`, including licensed units, unsupported promotions, missing-edge violations, unlicensed composition, adjacent drift, untyped claims, blocker codes, and relation occurrence polarity. |
| semantic boundary/action | `boundary_risks_before/after`, including semantic failures, risk categories, hard stops, independent positive action, stable blocker codes, occurrence-polarity records, and classifier version. |
| RC3 occurrence | `rc3_occurrence_polarity_audit_before/after` plus the boundary occurrence records whose `schema_version`/classifier version equals the RC3 polarity contract. Preserve activated and refused coordinated-missing-edge audits with exact offsets, field, ClaimUnit, category, literal, and reason. |
| automatic-control | All boundary occurrence records with category `automatic_control` plus `method_controller_audit.automatic_control_decision_emitted`. Absence of a raw occurrence and false emission are separate facts. |
| final blockers/decision | `stable_blocker_codes`, `final_blocking_reasons`, and `final_decision` directly from the controller audit. |
| generation/operation counts | `rc1_generation_audit` supplies protocol-declared provider/retry/cache facts for a complete record. The append-only harness journal independently supplies intent, invoking, returned, raw-durable, post-controller-durable, and completed counts. Both must agree where their domains overlap. |
| failure phase | Harness transition that first failed, from a fixed allowlist. It is never inferred from exception text or answer prose. |

Operation counts must distinguish observed from declared/derived values:

- `provider_attempt_count`: observed durable intent/invoking journal count;
- `returned_generation_count`: observed returned-raw event count;
- `post_controller_record_count`: observed sink artifact count;
- `sdk_retry_count`, `wrapper_network_retry_count`, `application_regeneration_count`, `citation_retry_count`, cache booleans: runner protocol/generation audit, with static retry-closure evidence;
- `retrieval_operation_count`: `1` only when the frozen route has reached provider intent, because both retrieval calls precede provider entry and static route validation proves one call per retrieval family; otherwise `0` for unstarted or `unknown` for an interrupted uninstrumented boundary;
- `controller_processing_count`: `1` only when a post-controller record exists; after raw return without a record it is `unknown`, never falsely `0`;
- every count includes `basis=observed_event|runner_audit|static_route_derived|unknown`.

The separate `evaluation_engine_v1` score is absent/null with `status=not_run_validation_layer_disabled`. It must not be recreated later from the answer.

## 9. Model identity contract

Four layers are recorded separately:

1. **Command inline model.** The approved canonical invocation manifest declares that the outer command binds `LLM_MODEL='Qwen/Qwen2.5-14B-Instruct'` inline. The harness cannot infer shell quoting from `os.environ`; therefore this is a separately approved command-manifest fact, not an environment observation.
2. **Environment presence boolean.** Preflight records only `llm_model_name_present=true|false`, `llm_model_matches_frozen_literal=true|false`, and presence booleans for required provider configuration names. It never serializes environment values, endpoints, credentials, lengths, prefixes, or secret-derived hashes.
3. **Runner/protocol resolved model.** Record `RC1GenerationProtocol.model`, the stable protocol JSON/SHA, and the wrapper payload-model equality gate. The resolved value must equal the frozen literal before provider entry.
4. **Provider response model metadata.** On the current wrapper route this is unavailable because the SDK response object is reduced to content text. Record exactly:

```text
provider_response_model_metadata_available=false
provider_response_model=null
provider_response_model_verification_status=not_observed_on_current_wrapper_contract
```

The requested/protocol model must not be relabeled as provider-reported or provider-verified. Capturing provider response model metadata would require a separately designed wrapper return/metadata channel and is not part of the minimum v1 change.

## 10. Pre-provider receipt contract

When preflight stops before a run directory exists, publish one non-sensitive receipt at the fixed sibling path:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_20260718_prospective_rc3_hook_instrumented_v1_hold7_api_obs_01_pre_provider_stop_receipt.json
```

This path is outside the proposed run directory and is identity-bound to the same frozen run ID and invocation manifest. It is checked absent/non-symlink at the beginning of preflight and is published once with the same atomic no-replace contract. Its existence permanently consumes that proposed invocation/run ID. A collision emits only a fixed stderr code and never overwrites the receipt.

Allowed fields are limited to:

```text
schema_version
stage
frozen_run_id
status=pre_provider_stop
failure_phase=preflight
allowlisted_failure_code
approved_and_observed_nonsecret_identity_hashes
canonical_invocation_manifest_sha256
command_inline_model_manifest_match (boolean)
llm_model_name_present (boolean)
llm_model_matches_frozen_literal (boolean)
required_provider_configuration_names_present (booleans only)
runner_protocol_model_match (boolean or not_reached)
provider_attempt_count=0
api_count=0
network_count=0
generation_count=0
run_directory_created=false
```

The receipt must not contain environment values, `.env` content, key/token/base URL/endpoint values, headers, exception `repr`, traceback, arbitrary exception messages, secret hashes/lengths, absolute environment dumps, or provider metadata. An unexpected exception maps to one generic allowlisted code.

## 11. Minimal modification inventory

### 11.1 Existing file proposed for a narrow future modification

`run_evidence_constrained_path_tests_v3.py` only:

- add `PostControllerRecordSink` type authority;
- add pure `serialize_evidence_question_result_snapshot(result)`;
- add final keyword-only `post_controller_record_sink=None` to `run_records`;
- refactor the current inline constructor/append into `sample_result = EvidenceQuestionResult(...)`, optional canonical snapshot plus one awaited sink call, then the existing `results.append(sample_result)`;
- add final keyword-only `post_controller_record_sink=None` to `async_main` and pass it unchanged to `run_records`.

Reason: this is the only location that owns the complete post-controller record while still preceding the next sample.

### 11.2 New future files

```text
results_v3/min_exec_v1/execute_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_implementation_note.md
results_v3/min_exec_v1/validate_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_no_API.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_no_API_validation_result.md
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_static_review_and_hash_freeze.md
```

The historical `execute_prospective_RC3_hold7_API_observation.py` remains immutable historical evidence and must not be edited or reused as current authority.

### 11.3 Explicitly no modification

Do not modify:

```text
evidence_constrained_explanation_controller_v1.py
semantic_boundary_taxonomy.py
evaluation_engine_v1.py
experimental_protocol_v1.py
lightrag/llm/openai.py
the prompt or system prompt
retrieval, reranking, narrowing, or evidence sources
citation/alias rules
controller acceptance or blocker rules
taxonomy or evaluation semantics
canonicalization or templates
the fixed hold7 TSV
triples or reasoning paths
historical no-API, replay, or provider artifacts
```

## 12. No-API verification plan

After implementation, a separately approved no-network validation must cover:

1. **Static route and insertion order.** AST/text review proves one sink parameter on `async_main` and `run_records`, exact propagation, one call site after controller and complete record construction, and before append/next loop. It proves the provider route and existing prompt/controller calls are unchanged.
2. **Default regression.** With sink `None`, no serializer/sink call is reachable and the returned record/list behavior is byte/value equivalent to the pre-change route for frozen local fixtures.
3. **Sink call count and order.** A pure finalization helper or synthetic finalized-record fixture records events `controller_record_constructed -> sink_called -> sink_returned -> results_append`. Seven fixtures yield exactly seven calls in frozen order; no duplicate or eighth call is accepted.
4. **Record identity and immutability.** The sink receives bytes, recomputes the SHA, and cannot mutate the live result. The snapshot's sample ID, raw answer, selected answer, final answer, controller audit, and generation audit equal the source dataclass projection.
5. **Request binding.** Fake envelope events provide seven distinct request fingerprints. Each sink event must bind to exactly one prior returned-raw event with the same sequence/sample, and raw-answer hashes must match. Missing, duplicate, reordered, or mismatched binding fails before post-controller publication.
6. **Sink failure stop.** Configure the sink to fail at sequence `N`. Prove sequences `<N` remain durable, the current durable prefix is honest, callback count is `N`, provider/fake count is `N`, `N+1` remains unstarted, and no second invocation occurs.
7. **Partial artifact matrix.** Inject failures at intent write, invoking write, provider failed, provider unknown, raw-return publication, controller-before-sink, sink temp write, sink publication, final runner write, and terminal-manifest publication. Verify the exact allowed artifact prefix and absence of success final output.
8. **Exactly-one and retry closure.** Reuse the proven one-shot thunk/fake exception identity cases; statically rebind current wrapper/SDK/HTTPX/HTTPCore retry closure; prove no retry, regeneration, fallback, cache substitution, resume, second process, or second sample attempt.
9. **Atomic no-overwrite.** Verify exclusive temp creation, no-replace publication, collision rejection, symlink rejection, same-filesystem requirement, directory `fsync`, temp cleanup, and that an existing final is never replaced.
10. **Protection regression.** Run the current controller once per immutable local fake/stored-answer fixture only for validation, not to fill an API artifact. Assert complete structured, ClaimUnit, scope, typed, relation, boundary, RC3 occurrence, selected-provenance, blocker, and automatic-control records survive serialization exactly; preserve `P30_NEW_04`, `QV3_019`, and `P30_NEW_05` rejection-only checks and `P30_NEW_03` no-added-action-code check.
11. **No natural-language reconstruction.** Deliberately remove one required nested field from a synthetic snapshot and require fail-closed schema rejection. The harness must not parse answer text or call the controller to repair it.
12. **No network.** Use only local fake callables and synthetic/frozen fixtures; prohibit project provider wrapper invocation, socket/DNS/HTTP, credentials, endpoint reads, `.env`, retrieval from external systems, and generation.

The validation itself must have a fresh identity-bound output path, exactly-one execution receipt, per-case checkpointing, first-failure stop, and a separate clean completion review before provider readiness can be considered.

## 13. Protected invariants

1. The production method chain remains `async_main -> run_records -> llm_complete_rc1 -> runner-owned invoke_once -> openai_complete_rc_uncached_no_retry`.
2. The harness never calls the private validation provider seam during a real observation.
3. Prompt, retrieval, narrowing, citation, alias, controller, taxonomy, evaluation, protocol, and knowledge/data semantics are unchanged.
4. Sink `None` is behaviorally inert.
5. The sink sees facts only after the runner has finalized the complete post-controller record.
6. Raw answer and complete record are joined only by frozen run ID, sequence, sample ID, request fingerprint, and raw-answer hash identity.
7. Every provider attempt has one immutable intent; every intent authorizes at most one thunk invocation; ambiguity consumes the attempt and is never retried.
8. Every complete sample produces exactly one immutable post-controller artifact before the next sample.
9. A sink or persistence failure stops later samples and cannot trigger any method operation again.
10. Missing facts remain missing/unknown. They are never reconstructed by parsing answer prose or rerunning controller/retrieval/provider logic.
11. `automatic_control_decision_emitted` and raw automatic-control occurrences are separately retained. Any future protection policy acts only as a rejection/stop gate and cannot force acceptance or an RC3 delta.
12. The observation cannot be described as hold7 passed, RC3 stable, generalization, baseline superiority, or provider determinism.

## 14. Rejected alternatives

- Reusing or editing the historical API harness: it binds an obsolete runner identity and lacks complete partial post-controller persistence.
- Treating `RC1ObservationState.complete_sample` as a final sample completion record: it occurs before answer processing/controller.
- Capturing the output only from `write_results`: too late for a partial failure.
- Monkey-patching `write_results`, provider globals, controller globals, or imported callables: not a frozen explicit interface.
- Invoking `async_main` seven times: changes the observation lifecycle and failure contract.
- Copying controller or audit serialization logic into the harness: creates a second semantic authority.
- Storing only raw answers: cannot support selected/final and detailed-audit claims.
- Rerunning the controller after failure to fill missing fields: converts missing evidence into reconstructed evidence and violates exactly-once fact preservation.
- Parsing the Markdown final output or answer prose to rebuild nested audits: lossy, ambiguous, and not source-authoritative.
- Modifying the provider wrapper merely to label the provider model: unnecessary for minimum persistence and would change the frozen return contract.
- Using check-then-`os.replace` as the only no-overwrite guarantee for immutable finals: it can replace a raced destination.

## 15. Blocking uncertainties

The architecture is sufficiently specified for design review, but implementation/API readiness remains blocked by:

1. no implemented runner sink or canonical full-record serializer exists;
2. complete nested `EvidenceQuestionResult` JSON serializability and schema stability have not been verified;
3. the proposed atomic no-replace primitive and directory durability must be proven on the approved filesystem;
4. the new versioned API harness, implementation note, no-API validator/result/review, static review, invocation manifest, and final approved hashes do not exist;
5. request-fingerprint/raw-answer/post-controller binding has not yet passed the proposed fake failure matrix;
6. the current wrapper exposes no provider-reported model metadata, so that identity layer will remain explicitly unobserved unless separately redesigned;
7. real provider response behavior, errors, timeouts, output structure, and all fresh-answer protection outcomes remain unknown by design;
8. no provider preflight or API execution is authorized by this report.

## 16. Readiness

```text
ready_for_bounded_prospective_RC3_hold7_API_observation_architecture_design_review_only
```

This readiness is only for review of the architecture, callback contract, append-only partial-persistence state machine, output/source schema, model-identity layering, pre-provider stop receipt, modification inventory, and no-API verification plan. It is not code-implementation readiness, provider-preflight readiness, API readiness, a provider result, a hold7 pass, or RC3 stability.
