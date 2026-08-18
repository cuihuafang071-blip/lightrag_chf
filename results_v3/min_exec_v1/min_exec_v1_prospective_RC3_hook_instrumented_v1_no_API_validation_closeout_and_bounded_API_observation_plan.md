# prospective RC3 hook instrumented v1 no-API validation closeout and bounded API observation plan

## 1. Stage

```text
prospective_RC3_hook_instrumented_v1_no_API_validation_closeout_and_bounded_API_observation_plan_only
```

Approval and stop boundary:

```text
APPROVED_STAGE=prospective_RC3_hook_instrumented_v1_no_API_validation_closeout_and_bounded_API_observation_plan_only
APPROVED_COMPLETION_REVIEW_V2_SHA=41a371ad536c6d9999a92c310ac388447f7724b4847a84dc36553e474b2d5d23
APPROVED_RECEIPT_SHA=40560d6de6d0d9148ee143f2b2c0de991965e9500106036d745cb5f942dcc56c
APPROVED_RESULT_SHA=9026c7c263289df7c8e2951eede6e51691b7424edf5479af2302f55fa8ee1ffa
APPROVED_CASE_STATE_SHA=fea4c78938d7b666708e7e275f96472c00777326bdd7bb0310b83e6a4c557da2
APPROVED_HARNESS_SHA=5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984
APPROVED_RUNNER_SHA=5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce
FROZEN_MODEL=Qwen/Qwen2.5-14B-Instruct
STOP_AFTER=closeout_and_API_observation_plan_report
```

This stage performed read-only, explicit-allowlist inspection and SHA-256 verification only. It did not modify code, import project modules, execute Python, run a harness/test/dry-run/replay, enter provider preflight, read `.env` or any credential/endpoint value, or perform API/provider/network/retrieval/generation operations. It creates only this report and stops.

## 2. No-API validation closeout

Frozen conclusion:

```text
prospective_rc3_hook_instrumented_v1 forward-only internal no-API validation passed under frozen identities
```

The clean completion review v2 records `overall review result=pass`; the frozen result and case state record `status=pass`, no first failure, no failed layer, and no unstarted layer. The exact fixed sample order was exercised by the coupled fake/fingerprint layers:

1. `P30_NEW_01`
2. `QV3_006`
3. `P30_NEW_04`
4. `QV3_013`
5. `P30_NEW_03`
6. `QV3_019`
7. `P30_NEW_05`

Exactly-one bounded execution facts are frozen as follows:

- harness process count: `1`;
- validation run count: `1`;
- execution receipt process count: `1`;
- harness execution count: `1`;
- rerun count: `0`;
- stored-answer counterfactual count: `1`;
- exit code: `0`;
- API/provider/network/retrieval/generation/dry-run/replay counts: all `0`;
- exactly one same-prefix frozen run directory, containing exactly one result, one case state, and ten ledgers.

The exactly-one conclusion is bounded to the frozen receipt, inventory, result, case state, and ledgers. It is not a global claim about processes outside that evidence boundary.

The twelve frozen outputs listed below are closed evidence. They must not be edited, overwritten, deleted, repaired, regenerated, resumed, or rerun. The no-API authorization is permanently consumed.

| Frozen output | SHA-256 |
|---|---|
| `min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_result.md` | `9026c7c263289df7c8e2951eede6e51691b7424edf5479af2302f55fa8ee1ffa` |
| `case_state.json` | `fea4c78938d7b666708e7e275f96472c00777326bdd7bb0310b83e6a4c557da2` |
| `ledger_returned.json` | `e1274be62e568da34691814f763c8a3a64a8db3a7e42a3cda4bb7396a04c7c54` |
| `ledger_invoking_failure.json` | `652cfabcd5274c2f72cc1e26e8b27a7a4cd5257199cade44f70dd85499207f5e` |
| `ledger_terminal_failure_unknown.json` | `c51e5dc2ef392e4422cbe923e12475e21d9bbe1d87ae9136d485c6f15b7cae7b` |
| `ledger_unknown.json` | `d6a64e48a6e7fa328532e0c445a801f9b28c6bae6ff7fea51c79ebfa50b814a4` |
| `ledger_terminal_failure_returned.json` | `c51e5dc2ef392e4422cbe923e12475e21d9bbe1d87ae9136d485c6f15b7cae7b` |
| `ledger_terminal_failure_failed.json` | `c51e5dc2ef392e4422cbe923e12475e21d9bbe1d87ae9136d485c6f15b7cae7b` |
| `ledger_order_rejections.json` | `652cfabcd5274c2f72cc1e26e8b27a7a4cd5257199cade44f70dd85499207f5e` |
| `ledger_complete_seven.json` | `4730a5703192f92a72eb0cf074787d9ff38fd8347e4b2614861d98b3205c5463` |
| `ledger_coupled_integration.json` | `97d70c6565b048bb392284fd3155dc4f24a1d7006617c14d00b9d6bcc5378129` |
| `ledger_failed.json` | `f64580eba0ad66f81b478be9d2934769eb66ed3fb961fb0d381aa5540f6ca47f` |

## 3. Frozen identities

### Closeout identities

| Identity | Path or literal | Frozen SHA-256 / value |
|---|---|---|
| clean completion review v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_completion_review_v2.md` | `41a371ad536c6d9999a92c310ac388447f7724b4847a84dc36553e474b2d5d23` |
| execution receipt | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_execution_receipt.md` | `40560d6de6d0d9148ee143f2b2c0de991965e9500106036d745cb5f942dcc56c` |
| frozen result | frozen run directory result | `9026c7c263289df7c8e2951eede6e51691b7424edf5479af2302f55fa8ee1ffa` |
| frozen case state | frozen run directory `case_state.json` | `fea4c78938d7b666708e7e275f96472c00777326bdd7bb0310b83e6a4c557da2` |
| no-API validation harness | `results_v3/min_exec_v1/validate_prospective_RC3_hook_instrumented_v1_no_API.py` | `5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984` |
| current runner | `run_evidence_constrained_path_tests_v3.py` | `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce` |
| model | command/protocol literal | `Qwen/Qwen2.5-14B-Instruct` |

### Current method identities to be rebound by a future implementation

| Identity | SHA-256 |
|---|---|
| controller `evidence_constrained_explanation_controller_v1.py` | `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70` |
| taxonomy `semantic_boundary_taxonomy.py` | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` |
| evaluation `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` |
| protocol `experimental_protocol_v1.py` | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` |
| provider wrapper `lightrag/llm/openai.py` | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` |
| v4 replay result | `31493b6dd82f0b9b4d92af1057b4432bf8e06a873696bc5358ef76c95f104527` |
| v4 completion review | `b3a412e919df44e152400bea090fa3be97093f708429c4529869e75af6904f57` |

The frozen no-API result also binds the current runner, controller, taxonomy, and wrapper identities and records the logical version `prospective_rc3_hook_instrumented_v1`. Historical v1-v4 replay runners remain helper/comparator history only. No historical runner is promoted to current authority, and no old-runner equivalence is claimed.

## 4. What is proven / not proven

### Proven within the frozen no-API boundary

- the forward-only current route, one-shot thunk, fake-call behavior, timeout/cancellation behavior, atomic attempt-ledger state machine, fixed order, independent request fingerprints, stored-answer counterfactual, and listed protection checks passed under the frozen identities;
- the real prospective route has one statically reachable `openai_complete_rc_uncached_no_retry` call site, and the frozen retry-source audit closes SDK and transport retry paths at zero under the reviewed identities;
- `P30_NEW_03` is the only stored-answer counterfactual sample with a changed occurrence and it adds no action code;
- the other six stored-answer counterfactual samples have no changed occurrence;
- `QV3_019` preserves citation/provenance, typed, relation, and genuine-action protection records;
- `P30_NEW_05` preserves typed, relation, structured, scope, and genuine-action blockers with value/count/order identity;
- `automatic_control_decision_emitted=false` for all seven stored-answer counterfactual samples.

### Not proven

- no API call, provider return, network behavior, fresh generation, provider model metadata, or provider envelope was observed;
- this is not a hold7 API result, an RC3 stability result, a provider pass, a generalization result, a baseline comparison, a manual score, or evidence of model/method superiority;
- it does not prove that a fresh provider answer will reproduce the retained RC2 answer, the v4 counterfactual delta, or any accepted/blocked count;
- it does not prove old-runner equivalence or authorize the historical runner as current authority;
- it does not establish API execution readiness, provider-preflight readiness, manual-scoring readiness, full-hold readiness, frozen30 readiness, or baseline readiness.

## 5. Next observation objective

The sole research purpose of a future bounded observation is to determine whether the current `prospective_rc3_hook_instrumented_v1` route, when given real provider returns, preserves all of the following in one isolated fixed hold7 observation:

- exactly one generation attempt per sample and seven total returned generations only if all seven samples complete;
- no retry or regeneration at SDK, transport, wrapper, application, citation, launcher, or supervisor level;
- citation and alias constraints, including malformed and hallucinated evidence-ID detection;
- structured, scope, typed-support, relation, semantic-boundary, and genuine-action protections;
- local RC3 occurrence behavior for `P30_NEW_03`, without adding action codes;
- rejection-only protection for `P30_NEW_04` primary-evidence/citation behavior and `P30_NEW_05` conflict guard;
- `automatic_control_decision_emitted=false` for every one of the seven completed samples.

The future activity must be described only as a single bounded prospective RC3 hold7 provider observation. It is not a stability, generalization, performance, or baseline experiment. No accepted-count target is predeclared.

## 6. Fixed hold7/model/call budget

Fixed order:

1. `P30_NEW_01`
2. `QV3_006`
3. `P30_NEW_04`
4. `QV3_013`
5. `P30_NEW_03`
6. `QV3_019`
7. `P30_NEW_05`

Fixed model:

```text
Qwen/Qwen2.5-14B-Instruct
```

The future outer command must bind the model explicitly and inline:

```text
LLM_MODEL='Qwen/Qwen2.5-14B-Instruct'
```

An implicit default, inherited unverified value, alternate spelling, alias, fallback model, or model switch is prohibited.

Call budget:

| Counter | Contract |
|---|---:|
| harness/runner process | exactly `1` |
| sample concurrency | `1` |
| provider-attempt budget | maximum `7` |
| provider attempts per sample | maximum and target `1` |
| total provider attempts on complete observation | exactly `7` |
| total returned generations on complete observation | exactly `7` |
| SDK/transport/wrapper/application/citation retries | `0` |
| regeneration | `0` |
| fallback/cache substitution | `0` |

If a failure stops the run after fewer than seven attempts, the observed attempt/generation count remains below seven and all later samples are `unstarted`. The missing attempts must never be filled by resume,补跑, or rerun.

## 7. Existing-harness versus new-harness assessment

Read-only assessment compared the historical `execute_prospective_RC3_hold7_API_observation.py` with the requirements of the current route.

| Requirement | Existing historical harness | Assessment |
|---|---|---|
| harness identity | SHA `79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5` | historical reference only |
| runner binding | freezes `e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2` | mismatch; current approved runner is `5b44…20ce` |
| controller/taxonomy/wrapper | freezes identities that still match current reviewed files | useful design evidence, but cannot cure runner mismatch |
| model binding | contains the correct model literal and checks `LLM_MODEL` | design is reusable, file is not |
| current prospective RC3 route | frozen argument vector requests RC1/RC2/RC3 and a provider envelope | cannot reach current authority because the stale runner identity gate must fail |
| attempt ledger | has intent/invoking/returned/failed/unknown and one-shot envelope design | useful state-machine precedent |
| exactly-one/no-retry | contains a seven-attempt budget and zero retry/cache/fallback constants | must be rebound to the current runtime/SDK/source closure |
| fresh output isolation | checks a fixed historical run path and several absent children | the run ID/path and output schema are historical and incomplete for the new review contract |
| raw/per-sample audit persistence | does not implement the complete raw-provider, selected/final, detailed audit, operation-count, completion-manifest, and result-SHA bundle required here | insufficient |
| partial post-controller persistence | current runner returns/writes the full result only after `run_records` completes; no per-sample post-controller callback was found | unresolved implementation blocker |

Decision: do not reuse or modify the historical harness for this observation. A later, separately approved implementation stage should create a new, versioned, forward-only prospective RC3 API harness whose own static review freezes the current runner and the complete current route. The old harness remains immutable historical evidence and may be consulted only for design patterns.

## 8. Recommended prospective API architecture

Recommended architecture for a future implementation:

1. A standalone standard-library-only entry layer parses an exact CLI and performs every identity, model, command, order, retry-closure, route, envelope, ledger-schema, and output-absence gate before project import or provider entry.
2. The new harness dynamically imports exactly the approved current runner after all pre-import gates pass. It calls `async_main` in the same process with the frozen runner argument vector and a harness-owned `provider_call_envelope`.
3. The production route must remain `async_main -> run_records -> llm_complete_rc1 -> invoke_once -> openai_complete_rc_uncached_no_retry`. The private `_validation_provider_invoke_once` seam must remain unreachable from CLI, `async_main`, and `run_records` and must not be used for the real observation.
4. The envelope atomically records `intent`, then `invoking`, calls the runner-owned thunk exactly once, atomically stores the exact raw returned answer when available, and records terminal `returned`, `failed`, or `unknown` with `wrapper_invocation_count=1`.
5. The existing runner freshness behavior may create the preapproved output directory only after the external preflight passes. Before the first outbound call, the envelope must require that the directory is the newly created approved directory and that the attempt ledger/current sample paths are absent.
6. The current controller/taxonomy/evaluation/protocol route, prompt construction, retrieval, payload, citation logic, alias mapping, and selected-answer logic must remain owned by the current runner and modules. The harness must not copy or reimplement that chain.
7. On full completion, the harness validates the runner output, splits or references it without rewriting answers, and publishes the detailed per-sample review bundle, operation counts, completion manifest, result, and receipt atomically.
8. On any failure after provider start, the harness saves only facts actually observed, marks later samples `unstarted`, publishes a terminal failure manifest if the fresh directory exists and publication is safe, and exits without patching or retrying.

This architecture is conditional. Before any provider authorization, a later no-API implementation/static-review stage must prove how already completed samples' selected/final and detailed controller facts are durably preserved on a later failure without modifying method semantics or copying orchestration. If that cannot be proved, the implementation must stop before provider.

## 9. Preflight contract

All gates are fail-closed and must complete before provider entry. Identity and command gates must also complete before project import.

Required pre-import/pre-provider checks:

1. Exact current working directory, approved interpreter/runtime identity, Python version, new harness path/hash, implementation-note hash, static-review hash, plan/report hash, canonical invocation-manifest hash, and normalized argv all match.
2. Current runner SHA equals `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce`.
3. Current controller, taxonomy, evaluation, protocol, wrapper, prompt/retrieval inputs, fixed hold7 TSV, RC2 frozen artifact, v4 result/review, and retry-critical SDK/transport sources all equal the later approved identity manifest.
4. The current runner route still exposes `async_main(provider_call_envelope=...)`, propagates the envelope through `run_records`, and binds it around the runner-owned one-shot thunk in `llm_complete_rc1`.
5. The real branch has exactly one reachable `openai_complete_rc_uncached_no_retry` call; dry-run, legacy wrapper/cache, invalid-ID retry, regeneration, promptfix, canonicalization/skeleton alternatives, stability, fallback, and validation-layer side outputs are unreachable under the frozen vector.
6. The provider wrapper and frozen SDK/HTTPX/HTTPCore closure prove SDK, HTTP-status, timeout, connection, proxy, and transport retries are zero. Any nonzero value or inability to prove zero is a stop.
7. `LLM_MODEL` is present and exactly equals `Qwen/Qwen2.5-14B-Instruct`; the protocol model and canonical command manifest contain the same literal.
8. The command context proves the inline model literal. An ambient/default-only model value is insufficient.
9. Fixed input contains exactly the seven IDs in the exact declared order and no additional sample.
10. Provider attempt budget is `7`, concurrency is `1`, and all retry/regeneration/fallback/cache counters and switches are frozen to zero/false.
11. The exact proposed run directory and every planned final/temp/ledger/sample/manifest/receipt/result path are absent and are not symlinks. Any existing path permanently blocks that run ID.
12. The provider envelope and attempt-ledger schema are complete, identity-bound, and proven to enclose the real thunk. A ledger that can count completed samples but cannot bind the actual outbound attempt is insufficient.
13. The detailed output schema can serialize raw provider answer, selected/final answer, citation/alias, structured, scope, typed, relation, boundary, malformed/hallucinated-ID, per-sample terminal state, operation count, and protection records without a second model/controller/retrieval execution.
14. Required provider configuration is checked only for presence in the future execution environment. Values, lengths, hashes, prefixes, endpoints, headers, tokens, and credentials are never read into, logged in, or serialized by the harness.

Mandatory pre-provider stop conditions are:

- any identity mismatch;
- model binding missing or mismatched;
- output directory/path already exists;
- hold7 order mismatch;
- any retry nonzero or retry=0 cannot be proven;
- cache or fallback is reachable;
- prospective RC3 route is not bound;
- command context cannot prove the inline model;
- provider envelope or ledger is incomplete;
- required audit serialization or partial-preservation closure is incomplete.

A preflight failure prints only a fixed allowlisted non-sensitive failure code and `provider_attempt_count=0`. It creates no API result directory and exposes no environment value or exception representation.

## 10. Exactly-one execution contract

- One approved immutable command starts one harness/runner process once.
- The harness calls the current runner in that same process; it must not launch a child runner, parallel worker, supervisor restart, or second process.
- The runner receives the exact fixed hold7 vector, explicit RC1/RC2/RC3 route flags, `--skip-dotenv`, disabled validation-layer side outputs, `--max-id-retry 0`, and concurrency `1`.
- Before each provider call, the envelope requires the exact next sequence/sample, atomically persists `intent`, atomically persists `invoking`, and confirms the sample has no prior attempt.
- The runner-owned thunk may be invoked exactly once. A second call, out-of-order call, duplicate sample, or eighth attempt is a terminal failure.
- SDK retry, transport retry, wrapper retry, application retry, citation retry, regeneration, fallback, cache read/write/substitution, resume, and automatic restart are prohibited.
- A provider timeout or ambiguous connection is terminal `unknown`, consumes the sample's sole attempt, stops all later samples, and is never retried.
- A definitive provider exception is terminal `failed`, consumes the sole attempt, stops all later samples, and is never retried.
- A returned provider answer is terminal `returned`; empty or structurally unusable output remains a returned provider attempt followed by an observation failure. It is not regenerated.
- The complete-observation terminal condition requires sequences `1..7`, exact order, seven terminal `returned` attempts, seven wrapper invocation counts of `1`, seven raw answers, seven selected/final records, and all retry/fallback/cache counts `0`.
- Success, failure, timeout, interruption, ledger-write failure, artifact-write failure, or process crash permanently consumes the run ID and authorization. No rerun is allowed under any outcome.

The command, normalized argv, inline model binding, run ID, output paths, source hashes, and invocation manifest become immutable after the later plan/implementation/static-review approvals. Any difference requires stopping, not editing the command at execution time.

## 11. Output and ledger contract

The future isolated bundle must preserve, without secret or endpoint material:

### Execution-level artifacts

- execution receipt with approved/observed identities, exact normalized command manifest, start/end state, one-process fact, exit status, and no-rerun fact;
- atomic attempt ledger with schema version, budget `7`, exact sample order, and per-attempt sequence, sample ID, request fingerprint, state, wrapper invocation count, and sanitized terminal class;
- operation counts separating process, provider attempt, returned generation, retry classes, regeneration, fallback, cache read/write/substitution, retrieval, controller processing, and completed/unstarted samples;
- completion manifest with run ID, model identity, source/config identities, output inventory, per-file SHA-256, result SHA-256, terminal status, first failure, failed phase, completed samples, and unstarted samples;
- bounded result report and its SHA-256;
- the runner's atomic final output on full seven-sample completion only.

### Per-sample artifacts

For each attempted/completed sample, preserve as available:

- sequence, sample ID, provider-attempt state, and request fingerprint;
- non-secret request identity: model literal, generation scalars, prompt/system/history hashes, wrapper-source hash, and canonical request-fingerprint schema;
- exact raw provider answer as returned, without headers or provider metadata that could contain secrets;
- selected answer and final answer, with an explicit raw/selected/final identity or transformation audit;
- alias map, allowed/primary aliases, raw citation status/reasons, malformed alias and invalid/hallucinated evidence-ID findings, canonical citation trace, and provenance status;
- structured-contract and trace results;
- scope/frozen-evidence results;
- typed-support expectations/state/results and complete typed blocker codes;
- relation licenses/scope/results and complete relation blocker codes;
- semantic-boundary occurrences, polarity-qualified audit, genuine-action blockers, and automatic-control raw occurrence/emission state;
- complete RC3 occurrence/activation/action-code delta for `P30_NEW_03`;
- explicit `P30_NEW_04`, `P30_NEW_05`, and `QV3_019` protection results;
- per-sample terminal state, failure phase, operation counts, and whether processing was completed or stopped.

All writes use exclusive temporary siblings and atomic replace into an absent final path. No existing file is overwritten. A write failure leaves the prior durable state intact where possible and stops the observation. No output may contain a credential, token, secret, full environment dump, header, base URL, endpoint, or secret-derived hash/value.

## 12. Failure and stop policy

### Before provider start

Any failed gate in section 9 stops with provider/API/network/generation counts `0`. No run directory or machine-readable API result is created. There is no provider preflight continuation, patch, alternate command, or fallback.

### After provider start

On the first provider, ledger, raw-answer, post-response, controller, audit, serialization, invariant, or output failure:

1. atomically preserve the last durable attempt-ledger state;
2. preserve the current raw provider answer if it was actually returned and can be written safely;
3. preserve already produced per-sample facts without reconstruction or a second controller/retrieval/model call;
4. mark the current sample `failed` or `unknown` at the correct phase and all later samples `unstarted`;
5. stop the sample loop immediately;
6. publish a sanitized terminal completion manifest and receipt if the fresh directory exists and safe publication remains possible;
7. keep the success final output/result absent unless all seven samples completed the full contract;
8. transition directly to a separate read-only completion review;
9. prohibit retry, regeneration, resume,补跑, rerun, code/prompt/template/detector patching, model change, fallback, cache substitution, and live troubleshooting through another provider call.

No failure may be reclassified as a smaller successful hold. A partial bundle is evidence only about the single attempted observation and its stop point.

## 13. Protected invariants

The future observation uses rejection-only protection gates. They may stop or block an observation; they may not force a provider answer, acceptance, delta, or target count.

1. Preserve the frozen no-API validation bundle and all twelve outputs byte-for-byte; never use a prospective run to rewrite or reinterpret them.
2. Preserve the current prospective RC3 route, current controller/taxonomy, prompt/retrieval and citation/alias constraints, and no-retry wrapper identity.
3. Preserve `P30_NEW_04` primary-evidence and citation gains: record primary evidence hit/aliases, raw citation status, canonical citation trace, scope, and genuine-action/automatic-control protections. Adjacent evidence must not be promoted over primary evidence.
4. Preserve `P30_NEW_05` conflict guard: structured, scope, typed, relation, adjacent-drift/unsupported-promotion, and genuine-positive-management-action blockers must remain fail-closed when triggered.
5. Preserve malformed alias, malformed evidence-ID, invalid ID, direct global-ID leakage, and hallucinated evidence-ID detection. No repair, canonicalization, template patch, citation retry, or silent salvage is allowed.
6. Preserve `QV3_019` citation/provenance, typed, relation, and `boundary:genuine_positive_management_action` protections. Citation completeness alone cannot grant a delta.
7. For `P30_NEW_03`, record the complete local occurrence/activation/polarity audit. Any RC3 delta must be source-bound and may remove only authorized blockers; `action_codes_added` must remain `[]`. The plan does not predeclare that a fresh answer will contain the same occurrence or receive the same decision.
8. For every sample, retain structured, scope, typed, relation, boundary, genuine-action, and human-review fail-closed behavior.
9. `automatic_control_decision_emitted` must be `false` for `7/7`. Any `true` value is a terminal protected-invariant failure and stops later samples.

## 14. Proposed future files and run ID

These are proposals only. This stage creates none of them.

### Later implementation/review files

```text
results_v3/min_exec_v1/execute_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_implementation_note.md
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_static_review_and_hash_freeze.md
```

Proposed literal run ID:

```text
20260718_prospective_rc3_hook_instrumented_v1_hold7_api_obs_01
```

Proposed isolated directory:

```text
results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_hold7_API_observation_20260718_prospective_rc3_hook_instrumented_v1_hold7_api_obs_01/
```

Proposed children:

```text
execution_receipt.md
attempt_ledger.json
operation_counts.json
completion_manifest.json
observation_result.md
final_method_hold7_api_output.md
samples/001_P30_NEW_01.json
samples/002_QV3_006.json
samples/003_P30_NEW_04.json
samples/004_QV3_013.json
samples/005_P30_NEW_03.json
samples/006_QV3_019.json
samples/007_P30_NEW_05.json
```

The run ID is a planning candidate, not an authorization. A later review must confirm that the directory and every planned child/temp path are absent before freezing it. Once frozen, existence of any one of them blocks execution and the ID may not be reused.

## 15. Proposed command template, no secret values

Do not execute in this stage. Placeholders must be resolved and the canonical normalized invocation must be approved in a later implementation/static-review stage.

```sh
LLM_MODEL='Qwen/Qwen2.5-14B-Instruct' \
PYTHONDONTWRITEBYTECODE=1 \
.venv/bin/python \
  results_v3/min_exec_v1/execute_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1.py \
  --approved-plan-sha256 <FINAL_APPROVED_PLAN_SHA256> \
  --approved-harness-sha256 <FINAL_APPROVED_HARNESS_SHA256> \
  --approved-implementation-note-sha256 <FINAL_APPROVED_IMPLEMENTATION_NOTE_SHA256> \
  --approved-static-review-sha256 <FINAL_APPROVED_STATIC_REVIEW_SHA256> \
  --approved-invocation-manifest-sha256 <FINAL_APPROVED_INVOCATION_MANIFEST_SHA256> \
  --approved-runner-sha256 5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce \
  --frozen-run-id 20260718_prospective_rc3_hook_instrumented_v1_hold7_api_obs_01
```

Provider credentials/configuration remain pre-existing only in the future authorized process environment. They are not placed in the command, report, manifest, stdout, stderr, receipt, ledger, sample files, or result. The command must not be wrapped by an alternate launcher or changed after approval. A missing executable, unresolved placeholder, model-context ambiguity, or invocation-manifest mismatch is a pre-provider stop, not permission to try another command.

## 16. Evidence bundle for next review

A later plan/implementation review should require this evidence bundle before considering any further stage:

1. this closeout/plan report and its independently observed SHA-256;
2. approved clean completion review v2, receipt, frozen result, case state, and all ten frozen ledgers;
3. frozen no-API harness, plan, implementation note, support note, and static review v2 identities;
4. current runner/controller/taxonomy/evaluation/protocol/wrapper identities;
5. immutable hold7 input, triples, paths, RC2 provider artifact, v4 result, and v4 completion review identities;
6. the newly implemented versioned API harness, implementation note, independent static review, and canonical invocation manifest;
7. explicit proof of current route binding, real-thunk envelope ownership, ledger atomicity, zero retry/cache/fallback reachability, output absence, model binding, and complete audit serialization;
8. explicit proof or a fail-closed disposition for per-sample partial post-controller persistence;
9. only after a separately authorized execution, the fresh receipt, ledger, raw answers, per-sample records, operation counts, completion manifest, result, output inventory, and all final SHA-256 values;
10. a separate read-only completion review that makes no rerun, repair, stability, baseline, or manual-scoring claim.

## 17. Blocking uncertainties

The plan is complete for review, but the following are unresolved implementation/execution blockers and must not be guessed away:

1. The historical API harness binds runner `e702…73d2`, not the current approved runner `5b44…20ce`; it is unusable for the current authority.
2. The current runner exposes a provider envelope and one-shot thunk but no per-sample post-controller result callback. `run_records` accumulates results in memory and `write_results` publishes only after the full list returns. A later implementation must prove a non-copying, semantics-preserving way to save completed selected/final and detailed audit facts on a later failure, or stop before provider.
3. Past contract-aligned API evidence showed that apparently successful seven-record execution can still omit required detailed alias, typed, relation, ClaimUnit, and polarity-qualified audit structures. The new output schema must be proven complete before provider entry.
4. The new harness, implementation note, static review, invocation manifest, runtime/SDK closure, proposed run-path freshness, and their final SHA-256 approvals do not yet exist.
5. Real provider return behavior, provider-reported model identity, timeout/error classification, and fresh-answer protection outcomes are empirically unknown by design.

None of these uncertainties authorizes a code change, provider preflight, API call, model change, retry, prompt stacking, detector relaxation, canonicalization/template patch, or use of the historical runner. They define mandatory stop points for later stages.

## 18. Readiness decision

```text
ready_for_bounded_prospective_RC3_hold7_API_observation_plan_review_only
```

This readiness is limited to read-only review of this closeout and bounded observation plan. It is not API execution readiness, provider-preflight readiness, harness-implementation approval, provider readiness, hold7 pass, RC3 stability, manual-scoring readiness, full-hold readiness, frozen30 readiness, or baseline readiness.
