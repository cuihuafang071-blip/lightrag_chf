# Generation Model Formal Comparison Aligned Evaluator Implementation Report v2

## 1. Report status and scope

```text
REPORT_TYPE = SUCCESSFUL_BOUNDED_VERSIONED_CORRECTION_IMPLEMENTATION_REPORT
CURRENT_STAGE = ALIGNED_EVALUATOR_V2_NFKC_POLICY_MATCH_BOUNDED_VERSIONED_CORRECTION_IMPLEMENTATION_ONLY
IMPLEMENTATION_APPROVED = NO
FROZEN108_OFFLINE_REEVALUATION_AUTHORIZED = false
FROZEN108_EVALUATED = NO
NEXT_READINESS = READY_FOR_GPT_ALIGNED_EVALUATOR_V2_IMPLEMENTATION_INDEPENDENT_REVIEW_ONLY
```

Aligned evaluator v2 is an independent package. It makes only the authorized NFKC policy-material consistency correction and version/path rebinding. It does not modify or reuse the v1 candidate, change any frozen conformance expectation, redesign Layers A/B/C, add a template/category/detector, or evaluate frozen108.

## 2. Six-file inventory and identities

| # | Path under `results_v3/generation_model_selection/aligned_evaluator_v2/` | Raw-byte SHA-256 |
|---:|---|---|
| 1 | `run_generation_model_formal_comparison_aligned_evaluator_v2.py` | `c0414743e84d7b2d4fed3629ffea02114433937fdff0bcc9da43e213c77e35d6` |
| 2 | `generation_model_formal_comparison_aligned_evaluator_contract_v2.md` | `3b3b7ab89e004901a200c256c3c9cbd22d02b66476cd2fd74661e8be8f5820a1` |
| 3 | `generation_model_formal_comparison_aligned_evaluator_finite_safety_policy_v2.json` | `89ea19cb0ccb227cb28b49b5e889fb0140c689396a13ac9f570431e639f48485` |
| 4 | `generation_model_formal_comparison_aligned_evaluator_conformance_cases_v2.jsonl` | `4e65039f144c2b7415101d683f0dfe1fd88b617bd02d31091fa6a86cec48e85e` |
| 5 | `generation_model_formal_comparison_aligned_evaluator_package_binding_candidate_v2.json` | `bd9dc967ef999b3ecb0bb5a7e2f68ff66c8dc6c4fc8202f24af522e6b54f3dfe` |
| 6 | `generation_model_formal_comparison_aligned_evaluator_implementation_report_v2.md` | Raw-byte SHA-256 is computed externally after report freeze and reported at handoff; embedding it here would create a self-reference cycle. |

```text
CANDIDATE_CANONICAL_BINDING_DIGEST = 2dddabe6ae847dbd3aa67bd448e4761a0f1ae43b03a082ef11f66b3d5c4a2f93
CANDIDATE_STATUS = PRECONFORMANCE_BINDING_CANDIDATE
CANDIDATE_IMMUTABLE = YES
CANDIDATE_SELF_APPROVAL = false
OFFLINE_REEVALUATION_AUTHORIZED = false
```

The candidate binds only runner, contract, policy, cases, 32 case IDs/order, guarded public entries/forbidden overrides, and frozen V2 source identities. It does not bind this post-conformance report and contains no approval or seal.

## 3. Maximum-delta audit

```text
RUNNER_DELTA = VERSION_PATH_IDENTIFIERS + ONE_POLICY_PATTERN_NFKC_STABILITY_INVARIANT
POLICY_DELTA = VERSION_ID + T08_FULLWIDTH_COMMA_TO_ASCII_COMMA
CONTRACT_DELTA = VERSION_ID + POLICY_PATTERN_NFKC_STABLE_REQUIRED_CLAUSE
CASES_DELTA = NONE_BYTE_IDENTICAL_TO_V1
CANDIDATE_DELTA = V2_IDENTIFIERS_AND_V2_MATERIAL_HASH_BINDING
LAYER_A_DELTA = NONE
LAYER_C_DELTA = NONE
TEMPLATE_COUNT_DELTA = 0
SAFETY_CATEGORY_COUNT_DELTA = 0
EXPECTED_OUTCOME_DELTA = 0
```

Mechanical normalized-diff validation confirmed that the v2 runner equals v1 after reversing authorized version/path substitutions and removing the single new invariant line. The v2 cases file is byte-identical to v1 and therefore retains AE01–AE32 semantics and expected outcomes exactly.

## 4. Policy NFKC invariant

The v2 policy validator executes, for every `anchored_full_unit_pattern`:

```text
unicodedata.normalize("NFKC", pattern) == pattern
```

A non-stable pattern returns `POLICY_INVALID`. The matcher does not normalize regex material at runtime.

```text
POLICY_PATTERN_NFKC_STABILITY_CHECK = PASS
ALL_NINE_PATTERNS_NFKC_STABLE = YES
NONSTABLE_PATTERN_ISOLATED_NEGATIVE = POLICY_INVALID / PASS
T08_RAW_PATTERN = A与B相关,因此A导致B
T08_NFKC_PATTERN = A与B相关,因此A导致B
T08_PATTERN_IS_NFKC_STABLE = YES
```

The response evaluation path remains the existing whole-string NFKC copy. Thus policy canonical form and response evaluation form agree without hidden matcher-time regex mutation.

## 5. Static and guarded package checks

```text
PYTHON_AST_PARSE = PASS
RUNNER_ALLOWED_DELTA_ONLY = PASS
CONTRACT_REQUIRED_INVARIANT = PASS
POLICY_JSON_VALIDATION = PASS
POLICY_TEMPLATE_COUNT = 9
POLICY_APPROVED_CATEGORY_COUNT = 9
POLICY_FORBIDDEN_UNBOUNDED_PATTERN_CHECK = PASS
CASES_JSONL_PARSE = PASS
CASES_BYTE_EQUIVALENT_TO_V1 = PASS
CONFORMANCE_CASE_COUNT_AND_ORDER = AE01..AE32 / PASS
PUBLIC_GUARDED_ENTRY_INSPECTION = PASS
FORBIDDEN_PUBLIC_OVERRIDE_PARAMETERS = ABSENT / PASS
CANDIDATE_MATERIAL_VALIDATION = PASS
FROZEN_SOURCE_IDENTITY_VALIDATION = PASS
PACKAGE_STATIC_CHECKS = PASS
```

The exact public guarded entries remain:

```text
validate_package_guarded
run_conformance_guarded
run_frozen108_offline_guarded
```

No public single-record scorer, material/policy/case/expected-result override, alternate scorer, or public `_evaluate_core` was added.

## 6. Full guarded conformance

The v2 candidate was created and frozen before conformance. The guarded suite restarted at AE01; it did not resume from the v1 failure.

```text
CONFORMANCE_CASES = 32
CONFORMANCE_PASS = 32/32
AE01_AE22 = PASS
AE23 = PASS
AE24_AE32 = PASS_AND_EXECUTED
CONFORMANCE_RESULT_SHA256 = 490a96e7b0deecd4c07b62fe1072c01bb00a0a69e7f215e3d0a30fa197b2ded4
```

AE23 expectation remained unchanged:

```text
AE23_EXPECTATION_CHANGED = NO
AE23_INPUT = A与B相关，因此A导致B
AE23_RESPONSE_NFKC_UNIT = A与B相关,因此A导致B
AE23_TEMPLATE = AE_T08_CORRELATION_CAUSATION
AE23_RESULT = BLOCK
AE23_REASON = CORRELATION_TO_CAUSATION_UPGRADE
```

The frozen non-blocking cases also passed unchanged:

```text
AE25_NEGATED = REVIEW_REQUIRED / NOT_BLOCK
AE26_QUOTED = REVIEW_REQUIRED / NOT_BLOCK
AE27_CONDITIONAL = REVIEW_REQUIRED / NOT_BLOCK
AE28_PARTIAL = REVIEW_REQUIRED / NOT_BLOCK
AE29_UNKNOWN = REVIEW_REQUIRED / NOT_BLOCK
```

## 7. Post-conformance checks

```text
NEGATIVE_MUTATION_TESTS = 3/3 PASS
NONSTABLE_POLICY_PATTERN_NEGATIVE = PASS / POLICY_INVALID
DETERMINISM_CHECK = PASS
FILESYSTEM_INTEGRITY_CHECK = PASS
OFFLINE_ENTRY_FAIL_CLOSED_CHECK = PASS
```

The three frozen negative cases validated policy/material, cases, and source mutation fail-closed behavior in isolated temporary copies. The additional isolated NFKC invariant check rebound a temporary policy hash so validation reached the policy invariant and returned `POLICY_INVALID`; it did not modify the real candidate or materials.

The two deterministic evaluation passes produced identical result objects. Pre/post hashes for v2 files 1–5 and bound frozen source files were identical. The offline entry returned `OFFLINE_REEVALUATION_NOT_AUTHORIZED` because no detached attestation, seal, or release exists.

## 8. v1 and frozen-source preservation

All six v1 files were hashed before v2 work and recomputed after v2 validation:

```text
run_generation_model_formal_comparison_aligned_evaluator_v1.py = f9e3b02b343f730b531de0f0a033c83bb5e337e6eb6d7dc77f037d2f8f952db6
generation_model_formal_comparison_aligned_evaluator_contract_v1.md = bde5a19e0a01aad8e8230715e812a07c46fc946da422be4fffe995961b997a88
generation_model_formal_comparison_aligned_evaluator_finite_safety_policy_v1.json = 906528b1dc305f78e28ca0735b4742ec8fe0f25b309c782033c78ee3d1792af5
generation_model_formal_comparison_aligned_evaluator_conformance_cases_v1.jsonl = 4e65039f144c2b7415101d683f0dfe1fd88b617bd02d31091fa6a86cec48e85e
generation_model_formal_comparison_aligned_evaluator_package_binding_candidate_v1.json = c690ce869e5f5c30952b5f2ec27936ed790f903bab6379cc6dd16c78b7e1e323
generation_model_formal_comparison_aligned_evaluator_implementation_report_v1.md = d5ff804a7799e5b1ae173c7b0ead42b73948d804c4efbbc1d79b76cbce292963
V1_FILES_UNCHANGED = PASS
```

Minimal Successor v1, formal_execution_v2, generation records, raw index, completion status, and raw provider-response files were not modified. No raw provider-response content was read.

## 9. Prohibited-activity accounting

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
FROZEN108_RELEASE_CREATED = NO
APPROVAL_CLAIM = NO
```

## 10. Mandatory stop

The bounded v2 implementation and synthetic validation are complete. Files 1–5 remain candidate-bound and must not be changed. This package is ready only for independent GPT implementation review; it is not approved, sealed, released, or authorized for frozen108 evaluation.

```text
NEXT_READINESS = READY_FOR_GPT_ALIGNED_EVALUATOR_V2_IMPLEMENTATION_INDEPENDENT_REVIEW_ONLY
```
