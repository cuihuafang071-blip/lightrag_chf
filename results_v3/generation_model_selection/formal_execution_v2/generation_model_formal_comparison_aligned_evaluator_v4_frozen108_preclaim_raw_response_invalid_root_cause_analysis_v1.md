# Generation Model Formal Comparison Aligned Evaluator V4 Frozen108 Preclaim `RAW_RESPONSE_INVALID` Root-Cause Analysis V1

## 1. Execution failure facts

```text
CURRENT_STAGE = V4_FROZEN108_PRECLAIM_RAW_RESPONSE_INVALID_ROOT_CAUSE_ANALYSIS_ONLY
EXECUTION_ATTEMPTS = 1
FAILURE_REASON = RAW_RESPONSE_INVALID
CLAIM_EXISTS = NO
TARGET_EXISTS = NO
STAGING_EXISTS = NO
FROZEN108_RERUN = NO
```

The single authorized frozen108 offline attempt reached
`_prevalidate_all_raw_responses(snapshot)` and stopped before diagnostic-reference
construction, claim acquisition, staging creation, or evaluator execution. The guarded
entry calls `_prevalidate_all_raw_responses()` before `_execute_authorized_offline_pass()`;
therefore this failure is preclaim and no derived evaluation was performed.

This analysis is read-only and mechanical. It does not inspect or report model-answer
semantics or answer text, and it performs no API, network, generation, scoring, ranking,
or model-selection operation.

## 2. Exact V4 `RAW_RESPONSE_INVALID` predicates

The frozen V4 runner applies the following predicates in
`_prevalidate_all_raw_responses()`:

1. `provider_runtime_binding` must be an object, and its `response_content_path` and
   `usage_path` are used as the frozen extraction paths.
2. Each raw file must be readable and its bytes must decode as one JSON envelope;
   read, Unicode, or JSON failure raises `RAW_RESPONSE_INVALID`.
3. `_sha256_bytes(raw) == index_row["sha256"]`.
4. `_extract_path(envelope, content_path)` must succeed.
5. `isinstance(content, str)` must be true.
6. `json.loads(content)` must succeed.
7. `parsed == record["parsed_response"]` must be true.
8. `_extract_path(envelope, usage_path) == record["usage"]` must be true by full
   Python/JSON-value object equality.
9. The completed result cardinality must be exactly 108.

The path-containment, uniqueness, regular-file, non-symlink, and raw-index path checks
immediately preceding these predicates raise `RAW_INDEX_INVALID`, not the observed
`RAW_RESPONSE_INVALID`.

The exact failing V4 predicate is:

```python
_extract_path(envelope, usage_path) != record["usage"]
```

V4 does not apply the V2 adapter's three-field usage projection before this equality
test.

## 3. First failing record

Mechanical replay began at schedule index 1 and preserved the frozen record/index
order. Indices 1 through 36 satisfy every V4 raw-response predicate. The first failure
is:

```text
schedule_index = 37
question_id = R2Q-DEV-001
model_id = deepseek-ai/DeepSeek-V4-Flash
repeat_index = 1
raw file path = results_v3/generation_model_selection/formal_execution_v2/formal_model_comparison_run_20260808_v2/raw_provider_responses/0037.json

FIRST_FAILING_PREDICATE =
_extract_path(envelope, usage_path) != record["usage"]
```

No model-answer body was emitted or semantically inspected.

## 4. Raw SHA, content, and parsed-response checks

For schedule index 37:

```text
RAW_FILE_SHA_MATCH = true
RAW_ENVELOPE_JSON_VALID = true
CONTENT_PATH_VALID = true
CONTENT_IS_STRING = true
CONTENT_JSON_VALID = true
PARSED_RESPONSE_EQUAL = true
```

Across the complete frozen population, every raw file matches its raw-index SHA-256,
every envelope and content JSON parses, and every parsed JSON value equals the frozen
`generation_attempt_records.jsonl` value.

The frozen source identities also remain unchanged:

```text
execution_package_sha256 = 1871ee3c81986287569baee6859503bee028537c6081daff07a2a03973009bd8
generation_records_sha256 = 5209722034a2e5e12a8b10964adaafa2ee95ffff4ee69bbfe6e3f7c3613e0f57
raw_index_sha256 = e68c874518b2b007d6cf77b39084442528f6d69f16f0d5c03e24989f22feed16
completion_status_sha256 = 2f538aac4f5b26f5e80d340eb0a72be121eeae4d8e46c3fde88890bf48f85e32
run_manifest_sha256 = 672bc1d4adf3461f593372b7778565182038cfca43a225eac605a3f02fab14ab

source_run_id = ce3d43e6-38ba-40b2-a1fa-1ec2595017dc
completion_status = COMPLETE
stop_reason = SCHEDULE_COMPLETE
generation_calls = 108
retry = 0
regeneration = 0
record_hash_chain = VALID
completion_tail_match = true
```

These facts deny raw-byte drift, raw-index drift, malformed provider envelopes,
content-path breakage, content-JSON breakage, and parsed-response divergence as the
cause of the observed failure.

## 5. Raw usage versus recorded usage

For schedule index 37:

```text
RAW_USAGE_TYPE = object
RAW_USAGE_KEYS =
  completion_tokens
  completion_tokens_details
  prompt_cache_hit_tokens
  prompt_cache_miss_tokens
  prompt_tokens
  prompt_tokens_details
  total_tokens

RECORDED_USAGE_TYPE = object
RECORDED_USAGE_KEYS =
  completion_tokens
  prompt_tokens
  total_tokens

RAW_USAGE_FULL_OBJECT_EQUAL = false
V2_NORMALIZED_USAGE_PROJECTION_EQUAL = true
```

The raw-only fields and types are:

| Raw-only usage field | JSON/Python type | Comparison conclusion |
|---|---|---|
| `completion_tokens_details` | object | Not persisted by the V2 writer; makes full-object equality false |
| `prompt_cache_hit_tokens` | integer | Not persisted by the V2 writer; makes full-object equality false |
| `prompt_cache_miss_tokens` | integer | Not persisted by the V2 writer; makes full-object equality false |
| `prompt_tokens_details` | object | Not persisted by the V2 writer; makes full-object equality false |

No values from these provider-specific fields are reported. For all 72 affected
records the four raw-only field names and their top-level types are the same. The three
required token fields normalize to the recorded usage object exactly for all 108
records.

## 6. V2 writer contract reconstruction

The frozen V2 adapter is:

```text
path = results_v3/generation_model_selection/formal_execution_v2/run_generation_model_formal_comparison_formal_execution_v2.py
raw_sha256 = bc792488b14db261390287f513e37e59a3f25a9c5ef9b02bc63410eb46c27ce2
```

Its `_parse_provider_response(body)` function parses the provider envelope and creates
the persisted usage value with this exact rule:

```python
raw_usage = decoded["usage"]
usage = {
    key: int(raw_usage[key])
    for key in ("prompt_tokens", "completion_tokens", "total_tokens")
}
```

It then requires non-negative values and
`total_tokens == prompt_tokens + completion_tokens`. `execute_candidate()` stores this
projected three-field `usage` object in each generation record. It does not persist the
complete provider usage object and does not require provider-specific extra usage
fields to be absent.

Therefore the frozen V2 writer contract is a validated, normalized three-field usage
projection. The V4 raw validator instead compares the complete provider usage object
with that three-field projection. This is a contract-shape mismatch whenever the raw
object is a strict superset.

## 7. Full-108 failure-scope counts

```text
N_RAW_SHA_FAIL = 0
N_RAW_ENVELOPE_JSON_FAIL = 0
N_CONTENT_PATH_FAIL = 0
N_CONTENT_TYPE_FAIL = 0
N_CONTENT_JSON_FAIL = 0
N_PARSED_RESPONSE_MISMATCH = 0
N_RAW_USAGE_PATH_FAIL = 0
N_RAW_USAGE_FULL_OBJECT_MISMATCH = 72
N_NORMALIZED_USAGE_PROJECTION_MISMATCH = 0

RAW_USAGE_FULL_OBJECT_EQUAL = 36 / 108
V2_NORMALIZED_USAGE_PROJECTION_EQUAL = 108 / 108
```

The 72 full-object mismatches are the contiguous schedule range 37 through 108. They
cover two complete 36-record model blocks, all 12 questions, and all three repeats:

```text
deepseek-ai/DeepSeek-V4-Flash = 36 mismatches
moonshotai/Kimi-K2.7-Code = 36 mismatches
repeat 1 = 24 mismatches
repeat 2 = 24 mismatches
repeat 3 = 24 mismatches
each frozen question = 6 mismatches
```

This distribution is reported only to establish mechanical failure scope; it is not a
model-level score, ranking, or selection.

## 8. Historical 108/108 comparison-method reconciliation

The frozen historical report
`generation_model_formal_comparison_v2_complete_run_automatic_gate_systemic_mismatch_analysis_v1.md`
states `Raw usage vs frozen record usage = 108 / 108 exact match`. The comparison
method is reconstructed from frozen implementation and artifact equality, not inferred
from that prose:

1. The frozen V2 adapter used by that run has the reported and recomputed SHA-256
   `bc792488b14db261390287f513e37e59a3f25a9c5ef9b02bc63410eb46c27ce2`.
2. That adapter's executable writer rule stores only the validated three-field integer
   projection.
3. Direct full provider-object equality is true for only 36/108 frozen records, so it
   cannot produce the historical 108/108 result on these files.
4. Applying the exact frozen V2 adapter projection produces equality for 108/108.

```text
HISTORICAL_USAGE_COMPARISON_METHOD =
V2_ADAPTER_NORMALIZED_PROJECTION_EQUALITY
```

`RAW_PROVIDER_OBJECT_EQUALITY` is mechanically disproved as the 108/108 method for
this frozen run.

## 9. Root-cause classification

```text
FIRST_FAILING_SCHEDULE_INDEX = 37
EXACT_FAILING_PREDICATE = _extract_path(envelope, usage_path) != record["usage"]
ROOT_CAUSE_CLASS = V4_FULL_PROVIDER_USAGE_OBJECT_VS_V2_NORMALIZED_USAGE_PROJECTION_CONTRACT_MISMATCH
SCOPE = SYSTEMIC
```

The scope is systemic rather than isolated: the same deterministic contract mismatch
affects all 72 records whose raw provider usage object contains the same four additional
fields, spanning two complete model blocks, every question, and every repeat. It is not
universal across all 108 records because the other 36 raw usage objects contain exactly
the three fields persisted by V2 and therefore pass full-object equality.

The frozen raw/source artifacts are internally intact. The failure is a validator-to-
writer compatibility defect, not a frozen V2 source-integrity incident.

## 10. Minimal next-stage decision

The next stage may only plan a new-version, bounded raw-prevalidation compatibility
correction that reconciles V4/V5 validation with the frozen V2 writer's exact normalized
usage projection contract while preserving required-field, integer-conversion,
non-negativity, and token-sum validation. This report does not authorize implementation,
release modification, claim creation, deletion, repair, or any frozen108 rerun.

```text
CODE_MODIFIED = NO
FROZEN108_RERUN = NO
MANUAL_SCORING = NO
MODEL_RANKING = NO
MODEL_SELECTION = NO

NEXT_READINESS =
READY_FOR_V5_RAW_PREVALIDATION_COMPATIBILITY_BOUNDED_CORRECTION_PLAN_ONLY
```
