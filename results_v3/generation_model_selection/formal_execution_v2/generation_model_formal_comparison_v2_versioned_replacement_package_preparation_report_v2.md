# Generation Model Formal Comparison V2 Versioned Replacement Package Preparation Report v2

## 1. Stage and authority boundary

```text
CURRENT_STAGE = V2_VERSIONED_REPLACEMENT_PACKAGE_MATERIALIZATION_ONLY

LOCAL_STATIC_CAPABILITY_REPORT =
PRESERVED_AS_HISTORICAL_FAIL_CLOSED_RESULT

GPT_INDEPENDENT_STATIC_CAPABILITY_DECISION =
PASS_FOR_V2_PACKAGE_PREPARATION

UNIFORM_MAX_TOKENS_16384 = AUTHORIZED_FOR_V2_PACKAGE_PREPARATION
V2_API_EXECUTION_AUTHORIZED = NO
CURRENT_V2_FORMAL_EXECUTION_AUTHORIZED = NO
```

The local-static blocker report remains byte-exact historical evidence of the earlier fail-closed decision. The subsequent GPT independent static capability decision authorizes only materialization of the V2 candidate package. No API execution, provider call, approved attestation, or seal is authorized or created.

## 2. Files and identities

```text
FILES_CREATED =
run_generation_model_formal_comparison_formal_execution_v2.py
generation_model_formal_comparison_execution_package_v2.json
generation_model_formal_comparison_preauthorization_candidate_v2.json
generation_model_formal_comparison_v2_versioned_replacement_package_preparation_report_v2.md

FILES_MODIFIED = NONE

V1_PACKAGE_SHA256 = aa273dcf55b15d25feeb065fddef85f6cd3fe1ca96eab09593a8d67166b9c8e9
V1_ADAPTER_SHA256 = eb4e8c19f87c3165e327fbed5ce728724860d240682f40872c94d8f3d0a89f94
V1_PREAUTHORIZATION_CANDIDATE_SHA256 = fae460dd760fb50c8e59e616bc72ae4c269a1166983ca63c137f5992ec0e44a3
V1_PRESERVED_COMPLETION_STATUS_SHA256 = 54556631a1c0201c76fa334fd392f8dc5122d1c0a32c170066e9b7f1881444cc
LOCAL_STATIC_BLOCKER_REPORT_SHA256 = b27025db7c6fdca03c503b4be8b383532194da85f94617bbf3043f439ac1240b

V2_PACKAGE_SHA256 = 1871ee3c81986287569baee6859503bee028537c6081daff07a2a03973009bd8
V2_ADAPTER_SHA256 = 74d517f893ba8c872877a13f075ac849923b3da48e4a326b31aaeacd49d08de9
V2_PREAUTHORIZATION_CANDIDATE_SHA256 = d8710bcae3c000d83aa071d103b610d373e4286fb6a938f5083c82247aafbbfd
MINIMAL_SUCCESSOR_AUTHORITY_SHA256 = c7491dc3e37cb61211e59a0e4442ff4223fc061337601ef62bcba87def416f50
```

No V1 file or `formal_model_comparison_run_20260808_v1` artifact was modified, deleted, overwritten, continued, resumed, or selectively rerun.

## 3. Versioned package and sole research delta

V2 names V1 package SHA-256 `aa273dcf55b15d25feeb065fddef85f6cd3fe1ca96eab09593a8d67166b9c8e9` as its sole predecessor and records `OUTPUT_TOKEN_CAP_DEFECT` as the replacement reason.

```text
ONLY_RESEARCH_PARAMETER_DELTA = max_tokens 900 -> 16384

OLD_PARAMETER_SHA256 = f18d5fff651756bba915ddedf4556869a2d5c1f70d5e84daddd6264fd0c5affc
NEW_PARAMETER_SHA256 = f3e11ebd98a60641cc934966f22f65203d385012169192dcf6e496ce04da5e46

V1_PROMPT_SHA256 = fc5c1841c3db520abc19ce74111aff60ba99145a94eb2936e9715e47495ccaa9
V2_PROMPT_SHA256 = fc5c1841c3db520abc19ce74111aff60ba99145a94eb2936e9715e47495ccaa9
V1_SCHEMA_SHA256 = 8183bf539921b0b696308c8fc0b12bdcccda2d37a97370066719ba8551c688ea
V2_SCHEMA_SHA256 = 8183bf539921b0b696308c8fc0b12bdcccda2d37a97370066719ba8551c688ea
```

All other generation parameters remain `temperature=0`, `top_p=1`, `n=1`, `stream=false`, `enable_thinking=false`, and `response_format={"type":"json_object"}`. No per-model or adaptive output cap exists.

## 4. Research invariant checks

Deterministic deep comparison of the parsed V1 and V2 packages produced:

```text
V2_MAX_TOKENS = 16384
MODELS_IDENTICAL = PASS
DEV_IDS_IDENTICAL = PASS
SCHEDULE_IDENTICAL = PASS
PROMPT_IDENTICAL = PASS
PAYLOADS_IDENTICAL = PASS
SCHEMA_IDENTICAL = PASS
SCORER_BINDING_IDENTICAL = PASS

SCHEDULE_ROWS = 108
SCHEDULE_EXACTLY_ONCE = PASS
REPEATS = 3
RETRY = 0
REGENERATION = 0
SAME_VERSION_RESUME = false
SELECTIVE_RERUN = false
```

Candidate models, DEV IDs, schedule rows/order, prompt text/hash, question payload objects/hashes, output schema/hash, and the complete Minimal Successor material/authority/guard allowlist binding are identical to V1.

## 5. Adapter semantics and scorer boundary

The V2 adapter is a versioned copy of the corrected V1 adapter. AST comparison confirms the following critical execution functions are identical: request-message construction, endpoint construction, provider request, provider response parsing, controlled parse/evaluation failure, exact usage-contract validation, record hashing/chain checking, execution loop, and public CLI dispatch.

```text
STOP_ON_FIRST_FAILURE = PASS
FRESH_ABSOLUTE_RUN_DIRECTORY = PASS
RAW_PROVIDER_RESPONSE_PRESERVATION = PASS
RECORD_HASH_CHAIN = PASS
CONTROLLED_PARSE_EVALUATION_FAILURE = PASS
USAGE_CONTRACT_EXACT_MATCH = PASS
SECRET_NON_PERSISTENCE = PASS
GUARDED_SCORER_USED = PASS
SCORER_DUPLICATED = NO
UNGUARDED_SCORER_PATH = NO
PUBLIC_APPROVAL_OVERRIDE_PARAMETER = NO
PUBLIC_SEAL_OVERRIDE_PARAMETER = NO
MODEL_SPECIFIC_BEHAVIOR = NO
```

Only V2 file paths, package/version/hash bindings, predecessor validation, the fixed `max_tokens=16384` check, and candidate binding validation differ where required.

## 6. Preauthorization state and non-circular binding

The V2 candidate is intentionally unapproved and unsealed:

```text
preauthorization_status = PREAUTHORIZATION_CANDIDATE
approval_status = PENDING_GPT_INDEPENDENT_APPROVAL
authorization_digest_sealed = false
formal_execution_authorized = false
```

It binds the exact V2 adapter, V2 execution package, Minimal Successor authority, V1 predecessor package, `OUTPUT_TOKEN_CAP_DEFECT`, `max_tokens=16384`, and the 3-model/12-DEV/3-repeat/108-row/retry-0/regeneration-0 cardinality.

```text
HASH_BINDING = PASS
NO_CIRCULAR_HASH_BINDING = PASS
```

Binding direction is strictly one-way:

```text
V2 package finalized
-> V2 adapter embeds/validates exact package SHA
-> V2 candidate binds exact finalized adapter and package SHA
-> future seal must bind exact candidate SHA
```

The adapter validates candidate structure and the candidate's adapter/package bindings but contains no V2 candidate SHA constant. The candidate contains no self-hash. Its raw SHA-256 is available only for a future independently authorized seal. No V2 approved attestation or seal exists now, so the public candidate execution path fails closed with `AUTHORITY_APPROVAL_ATTESTATION_MISSING` before environment access or network initialization.

## 7. Offline validation and counters

```text
AST_JSON_PARSE = PASS
PACKAGE_CANONICAL_HASHES = PASS
V1_V2_DEEP_IDENTITY_CHECK = PASS
ONLY_GENERATION_PARAMETER_DELTA_CHECK = PASS
GUARDED_PROJECTION = PASS
RECORD_HASH_CHAIN_SIMULATION = PASS
INVALID_USAGE_CONTROLLED_FAILURE = PASS
AUTHORIZATION_FAIL_CLOSED = PASS

API_CALLS = 0
NETWORK_REQUESTS = 0
SECRET_READ = NO
FORMAL_TEST_READ = NO
```

No compatibility probe, manual scoring, model ranking/selection, KB operation, or execution call was performed.

## 8. Readiness

```text
V2_API_EXECUTION_AUTHORIZED = NO
CURRENT_V2_FORMAL_EXECUTION_AUTHORIZED = NO

NEXT_READINESS =
READY_FOR_GPT_V2_VERSIONED_REPLACEMENT_PACKAGE_REVIEW_ONLY
```
