# 1. Stage

```text
prospective_RC3_hook_instrumented_v1_no_API_validation_harness_plan_only
```

Logical version:

```text
prospective_rc3_hook_instrumented_v1
```

This document plans an independent, versioned, no-API validation harness. It does not modify code or execute Python, imports, AST inspection, compilation, tests, a harness, replay, provider/network operations, retrieval, generation, dry-run, baseline, or manual scoring.

Current-stage operation counts:

```json
{
  "python": 0,
  "test": 0,
  "harness": 0,
  "api": 0,
  "provider": 0,
  "network": 0,
  "retrieval": 0,
  "generation": 0,
  "dry_run": 0,
  "replay": 0
}
```

# 2. Frozen identities

The planning identity gate passed by read-only SHA256 inspection:

| Authority | SHA256 |
|---|---|
| `run_evidence_constrained_path_tests_v3.py` | `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce` |
| `min_exec_v1_prospective_RC3_hook_forward_only_validation_support_implementation_note.md` | `04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1` |
| `min_exec_v1_prospective_RC3_hook_forward_only_rebaseline_plan.md` | `d3051db0fda76294b4271c2dbd88aa0e5602b176a12c71a9983b75fa75fb436e` |
| historical `execute_prospective_RC3_hold7_API_observation.py` | `79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5` |
| `lightrag/llm/openai.py` | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` |
| `experimental_protocol_v1.py` | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` |
| `evidence_constrained_explanation_controller_v1.py` | `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70` |
| `semantic_boundary_taxonomy.py` | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` |
| `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` |
| v4 replay harness | `de529d9e87cd0e3fa818094e7f2b7a38d0836eaeb5f88dcdfa0f77745dbca13d` |
| v4 replay result | `31493b6dd82f0b9b4d92af1057b4432bf8e06a873696bc5358ef76c95f104527` |
| v4 completion review | `b3a412e919df44e152400bea090fa3be97093f708429c4529869e75af6904f57` |
| immutable RC2 provider artifact | `439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3` |

Immutable artifact identity:

```text
path=results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md
bytes=972522
```

The implementation stage must freeze the complete transitive source/data/template/runtime closure, the OpenAI SDK distribution identity, the final validation harness hash, the result path, and the validation invocation. Any pending or changed identity fails before project-module import.

The historical prospective harness is authority only for its `AttemptLedger`, `_build_provider_call_envelope`, constants, and local exception-classification behavior at SHA `79af...ca5`. It is not an execution authority and its frozen old runner hash is not inherited by this validation.

# 3. Claims and interpretation boundary

The harness may validate only these forward-only claims:

1. the frozen prospective RC1/RC2/RC3 route has one reachable real no-retry outbound wrapper call and excludes legacy provider routes;
2. the current runner-owned thunk enforces zero/one/second-call, return-identity, exception-identity, timeout, and observation-state contracts through the private fake seam;
3. the historical ledger/envelope implementation satisfies its atomic local state machine and can wrap the current runner-owned thunk without network access;
4. an independent expected calculator matches the runner-emitted request fingerprint for all seven stored prompts;
5. immutable stored RC2 answers produce a current-controller counterfactual projection recursively identical to the retained v4 projection, including protections.

The harness must not claim:

- byte, AST, semantic, prompt/payload, or default-path equivalence to the unrecovered old runner;
- authorization or validation of the historical prospective harness's `main`, preflight, invocation manifest, provider route, or output path;
- provider pass, hold7 pass, stability, generalization, method superiority, production readiness, or API readiness;
- that local fake execution is evidence of real SDK/network behavior.

The result wording, even on pass, is limited to:

```text
prospective_rc3_hook_instrumented_v1 forward-only internal no-API validation passed
under the frozen validation identities
```

# 4. Static validation

The future harness must complete a pre-import byte-identity gate, then perform a source-structure review without calling any production entry point.

Required static assertions:

1. enumerate every provider-related call site in the runner and wrapper; do not infer uniqueness from one grep count;
2. build a scoped call/reachability projection for the exact frozen final-method flags: RC1 protocol enabled, RC2 acceptance enabled, RC3 occurrence-polarity contract enabled, dry-run false, retry-on-invalid-IDs false, max ID retry zero, concurrency one;
3. prove that this route reaches `llm_complete_rc1` and its one `openai_complete_rc_uncached_no_retry` call only;
4. prove legacy `llm_complete`, cached wrapper functions, retry-decorated functions, fallback routes, and non-RC1 provider paths are unreachable under the frozen route;
5. require `_validation_provider_invoke_once` to occur only as the keyword-only `llm_complete_rc1` parameter, its `None` branch test, and its zero-argument await;
6. reject seam occurrence in `parse_args`, CLI options, `async_main`, `run_records`, `provider_call_envelope`, environment selection, module globals, context variables, or prospective harness code;
7. prove the one-shot guard updates `invocation_count` and `outcome` before `begin_provider_attempt` and before either selected invoke;
8. prove `asyncio.timeout(protocol.timeout_seconds)` surrounds only the selected real/fake invoke inside the thunk;
9. prove successful `complete_sample` remains after envelope return/exception identity checks;
10. inspect the real wrapper definition: no retry decorator, no cache read/write, one `AsyncOpenAI` construction with `max_retries=0`, and one `chat.completions.create` call;
11. freeze SDK source/dist-info retry configuration and fail if any application, wrapper, transport, or SDK retry is nonzero or unauditable;
12. resolve `openai_complete_rc_uncached_no_retry.__code__.co_filename`, require it to resolve to the frozen `lightrag/llm/openai.py` regular file, and require raw-byte SHA256 `455ad...cc95`;
13. prove the fingerprint's wrapper hash is taken from that same resolved file and that fake identity never enters the payload;
14. prove no validation result field can serialize prompt text, system text, credentials, endpoint, headers, or environment values.

Static failure stops before fake execution. A textual match alone is insufficient where route reachability or code ownership is the claim; the implementation must use a deterministic source parser/call projection in the future harness and record exact node locations.

# 5. Runner fake-call matrix

Runner-only cases call `llm_complete_rc1` directly. They must not call `async_main`, `run_records`, retrieval, prompt rendering, controller processing, the real wrapper, SDK constructors, or network code. Each fake is a zero-argument local async callable with its own direct counter.

| Case | Envelope behavior | Expected fake count | Required outcome |
|---|---|---:|---|
| default envelope plus fake success | `provider_call_envelope=None` | 1 | exact fake return object; one completed sample |
| zero-call return | return without thunk | 0 | runner rejects; no completed sample |
| zero-call exception | raise preallocated exception without thunk | 0 | identical exception propagates; no completed sample |
| exactly-one success | call thunk once, return same object | 1 | success; exact `is` identity; one completed sample |
| second call | call same thunk twice | 1 | second call rejected before fake; no successful completion |
| equal but not identical | call thunk, return a separately allocated equal string | 1 | identity mismatch rejected |
| exact `BaseException` | fake raises one preallocated object; envelope rethrows it | 1 | runner exposes the identical object |
| wrapped exception | envelope wraps fake exception | 1 | exception-identity mismatch rejected |
| replaced exception | envelope throws a different object | 1 | exception-identity mismatch rejected |
| swallowed exception | envelope catches fake failure and returns | 1 | swallowed-failure contract rejected |
| envelope throws after return | thunk returns, envelope then throws | 1 | post-return exception contract rejected |
| `begin_provider_attempt` fails | use an intentionally invalid local observation-state order | 0 | failure occurs before fake entry; no completion |

The equal-but-not-identical fixture must assert equality and non-identity before use so string interning cannot invalidate the case. The fake counter is the only call-count authority. Observation-state assertions must show `complete_sample` occurs only in the two successful cases and never after any contract failure.

# 6. Timeout/cancellation design

Timeout/cancellation tests and frozen-fingerprint tests are separate suites with separate protocol labels and result namespaces.

## Validation-only timing protocol

Create a local dataclass value derived from the frozen protocol but with a short, explicit timeout suitable for a controlled fake. It is labeled:

```text
validation_only_short_timeout_protocol
```

It may be used only for timeout/cancellation mechanics and must never contribute to the seven-sample expected or observed fingerprint records.

Required cases:

- **timeout:** fake awaits a never-set local event; the short timeout expires; direct fake count is one; the exact timeout is classified as unknown/consumed when coupled to the ledger;
- **cancellation:** fake signals entry, then awaits a controlled event; the harness cancels the task only after entry; fake count is one; cancellation propagates as the same cancellation object/class allowed by the runner and becomes unknown/consumed in ledger coupling;
- **connection unknown:** fake raises a preallocated local `ConnectionError` object; fake count is one; exact exception identity is retained and ledger state is unknown;
- **known failure control:** fake raises a preallocated non-connection `RuntimeError`; it is classified failed, not unknown.

No timing test waits for the frozen 180-second timeout. No wall-clock race may determine whether the fake was entered: local events/barriers must establish ordering. No real socket, DNS, SDK, HTTP client, provider credential, endpoint, or network timeout is used.

## Frozen fingerprint protocol

The fingerprint suite uses the unmodified frozen protocol only:

```text
model=Qwen/Qwen2.5-14B-Instruct
temperature=0.0
top_p=1.0
max_tokens=2048
stream=false
requested_seed=0
frequency_penalty=0.0
presence_penalty=0.0
stop=null
n=1
timeout_seconds=180.0
```

The result schema must make it impossible to merge short-timeout records into frozen-fingerprint completion counts.

# 7. Ledger validation

After verifying SHA `79af...ca5` and confirming no top-level execution side effect, the validation harness may load the historical prospective module by an explicit file path. It may access only:

```text
AttemptLedger
AttemptRecord
_build_provider_call_envelope
_is_unknown_provider_exception
HOLD7_ORDER
PROVIDER_ATTEMPT_BUDGET
```

It must never call `main`, `_run_after_preflight`, preflight functions, invocation-manifest functions, runner import functions, or prospective output functions. The loaded ledger/envelope proves only the behavior of the historical SHA `79af...ca5`; it does not authorize or validate a future prospective harness.

Use a fresh validation-only directory and a local subclass that overrides only `_atomic_write` to inject a deterministic failure on a selected write ordinal. This is local dependency control, not monkey-patching: no class, module global, function object, environment value, or production source is replaced.

Required ledger cases:

| Case | Required durable state | Invoke/fake authority |
|---|---|---|
| intent write fails | no record/file committed | fake count 0 |
| invoking write fails | durable `intent` remains | fake count 0 |
| terminal write fails after return | durable `invoking` remains | fake count 1, consumed |
| terminal write fails after exception | durable `invoking` remains | fake count 1, consumed |
| returned | one record, `returned`, wrapper count 1 | exact returned object |
| known failure | one record, `failed`, wrapper count 1 | identical exception |
| timeout/cancellation/connection | one record, `unknown`, wrapper count 1 | identical propagated failure |
| out-of-order sequence | no new record | fake count 0 |
| duplicate sample | no second record | no additional fake call |
| eighth attempt | rejected before access/call | no additional fake call |
| complete seven | frozen order, seven returned records | `assert_complete` succeeds locally |

Every atomic case must compare both the in-memory state and the last durable JSON bytes. A terminal write failure may not be rewritten as `failed`; the durable `invoking` state is the evidence of an unknown, consumed attempt. No failed case may continue with the next sample.

# 8. Coupled integration

The coupled suite binds:

```text
current llm_complete_rc1
+ private _validation_provider_invoke_once
+ historical _build_provider_call_envelope / AttemptLedger
```

It remains purely local. For each frozen hold7 sample in order:

1. create/validate the expected observation state and sequence;
2. use a frozen stored prompt only as input to `llm_complete_rc1`;
3. pass the historical ledger-backed envelope;
4. pass a zero-argument fake returning a preallocated local string object;
5. assert ledger intent is durable before fake entry;
6. assert ledger invoking is durable before fake entry;
7. assert one fake call, one returned terminal record, exact object identity, and one completed observation state;
8. after seven calls, require frozen sample order and `assert_complete` success.

The fake records an event trace so the harness can compare this exact partial order:

```text
intent durable
→ invoking durable
→ runner begin_provider_attempt
→ fake entered once
→ fake returned/raised
→ terminal durable or terminal-write failure
→ runner complete_sample only on validated success
```

The real wrapper symbol must not be invoked. Static ownership plus direct fake counters and absence of SDK/network objects are required; completion records alone are not call-count evidence.

# 9. Independent fingerprint design

Expected and observed fingerprints use separate code paths and share no calculation helper.

## Expected authority

For the exact order:

```text
P30_NEW_01
QV3_006
P30_NEW_04
QV3_013
P30_NEW_03
QV3_019
P30_NEW_05
```

the expected calculator must:

1. validate immutable artifact SHA `439353...41c3`, byte count `972522`, full document/sample heading grammar, fence closure, sample order, and allowed section successors;
2. extract each stored `Prompt` as the exact raw character slice between structural boundaries, without `.strip()`, normalization, re-rendering, retrieval, or prompt reconstruction;
3. hash only the UTF-8 prompt bytes and never serialize the prompt text to the result;
4. use a separately frozen exact system-prompt literal and record only its SHA256;
5. canonicalize `history_messages=[]` independently with UTF-8, `ensure_ascii=false`, `sort_keys=true`, and `separators=(",", ":")`;
6. use the exact typed frozen scalars in Section 6, not values read back from the runner's fingerprint payload;
7. resolve and hash the frozen wrapper file bytes directly;
8. create the declared `rc1_provider_request_fingerprint_v1` payload and canonicalize it independently with the same explicit JSON encoding rules;
9. record per sample only sample ID, sequence, prompt SHA, expected fingerprint, and non-sensitive authority hashes.

The expected calculator must not call a runner fingerprint helper, import a runner-computed fingerprint value, or share a payload-builder function with the observed path. The implementation note must show separate function definitions and separate inputs.

## Observed authority

For each stored prompt, call current `llm_complete_rc1` with:

- the unmodified frozen protocol;
- the private local fake;
- a capture-only envelope that receives `sample_id`, `sequence`, the 64-character fingerprint, and the opaque `invoke_once` thunk;
- an envelope that validates metadata, records only the fingerprint, calls the thunk exactly once, and returns the exact fake object.

The observed path must not receive or serialize prompt text through the envelope. It must require a lower-case 64-hex fingerprint and verify the fake source/name/object/result do not affect it.

## Wrapper path identity

Before comparison, resolve `openai_complete_rc_uncached_no_retry.__code__.co_filename`; require the exact resolved frozen wrapper path, regular-file status, no unexpected symlink substitution, byte count freeze, and SHA `455ad...cc95`. The expected direct file hash and the runner fingerprint's wrapper hash must refer to the same bytes.

## Decision

Require seven expected/observed equality records in exact order. Missing, duplicate, reordered, malformed, self-derived, short-timeout, or mismatched records fail closed at the first sample. Passing proves only fingerprint correctness for the new instrumented version.

# 10. Stored-answer counterfactual

The stored-answer suite is a separately named part of the same no-API validation run:

```text
stored_answer_counterfactual_count<=1
provider_replay_count=0
```

It must identity-gate the immutable RC2 artifact and v4 harness/result/review before importing current controller authority. It may reuse the v4 fence-aware artifact grammar and eight-phase comparator only after the v4 harness hash passes, but it must not call the v4 `main`, overwrite v4 output, or treat the v4 runner identity as current source authority.

Required eight-phase order:

```text
occurrence_version
activated_audit
polarity_protected_action
action_blocker_removal
non_action_blockers
true_invariants
derived_fields
final_state
```

The suite must build current RC3 controller inputs from immutable stored RC2 answers without retrieval, prompt rendering, provider calls, regeneration, fallback, cache substitution, or answer rewriting. It then compares the complete current projection recursively with the retained deterministic v4 projection.

Pass requires:

- RC2 stored baseline surfaces remain complete for 7/7;
- all eight current RC3 phases complete for 7/7;
- `P30_NEW_03` is the only validated occurrence/action-blocker delta and matches v4 exactly;
- the other six samples have no new authorized delta;
- derived fields, final blockers, decisions, answer/selection identity, attachment/provenance invariants, and control state match v4 exactly;
- operation counts remain provider/network/retrieval/generation/dry-run/replay `0`, with stored-answer counterfactual exactly `1`.

This is a controller counterfactual over stored provider output, not a provider replay or prospective observation.

# 11. Protection checks

Protection is evaluated through the same generic v4-derived comparator for every sample. Sample-specific assertions may add rejection checks but may never authorize a delta.

Required protections:

- `P30_NEW_03` retains the exact v4 occurrence key, unique activated audit, hard-to-non-hard polarity transition, removal-only action codes, no added codes, unchanged non-action blockers, true invariants, derived fields, and final mechanical decision;
- `QV3_019` retains genuine positive management-action and all other frozen blockers;
- `P30_NEW_05` retains structured, scope, typed, relation, genuine-action, and automatic-control protection;
- `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, and the remaining non-delta surfaces are not relaxed;
- attachment, canonicalization, selection, raw/selected answer hashes, citation, ClaimUnits, typed support, scope, relation, authority, body streams, trace streams, and transformation counts remain frozen;
- automatic-control occurrences are never authorized as deltas;
- `automatic_control_decision_emitted=false` for all seven samples;
- retry, regeneration, fallback, cache read/write, and cache substitution remain zero;
- no sample ID, answer literal, prefix, substring, fuzzy code match, or reordered blocker list can grant a change.

The result must record each protection as completed/failed/unstarted. A failure stops before later protection or interpretation checks and cannot be waived as new-version behavior.

# 12. Artifact schema

The future harness and result use one schema for pass and failed-closed outcomes. Minimum top-level fields:

```text
schema_version
stage
logical_version
status
first_failure
frozen_validation_run_id
approved_and_observed_identities
operation_counts
completed_layers
failed_layer
unstarted_layers
static_source_validation
runner_fake_cases
timing_cases
historical_ledger_authority
ledger_cases
coupled_integration
fingerprint_records
stored_answer_counterfactual
protection_checks
interpretation_boundary
```

Per fake/timing/ledger case, record:

```text
case_id
status
expected_fake_count
observed_fake_count
expected_observation_state
observed_observation_state
return_identity_check
exception_identity_check
expected_durable_ledger_state
observed_durable_ledger_state
first_failure
```

Per fingerprint sample, record only non-sensitive data:

```text
sequence
sample_id
prompt_sha256
system_prompt_sha256
history_messages_sha256
wrapper_source_sha256
expected_request_fingerprint
observed_request_fingerprint
status
```

Never record raw prompt, system prompt, answer beyond already immutable artifact references, credential names/values, endpoint, headers, environment values, SDK request objects, or exception representations that may contain sensitive context. Exceptions are recorded through allowlisted local class/code labels and identity booleans only.

Proposed future result location:

```text
results_v3/min_exec_v1/
prospective_RC3_hook_instrumented_v1_no_API_validation_<frozen_validation_run_id>/
```

Within it, the future execution may create only a frozen manifest, atomically updated case-state file, ledger-case files, and final validation result declared by the implementation note. The versioned final result may be named:

```text
min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_result.md
```

The directory and all result files must be absent before the one authorized execution. None is created in this planning stage.

# 13. Execution and stop contract

Future execution contract:

```text
harness_process_count=1
validation_run_count=1
api_count=0
provider_count=0
network_count=0
retrieval_count=0
generation_count=0
dry_run_count=0
provider_replay_count=0
stored_answer_counterfactual_count<=1
rerun_count=0
```

Before any project-module import, the harness must:

1. require a lower-case approved self SHA256 CLI value and verify its own raw bytes;
2. verify the approved plan, support note, current runner, historical harness, wrapper, protocol, controller/taxonomy/evaluation closure, SDK/runtime, immutable artifact, and v4 reference identities;
3. verify the validation run ID, output path, temp siblings, and result path are fresh and absent;
4. verify the harness source declares no API/provider/network/retrieval/generation entry and no credential/endpoint reads;
5. verify the operation budget and layer order;
6. stop with operation counts zero on any identity/preflight failure.

After pre-import gates, the harness dynamically loads only the required frozen modules. It must never call the runner or historical harness `main`, `async_main`, `run_records`, retrieval functions, prospective preflight, or real wrapper.

Layer order is fixed:

```text
static_source
→ runner_fake
→ timeout_cancellation
→ historical_ledger
→ coupled_integration
→ independent_fingerprint
→ stored_answer_counterfactual
→ protections
→ interpretation
```

The first failed assertion atomically publishes the common failed-closed schema, preserves completed layers and durable ledger evidence, marks the current layer failed and later layers unstarted, then terminates. It must not retry, rerun, restart, modify code, patch-and-continue, skip a failed case, or overwrite a historical/result path.

All manifest, case-state, ledger, and final-result writes use a fresh sibling temp file followed by `os.replace`. A temp or final-path collision fails closed. A write failure cannot be treated as a validation pass. Terminal ledger-write failure preserves the last durable `invoking` bytes and stops immediately.

# 14. Implementation scope

The next implementation-only stage may create exactly the independently versioned validation artifacts approved there, with at least:

```text
results_v3/min_exec_v1/
validate_prospective_RC3_hook_instrumented_v1_no_API.py

results_v3/min_exec_v1/
min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_implementation_note.md
```

It must not create the result directory or execute the harness. It must not modify:

```text
run_evidence_constrained_path_tests_v3.py
results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py
lightrag/llm/openai.py
controller/taxonomy/evaluation/protocol/data/prompt files
immutable RC2 artifact
v4 harness/result/review
historical plans/notes/results
```

The validation harness may contain:

- a pre-import identity gate and atomic validation-result writer;
- deterministic source/call projection logic;
- local fake callables and event traces;
- a validation-local ledger subclass for write-failure injection;
- an independent expected-fingerprint calculator;
- capture-only envelopes;
- strict immutable artifact parsing;
- current-controller stored-answer comparison against v4;
- no secret, provider, network, retrieval, generation, or prospective execution entry.

The implementation note must record all final hashes, exact imports, no-top-level-side-effect evidence, complete case inventory, output schema/path, manual no-API command template, operation counts zero, and implementation-only readiness. A separate static review/hash-freeze stage must follow implementation before any harness execution.

Proposed later artifacts, not created during implementation, include:

```text
min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_static_review.md
prospective_RC3_hook_instrumented_v1_no_API_validation_<frozen_validation_run_id>/
min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_completion_review.md
```

# 15. Readiness decision

The design specifies frozen authorities, a scoped static reachability review, a complete runner fake matrix, separated timing protocols, historical-ledger ownership, coupled local binding, independent seven-sample fingerprint paths, stored-answer v4 regression, safety protections, one-schema result publication, and exactly-once stop rules. No old-runner equivalence or provider authority is required or implied.

```text
ready_for_bounded_prospective_RC3_hook_instrumented_v1_no_API_validation_harness_implementation_only
```

This is readiness only to create the validation harness and implementation note. It is not test execution, harness execution, stored-answer counterfactual execution, replay, provider, network, prospective observation, or API readiness.
