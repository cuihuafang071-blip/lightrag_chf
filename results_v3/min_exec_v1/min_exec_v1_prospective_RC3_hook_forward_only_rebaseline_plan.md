# 1. Stage

```text
old_runner_authority_unrecoverable_closure_and_forward_only_rebaseline_plan_only
```

This stage closes the exact-old-runner recovery route and plans a forward-only internal-contract rebaseline for the current hook-instrumented runner. It makes no code change and executes no Python, import, AST inspection, compilation, test, replay, API/provider operation, retrieval, generation, dry-run, baseline, or manual scoring.

Current-stage operation counts:

```json
{
  "python": 0,
  "test": 0,
  "replay": 0,
  "api": 0,
  "provider": 0,
  "retrieval": 0,
  "generation": 0,
  "dry_run": 0
}
```

# 2. Recovery exhaustion evidence

Frozen old-runner target:

```text
old_runner_target_sha256=960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
```

The authorized local recovery search is recorded in:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_old_runner_local_authority_recovery_search_v1.md
observed_sha256=8be2e3678462f16745e5453fded32f20b7e7ff00bbf1e72f30fa0dfacd1626b3
readiness=old_runner_authority_local_recovery_exhausted_stop
```

That search covered all present authorized roots using exact-name, related-name, regular-text signature, editor-history, raw-byte hash, and local-snapshot-list checks. No regular file matched the target SHA256. Two authorized Cursor history roots were absent, and the only permission warnings concerned non-source application cache files; no source-shaped or editor-history authority root was permission-blocked.

Decision: exact old source authority was not recovered. The recovery route is now closed. No later stage may resume search, reverse the hook diff, decompile bytecode, normalize a candidate, or reconstruct source from notes, previews, chat, artifacts, or the current runner unless a new user-authorized authority source is independently supplied.

# 3. Irrecoverable equivalence limitation

The current identities are:

```text
current_runner_path=run_evidence_constrained_path_tests_v3.py
current_runner_sha256=e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2
current_prospective_harness_path=results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py
current_prospective_harness_sha256=79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5
```

Because the exact old source bytes are unavailable, the following claims are permanently unavailable under present evidence:

- byte equivalence between the old and current runner;
- normalized-source, AST, call-projection, or default `hook=None` equivalence to the old runner;
- inheritance of old-runner provider behavior, prompt/payload behavior, timing behavior, exception behavior, or prior execution authority;
- proof that the hook is the only difference from the old source.

The current runner may be validated as a new forward-only version. Such validation cannot backfill, simulate, or imply any old/new equivalence claim.

# 4. Options A/B

## Option A: permanent prospective stop

Permanently stop the prospective RC3 provider-observation route and retain only the completed v4 counterfactual conclusion. This is the lowest-risk option and requires no new validation machinery, but it leaves the implemented one-shot hook and ledger without an independently executed local integration validation and precludes a future bounded provider observation under this method version.

## Option B: forward-only versioned instrumented runner

Treat the current hook lineage as a new instrumented method version, validate its internal contracts without relying on old source, and only after a separately completed validation chain reconsider a newly planned prospective observation.

Option B does not preserve or recreate the old runner. It establishes a new authority chain beginning from the current source and fresh versioned validation artifacts.

| Decision factor | Option A | Option B |
|---|---|---|
| Requires old source | no | no |
| Claims old/new equivalence | no | prohibited |
| Preserves v4 history | yes | yes |
| Validates current one-shot/ledger mechanics | no | yes, through local fake only |
| Supports later prospective planning | no | only after all staged no-API gates pass |
| Authorizes API now | no | no |

# 5. Recommended decision

Recommend **Option B**, under a strict forward-only boundary.

The justification is limited: the current runner and harness have frozen, observable identities; the hook owns a one-shot thunk; the harness exposes a deterministic ledger state machine; the immutable RC2 artifact can supply stored prompts and answers; and the retained v4 result supplies an exact controller/counterfactual regression reference. Those authorities are sufficient to plan internal validation of a new version without invoking the old runner.

Option B is rejected automatically if a future implementation broadens the seam, changes the real provider path, cannot prove zero network access, cannot derive independent fingerprints, or cannot reproduce the v4 controller projection from stored answers.

# 6. New version identity

Proposed logical version literal:

```text
prospective_rc3_hook_instrumented_v1
```

Identity rules:

1. `e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2` is the pre-validation-support source identity and lineage anchor, not an old-runner-equivalent identity.
2. The private validation-support seam will necessarily produce a new runner SHA256. That post-seam SHA, not `e702...73d2`, becomes the frozen executable source identity for the no-API validation result.
3. The version manifest must bind the logical version, exact relative source path, pre-seam SHA, post-seam SHA, wrapper/controller/taxonomy/evaluation/protocol/data/artifact identities, and validation harness/result identities.
4. The existing prospective harness at SHA `79af...ca5` is preserved as historical implementation evidence. It is not an execution authority and must not be silently updated after the runner SHA changes.
5. Any later provider-observation harness must use a new versioned path and new invocation manifest. It may not overwrite or inherit the current harness's never-granted execution permission.
6. The new version is not byte-equivalent or default-path-equivalent to the old runner and cannot inherit old-runner provider performance.
7. Any eventual observation is attributable only to `prospective_rc3_hook_instrumented_v1` and may be described only as a single bounded prospective observation of that new version.

A physical rename is not performed in this stage. A future implementation must decide whether the logical version binds the existing runner path or a separately versioned source path before any edit; it must not duplicate the method chain merely to manufacture apparent independence.

# 7. Forward-only validation authority

The future no-API validation authority is a closed set independent of the missing old runner:

1. the post-seam, hash-frozen `prospective_rc3_hook_instrumented_v1` runner source;
2. the hash-frozen no-retry provider wrapper and SDK/runtime identity, inspected but never called;
3. frozen controller, taxonomy, evaluation, protocol, structured-reader/formatter, detector, prompt/template, question, triples, and paths identities;
4. the immutable RC2 provider artifact, including its strict document/sample grammar, stored prompts, stored answers, SHA256, and byte count;
5. the retained v4 replay result/review as expected controller/counterfactual regression data only;
6. a new versioned validation-support implementation note;
7. a new independently hashed no-API validation harness, result, and completion review.

The validation must distinguish three claims:

- **static source claim:** the prospective RC1 route has exactly one reachable real outbound wrapper call and no retry/fallback/cache path;
- **local behavior claim:** the new runner-owned thunk and harness ledger satisfy the specified fake-call state machine;
- **stored-data regression claim:** current RC3 controller behavior over immutable RC2 inputs matches the retained v4 counterfactual result.

None of these claims is old-runner equivalence. Default `hook=None` may be tested only as an internal property of the new version: it selects the real frozen wrapper branch exactly once. It must not be labeled legacy equivalence.

Static outbound ownership must be scoped to the frozen final-method RC1/RC2/RC3 argument route. The validator must enumerate all provider call sites in the module and prove that legacy cached or non-RC1 routes are unreachable under that frozen route; merely counting one textual wrapper occurrence is insufficient.

# 8. Fake-call validation matrix

The required validation-support seam is private, keyword-only, and local to direct validation calls of `llm_complete_rc1`. Conceptually:

```text
_validation_provider_invoke_once: ProviderInvokeOnce | None = None
```

It must not propagate to `parse_args`, CLI arguments, environment variables, `async_main`, `run_records`, the prospective API harness, global state, context variables, or provider configuration. It receives zero arguments and therefore cannot see prompt, system text, history, model, credentials, endpoint, headers, provider payload, or mutable request state. `None` must retain the current real wrapper closure. A non-`None` value may only select a pure local zero-argument async fake inside the existing runner-owned thunk.

The one-shot guard must transition before `RC1ObservationState.begin_provider_attempt` and before either real or fake outbound entry. The existing timeout remains inside the thunk and surrounds only the selected invoke call. The request fingerprint continues to describe the real frozen provider request and wrapper, never the fake.

Required matrix:

| Case | Expected fake count | Required runner/envelope/ledger result |
|---|---:|---|
| envelope returns without thunk call | 0 | runner rejects zero-call return; sample not completed |
| envelope raises before thunk call | 0 | exact pre-provider exception propagates; no provider attempt |
| exactly one returned object | 1 | same object identity returned; sample completes only after contract checks |
| second thunk call | 1 | second call rejected before fake entry |
| envelope substitutes equal string/new object | 1 | return-identity mismatch fails |
| fake raises preallocated `BaseException` | 1 | envelope and runner rethrow the identical object |
| envelope wraps/replaces fake exception | 1 | exception-identity mismatch fails |
| envelope swallows fake exception | 1 | swallowed-failure contract fails |
| known local failure | 1 | terminal `failed`; no retry |
| timeout during fake await | 1 | terminal `unknown`; attempt consumed; no retry |
| cancellation during fake await | 1 | terminal `unknown`; attempt consumed; no retry |
| connection-ambiguity fake exception | 1 | terminal `unknown`; attempt consumed; no retry |
| `record_intent` atomic write failure | 0 | no fake call; no attempt continuation |
| `mark_invoking` atomic write failure | 0 | durable intent only; no fake call |
| `begin_provider_attempt` failure | 0 | ledger already intent/invoking; terminal failure classification; no fake entry |
| terminal write failure after fake return/raise | 1 | durable `invoking` remains, treated unknown/consumed, immediate stop |
| duplicate sample or second intent | 0 additional | rejected before fake |
| out-of-order sequence | 0 | rejected before fake |
| eighth attempt | 0 additional | rejected before fake |

Fake-call counts must be measured by the fake callable itself, not inferred from sample loops, ledger records, completed samples, or runner output. Ledger write-failure tests may use a validation-harness-local `AttemptLedger` subclass that overrides only `_atomic_write` deterministically; this is not a production monkey-patch and must not alter the production class or module globals.

The validation must additionally prove SDK retry, wrapper retry, application retry, citation retry, regeneration, fallback, cache read/write, and cache substitution are all zero. Any implicit SDK retry that cannot be disabled and audited is a stop condition.

# 9. Fingerprint validation

Fingerprint validation must not call or copy a runner fingerprint helper as expected-value authority. It uses two independent computation paths.

## Expected path

For each of the seven frozen hold7 samples:

1. parse the immutable RC2 artifact with the strict, fence-aware document/sample grammar already frozen by v3/v4;
2. extract the stored `Prompt` payload as an exact character slice, without stripping, rewriting, Unicode normalization, newline conversion, or retrieval regeneration;
3. derive `prompt_sha256` directly from UTF-8 bytes of that slice;
4. take the system-prompt hash and exact typed generation scalars from a separately reviewed and frozen protocol/fingerprint authority manifest for the new version;
5. independently canonicalize `history_messages=[]` using UTF-8, `ensure_ascii=false`, `sort_keys=true`, and `separators=(",", ":")`;
6. hash the frozen real wrapper source bytes directly for `wrapper_source_sha256`;
7. construct the declared `rc1_provider_request_fingerprint_v1` payload independently and hash its canonical JSON bytes.

The expected payload must include exactly:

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

Scalar values and types must be frozen; `null`, integer, float, boolean, string, and list values are not interchangeable.

## Observed path

Call the new runner's `llm_complete_rc1` directly through the private fake seam and a capture-only envelope. Capture only the 64-character request fingerprint passed by the runner; do not expose prompt or provider parameters through the envelope. The fake returns a preallocated object and makes no network call.

## Decision

Require expected and observed fingerprint equality for all seven samples in frozen order. A mismatch, duplicate, missing sample, changed prompt slice, self-derived expected hash, shared expected/observed calculator, or changed wrapper/protocol identity fails closed. This proves internal fingerprint correctness for the new instrumented version only; it does not prove old/new prompt or payload equivalence.

# 10. Stored-answer counterfactual regression

A new versioned no-API validation harness must use immutable RC2 provider answers and the current frozen RC3 controller authority. It must not call retrieval, render a new prompt, call a provider, regenerate an answer, use cache substitution, or overwrite any v4 artifact.

Required design:

1. freeze the immutable artifact path, byte count, SHA256, document/sample grammar, and seven-sample order;
2. use strict structural extraction for all answer fields; old answer-parser behavior is not authority;
3. construct controller inputs from stored RC2 data under the frozen protocol;
4. execute the current RC3 controller path only after all identity gates pass;
5. compare a complete, deterministic projection against the retained v4 result, including occurrence/version, activated audit, polarity/protected action, exact action-blocker removal, non-action blockers, true invariants, derived fields, final state, answer identity, and automatic-control state;
6. write only a new versioned result path with the same schema for pass and fail-closed outcomes.

Required expected result:

- all seven stored-answer cases complete;
- `P30_NEW_03` remains the only occurrence/action-blocker delta;
- its exact changed occurrence/audit/polarity/removal and mechanically derived fields match v4;
- the other six samples have no changed occurrence;
- all final blockers, decisions, answer identities, attachment/provenance invariants, and phase progress match the retained v4 projection exactly.

The v4 result is an expected controller/counterfactual regression reference, not source authority for the current runner and not evidence of prospective provider behavior.

# 11. Protection requirements

All protection checks are fail-closed and apply to the same generic comparator for all seven samples:

- `QV3_019` retains its genuine positive management-action blocker and all other frozen blockers;
- `P30_NEW_05` retains structured, scope, typed, relation, genuine-action, and automatic-control protections;
- `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, and the remaining non-delta surfaces are not relaxed;
- attachment, canonicalization, selection, answer hashes, citation, ClaimUnits, typed support, scope, relation, authority, body streams, trace streams, and transformation identity remain frozen;
- no sample ID, answer literal, substring, prefix, or fuzzy rule may authorize a delta;
- the fake seam cannot affect controller input, answer selection, fingerprint contents, or result interpretation;
- `automatic_control_decision_emitted=false` for all seven samples;
- retry, fallback, regeneration, and cache substitution remain zero.

Any protection regression stops the forward-only chain and cannot be reclassified as an expected new-version difference without a new planning stage.

# 12. Historical artifact preservation

The v4 counterfactual history remains valid under its own frozen execution identity:

```text
v4_status=pass
v4_first_mismatch=null
v4_RC2_reproduction=7/7
v4_RC3_counterfactual_completion=7/7
v4_interpretation=RC3 counterfactual controller replay of immutable RC2 provider output passed 7/7
```

The current on-disk v4 artifacts reviewed read-only are:

```text
validate_RC3_existing_RC2_fresh_artifact_replay_v4.py
sha256=de529d9e87cd0e3fa818094e7f2b7a38d0836eaeb5f88dcdfa0f77745dbca13d

min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md
sha256=31493b6dd82f0b9b4d92af1057b4432bf8e06a873696bc5358ef76c95f104527

min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_v4_completion_review.md
sha256=b3a412e919df44e152400bea090fa3be97093f708429c4529869e75af6904f57
```

These files must not be modified, overwritten, rerun, or reinterpreted. A new result may compare against them but must use a separate versioned path. The immutable RC2 provider artifact likewise remains read-only. The missing old source does not invalidate the historical v4 run; it only prevents the current runner from inheriting v4's source identity or old-runner equivalence.

# 13. Interpretation limits

Successful forward-only no-API validation would permit only:

```text
prospective_rc3_hook_instrumented_v1 internal one-shot, ledger, fingerprint,
stored-answer counterfactual, and protection contracts passed under frozen
no-API validation identities
```

It would not permit any of the following claims:

- exact, AST, semantic, or default-path equivalence to the old runner;
- inheritance of old-runner or historical provider performance;
- RC3 provider pass, hold7 pass, stability, generalization, method superiority, or production readiness;
- execution permission for the existing prospective harness;
- API/provider execution, retry, manual scoring, full hold, frozen30, or baseline execution.

Even after all no-API validation passes, a future observation is a new-version **single bounded prospective observation**, not restoration or continuation of the old runner's execution record.

# 14. Staged next steps

The stages must remain separate and sequential:

```text
validation-support seam implementation
→ no-API validation harness implementation
→ static review and complete identity/hash freeze
→ exactly-one no-API validation execution
→ no-API validation completion review
→ prospective observation re-planning for the new version
```

Stage boundaries:

1. **Validation-support seam implementation:** make only the private `llm_complete_rc1` fake seam change and create a versioned implementation note. Do not execute it and do not modify the prospective API harness.
2. **No-API validation harness implementation:** create a dedicated versioned harness/result-path contract covering static ownership, fake-call matrix, independent fingerprints, stored-answer regression, and protections. Do not execute it.
3. **Static review/hash freeze:** freeze the post-seam runner, harness, wrapper, SDK/runtime, controller/taxonomy/evaluation/protocol, artifact/data/prompt, v4 references, and expected invocation identities. Any unresolved identity stops.
4. **Exactly-one no-API validation execution:** execute the new local validation harness once, with provider/retrieval/generation/dry-run counts fixed at zero. Preserve partial fail-closed results; do not retry or patch-and-continue.
5. **Completion review:** review the result and interpretation boundary in a new file. Failure cannot be waived.
6. **Prospective observation re-planning:** only after a passing completion review, create a new plan and new versioned observation harness. Re-freeze model, hold7 order, exactly-once budget, retry disablement, fresh output, invocation manifest, and stop-safe rules. No prior API execution permission exists to reuse.

Proposed future validation artifact names may be versioned as:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_forward_only_validation_support_implementation_note.md
results_v3/min_exec_v1/validate_prospective_RC3_hook_instrumented_v1_no_API.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_static_review.md
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_result.md
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_completion_review.md
```

These paths are proposals only and are not created in this stage.

# 15. Readiness decision

The plan supplies independent forward-only authorities, a bounded private seam, a complete fake-call/ledger matrix, independent seven-sample fingerprint computation, stored-answer v4 regression, protection gates, identity freeze requirements, stop conditions, and separated future stages. It deliberately excludes the unrecoverable old-runner equivalence claim.

```text
ready_for_bounded_prospective_RC3_hook_forward_only_validation_support_implementation_only
```

This is implementation-only readiness for the private validation-support seam. It is not validation execution, test execution, replay execution, prospective preflight, provider, or API readiness.
