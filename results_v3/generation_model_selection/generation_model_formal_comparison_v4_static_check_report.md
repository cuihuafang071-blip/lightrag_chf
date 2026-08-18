# Generation model formal comparison v4 static check report

## 1. Current stage

```text
CURRENT_STAGE = FORMAL_GENERATION_MODEL_COMPARISON_CONTRACT_AND_V4_LOCAL_RUNNER_CREATION_ONLY
R2_STAGE = CLOSED
V3_LOCAL_COMPATIBILITY_PREFLIGHT = PASS
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

This is an offline creation and static-inspection report. The v4 runner and local shell were not executed.

## 2. Files created

Exactly four files were created:

1. `generation_model_formal_comparison_contract_v1.md`
2. `run_generation_model_formal_comparison_v4.py`
3. `run_generation_model_formal_comparison_v4_local.sh`
4. `generation_model_formal_comparison_v4_static_check_report.md`

No pre-existing artifact was modified.

## 3. File identities

| file | lines | bytes | SHA-256 | digest scope |
|---|---:|---:|---|---|
| `generation_model_formal_comparison_contract_v1.md` | 347 | 13216 | `c236e0c6d11264d2bdb31d6d1a174f5c61f8f77783af7b67bd6a0e7ebd4841ec` | complete file |
| `run_generation_model_formal_comparison_v4.py` | 1720 | 66568 | `7e0fbcaddfdd0bf2910850c29e8666e92c3d494b5072250a2f2a23f681e108b2` | complete file |
| `run_generation_model_formal_comparison_v4_local.sh` | 45 | 1115 | `92d2435a7b01e8423d6d7a251b7c658c836042d3ea9b509581128826c213de58` | complete file |
| `generation_model_formal_comparison_v4_static_check_report.md` | 0253 | 00009620 | `b5456bceb955e9619dd450c3a6219e1db9dfa976d32ba0069ea40c67fd1b7b84` | canonical self-hash: this digest field normalized to 64 zeroes |

The report self-hash is canonicalized because embedding an ordinary full-file digest inside the same file creates a circular value. Verification replaces only the report-row digest with 64 ASCII zeroes and hashes the complete resulting UTF-8 bytes.

## 4. Frozen input verification

| frozen input | verified SHA-256 |
|---|---|
| R2 evidence/question blueprint | `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5` |
| GPT independent R2 final freeze review | `0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921` |
| Stage2F transaction ledger | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` |
| Stage2F evidence support registry | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` |
| Stage2F successor locator map | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` |
| v1 candidate runner | `8056df18b371b0e42c44cbd28dce007f0cff3f2e88823c579e24cc0c5f055c58` |
| v3 compatibility runner | `26a51d72b120aa6299ca3a012a719d38028dbad89892ad2a8780e4c2cb26ef32` |
| v3 compatibility report | `2f913f73b910940b06da88ec1ffa0e18fcf5bc91d22333cfe2a7a092e155a2dc` |
| GPT independent v3 preflight review | `b7da88671739c0f44061f91980af1f191cd11afd78f55e122ec49dbef0a9864c` |

All values match the creation baseline. Existing-file modifications are zero.

## 5. R2 selector and formal binding checks

```text
R2 hash constant present = PASS
record_type QUESTION_BLUEPRINT selector = PASS
dataset_split DEV selector = PASS
question_use_role PRIMARY_BALANCED selector = PASS
FORMAL_TEST selector absent = PASS
selected question count = 12
unique question IDs = 12
question order lexical = PASS
complete admitted transactions = 16
DIRECT_RESULT evidence bindings = 16
METHOD_BOUNDARY evidence bindings = 16
formal claim/source/evidence ID set equality = PASS
locator fingerprint association = PASS
Gold model visibility guard = PASS
```

## 6. Model-visible projection

AST and data-path inspection confirmed that model messages contain only:

```text
question_visible_input
formal_evidence_transactions
output_schema
```

Transaction payloads contain only the formal transaction, claim, evidence and source IDs; applicability conditions; support role; and directly located evidence text. Scorer-only question metadata and Gold values remain in a separate in-memory `gold` structure and are not copied to messages or persisted outputs.

## 7. Prompt, schema and parameter identity

The contract hashes were independently recomputed from AST literal constants and match the contract:

```text
PROMPT_HASH = 61573489412acb46cd0f2f58d14f0f93c10d93af56d18c937f88030f319f4582
SCHEMA_HASH = 3776fa7c75489fc42fac511707c8f9b56d2787b9e05aa665e049ccbb1e434d78
PARAMETER_HASH = 88aadcac584fbcdf1c60bbba466c506d2ef06108b02ca51a08131036883022d3
```

The output schema contains exactly the nine required fields, closed enums, and `additionalProperties = false`. Parameters are common to all models: temperature 0, top_p 1, max_tokens 900, n 1, stream false, enable_thinking false, JSON-object response format, repeats 3, retry 0, and regeneration 0.

## 8. Price and budget contract

```text
hard-coded provider prices = ABSENT
GENERATION_MODEL_PRICE_CNY_JSON = REQUIRED
exact three-model top-level key set = REQUIRED
exact input/output CNY-per-million field set = REQUIRED
finite positive numeric prices = REQUIRED
GENERATION_MODEL_MAX_BUDGET_USD = REQUIRED
finite positive budget = REQUIRED
price contract canonical SHA-256 = IMPLEMENTED
pre-call worst-case budget guard = IMPLEMENTED
BUDGET_STOP record without request = IMPLEMENTED
```

Missing or malformed prices, candidate mismatch, or invalid budget fails closed before any API call.

## 9. SSL and endpoint checks

```text
import certifi = PRESENT
import ssl = PRESENT
certifi.where() = PRESENT
ssl.create_default_context(cafile=certifi.where()) = PRESENT
all urlopen calls pass context=SSL_CONTEXT = PASS
duplicate /v1/v1/ assertion = PRESENT
chat suffix /v1/chat/completions assertion = PRESENT
HTTPS-only structural validation = PRESENT
Base URL persistence = ABSENT
complete URL persistence = ABSENT
```

## 10. Call plan and circuit breakers

```text
candidate count = 3
question count = 12
repeats = 3
MAX_GENERATION_CALLS = 108
generation call sites = 1
counter increment before urlopen = PRESENT
retry = 0
regeneration = 0
selective rerun = ABSENT
```

Static control-flow checks confirmed global stop on HTTP 401/403, endpoint HTTP 404, or three consecutive network/TLS/connect/read failures; per-model stop on three consecutive HTTP 5XX/429; and global budget stop before an unaffordable next call. Attempted failures are persisted once and are not replaced.

## 11. Automatic evaluation checks

All required hard gates and quality fields are present. Failed calls receive `NOT_EVALUATED` automatic results rather than artificial scientific-quality zeros.

Stability requires the exact repeat sequence 1, 2, 3 and three successful parsed responses for the same model/question. Incomplete or failed trios return:

```text
evaluation_status = NOT_EVALUATED
stability_score = NOT_EVALUATED
```

Candidates with zero successful calls or success rate below 90% return:

```text
weighted_score = NOT_EVALUATED
candidate_rank = NOT_EVALUATED
model_quality_status = MODEL_QUALITY_NOT_EVALUATED
```

No v1-style pseudo-stability default is present.

## 12. Output and secret boundary

The future record schema includes every required identity, hash, timing, usage, estimated-cost, status, parsed-response and automatic-evaluation field. Complete provider usage is required for a successful response; missing, non-integer, negative or internally inconsistent usage becomes a malformed response and receives the worst-case cost guard.

Static persistence checks confirmed:

```text
raw response field = ABSENT
failure response body persistence = ABSENT
raw exception text persistence = ABSENT
credential persistence = BLOCKED
Authorization header persistence = ABSENT
Base URL persistence = BLOCKED
complete request URL persistence = ABSENT
```

The three future runtime outputs do not exist and were not created in this turn.

## 13. Shell checks

```text
set -euo pipefail = PRESENT
LightRAG root check = PRESENT
python3 check = PRESENT
certifi check = PRESENT
six environment presence checks = PRESENT
environment values printed = NO
dependency installation = ABSENT
dotenv loading = ABSENT
credential command argument = ABSENT
v4 invocation count = 1
automatic rerun = ABSENT
shell syntax = PASS
shell permission = 0755
```

## 14. Static check results

| check | result |
|---|---|
| Python AST syntax | PASS |
| shell `bash -n` syntax | PASS |
| R2 frozen hash | PASS |
| DEV PRIMARY selector | PASS |
| FORMAL_TEST selector absent | PASS |
| formal transaction/evidence bindings | PASS |
| prompt/schema/parameter contract hashes | PASS |
| certifi SSL context | PASS |
| every `urlopen` context argument | PASS |
| `MAX_GENERATION_CALLS = 108` | PASS |
| retry/regeneration zero | PASS |
| runtime price JSON contract | PASS |
| six-name environment allowlist | PASS |
| no dotenv import or file loading | PASS |
| no static API execution | PASS |
| no secret persistence path | PASS |
| usage/cost consistency guard | PASS |
| incomplete stability is not evaluated | PASS |
| insufficient-success score/rank is not evaluated | PASS |
| future output targets absent | PASS |
| existing allowed inputs unchanged | PASS |

The Python syntax result used `ast.parse`, avoiding an extra bytecode artifact. No runner or shell entry point was executed.

## 15. No-execution declaration

```text
V4_RUNNER_EXECUTED = NO
V4_LOCAL_SHELL_EXECUTED = NO
API_CALLS = 0
NETWORK_REQUESTS = 0
FILES_CREATED = 4
FILES_MODIFIED = 0
R2_FILES_MODIFIED = 0
V1_V2_V3_FILES_MODIFIED = 0
```

## 16. Readiness

```text
FORMAL_MODEL_COMPARISON_CONTRACT = CREATED
FORMAL_MODEL_COMPARISON_V4_RUNNER = CREATED
V4_STATIC_CHECK = PASS
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED

NEXT_READINESS =
READY_FOR_GPT_FORMAL_MODEL_COMPARISON_CONTRACT_REVIEW_ONLY
```
