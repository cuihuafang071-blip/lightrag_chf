# Generation Model Formal Comparison Aligned Evaluator V5 Raw-Prevalidation Compatibility Bounded Correction Plan V1

## 1. Stage and confirmed root cause

```text
CURRENT_STAGE = V5_RAW_PREVALIDATION_COMPATIBILITY_BOUNDED_CORRECTION_PLAN_ONLY
PATCH_V4 = NO
NEW_VERSION_REQUIRED = YES
PROSPECTIVE_SUCCESSOR = aligned_evaluator_v5
IMPLEMENTATION = NOT_AUTHORIZED
```

The one authorized V4 frozen108 attempt stopped in `_prevalidate_all_raw_responses()`
before claim acquisition, staging, target creation, diagnostic-reference construction,
or evaluator execution. The read-only root-cause analysis established:

```text
FIRST_FAILING_SCHEDULE_INDEX = 37
RAW_SHA_FAILURE = 0 / 108
PARSED_RESPONSE_MISMATCH = 0 / 108
RAW_USAGE_FULL_OBJECT_MISMATCH = 72 / 108
V2_NORMALIZED_USAGE_PROJECTION_MISMATCH = 0 / 108
FROZEN_V2_SOURCE_INTEGRITY = INTACT
ROOT_CAUSE = V4_FULL_PROVIDER_USAGE_OBJECT_VS_V2_NORMALIZED_USAGE_PROJECTION_CONTRACT_MISMATCH
```

V4 is an immutable failed-compatibility predecessor. It must not be patched, repaired,
deleted, or silently reauthorized. Changing the runner requires a new V5 package and a
new authority chain.

## 2. Frozen V2 writer usage contract

The frozen V2 adapter
`formal_execution_v2/run_generation_model_formal_comparison_formal_execution_v2.py`
has raw SHA-256
`bc792488b14db261390287f513e37e59a3f25a9c5ef9b02bc63410eb46c27ce2`.
Its `_parse_provider_response()` persists only this normalized projection:

```python
raw_usage = decoded["usage"]
normalized_usage = {
    key: int(raw_usage[key])
    for key in (
        "prompt_tokens",
        "completion_tokens",
        "total_tokens",
    )
}
```

It then requires non-negative values and
`total_tokens == prompt_tokens + completion_tokens`. The persisted generation record
therefore contains an exact three-field integer object. Provider-specific extra usage
fields are neither persisted nor required to be absent. The complete provider envelope
remains independently frozen by its raw-index SHA-256.

```text
V2_USAGE_CONTRACT = VALIDATED_THREE_FIELD_INTEGER_PROJECTION
```

## 3. Exact V4 compatibility defect

After raw SHA, envelope, content, and parsed-response checks, V4 applies full object
equality:

```python
_extract_path(envelope, usage_path) == record["usage"]
```

It succeeds for 36 raw usage objects containing only the three V2-persisted fields and
fails for 72 strict-superset objects. The defect is comparison at the wrong abstraction
boundary, not missing usage validation:

```text
V4 compares full raw provider object
V2 persisted a validated normalized projection
```

V5 must correct only this boundary. It must not delete or weaken usage validation.

## 4. V5 minimal successor boundary

The maximum permitted functional delta is:

```text
V4 raw usage full-object equality
->
V2 adapter-isomorphic normalized usage projection validation
```

The only future implementation deltas are:

1. one private usage-normalization/validation helper;
2. one raw-prevalidation call-site correction;
3. two isolated offline cases, OE20 and OE21;
4. minimum version, path, ID, case-count, ordered-case-list, SHA-256,
   predecessor-identity, claim/staging/target, and authority rebinding.

The source parsed responses, raw bytes, raw index, records, V2 execution package, and
source identities remain frozen. Extra usage fields stay in the hash-bound raw envelope
and never enter generation records or evaluator logic.

## 5. Normalized usage validation algorithm

The future V5 runner must implement logic equivalent to this bounded pseudocode. This
is a plan, not implementation:

```python
REQUIRED_USAGE_FIELDS = (
    "prompt_tokens",
    "completion_tokens",
    "total_tokens",
)

raw_usage = _extract_path(envelope, usage_path)
if not isinstance(raw_usage, dict):
    raise GuardFailure("RAW_RESPONSE_INVALID")

try:
    normalized_usage = {
        key: int(raw_usage[key])
        for key in REQUIRED_USAGE_FIELDS
    }
except (KeyError, TypeError, ValueError, OverflowError):
    raise GuardFailure("RAW_RESPONSE_INVALID")

if any(value < 0 for value in normalized_usage.values()):
    raise GuardFailure("RAW_RESPONSE_INVALID")

if normalized_usage["total_tokens"] != (
    normalized_usage["prompt_tokens"]
    + normalized_usage["completion_tokens"]
):
    raise GuardFailure("RAW_RESPONSE_INVALID")

recorded_usage = record.get("usage")
if (
    not isinstance(recorded_usage, dict)
    or set(recorded_usage) != set(REQUIRED_USAGE_FIELDS)
    or any(type(recorded_usage[key]) is not int for key in REQUIRED_USAGE_FIELDS)
    or normalized_usage != recorded_usage
):
    raise GuardFailure("RAW_RESPONSE_INVALID")
```

The raw conversion must use Python `int()` exactly as the frozen V2 adapter did; V5
must not invent a different coercion rule. The recorded side must be the exact
three-key JSON-integer output domain produced by V2. Extra raw fields are ignored only
for projection equality; their containing envelope remains immutable and SHA-bound.

## 6. Required-field, type, nonnegative, and token-sum invariants

| Condition | V5 requirement | Failure |
|---|---|---|
| Usage path invalid | Fail closed | `RAW_RESPONSE_INVALID` |
| Raw usage not object | Fail closed | `RAW_RESPONSE_INVALID` |
| Required field missing | Fail closed | `RAW_RESPONSE_INVALID` |
| Frozen V2 `int()` conversion fails | Fail closed | `RAW_RESPONSE_INVALID` |
| Normalized value negative | Fail closed | `RAW_RESPONSE_INVALID` |
| Token-sum invariant fails | Fail closed | `RAW_RESPONSE_INVALID` |
| Recorded usage shape/type invalid | Fail closed | `RAW_RESPONSE_INVALID` |
| Normalized projection differs from recorded usage | Fail closed | `RAW_RESPONSE_INVALID` |
| Raw object has extra provider fields | Non-authoritative; allowed only if all required checks pass | Continue |

Required planning answers:

**A. Why may extra provider fields exist?** The provider protocol may return a strict
superset while the frozen V2 writer intentionally persisted only three normalized
fields. The full raw superset remains byte/hash-bound.

**B. Are the required three fields still strict?** Yes. Presence, conversion,
non-negativity, arithmetic consistency, recorded closed shape/type, and final equality
are mandatory.

**C. Is conversion V2-isomorphic?** Yes. V5 uses the same key order and direct
`int(raw_usage[key])` transformation.

**D. How do missing, malformed, or negative fields fail?** Missing keys, conversion
errors, invalid recorded shape/type, and negative normalized values fail before claim.

**E. Is the token-sum invariant preserved?** Yes, exactly.

**F. Does projection mismatch remain `RAW_RESPONSE_INVALID`?** Yes, with no claim,
staging, target, or evaluator execution.

**G. Is semantic core unaffected?** Yes. Usage is prevalidated before evaluator
invocation and does not enter Layer A/B/C, disposition, summary, scoring, or ranking.

**H. Why can V4 release not be reused?** It binds exact V4 runner, candidate, seal,
policy, case, reference, and conformance hashes. V5 changes runner bytes and offline
case/count and therefore requires new candidate and downstream authority identities.

## 7. OE20 and OE21 design

OE01–OE19 retain their ordered identities and expected semantics. Exactly two cases are
appended in disposable synthetic fixtures.

### OE20: valid usage superset passes

```text
case_id = OE20
mutation = raw_usage_valid_provider_extras
phase = PRECLAIM_RAW_PREVALIDATION_THEN_SYNTHETIC_SUCCESS_PATH
```

The fixture starts from the existing 108-row synthetic run, leaves every recorded
usage as the exact required three-field object, and adds representative extra
integer/object fields to every synthetic raw usage object. It recomputes raw-file
hashes, raw index, source witnesses, and disposable candidate/attestation/seal/release
bindings. Parsed responses and evaluator inputs remain unchanged.

Expected:

```text
RAW_PREVALIDATION = PASS
NORMALIZED_USAGE == RECORDED_USAGE
SYNTHETIC_OFFLINE_ENTRY = PASS
```

### OE21: required projected token mismatch fails

```text
case_id = OE21
mutation = raw_usage_projected_value_mismatch
phase = PRECLAIM
expected_reason = RAW_RESPONSE_INVALID
```

The fixture retains valid extra fields, alters one required raw token field, and updates
`total_tokens` so the raw projection remains non-negative and sum-valid. It retains the
recorded three-field usage and recomputes raw SHA/index and disposable authority
witnesses so no earlier integrity predicate masks the equality failure.

Expected:

```text
RAW_SHA = PASS
INTEGER_CONVERSION = PASS
NONNEGATIVE_CHECK = PASS
TOKEN_SUM_CHECK = PASS
NORMALIZED_USAGE == RECORDED_USAGE = false
FAILURE_REASON = RAW_RESPONSE_INVALID
CLAIM_EXISTS = false
STAGING_EXISTS = false
TARGET_EXISTS = false
EVALUATOR_EXECUTION_COUNT = 0
```

Both cases are necessary and cannot be merged: OE20 proves acceptance of a valid
superset, while OE21 proves the correction does not ignore required usage equality. No
additional case is justified because OE01–OE19 already cover raw content, raw index,
source, authority, claim, staging, derived validation, and publication boundaries.

```text
PROSPECTIVE_CORE_CONFORMANCE = 32 / 32
PROSPECTIVE_OFFLINE_CONFORMANCE = 21 / 21
PROSPECTIVE_TOTAL_CONFORMANCE = 53 / 53
```

## 8. V4-to-V5 semantic-equivalence requirements

Future implementation review must prove:

```text
Layer A = unchanged
Layer B = unchanged
Layer C = unchanged
9 safety templates = unchanged
7 diagnostic codes = unchanged
diagnostic reference = raw-byte identical
directness diagnostics = still omitted
automatic semantic PASS = impossible
```

Required mechanical evidence:

1. AST equality of `_evaluate_core`, `_run_layer_a`, `_run_layer_b`, and `_run_layer_c`;
2. policy equality after removing only `policy_id` and `policy_version`;
3. AE01–AE32 raw-byte identity with V4 and unchanged 32/32 result identity;
4. diagnostic-reference identity with V4 SHA-256
   `402faa2ac9c289ca2ae75f72bd0ee71bf75ffe8c9244f59f904592dcf203c563`;
5. OE01–OE19 row-by-row semantic identity and unchanged expected reasons/phases;
6. unchanged candidate/seal/release/runtime source binding, durable release claim, full
   derived-row rebinding, exactly-once behavior, and atomic publication;
7. no usage projection or provider extra field passed to semantic evaluator or summary.

The V5 candidate must declare equivalent closed delta fields:

```text
semantic_core_delta_from_v4 = NONE
policy_registry_delta_from_v4 = NONE
diagnostic_reference_delta_from_v4 = NONE
core_conformance_expected_delta_from_v4 = NONE
raw_prevalidation_compatibility_delta_only = true
exact_conformance_count = 32
exact_offline_conformance_count = 21
```

## 9. Authority-chain rebinding requirements

V5 implementation materials must be finalized and hashed before candidate creation.
The immutable candidate binds the exact V5 runner, contract, policy, AE cases,
diagnostic reference, OE01–OE21, frozen V2 core identity, public surface, forbidden
overrides, and exact V4 predecessor identity. The frozen V2 source identity is copied
as authority; no source is regenerated or replaced.

The mandatory new sequence is:

```text
v5 candidate
-> GPT implementation review
-> v5 independent attestation
-> GPT attestation review
-> v5 preauthorization seal
-> GPT seal review
-> NEW v5 exactly-one-pass release
-> GPT release review
-> exactly-one frozen108 offline execution
```

Every detached object binds actual raw SHA-256 values and the V5 32/32 plus 21/21
conformance identities. Placeholder hashes and self-approval are prohibited.

The V4 release SHA-256
`22a45a4b80e346270a182e5924c90a254ea1bda9c854969ffe0dbae58f7bdc2e`
remains immutable and cannot authorize V5. A future V5 release must bind a V5-specific
release, claim name, staging prefix, and fresh absent output target, while retaining one
pass, zero retry, no resume/selective evaluation, and all API/network/manual/ranking/
selection prohibitions.

## 10. Failure and stop semantics

All usage compatibility failures occur before reference construction, claim, staging,
target, or evaluator execution. These conditions return `RAW_RESPONSE_INVALID`:

```text
usage-path extraction failure
raw usage not object
missing required field
int conversion failure
negative normalized value
token-sum invariant failure
recorded usage shape/type failure
normalized projection mismatch
```

```text
CLAIM_CREATED = NO
STAGING_CREATED = NO
TARGET_CREATED = NO
EVALUATOR_EXECUTION_COUNT = 0
RETRY = NO
RERUN = NO
REPAIR = NO
```

Successful prevalidation is not execution authorization. Real execution remains fail
closed until the complete independently reviewed V5 authority chain exists.

## 11. Implementation file impact

This planning stage creates none of the following. A later authorized implementation
stage may create a new sibling package equivalent to:

```text
aligned_evaluator_v5/
  run_generation_model_formal_comparison_aligned_evaluator_v5.py
  generation_model_formal_comparison_aligned_evaluator_contract_v5.md
  generation_model_formal_comparison_aligned_evaluator_finite_safety_policy_v5.json
  generation_model_formal_comparison_aligned_evaluator_conformance_cases_v5.jsonl
  generation_model_formal_comparison_aligned_evaluator_offline_entry_conformance_cases_v3.jsonl
  generation_model_formal_comparison_aligned_evaluator_diagnostic_reference_v1.json
  generation_model_formal_comparison_aligned_evaluator_package_binding_candidate_v5.json
  generation_model_formal_comparison_aligned_evaluator_implementation_report_v5.md
```

- Runner: private normalization helper, one call-site correction, OE20/OE21 fixture
  support, and required V5 constant/count/path/hash rebinding only.
- Contract: document projection and authority/failure boundary.
- Policy: identity/version change only; all semantic content equal.
- Core cases: raw-byte copy of V4 AE01–AE32.
- Offline cases: unchanged OE01–OE19 followed by OE20/OE21.
- Diagnostic reference: raw-byte copy of V4.
- Candidate: new immutable V5 bindings and V4 predecessor identity.
- Implementation report: only after bounded validation; no approval claim.

Detached reviews, attestation, seal, and release are later-stage artifacts and are not
authorized now.

## 12. Strict prohibitions

```text
NO implementation in this stage
NO V4 modification or patch
NO V2 source modification
NO V4 release modification, deletion, or reuse
NO candidate, attestation, seal, release, claim, staging, target, or derived output
NO frozen108 rerun or run_frozen108_offline_guarded
NO conformance execution in this stage
NO API, network, or new generation
NO FORMAL_TEST access
NO .env, key, token, secret, or base_url access/output
NO model-answer semantic analysis
NO manual scoring, aggregation, ranking, winner, or selection
NO ontology, detector, prompt, semantic gold, policy, or diagnostic expansion
```

## 13. Readiness decision

This plan reconstructs exact V2 writer compatibility, preserves strict required usage
validation and the semantic core, limits new coverage to OE20/OE21, and mandates a new
V5 authority chain.

```text
V2_USAGE_CONTRACT_RECONSTRUCTED = YES
V5_NORMALIZED_USAGE_VALIDATION_DEFINED = YES
REQUIRED_USAGE_FIELDS_PRESERVED = YES
INTEGER_CONVERSION_PRESERVED = YES
NONNEGATIVE_CHECK_PRESERVED = YES
TOKEN_SUM_CHECK_PRESERVED = YES
EXTRA_PROVIDER_FIELDS_NONAUTHORITATIVE = YES
SEMANTIC_CORE_CHANGE = NONE
POLICY_CHANGE = NONE
DIAGNOSTIC_REFERENCE_CHANGE = NONE
NEXT_READINESS = READY_FOR_GPT_V5_RAW_PREVALIDATION_COMPATIBILITY_PLAN_REVIEW_ONLY
```

This is plan-review readiness only, not implementation or execution readiness.
