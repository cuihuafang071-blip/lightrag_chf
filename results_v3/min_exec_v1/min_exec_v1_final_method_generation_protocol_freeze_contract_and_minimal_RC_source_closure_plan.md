# Final-method generation protocol freeze contract and minimal RC source closure plan

## 1. Stage

Stage:

`bounded_final_method_generation_protocol_freeze_design_only`

Objective:

`design_explicit_single_hold7_observation_protocol_and_minimal_RC_source_closure_without_implementation`

This report is static design only. No production or validation code was modified. No harness, API, model, retrieval, replay, or dry-run was run. No git write operation was performed.

The only created file is this report. No dotenv file, secret, or environment-variable value was accessed.

RC1 scope is deliberately narrow:

- one evidence-constrained hold7 observation;
- exactly seven frozen samples in frozen order;
- one serial process;
- no full-question, baseline, stability, regeneration, or rerun capability.

## 2. Current blocker

AO07 and all current no-API gates are closed/passing, but the current completion path does not explicitly freeze generation behavior.

Current model call behavior:

- runner passes model, prompt, system prompt, empty history, API credential, and base URL;
- temperature, top_p, max_tokens, stream, seed, penalties, stop, and request timeout are omitted;
- `openai_complete_if_cache` has a Tenacity `stop_after_attempt(3)` decorator;
- each Tenacity attempt creates a new `AsyncOpenAI` client without `max_retries` or timeout;
- the installed SDK defaults are `max_retries=2` and timeout `600s` with connect timeout `5s`;
- the wrapper name mentions cache, but its implementation contains no cache lookup, cache write, cache key, or shared KV access.

The current path can therefore make up to three wrapper attempts, each with SDK retry authority, and inherits generation defaults. It is not an RC-frozen protocol.

The previous RC review blocker is resolvable within the authorized bounded surface. No controller, taxonomy, evaluation, prompt, data, or knowledge change is required.

## 3. Exact completion call chain

The exact current call chain is:

1. CLI executes `run_evidence_constrained_path_tests_v3.py`.
2. Module guard calls `main()`.
3. `main()` calls `asyncio.run(async_main())`.
4. `async_main()` parses CLI arguments, reads questions/triples/paths, selects the exact sample IDs, and awaits `run_records(...)`.
5. `run_records(...)` iterates `for run_index, record in enumerate(records, start=1)`; no gather/task pool/semaphore is used.
6. For each sample, `build_prompt(...)` constructs the final prompt. In final-method mode it embeds `build_generation_contract()` from the controller.
7. When no pre-call citation-map/prompt-leakage hard fail exists and `dry_run` is false, `run_records(...)` executes `raw_alias_answer = await llm_complete(prompt)`.
8. Runner-local `llm_complete(prompt)` calls `lightrag.llm.openai.openai_complete_if_cache(...)` with model, prompt, system prompt, empty history, API credential, and base URL.
9. Current `openai_complete_if_cache` is wrapped by Tenacity: up to three attempts for `RateLimitError`, `APIConnectionError`, `APITimeoutError`, or `InvalidResponseError`, with exponential waiting.
10. Inside each attempt the wrapper constructs `AsyncOpenAI(...)` with default headers, credential, and optional base URL. It currently omits `max_retries` and timeout.
11. The wrapper builds the system/user message list and forwards remaining `**kwargs` at the actual parameter injection point:
    `openai_async_client.chat.completions.create(model=model, messages=messages, **kwargs)`.
12. The OpenAI SDK serializes the chat-completion request and sends it to the configured OpenAI-compatible provider base URL.

There is no intervening result cache layer in this call chain. `hashing_kv` and `keyword_extraction`, if present, are removed from kwargs; neither is read as a cache.

Planned RC call chain:

`CLI -> async_main -> run_records serial loop -> llm_complete_rc -> openai_complete_rc_uncached_no_retry -> AsyncOpenAI(max_retries=0, timeout=180) -> chat.completions.create(exact payload, timeout=180)`

The planned RC wrapper is a new dedicated function. The existing legacy wrapper and its retry behavior remain unchanged for non-RC callers.

Exact call chain resolved: `yes`.

## 4. Provider parameter support

The installed async chat-completion SDK interface statically accepts:

- `model`;
- `temperature`;
- `top_p`;
- `max_tokens`;
- `stream`;
- `seed`;
- `frequency_penalty`;
- `presence_penalty`;
- `stop`;
- per-request `timeout`.

`AsyncOpenAI` also accepts client-level `timeout` and `max_retries`; its source explicitly states that `max_retries=0` disables SDK retries.

Checked optional parameter decisions:

| Parameter | SDK interface | RC1 frozen value |
| --- | --- | --- |
| seed | supported | `0` |
| frequency_penalty | supported | `0.0` |
| presence_penalty | supported | `0.0` |
| stop | supported | `None`, explicitly meaning no stop sequence |

No checked parameter is classified `provider_not_supported` at the local wrapper/SDK interface. Remote OpenAI-compatible provider acceptance cannot be proven without a request; therefore the first provider rejection must fail the whole observation. No parameter may be silently removed, translated, defaulted, or retried.

Recommended additional explicit payload invariants are `n=1`, no tools, and no response-format override. They should be recorded in the protocol audit, even though they are not needed to change the prompt.

## 5. Explicit generation contract

Authoritative RC1 values:

| Field | Frozen value |
| --- | --- |
| model | `Qwen/Qwen2.5-14B-Instruct` |
| temperature | `0.0` |
| top_p | `1.0` |
| max_tokens | `2048` |
| stream | `false` |
| seed | `0` |
| frequency_penalty | `0.0` |
| presence_penalty | `0.0` |
| stop | `None` — explicit no stop sequence |
| n | `1` |
| concurrency | `1` |
| citation retry | `0` |
| application regeneration | `0` |
| provider/SDK retry | `0` |
| network/wrapper retry | `0` |
| timeout | `180 seconds` |
| network/API error | fail-fast whole observation |
| cache read | disabled |
| cache write | disabled |
| fresh output | required |
| sample rerun | forbidden |

The model must be provided as a literal member of an immutable RC generation-protocol object, not selected from an ambient model value at call time. Credential and base URL remain runtime secret/local inputs and are never serialized.

The runner must pass every supported generation parameter explicitly to the dedicated wrapper. The wrapper must validate the exact closed parameter set before client creation and must not accept arbitrary RC `**kwargs` that could expand the payload.

`experimental_protocol_v1.py` should define an immutable, serializable RC generation-protocol record and closed version label. The evidence runner must serialize the non-secret protocol into the final output and RC manifest, including a stable protocol hash and rendered prompt hash per sample.

Explicit parameter contract complete: `yes` as a design.

## 6. Timeout/retry contract

The four retry authorities are distinct:

### SDK/provider retry

- Current: SDK default `max_retries=2` per wrapper attempt.
- RC1: construct `AsyncOpenAI(..., max_retries=0, timeout=180.0)`.
- The request call also receives `timeout=180.0` explicitly.

### Network/wrapper retry

- Current: Tenacity retries connection, rate-limit, timeout, and invalid-response errors up to three attempts.
- RC1: dedicated RC wrapper has no Tenacity decorator and no manual retry loop.
- Any connection, HTTP/provider, rate-limit, timeout, response-validation, or empty-response exception propagates immediately.

### Application regeneration

- Current final-method path already performs one generation per sample; historical retry prompt code is not used by local-alias final mode.
- RC1: exactly zero regeneration attempts. No alternate prompt, repair prompt, fallback model, or same-sample recall is allowed.

### Citation retry

- Current final manual command uses `max_id_retry=0`; local-alias mode records citation retry as disabled.
- RC1: `retry_on_invalid_ids=false`, `max_id_retry=0`, effective retry count `0`.
- A citation failure remains an audited result; it does not trigger another model call.

Timeout authority is both client/request-level and outer wall-clock:

- client timeout: `180.0` seconds;
- request timeout: `180.0` seconds;
- runner awaits the dedicated call inside an outer `asyncio.timeout(180.0)` or equivalent one-shot deadline;
- timeout produces whole-observation failure, not a partial result and not a retry.

All retry layers resolved: `yes` as a design.

## 7. Cache contract

Static current-state finding:

- `openai_complete_if_cache` does not read an old completion;
- it does not write a completion;
- it has no cache lookup key, no `hashing_kv.get_by_id`, no `upsert`, and no shared cache path;
- the misleading name alone does not create cache behavior.

RC1 nevertheless requires an explicit no-cache authority rather than relying on absence by inspection.

Planned design:

1. add a dedicated wrapper named `openai_complete_rc_uncached_no_retry` in `lightrag/llm/openai.py`;
2. expose explicit immutable flags `cache_read=false` and `cache_write=false` in the RC protocol record;
3. the dedicated wrapper contains no cache object parameter and rejects cache-related kwargs such as `hashing_kv`;
4. the evidence runner imports and calls only the dedicated wrapper in RC final-method mode;
5. legacy `openai_complete_if_cache` remains untouched for non-RC paths;
6. a static/no-network regression test monkeypatches the SDK request method and proves zero cache API calls plus exactly one provider-call attempt;
7. the RC manifest records the wrapper source hash and `cache_read=false`, `cache_write=false`.

This guarantees no cache hit and no shared-cache mutation. It does not require deleting or inspecting any existing cache.

Cache fully disabled design: `yes`.

## 8. Failure atomicity

RC1 is one observation unit containing all seven ordered samples. It is not seven independently recoverable observations.

Required behavior:

1. output directory must be newly created for the exact RC observation and empty at preflight;
2. requested final output and sibling temporary output must not exist;
3. samples execute strictly in frozen order with concurrency `1`;
4. any network/API/SDK/timeout/provider-parameter/serialization error aborts immediately;
5. no later sample is called after failure;
6. no earlier successful sample is promoted to a valid partial observation;
7. final output is written only after all seven results and all required non-API validations complete in memory;
8. write to a dedicated temporary file, flush/close, then atomically rename to the requested final output;
9. on any exception, remove only the current run's temporary file and leave the final output absent;
10. sample rerun, resume, recovery, overwrite, append, and retry are forbidden.

If an observation fails, its directory may contain a non-secret failure manifest with stage, sample ID, exception class, protocol hash, and source/data hashes, but never partial answers, request headers, credentials, or provider response bodies. That failure manifest is not a successful observation.

## 9. Minimal RC import closure

Reverse dependency review from the single CLI establishes this project-local method closure:

| File | RC1 required | Reason |
| --- | --- | --- |
| `run_evidence_constrained_path_tests_v3.py` | yes | CLI, prompt/retrieval/hold7/control flow |
| `run_structured_path_tests_v3.py` | yes | directly imported Question/Triple/Path types, readers, retrieval, formatting, environment preflight |
| `run_no_retrieval_tests_v3.py` | yes | `detect_risks` is directly imported; structured runner also imports it |
| `evidence_constrained_explanation_controller_v1.py` | yes | generation contract and final-method controller |
| `semantic_boundary_taxonomy.py` | yes | direct runner/controller dependency |
| `evaluation_engine_v1.py` | yes | direct runner import, even when validation-layer writes are disabled |
| `experimental_protocol_v1.py` | yes | direct runner import and planned RC protocol record |
| `lightrag/llm/openai.py` | yes | client construction and actual provider request |
| `minimal_execution_v1.py` | no | not imported or executed by the direct evidence-constrained CLI |
| `run_stability_controller.py` | no | not imported by the evidence runner; runner only prints a delegation notice for stability flags |

The no-retrieval and structured runners are dependency modules, not executed RC baselines. Their model-call functions are not invoked by the final-method hold7 command.

Python standard-library modules, third-party packages, and unchanged LightRAG package internals remain environment/dependency closure pinned by the exact commit and environment lock. They are not additional final-method behavior authorities, but the RC manifest must record Python and installed package versions/hashes sufficient to reproduce the wrapper/SDK interface.

Minimal RC source closure complete: `yes`.

## 10. RC1 include list

Production source files, count `8`:

1. `run_evidence_constrained_path_tests_v3.py`;
2. `run_structured_path_tests_v3.py`;
3. `run_no_retrieval_tests_v3.py`;
4. `evidence_constrained_explanation_controller_v1.py`;
5. `semantic_boundary_taxonomy.py`;
6. `evaluation_engine_v1.py`;
7. `experimental_protocol_v1.py`;
8. `lightrag/llm/openai.py`.

Frozen runtime data, count `3`:

9. `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv` — SHA256 `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf`;
10. `aquaculture_triples_v3.tsv` — SHA256 `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644`;
11. `aquaculture_reasoning_paths_v3.md` — SHA256 `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69`.

Required no-API validation harness, count `1`:

12. `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`.

RC1 minimal authority include count:

`12`

Release reports/manifests are a separately hashed evidence/documentation layer and are not counted as production/runtime authority.

## 11. RC1 exclude list

Explicitly excluded from RC1 production authority:

- `minimal_execution_v1.py`;
- `run_stability_controller.py`;
- full questions and sanity25 datasets;
- baseline comparison and three-path orchestration capability;
- stability runs;
- historical promptfix, v3.2, v3.3, and v3.4 execution modes as RC behavior;
- application retry/recovery/resume modes;
- dry-run output and historical API outputs as current RC results;
- draft triples/paths and general knowledge source files as runtime inputs;
- bulk generated reports, scores, taxonomy/protocol logs, caches, local environments, and OS/editor metadata;
- secret/local configuration values.

The structured/no-retrieval runner files are included only as imported helper dependencies; their CLI paths and provider wrappers are outside the RC1 execution authority.

## 12. Planned bounded diff

Preferred production changes:

### `run_evidence_constrained_path_tests_v3.py`

- define/select the immutable RC protocol only when final-method RC mode is explicitly enabled;
- use literal model and closed explicit generation parameters;
- call the dedicated uncached/no-retry wrapper;
- enforce concurrency `1`, frozen sample order, citation/application retry zero;
- enforce fresh output and all-seven failure atomicity;
- serialize protocol hash, non-secret parameters, rendered prompt hashes, timeout/retry/cache audit, and completion-attempt count;
- prohibit sample resume/rerun and output overwrite.

### `experimental_protocol_v1.py`

- add an immutable RC generation-protocol dataclass/version and deterministic serialization/hash helper;
- add schema fields for every non-secret generation, retry, timeout, cache, concurrency, and output-isolation value;
- keep legacy protocol records compatible.

### `lightrag/llm/openai.py`

- add one dedicated `openai_complete_rc_uncached_no_retry` function;
- no Tenacity decorator;
- `AsyncOpenAI(max_retries=0, timeout=180.0)`;
- closed exact chat-completion payload and request timeout;
- reject cache/retry expansion kwargs;
- leave existing legacy wrappers unchanged.

Planned production files:

1. `run_evidence_constrained_path_tests_v3.py`;
2. `experimental_protocol_v1.py`;
3. `lightrag/llm/openai.py`.

No modification is planned for controller, taxonomy, evaluation, no-retrieval runner, structured runner, minimal orchestrator, stability controller, prompt text, knowledge, questions, triples, paths, expected values, or historical artifacts.

If implementation requires any controller, taxonomy, evaluation, prompt, knowledge, question, triple/path, parser/schema, or expected-value change, it must stop as blocked.

## 13. Required regression gates

Before any API authorization, one bounded implementation must pass in order:

1. static source/hash/diff allowlist;
2. new generation-protocol matrix proving every exact value and stable protocol hash;
3. mocked/no-network outbound-call test proving:
   - one client;
   - `max_retries=0`;
   - timeout `180` at client/request/outer deadline;
   - exact payload including seed/penalties/stop/stream;
   - zero Tenacity/manual retry;
   - zero cache read/write;
4. mocked failure-atomicity matrix for connection, timeout, rate-limit/provider, invalid/empty response, and write failure;
5. fresh-output/no-overwrite and no-rerun guards;
6. IX `10/10`;
7. AO `19/19`;
8. CP `7/7`;
9. PB `8/8`;
10. M18 `3/3`;
11. C01/C02 `2/2`;
12. synthetic `35/35`;
13. method `18/18`;
14. typed safety `10/10`;
15. regressions `86/86`;
16. immutable stored replay `7/7 samples`, `15/15 assertions`;
17. valid manual stored-object replay;
18. hashes for all 12 RC1 authority files/data match the implementation report.

No gate authorizes API/model/retrieval/dry-run execution. First mismatch stops; expected values may not be changed to observed values.

## 14. Stop conditions

Stop implementation/readiness if:

- the dedicated RC wrapper can read or write any cache;
- existing legacy wrapper behavior must be globally changed;
- SDK/provider, network, application, or citation retry cannot be independently proven zero;
- any generation parameter remains omitted or inherits a default;
- provider rejection causes parameter removal, fallback, retry, or alternate model use;
- timeout is not one-shot and bounded by 180 seconds;
- more than one model attempt occurs for a sample;
- any failure leaves a final/partial successful observation or permits resume/rerun;
- output preexists or is shared with historical artifacts;
- concurrency differs from one or sample order changes;
- `minimal_execution_v1.py`, stability, full questions, or baseline capability enters RC1 authority;
- controller, taxonomy, evaluation, prompt, knowledge, questions, triples/paths, parser/schema, expected values, or historical artifacts require modification;
- any required no-API regression gate fails;
- API/model/retrieval/dry-run is attempted without later explicit authorization.

## 15. Readiness

The actual completion/client/request chain, SDK parameter surface, cache behavior, four retry layers, failure atomicity, minimal import closure, exact RC1 include/exclude set, and three-file bounded implementation surface are fully specified.

There is no unresolved cache authority: current cache reads/writes are absent, and the planned dedicated wrapper makes the prohibition explicit and testable. Provider support uncertainty is handled fail-fast without fallback or rerun.

Readiness:

`ready_for_one_bounded_final_method_generation_protocol_freeze_implementation`
