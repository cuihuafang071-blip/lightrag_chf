# Prospective RC3 provider outbound hook design plan

## 1. Stage

Stage:

```text
prospective_RC3_provider_outbound_hook_design_plan_only
```

This document designs a narrow, explicit, auditable provider outbound hook for the frozen evidence-constrained runner. It does not implement the hook, modify any source, execute Python/import/py_compile/tests/harness, call an API/provider, retrieve, generate, dry-run, replay, or perform manual scoring.

The design boundary is strict: prompt construction, retrieval, provider payload, timeout, model, wrapper, citation handling, detector/controller processing, attachment/canonicalization, answer selection, sample scope, and sample order must remain semantically unchanged.

Current read-only identities relevant to this design are:

| Artifact | SHA256 |
| --- | --- |
| `run_evidence_constrained_path_tests_v3.py` | `960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3` |
| `lightrag/llm/openai.py` | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` |
| `results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py` | `4d0815dbcf4d2a594ca290c1d7d42def5f3626f973e30ab32e3f0f4dc57251ba` |
| `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hold7_API_observation_plan.md` | `5024eee935bfd834d13e02a3add6f23b941f2752881e7e1485a74177c0bdced5` |

## 2. Current blocker

The prospective harness has an atomic ledger state machine but cannot bind it to the real outbound call. The runner owns the entire method chain and directly calls the dedicated provider wrapper. It exposes no callback/hook parameter at `async_main`, `run_records`, or `llm_complete_rc1`.

The two previously approved integration routes therefore fail today:

1. If the harness calls the wrapper directly, it must reproduce prompt/retrieval/post-response orchestration, which would create a second method chain and break semantic identity.
2. If the harness calls the runner normally, it cannot wrap the internal outbound call or persist an intent immediately before that call.

Monkey-patching the imported wrapper, replacing a module global, using a context variable, or injecting behavior through environment variables would make ownership implicit and is prohibited. The blocker is an absent explicit interface, not an absent retry setting.

## 3. Existing call chain

The current provider path is exactly:

```text
async_main
→ run_records
→ llm_complete_rc1
→ openai_complete_rc_uncached_no_retry
→ AsyncOpenAI.chat.completions.create
```

Static source anatomy:

- `async_main()` begins at runner line 7373 and calls `run_records()` at line 7406.
- `run_records()` begins at line 5630, enumerates records with one-based `run_index` at line 5693, and finishes prompt construction at lines 5828–5836.
- At lines 5855–5860, `run_records()` calls `llm_complete_rc1()` with the complete `prompt`, `record.question_id`, frozen protocol, and internally created observation state.
- `llm_complete_rc1()` begins at line 5596. The actual wrapper invocation is runner lines 5605–5625.
- The wrapper constructs `AsyncOpenAI(max_retries=0, timeout=timeout)` at wrapper lines 216–221 and makes the single `chat.completions.create()` call at lines 228–241.

At the hook boundary, all required binding data already exist without inspecting answer content:

| Datum | Availability |
| --- | --- |
| sample ID | `record.question_id` is available before the call |
| sequence | `run_index`, one-based and fixed by record order, is available |
| prompt | complete rendered prompt is available before `llm_complete_rc1()` |
| model/parameters | frozen `RC1GenerationProtocol` is available |
| system prompt/history | fixed values are assembled inside `llm_complete_rc1()` |
| wrapper | exact imported `openai_complete_rc_uncached_no_retry` callable is available |

`RC1ObservationState` cannot be the atomic ledger because it:

- stores only two in-memory lists;
- appends the attempted sample before the wrapper but performs no atomic persistence;
- has no `intent`, `invoking`, `returned`, `failed`, or `unknown` durable states;
- cannot preserve timeout/connection ambiguity after process interruption;
- is constructed internally by `run_records()` at lines 5678–5680;
- is not accepted from `async_main` or an external harness;
- counts logical runner attempts, not independently proven wrapper invocations.

It should remain as a secondary runner consistency audit, but it must not become the prospective ledger authority.

## 4. Interface alternatives

### Alternative 1 — raw payload callback

Pass model, prompt, credentials, and generation parameters to a callback that calls the wrapper itself.

Decision: reject. It exposes sensitive/provider configuration, lets the callback mutate payload fields, and transfers wrapper ownership out of the runner.

### Alternative 2 — before/after observer events

Emit observer notifications around the existing wrapper call.

Decision: reject. An observer cannot atomically authorize the actual call, prevent a second wrapper invocation, or prove that the call occurred between its durable records.

### Alternative 3 — implicit/global interception

Replace the imported wrapper, use a context variable, or select behavior from an environment variable.

Decision: reject. Ownership becomes implicit, import-order dependent, and difficult to identity-gate; these mechanisms are explicitly prohibited.

### Alternative 4 — one-shot envelope over a runner-owned thunk

The runner creates a zero-argument async thunk that closes over the unchanged wrapper and every original argument, then optionally hands only that thunk plus non-sensitive binding metadata to an explicit envelope.

Decision: recommend. The runner retains payload construction and wrapper ownership; the harness gains an exact durable boundary around the only permitted invocation.

## 5. Recommended one-shot envelope

### Conceptual types and signatures

The future runner should define a narrow callable contract equivalent to:

```text
ProviderInvokeOnce := async callable () -> str

ProviderCallEnvelope := async callable (
    sample_id: str,
    sequence: int,
    request_fingerprint: str,
    invoke_once: ProviderInvokeOnce,
) -> str
```

The runner propagation contract should be conceptually equivalent to:

```text
parse_args(argv: ordered string sequence | None) -> Namespace

async_main(
    *,
    argv: ordered string sequence | None = None,
    provider_call_envelope: ProviderCallEnvelope | None = None,
) -> None

run_records(
    ...existing arguments unchanged...,
    provider_call_envelope: ProviderCallEnvelope | None = None,
) -> list[EvidenceQuestionResult]

llm_complete_rc1(
    prompt: str,
    *,
    sample_id: str,
    sequence: int,
    protocol: RC1GenerationProtocol,
    observation_state: RC1ObservationState,
    provider_call_envelope: ProviderCallEnvelope | None = None,
) -> str
```

These are interface specifications, not implementation code. The existing CLI remains `async_main(argv=None, provider_call_envelope=None)`. The prospective harness may, only after its complete pre-import gate, dynamically import the runner and call the same entry with the frozen runner argv and its explicit envelope. Accepting an argv sequence is necessary because the harness's own `sys.argv` is not the runner's CLI argv and must not be rewritten globally.

### Runner-owned request and thunk

Inside `llm_complete_rc1`, the runner must assemble the wrapper arguments exactly once from the same existing local values. It then creates `invoke_once`, a zero-argument async thunk whose closure contains:

- the original `openai_complete_rc_uncached_no_retry` callable;
- exact model and rendered prompt;
- unchanged system prompt and empty history list;
- provider inputs without exposing them to the envelope;
- exact temperature, top-p, maximum tokens, stream, seed, penalties, stop, `n`, and timeout values.

The envelope receives neither the prompt nor a mutable request/payload object. It cannot supply alternate wrapper arguments, model, endpoint, credential, timeout, or response processor. It receives only sample ID, sequence, a non-sensitive fingerprint, and the opaque zero-argument thunk.

### Request fingerprint

Immediately before thunk creation, the runner computes a versioned SHA256 over canonical UTF-8 JSON using `ensure_ascii=false`, `sort_keys=true`, and `separators=(",", ":")`. The canonical payload contains only:

```text
schema_version
model
prompt_sha256
system_prompt_sha256
history_messages_sha256
temperature
top_p
max_tokens
stream
seed
frequency_penalty
presence_penalty
stop
n
timeout
wrapper_source_sha256
```

Raw prompt/system text, credentials, endpoint values, headers, and environment values are excluded. Sample ID and sequence are separately bound envelope arguments and ledger fields. The fingerprint is evidence of the request surface; it is not authorization to alter that surface.

### One-shot guard and response identity

The runner-owned thunk must set its invocation guard before entering the wrapper. The first thunk call may invoke the wrapper once. Every later thunk call fails before wrapper entry, including a second call after timeout or exception.

After the envelope returns, `llm_complete_rc1` must require all of the following:

- thunk invocation count is exactly `1`;
- the wrapper returned successfully if the envelope claims success;
- the envelope's returned `str` is the exact object returned by the thunk, not a replacement or rewritten value;
- no wrapper exception was swallowed and replaced with content.

Envelope return with zero thunk calls, more than one thunk call, altered/substituted content, or swallowed wrapper failure is fail-closed. `observation_state.complete_sample()` occurs only after these checks pass. The guard state remains local to one sample call and is never selected by sample ID or answer content.

## 6. Default-path equivalence

When `provider_call_envelope is None`, `llm_complete_rc1` directly awaits the same local `invoke_once` thunk once. That thunk calls the same imported wrapper with the same positional/keyword arguments and keeps the existing `asyncio.timeout(protocol.timeout_seconds)` around only the wrapper call. No envelope code, ledger, or external callback runs.

Required equivalence invariants are:

- retrieval functions, order, top-k values, reranking, and prompt construction are untouched;
- system prompt, history, model, generation payload, wrapper, and timeout are byte/value identical;
- raw wrapper return becomes `raw_alias_answer` unchanged;
- citation, alias, detector/controller, typed/scope/relation, boundary/action, attachment, canonicalization, and selection flows are untouched;
- no retry, fallback, regeneration, cache read/write, or cache substitution is added;
- hold7 membership and order are untouched;
- existing non-RC1 callers retain behavior through an optional parameter defaulting to `None`;
- existing CLI `main()` still reaches `async_main()` with no hook.

The thunk is a call-boundary guard, not a new provider abstraction or transformation layer. Default-path equivalence must later be demonstrated; it must not be assumed merely from the small diff.

## 7. Atomic ledger binding

The future prospective harness supplies the envelope after all preflight identities pass. For each call, the envelope must execute exactly:

```text
verify sample_id == frozen_order[sequence - 1]
→ verify sequence, no prior intent, and remaining budget
→ atomically write intent
→ atomically write invoking with wrapper_invocation_count=0
→ await invoke_once exactly once
→ atomically write returned, failed, or unknown
→ return the exact thunk result only for returned
```

The runner's thunk guard changes its private invocation count to `1` before wrapper entry. The envelope's ledger records the resulting invocation evidence without inferring from loop count, completed samples, response count, or post-response artifacts.

Binding rules:

- any ledger write failure before `invoke_once` prevents provider entry;
- second intent for a sample, second thunk call, out-of-order sequence, or eighth intent terminates the process before any further provider call;
- timeout, cancellation during I/O, connection ambiguity, or inability to know remote request state is `unknown` and consumes the attempt;
- a known wrapper/provider failure is `failed` and consumes the attempt;
- a successful wrapper return is durably `returned` before the envelope returns it;
- failure to persist the terminal state after wrapper entry leaves the last durable state at `invoking`, is interpreted as unknown/consumed, and prohibits retry;
- no remaining sample is attempted after the first failure.

The envelope must sanitize failure classification. It may record an allowlisted error class/code but must not serialize exception `repr`, credentials, endpoint values, headers, request objects, or secret-bearing messages. Wrapper exceptions continue through the runner after safe ledger classification; they are not converted into alternate answers.

## 8. Failure semantics

| Condition | Required outcome |
| --- | --- |
| envelope returns without thunk call | fail closed; provider invocation count `0`; no sample completion |
| envelope raises before thunk call | fail closed; no provider call; stop the run |
| second thunk call | reject before second wrapper entry; stop; first attempt remains consumed |
| wrapper returns once | persist `returned`, return the identical object, continue post-response chain |
| known wrapper/provider exception | persist `failed`, re-raise safely, stop |
| timeout/connection ambiguity/cancellation during call | persist `unknown`, consume attempt, stop |
| ledger intent/invoking write fails | no provider call; stop |
| ledger terminal write fails | stop; durable `invoking` means unknown/consumed; no retry |
| envelope returns altered value | fail closed before `complete_sample` or post-response processing |
| sequence drift, duplicate intent, or attempt 8 | fail before provider entry |

The runner must never call the envelope outside the frozen RC1 provider route. The non-RC1 legacy `llm_complete()` route does not gain hook authority and remains inaccessible under the prospective preflight contract.

## 9. Minimal modification scope

### Required propagation

The narrowest viable propagation is:

```text
async_main(optional argv, optional envelope)
→ run_records(optional envelope)
→ llm_complete_rc1(sequence, optional envelope)
```

`run_records` must pass the existing `run_index` as sequence. `llm_complete_rc1` alone owns thunk creation, guard state, request fingerprint, wrapper invocation, and returned-object validation. No prompt/retrieval/post-response function accepts the hook.

An optional argv parameter at `parse_args`/`async_main` is required for explicit programmatic invocation by the harness; otherwise the harness would have to replace global `sys.argv`, which is an implicit injection mechanism. CLI defaults remain unchanged.

### Future implementation files

The bounded hook implementation should modify at most:

```text
run_evidence_constrained_path_tests_v3.py
results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py
```

It should create a new corresponding implementation note, for example:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_provider_outbound_hook_implementation_note.md
```

The provider wrapper `lightrag/llm/openai.py` does not need modification: it already provides the closed, no-cache, `max_retries=0` one-shot callable. Controller, taxonomy, evaluation, protocol, detector, prompt/data files, and historical artifacts must not change. If implementation discovers that the wrapper or method chain must change, it must stop and return to planning.

No test/result file is authorized by the implementation stage merely because this plan names a later validation chain. Later validation artifacts must receive their own versioned paths and authorization.

## 10. Frozen-identity consequences

The current runner hash is:

```text
960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
```

Adding the explicit interface changes that hash. Consequences are mandatory:

1. The current prospective harness embeds the old runner hash and must fail its identity gate after the runner change.
2. Updating the prospective harness changes its current hash `4d0815dbcf4d2a594ca290c1d7d42def5f3626f973e30ab32e3f0f4dc57251ba` and invalidates its current canonical invocation-manifest hash.
3. The plan identity `5024eee935bfd834d13e02a3add6f23b941f2752881e7e1485a74177c0bdced5` remains historical planning evidence; a later implementation must record how the newly approved identities relate to it.
4. The v4 replay result and completion review remain immutable historical results. They must not be overwritten, reinterpreted as validating the new runner, or rerun in place.
5. The new runner cannot inherit prompt/payload/default-path/counterfactual equivalence merely because the intended diff is narrow.
6. All new no-API validation harnesses, results, and reviews require versioned, fresh paths. Existing v1/v2/v3/v4 replay files and prospective artifacts remain untouched.
7. Only after the no-API chain passes may the new runner, updated prospective harness, new plan/implementation identities, and new invocation manifest be frozen together.

## 11. Required no-API validation chain

After implementation, a separately authorized no-API validation sequence must complete in this dependency order:

1. **Static call-chain review:** confirm only `async_main → run_records → llm_complete_rc1` carries the optional envelope and only `llm_complete_rc1` owns the thunk/wrapper call.
2. **Fake-provider one-shot test:** use an explicit fake callable through an authorized test seam; prove one envelope intent maps to one thunk invocation and one fake outbound call.
3. **Cardinality/failure tests:** cover zero-call return, zero-call raise, exactly one call, second-call rejection before outbound, out-of-order sample, eighth attempt, known failure, timeout, cancellation, and unknown-state persistence.
4. **Default `hook=None` equivalence:** compare old-runner and new-runner frozen local behavior with no network, including wrapper argument capture, return propagation, exceptions, and timeout placement.
5. **Prompt/payload fingerprint equivalence:** prove identical rendered-prompt hash, system/history hashes, wrapper source hash, model, and every generation scalar for all seven stored inputs.
6. **Stored-answer counterfactual equivalence:** replay immutable stored RC2 answers through the new runner's RC3 controller path and require exact equality with the accepted v4 comparator result under a new versioned result path.
7. **Protection regression:** revalidate all seven samples, especially QV3_019 and P30_NEW_05 genuine-action/non-action protections, and require `automatic_control_decision_emitted=false` throughout.
8. **Identity freeze:** freeze new runner/harness hashes, unchanged wrapper/controller/taxonomy/evaluation/protocol/data hashes, fake-test and counterfactual result identities, exact invocation manifest, frozen run ID, and absent prospective output path.
9. **Read-only completion review:** separately review the no-API artifacts and decide only whether a new prospective preflight/execution implementation plan is warranted.

None of these checks is executed or authorized in this stage. Fake-provider tests must not instantiate a real SDK client, read provider secrets, retrieve data remotely, or make any network request.

## 12. Stop conditions

Future implementation or validation must stop if any of the following occurs:

- the hook needs prompt, payload, credentials, endpoint, headers, or mutable request access;
- the wrapper must be copied, modified, replaced, or called outside the runner-owned thunk;
- any prompt/retrieval/controller/detector/citation/canonicalization/selection behavior changes;
- `hook=None` cannot be shown equivalent;
- the envelope can return content other than the exact thunk result;
- zero or multiple thunk calls are not detected fail-closed;
- ledger intent/invoking cannot be durable before provider entry;
- timeout/unknown could be retried or not consume the attempt;
- sample order, model, payload, retry, fallback, or cache contracts drift;
- production globals, monkey-patching, context variables, or environment-selected hooks are introduced;
- historical files would need overwrite or the old v4 result would need reinterpretation;
- a no-API validation identity is missing, duplicated, mutable, or written over an existing path;
- any secret value would be read into, hashed into, or printed by an audit artifact.

Any stop condition returns to a new planning-only stage. It does not authorize a wider production change or provider execution.

## 13. Readiness decision

```text
ready_for_bounded_prospective_RC3_provider_outbound_hook_implementation_only
```

The interface, data ownership, one-shot enforcement, response identity, default path, atomic ledger boundary, failure semantics, minimal propagation, historical identity consequences, and required no-API validation chain are sufficiently specified for a bounded implementation-only stage. This is not API readiness, preflight execution readiness, provider execution readiness, or evidence that the new runner is equivalent before the required no-API validation chain passes.
