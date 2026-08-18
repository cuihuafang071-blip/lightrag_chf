# Minimal Successor v1 Bounded Correction Report v1

## 1. Stage and authority boundary

```text
CURRENT_STAGE =
MINIMAL_SUCCESSOR_V1_BOUNDED_IMPLEMENTATION_CORRECTION
_AND_TARGETED_CONFORMANCE_ONLY

API_EXECUTION = DENIED
FORMAL_COMPARISON_EXECUTION = NOT_AUTHORIZED
AUTHORIZATION_DIGEST = UNSEALED_ZERO_DIGEST
MANUAL_SCORING = NOT_AUTHORIZED
MODEL_RANKING_SELECTION_OR_FREEZE = NOT_AUTHORIZED
```

This report covers the single bounded correction of the isolated successor v1. It does not reopen V7, alter the accepted architecture, authorize execution, or claim provider/scheduler/formal-runtime equivalence.

## 2. Modified and created files

Exactly four existing successor files were modified and this report was created. The historical offline report was preserved byte-exact.

| File | Status | Exact SHA-256 after correction |
|---|---|---|
| `generation_model_formal_comparison_minimal_successor_contract_v1.md` | modified | `8bdd2992b6424a0cd3c3d999b23de14a3b410220af753a0ce4026cbd62bfcb8d` |
| `generation_model_formal_comparison_minimal_successor_policy_v1.json` | modified | `c3ca0674b16bf84886fdf340efe3e85f1828ac9eb1164b3c9a44031884f59853` |
| `generation_model_formal_comparison_minimal_successor_conformance_cases_v1.jsonl` | modified | `3c229a419ec904e88b939d31a91f4c3d6185b4557bb2b9a4fcca6f5dd99ad53e` |
| `run_generation_model_formal_comparison_minimal_successor_v1.py` | modified | `397376d26c37b720f0052df312070a6f8414c40e37bc6e95b1c8d546bfeb24c5` |
| `generation_model_formal_comparison_minimal_successor_bounded_correction_report_v1.md` | created | excluded from package binding to avoid report self-reference |
| `generation_model_formal_comparison_minimal_successor_offline_conformance_report_v1.md` | preserved | `f050bd8f85341051b21bd31287c0289f6e2e6810da38678e15824a8d02b2dcff` |

No V7, V6, R2, or Stage2F file was modified.

## 3. Added or modified production functions

The bounded correction added or materially tightened:

- `contract_canonical_sha256`, `runner_canonical_review_sha256`, and `validate_package_binding` for versioned, recomputable package binding;
- `normalize_text` for whole-string NFKC plus isolated-mark rejection at every string position;
- `project_hidden_contract` and `hidden_row_from_spec` for independent mechanical R2/Stage2F projection and ordered-exact embedded-row comparison;
- `model_visible_payload` and `validate_model_visible_payload_equality` for complete frozen payload reconstruction and equality checks;
- `load_policy`, `_unicode_token_character`, `_literal_spans`, `signal_occurrences`, and `ambiguity_router` for closed boundary-exact ambiguity signals;
- `validate_generation_attempt_base`, `validate_generation_attempt_record`, `build_generation_attempt_record`, and `validate_record_chain` for a closed generation-record schema and hash chain;
- `offline_generation_attempt_base` and `future_formal_diagnostic` for shared-core verification without implementing a provider path;
- `run_conformance_case` and `run_offline_conformance` for direct production-function conformance and narrow result labels.

`evaluate`, `exact_block_matcher`, `aggregate`, and the authorization-negative entry remain on the production path. No test-only scorer, graph oracle, residual extractor, nearest-distance attachment, or open ontology was introduced.

## 4. Mechanical hidden projection evidence

The corrected projection independently reads the frozen R2 `QUESTION_BLUEPRINT` rows and Stage2F ledger/registry/locator records, verifies their frozen hashes, and mechanically reconstructs:

```text
expected_support_level
required_condition_codes
required_missing_edge_codes
required_caveat_codes
allowed_optional_caveat_codes
prohibited_or_incompatible_caveat_codes
expected_action_boundary
allowed claim/evidence/transaction IDs
binding contracts and source transactions
```

The projected 12 rows are ordered-exact compared with the embedded rows. Separate support, caveat, and action mutations returned `HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH`. The embedded row is not used as the projection result.

```text
FROZEN_INPUT_PROJECTION = PASS
HIDDEN_PROJECTION_MUTATION_TESTS = PASS
```

## 5. Model-visible payload equality evidence

The payload retains exactly three top-level keys:

```text
formal_evidence_transactions
output_schema
question_visible_input
```

For every frozen DEV question, the validator checked complete closed 12-field schema content, closed binding structure and enums, complete applicability conditions, formal claim/source/evidence/transaction IDs, and ordered `DIRECT_RESULT` plus `METHOD_BOUNDARY` evidence against frozen R2/Stage2F inputs.

```text
MODEL_VISIBLE_PAYLOAD_EQUALITY = PASS
```

## 6. Boundary false-positive evidence

Every risk literal now has an explicit closed boundary policy in policy JSON. The router uses regex-derived spans, excluded lexemes, and Unicode-token boundaries; it does not use ordinary `literal in unit` substring matching. The protected terms below produced no false ambiguity signal:

```text
响应
适应
相应
反应
并联
和平
饱和
```

Partial templates, multiple governors, coordination/contrast, overlap, unknown operations, and non-unique relation pairs still route only to `REVIEW_REQUIRED`. An independently verified exact BLOCK in another unit remains `BLOCK`.

```text
BOUNDARY_EXACTNESS_TESTS = PASS
```

## 7. Closed record-schema and hash-chain evidence

`GENERATION_ATTEMPT` now requires the complete frozen field set and rejects unknown fields. Types, hash formats, usage totals, indices, statuses, previous hash, and record hash are validated. Targeted cases independently verified rejection of a missing field, an unknown field, and a wrong field type. A two-record chain built by the shared builder validated successfully.

```text
GENERATION_RECORD_SCHEMA_TESTS = PASS
SHARED_RECORD_BUILDER = PASS
```

## 8. Unicode isolated-mark evidence

Whole-string validation now tracks a valid letter/number base within the current attached token. Space or punctuation resets that base. Isolated `M*` marks after both a space and punctuation were rejected as `MODEL_OUTPUT_UNICODE_INVALID`.

```text
UNICODE_ISOLATED_MARK_TESTS = PASS
```

## 9. Package material binding

```text
PACKAGE_BINDING_VERSION = MINIMAL_SUCCESSOR_V1_BOUNDED_CORRECTION_BINDING_V1
CONTRACT_CANONICAL_SHA256 = bfd5eafa3655d052f9b97d4e4e5b1a99ff88dc0d1ff8ee46c956417582ecb07b
RUNNER_CANONICAL_REVIEW_SHA256 = ec7d1d14ae21e0ddf4b19abed4848b9ce797c0ecb0d5a989353c2f6e03fa9931
POLICY_EXACT_SHA256 = c3ca0674b16bf84886fdf340efe3e85f1828ac9eb1164b3c9a44031884f59853
CONFORMANCE_CASES_EXACT_SHA256 = 3c229a419ec904e88b939d31a91f4c3d6185b4557bb2b9a4fcca6f5dd99ad53e
EXACT_CONFORMANCE_ROWS = 36
```

Policy and cases use SHA-256 of exact raw bytes. Contract canonicalization replaces only the four binding-line hashes with 64 ASCII zeroes before UTF-8 SHA-256. Runner canonical review hashing replaces only the four values in `EXPECTED_PACKAGE_BINDING` with 64 ASCII zeroes before UTF-8 SHA-256. This avoids circular self-hashing. Independent byte mutation cases for policy and cases were rejected as `PACKAGE_MATERIAL_BINDING_MISMATCH`.

```text
PACKAGE_HASH_BINDING = PASS
```

## 10. Targeted conformance result

The oracle contains exactly 36 independently frozen rows. Each row includes complete input, expected hard-gate vector, expected disposition, expected reason, and expected marker. Expected values are not generated by the scorer or the run result.

```text
EXACT_CONFORMANCE_ROWS = 36
CONFORMANCE_PASS = 36/36
PYTHON_AST = PASS
JSON_JSONL_PARSE = PASS
AUTHORIZATION_NEGATIVE_TESTS = PASS
```

The path-equivalence claim is intentionally limited to what was actually checked:

```text
SHARED_CORE_FUNCTION_IDENTITY = PASS
SHARED_EVALUATOR_RESULT_OBJECT = PASS
SHARED_RECORD_BUILDER = PASS
```

No provider, scheduler, environment, output transport, network, or full formal-runtime equivalence is claimed.

## 11. Authorization and external-action counters

The normal entry failed closed before environment, output, provider, or network work with `AUTHORIZATION_DIGEST_UNSEALED`.

```text
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
AUTHORIZATION_DIGEST_SEALED = 0
MANUAL_SCORING_PERFORMED = 0
```

## 12. Protected gains

The correction preserves the frozen R2/Stage2F materials, 12 DEV questions, 3 candidate models, 3 repeats, 108-call ceiling, formal ID/binding rules, hidden projection, Unicode/resource limits, authorization mechanism, record/hash-chain, retry=0, and regeneration=0. It does not modify V7/V6, create V8, reopen architecture, add an occurrence graph or open ontology, create authorization, execute formal comparison, or score/rank/freeze models.

## 13. Readiness

```text
NEXT_READINESS =
READY_FOR_GPT_MINIMAL_SUCCESSOR_V1_BOUNDED_CORRECTION_REVIEW_ONLY
```

This readiness authorizes review only. It does not authorize another correction round, digest sealing, manual scoring, API execution, or the 108-call formal comparison.

