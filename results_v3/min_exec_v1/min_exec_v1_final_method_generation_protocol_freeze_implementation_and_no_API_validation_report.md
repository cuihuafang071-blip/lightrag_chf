# Final-method generation protocol freeze implementation and no-API validation report

## 1. Stage

Stage:

`one_bounded_final_method_generation_protocol_freeze_implementation`

One bounded production/validation revision was completed. Validation then ran in the authorized order and reached no mismatch.

No API, real model, retrieval, dry-run, regeneration, or stability execution was performed. No git add, commit, tag, reset, or checkout was performed. No dotenv file, secret, or environment-variable value was accessed by this implementation/validation workflow.

## 2. Authorized production diff

Production modified:

1. `run_evidence_constrained_path_tests_v3.py`;
2. `experimental_protocol_v1.py`;
3. `lightrag/llm/openai.py`.

Validation modified:

4. `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`.

Report created:

- `results_v3/min_exec_v1/min_exec_v1_final_method_generation_protocol_freeze_implementation_and_no_API_validation_report.md`.

Unchanged protected production hashes:

- controller: `58ef29c5956318eef97607620b95a14998e46ea75f5a52fc9387344a034d6468`;
- taxonomy: `8e251dbbc20645a18bfb23d121688c34160cb563df857a46088985867f7c1d1e`;
- evaluation: `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114`;
- structured runner: `c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4`;
- no-retrieval runner: `50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95`.

No controller, taxonomy, evaluation, structured/no-retrieval runner, prompt text, question, triple, path, expected value, or historical artifact was modified.

## 3. Exact RC flag and preflight authority

New dedicated CLI flag:

`--final-method-rc1-protocol`

It is valid only with:

- `--final-method-convergence-mode`;
- exact fixed hold7 sample order:
  1. `P30_NEW_01`;
  2. `QV3_006`;
  3. `P30_NEW_04`;
  4. `QV3_013`;
  5. `P30_NEW_03`;
  6. `QV3_019`;
  7. `P30_NEW_05`;
- `--max-id-retry 0`;
- `--concurrency 1`;
- dotenv loading skipped;
- validation-layer side outputs disabled;
- a fresh, previously nonexistent output directory.

Before any provider call, RC preflight rejects:

- missing final-method convergence mode;
- dry-run;
- citation retry or nonzero max retry;
- any targeted promptfix;
- evidence traceability gate;
- v3.2 canonicalization/skeleton/rollback;
- v3.3 canonicalization/audit;
- v3.4 skeleton;
- stability flags or run count other than one;
- concurrency other than one;
- non-fixed or reordered hold7 scope;
- preexisting output directory, final output, or sibling temp output.

RC mode does not read ambient `LLM_MODEL`. Provider credential and endpoint inputs remain explicit runtime local inputs; only their presence is checked and neither is serialized.

## 4. Dedicated wrapper authority

Added:

`openai_complete_rc_uncached_no_retry`

The function has:

- a closed explicit signature;
- no arbitrary `**kwargs`;
- no `hashing_kv` or cache input;
- no Tenacity decorator;
- no manual loop;
- literal RC model/payload equality validation;
- `AsyncOpenAI(max_retries=0, timeout=180.0)`;
- request-level `timeout=180.0`;
- immediate propagation of connection/rate-limit/timeout/provider errors;
- immediate `InvalidResponseError` for streaming, structurally invalid, missing-choice, missing-content, or empty content responses.

The legacy `openai_complete_if_cache` implementation was not edited. Static diff shows the dedicated function was added after the complete legacy function with no deletion or modification inside the legacy function.

## 5. Actual outbound payload audit

GP03/GP04 replaced `AsyncOpenAI` with a no-network interception client and invoked the real dedicated wrapper.

Intercepted client arguments:

- `max_retries=0`;
- `timeout=180.0`;
- explicit provider base URL;
- explicit credential passed to the client, but not logged in the protocol/output.

Intercepted `chat.completions.create` payload:

| Parameter | Actual value |
| --- | --- |
| model | `Qwen/Qwen2.5-14B-Instruct` |
| temperature | `0.0` |
| top_p | `1.0` |
| max_tokens | `2048` |
| stream | `False` |
| seed | `0` |
| frequency_penalty | `0.0` |
| presence_penalty | `0.0` |
| stop | `None` |
| n | `1` |
| timeout | `180.0` |

The outbound messages contain the unchanged system prompt and rendered user prompt. No cache, retry, secret-audit, or unknown RC parameter is forwarded.

Actual outbound payload proven: `yes`.

## 6. Retry, cache, and timeout audit

Four retry layers are independently frozen:

| Layer | RC1 result |
| --- | --- |
| SDK/provider retry | `0`, proven by intercepted client `max_retries=0` |
| wrapper/network retry | `0`, dedicated function has no Tenacity/manual retry |
| application regeneration | `0`, one provider call per sample and no repair/fallback call |
| citation retry | `0`, RC preflight requires disabled retry and `max_id_retry=0` |

Timeout is enforced at three compatible points:

- protocol value `180.0`;
- client/request timeout `180.0`;
- runner outer `asyncio.timeout(180.0)` one-shot deadline.

Cache authority:

- dedicated wrapper has no read path;
- dedicated wrapper has no write path;
- closed signature accepts no cache object/flag/kwargs;
- protocol records `cache_read_enabled=False` and `cache_write_enabled=False`;
- GP07 proves zero cache authority by signature and protocol audit.

Requested seed is recorded as `0`, together with `provider_determinism_not_guaranteed=True`; seed is not represented as a determinism guarantee.

## 7. Failure atomicity

The runner now creates an ordered `RC1ObservationState` and requires exactly one provider attempt and one completion per frozen sample, in exact order. Duplicate/out-of-order attempts and incomplete observations fail closed.

All seven sample results remain in memory until `run_records` completes. `write_results` is called only afterward.

RC output behavior:

1. output directory must not exist before preflight;
2. directory is created once for the observation;
3. final output and sibling `.tmp` must both be absent;
4. rendered output is written to the sibling temp file;
5. `os.replace` atomically promotes temp to final;
6. any temp-write or replace exception removes the temp file and propagates;
7. provider/sample exception returns no results to the writer, stops later samples, and leaves final output absent;
8. a second run is rejected because the output directory already exists;
9. resume, append, overwrite, rerun, and partial-answer promotion are unavailable.

FA results:

- FA01 sample 1 failure: PASS;
- FA02 sample 4 failure: PASS;
- FA03 sample 7 failure: PASS;
- FA04 connection/timeout/rate-limit/invalid/empty response fail-fast: PASS;
- FA05 temp write failure cleanup: PASS;
- FA06 atomic rename failure cleanup: PASS.

Failure atomicity result:

`6/6 PASS`

## 8. Immutable protocol audit

`experimental_protocol_v1.py` now defines:

- `RC1GenerationProtocol`;
- `RC1SampleGenerationAudit`;
- `build_rc1_generation_protocol()`;
- `stable_rc1_protocol_sha256()`;
- protocol version `final_method_rc1_generation_protocol_v1`.

The immutable protocol records all non-secret generation, timeout, retry, cache, concurrency, output freshness, rerun, Python executable/version, and OpenAI SDK version fields.

Per-sample audit records:

- protocol version/hash;
- full wrapper source hash;
- rendered prompt SHA256;
- provider attempt count;
- SDK/wrapper/application/citation retry counts;
- timeout;
- cache read/write booleans;
- exact sample order;
- provider determinism limitation.

The final output serializes both the global protocol JSON/hash and each sample audit JSON. Protocol-log serialization also accepts the sample audit. API key, provider base URL, and request headers are absent from both audit dataclasses and output serialization.

Validated protocol SHA256 for the current Python/OpenAI SDK environment:

`4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5`

## 9. GP01-GP09

Command:

`python3 results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py --stage gp`

| Case | Result | Authority |
| --- | --- | --- |
| GP01 | PASS | exact immutable values and stable hash |
| GP02 | PASS | ambient model cannot change literal RC model |
| GP03 | PASS | actual client args intercepted |
| GP04 | PASS | actual outbound payload intercepted |
| GP05 | PASS | exactly one provider attempt |
| GP06 | PASS | all four retry layers zero |
| GP07 | PASS | cache read/write authority zero |
| GP08 | PASS | incompatible flags/order preflight-blocked |
| GP09 | PASS | fresh output and no-overwrite |

Generation protocol result:

`9/9 PASS`

## 10. Existing no-API gates

All existing gates ran after GP and FA:

| Gate | Result |
| --- | --- |
| IX | `10/10 PASS` |
| AO | `19/19 PASS` |
| CP | `7/7 PASS` |
| PB | `8/8 PASS` |
| M18 | `3/3 PASS` |
| C01/C02 | `2/2 PASS` |
| synthetic | `35/35 contract cases PASS` (`43/43 assertions`) |
| method | `18/18 contract cases PASS` (`24/24 assertions`) |
| typed safety | `10/10 PASS` |
| protected regressions | `86/86 PASS` |
| immutable stored replay | `7/7 samples`, `15/15 assertions` |
| valid manual stored-object replay | `7/7 samples`, `8/8 assertions` |

No gate called API, a real model, retrieval, or dry-run.

## 11. Hash and diff audit

Baseline hashes:

- evidence runner: `7760221e70d8fd9dbda8ac7630fe5d68e3559973704346c22e5fa7377896fb6e`;
- protocol: `8324b15db128a1d79d84a9bf6890e4a064cb5d362ecedc36bbe084d29e8ed461`;
- completion wrapper: `16a47d69bad79cf02104080b3a6b8e86fb9d2227c4c0132e0098dc2fc2bdadce`;
- AO/IX harness: `5dbccaedb4dc7b236bfc5c12b458b876b642ae9608f256e02e8af734e337bede`.

Post-revision hashes:

- evidence runner: `19c198849571cc036e9d76e28ee4bc655ec47a82404afa33595303fe1e8e2c16`;
- protocol: `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86`;
- completion wrapper: `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95`;
- validation harness: `2b2def9eb0e62cfc09c450577a255624227df1a35658b84816dd263a1fbfca24`.

Production diff remained exactly the three authorized files. Validation diff remained the authorized harness. No expected value or historical artifact was changed.

## 12. First mismatch

First mismatch:

`none`

No second implementation revision was performed after formal validation began.

## 13. Conclusion

RC1 now has a dedicated, fail-closed single-hold7 entry with literal model binding, closed explicit payload, zero retry/cache authority, three-level 180-second timeout, serial one-attempt sample execution, immutable protocol/prompt/wrapper audit, and fresh atomic output.

Actual client and provider-call arguments were proven through no-network interception, not inferred from dataclasses. Failure atomicity and all prior final-method authorities passed without controller/prompt/data changes.

## 14. Readiness

`ready_for_final_method_RC_selective_commit_and_manifest_creation_authorization_review`
