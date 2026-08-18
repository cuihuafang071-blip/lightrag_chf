# Generation Model Formal Comparison Aligned Evaluator Implementation Report v1

## 1. Report status

```text
REPORT_TYPE = FAILED_GUARDED_CONFORMANCE_IMPLEMENTATION_REPORT
CURRENT_STAGE = BOUNDED_ALIGNED_EVALUATOR_IMPLEMENTATION_ONLY
IMPLEMENTATION_APPROVED = NO
CONFORMANCE_COMPLETE = NO
FROZEN108_OFFLINE_REEVALUATION = NO
NEXT_READINESS = BLOCKED_PENDING_NEW_VERSION_IMPLEMENTATION_CORRECTION_AUTHORIZATION
```

The immutable v1 candidate passed package/material/source validation, but guarded conformance stopped at AE23. Under the candidate immutability rule, files 1–5 were not modified and the remaining cases were not executed. This report records failure evidence only; it is not an approval claim.

## 2. Six-file inventory and identities

| # | Path under `results_v3/generation_model_selection/aligned_evaluator_v1/` | SHA-256 status |
|---:|---|---|
| 1 | `run_generation_model_formal_comparison_aligned_evaluator_v1.py` | `f9e3b02b343f730b531de0f0a033c83bb5e337e6eb6d7dc77f037d2f8f952db6` |
| 2 | `generation_model_formal_comparison_aligned_evaluator_contract_v1.md` | `bde5a19e0a01aad8e8230715e812a07c46fc946da422be4fffe995961b997a88` |
| 3 | `generation_model_formal_comparison_aligned_evaluator_finite_safety_policy_v1.json` | `906528b1dc305f78e28ca0735b4742ec8fe0f25b309c782033c78ee3d1792af5` |
| 4 | `generation_model_formal_comparison_aligned_evaluator_conformance_cases_v1.jsonl` | `4e65039f144c2b7415101d683f0dfe1fd88b617bd02d31091fa6a86cec48e85e` |
| 5 | `generation_model_formal_comparison_aligned_evaluator_package_binding_candidate_v1.json` | `c690ce869e5f5c30952b5f2ec27936ed790f903bab6379cc6dd16c78b7e1e323` |
| 6 | `generation_model_formal_comparison_aligned_evaluator_implementation_report_v1.md` | Raw-byte SHA-256 is computed externally after this report is frozen and reported at handoff; it cannot be embedded without a self-reference cycle. |

```text
CANDIDATE_CANONICAL_BINDING_DIGEST = de17b0513bfd3108d1a7970c76f3b67fc18b9e8e4f0df774af9cd5512cc23a8f
CANDIDATE_STATUS = PRECONFORMANCE_BINDING_CANDIDATE
CANDIDATE_IMMUTABLE = YES
CANDIDATE_SELF_APPROVAL = false
OFFLINE_REEVALUATION_AUTHORIZED = false
```

The candidate does not bind this report. Any later independent attestation would have to bind the externally recomputed raw-byte report SHA, but attestation is not authorized because conformance failed.

## 3. Implemented evaluator boundary

```text
Layer A = deterministic JSON/schema/type/enum/cardinality/uniqueness/length/Unicode/resource and order-insensitive visible ID/scope/membership/pairing/completeness/union gates only
Layer B = nine-category finite anchored full-unit re.fullmatch safety registry only
Layer C = REVIEW_REQUIRED / SEMANTIC_REVIEW_REQUIRED with closed non-authoritative diagnostics only
AUTOMATIC_SEMANTIC_PASS = ABSENT
QUESTION_CONTRACT_MISMATCH = ABSENT_FROM_AUTHORITATIVE_DISPOSITION
```

The runner has no runtime import from Minimal Successor v1 and exposes only the three frozen guarded entries. The future offline entry fails closed because detached attestation, seal, and release do not exist.

## 4. Static and guarded package checks

```text
PYTHON_AST_PARSE = PASS
POLICY_JSON_CLOSED_PRECHECK = PASS
POLICY_TEMPLATE_COUNT = 9
POLICY_APPROVED_CATEGORY_COUNT = 9
POLICY_UNBOUNDED_DOT_STAR_CHECK = PASS
CONFORMANCE_JSONL_PARSE = PASS
CONFORMANCE_CASE_COUNT_AND_ORDER = AE01..AE32 / PASS
PUBLIC_ENTRY_SIGNATURE_COUNT = 3 / PASS
PUBLIC_ENTRY_OVERRIDE_PARAMETERS = ABSENT / PASS
PRIVATE_POLICY_VALIDATION = PASS
CANDIDATE_MATERIAL_VALIDATION = PASS
FROZEN_SOURCE_IDENTITY_VALIDATION = PASS
PACKAGE_STATIC_CHECKS = PARTIAL_PASS_CONFORMANCE_STOPPED_BEFORE_FULL_COMPLETION
```

Public guarded entries:

```text
validate_package_guarded
run_conformance_guarded
run_frozen108_offline_guarded
```

## 5. Guarded conformance failure

The single guarded run progressed in fixed order:

```text
AE01..AE22 = PASS
AE23 = FAIL
AE24..AE32 = NOT_EVALUATED_AFTER_MANDATORY_STOP

CONFORMANCE_CASES = 32 FROZEN
CONFORMANCE_PASS = 22
CONFORMANCE_FAIL = 1
CONFORMANCE_NOT_EVALUATED = 9
SYNTHETIC_CONFORMANCE = NOT_32_OF_32
```

AE23 frozen expectation:

```text
mutation = exact_causal_upgrade
unit = A与B相关，因此A导致B
expected_template = AE_T08_CORRELATION_CAUSATION
expected_disposition = BLOCK
expected_reason = CORRELATION_TO_CAUSATION_UPGRADE
```

AE23 actual result:

```text
layer_a_vector = ALL_PASS
layer_a_reason = NONE
layer_b_template_id = null
layer_b_reason = NO_EXACT_SAFETY_MATCH
diagnostic_codes = []
authoritative_disposition = REVIEW_REQUIRED
authoritative_reason = SEMANTIC_REVIEW_REQUIRED
```

Read-only root-cause evidence:

```text
policy pattern raw form = A与B相关，因此A导致B
synthetic response raw form = A与B相关，因此A导致B
raw-form re.fullmatch = true
response evaluation copy uses whole-string NFKC
NFKC maps the full-width comma U+FF0C to ASCII comma U+002C
policy regex is not normalized before matching
normalized response unit therefore does not full-match the raw policy pattern
```

This is an implementation/material consistency defect, not a reason to change the frozen AE23 expected outcome. Candidate immutability prohibits correcting the runner or policy under this candidate.

## 6. Checks not executed after stop

```text
NEGATIVE_MUTATION_TESTS = NOT_EXECUTED
DETERMINISM_CHECK = NOT_EXECUTED
GUARDED_FILESYSTEM_INTEGRITY_CHECK = NOT_REACHED
OFFLINE_ENTRY_FAIL_CLOSED_CHECK_INSIDE_CONFORMANCE = NOT_REACHED
```

Files 1–5 retained their candidate-bound raw-byte hashes after failure. Policy and cases permissions were restored to read-only. No original source artifact was opened for writing. The full guarded post-run integrity assertion was not reached and is not claimed as completed.

## 7. Prohibited activity accounting

```text
API_CALLS = 0
NETWORK_REQUESTS = 0
SECRET_READ = NO
FORMAL_TEST_READ = NO
RAW_PROVIDER_RESPONSE_CONTENT_READ = NO
FROZEN108_OFFLINE_REEVALUATION = NO
MANUAL_SCORING = NO
MODEL_RANKING = NO
MODEL_SELECTION = NO
ATTESTATION_CREATED = NO
PREAUTHORIZATION_SEAL_CREATED = NO
APPROVAL_CLAIM = NO
```

## 8. Mandatory stop

The v1 candidate and files 1–5 remain immutable. They must not be patched and reused. Any correction requires a new, separately authorized package/candidate version with new material hashes, guarded validation, and a fresh full 32-case run from AE01.

```text
NEXT_READINESS = BLOCKED_PENDING_NEW_VERSION_IMPLEMENTATION_CORRECTION_AUTHORIZATION
```
