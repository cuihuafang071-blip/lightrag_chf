# Generation Model Formal Comparison Preauthorization State-Machine and Record-Contract Bounded Correction Report v1

## Scope

This correction is limited to `P0-A = PREAUTHORIZATION_STATE_MACHINE_UNREACHABLE` and `P0-B = PROVIDER_USAGE_RECORD_CONTRACT_MISMATCH`. It does not alter the frozen execution package, preauthorization candidate, Minimal Successor materials, schedule, prompt, question payloads, generation parameters, scorer, R2, Stage2F, or FORMAL_TEST material.

## Files

```text
FILES_CREATED =
generation_model_formal_comparison_authority_approval_attestation_candidate_v1.json
generation_model_formal_comparison_preauthorization_seal_candidate_v1.json
generation_model_formal_comparison_preauthorization_state_machine_and_record_contract_bounded_correction_report_v1.md

FILES_MODIFIED =
run_generation_model_formal_comparison_formal_execution_v1.py

post-correction adapter SHA-256 = eb4e8c19f87c3165e327fbed5ce728724860d240682f40872c94d8f3d0a89f94
approval-attestation candidate SHA-256 = e6aa617393556045fe2950e8196b00026f486121e511800337b2cbea179a39c8
preauthorization-seal candidate SHA-256 = b499e341e9ade7483d5122340715969aab1eea2c0a539334171f9138e5f6d1b8
```

## Immutable-material checks

```text
existing execution package unchanged? = YES
execution package SHA-256 = aa273dcf55b15d25feeb065fddef85f6cd3fe1ca96eab09593a8d67166b9c8e9

existing preauthorization candidate unchanged? = YES
existing preauthorization candidate SHA-256 = fae460dd760fb50c8e59e616bc72ae4c269a1166983ca63c137f5992ec0e44a3

Minimal Successor unchanged? = YES
Minimal Successor authority SHA-256 = c7491dc3e37cb61211e59a0e4442ff4223fc061337601ef62bcba87def416f50
```

The corrected adapter treats the old adapter hash in the immutable preauthorization candidate as predecessor/provenance. The new seal candidate binds the corrected adapter hash. Neither immutable candidate/authority material was changed to `APPROVED`.

## Authorization state machine

The public `--execute-candidate` path reads only the fixed final attestation and seal paths. Those final files do not exist. No caller-supplied approval or seal override exists.

```text
missing approval result = AUTHORITY_APPROVAL_ATTESTATION_MISSING
wrong approval result = AUTHORITY_APPROVAL_ATTESTATION_TARGET_HASH_MISMATCH
missing seal result = PREAUTHORIZATION_SEAL_MISSING
wrong seal result = PREAUTHORIZATION_SEAL_ADAPTER_HASH_MISMATCH
hypothetical valid approval+seal result = NONE

AUTHORIZATION_STATE_REACHABLE = YES
CURRENT_FORMAL_EXECUTION_AUTHORIZED = NO

PUBLIC_APPROVAL_OVERRIDE_PARAMETER = NO
PUBLIC_SEAL_OVERRIDE_PARAMETER = NO
```

`AUTHORIZATION_STATE_REACHABLE = YES` does not mean that formal execution is authorized. The positive case used private in-memory hypothetical material only and wrote no approved attestation or sealed authorization. A public execution attempt returned exit code 2 with `AUTHORITY_APPROVAL_ATTESTATION_MISSING` before environment access, directory creation, TLS initialization, or network access.

## Provider usage and controlled failure

The adapter now requires exactly:

```text
total_tokens == prompt_tokens + completion_tokens
```

The deterministic probe `prompt_tokens = 10`, `completion_tokens = 5`, `total_tokens = 16` produced `RESPONSE_CONTRACT_INVALID`. The shared parse/evaluation failure path converted this into `PARSE_OR_EVALUATION_FAILED` with zeroed valid usage and successfully built a hash-chained controlled failure record.

```text
USAGE_CONTRACT_EXACT_MATCH = PASS
INVALID_USAGE_CONTROLLED_FAILURE = PASS
```

## Offline validation

```text
AST_JSON_PARSE = PASS
PACKAGE_HASH_BINDING = PASS
GUARDED_PROJECTION = PASS
GUARDED_SCORER_BINDING = PASS
AUTHORIZATION_STATE_MACHINE_CASES = 5/5 PASS
APPROVAL_SEAL_HASH_BINDING_NEGATIVE_TESTS = PASS
USAGE_CONTRACT_EXACTNESS_TEST = PASS
CONTROLLED_FAILURE_RECORD_SIMULATION = PASS

SCHEDULE_ROWS = 108
SCHEDULE_EXACTLY_ONCE = PASS
retry = 0
regeneration = 0

API_CALLS = 0
NETWORK_REQUESTS = 0
SECRET_READ = NO
FORMAL_TEST_READ = NO
```

## Readiness

```text
NEXT_READINESS =
READY_FOR_GPT_PREAUTHORIZATION_STATE_MACHINE
_AND_RECORD_CONTRACT_CORRECTION_REVIEW_ONLY
```
