# Generation model v3 runner creation and static check report

## 1. Current stage

```text
CURRENT_STAGE = CODEX_V3_RUNNER_CREATION_AND_STATIC_CHECK_ONLY
R2_STAGE = CLOSED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

This report covers source creation and offline static inspection only. It does not represent a provider connectivity result or a model evaluation.

## 2. Files created

Exactly these three files were created:

1. `results_v3/generation_model_selection/run_generation_model_candidate_comparison_v3.py`
2. `results_v3/generation_model_selection/run_generation_model_preflight_v3_local.sh`
3. `results_v3/generation_model_selection/generation_model_v3_runner_creation_and_static_check_report.md`

No pre-existing file was modified. The permitted connectivity-failure review input was absent at its specified path; no alternate path was searched.

## 3. File identities

| file | lines | bytes | SHA-256 | digest scope |
|---|---:|---:|---|---|
| `run_generation_model_candidate_comparison_v3.py` | 656 | 21272 | `26a51d72b120aa6299ca3a012a719d38028dbad89892ad2a8780e4c2cb26ef32` | complete file |
| `run_generation_model_preflight_v3_local.sh` | 45 | 1111 | `9a4ce12e28ff20b15c9b6fe9df2cec324aab6d734aecbfc62a5d5eb4b48ab04a` | complete file |
| `generation_model_v3_runner_creation_and_static_check_report.md` | 0189 | 00006966 | `5883f23c8e633a75ed7b6eae3bcb38b826b2ed739ca6d5013676ddd27e1f489c` | canonical self-hash: this digest field normalized to 64 zeroes |

The report's self-hash is deliberately canonicalized because embedding a full-file digest inside the same file creates a circular value. To verify it, replace only the report-row digest with 64 ASCII zeroes and calculate SHA-256 over the complete resulting bytes.

## 4. SSL context implementation

Static inspection confirmed:

```text
import certifi = PRESENT
import ssl = PRESENT
certifi.where() = PRESENT
ssl.create_default_context(cafile=certifi.where()) = PRESENT
SSL_CONTEXT hostname verification = REQUIRED BY DESIGN
urllib.request.urlopen context=SSL_CONTEXT = PRESENT ON ALL CALLS
system default CA dependency = NO
```

The runner also verifies that the certifi CA file exists and is non-empty before endpoint or network work.

## 5. Endpoint normalization

The runner strips trailing `/` characters and constructs both endpoints according to whether the configured base ends in `/v1`.

Static assertions confirmed:

```text
duplicate /v1/v1/ segment in models endpoint = PROHIBITED
duplicate /v1/v1/ segment in chat endpoint = PROHIBITED
models endpoint suffix /v1/models = REQUIRED
chat endpoint suffix /v1/chat/completions = REQUIRED
complete endpoint persistence = NO
base value persistence = NO
```

Only HTTPS endpoints with a network location and without embedded credentials, query text, or fragments pass runtime validation.

## 6. Model-list preflight design

The runtime order encoded in the runner is:

```text
environment contract validation
-> certifi CA validation
-> endpoint static validation
-> authenticated GET models list
-> exact visibility check for all three candidates
-> at most one synthetic generation call per candidate
```

The exact ordered candidate tuple is fixed to:

1. `Qwen/Qwen3.6-35B-A3B`
2. `deepseek-ai/DeepSeek-V4-Flash`
3. `moonshotai/Kimi-K2.7-Code`

Runtime validation requires exactly three unique candidates, provider `siliconflow`, repeats equal to 3, and a finite positive budget. Environment access in runner source is confined to the six authorized names.

## 7. Three-call upper bound

```text
MAX_GENERATION_CALLS = 3
one generation call site = PRESENT
counter increment before generation request = PRESENT
pre-call upper-bound guard = PRESENT
post-loop upper-bound assertion = PRESENT
retry = 0
regeneration = 0
automatic rerun loop = ABSENT
```

The authenticated model-list GET is a visibility preflight and is not a generation call. No candidate receives more than one generation request.

## 8. Circuit-breaker rules

Static control-flow inspection confirmed:

```text
HTTP 401 -> immediate stop
HTTP 403 -> immediate stop
endpoint HTTP 404 -> immediate stop
three consecutive DNS/TLS/timeout/refused failures -> stop
single-model unavailable -> record safely and continue
parameter incompatible -> record safely and continue
retry or compensating call -> prohibited
```

No model capability score, stability score, weight, ranking, selection, or freeze decision is implemented.

## 9. Secret protection

The runner never loads a dotenv file and does not accept a credential argument. The local shell checks presence without printing values and invokes the runner exactly once.

Persisted error detail is restricted to:

```text
error_category
http_status
safe_reason_code
```

Records additionally contain only the expected model identifier and call index needed to associate those safe fields. Response bodies, parsed response content, raw exception text, authorization headers, credential values, configured base values, and complete request URLs are not persisted. A final in-memory output scan rejects persistence if the credential or configured base value appears in either output payload.

## 10. Static check results

| check | result |
|---|---|
| Python AST syntax parse | PASS |
| shell `bash -n` syntax | PASS |
| certifi import and `certifi.where()` | PASS |
| `ssl.create_default_context` | PASS |
| every `urlopen` has `context=SSL_CONTEXT` | PASS |
| endpoint duplicate-version assertions | PASS |
| endpoint suffix assertions | PASS |
| `MAX_GENERATION_CALLS = 3` | PASS |
| retry and regeneration equal zero | PASS |
| environment-name allowlist | PASS |
| dotenv import or dotenv file reference absent | PASS |
| prohibited evaluation/registry/data paths absent from runner and shell | PASS |
| static API execution absent | PASS |
| secret persistence path absent | PASS |
| shell executable permission | PASS (`0755`) |
| Python runner permission | PASS (`0644`) |
| runtime v3 records file not created | PASS |
| runtime v3 connectivity report not created | PASS |
| five frozen v1 SHA-256 values match | PASS |
| v2 input hashes unchanged from creation baseline | PASS |

The Python syntax result was obtained with `ast.parse`, avoiding creation of a bytecode cache outside the three-file artifact boundary. The shell was parsed but not executed.

```text
FILES_CREATED = 3
FILES_MODIFIED = 0
R2_FILES_MODIFIED = 0
V1_V2_FILES_MODIFIED = 0
```

## 11. No-API declaration

```text
V3_RUNNER_EXECUTED = NO
LOCAL_SHELL_EXECUTED = NO
API_CALLS = 0
NETWORK_REQUESTS = 0
GENERATION_API_CALLS = 0
```

Only offline AST/text parsing, shell syntax parsing, SHA-256 calculation, line/byte measurement, and permission inspection were performed.

## 12. Readiness

```text
V3_RUNNER_CREATION = COMPLETE
V3_STATIC_CHECK = PASS
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED

NEXT_READINESS =
READY_FOR_GPT_V3_RUNNER_STATIC_REVIEW_ONLY
```
