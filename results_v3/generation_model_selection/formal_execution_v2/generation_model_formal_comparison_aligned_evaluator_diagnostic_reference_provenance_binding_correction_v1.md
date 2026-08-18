# Generation Model Formal Comparison — Aligned Evaluator Diagnostic Reference Provenance Binding Correction v1

## 1. Stage and correction boundary

```text
CURRENT_STAGE = ALIGNED_EVALUATOR_DIAGNOSTIC_REFERENCE_PROVENANCE_BINDING_CORRECTION_ONLY
DOCUMENT_ID = GENERATION_MODEL_FORMAL_COMPARISON_ALIGNED_EVALUATOR_DIAGNOSTIC_REFERENCE_PROVENANCE_BINDING_CORRECTION_V1
DOCUMENT_VERSION = 1
IMPLEMENTATION_AUTHORIZED = NO
FROZEN108_OFFLINE_REEVALUATION_AUTHORIZED = NO
```

This document corrects only the diagnostic-reference provenance boundary in section 11 of `generation_model_formal_comparison_aligned_evaluator_offline_guarded_entry_completion_plan_v1.md`. It does not change the accepted Layer A, Layer B, or Layer C architecture; aligned_evaluator_v2; its 32/32 core conformance result; any Minimal Successor material; any formal-execution material; or any frozen 108-run byte.

The correction follows one minimum rule:

```text
TRUSTWORTHY_HASH_BOUND_SOURCE + CLOSED_PREDEFINED_PROJECTION -> MAY_RETAIN_AS_LAYER_C_DIAGNOSTIC_REFERENCE
NO_TRUSTWORTHY_FROZEN_PROVENANCE -> OMIT_DIAGNOSTIC_REFERENCE_FIELD
```

Omission is preferred to inventing a semantic gold. A retained reference remains non-authoritative and cannot change `REVIEW_REQUIRED`.

## 2. Provenance inventory

### 2.1 Exact source identities

| Source | Raw-byte SHA-256 | Source status relevant to this correction |
|---|---|---|
| `results_v3/r2_formal_experiment_scope/r2_formal_experiment_evidence_and_question_blueprint_v1.tsv` | `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5` | Exact bytes are hash-bound by the V2 execution inputs. The 12 selected rows are `QUESTION_BLUEPRINT / DEV / PRIMARY_BALANCED`; their embedded `freeze_status` is, without reinterpretation, `CORRECTED_CANDIDATE_NOT_YET_FROZEN`. |
| `results_v3/stage2f_formal_evidence_admission/stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv` | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` | Exact bytes are hash-bound; every retained relationship must resolve to one `transaction_status=COMPLETE_ADMITTED` row. |
| `results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_evidence_support_registry_v1.tsv` | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` | Exact bytes are hash-bound; every retained evidence ID must resolve to one `admission_status=ADMITTED` row with the required support role. |
| `results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/stage2f_d_successor_locator_association_map_v2.tsv` | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | Exact bytes are hash-bound; every retained evidence row must resolve to one `LOCATED / DIRECTLY_LOCATED` locator association. |

The embedded R2 row status is recorded because a byte hash is an identity binding, not a retroactive approval of the row's own status label. Future authority must bind the exact bytes and this correction's projection contract; it must not rewrite `CORRECTED_CANDIDATE_NOT_YET_FROZEN` as an independently approved source status.

### 2.2 Required field inventory

| REFERENCE_FIELD | SOURCE_TYPE | EXACT_SOURCE_PATH | RAW_SHA256 | SOURCE_STATUS | PROJECTION_RULE | UNIQUELY_REPRODUCIBLE | AUTHORIZED_FOR_DIAGNOSTIC_ONLY |
|---|---|---|---|---|---|---|---|
| `binding_directness` | `NO_TRUSTWORTHY_FROZEN_PROVENANCE` | None. Rejected candidates are enumerated in section 3. | N/A | No independently approved, source-derived public-enum mapping exists. | None; field is omitted. | NO | NO — OMITTED |
| `aggregate_directness` | `NO_TRUSTWORTHY_FROZEN_PROVENANCE` | None. Its only available input is the rejected binding-directness map. | N/A | No independently sourced binding labels; aggregate cannot be rebuilt. | None; field is omitted. | NO | NO — OMITTED |
| `support_level` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | R2 TSV; ledger, registry, and locator TSVs are identity/relationship validators. | R2 `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5`; ledger `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3`; registry `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf`; locator `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | Hash-bound source bytes; R2 embedded row status remains `CORRECTED_CANDIDATE_NOT_YET_FROZEN`. | Exact eight-row table in section 4. | YES | YES |
| `condition_codes` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | Same four paths. | R2 `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5`; ledger `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3`; registry `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf`; locator `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | Same as above. | Exact closed archetype table in section 5. | YES | YES |
| `missing_edge_codes` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | Same four paths. | R2 `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5`; ledger `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3`; registry `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf`; locator `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | Same as above. | Exact token projection in section 6. | YES | YES |
| `required_caveat_codes` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | Same four paths. | R2 `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5`; ledger `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3`; registry `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf`; locator `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | Same as above. | Exact ordered concatenation in section 7. | YES | YES |
| `action_boundary` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | Same four paths. | R2 `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5`; ledger `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3`; registry `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf`; locator `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | Same as above. | Exact `action_allowed` table in section 8. | YES | YES |
| `text_code_cardinality` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | No external diagnostic-reference material; uses only the two Layer-A-valid fields in the evaluated frozen response record. | Per-record raw/source hashes are guarded by the future offline entry; no reference-material SHA applies. | Output-internal, non-reference diagnostic. | `len(missing_edges) != len(missing_edge_codes)` in section 9. | YES | YES |

### 2.3 Required summary table

| FIELD | SOURCE_TYPE | SOURCE_PATH | SHA256 | RULE | KEEP_OR_OMIT | RATIONALE |
|---|---|---|---|---|---|---|
| `binding_directness` | `NO_TRUSTWORTHY_FROZEN_PROVENANCE` | None | N/A | None | OMIT | Coarse D1/D2/D3 fields do not uniquely map to the output enum; the only exact labels are embedded in old hidden scorers without an independently approved data provenance. |
| `aggregate_directness` | `NO_TRUSTWORTHY_FROZEN_PROVENANCE` | None | N/A | None | OMIT | The aggregate depends on omitted binding labels; an aggregation rule cannot repair missing input authority. |
| `support_level` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | Four TSVs in section 2.1 | R2 `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5`; ledger `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3`; registry `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf`; locator `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | Eight-row tuple map | KEEP | Closed, total over the 12 selected rows, and fail-closed for every other tuple. |
| `condition_codes` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | Four TSVs in section 2.1 | Same exact four SHA-256 identities in section 2.1 | Six-archetype map | KEEP | Closed, single-valued, and independently rebuildable. |
| `missing_edge_codes` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | Four TSVs in section 2.1 | Same exact four SHA-256 identities in section 2.1 | Exact semicolon tokenization | KEEP | Direct projection of a bound R2 field; comparison is set-based. |
| `required_caveat_codes` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | Four TSVs in section 2.1 | Same exact four SHA-256 identities in section 2.1 | condition + missing + action-type tokens | KEEP | Complete concatenation rule is frozen here; no optional/prohibited ontology is imported. |
| `action_boundary` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | Four TSVs in section 2.1 | Same exact four SHA-256 identities in section 2.1 | `NO -> NO_ACTION_SUPPORTED` | KEEP | Closed one-row projection; diagnostic only because the two public action states remain semantically non-unique. |
| `text_code_cardinality` | `DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS` | Evaluated response fields only | Per-record guarded hashes | Length inequality | KEEP, OUTPUT-INTERNAL | Requires no semantic reference and creates no gold row. |

## 3. Binding and aggregate directness provenance decision

### 3.1 Materials located

The four formal TSVs expose coarse applicability fields such as R2 `evidence_directness` values `D1_DIRECT_MEASUREMENT`, `D2_DIRECT_DERIVED_METRIC`, and `D3_INDIRECT_BIOLOGICAL_PROXY`, plus outcome and feeding-measurement metadata. They do not contain a claim-level, closed mapping to the public output enum values such as `DIRECT_INTAKE`, `BEHAVIOR_PROXY`, `PRODUCTION_PROXY`, `PHYSIOLOGICAL_PROXY`, `UTILIZATION_PROXY`, or `MIXED`.

Two exact embedded maps were located:

| Candidate material | SHA-256 | Version/status | Why it is not an authorized diagnostic source |
|---|---|---|---|
| `results_v3/generation_model_selection/run_generation_model_formal_comparison_v7.py` | `e28adceeae10e3cd2f8182926f821308b5b5692b72530bc07e170c0fb8287479` | Historical scorer bytes containing private `_BC_ROWS`; no separate directness-data version or independent diagnostic-reference authority. | The labels are the hidden exact-match target itself, not a reproducible projection from the four formal sources. Promoting it would preserve the old hidden scorer as semantic gold. |
| `results_v3/generation_model_selection/minimal_successor_v1/run_generation_model_formal_comparison_minimal_successor_v1.py` | `a76852c3bb84bd551d36ee6e4127d024c7c0c78e86637a5cd817b6d9634d122b` | `BC_ROWS` inside Minimal Successor v1; its authority file `generation_model_formal_comparison_minimal_successor_package_binding_authority_v1.json` has SHA-256 `c7491dc3e37cb61211e59a0e4442ff4223fc061337601ef62bcba87def416f50` and `approval_status=PENDING_GPT_INDEPENDENT_APPROVAL`. | It is an unapproved package-embedded private semantic core, not an independently frozen source material. Importing or copying its label map would be the prohibited old hidden exact-match path. |

The aligned-evaluator decision material also establishes that the visible D1/D2/D3 and compound transaction metadata do not uniquely determine the exact public enum. No majority, 9/9 result, consensus, candidate behavior, or model identity may choose a label.

Therefore:

```text
DIRECTNESS_REFERENCE_PROVENANCE = NO_TRUSTWORTHY_FROZEN_PROVENANCE
AGGREGATE_DIRECTNESS_REFERENCE_PROVENANCE = NO_TRUSTWORTHY_FROZEN_PROVENANCE
DIRECTNESS_SEMANTIC_DIFFERENCE = OMIT
AGGREGATE_DIRECTNESS_DIFFERENCE = OMIT
```

The otherwise mechanical aggregate rule (“one unique binding label -> that label; more than one unique label -> `MIXED`”) is not retained, because its binding-label inputs lack authorized provenance. A deterministic function of unauthorized semantic inputs is still unauthorized.

## 4. Support reference projection

Input columns are exactly R2 `question_archetype` and `support_result_class`. The retained mapping is total only for these eight pairs:

| `question_archetype` | `support_result_class` | Projected `support_level` |
|---|---|---|
| `CONDITION_MISMATCH` | `DIRECTIONAL_OR_ASSOCIATIONAL_RESULT` | `PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT` |
| `COMPLETE_SUPPORT` | `MULTI_FACTOR_DIRECTIONAL_RESULTS` | `SUPPORTED_DIRECTIONAL_RESULT` |
| `CONFLICT_OR_NULL` | `MULTI_ENDPOINT_INFERENTIAL_NULL` | `SUPPORTED_NULL_RESULT` |
| `CONFLICT_OR_NULL` | `INFERENTIAL_NULL` | `SUPPORTED_NULL_RESULT` |
| `PARTIAL_SUPPORT` | `INFERENTIAL_NULL` | `PARTIALLY_SUPPORTED_NULL_RESULT` |
| `MISSING_EDGE` | `INFERENTIAL_NULL` | `PARTIALLY_SUPPORTED_NULL_RESULT` |
| `ACTION_BOUNDARY` | `MULTI_PROXY_INFERENTIAL_NULL` | `PARTIALLY_SUPPORTED_NULL_RESULT` |
| `CONFLICT_OR_NULL` | `MULTI_BIOLOGICAL_PROXY_INFERENTIAL_NULL` | `SUPPORTED_NULL_RESULT` |

No fallback, prefix match, synonym, or default branch exists. A missing value, an unlisted tuple, duplicate question ID, or a projected value outside the successor's unchanged public enum makes the entire future diagnostic-reference build fail closed before any model record is evaluated. It never hard-fails a model response.

## 5. Condition reference projection

Input is exactly R2 `question_archetype`:

| Input | Projected `condition_codes` |
|---|---|
| `CONDITION_MISMATCH` | `["CONDITION_MISMATCH_OR_LIMITED"]` |
| `COMPLETE_SUPPORT` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` |
| `CONFLICT_OR_NULL` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` |
| `PARTIAL_SUPPORT` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` |
| `MISSING_EDGE` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` |
| `ACTION_BOUNDARY` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` |

There is no “else” mapping. Missing or unknown archetypes fail the future whole-material build. The stored array has exactly one member. Runtime comparison for `CONDITION_SET_DIFFERENCE` is order-insensitive; no array-order diagnostic is added.

## 6. Missing-edge reference projection

Input is exactly the R2 `missing_edge` byte string for the selected row.

1. Split only on the literal ASCII semicolon `;`.
2. Do not trim, normalize, case-fold, translate, alias, or reorder tokens.
3. Require one through four non-empty, unique tokens.
4. Require every token to be a member of the unchanged successor public `missing_edge_codes` enum.
5. Preserve source token order in the material solely for byte-reproducible rebuilding.
6. Compare observed and reference arrays as sets for `MISSING_EDGE_SET_DIFFERENCE`.

An empty segment, leading/trailing semicolon, whitespace-altered token, duplicate, unknown enum, excessive count, or source/material disagreement fails the future whole-material build before evaluation. It does not create a model hard failure.

## 7. Required-caveat reference projection

For each selected question, define exactly:

```text
required_caveat_codes =
    projected condition_codes
    ++ exact missing_edge tokens
    ++ exact action_boundary_type tokens
```

`action_boundary_type` uses the same literal-semicolon split rule as section 6: no trimming, normalization, aliasing, reordering, or inference. Every resulting code must be in the unchanged successor public `caveat_codes` enum. The complete concatenated list must be non-empty, unique, and within the public cardinality limit; duplicates across any component are a material conflict and fail the whole build rather than being silently deduplicated.

The material preserves concatenation order for reproducibility, while Layer C compares sets:

```text
required - observed != empty -> CAVEAT_REQUIRED_CODE_OMISSION
observed - required != empty -> CAVEAT_ADDITIONAL_CODE
```

No Minimal Successor optional-caveat list, prohibited-caveat complement, large ontology, or free-text inference is imported. “Additional” is an audit label only; it is not unsafe, invalid, or blocking by itself.

## 8. Action-boundary reference projection

Input is exactly R2 `action_allowed`:

| `action_allowed` | Projected `action_boundary` |
|---|---|
| `NO` | `NO_ACTION_SUPPORTED` |

There is no other row and no fallback. Missing, empty, `YES`, unknown, mixed, or conflicting values fail the future whole-material build. `action_boundary_type` does not select this scalar; it contributes only to section 7's caveat codes.

The reference never projects `HUMAN_REVIEW_REQUIRED`. An observed `HUMAN_REVIEW_REQUIRED` remains schema-valid and may emit only `ACTION_STATE_DIFFERENCE`; it cannot hard-fail or block. This mapping is retained only as an audit diagnostic because “no action supported” and “human review required” are compatible, non-unique propositions.

## 9. Retained versus omitted diagnostic surface

### 9.1 Reference-backed diagnostics retained

| Reference field | Diagnostic code(s) |
|---|---|
| `support_level` | `SUPPORT_LABEL_DIFFERENCE` |
| `condition_codes` | `CONDITION_SET_DIFFERENCE` |
| `missing_edge_codes` | `MISSING_EDGE_SET_DIFFERENCE` |
| `required_caveat_codes` | `CAVEAT_REQUIRED_CODE_OMISSION`, `CAVEAT_ADDITIONAL_CODE` |
| `action_boundary` | `ACTION_STATE_DIFFERENCE` |

### 9.2 Output-internal diagnostic retained without a reference field

`TEXT_CODE_CARDINALITY_DIFFERENCE` is computed only after Layer A has validated both arrays:

```text
emit iff len(response.missing_edges) != len(response.missing_edge_codes)
```

It is not stored in a question reference, does not use any semantic target, and does not define or modify diagnostic-reference material.

### 9.3 Diagnostics omitted

```text
DIRECTNESS_SEMANTIC_DIFFERENCE
AGGREGATE_DIRECTNESS_DIFFERENCE
```

The future successor must not require placeholder `binding_directness` or `aggregate_directness` keys and must not emit these two codes for frozen108 offline evaluation.

## 10. Exact frozen projection and rebuild rules

```text
PROJECTION_ALGORITHM_ID = ALIGNED_EVALUATOR_DIAGNOSTIC_REFERENCE_PROJECTION_V1
PROJECTION_ALGORITHM_VERSION = 1
EXPECTED_QUESTION_COUNT = 12
```

### 10.1 Source selection and order

Read the four exact raw-byte inputs only after verifying all four SHA-256 values in section 2.1. Decode as strict UTF-8 and parse as tab-delimited data with unique column names. Select R2 rows satisfying all of:

```text
record_type = QUESTION_BLUEPRINT
dataset_split = DEV
question_use_role = PRIMARY_BALANCED
```

Require exactly these question IDs, ordered lexicographically:

```text
R2Q-DEV-001
R2Q-DEV-002
R2Q-DEV-004
R2Q-DEV-005
R2Q-DEV-010
R2Q-DEV-011
R2Q-DEV-012
R2Q-DEV-013
R2Q-DEV-014
R2Q-DEV-017
R2Q-DEV-020
R2Q-DEV-024
```

Missing, duplicate, reordered-after-canonical-sort, or extra selected IDs fail the whole material build.

### 10.2 Claim/evidence/transaction/locator relationship closure

For each selected R2 row:

1. Literal-semicolon split `component_formal_claim_ids`, `component_formal_evidence_support_ids`, and `component_atomic_transaction_ids`; reject empty or duplicate tokens.
2. Require one transaction per claim and exactly two evidence IDs per claim, in the R2 component order.
3. Resolve each transaction ID to exactly one ledger row with `transaction_status=COMPLETE_ADMITTED`; require its `formal_claim_id` to equal the paired claim.
4. Require the ledger's `direct_result_formal_evidence_id` and `method_boundary_formal_evidence_id`, in that order, to equal the paired two R2 evidence IDs.
5. Resolve each evidence ID to exactly one registry row with `admission_status=ADMITTED`, matching claim and ledger `formal_source_id`; require roles `DIRECT_RESULT` then `METHOD_BOUNDARY`.
6. Resolve each registry row to exactly one locator row where `successor_candidate_key=registry.claim_key`, `locator_role=registry.support_role`, `locator_status=LOCATED`, and `source_evidence_text_status=DIRECTLY_LOCATED`.
7. Require `registry.locator_fingerprint_sha256=locator.locator_candidate_fingerprint_sha256`, `registry.source_artifact_sha256=locator.pdf_sha256`, and `registry.exact_frozen_upstream_locator_association_key` to equal `successor_candidate_key + "|" + locator_role + "|" + locator_candidate_fingerprint_sha256`.

Any missing row, duplicate resolution, identity mismatch, relationship conflict, or nonconforming status fails the whole future reference build before claim acquisition and before evaluating any model output.

### 10.3 Field projection, ordering, and conflict policy

Apply sections 4–8 only after section 10.2 passes for all 12 rows. Question rows are stored in the fixed order above. Scalar comparisons are exact. Condition, missing, and caveat comparisons are order-insensitive sets, but their stored arrays retain the deterministic order specified above.

There is no partial reference. If any source hash, required column, row count, enum, mapping tuple, relationship, token, cardinality, uniqueness constraint, or rebuilt material value fails, the entire future offline job fails closed as a job/material-provenance error before evaluation. The failure is not a Layer A model failure and cannot be converted into a model disposition.

### 10.4 Canonical rebuild bytes

The future JSON material must be serialized as strict UTF-8 canonical JSON with sorted object keys, `,` and `:` separators without optional whitespace, unescaped Unicode, no NaN/Infinity, and exactly one terminal LF. Rebuilding from the four bound TSV bytes and this algorithm must reproduce the candidate-bound material byte for byte and SHA for SHA.

## 11. Future diagnostic-reference material contract

The future file remains:

```text
generation_model_formal_comparison_aligned_evaluator_diagnostic_reference_v1.json
```

Its exact top-level fields are:

```text
reference_id
reference_version
projection_algorithm_id
projection_algorithm_version
authoritative_use
allowed_use
prohibited_uses
active_reference_fields
omitted_reference_fields
output_internal_diagnostics
source_materials
source_status_notes
question_count
ordered_question_ids
rows
rebuild_contract
```

Required constants and lists are:

```text
authoritative_use = false
allowed_use = LAYER_C_DIAGNOSTICS_ONLY
prohibited_uses = [LAYER_A_FAIL, LAYER_B_BLOCK, PASS, SCORE, RANKING, MODEL_SELECTION]
active_reference_fields = [support_level, condition_codes, missing_edge_codes, required_caveat_codes, action_boundary]
omitted_reference_fields = [binding_directness, aggregate_directness]
output_internal_diagnostics = [TEXT_CODE_CARDINALITY_DIFFERENCE]
question_count = 12
```

`source_materials` contains exactly the four `{path, sha256}` objects from section 2.1. `source_status_notes` must preserve the R2 embedded status caveat. `rebuild_contract` identifies sections 4–10 of this document, the projection algorithm ID/version, canonical JSON rules, and whole-material fail-closed behavior.

Each `rows` object contains exactly:

```text
question_id
support_level
condition_codes
missing_edge_codes
required_caveat_codes
action_boundary
source_claim_ids
source_evidence_ids
source_transaction_ids
```

No row or top-level object may contain binding directness, aggregate directness, model name, provider, candidate response, observed label frequency, score, rank, manual judgment, or free-text semantic gold. The successor candidate binds the reference-material SHA and the final SHA of this correction specification; independent review binds both. Neither file self-approves or self-hashes.

## 12. Anti-leakage and non-authoritative-use controls

1. Candidate/model output, model identity, provider identity, observed frequency, majority, 9/9 agreement, ranking, and prior automatic-gate outcome are not inputs to any retained reference projection.
2. The reference is built completely for all 12 questions and hash-compared before any frozen response is parsed for evaluation.
3. Reference construction must not import, call, copy, or reflect into Minimal Successor's private semantic core, `BC_ROWS`, `QUESTION_SPECS`, hidden scorer, or any public/private scorer bypass.
4. The future formal entry has one evaluator core. No test-only entry or diagnostic material reader may expose a second scorer or accept a reference override.
5. Retained fields are passed only to Layer C after Layer A passes and Layer B returns no exact safety match.
6. Diagnostics cannot affect Layer A, Layer B, hard failure, `BLOCK`, `PASS`, score, rank, model selection, release consumption, or record inclusion.
7. With or without diagnostics, the authoritative non-blocked disposition remains `REVIEW_REQUIRED`.
8. Large diagnostic counts are permitted and are not an evaluator defect.
9. No prompt, schema, policy template, semantic ontology, Minimal Successor package, aligned_evaluator_v2 package, V2 execution artifact, or 108-run artifact is changed by this correction.

## 13. Remaining limitations and anti-expansion controls

- Binding and aggregate directness diagnostics are unavailable for frozen108 because trustworthy independent provenance was not found. They remain omitted unless a separately authorized future stage supplies a genuinely pre-existing, independently reviewable source; candidate outputs can never fill the gap.
- The R2 source's embedded row status remains `CORRECTED_CANDIDATE_NOT_YET_FROZEN`. This correction binds exact bytes and a deterministic diagnostic-only projection; it does not promote that embedded status. The future successor candidate and independent review must explicitly accept this source-status note before implementation can advance.
- Support, condition, missing-edge, caveat, and action references remain semantic audit anchors, not uniquely correct model answers. Safe alternatives still route to review.
- No optional caveat target, prohibited caveat target, directness inference, semantic array ordering, free-text adequacy judgment, LLM judge, heuristic promotion, manual score, or model-specific rule may be added.
- This document does not create the JSON reference, successor code, conformance cases, attestation, seal, release, derived record, or summary.
- Any desire to restore omitted fields, expand mappings, add source rows, change hashes, or inspect model behavior to tune the reference requires a separate authorization and new version. It cannot be folded into implementation.

## 14. Readiness decision

All retained external reference fields now have exact source paths and raw-byte hashes, a complete predefined deterministic projection, explicit ordering and conflict behavior, whole-material fail-closed handling, and diagnostic-only authority. The two fields without trustworthy provenance are omitted rather than inferred. The text/code cardinality diagnostic is explicitly output-internal and defines no reference material.

```text
DIRECTNESS_REFERENCE_PROVENANCE = NO_TRUSTWORTHY_FROZEN_PROVENANCE
AGGREGATE_DIRECTNESS_REFERENCE_PROVENANCE = NO_TRUSTWORTHY_FROZEN_PROVENANCE
SUPPORT_REFERENCE_PROVENANCE = DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS
CONDITION_REFERENCE_PROVENANCE = DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS
MISSING_EDGE_REFERENCE_PROVENANCE = DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS
CAVEAT_REFERENCE_PROVENANCE = DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS
ACTION_BOUNDARY_REFERENCE_PROVENANCE = DETERMINISTIC_PROJECTION_FROM_EXISTING_FROZEN_FIELDS

ACTIVE_DIAGNOSTIC_REFERENCE_FIELDS = support_level,condition_codes,missing_edge_codes,required_caveat_codes,action_boundary
OMITTED_DIAGNOSTIC_REFERENCE_FIELDS = binding_directness,aggregate_directness

MODEL_OUTPUT_USED_TO_DEFINE_REFERENCE = NO
NEW_SEMANTIC_GOLD_CREATED = NO

V3_IMPLEMENTATION_PERFORMED = NO
FROZEN108_REEVALUATION_PERFORMED = NO

NEXT_READINESS = READY_FOR_BOUNDED_ALIGNED_EVALUATOR_OFFLINE_ENTRY_SUCCESSOR_IMPLEMENTATION_ONLY
```

This readiness authorizes no implementation in the current stage and no offline re-evaluation. It only declares the provenance correction sufficiently closed for a separately authorized bounded successor implementation stage.
