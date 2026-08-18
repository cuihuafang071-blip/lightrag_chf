# 1. Stage

```text
bounded_prospective_RC3_hook_instrumented_v1_no_API_validation_implementation_note_gate_correction_only
```

This implementation-note identity-gate correction stage modified only the existing versioned no-API validation harness and this implementation note. The harness, Python interpreter, project imports, AST validation, compile or syntax checks, tests, counterfactual, replay, provider, network, retrieval, generation, dry-run, and API were not executed. Work stops after this gate correction, note update, and bounded text-level inspection.

# 2. Logical version

```text
prospective_rc3_hook_instrumented_v1
```

This remains a forward-only instrumented version. No old-runner byte, default-path, provider-behavior, or semantic equivalence is claimed.

# 3. Files modified

```text
results_v3/min_exec_v1/validate_prospective_RC3_hook_instrumented_v1_no_API.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_implementation_note.md
```

Files created: none. Existing runner, historical harness, wrapper, controller, taxonomy, evaluation, protocol, data, immutable artifact, v4 files, plans, and historical results were not modified.

# 4. Plan identity

```text
plan_path=results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_harness_plan.md
approved_sha256=dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc
observed_sha256=dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc
text_level_identity_check=pass
```

# 5. Harness SHA

```text
prior_task_declared_base_sha256=1725817affc8980b02904731e65724d22c4975f36a9acf2f94f06dbad2cca9d0
prior_task_observed_actual_entry_sha256=c674631b9879ec51e8dd6481ac349fc076579a7028562bc9547e5d417a8b67d7
prior_task_corrected_harness_sha256=0e862dd77c4f529c29ba10121d41d91bbc74cedd50c3de18e983af338a86eb1c
second_correction_approved_input_sha256=0e862dd77c4f529c29ba10121d41d91bbc74cedd50c3de18e983af338a86eb1c
second_correction_observed_entry_sha256=0e862dd77c4f529c29ba10121d41d91bbc74cedd50c3de18e983af338a86eb1c
second_corrected_harness_sha256=333f8e61cebf275543ba815c1b0a39479aec99dfc1136b87af47ff2830af6f70
implementation_note_gate_correction_approved_input_sha256=333f8e61cebf275543ba815c1b0a39479aec99dfc1136b87af47ff2830af6f70
implementation_note_gate_correction_observed_entry_sha256=333f8e61cebf275543ba815c1b0a39479aec99dfc1136b87af47ff2830af6f70
implementation_note_gate_corrected_harness_sha256=5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984
```

The prior task declared base `1725817...` but actually entered at `c674631b...`. The `c674631b...` identity is recorded as historical fact only and is not authority for this task. The second-correction task was explicitly approved with, and rebound its base to, `0e862dd...`. This gate-correction task was explicitly approved with `333f8e6...`; the observed raw harness identity matched that approval before any edit. This note does not claim continuous or complete provenance for `1725817... -> c674631b... -> 0e862dd...`. The gate-corrected harness hash was computed only with `shasum` after the bounded harness text edit.

# 6. Frozen authorities

The pre-import gate continues to freeze the plan, support note, current runner, historical prospective harness, wrapper, controller, taxonomy, evaluation, protocol, prompt/retrieval inputs, immutable artifact, v1/v2/v3/v4 helpers and v4 evidence, Python runtime, OpenAI SDK, HTTPX, and HTTPCore sources.

The retry closure now also freezes:

```text
httpcore/_async/http_proxy.py=db3564ae5bfe0ecfab5866aa69796b84426201014fa36dc14f71aafec5a80575
httpcore/_async/socks_proxy.py=94b2a02e58203df84596a8b438378190e5afb7d0a0841054caab27b14d6dc7a4
```

# 7. CLI contract

The future CLI now includes:

```text
--approved-harness-sha256 <64-lower-hex>
--approved-implementation-note-sha256 <64-lower-hex>
--approved-plan-sha256 dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc
--approved-support-note-sha256 04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1
--frozen-validation-run-id 20260716_prospective_rc3_hook_instrumented_v1_no_api_01
```

Future command template, recorded only and not executed:

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  results_v3/min_exec_v1/validate_prospective_RC3_hook_instrumented_v1_no_API.py \
  --approved-harness-sha256 5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984 \
  --approved-implementation-note-sha256 <TO_BE_FROZEN_BY_NEXT_STATIC_REVIEW> \
  --approved-plan-sha256 dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc \
  --approved-support-note-sha256 04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1 \
  --frozen-validation-run-id 20260716_prospective_rc3_hook_instrumented_v1_no_api_01
```

## 7A. B01 implementation-note identity-gate correction

The failed static review identified `B01_PRE_IMPORT_IMPLEMENTATION_NOTE_IDENTITY_GATE_MISSING`. Its frozen failed-review SHA is:

```text
391599a248b5b08b1d38e76396f687e30b591b8863ff606c233f2f9914147523
```

The harness now declares the fixed implementation-note path and requires `--approved-implementation-note-sha256`. Before any project dynamic load or result-directory creation, the pre-import gate:

- rejects a CLI value that is not exactly 64 lowercase hexadecimal SHA-256 characters;
- rejects a symlink, missing path, or non-regular implementation-note file with distinct allowlisted preflight error codes;
- hashes the note's original bytes and requires the observed SHA to equal the CLI approval value;
- records the observed note SHA as `identities.implementation_note_sha256`.

The note SHA is deliberately supplied only through the CLI and is not hardcoded as a harness source constant. Therefore the note can record the new harness SHA without requiring the harness to record the note SHA, avoiding a circular hash dependency. This implementation note does not record its own final SHA. The concrete note SHA must be computed independently by the next static review and written only into that review's freeze record.

# 8. Correction A: deterministic route projection

Harness locations: constants around lines 91-115; AST call-site helpers around lines 357-474; route validation around lines 654-1021.

The former frozen-route label/self-description was replaced by a derived projection. The static layer now:

- projects the exact `parse_args` action/type/default definitions for the RC1/RC2/RC3 route flags;
- projects the complete `validate_rc1_preflight.incompatible_flags` AST map and evaluates the frozen binding values against it;
- verifies RC3 requires RC2 and resolves the RC3 occurrence-polarity version;
- verifies the exact `async_main` protocol `IfExp`, call order, and `run_records` keyword propagation;
- verifies the four-way `run_records` generation chain and that the frozen route selects `llm_complete_rc1` rather than dry-run or legacy `llm_complete`;
- verifies one RC1 generation site, one isolated legacy site, no wrapper bypass from `run_records`, zero retry counters, and no regeneration site;
- enumerates provider-related call sites with owning scopes in both runner and wrapper, including legacy create/parse sites;
- proves only `llm_complete_rc1.invoke_once -> openai_complete_rc_uncached_no_retry -> client.chat.completions.create` is reachable for the frozen route.

Legacy `openai_complete_if_cache`, dry-run/provider-skip, invalid-ID retry, and regeneration remain unreachable under the frozen route. They are still inventoried rather than ignored.

# 9. Correction B: SDK and transport retry audit

Harness location: `_sdk_transport_retry_audit`, approximately lines 482-663, plus the wrapper binding in `_static_source`.

The future post-identity AST/text projection now verifies behavior, not only source SHA:

- the real wrapper constructs `AsyncOpenAI` with literal `max_retries=0` and no custom `http_client`;
- `AsyncOpenAI` passes `max_retries` and `http_client` to `AsyncAPIClient`, `BaseClient` stores the retry value, and the concrete non-overload async request loop retries only when `remaining_retries > 0`;
- the frozen async chat `create` implementation exposes no per-request `max_retries` override;
- OpenAI selects its default async HTTPX client without a custom transport;
- HTTPX direct and proxy transport construction omits a retry override, so `AsyncHTTPTransport.retries` remains the audited default `0`;
- HTTPCore direct pool/connection and HTTP/SOCKS proxy constructors all default retries to `0`, propagate that value, and the connection loop stops when no retry remains.

Unknown defaults, extra constructors, nonzero values, unbound overloads, or unproved transport propagation fail closed.

# 10. Correction C: current counterfactual authority

Harness location: `_stored_answer_counterfactual`, approximately lines 1795-1958.

After loading v1/v2/v3/v4 helpers, the harness now checks every helper path/hash, `v2.v1 is v1`, `v1.runner is current authorities.runner`, the current runner path/hash `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce`, and current controller/taxonomy module identity.

The helper roles are explicit:

```text
v2=historical normalization helper only
v3=historical artifact parser and RC2 comparator helper only
v4=historical RC3 comparator helper only
```

Historical v1/v3/v4 `SOURCE_HASHES` entries for old runner SHA `960243...edb3` must all remain separated from the current runner SHA. They cannot become current authority or imply old-runner equivalence. The complete observed projection is still recursively compared with the retained v4 projection.

# 11. Correction D: per-case persistence

Harness locations: `CASE_INVENTORY` around lines 117-168; `_initial_state` and checkpoint state machine around lines 1023-1211; `_run_layer` around lines 2051-2066.

Runner fake, timing, ledger, coupled integration, fingerprint, and protection layers now share one inventory schema. Before a case layer begins, every declared case is materialized as `unstarted` and checkpointed. Each case transition to `running` is checkpointed. Each success changes only that case to `pass` and immediately checkpoints.

If the PASS checkpoint itself fails, the in-memory PASS transition is rolled back to the active case; the layer handler then records that case as `failed`, leaves later cases `unstarted`, checkpoints the failed-closed layer state, and stops. No layer waits until aggregate success to publish its case evidence.

# 12. Correction E: no-overwrite result contract

Harness locations: `_require_existing_checkpoint_identity`, `_atomic_json`, and `_publish_result`, approximately lines 1074-1151.

Case-state updates validate both the outgoing payload run ID and any existing durable target run ID. An existing target must be a regular non-symlink JSON file bound to the same frozen validation run ID. Temp creation uses exclusive mode.

Final result publication requires both final and sibling `.tmp` to be absent and non-symlink before writing. After the exclusive temp write and before `os.replace`, the harness checks final absence again and verifies that the owned temp is a regular non-symlink. A collision fails closed; the harness does not replace an existing final result.

# 13. Correction F: protection hard assertions

Harness location: `_protections`, approximately lines 1951-2049.

Full recursive v4 projection equality remains the primary gate. Additional rejection-only cases now compare exact value/count/order blocker subsequences from the retained v4 projection and output expected/observed codes for:

- P30_NEW_05 typed blockers;
- P30_NEW_05 relation blockers;
- P30_NEW_05 exact structured, scope, and genuine-action blockers;
- QV3_019 exact genuine-action, typed, and relation blockers.

QV3_019 has no separate `citation:*` code in its complete-final-blocker list; its citation protection is therefore represented accurately as exact v4 true-invariant-record identity with frozen `citation_status` and passing provenance identity. The harness also explicitly requires P30_NEW_03 added action codes to be empty, all other six samples to have empty changed occurrences, and automatic-control emission to be false for 7/7.

These local checks cannot authorize a delta and do not replace the full v4 projection comparison.

# 14. Correction G: real-wrapper wording

Harness location: `_coupled_integration`, approximately lines 1579-1654.

The result no longer represents a measured real-wrapper invocation count. It records separately:

```text
static_real_wrapper_reachable_in_fake_route=false
selected_invoke_branch=fake
fake_direct_count=<locally measured fake count>
real_wrapper_network_evidence="no real wrapper/network evidence observed"
```

The static source call-site count is labeled `rc1_real_wrapper_static_call_site_count`, so it cannot be mistaken for a runtime provider count.

# 15. Second correction A: exception identity

The `wrapped_base_exception` case now preallocates its envelope `RuntimeError` before invocation. It requires the observed exception to be an exact `RuntimeError` distinct from both the original provider `BaseException` and the preallocated envelope exception, requires the stable runner rejection message `RC1 provider envelope exception identity mismatch`, and requires the envelope exception to be the rejection's cause. Direct propagation of the envelope `RuntimeError` therefore cannot pass.

The `envelope_raises_after_return` case likewise preallocates its envelope `RuntimeError`. It requires a distinct exact `RuntimeError`, the stable runner rejection message `RC1 provider envelope raised after thunk returned`, and the preallocated exception as cause. Direct propagation cannot pass. The exact-`BaseException` case still requires the same object; replaced and swallowed exception contracts remain rejection cases.

# 16. Second correction B: static thunk order

`_static_source` now uses parsed AST nodes, statement-list positions, direct parent bodies, and node order rather than fragment presence to establish all of the following:

- the second-invocation guard is the first `invoke_once` statement;
- `invocation_count = 1` and `outcome = "invoking"` precede `begin_provider_attempt`;
- `begin_provider_attempt` precedes the `asyncio.timeout` node;
- that `AsyncWith` directly contains the real/fake selected-invoke `If`;
- each selected branch consists of one awaited assignment and exactly one `Await` node;
- the exception-identity check is a child of the raised-outcome branch and the return-identity check is a direct child of the envelope branch;
- both identity checks precede the sole top-level `complete_sample` call;
- `complete_sample` is the penultimate success-path statement and is followed only by `return content`.

# 17. Second correction C: case result schema

Successful and failed results for `runner_fake`, `timeout_cancellation`, and `historical_ledger` now require a common non-null schema containing:

```text
expected_fake_count
observed_fake_count
expected_observation_state
observed_observation_state
return_identity_check
exception_identity_check
expected_durable_ledger_state
observed_durable_ledger_state
status
first_failure
```

Successful fake and timing cases compare explicit expected and observed observation projections. Ledger cases compare explicit expected and observed durable states, including an explicit `absent` state instead of null. Fields that do not apply use `not_applicable`; failed cases use explicit `not_observed_due_to_failure` / `not_available_due_to_failure` markers and a structured `first_failure`.

# 18. Result schema and stop contract

The single pass/failed-closed schema continues to include identities, zero operation counts, completed/failed/unstarted layers, per-layer records, unified per-case progress, fake/timing/ledger/fingerprint records, counterfactual/protection summaries, first failure, and the bounded interpretation. This stage ends after the implementation-note identity-gate correction, note update, and text-only inspection; it does not enter static review.

The first failure stops later layers. Stored-answer counterfactual remains a controller computation over immutable stored provider answers, not provider replay.

# 19. Secret and network boundary

Text-level inspection found no environment/credential/endpoint read, dotenv call, SDK client construction by the harness, socket/DNS/HTTP call, or real wrapper invocation. The future static layer reads frozen SDK and transport source files only after identity gates. Fake callables remain local and zero-argument.

No raw prompt, system text, credential, endpoint, header, environment value, or exception representation is added to result records.

# 20. Text-level self-check performed

Only approved text editing, `rg`, `sed`, `stat`, and `shasum`-class operations were used. Text-level checks confirmed:

- no obsolete `FROZEN_ROUTE` self-description remains;
- real and legacy outbound call sites are explicitly inventoried;
- wrapper/SDK/HTTPX/HTTPCore retry evidence is behaviorally projected;
- current authority and historical helper hashes are separated;
- case records start as unstarted and transition through atomic checkpoints;
- final result checks occur both before temp creation and immediately before replace;
- full v4 equality and all requested local protection cases remain present;
- no measured real-wrapper runtime count field remains;
- both strengthened exception cases preallocate and reject identity-equal envelope exceptions;
- thunk order and parent-child requirements are represented as AST node checks;
- all successful fake, timing, and ledger records flow through the common required-field payload;
- the implementation-note approval is a required CLI value, is validated as lowercase SHA-256, and is checked against the raw bytes of a regular non-symlink note before project dynamic loading and result-directory creation;
- the observed implementation-note SHA is written into identities without a hardcoded implementation-note SHA constant;
- the result directory and result file remain absent.

No Python, syntax, AST, compile, import, test, harness, or behavior validation was executed.

# 21. Operation counts

```json
{
  "python": 0,
  "import": 0,
  "ast": 0,
  "compile": 0,
  "py_compile": 0,
  "test": 0,
  "harness": 0,
  "counterfactual": 0,
  "replay": 0,
  "api": 0,
  "provider": 0,
  "network": 0,
  "retrieval": 0,
  "generation": 0,
  "dry_run": 0
}
```

# 22. Historical artifact preservation

Runner, historical prospective harness, wrapper, controller, taxonomy, evaluation, protocol, data, immutable RC2 artifact, v1/v2/v3/v4 replay files, v4 result/review, plans, and historical reports were read only and preserved. No validation result directory, case state, ledger, result, prospective run directory, or provider artifact was created.

# 23. Required next stage

The next stage is limited to read-only static review v2 and final hash freeze. It must be executed independently from the beginning and must not inherit any uncompleted conclusion from the failed static review. The only executable operations permitted in that next stage are:

- standard-library `ast.parse` and compile-only syntax checking;
- read-only source-structure inspection;
- SHA computation;
- file-scope and output-absence checking.

That next stage must not import project modules; execute harness `main` or any validation layer; execute tests, counterfactual, or replay; or perform API, provider, network, retrieval, generation, or dry-run operations. Permission to use the standard library for `ast.parse` or compile-only syntax checking does not authorize project import or harness execution.

# 24. Unresolved issues and readiness

```text
ready_for_prospective_RC3_hook_instrumented_v1_no_API_validation_static_review_v2_and_hash_freeze_only
```

No remaining issue within the bounded B01 correction scope was identified by the text-level inspection. Syntax and AST behavior remain intentionally unexecuted and are reserved for the next authorized static-review-v2 stage. This is readiness only for that static review/hash-freeze stage; it is not validation execution, test, counterfactual execution, replay, provider, network, prospective observation, or API readiness.
