# prospective RC3 hook instrumented v1 no-API validation static review v2 and hash freeze

## 1. Stage

- Stage: `prospective_RC3_hook_instrumented_v1_no_API_validation_static_review_v2_and_hash_freeze_only`
- Approval: `APPROVED_STAGE=prospective_RC3_hook_instrumented_v1_no_API_validation_static_review_v2_and_hash_freeze_only`
- Stop boundary: `STOP_AFTER=static_review_v2_report_and_exact_command_freeze`
- Review mode: independent, forward-only, read-only static review from raw entry identities.
- The failed v1 review was not used as an authority or as a source of conclusions. Its file identity was checked only against the supplied failure-review token.
- No validation harness, project module, `main`, validation layer, test, counterfactual, replay, API, provider, network, retrieval, generation, or dry-run path was executed.

## 2. Files/operations

Only this file was created:

- `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_static_review_v2.md`

No existing file was modified. In particular, the harness, implementation note, plan, support note, failed review, runner, controller, taxonomy, wrapper, protocol, evaluation module, historical harness, replay helpers, artifact, and runtime files were not modified.

Read-only operations used: `shasum -a 256`, `stat`, `find`, `rg`, `sed`, `git status`, raw-byte reads, raw newline counts, standard-library `ast.parse`, and `compile(source, path, "exec")` without executing the resulting code object. Static Python inspection parsed source text only and did not import the harness or any project/package module.

The independent route selector was based on the exact nested `If` chain in the AST. A preliminary broad string-occurrence selector was discarded because the same predicate also appears in the earlier pre-provider guard; no source file was changed and no conclusion was taken from that preliminary selector.

## 3. Entry identities and B01 closure

All required entry identities matched before the substantive review continued:

| Identity | Path | Approved/frozen SHA-256 | Observed SHA-256 | Result |
|---|---|---|---|---|
| harness | `results_v3/min_exec_v1/validate_prospective_RC3_hook_instrumented_v1_no_API.py` | `5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984` | `5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984` | pass |
| implementation note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_implementation_note.md` | `40071236135a6f18b40b3075d9cd61e6fa2c1f0461db620eeea1ed0b9a87ae09` | `40071236135a6f18b40b3075d9cd61e6fa2c1f0461db620eeea1ed0b9a87ae09` | pass |
| plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_harness_plan.md` | `dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc` | `dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc` | pass |
| support note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_forward_only_validation_support_implementation_note.md` | `04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1` | `04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1` | pass |
| current runner | `run_evidence_constrained_path_tests_v3.py` | `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce` | `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce` | pass |
| historical harness | `results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py` | `79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5` | `79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5` | pass |

Non-authoritative failed-review identity: `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_static_review.md` observed `391599a248b5b08b1d38e76396f687e30b591b8863ff606c233f2f9914147523`, matching `FAILED_STATIC_REVIEW_SHA`. Its conclusions were not inherited.

B01 is closed:

- `_parse_args` contains required `--approved-implementation-note-sha256`.
- `_pre_import_gate` first validates the supplied note SHA as lowercase 64-hex, then requires the note to be non-symlink, present, and a regular file, computes its raw-byte SHA-256, and requires equality to the approved CLI value.
- `main` invokes `_pre_import_gate(args)` before `RESULT_DIR.mkdir()` and before `_execute_validation`, which is the only route to dynamic project-module loading.
- The observed raw note SHA is returned as `identities["implementation_note_sha256"]`.
- The specific approved note SHA `400712...ae09` does not occur in the harness source; the harness therefore does not hard-code that note identity.
- New note-related errors `IMPLEMENTATION_NOTE_CLI_SHA_INVALID`, `IMPLEMENTATION_NOTE_SYMLINK`, `IMPLEMENTATION_NOTE_MISSING`, `IMPLEMENTATION_NOTE_NOT_REGULAR_FILE`, and `IMPLEMENTATION_NOTE_IDENTITY_MISMATCH` are all in `_preflight_failure`'s allowlist.

## 4. Syntax/import safety

- Harness raw bytes: `138749`; LF: `2609`; CRLF: `0`; standalone CR: `0`; final LF: yes.
- Standard-library `ast.parse`: pass.
- `compile(source, path, "exec")` compile-only: pass; the code object was not executed.
- Top-level imports are standard-library only: `argparse`, `ast`, `asyncio`, `hashlib`, `importlib.util`, `inspect`, `json`, `os`, `re`, `sys`, `dataclasses`, `pathlib`, `types`, and `typing`, plus `__future__.annotations`.
- Top-level nodes are the module docstring, standard-library imports, constant/type assignments, function/class definitions, and one main guard. There is no top-level project load, network call, output-directory creation, result publication, validation call, or `asyncio.run`.
- The sole top-level conditional is `if __name__ == "__main__": main()`; only the main guard calls `main`.

## 5. Route/thunk

- Exact frozen route: flags -> `validate_rc1_preflight` -> RC3 occurrence-version resolution/protocol construction -> `run_records` -> `llm_complete_rc1`.
- `async_main` has exactly one call each to `parse_args`, `resolve_occurrence_polarity_contract_version`, `validate_rc1_preflight`, `build_rc1_generation_protocol`, and `run_records`, in that source order. The relevant `run_records` keyword bindings are exact.
- Frozen flags force RC1/RC2/RC3 on, convergence mode on, dry-run off, retry-on-invalid-IDs off, `max_id_retry=0`, `concurrency=1`, dotenv loading skipped, validation layer disabled, all promptfix/canonicalization/skeleton/stability alternatives off, and `stability_runs=1`.
- The exact provider selection chain is construction-error guard -> prompt-global-ID guard -> dry-run -> RC1 -> legacy. The independent AST review found one such chain. The pre-provider RC1 guard precedes it.
- Under the frozen values, dry-run, legacy `llm_complete`, `openai_complete_if_cache`, retry/regeneration, cache, stability, and fallback generation are unreachable. `run_records` has one RC1 generation site, one legacy site in the mutually exclusive legacy branch, and no direct wrapper bypass.
- `_validation_provider_invoke_once` has exactly three AST occurrences, all confined to `llm_complete_rc1`; it does not propagate into CLI, `run_records`, or `async_main`.
- The nested `invoke_once` order is: second-call guard -> set invocation count to one -> set outcome to invoking -> `begin_provider_attempt` -> `asyncio.timeout` -> exactly one await of either fake or real wrapper.
- The real branch has one static call to `openai_complete_rc_uncached_no_retry`; the fake branch has one await of the injected thunk.
- Envelope exception-object identity and return-object identity checks occur before the sole successful `complete_sample`; `complete_sample` is the penultimate success statement and the final statement returns `content`.

## 6. Retry closure

- Wrapper `openai_complete_rc_uncached_no_retry` is undecorated, constructs exactly one `AsyncOpenAI`, passes `max_retries=0`, does not pass a custom `http_client`, and has exactly one `client.chat.completions.create` call.
- The frozen chat `create` method exposes no per-request `max_retries` override and performs one `_post`.
- `AsyncOpenAI.__init__` propagates `max_retries` and the default `http_client`; `AsyncAPIClient` propagates the setting to `BaseClient` and the default async HTTPX client.
- The OpenAI async request loop is `range(max_retries + 1)` with `remaining_retries = max_retries - retries_taken`. With zero, it has exactly one request iteration and zero remaining retries; timeout, connection, and retryable HTTP-status continuation guards are false.
- HTTPX `AsyncClient` defaults `transport=None`; both direct and proxy client initialization construct `AsyncHTTPTransport` without a retry override. `AsyncHTTPTransport` defaults `retries=0`.
- The direct pool receives `retries=retries`. HTTP and SOCKS proxy constructors receive their own default zero; their HTTPCore constructors propagate that zero.
- HTTPCore `AsyncHTTPConnection`, `AsyncConnectionPool`, `AsyncHTTPProxy`, and `AsyncSOCKSProxy` all default `retries=0`; the pool propagates `self._retries` to connections.
- Result: direct HTTP/HTTPS, HTTP proxy, and SOCKS proxy retry routes all close at zero.

## 7. Fake/ledger/schema

- Fake functions increment their own nonlocal counters; the coupled case increments a direct aggregate and requires exactly seven calls.
- Return identity uses object identity, including an equal-but-distinct string rejection. Exception cases cover exact base exception, wrapped, replaced, swallowed, and post-return envelope exception behavior; equal type/value cannot substitute for exact object identity.
- Declared and exercised inventory is complete: runner fake `12`, timeout/cancellation `4`, historical ledger `12`, coupled integration `7`, independent fingerprint `7`, and protections `12` cases.
- Historical ledger cases cover intent write failure, invoking write failure, all three terminal write failures, returned/failed/unknown envelope terminals, out-of-order, duplicate, complete seven, and prohibited eighth attempt.
- Initial checkpoints represent unstarted cases and running validation; case transitions publish running, pass, and failed records. Layer completion and failure also publish checkpoints.
- A pass checkpoint publication failure rolls in-memory state back to running/active/unstarted. Atomic JSON failures remove the temporary file. Historical failing-ledger writes verify durable rollback to the prior state.
- Runner-fake, timeout/cancellation, and historical-ledger cases share the required expected/observed schema for fake count, observation state, return identity, exception identity, durable ledger state, status, and first failure. Pass records require `first_failure=not_applicable`; failed records use the same schema with explicit unavailable/not-observed values.
- Final-result publication checks nonexistence before creation and again immediately before replace, creates the temp file exclusively, and cannot overwrite an existing final result.

## 8. Fingerprint/artifact

- Expected fingerprints are independently computed from raw prompt bytes, the frozen system prompt, canonical empty-history bytes, frozen request scalars, and raw wrapper-source SHA. The expected function does not call a runner fingerprint helper.
- Observed fingerprints use one `llm_complete_rc1` capture route per source-level loop body; the envelope captures the opaque fingerprint and invokes the fake thunk once. Runtime case invariants require one captured fingerprint, one fake call, and exact expected/observed equality per sample.
- System prompt, history encoding, model, temperature, top-p, max tokens, stream, seed, penalties, stop, `n`, timeout, and wrapper bytes are frozen on both sides.
- Artifact identity: SHA-256 `439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3`; bytes `972522`; LF `21195`; CRLF `0`; standalone CR `0`; final LF yes.
- Prompt extraction requires one `### Prompt` node followed by `### 模型回答`, exact separators, and an exact ````text` fence. The prompt is obtained by direct source slicing. There is no strip, normalization, line splitting/joining, or reconstruction.
- Result records contain prompt/system/history/wrapper hashes and expected/observed fingerprints, not raw prompts or the raw system prompt; `raw_prompts_recorded` is explicitly false.

## 9. Counterfactual/protections

- v1-v4 helper paths and hashes are frozen. Runtime binding checks require `v2.v1 is v1`, `v1.runner is` the current loaded runner, and v1 controller/taxonomy to be the current loaded authorities.
- Current runner path/hash is required to be `run_evidence_constrained_path_tests_v3.py` / `5b44b36c...a120ce`.
- Historical helper runner hash `960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3` is explicitly separated from the current runner and is used only by historical normalization/parser/comparator helpers. It is not accepted as current authority and no old-runner equivalence is claimed.
- The v4 comparison projection includes `completed_samples`, complete `rc2_surface_progress`, and complete `rc3_progress`. `_first_diff` recursively checks exact type, dict key set, list length/order, and scalar equality; expected and observed JSON-shaped projections are compared in full.
- The only allowed changed-occurrence sample is `P30_NEW_03`; it must add no action codes. `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `QV3_019`, and `P30_NEW_05` must have empty changed occurrences.
- `QV3_019` preserves genuine-action, typed, relation, and citation/provenance invariants. `P30_NEW_05` preserves typed, relation, structured, scope, and genuine-action blockers with value/count/order identity against v4.
- `automatic_control_decision_emitted` is required false for all seven samples.
- Provider replay count is fixed at `0`; stored-answer counterfactual count is fixed at `1` only for a future harness execution. This static review executed neither.

## 10. Complete identity freeze

Entry plus harness dependency freeze: `44/44` unique required identities matched. The failed-review SHA is an additional matched non-authoritative provenance identity.

### Core authorities and replay identities

| Path/identity | SHA-256 or frozen identity |
|---|---|
| validation harness | `5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984` |
| implementation note | `40071236135a6f18b40b3075d9cd61e6fa2c1f0461db620eeea1ed0b9a87ae09` |
| harness plan | `dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc` |
| support note | `04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1` |
| `run_evidence_constrained_path_tests_v3.py` | `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce` |
| `lightrag/llm/openai.py` | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` |
| `evidence_constrained_explanation_controller_v1.py` | `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70` |
| `semantic_boundary_taxonomy.py` | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` |
| `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` |
| `experimental_protocol_v1.py` | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` |
| historical harness `execute_prospective_RC3_hold7_API_observation.py` | `79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5` |
| replay v1 | `ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6` |
| replay v2 | `a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8` |
| replay v3 | `8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c` |
| replay v4 | `de529d9e87cd0e3fa818094e7f2b7a38d0836eaeb5f88dcdfa0f77745dbca13d` |
| v4 result | `31493b6dd82f0b9b4d92af1057b4432bf8e06a873696bc5358ef76c95f104527` |
| v4 completion review | `b3a412e919df44e152400bea090fa3be97093f708429c4529869e75af6904f57` |
| immutable RC2 artifact | `439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3`; `972522` bytes |

### Additional frozen project/input identities

| Path | SHA-256 |
|---|---|
| `run_structured_path_tests_v3.py` | `c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4` |
| `run_no_retrieval_tests_v3.py` | `50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95` |
| `lightrag/utils.py` | `b8666c604101631bcd07b0928ef964d6769dc7ead465e57292cbc3e564c813c0` |
| `lightrag/types.py` | `8068ed0be2af8ccb801d0f6764b03d9dca276a82ce1a86ac1d763283726ffbb9` |
| `lightrag/api/__init__.py` | `142ff8e756ee96a325463f0d810f252bc0a0859447dcbaa727d247c8d2fc13d4` |
| hold7 input TSV | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` |
| `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` |
| `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` |

### Python/OpenAI/HTTPX/HTTPCore identities

- Python: `3.11.15` from frozen `.venv/pyvenv.cfg`; config SHA `d3bdcda64c762b963f67c9886583ff5c6a49e33c07ebc6e7a6b5ef955ac12f5d`. `.venv/bin/python` is the expected symlink to `python3.11`; dereferenced binary SHA `6ea653217312720b1c08d95abe7d32e8843b5e1c3707b173bc128dd5c01e5450`.
- OpenAI `2.38.0`: METADATA `4e78b9446f14b7ea08651c1c577113801fc8cd192700096f6b446ed8af2426ef`; `openai/__init__.py` `79e06426d1184e621ce43a356f4dc8b31e975d633293e2c6536f40fb0955f5b8`; `_client.py` `26302cea9533aa1c9b1ce433708978fa0e1704a1d8d326eb0ede5e0347fe876a`; `_base_client.py` `de8a3777d353122a242dd7376bf814668d7557675b81fe36b994d3f65a598c83`; `_constants.py` `5a60b0813e2d1a616c4ab96d6f6e9fddb33c7ed532158933877d8dcb9ca5f92a`; `_exceptions.py` `d8032cda3acc18a75386e641fe1b57f84512aa2107243fe47e8c8c5b1eaf119b`; `_types.py` `3947cc81519a2390adb44798be0215c86068b99a318e95ef0e2215235323258f`; async chat completions `5b2bea4b7c3577128467c98f109cdc91f96a70b529707cbf2294a08f6f58eca6`.
- HTTPX `0.28.1`: METADATA `febb9b0f8f3e80d57c8199c304f35c4336e8581d1d18d7983c92766b82793b25`; `_client.py` `c43f941baefe58c91e96d00039e1868fe719d91453026d7db1647194563bff8d`; async default transport `03379a454c95c0271c4f2c8d25ec437f49f57457f3cf2769748420bf0ecf2e79`.
- HTTPCore `1.0.9`: METADATA `fe2d4fda6199128978779e0cf27f3c045c531863fcdd987eacc74f3a18d41c21`; async connection `e8e70f5ea3047dcd01537f3ffa21d4343775bca4937365154f4f57a8d6ff04e9`; pool `0ce210dacd9909ff6a7f0c61ccca6b4cf2ea08bf0ec465e2285eaa447c6f5726`; HTTP proxy `db3564ae5bfe0ecfab5866aa69796b84426201014fa36dc14f71aafec5a80575`; SOCKS proxy `94b2a02e58203df84596a8b438378190e5afb7d0a0841054caab27b14d6dc7a4`.

All 40 entries in the harness `FROZEN_FILES` inventory matched in source order. No frozen dependency mismatch was observed.

## 11. Secret/network boundary

- `.env` and all credential/token/endpoint/secret values were not read.
- The harness and project modules were not imported. No dynamic loader was invoked.
- Harness execution count: `0`; validation-layer execution count: `0`; test count: `0`; counterfactual execution count: `0`; replay count: `0`.
- API: `0`; provider: `0`; network: `0`; retrieval: `0`; generation: `0`; dry-run: `0`.
- Static source inspection observed environment-variable names only as source text; it did not evaluate `os.getenv` or disclose any value.

## 12. Output freshness

Immediately before this report was created:

| Path | Exists | Symlink | Freshness |
|---|---:|---:|---|
| `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/` | no | no | pass |
| `.../min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_result.md` | no | no | pass |
| `.../case_state.json` | no | no | pass |
| this review v2 target | no | no | pass before authorized creation |

Thus the frozen harness output directory, final result, and case state are absent. This static review did not create any of them.

## 13. Frozen command

The unique future command is recorded exactly below and was not executed:

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  results_v3/min_exec_v1/validate_prospective_RC3_hook_instrumented_v1_no_API.py \
  --approved-harness-sha256 5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984 \
  --approved-implementation-note-sha256 40071236135a6f18b40b3075d9cd61e6fa2c1f0461db620eeea1ed0b9a87ae09 \
  --approved-plan-sha256 dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc \
  --approved-support-note-sha256 04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1 \
  --frozen-validation-run-id 20260716_prospective_rc3_hook_instrumented_v1_no_api_01
```

No alternate command, omitted flag, substituted path, or modified identity is authorized by this review.

## 14. Blocking findings

None.

No entry mismatch, B01 gap, syntax/import hazard, route/thunk escape, retry opening, fake/ledger/schema gap, fingerprint/artifact mismatch, counterfactual/protection gap, dependency identity mismatch, secret/network boundary violation, or output freshness collision was found by this independent static review v2.

## 15. Readiness

`ready_for_exactly_one_prospective_RC3_hook_instrumented_v1_no_API_validation_execution_only`

This is readiness only for exactly one future execution of the frozen no-API validation command. It is not API readiness, provider readiness, prospective-observation readiness, production readiness, replay authority, or old-runner equivalence.

## 16. 下一阶段任务草稿，仅草稿

草稿：在新的明确阶段审批下，仅执行第 13 节冻结命令一次；不得修改命令、文件、身份、run ID 或输出路径；执行后只审查该次 no-API validation 的新鲜输出、case state、计数、失败闭包和最终 SHA，并在该阶段规定的停止边界停止。

本节仅为草稿，不构成执行授权；当前阶段在本 review v2 与命令冻结后停止。
