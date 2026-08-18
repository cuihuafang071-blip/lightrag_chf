# Generation Model Formal Execution Preparation Report v1

## 1. Scope and authority boundary

```text
CURRENT_STAGE =
CURRENT_FORMAL_EXECUTION_ADAPTER_AND_PREAUTHORIZATION_CANDIDATE_PACKAGE_PREPARATION_ONLY

RESEARCH_OBJECT = Penaeus vannamei
FORMAL_COMPARISON_CALLS = 0
PRIMARY_GENERATION_MODEL = NOT_SELECTED
API_EXECUTION = NOT_AUTHORIZED
MANUAL_SCORING = NOT_AUTHORIZED
MODEL_RANKING_SELECTION_OR_FREEZE = NOT_AUTHORIZED
FORMAL_TEST_READ = NO
```

This preparation creates a current candidate adapter and candidate preauthorization material only. It does not approve the Minimal Successor authority, seal an authorization digest, call a provider, or make the candidate executable.

## 2. Files created and exact hashes

```text
run_generation_model_formal_comparison_formal_execution_v1.py
SHA256 = e359707cd80ac088b98da2b8e7c984376a1dc18c26093b9fe94fe7d12e45263f

generation_model_formal_comparison_execution_package_v1.json
SHA256 = aa273dcf55b15d25feeb065fddef85f6cd3fe1ca96eab09593a8d67166b9c8e9

generation_model_formal_comparison_preauthorization_candidate_v1.json
SHA256 = fae460dd760fb50c8e59e616bc72ae4c269a1166983ca63c137f5992ec0e44a3

generation_model_formal_comparison_formal_execution_preparation_report_v1.md
REPORT_CANONICAL_SELF_SHA256 = 81720ce5dd7d2dbe9c2977e12bfd8805cfbe4847d4b75fdaaf8dde1b0943144c
```

The report self-hash is computed over its exact UTF-8 bytes after replacing only the 64 hexadecimal characters on the `REPORT_CANONICAL_SELF_SHA256` line with 64 ASCII zeroes.

No existing file was modified. In particular, the Minimal Successor runner, contract, policy, 36-row cases, package-binding authority, R2, and Stage2F material were not modified.

## 3. Frozen experiment and schedule

```text
DEV_QUESTIONS = 12
CANDIDATE_MODELS = 3
REPEATS = 3
SCHEDULE_ROWS = 108
SCHEDULE_ORDER = candidate declared order -> lexical question ID -> repeat 1,2,3
EACH_MODEL_QUESTION_REPEAT = EXACTLY_ONCE
retry = 0
regeneration = 0
```

Candidate order is:

```text
Qwen/Qwen3.6-35B-A3B
deepseek-ai/DeepSeek-V4-Flash
moonshotai/Kimi-K2.7-Code
```

The 12 exact DEV IDs are `R2Q-DEV-001`, `002`, `004`, `005`, `010`, `011`, `012`, `013`, `014`, `017`, `020`, and `024`. The execution package contains all 108 explicit schedule rows.

## 4. Prompt, payload, schema, and provider binding

One fixed system prompt, one closed output schema, and one fixed generation-parameter object are used for every model and repeat. The package stores the 12 question-specific visible payloads materialized from the current Minimal Successor after guarded projection passed. Every reconstructed model-visible request has exactly:

```text
formal_evidence_transactions
output_schema
question_visible_input
```

It stores deterministic per-question payload hashes and excludes hidden expected support, gold rationale, split/role labels, hidden contracts, and prohibited-inference labels. No model-specific prompt exists.

The uniquely reconciled provider runtime binding is the historical, locally verified SiliconFlow OpenAI-compatible primitive:

```text
POST /v1/chat/completions
urllib.request.Request + urllib.request.urlopen
choices[0].message.content -> JSON object
temperature = 0
top_p = 1
max_tokens = 900
n = 1
stream = false
enable_thinking = false
response_format = {"type":"json_object"}
```

Only the environment-variable names `SILICONFLOW_API_KEY` and `SILICONFLOW_BASE_URL` are frozen. No value was read or persisted.

## 5. Guarded scorer and output path

The adapter does not copy or reimplement the scorer. It binds and uses:

```text
projection_check_guarded
evaluate_guarded
future_formal_diagnostic_guarded
```

The future candidate path validates the current package and guarded projection before request construction, preserves the exact raw provider body before parsing, parses the closed JSON object, evaluates through `evaluate_guarded`, obtains the shared generation-record builder through the guarded diagnostic facade, and appends the hash-chained generation attempt record.

A future execution requires a fresh absolute run directory and cannot overwrite historical output. The frozen output set contains:

```text
raw_provider_responses/
raw_provider_response_index.jsonl
generation_attempt_records.jsonl
run_manifest.json
completion_status.json
```

Any failed attempt stops as `PARTIAL_UNREVIEWED`; retry, regeneration, same-version resume, and selective rerun are disabled.

## 6. Preauthorization boundary

```text
MINIMAL_SUCCESSOR_AUTHORITY_STATUS = PENDING_GPT_INDEPENDENT_APPROVAL
PREAUTHORIZATION_STATUS = PREAUTHORIZATION_CANDIDATE
PREAUTHORIZATION_APPROVAL_STATUS = PENDING_GPT_INDEPENDENT_APPROVAL
AUTHORIZATION_DIGEST_SEALED = NO
FORMAL_EXECUTION_AUTHORIZED = NO
```

The candidate binds the exact adapter, execution package, and Minimal Successor authority hashes. The current execution entry fails closed before reading environment variables, creating a run directory, initializing TLS, or making a network request:

```text
SAFE_REASON_CODE = AUTHORITY_NOT_YET_APPROVED
```

Candidate manual command template, intentionally not currently executable:

```text
SILICONFLOW_API_KEY="${SILICONFLOW_API_KEY}" SILICONFLOW_BASE_URL="${SILICONFLOW_BASE_URL}" python3 results_v3/generation_model_selection/formal_execution_v1/run_generation_model_formal_comparison_formal_execution_v1.py --execute-candidate --run-directory /ABSOLUTE/FRESH/RUN/DIRECTORY
```

## 7. Offline deterministic validation

```text
AST_JSON_PARSE = PASS
IMPORT_CHECK = PASS
PACKAGE_HASH_BINDING = PASS
GUARDED_PROJECTION = PASS
SCHEDULE_ROWS = 108
EACH_MODEL_QUESTION_REPEAT = EXACTLY_ONCE
PROMPT_PAYLOAD_DETERMINISTIC_HASH = PASS
SAME_QUESTION_PAYLOAD_EQUALITY = PASS
MODEL_SPECIFIC_PROMPT = NO
RECORD_HASH_CHAIN_SIMULATION = PASS
SCORER_DUPLICATED = NO
UNGUARDED_SCORER_CALL = NO
GUARDED_SCORER_USED = YES
AUTHORITY_PENDING_FAIL_CLOSED = PASS
AUTHORIZATION_NEGATIVE_TEST = PASS
API_CALLS = 0
NETWORK_REQUESTS = 0
SECRET_READ = NO
FORMAL_TEST_READ = NO
```

## 8. Readiness

This candidate preparation is not API readiness, execution authorization, model-comparison readiness, manual-scoring readiness, or model selection.

```text
NEXT_READINESS =
READY_FOR_GPT_CURRENT_FORMAL_EXECUTION_ADAPTER_AND_PREAUTHORIZATION_CANDIDATE_REVIEW_ONLY
```
