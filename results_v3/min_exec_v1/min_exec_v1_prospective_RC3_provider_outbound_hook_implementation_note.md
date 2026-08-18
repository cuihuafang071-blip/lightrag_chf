# Prospective RC3 provider outbound hook implementation note

## 1. Stage

Stage: `bounded_prospective_RC3_provider_outbound_hook_implementation_only`.

The runner-owned one-shot envelope and atomic-ledger binding were implemented under design plan SHA256 `644065403df744177bca49454ec318e85782ebfab8e8d04d8d156cd555e21c72`. Only source editing, read-only hashing, and text-level inspection occurred.

## 2. Files modified and created

Modified: `run_evidence_constrained_path_tests_v3.py` and `results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py`.

Created: `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_provider_outbound_hook_implementation_note.md`.

No wrapper, controller, detector, taxonomy, evaluation, protocol, prompt/data, replay artifact, historical result, or prospective plan was modified.

## 3. Exact diff scope

The runner gained explicit callable aliases, optional argv parsing, optional envelope propagation only through `async_main → run_records → llm_complete_rc1`, existing `run_index` propagation, canonical fingerprinting, a runner-owned thunk, and return/exception identity checks. `complete_sample()` remains runner-owned and follows successful validation.

The harness now freezes the new runner, dynamically imports it only after preflight, passes explicit argv/envelope, and binds the thunk to its atomic ledger. The fixed `OUTBOUND_CALLABLE_UNAVAILABLE` stop was removed. No method-chain code was copied.

## 4. Old and new runner SHA256

- old: `960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3`
- new: `e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2`

The new hash is frozen in the harness; the old hash remains historical.

## 5. Old and new harness SHA256

- old: `4d0815dbcf4d2a594ca290c1d7d42def5f3626f973e30ab32e3f0f4dc57251ba`
- new: `79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5`

The new canonical invocation-manifest SHA256 is `cfeefdfb9802e9202c79532f7fa73ff4ab67fad842d787cd14350ec3892934b1`. It uses unchanged prospective observation-plan SHA `5024eee935bfd834d13e02a3add6f23b941f2752881e7e1485a74177c0bdced5`. These identities do not authorize execution.

## 6. Interface signatures

`ProviderInvokeOnce` is `async () -> str`.

`ProviderCallEnvelope` is `async (sample_id: str, sequence: int, request_fingerprint: str, invoke_once: ProviderInvokeOnce) -> str`.

Propagation is exactly `parse_args(argv=None) → async_main(argv=None, provider_call_envelope=None) → run_records(..., provider_call_envelope=None) → llm_complete_rc1(..., sequence, provider_call_envelope=None)`.

Runner `main()` remains `asyncio.run(async_main())`. The harness passes `argv=RUNNER_ARGUMENT_VECTOR` and the envelope explicitly; it does not replace `sys.argv`.

## 7. Thunk one-shot state

`llm_complete_rc1()` creates one zero-argument async thunk per sample. Its closure holds the original wrapper and all original arguments. State fields are `invocation_count`, `returned_object`, `raised_base_exception`, and `outcome`.

Before observation-state or wrapper entry, the first call sets count `1` and outcome `invoking`. A later call fails before wrapper entry. Success stores the exact returned object and outcome `returned`. Any `BaseException` stores the exact object, sets outcome `raised`, and uses bare `raise`.

## 8. Exact return identity check

Normal envelope completion requires count exactly `1`, outcome `returned`, and `envelope_result is returned_object`. Zero-call return, swallowed failure, equal-but-replaced string, rewritten content, or alternate object fails before `complete_sample()` and post-response processing.

The harness returns the local object obtained directly from `await invoke_once()` without conversion or inspection.

## 9. Exact exception identity check

Zero-call envelope exceptions propagate as pre-provider failures. An envelope exception after thunk return is a contract failure. After a thunk exception, only `envelope_exc is raised_base_exception` is accepted and rethrown; new, wrapped, or substituted exceptions fail. Normal return after a thunk exception also fails.

The harness records `failed` or `unknown`, then uses bare `raise`. If terminal persistence fails, it raises a fixed ledger error; the runner detects exception-identity mismatch and stops.

## 10. Timeout placement

The existing timeout is inside `invoke_once` and surrounds only the unchanged wrapper await. `begin_provider_attempt()` remains before the timeout context. Fingerprinting, envelope checks, and ledger I/O are outside provider timeout. The wrapper receives unchanged `protocol.timeout_seconds`.

No retry, fallback, cache, alternate client, or second timeout path was added.

## 11. Request fingerprint schema

Canonical UTF-8 JSON uses `ensure_ascii=false`, `sort_keys=true`, and `separators=(",", ":")`.

Fields are `schema_version=rc1_provider_request_fingerprint_v1`, `model`, `prompt_sha256`, `system_prompt_sha256`, `history_messages_sha256`, `temperature`, `top_p`, `max_tokens`, `stream`, `seed`, `frequency_penalty`, `presence_penalty`, `stop`, `n`, `timeout`, and `wrapper_source_sha256`.

No raw prompt/system/history, credential, endpoint, header, environment value, request object, or answer enters the fingerprint.

## 12. Default `None` path

With `provider_call_envelope is None`, `llm_complete_rc1()` directly awaits the same local thunk once. No harness/ledger code runs. The same wrapper, model, prompt, system prompt, empty history, provider inputs, generation scalars, timeout, returned object, and exception are used.

Retrieval, reranking, prompt, citation, detector/controller, typed/scope/relation, boundary/action, attachment, canonicalization, selection, retry, fallback, and cache logic were not modified. Equivalence remains unvalidated until the no-API stage.

## 13. Ledger binding

The envelope performs `validate sample/order/budget/fingerprint → atomic intent → atomic invoking(count=0) → await invoke_once once → atomic returned/failed/unknown(count=1) → identical return or identical rethrow`.

Records contain `sequence`, `sample_id`, `request_fingerprint`, `state`, and `wrapper_invocation_count`.

Intent-write failure removes the uncommitted record and prevents provider entry. Invoking-write failure rolls back to `intent` and prevents entry. Terminal-write failure restores `invoking/count=0`; durable state remains `invoking`, treated as unknown/consumed, and execution stops without retry. Timeout/cancellation/connection ambiguity are `unknown`; other wrapper exceptions are `failed`. Classification serializes no exception content.

## 14. No prompt/payload exposure

The envelope receives only sample ID, sequence, fingerprint, and opaque thunk. It receives no prompt, system text, history, model, credential, endpoint, header, generation scalar, request object, response processor, `RC1ObservationState`, or mutable payload.

No monkey-patch, provider-global replacement, context variable, environment-selected hook, or `sys.argv` replacement was introduced. A scoped import-path insertion only resolves identity-gated project imports, is removed after module loading, and does not select provider behavior.

## 15. Static inspection

Text inspection confirmed the approved propagation, unchanged `main()`, unique wrapper call in `llm_complete_rc1`, guard before wrapper, timeout around only wrapper await, `BaseException` storage/rethrow, exact return/exception identity checks, delayed `complete_sample()`, no prompt/provider exposure, post-preflight dynamic import, explicit argv, and atomic sibling-temp plus `os.replace` ledger writes.

The harness adds no run-directory creation. Wrapper SHA remains `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95`. No syntax/import/fake-provider/equivalence/fingerprint/timeout/counterfactual/regression validation was run.

## 16. Operation counts

Python execution, project import, py_compile, test, harness execution, API, provider, retrieval, generation, dry-run, and replay counts are all `0`.

No prospective run directory, ledger artifact, manifest, summary, sample result, provider result, or final output was created.

## 17. Historical artifact preservation

All v1/v2/v3/v4 replay harnesses/results/analyses/reviews, prior prospective plans, and the prehook note remain unchanged. The v4 result is not reinterpreted as validating this runner. New hashes invalidate the old prospective harness/invocation pair. No historical path was overwritten or reused.

## 18. Required next no-API validation

A separately planned chain must cover static unique-call ownership; fake-provider zero/one/second-call and failure/timeout/cancellation cases; exact return/exception identity; ledger terminal-write retention; default `None` behavior against the old runner; seven-sample prompt/payload fingerprint equivalence; stored-RC2 RC3 counterfactual equivalence under a new path; QV3_019/P30_NEW_05 and automatic-control protections; and new runner/harness/validation/plan/invocation/fresh-output identities.

No validation execution is authorized here.

## 19. Readiness

```text
ready_for_bounded_prospective_RC3_provider_outbound_hook_no_API_validation_planning_only
```

The source implementation and static inspection are complete. This is only readiness to plan no-API validation, not test, harness, preflight execution, API, or provider execution readiness.
