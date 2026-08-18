# Prospective RC3 hold7 API observation implementation note

## 1. Stage

Stage:

```text
bounded_prospective_RC3_hold7_API_observation_preflight_and_execution_implementation_only
```

This stage created a standalone fail-closed preflight harness and this implementation note. It performed read-only source, data, virtual-environment, SDK, retry-path, and SHA256 inspection plus text-level static review. It did not execute Python, import project modules, compile, test, invoke the harness, call an API/provider, retrieve, generate, dry-run, or replay.

The implementation is intentionally incomplete. The frozen runner has no approved provider callback/hook, and direct harness ownership of the dedicated wrapper would require copying the prompt/retrieval/post-response method chain. Both are prohibited. The harness therefore stops at the allowlisted preflight code `OUTBOUND_CALLABLE_UNAVAILABLE` before any project import, run-directory creation, attempt intent, or provider entry.

## 2. Files created

Only these files were created:

```text
results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hold7_API_observation_implementation_note.md
```

No production, prompt, controller, detector, taxonomy, evaluation, protocol, data, replay harness/result, or plan file was changed. No run directory, run manifest, attempt ledger, summary, sample result, or final provider output was created.

## 3. Frozen plan, model, order, and generation contract

Plan identity:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hold7_API_observation_plan.md
SHA256=5024eee935bfd834d13e02a3add6f23b941f2752881e7e1485a74177c0bdced5
```

Frozen model:

```text
Qwen/Qwen2.5-14B-Instruct
```

Frozen hold7 order:

```text
P30_NEW_01
QV3_006
P30_NEW_04
QV3_013
P30_NEW_03
QV3_019
P30_NEW_05
```

The frozen generation contract remains `temperature=0.0`, `top_p=1.0`, `max_tokens=2048`, `stream=false`, requested seed `0`, frequency and presence penalties `0.0`, `stop=null`, `n=1`, timeout `180.0`, and concurrency `1`. SDK, wrapper/network, application-regeneration, and citation retries are all `0`; fallback, cache read/write, and cache substitution are disabled; the maximum provider-attempt budget is `7`.

## 4. Frozen SHA256 identities

### Project-local method and prompt closure

| Relative path | SHA256 |
| --- | --- |
| `run_evidence_constrained_path_tests_v3.py` | `960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3` |
| `evidence_constrained_explanation_controller_v1.py` | `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70` |
| `semantic_boundary_taxonomy.py` | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` |
| `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` |
| `experimental_protocol_v1.py` | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` |
| `run_structured_path_tests_v3.py` | `c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4` |
| `run_no_retrieval_tests_v3.py` | `50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95` |
| `lightrag/llm/openai.py` | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` |
| `lightrag/utils.py` | `b8666c604101631bcd07b0928ef964d6769dc7ead465e57292cbc3e564c813c0` |
| `lightrag/types.py` | `8068ed0be2af8ccb801d0f6764b03d9dca276a82ce1a86ac1d763283726ffbb9` |
| `lightrag/api/__init__.py` | `142ff8e756ee96a325463f0d810f252bc0a0859447dcbaa727d247c8d2fc13d4` |

The final-method system prompt and prompt assembly are source literals in the frozen runner; the generation contract is in the frozen controller/protocol files; structured reading, retrieval, formatting, and risk detection are frozen by the files above. No separate mutable prompt/template file was found on this route.

### Inputs and prerequisite evidence

| Relative path | SHA256 |
| --- | --- |
| `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv` | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` |
| `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` |
| `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` |
| `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md` | `31493b6dd82f0b9b4d92af1057b4432bf8e06a873696bc5358ef76c95f104527` |
| `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_v4_completion_review.md` | `b3a412e919df44e152400bea090fa3be97093f708429c4529869e75af6904f57` |

Read-only TSV inspection confirmed exactly the frozen seven IDs in the declared order. Read-only review inspection confirmed v4 status `pass`, first mismatch `null`, replay count `1`, provider/retrieval/generation/dry-run counts `0`, RC2 reproduction `7/7`, RC3 counterfactual completion `7/7`, and automatic control false for all seven. These remain prerequisite replay evidence, not provider-pass evidence.

### Runtime and retry-critical SDK closure

| Relative path | SHA256 |
| --- | --- |
| `.venv/pyvenv.cfg` | `d3bdcda64c762b963f67c9886583ff5c6a49e33c07ebc6e7a6b5ef955ac12f5d` |
| `.venv/bin/python` | `6ea653217312720b1c08d95abe7d32e8843b5e1c3707b173bc128dd5c01e5450` |
| `.venv/lib/python3.11/site-packages/openai-2.38.0.dist-info/METADATA` | `4e78b9446f14b7ea08651c1c577113801fc8cd192700096f6b446ed8af2426ef` |
| `.venv/lib/python3.11/site-packages/openai/__init__.py` | `79e06426d1184e621ce43a356f4dc8b31e975d633293e2c6536f40fb0955f5b8` |
| `.venv/lib/python3.11/site-packages/openai/_client.py` | `26302cea9533aa1c9b1ce433708978fa0e1704a1d8d326eb0ede5e0347fe876a` |
| `.venv/lib/python3.11/site-packages/openai/_base_client.py` | `de8a3777d353122a242dd7376bf814668d7557675b81fe36b994d3f65a598c83` |
| `.venv/lib/python3.11/site-packages/openai/_constants.py` | `5a60b0813e2d1a616c4ab96d6f6e9fddb33c7ed532158933877d8dcb9ca5f92a` |
| `.venv/lib/python3.11/site-packages/openai/_exceptions.py` | `d8032cda3acc18a75386e641fe1b57f84512aa2107243fe47e8c8c5b1eaf119b` |
| `.venv/lib/python3.11/site-packages/openai/_types.py` | `3947cc81519a2390adb44798be0215c86068b99a318e95ef0e2215235323258f` |
| `.venv/lib/python3.11/site-packages/openai/resources/chat/completions/completions.py` | `5b2bea4b7c3577128467c98f109cdc91f96a70b529707cbf2294a08f6f58eca6` |
| `.venv/lib/python3.11/site-packages/httpx-0.28.1.dist-info/METADATA` | `febb9b0f8f3e80d57c8199c304f35c4336e8581d1d18d7983c92766b82793b25` |
| `.venv/lib/python3.11/site-packages/httpx/_client.py` | `c43f941baefe58c91e96d00039e1868fe719d91453026d7db1647194563bff8d` |
| `.venv/lib/python3.11/site-packages/httpx/_transports/default.py` | `03379a454c95c0271c4f2c8d25ec437f49f57457f3cf2769748420bf0ecf2e79` |
| `.venv/lib/python3.11/site-packages/httpcore-1.0.9.dist-info/METADATA` | `fe2d4fda6199128978779e0cf27f3c045c531863fcdd987eacc74f3a18d41c21` |
| `.venv/lib/python3.11/site-packages/httpcore/_async/connection.py` | `e8e70f5ea3047dcd01537f3ffa21d4343775bca4937365154f4f57a8d6ff04e9` |
| `.venv/lib/python3.11/site-packages/httpcore/_async/connection_pool.py` | `0ce210dacd9909ff6a7f0c61ccca6b4cf2ea08bf0ec465e2285eaa447c6f5726` |

The frozen virtual environment reports Python `3.11.15`; OpenAI SDK metadata reports `2.38.0`; HTTPX metadata reports `0.28.1`; HTTP Core metadata reports `1.0.9`. The harness verifies the runtime executable, Python version, metadata, and retry-critical sources before the outbound-ownership stop.

## 5. Pending identity resolution

The enumerated plan, local method/prompt closure, inputs, v4 prerequisite evidence, Python runtime, provider wrapper, and retry-critical OpenAI/HTTPX/HTTP Core files were resolved and frozen read-only.

`pending identity全部解决=false`. There is no approved provider callback/hook identity to freeze because the frozen runner exposes none. Consequently an actual execution closure cannot be completed: there is no lawful code identity for the required ledger-wrapped outbound boundary. This is a structural implementation blocker, not a missing hash that may be guessed or deferred.

The canonical invocation identity for this fail-closed harness is fully calculated below, but it authorizes only the preflight that terminates at `OUTBOUND_CALLABLE_UNAVAILABLE`; it does not authorize an API call.

## 6. Unique outbound callable and call-chain evidence

Static inspection established this frozen call chain:

```text
async_main
-> run_records
-> llm_complete_rc1
-> openai_complete_rc_uncached_no_retry
-> AsyncOpenAI.chat.completions.create
```

Evidence in `run_evidence_constrained_path_tests_v3.py`:

- the dedicated wrapper is imported directly at line 49;
- `llm_complete_rc1()` begins the runner's in-memory observation attempt, then directly invokes `openai_complete_rc_uncached_no_retry()` at line 5605;
- `run_records()` has no provider callable/callback/hook parameter;
- `run_records()` internally constructs `RC1ObservationState` at lines 5678–5680;
- repository text search found no callback/hook/provider-callable injection symbol on this frozen route.

The existing `RC1ObservationState` is not the required ledger: it mutates only in memory, is not atomically persisted before the outbound call, and cannot be supplied by the external harness. Completed-sample count cannot prove outbound-attempt count, especially after timeout or connection ambiguity.

Approved design 1, direct harness wrapper ownership, cannot preserve the complete runner method chain without copying prompt/retrieval/post-response orchestration. Approved design 2, callback/hook injection, is unavailable. Monkey-patching the imported wrapper or runner global is forbidden. Therefore the harness contains no dynamic project import and no provider call; it fails closed before either could occur.

## 7. SDK and transport retry=0 evidence

The dedicated wrapper `lightrag/llm/openai.py:160–245`:

- accepts a closed generation payload;
- constructs `AsyncOpenAI(..., max_retries=0, timeout=timeout)` at lines 216–221;
- invokes `client.chat.completions.create(...)` once;
- contains no retry decorator, manual retry loop, cache lookup/write, fallback model, or alternate provider branch.

The frozen OpenAI SDK default is `DEFAULT_MAX_RETRIES=2`, so the default cannot be assumed. The explicit wrapper override is decisive. In frozen `_base_client.py`, `max_retries=0` makes `range(max_retries + 1)` contain one iteration and makes `remaining_retries=0`; timeout, connection, and status retry branches all require `remaining_retries > 0` and therefore cannot continue.

The frozen OpenAI async default HTTP client supplies no custom retry transport. Frozen HTTPX `AsyncHTTPTransport` has `retries=0` by default and passes that value to HTTP Core; the frozen HTTP Core async connection pool and connection therefore receive zero connection retries. These claims are identity-bound by the hashes in section 4.

This retry evidence does not solve ledger ownership. A wrapper may be one-shot while the external harness still lacks a legal way to atomically bind intent to that wrapper's actual invocation.

## 8. Pre-import/pre-provider gate

The harness imports only Python standard-library modules at file load. Before any possible project dynamic import or provider entry, `_preflight()` verifies:

1. exact CLI shape and order;
2. approved plan hash and observed plan bytes;
3. approved harness hash and observed harness bytes;
4. canonical invocation manifest hash and normalized argv;
5. exact non-sensitive environment literals;
6. credential and endpoint variable-name presence only, without reading values;
7. current working directory, virtual-environment executable, and Python version;
8. every frozen file identity in section 4;
9. exact seven-row question order;
10. frozen generation, method-mode, retry, fallback, cache, concurrency, and budget constants;
11. absence of the run directory and all planned output/temp paths;
12. unique outbound ownership.

Check 12 deterministically fails with `OUTBOUND_CALLABLE_UNAVAILABLE`. The harness has no `mkdir`, no project dynamic import, and no outbound callable reference. Thus the failure remains before run-directory creation and provider attempt count remains `0`.

## 9. Invocation manifest and self-hash rule

The fixed schema is:

```text
schema_version
python_executable_relative_path
harness_relative_path
argv
LLM_MODEL
PYTHONDONTWRITEBYTECODE
frozen_run_id
plan_sha256
harness_sha256
invocation_manifest_sha256
```

Serialization is UTF-8, `ensure_ascii=false`, `sort_keys=true`, and `separators=(",", ":")`, without BOM or trailing newline. `<SELF_SHA256>` occurs only:

1. in `invocation_manifest_sha256`; and
2. as the normalized value immediately following the single `--approved-invocation-manifest-sha256` argv flag.

The code checks that the flag occurs exactly once at its frozen position, replaces only the immediately following value in a copied argv list, requires the raw approval to be 64 lowercase hexadecimal characters, recomputes the manifest hash, and compares it exactly. The raw Shell spelling is not hashed.

Canonical invocation manifest SHA256:

```text
ea17ae5fab98602ccd21ec3a12190ac2256d5f7e1d8603f3619844cb540d9875
```

The manifest contains no credential name/value, endpoint name/value, header, environment dump, or secret-derived field.

## 10. Exact normalized argv

The exact normalized `sys.argv` is:

```json
[
  "results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py",
  "--approved-plan-sha256",
  "5024eee935bfd834d13e02a3add6f23b941f2752881e7e1485a74177c0bdced5",
  "--approved-harness-sha256",
  "4d0815dbcf4d2a594ca290c1d7d42def5f3626f973e30ab32e3f0f4dc57251ba",
  "--approved-invocation-manifest-sha256",
  "<SELF_SHA256>",
  "--frozen-run-id",
  "20260716_qwen25_14b_rc3_hold7_once_01"
]
```

The harness separately requires:

```text
LLM_MODEL=Qwen/Qwen2.5-14B-Instruct
PYTHONDONTWRITEBYTECODE=1
```

Only the presence of `SILICONFLOW_API_KEY` and `SILICONFLOW_BASE_URL` names is checked; their values are never read, hashed, serialized, or printed. No `.env` loader is imported. The frozen internal runner vector includes `--skip-dotenv`.

## 11. Frozen run ID and future output path

Frozen run ID:

```text
20260716_qwen25_14b_rc3_hold7_once_01
```

Reserved future path:

```text
results_v3/min_exec_v1/prospective_RC3_hold7_API_observation_20260716_qwen25_14b_rc3_hold7_once_01/
```

Planned children are `run_manifest.json`, `attempt_ledger.json`, `observation_summary.md`, `final_method_hold7_api_output.md`, their sibling `.tmp` paths, and `samples/`. Static inspection confirmed that the run directory does not exist. The incomplete harness never creates it.

## 12. Preflight failure publication

The only stderr form is:

```text
PREFLIGHT_FAILED code=<ALLOWLISTED_CODE> provider_attempt_count=0
```

Allowlisted codes are:

```text
CLI_INVALID
PLAN_IDENTITY_MISMATCH
HARNESS_IDENTITY_MISMATCH
INVOCATION_MANIFEST_MISMATCH
ENV_LITERAL_MISMATCH
PROVIDER_INPUT_NAMES_MISSING
RUNTIME_IDENTITY_MISMATCH
FROZEN_IDENTITY_MISMATCH
HOLD7_ORDER_MISMATCH
OUTPUT_NOT_FRESH
CONTRACT_MISMATCH
OUTBOUND_CALLABLE_UNAVAILABLE
INTERNAL_PREFLIGHT_FAILURE
```

Unknown exceptions collapse to `INTERNAL_PREFLIGHT_FAILURE`. No exception representation, environment value, endpoint, header, stack trace, run directory, manifest, summary, sample file, temporary file, or machine-readable preflight artifact is published.

## 13. Attempt-ledger state machine

The dormant `AttemptLedger` implements this atomic state sequence:

```text
absent
-> intent (atomically persisted before any authorization to call)
-> invoking (atomically claims the intent once; invocation_count=1)
-> returned | failed | unknown (atomically persisted terminal state)
```

It enforces exact hold7 order, one intent per sample, one wrapper invocation per intent, and a maximum of seven intents. A timeout or ambiguous connection must terminate as `unknown` and permanently consume the attempt. Second intent, second invocation, out-of-order sample, or eighth attempt raises terminal failure.

The ledger is deliberately not instantiated: without an approved hook, no code can prove that its `invoking` transition encloses the real outbound call. It must not be treated as implemented execution ownership merely because its state machine exists.

## 14. Partial-failure and isolated-output rules

The approved future rule remains first-failure stop: preserve each already atomically completed sample and the current safe raw response if available; atomically record returned/failed/unknown; mark remaining samples unstarted; never retry, regenerate, fall back, substitute cache,补跑,续跑, or automatically restart.

This harness cannot lawfully reach that execution phase. It performs no directory creation and no partial-result write. A future implementation may activate the ledger/output lifecycle only after a separately approved production-level callback/hook exists and is frozen without changing prompt, retrieval, payload, or post-response controller semantics.

## 15. Method-chain protection

No prompt, retrieval, provider payload, citation logic, typed/scope/relation analysis, boundary/action classification, attachment, canonicalization, RC1 protocol, RC2 acceptance, or RC3 occurrence-polarity behavior was copied or rewritten.

The proposed runner vector remains frozen to final-method convergence, RC1 protocol, RC2 acceptance, RC3 occurrence polarity, `--skip-dotenv`, disabled validation-layer side outputs, `--max-id-retry 0`, and concurrency `1`. The absence of a provider hook is not repaired by duplicating a method chain that merely appears equivalent.

## 16. Static inspection

Text-level inspection confirmed:

- only standard-library imports exist at harness module scope;
- no `importlib`, project import, provider wrapper import, OpenAI client, HTTP client, dotenv loader, or provider call exists in the harness;
- no `mkdir` or other run-directory creation exists;
- no credential or endpoint value is read or emitted;
- the self-hash placeholder is applied only to the manifest field and the immediate approval argv value;
- all retry/fallback/cache values are zero/false;
- exact hold7 order and attempt budget seven are constants;
- preflight always reaches the fail-closed outbound-ownership stop if all earlier identities pass;
- no run directory or prospective result exists.

No Python syntax or runtime check was performed because `py_compile`, import, and harness execution are prohibited in this stage.

## 17. Operation counts

```json
{
  "python_execution": 0,
  "project_import": 0,
  "py_compile": 0,
  "test": 0,
  "harness_execution": 0,
  "api": 0,
  "provider": 0,
  "retrieval": 0,
  "generation": 0,
  "dry_run": 0,
  "replay": 0
}
```

## 18. Harness and invocation identities

Harness:

```text
results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py
SHA256=4d0815dbcf4d2a594ca290c1d7d42def5f3626f973e30ab32e3f0f4dc57251ba
```

Invocation manifest:

```text
SHA256=ea17ae5fab98602ccd21ec3a12190ac2256d5f7e1d8603f3619844cb540d9875
```

## 19. Future manual command — record only, do not execute

The canonical human template for this frozen incomplete harness is:

```bash
LLM_MODEL='Qwen/Qwen2.5-14B-Instruct' \
PYTHONDONTWRITEBYTECODE=1 \
.venv/bin/python \
  results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py \
  --approved-plan-sha256 5024eee935bfd834d13e02a3add6f23b941f2752881e7e1485a74177c0bdced5 \
  --approved-harness-sha256 4d0815dbcf4d2a594ca290c1d7d42def5f3626f973e30ab32e3f0f4dc57251ba \
  --approved-invocation-manifest-sha256 ea17ae5fab98602ccd21ec3a12190ac2256d5f7e1d8603f3619844cb540d9875 \
  --frozen-run-id 20260716_qwen25_14b_rc3_hold7_once_01
```

This command was not executed. Even with locally configured provider-input names, it is designed to stop with `OUTBOUND_CALLABLE_UNAVAILABLE`, `provider_attempt_count=0`, and no run directory. It is not an API-execution command or execution readiness authorization.

## 20. Readiness

```text
prospective_RC3_hold7_API_observation_implementation_incomplete_stop
```

The identity, canonical invocation, zero-file preflight failure, retry evidence, and dormant ledger contracts are implemented and statically documented. The required ownership binding between an atomic intent and the real provider outbound callable is not implementable through the frozen runner's current interface. Proceeding would require a separately planned and authorized production change that exposes a narrow, auditable provider callback/hook without changing method semantics; it cannot be bypassed in this stage.
