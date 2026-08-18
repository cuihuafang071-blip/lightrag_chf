# Generation model connectivity preflight report v3

CURRENT_STAGE = LOCAL_GENERATION_MODEL_CONNECTIVITY_PREFLIGHT_ONLY
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED

## Preflight design

environment_check = PASS
certifi_ca_check = PASS
endpoint_static_check = PASS
authenticated_model_list_check = PASS
all_candidates_visible = YES
provider_contract = siliconflow

## Endpoint handling

endpoint_contract = NORMALIZED
duplicate_version_segment = ABSENT
models_endpoint_suffix = /v1/models
chat_endpoint_suffix = /v1/chat/completions
base_url_persisted = NO
complete_request_url_persisted = NO

## Bounded calls

MAX_GENERATION_CALLS = 3
ACTUAL_GENERATION_CALLS = 3
retry = 0
regeneration = 0

## Safe per-model status

| model_id | call_index | error_category | http_status | safe_reason_code |
|---|---:|---|---:|---|
| Qwen/Qwen3.6-35B-A3B | 1 | SUCCESS | 200 | COMPATIBILITY_OK |
| deepseek-ai/DeepSeek-V4-Flash | 2 | SUCCESS | 200 | COMPATIBILITY_OK |
| moonshotai/Kimi-K2.7-Code | 3 | SUCCESS | 200 | COMPATIBILITY_OK |

## Circuit breaker

circuit_breaker_triggered = NO
circuit_breaker_reason = NOT_APPLICABLE
auth_401_or_403_stops_immediately = YES
endpoint_404_stops_immediately = YES
three_consecutive_connectivity_failures_stop = YES
model_unavailable_continues = YES
parameter_incompatible_continues = YES

## Protection and scope

failure_response_body_persisted = NO
raw_exception_text_persisted = NO
authorization_header_persisted = NO
api_key_persisted = NO
model_capability = NOT_EVALUATED
stability_score = NOT_APPLICABLE
weighted_score = NOT_APPLICABLE
candidate_rank = NOT_EVALUATED

NEXT_READINESS = READY_FOR_GPT_V3_PREFLIGHT_RESULT_REVIEW_ONLY
