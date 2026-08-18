# Generation model connectivity preflight report v2

## 1. Current stage and prohibited scope

CURRENT_STAGE = BOUNDED_RUNNER_CONNECTIVITY_CORRECTION_AND_MAX_THREE_CALL_PREFLIGHT_ONLY
MODEL_QUALITY = NOT_EVALUATED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
FORMAL_TEST_USED = NO
DEV_QUESTIONS_USED = NO
GOLD_EVIDENCE_USED = NO
KNOWLEDGE_BASE_OR_RETRIEVAL_EXECUTED = NO

No formal model comparison, ranking, embedding selection, LightRAG execution, retrieval, or B1/B2/B3/M experiment was performed.

## 2. V1 retention

MODEL_COMPARISON_V1 = RETAINED_AS_VALID_INFRASTRUCTURE_FAILURE_RECORD
V1_FILES_MODIFIED = 0
The four v1 artifacts and the independent v1 failure analysis retained their frozen SHA-256 values.

## 3. V2 runner identity

v2_runner_sha256 = 815de86c539e49566e804826593349e1629a2dbad0623d550fe5846453363f6d

## 4. Base URL and endpoint contract

endpoint_contract = NORMALIZED
endpoint_static_assertions = PASS
Normalization appends the chat-completions suffix directly when the configured base already ends in /v1; otherwise it appends the versioned chat-completions suffix.
No base URL or complete request URL is recorded.

## 5. Exact model IDs

1. Qwen/Qwen3.6-35B-A3B
2. deepseek-ai/DeepSeek-V4-Flash
3. moonshotai/Kimi-K2.7-Code

provider = siliconflow

## 6. Unified synthetic prompt and parameters

System:

    你正在执行API兼容性预检。
    只输出一个JSON对象，不得输出Markdown或额外说明。

User:

    请返回：
    {"status":"OK"}

prompt_hash = a2f8350853d0c06fee7978b25d16b4b48dd733edd8595f283ed8e0d2d1731753
parameter_hash = 22598c49bc8eeef2d08ee98eceb5867811f4c098bf5edb3a1699f10bde8429f1

temperature = 0
top_p = 1
max_tokens = 128
n = 1
stream = false
enable_thinking = false
response_format = {"type":"json_object"}
retry = 0
regeneration = 0

## 7. Call count

MAX_GENERATION_CALLS = 3
ACTUAL_GENERATION_CALLS = 3
actual_generation_calls_le_3 = YES

## 8. Per-model safe status

| model_id | api_status | http_status | error_category | safe_reason_code | compatibility_result |
|---|---|---:|---|---|---|
| Qwen/Qwen3.6-35B-A3B | TLS_ERROR | NOT_APPLICABLE | TLS_ERROR | TLS_NEGOTIATION_FAILED | FAIL |
| deepseek-ai/DeepSeek-V4-Flash | TLS_ERROR | NOT_APPLICABLE | TLS_ERROR | TLS_NEGOTIATION_FAILED | FAIL |
| moonshotai/Kimi-K2.7-Code | TLS_ERROR | NOT_APPLICABLE | TLS_ERROR | TLS_NEGOTIATION_FAILED | FAIL |

model_quality = NOT_EVALUATED
stability_score = NOT_APPLICABLE
weighted_score = NOT_APPLICABLE
candidate_rank = NOT_EVALUATED

## 9. Circuit breaker

circuit_breaker_triggered = YES
circuit_breaker_reason = THREE_CONSECUTIVE_CONNECTIVITY_FAILURES

## 10. Safe issue classification

api_key_present = YES
base_url_present = YES
authentication_issue = NO
endpoint_issue = NO
network_issue = YES
model_availability_issue = NO
parameter_compatibility_issue = NO

Failure response bodies, raw exception text, authorization headers, credential values, base URL values, and complete request URLs were not persisted.

## 11. Ranking prohibition

MODEL_CAPABILITY_RANKING = NOT_EVALUATED
No primary model was selected or frozen.

## 12. Readiness decision

V2_CONNECTIVITY_CORRECTION = COMPLETE
THREE_MODEL_COMPATIBILITY_PREFLIGHT = INFRASTRUCTURE_FAIL
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
credential_persisted = NO
FORMAL_TEST_USED = NO
R2_FILES_MODIFIED = 0
V1_FILES_MODIFIED = 0

NEXT_READINESS = READY_FOR_PROVIDER_CONNECTIVITY_FAILURE_REVIEW_ONLY
