# Generation Model Formal Comparison V2 Approval-Scope Version-Binding Bounded Correction Report v1

## 1. Stage and bounded scope

```text
CURRENT_STAGE = V2_APPROVAL_SCOPE_VERSION_BINDING_BOUNDED_CORRECTION_ONLY

V2_EXECUTION_PACKAGE = ACCEPTED_AND_UNCHANGED
V2_RESEARCH_DELTA = ACCEPTED_AND_UNCHANGED
ONLY_CODE_SEMANTIC_DELTA = APPROVAL_SCOPE_V1_TO_V2
CANDIDATE_ONLY_DELTA = ADAPTER_SHA256_REBIND
```

No V2 research material, execution behavior, package content, prompt, payload, schema, scorer, guard, schedule, or generation parameter was changed. No V1 file or preserved V1 run artifact was modified.

## 2. Files and exact hashes

```text
FILES_CREATED =
generation_model_formal_comparison_v2_approval_scope_version_binding_bounded_correction_report_v1.md

FILES_MODIFIED =
run_generation_model_formal_comparison_formal_execution_v2.py
generation_model_formal_comparison_preauthorization_candidate_v2.json

OLD_V2_ADAPTER_SHA256 = 74d517f893ba8c872877a13f075ac849923b3da48e4a326b31aaeacd49d08de9
NEW_V2_ADAPTER_SHA256 = bc792488b14db261390287f513e37e59a3f25a9c5ef9b02bc63410eb46c27ce2

OLD_V2_CANDIDATE_SHA256 = d8710bcae3c000d83aa071d103b610d373e4286fb6a938f5083c82247aafbbfd
NEW_V2_CANDIDATE_SHA256 = c78d738d346cef9dce5740c076bab148d7535803ad13815149358f31f50b4679

V2_PACKAGE_SHA256 = 1871ee3c81986287569baee6859503bee028537c6081daff07a2a03973009bd8
MINIMAL_SUCCESSOR_AUTHORITY_SHA256 = c7491dc3e37cb61211e59a0e4442ff4223fc061337601ef62bcba87def416f50
```

The V2 package retained its accepted byte-exact hash. The prior V2 preparation report also retained SHA-256 `bc3f08095847f6e0489a81ef1cf499423b6f20dbac6e7652102f0d9011b7b1c0`.

## 3. Scope correction and delta proof

The adapter's only semantic correction is:

```text
OLD_APPROVAL_SCOPE = MINIMAL_SUCCESSOR_GUARDED_ENTRY_USE_FOR_FORMAL_EXECUTION_V1
APPROVAL_SCOPE = MINIMAL_SUCCESSOR_GUARDED_ENTRY_USE_FOR_FORMAL_EXECUTION_V2
```

The corrected adapter contains the V2 scope exactly once and the V1 scope zero times. Replacing that single V2 scope byte sequence with the old V1 scope in memory reconstructs exact old adapter SHA-256 `74d517f893ba8c872877a13f075ac849923b3da48e4a326b31aaeacd49d08de9`. This proves that no other adapter byte or execution semantic changed.

The candidate's only change is its adapter binding:

```text
candidate_material_sha256[
  "run_generation_model_formal_comparison_formal_execution_v2.py"
] = bc792488b14db261390287f513e37e59a3f25a9c5ef9b02bc63410eb46c27ce2
```

Replacing that single new adapter hash with the old value in memory reconstructs exact old candidate SHA-256 `d8710bcae3c000d83aa071d103b610d373e4286fb6a938f5083c82247aafbbfd`. All other candidate fields, including its unapproved/unsealed state, are unchanged.

## 4. Package and research-invariant validation

```text
V2_PACKAGE_SHA256_UNCHANGED = PASS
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
RETRY = 0
REGENERATION = 0
```

The exact three candidate models, exact 12 DEV IDs, three repeats, all 108 ordered schedule rows, generation parameters, prompt, payloads, schema, and complete Minimal Successor scorer/guard binding remain identical to the accepted V2 package and V1 research conditions.

## 5. Authorization state-machine validation

Private in-memory hypothetical material used:

```text
attestation_id = GENERATION_MODEL_FORMAL_COMPARISON_AUTHORITY_APPROVAL_ATTESTATION_V2
approval_scope = MINIMAL_SUCCESSOR_GUARDED_ENTRY_USE_FOR_FORMAL_EXECUTION_V2
```

The corrected adapter accepted the hypothetical attestation and its exactly bound hypothetical V2 seal:

```text
HYPOTHETICAL_VALID_V2_APPROVAL_AND_SEAL = authorization_reason = NONE
AUTHORIZATION_STATE_REACHABLE = YES
```

No formal attestation or seal was written. The fixed public path still finds neither final V2 material:

```text
CURRENT_SAFE_REASON_CODE = AUTHORITY_APPROVAL_ATTESTATION_MISSING
CURRENT_V2_FORMAL_EXECUTION_AUTHORIZED = NO
PUBLIC_APPROVAL_OVERRIDE_PARAMETER = NO
PUBLIC_SEAL_OVERRIDE_PARAMETER = NO
```

Reachability under private hypothetical material is not current execution authorization.

## 6. Offline validation and counters

```text
AST_JSON_PARSE = PASS
CANDIDATE_ADAPTER_BINDING = PASS
GUARDED_SCORER_USED = PASS
SCORER_DUPLICATED = NO
UNGUARDED_SCORER_CALL = NO
USAGE_CONTRACT_EXACT_MATCH = PASS
INVALID_USAGE_CONTROLLED_FAILURE = PASS

API_CALLS = 0
NETWORK_REQUESTS = 0
SECRET_READ = NO
FORMAL_TEST_READ = NO
```

No API, network, provider, compatibility probe, environment-secret read, manual scoring, model ranking/selection, KB operation, approved attestation, or preauthorization seal was used or created.

## 7. Readiness

```text
NEXT_READINESS =
READY_FOR_GPT_V2_APPROVAL_SCOPE_VERSION_BINDING_CORRECTION_REVIEW_ONLY
```
