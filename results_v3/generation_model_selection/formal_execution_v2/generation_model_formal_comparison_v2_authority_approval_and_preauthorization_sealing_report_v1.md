# Generation Model Formal Comparison V2 Authority Approval and Preauthorization Sealing Report v1

## 1. Stage and authority boundary

```text
CURRENT_STAGE =
V2_AUTHORITY_APPROVAL_ATTESTATION
_AND_PREAUTHORIZATION_SEAL_MATERIALIZATION_ONLY

GPT_V2_APPROVAL_SCOPE_VERSION_BINDING_CORRECTION_REVIEW = PASS
GPT_INDEPENDENT_V2_AUTHORITY_APPROVAL_DECISION = APPROVED_FOR_SCOPE
APPROVAL_SCOPE = MINIMAL_SUCCESSOR_GUARDED_ENTRY_USE_FOR_FORMAL_EXECUTION_V2
```

This stage materialized only the formally approved V2 authority attestation, the V2 preauthorization seal, and this report. It did not execute V2 or modify any frozen V2, V1, Minimal Successor, R2, Stage2F, or FORMAL_TEST material.

## 2. Files and exact identities

```text
FILES_CREATED =
generation_model_formal_comparison_authority_approval_attestation_v2.json
generation_model_formal_comparison_preauthorization_seal_v2.json
generation_model_formal_comparison_v2_authority_approval_and_preauthorization_sealing_report_v1.md

FILES_MODIFIED = NONE

V2_APPROVED_ATTESTATION_SHA256 = b91f60e4f5d63cb2abc8f74ec5f1dd95315c7497feaed515bb313b01874ba450
V2_SEALED_PREAUTHORIZATION_SHA256 = 385b821421ca2d6bafdb17cfbbefe6f86feeda1a71413805e588a15a68be5612

V2_ADAPTER_SHA256 = bc792488b14db261390287f513e37e59a3f25a9c5ef9b02bc63410eb46c27ce2
V2_PACKAGE_SHA256 = 1871ee3c81986287569baee6859503bee028537c6081daff07a2a03973009bd8
V2_CANDIDATE_SHA256 = c78d738d346cef9dce5740c076bab148d7535803ad13815149358f31f50b4679
V1_PREDECESSOR_PACKAGE_SHA256 = aa273dcf55b15d25feeb065fddef85f6cd3fe1ca96eab09593a8d67166b9c8e9
MINIMAL_SUCCESSOR_AUTHORITY_SHA256 = c7491dc3e37cb61211e59a0e4442ff4223fc061337601ef62bcba87def416f50
```

The approved attestation raw-file SHA-256 exactly matches the seal's `approved_attestation_sha256` binding. All five frozen predecessor/material hashes were re-read after seal creation and remained exact.

## 3. Approved attestation validation

The formal attestation binds:

```text
attestation_id = GENERATION_MODEL_FORMAL_COMPARISON_AUTHORITY_APPROVAL_ATTESTATION_V2
attestation_version = "1"
attestation_status = APPROVED
formal_approval_granted = true
approval_scope = MINIMAL_SUCCESSOR_GUARDED_ENTRY_USE_FOR_FORMAL_EXECUTION_V2

target authority id = MINIMAL_SUCCESSOR_DECISION_V2_PACKAGE_BINDING_AUTHORITY
target authority version = "1"
target authority SHA-256 = c7491dc3e37cb61211e59a0e4442ff4223fc061337601ef62bcba87def416f50
```

Its guarded-entry allowlist is exactly `evaluate_guarded`, `projection_check_guarded`, and `future_formal_diagnostic_guarded`.

```text
APPROVED_ATTESTATION_VALIDATION = PASS
```

## 4. Seal and schedule validation

The seal binds the exact V2 adapter, V2 package, V2 candidate, V1 predecessor package, Minimal Successor authority, and approved attestation hashes shown above.

The schedule hash was deterministically recomputed from `canonical_hash(package["schedule"])` rather than manually supplied:

```text
SCHEDULE_SHA256 = 2e7caad9963170bccc9c85ec7d81b425050d2a44dd7889455e82bafeb6eae640
SCHEDULE_ROWS = 108
SCHEDULE_EXACTLY_ONCE = PASS
CANDIDATE_MODELS = 3
DEV_QUESTIONS = 12
REPEATS = 3
RETRY = 0
REGENERATION = 0
V2_MAX_TOKENS = 16384

PREAUTHORIZATION_SEAL_VALIDATION = PASS
```

## 5. One-shot authorization validation

Read-only import validation called only the current adapter's existing `_validate_approved_attestation`, `_validate_preauthorization_seal`, and `_authorization_reason` functions. It did not invoke `--offline-preflight` or `--execute-candidate`.

```text
AUTHORIZATION_REASON = NONE

AUTHORIZATION_REASON = NONE
!= API EXECUTED

FORMAL_COMPARISON_V2_CALLS = 0
USER_MANUAL_EXECUTION_RELEASED = NO
PENDING_GPT_V2_FINAL_PRE_EXECUTION_REVIEW = YES
```

`AUTHORIZATION_REASON = NONE` proves that the frozen formal materials are internally consistent. It does not record or imply any provider request, V2 generation, manual release, model ranking, or model selection.

## 6. Offline counters and readiness

```text
API_CALLS = 0
NETWORK_REQUESTS = 0
SECRET_READ = NO
FORMAL_TEST_READ = NO

NEXT_READINESS =
READY_FOR_GPT_V2_FINAL_PRE_EXECUTION_REVIEW_ONLY
```
