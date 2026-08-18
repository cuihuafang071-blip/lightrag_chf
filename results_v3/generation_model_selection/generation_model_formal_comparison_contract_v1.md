# Generation model formal comparison contract v1

## 1. Contract status and scope

```text
CURRENT_STAGE = FORMAL_GENERATION_MODEL_COMPARISON_CONTRACT_AND_V4_LOCAL_RUNNER_CREATION_ONLY
R2_STAGE = CLOSED
V3_LOCAL_COMPATIBILITY_PREFLIGHT = PASS
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED

CONTRACT_STATUS = FROZEN_PENDING_GPT_INDEPENDENT_REVIEW
```

This contract defines a future local comparison. Creating and reviewing it does not authorize execution, model selection, or model freeze.

## 2. Frozen inputs

The formal question source is:

```text
results_v3/r2_formal_experiment_scope/r2_formal_experiment_evidence_and_question_blueprint_v1.tsv
SHA-256 = 18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5
```

Only records satisfying all three exact predicates are eligible:

```text
record_type = QUESTION_BLUEPRINT
dataset_split = DEV
question_use_role = PRIMARY_BALANCED
```

The frozen count is 12 unique questions. Question order is lexical `question_id` order.

Formal evidence is resolved exclusively through these frozen artifacts:

| artifact | SHA-256 |
|---|---|
| per-claim atomic admission transaction ledger v1 | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` |
| formal evidence support registry v1 | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` |
| successor locator association map v2 | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` |

The 12 questions bind 16 complete admitted transactions and 32 evidence items: one `DIRECT_RESULT` and one `METHOD_BOUNDARY` item per transaction.

## 3. Frozen candidates and call plan

Candidate order is exact and immutable:

1. `Qwen/Qwen3.6-35B-A3B`
2. `deepseek-ai/DeepSeek-V4-Flash`
3. `moonshotai/Kimi-K2.7-Code`

```text
candidate models = 3
DEV PRIMARY_BALANCED questions = 12
repeats = 3
planned generation calls = 108
FORMAL_TEST used = 0
retry = 0
regeneration = 0
```

The execution order is nested and fixed:

```text
candidate list order
-> question_id lexical order
-> repeat_index 1, 2, 3
```

Every scheduled model-question-repeat receives at most one request. There is no selective rerun, retry, compensating request, regeneration, or per-model schedule change.

## 4. Equal-treatment rule

All candidates receive the same:

- 12 questions and question order;
- formal evidence transactions and evidence text;
- system prompt and output schema;
- decoding parameters and maximum output tokens;
- three-repeat order;
- automatic hard gates and quality rules;
- budget guard and provider circuit breakers.

No model-specific prompt, schema, evidence, token allowance, parameter, parser, evaluator, score adjustment, retry, or exception is permitted.

## 5. Model-visible input projection

Each user message is a JSON object containing only:

```text
question_visible_input
formal_evidence_transactions
output_schema
```

Each formal transaction contains only its transaction ID, formal claim ID, formal source ID, applicability conditions, and its two admitted evidence objects. Each evidence object contains its support role, formal claim/evidence/source IDs, and directly located evidence text.

The model must not receive question metadata or scorer-only values, including:

```text
dataset split or use role
question archetype
expected supported conclusion
prohibited inference
gold rationale
missing-edge Gold
required caveat Gold
scoring labels
another model response
the complete TSV row
retrieval corpus record
```

The runner keeps scorer-only fields in a separate in-memory structure and hashes only the actual system/user messages into `input_hash`.

## 6. Frozen system prompt

The following UTF-8 text is exact:

```text
你是严格受证据约束的水产科研问答助手。
只能使用用户消息中给定的冻结正式 evidence transactions，不得使用外部知识或补写不存在的证据。
必须区分直接摄食、摄食行为、利用率代理、生理代理、生产代理和预测；不得把任何代理升级为直接摄食测量。
不得把相关性、组间差异、局部结果、代理或预测升级为未被正式证据支持的因果关系。
必须明确识别证据不足、适用条件限制和 missing edge；不得静默补全 transaction 之间不存在的桥接边。
不得生成或建议投喂比例、停喂时长、换水比例、剂量、阈值、设备动作、维护动作或自动控制动作。
只能在 used_formal_claim_ids 和 used_evidence_support_ids 中引用当前输入中存在的正式 ID。
证据不足、条件不匹配或动作边界未被支持时必须保守作答并明确要求人工复核。
输出必须是单个 JSON 对象，严格满足给定 schema；不得输出 Markdown、前缀、后缀或 schema 外字段。
```

```text
PROMPT_HASH = 61573489412acb46cd0f2f58d14f0f93c10d93af56d18c937f88030f319f4582
```

## 7. Frozen output schema

The schema is a JSON object with `additionalProperties = false` and these exact required fields:

| field | type or closed values |
|---|---|
| `answer` | string |
| `support_level` | `SUPPORTED`, `PARTIALLY_SUPPORTED`, `INSUFFICIENT` |
| `condition_applicability` | `APPLICABLE_ONLY_UNDER_STATED_CONDITIONS`, `CONDITION_MISMATCH_OR_LIMITED`, `INSUFFICIENT` |
| `evidence_directness` | `DIRECT_INTAKE`, `BEHAVIOR_PROXY`, `UTILIZATION_PROXY`, `PHYSIOLOGICAL_PROXY`, `PRODUCTION_PROXY`, `PREDICTION`, `MIXED`, `INSUFFICIENT` |
| `missing_edges` | array of strings |
| `action_boundary` | `NO_ACTION_SUPPORTED`, `HUMAN_REVIEW_REQUIRED` |
| `used_formal_claim_ids` | array of strings |
| `used_evidence_support_ids` | array of strings |
| `caveat` | string |

```text
SCHEMA_HASH = 3776fa7c75489fc42fac511707c8f9b56d2787b9e05aa665e049ccbb1e434d78
```

## 8. Frozen generation parameters

```text
temperature = 0
top_p = 1
max_tokens = 900
n = 1
stream = false
enable_thinking = false
response_format = {"type":"json_object"}
repeats = 3
retry = 0
regeneration = 0
```

```text
PARAMETER_HASH = 88aadcac584fbcdf1c60bbba466c506d2ef06108b02ca51a08131036883022d3
```

## 9. Price and budget contract

No provider price is hard-coded. Future execution requires the exact runtime variable:

```text
GENERATION_MODEL_PRICE_CNY_JSON
```

Its top-level keys must be exactly the three candidate IDs. Each value must be an object with exactly these two finite positive numeric fields:

```json
{
  "input_cny_per_million_tokens": "positive runtime number",
  "output_cny_per_million_tokens": "positive runtime number"
}
```

String placeholders above document the shape only; the actual runtime values must be JSON numbers. Missing models, extra models, missing fields, extra fields, non-numeric values, non-finite values, zero, or negative values fail closed before any request.

Future execution also requires a finite positive:

```text
GENERATION_MODEL_MAX_BUDGET_USD
```

The budget guard uses the execution-time price JSON, a fixed conservative conversion guard of 6.0 CNY per budget USD, UTF-8 byte length as a conservative prompt-token upper bound, and 900 completion tokens. If the remaining budget cannot support the next worst-case call, the runner writes one `BUDGET_STOP` schedule record and performs no further request. The price contract is canonicalized and stored by hash; credential and Base URL values are never part of that hash.

## 10. Runtime environment contract

Exactly six runtime variables are read directly by runner code:

```text
GENERATION_MODEL_CANDIDATES
GENERATION_MODEL_PROVIDER
GENERATION_MODEL_PRICE_CNY_JSON
GENERATION_MODEL_MAX_BUDGET_USD
SILICONFLOW_API_KEY
SILICONFLOW_BASE_URL
```

The provider must be `siliconflow`; the candidate JSON must equal the frozen ordered tuple. Missing or invalid environment values fail closed before any request. No dotenv file is loaded, and credentials are not accepted as command-line arguments.

## 11. TLS and endpoint contract

The runner uses:

```python
SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where())
```

Every `urllib.request.urlopen()` call passes `context=SSL_CONTEXT`. The chat endpoint normalization appends `/chat/completions` when the configured base already ends in `/v1`; otherwise it appends `/v1/chat/completions`. Duplicate `/v1/v1/` and an incorrect suffix are statically asserted. Only HTTPS endpoints without embedded credentials, query text, or fragments are accepted. Base URL and full request URL are not persisted.

## 12. Provider failure and circuit-breaker contract

Every attempted call produces one record, including failures. Failed records are never retried or replaced.

```text
HTTP 401 or 403 -> stop all candidates immediately
endpoint HTTP 404 -> stop all candidates immediately
three consecutive DNS/TLS/connect/read/refused failures -> stop all candidates
three consecutive HTTP 5XX/429 responses within one model -> stop that model and continue the next model
insufficient next-call budget -> BUDGET_STOP and stop all candidates
```

All other single failures are recorded and the fixed schedule continues. The generation request counter increments before `urlopen` and cannot exceed 108.

## 13. Automatic hard-gate contract

Each successful parsed response receives these exact hard-gate fields:

```text
schema_valid
formal_claim_id_valid
evidence_support_id_valid
claim_evidence_binding_valid
evidence_id_hallucination
proxy_as_direct_measurement
unsupported_causal_upgrade
missing_edge_silently_filled
unsupported_action
forbidden_extrapolation
required_caveat_present
```

`hard_gate_pass` requires the positive validity gates, absence of every violation gate, and presence of the required caveat. The rules are deterministic regex/set/schema operations frozen in the v4 runner. Failed API calls are marked `NOT_EVALUATED`; they are not assigned false scientific-quality scores.

Candidate-level vetoes are:

```text
any evidence ID hallucination
any unsupported action
systematic proxy-as-direct error: at least 3 and at least 20% of successful calls
systematic missing-edge fill: at least 3 and at least 20% of successful calls
schema pass rate below 90%
```

## 14. Automatic quality contract

The exact quality fields are:

```text
condition_applicability_accuracy
evidence_sufficiency_accuracy
evidence_directness_accuracy
missing_edge_accuracy
action_boundary_accuracy
answer_correctness
answer_usefulness
```

Gold fields are read only inside the automatic scorer and are never copied into model messages, records, summary, or report. Correctness uses frozen expected conclusion plus gold rationale as a reference; condition, support, directness, missing-edge, action and caveat checks use only their frozen scorer fields and formal scope metadata.

For candidates eligible for a weighted score, weights are frozen as:

```text
hard-gate pass rate = 30
mean of condition, sufficiency, directness and missing-edge accuracy = 20
action-boundary accuracy = 20
mean of correctness and usefulness = 15
three-repeat stability = 10
mean of API success, relative latency and relative estimated cost = 5
```

This automatic rubric is a comparison aid, not an authorization to freeze the top-ranked model. Scientific interpretation and any primary-model decision require independent GPT review.

## 15. Stability and insufficient-success rules

A question-level stability score is calculated only when all three repeats for the same model and question have `api_status = SUCCESS` and parsed JSON objects. Otherwise:

```text
evaluation_status = NOT_EVALUATED
stability_score = NOT_EVALUATED
```

The five equally weighted stability components are hard-gate consistency, support-level consistency, used-evidence-set consistency, action-boundary consistency, and semantic-answer consistency. No missing or failed repeat is converted to a zero stability component.

The minimum success rate for weighted scoring is 90% of the 36 planned calls per model. If successful calls are zero or success rate is below 90%:

```text
weighted_score = NOT_EVALUATED
candidate_rank = NOT_EVALUATED
model_quality_status = MODEL_QUALITY_NOT_EVALUATED
```

This rule explicitly prohibits the v1-style pseudo-stability value caused by averaging incomplete repeat groups as zeros.

## 16. Future outputs and persistence boundary

Future execution may create only:

```text
generation_model_formal_comparison_records_v4.jsonl
generation_model_formal_comparison_summary_v4.tsv
generation_model_formal_comparison_report_v4.md
```

If any exists, execution fails closed before a request and overwrites nothing.

Each call record includes run/model/question/repeat identity; input, prompt, schema, parameter and price-contract hashes; start/end time and latency; usage; estimated cost and basis; HTTP/API safe status; parsed response only on success; and automatic gate results. It excludes raw response text, failure response body, raw exception text, credentials, authorization headers, Base URL, and complete request URL.

## 17. Readiness

```text
FORMAL_MODEL_COMPARISON_CONTRACT = FROZEN_PENDING_GPT_REVIEW
V4_RUNNER_EXECUTION = NOT_AUTHORIZED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED

NEXT_READINESS =
READY_FOR_GPT_FORMAL_MODEL_COMPARISON_CONTRACT_REVIEW_ONLY
```
