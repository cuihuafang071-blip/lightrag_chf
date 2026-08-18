# Prospective RC3 provider outbound hook no-API validation plan

## 1. Stage

Stage: `prospective_RC3_provider_outbound_hook_no_API_validation_plan_only`.

This document plans validation of the new runner-owned provider hook, harness ledger, default path, request fingerprints, stored-answer counterfactual behavior, and safety protections without any real provider call.

This stage performs planning only. It does not modify source, import or execute Python, compile, test, invoke a harness, call an API/provider, retrieve, generate, dry-run, replay, create a prospective run directory, or perform manual scoring.

## 2. Reviewed identities

Read-only identities confirmed in this planning stage:

| Artifact | SHA256 |
| --- | --- |
| current runner | `e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2` |
| current prospective harness | `79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5` |
| hook implementation note | `e86594e0946ef33de657bfcbd475f877ead342f6f382856658777f4afed99eb3` |
| hook design plan | `644065403df744177bca49454ec318e85782ebfab8e8d04d8d156cd555e21c72` |
| provider wrapper | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` |
| v4 replay harness | `de529d9e87cd0e3fa818094e7f2b7a38d0836eaeb5f88dcdfa0f77745dbca13d` |
| v4 replay result | `31493b6dd82f0b9b4d92af1057b4432bf8e06a873696bc5358ef76c95f104527` |
| v4 completion review | `b3a412e919df44e152400bea090fa3be97093f708429c4529869e75af6904f57` |

Immutable RC2 provider artifact:

```text
results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md
bytes=972522
SHA256=439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3
```

The v4 result remains a passed historical counterfactual result only. It is not evidence that the hook or new runner has been validated.

## 3. Old-runner authority

Required old-runner content identity:

```text
SHA256=960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
```

Read-only authority search found no exact source bytes for that hash:

- repository `HEAD` is commit `56b6f9d3868a1d7cc178ea920f69e8ac7f595478`;
- `HEAD:run_evidence_constrained_path_tests_v3.py` and the index both use Git blob `3e7547efa3b3e57f3aba18f5f6eccf43e8af5e15`;
- that blob's content SHA256 is `49eca7c428fec6033bd1f303ab0cfcef0b06e5f72114216b50b43649681c938e`, not the required old hash;
- no branch or tag version matched;
- no reflog commit version matched;
- no unreachable Git blob matched;
- no separate repository frozen/backup source file was found.

The v1/v2/v3/v4 replay harnesses and results record the target SHA and prove that those historical executions observed it. They do not embed the runner bytes and therefore are not source authority. The implementation note's description and the known hook diff are also not independent byte authority. Reconstructing an old file by reversing the current edit would be circular and is prohibited as an equivalence oracle.

Consequences while the exact old bytes remain unavailable:

1. old/new normalized AST comparison cannot be authoritative;
2. old/new default `hook=None` control-flow and wrapper-argument equivalence cannot be established;
3. seven-sample old request projection cannot be independently derived from old source;
4. the exact semantic diff from old to new cannot be independently reproduced;
5. a new runner cannot inherit the v4 source-equivalence claim.

The validation chain must stop until an immutable existing file or Git object with the exact SHA is located and independently hashed. A report containing only the hash is insufficient.

## 4. Validation feasibility

Three validation classes have different feasibility:

| Class | Current feasibility | Reason |
| --- | --- | --- |
| harness-only fake thunk | feasible after a separately authorized validation harness exists | `_build_provider_call_envelope` accepts an opaque local thunk and `AttemptLedger` accepts a validation-only path |
| runner-owned thunk integration | not fully feasible | calling the current runner thunk reaches the real frozen wrapper; no local fake seam exists and monkey-patching is forbidden |
| default `hook=None` old/new equivalence | not feasible now | current runner lacks a local fake seam and exact old source bytes are unavailable |

Harness-only tests can validate envelope and ledger behavior but cannot prove that runner guard state, `begin_provider_attempt`, timeout placement, return identity, and exception identity are correctly bound to a fake outbound call.

Static inspection can establish source shape, but it cannot replace the runner-owned integration cases. Stored-answer counterfactual comparison can validate controller outputs, but it cannot prove provider-call default-path equivalence.

## 5. Test-seam decision

A validation-support seam is necessary, but it must not be implemented while the old-source authority prerequisite is unresolved.

After exact old bytes are recovered and separately frozen, the narrowest acceptable seam is a private keyword accepted only by direct calls to `llm_complete_rc1`, conceptually:

```text
_validation_local_provider_invoke_once: ProviderInvokeOnce | None = None
```

Contract:

- it is not propagated through `parse_args`, `async_main`, `run_records`, CLI, harness API execution, or environment variables;
- production default is `None` and continues to close over the real wrapper;
- a non-`None` value may only be a pure local zero-argument async fake;
- the fake receives no prompt, system text, history, credential, endpoint, header, model, scalar, request object, or mutable payload;
- request fingerprinting and runner guard logic still execute in the production function;
- the same `begin_provider_attempt`, timeout, envelope validation, and `complete_sample` code is exercised;
- no global wrapper replacement, monkey-patch, context variable, import substitution, or network interception is used;
- the seam is private, validation-only, separately implemented, statically reviewed, and identity-frozen;
- any propagation into production entry points is a stop condition.

The validation fake may increment a local counter, return a preallocated object, raise a preallocated `BaseException`, await cancellation/timeout triggers, or assert it received zero arguments. It must have no SDK or network dependency.

This seam enables runner-owned integration tests and new-runner default-`None` mechanics with a local fake. It does not by itself solve old/new equivalence; that additionally requires the exact old source for normalized AST and request-call projection comparison.

## 6. Static validation

The future versioned validation harness must perform identity gates before importing current or validation-support authority. Static checks must then establish:

1. exactly one `openai_complete_rc_uncached_no_retry` call expression exists in `llm_complete_rc1`;
2. only `parse_args → async_main → run_records → llm_complete_rc1` propagates the production envelope;
3. the validation-only fake seam occurs only in `llm_complete_rc1` and nowhere in CLI/async entry propagation;
4. the one-shot guard changes state before `begin_provider_attempt` and wrapper/fake entry;
5. timeout surrounds only the chosen real/fake zero-argument invoke call;
6. prompt and provider values are captured only by runner-owned closure;
7. the envelope signature contains only sample ID, sequence, fingerprint, and thunk;
8. returned-object comparison uses `is`;
9. raised-exception comparison uses `is` and catches `BaseException`;
10. `complete_sample` is after successful envelope validation;
11. wrapper source remains byte-identical and uses `max_retries=0`;
12. retry, fallback, regeneration, and cache paths remain absent/zero;
13. no global replacement, monkey-patch, context variable, or environment-selected hook exists.

Once the old source is recovered, a structural comparator must parse both exact files and compare normalized function projections. Local-variable extraction of unchanged system prompt/history is allowed only when the normalized values and wrapper arguments are exactly equal. Unknown, ambiguous, extra, reordered, or unrecognized control flow fails closed.

## 7. Fake-call matrix

The exactly-once no-API validation must cover at least this deterministic matrix:

| Case | Expected fake calls | Expected durable ledger/result |
| --- | ---: | --- |
| envelope returns without thunk | 0 | runner contract failure; no completion |
| envelope raises preallocated exception without thunk | 0 | same exception object; pre-provider failure |
| exactly one successful call | 1 | `returned`, count `1`, identical returned object |
| second thunk call after return | 1 | second call rejected before fake; contract failure |
| first call raises, second attempted | 1 | second rejected; original attempt consumed |
| envelope substitutes equal string | 1 | return-identity failure |
| envelope wraps exception | 1 | exception-identity failure |
| envelope swallows exception and returns | 1 | swallowed-failure contract rejection |
| known local fake failure | 1 | `failed`, same exception rethrown |
| timeout | 1 | `unknown`, consumed, no retry |
| cancellation during fake await | 1 | `unknown`, consumed, no retry |
| connection-ambiguity fake exception | 1 | `unknown`, consumed, no retry |
| intent atomic write failure | 0 | no durable intent and no fake call |
| invoking atomic write failure | 0 | durable `intent`; no fake call |
| terminal atomic write failure after return | 1 | durable `invoking/count=0`; stop, unknown/consumed |
| terminal atomic write failure after exception | 1 | durable `invoking/count=0`; stop, unknown/consumed |
| out-of-order sequence | 0 | reject before fake |
| duplicate sample intent | 0 additional | reject duplicate before fake |
| eighth attempt | 0 additional | reject before fake |

Filesystem fault injection must be explicit and local, not monkey-patching: use a validation-only ledger subclass/test double that delegates selected writes to the real atomic writer and deterministically fails a declared write number. For the terminal-failure case, the first two writes must reach a validation-only file so the validator can read back durable `invoking/count=0`.

All fake-call counts come from the local fake itself, never from sample loops or completed records.

## 8. Default-path equivalence

Default `hook=None` equivalence requires two independent layers after old-source recovery:

### Exact old/new source projection

Parse the exact old and new runner sources and compare normalized projections of:

- system prompt and history values;
- observation-state begin/complete ordering;
- timeout value and lexical boundary;
- wrapper callable identity;
- every positional and keyword wrapper argument;
- successful return path;
- exception propagation;
- the post-return handoff to `raw_alias_answer`.

Only the added fingerprint, thunk guard, optional envelope branch, and validation-support seam may differ. Any other normalized difference fails closed.

### New-runner behavioral local fake

Using the private support seam with `provider_call_envelope=None`, require exactly one fake call, identical return object, identical exception object, same begin/complete order, and timeout behavior. This confirms the new default mechanics but does not substitute for the old-source projection.

The old runner must not be dynamically modified or monkey-patched to accept a fake. If exact old bytes cannot be recovered, the combined equivalence claim cannot pass.

## 9. Fingerprint equivalence

For each of the seven frozen samples, use the immutable RC2 artifact's strictly parsed `Prompt` section as the stored prompt authority. Do not rerun retrieval or rebuild prompts from mutable data.

The validation harness must:

1. identity-gate the artifact bytes/hash and strict seven-sample grammar;
2. extract each prompt without normalization;
3. derive the expected legacy wrapper-request projection from the recovered old source and frozen RC1 protocol;
4. call the new `llm_complete_rc1` through the private local fake seam and capture only the emitted fingerprint from an envelope;
5. independently construct canonical fingerprint bytes from the stored prompt, old request projection, frozen wrapper hash, and declared schema;
6. require exact SHA256 equality for all seven;
7. require exact sample order and one fingerprint per sample;
8. prove the fingerprint contains hashes/scalars only and no raw prompt, credential, endpoint, header, or environment value.

Without recovered old source, step 3 has no independent authority; seven-sample fingerprint equivalence must remain unresolved rather than compare the new implementation to itself.

## 10. Counterfactual replay

Create a new versioned stored-answer counterfactual validator/result; never reuse or overwrite v4 paths. It must pre-import gate the immutable RC2 artifact, v4 result/review, new runner, unchanged controller/taxonomy/evaluation/protocol/wrapper, and its own approved hash.

Using the six answer fields and strict artifact parser already established by v3/v4, it must feed immutable RC2 provider answers through the new runner/current RC3 authority without calling a provider. The new comparator result must be recursively identical to the accepted v4 result for all relevant RC2 baselines, RC3 phases, blocker deltas, derived fields, final decisions, and automatic-control state.

Required outcome:

- RC2 baseline reproduction `7/7`;
- RC3 counterfactual completion `7/7`;
- `P30_NEW_03` remains the sole occurrence/action-blocker delta;
- the same exact semantic and boundary codes are removal-only;
- the other six samples have no newly authorized occurrence/action delta;
- first mismatch is null;
- API/provider/retrieval/generation/dry-run counts are zero;
- only this explicitly authorized stored-answer counterfactual count is one.

This result remains a counterfactual of stored provider output, not a provider observation or default-path proof.

## 11. Protection regression

The new versioned comparator must explicitly require:

- QV3_019 retains genuine positive management-action protection;
- P30_NEW_05 retains structured, typed, scope, relation, and genuine-action/non-action blockers;
- P30_NEW_01, QV3_006, P30_NEW_04, and QV3_013 are not newly released;
- attachment, answer, selection, citation, typed, scope, relation, authority, and canonicalization identities remain frozen;
- no automatic-control occurrence is authorized as a delta;
- `automatic_control_decision_emitted=false` for all seven;
- no fake/local validation seam can affect controller input or answer selection.

Any fourth attachment/provenance delta, protected blocker removal, answer transformation, or automatic-control emission fails immediately.

## 12. Versioned artifacts

After old-source recovery and separate stage authorization, proposed versioned files are:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_old_runner_authority_manifest_v1.md
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_provider_outbound_hook_validation_support_implementation_note_v1.md
results_v3/min_exec_v1/validate_prospective_RC3_provider_outbound_hook_no_API_v1.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_provider_outbound_hook_no_API_validation_result_v1.md
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_provider_outbound_hook_stored_answer_counterfactual_result_v1.md
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_provider_outbound_hook_no_API_validation_completion_review_v1.md
```

The validation-support implementation stage may modify only the current runner and create its note. The validation-harness stage creates its own harness and notes/results only under separately approved paths. Historical replay and prospective files remain immutable.

All execution results must use temp siblings plus `os.replace`, require final paths absent, use one frozen run ID, and retain failed-closed partial audit without rerun.

## 13. Stop conditions

Stop before validation-support implementation if the exact old runner bytes and independent SHA cannot be recovered.

Later stop conditions include:

- validation seam reaches CLI, `async_main`, `run_records`, prospective API harness, or environment selection;
- fake receives prompt/provider data or can mutate payload;
- real wrapper, SDK client, network, credential, endpoint, retrieval, or prospective run directory is touched;
- any monkey-patch/global replacement/context variable is required;
- fake call count is inferred rather than directly recorded;
- old/new normalized wrapper-call projections differ or are ambiguous;
- any of seven fingerprints differs or is self-derived without old authority;
- ledger terminal-failure durable state is not `invoking`;
- retry/fallback/cache count is nonzero;
- stored-answer result differs from v4 or protection regresses;
- automatic control becomes true;
- a proposed output already exists or a historical file would be overwritten;
- any phase would need a rerun, repair, or expanded scope.

## 14. Staged execution boundary

Because old authority is currently missing, an authority-recovery and read-only freeze review is a mandatory stage zero. Only after it passes may the following separately authorized stages occur:

```text
exact old-runner authority recovery/freeze review
→ validation-support seam implementation
→ validation harness implementation
→ static review and hash freeze
→ exactly-one no-API validation execution
→ read-only completion review
```

The exactly-one validation execution must run once, without retry or regeneration, in a fresh validation-only directory. It must have API/provider/generation counts zero and must not create the prospective observation directory. Failure stops the chain; no automatic rerun or continuation is permitted.

None of these later stages is authorized by this plan, and none may be merged with API/preflight/provider execution.

## 15. Readiness decision

```text
provider_outbound_hook_no_API_validation_plan_unresolved_stop
```

The fake-call, support-seam, counterfactual, protection, artifact, and staged-validation designs are specified, but the exact old-runner source authority required for default-path and seven-sample legacy request equivalence is unavailable. Proceeding to seam implementation would create validation machinery before its primary comparison authority exists. The chain must remain stopped until exact bytes with SHA256 `960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3` are independently recovered and frozen.
