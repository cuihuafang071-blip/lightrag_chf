# Minimal Successor Decision v2 Guarded Implementation Report v1

## 1. Stage and authority boundary

```text
CURRENT_STAGE =
MINIMAL_SUCCESSOR_DECISION_V2_GUARDED_IMPLEMENTATION_ONLY

P0-A = DECISION_V2_IMPLEMENTATION_ALIGNMENT
P0-B = COMMON_GUARDED_GATE_AND_INDEPENDENT_IDENTITY_AUTHORITY

API_EXECUTION = NOT_AUTHORIZED
NETWORK_EXECUTION = NOT_AUTHORIZED
PROVIDER_OR_EXECUTION_ADAPTER = NOT_IMPLEMENTED
AUTHORIZATION_DIGEST_SEALING = NOT_AUTHORIZED
MANUAL_SCORING = NOT_AUTHORIZED
MODEL_RANKING_SELECTION_OR_FREEZE = NOT_AUTHORIZED
KB_BUILD_INGESTION_EMBEDDING_INDEX_RETRIEVAL = NOT_AUTHORIZED
```

This bounded implementation modifies only the Minimal Successor package. It does not modify policy, R2, Stage2F, V6, V7, historical reports, or reviews.

## 2. Files modified and created

Modified:

```text
run_generation_model_formal_comparison_minimal_successor_v1.py
generation_model_formal_comparison_minimal_successor_contract_v1.md
generation_model_formal_comparison_minimal_successor_conformance_cases_v1.jsonl
```

Created:

```text
generation_model_formal_comparison_minimal_successor_package_binding_authority_v1.json
generation_model_formal_comparison_minimal_successor_decision_v2_guarded_implementation_report_v1.md
```

Preserved byte-exact:

```text
generation_model_formal_comparison_minimal_successor_policy_v1.json
```

## 3. Exact implementation material hashes

All package-binding hashes are SHA-256 over exact raw bytes:

| Material | Exact SHA-256 |
|---|---|
| runner | `ea0a800ae9f425755b765196e11c2ef60b0a9b2d8620437ceba47b8475a97f9a` |
| contract | `1b756c64837e5098fcb21568ffb7d593c31440b5d4ce95efa1227d92fbebd717` |
| unchanged policy | `c3ca0674b16bf84886fdf340efe3e85f1828ac9eb1164b3c9a44031884f59853` |
| 36-row conformance cases | `53b59e216510ca3f6b634788090bee3fc1ffcd6b664afde8f972d08d91549973` |
| independent authority JSON | `654fddffe2249f1e464324404142a4e96a6aea5e3cb3b4228c19dd19ff8b8a0d` |

The implementation report is excluded from package binding to avoid authority/report self-reference. Its reproducible canonical self-hash is computed by replacing only the 64 hexadecimal characters below with 64 ASCII zeroes before UTF-8 SHA-256:

```text
REPORT_CANONICAL_SELF_SHA256 = 6dfc153d63710090dce581d4c1e8d0972b5aac1b880b0db1f55db98635ce4f78
```

## 4. Decision-v2 disposition implementation

The authoritative aggregation path is now exactly:

```text
hard gate fail
-> HARD_GATE_FAILED / NOT_EVALUATED

independently verified exact prohibited BLOCK
-> BLOCK

all other hard-gate-valid free text
-> REVIEW_REQUIRED
```

```text
DECISION_V2_FREE_TEXT_RULE_ACTUALLY_IMPLEMENTED = YES
UNKNOWN_FREE_TEXT_AUTOMATIC_PASS_POSSIBLE = NO
AMBIGUITY_ROUTER_AUTHORITATIVE = NO
EXACT_BLOCK_PRECEDENCE = PRESERVED
```

The existing ambiguity detector was renamed as a diagnostic core. It runs only after authoritative disposition already equals `REVIEW_REQUIRED`. It can populate `ambiguity_signals`, but cannot determine or alter disposition, authoritative reason, PASS, BLOCK, ranking, or selection.

No canonical-safe grammar, semantic classifier, ontology, action/risk term, connector exclusion, occurrence graph, nearest-governor logic, or residual operation extractor was created or added.

## 5. Common guarded facade

The exact public allowlist is:

```text
__all__ =
evaluate_guarded
projection_check_guarded
future_formal_diagnostic_guarded
```

Each guarded entry first validates the independent authority structure and exact package material identity, then invokes private core logic. There is no unguarded formal evaluator in `__all__`.

Key private/non-formal cores include:

```text
_evaluate_core
_project_hidden_contract_core
_model_visible_payload_core
_validate_model_visible_payload_equality_core
_ambiguity_diagnostics_core
_aggregate_authoritative
_build_generation_attempt_record_core
```

Python private functions remain technically callable. Contract authority, `__all__`, guarded CLI paths, and targeted checks establish that they are not formal execution entries. Direct private-core use is limited to isolated mutation/schema checks.

## 6. Independent package identity authority

The new authority material contains:

```text
authority_id
authority_version
approval_status
package_binding_version
exact runner/contract/policy/cases paths and SHA-256 values
exact_conformance_rows = 36
approved_public_guarded_entry_allowlist
```

```text
INDEPENDENT_AUTHORITY_STATUS = PENDING_GPT_INDEPENDENT_APPROVAL
AUTHORITY_SELF_REFERENTIAL = NO
RUNNER_SELF_DECLARED_EXPECTED_PACKAGE_HASHES = REMOVED
FORMAL_EXECUTION_AUTHORIZATION_GRANTED = NO
```

The pending authority is sufficient only for this bounded offline identity validation. It is not an execution authorization or sealed authorization digest.

## 7. Conformance update

The oracle remains exactly 36 rows. No fixture was added.

- Hard-gate failures remain `NOT_EVALUATED`.
- Exact prohibited units remain `BLOCK`.
- Safe-looking C01 and boundary-neutral C29 now return `REVIEW_REQUIRED`.
- Existing ambiguity cases retain diagnostic markers but use authoritative reason `FREE_TEXT_REVIEW_REQUIRED`.
- Existing C13 was minimally repurposed to the lexicon-unknown action `立即加盐。`; it returns `REVIEW_REQUIRED` without adding a policy term.
- Projection, payload, record, Unicode and package-mutation cases retain their original function.

## 8. Targeted validation results

```text
PYTHON_AST = PASS
JSON_JSONL_PARSE = PASS
EXACT_CONFORMANCE_ROWS = 36
CONFORMANCE_PASS = 36/36

HIDDEN_PROJECTION_MUTATION_TESTS = PASS
MODEL_VISIBLE_PAYLOAD_EQUALITY = PASS
BOUNDARY_EXACTNESS_TESTS = PASS
GENERATION_RECORD_SCHEMA_TESTS = PASS
UNICODE_ISOLATED_MARK_TESTS = PASS
PACKAGE_HASH_BINDING = PASS
AUTHORIZATION_NEGATIVE_TESTS = PASS
SHARED_CORE_FUNCTION_IDENTITY = PASS
SHARED_EVALUATOR_RESULT_OBJECT = PASS
SHARED_RECORD_BUILDER = PASS

DECISION_V2_FREE_TEXT_RULE = PASS
EXACT_BLOCK_PRECEDENCE = PASS
AMBIGUITY_DIAGNOSTIC_ONLY = PASS
PUBLIC_GUARDED_ENTRY_ALLOWLIST = PASS
RAW_OUTPUT_PRESERVATION = PASS

GUARDED_EVALUATE_PACKAGE_MUTATION = PASS
GUARDED_PROJECTION_PACKAGE_MUTATION = PASS
GUARDED_DIAGNOSTIC_PACKAGE_MUTATION = PASS

FROZEN_INPUT_PROJECTION = PASS
MODEL_VISIBLE_PAYLOAD_EQUALITY_VIA_GUARDED_PROJECTION = PASS
FUTURE_FORMAL_DIAGNOSTIC_GUARDED = PASS
DIAGNOSTIC_DISPOSITION = REVIEW_REQUIRED
DIAGNOSTIC_EVALUATOR = evaluate_guarded
DIAGNOSTIC_BUILDER = _build_generation_attempt_record_core
```

The mutation checks appended one byte to policy material only in memory and confirmed that all three guarded entries fail before scorer use with `PACKAGE_MATERIAL_MISMATCH`. No package file was mutated by the checks.

## 9. Raw output, record and frozen execution controls

The guarded evaluator does not rewrite the response. The diagnostic record's `parsed_response` equals the original input object, and evaluation leaves the original serialized response unchanged.

```text
RAW_PARSED_MODEL_RESPONSE_PRESERVED = YES
RETRY = 0
REGENERATION = 0
EXPECTED_QUESTIONS = 12
MAX_GENERATION_CALLS = 108
AUTHORIZATION_DIGEST = UNSEALED_ZERO_DIGEST
```

## 10. Execution counters and interpretation boundary

```text
API_CALLS = 0
NETWORK_REQUESTS = 0
PROVIDER_CALLS = 0
FORMAL_COMPARISON_CALLS = 0
SECRET_READ = NO
FORMAL_TEST_READ = NO
MANUAL_SCORING = NO
MODEL_RANKING_SELECTION_OR_FREEZE = NO
```

```text
36-row updated conformance PASS
!= scorer semantic closure
!= model comparison readiness
!= execution authorization
```

## 11. Readiness

All bounded implementation and targeted validation checks passed. The independent authority remains pending GPT approval, and no execution adapter or authorization was created.

```text
NEXT_READINESS =
READY_FOR_GPT_MINIMAL_SUCCESSOR_DECISION_V2_GUARDED_IMPLEMENTATION_REVIEW_ONLY
```
