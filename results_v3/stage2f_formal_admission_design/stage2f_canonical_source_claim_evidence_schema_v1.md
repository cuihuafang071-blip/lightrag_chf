# Stage 2F canonical source–claim–evidence schema v1

## 0. Design constraints

This schema is a design specification. Every identifier field below is a future placeholder; no identifier instance is assigned. The architecture enforces:

- source, claim, and evidence locator separation;
- `ONE_RELATION_ONE_CLAIM`;
- lossless Stage2E provenance and boundary retention;
- explicit unknown states instead of inference;
- no formal admission in Stage2F design.

Controlled missing values are `NOT_REPORTED`, `NOT_LOCATED`, `NOT_APPLICABLE`, and `UNCERTAIN`. Blank is invalid for required or conditionally required fields.

## 1. Entity relationships

```text
canonical_source_record 1 ---- N canonical_claim_record
canonical_source_record 1 ---- N evidence_support_record
canonical_claim_record  1 ---- N evidence_support_record

verification_object N ---- M claim_candidate_mapping ---- N canonical_claim_record
working_candidate   N ---- M working_candidate_mapping ---- N canonical_claim_record
dataset_family      1 ---- N canonical_source_record
```

The mapping tables are provenance bridges, not canonical evidence records.

## 2. `canonical_source_record`

### 2.1 Required schema

| Field | Type / controlled values | Required | Rule |
|---|---|---:|---|
| `source_id` | future formal ID | yes after admission | Not assigned in this stage |
| `record_version` | semantic version | yes | Version changes do not automatically change identity |
| `record_status` | `DRAFT_PRE_ADMISSION`, `ACTIVE`, `SUPERSEDED`, `WITHDRAWN` | yes | Stage2F creates no records |
| `bibliographic_identity_key` | normalized fingerprint | yes | Title, authors, year, venue; DOI preferred |
| `title` | string | yes | Exact bibliographic title |
| `authors` | ordered array | yes | Preserve author order |
| `publication_year` | integer/string | yes | Explicit conflict state if inconsistent |
| `venue` | string | yes | Journal/book/proceedings |
| `volume_issue_pages` | structured object | conditional | Preserve `NOT_REPORTED` |
| `doi` | normalized DOI or `NOT_REPORTED` | yes | DOI resolution is identity evidence, not a claim locator |
| `species_or_system` | controlled array | yes | Species and/or system context |
| `source_role` | controlled array | yes | e.g. primary experiment, model, methods, component study |
| `fulltext_availability` | controlled value | yes | Local full text, authoritative excerpt, unavailable |
| `fulltext_provenance` | structured provenance | yes | Local path/artifact hash/version; no external source added here |
| `source_language` | code | yes | Preserve original language |
| `dataset_family_id` | future family identifier or unresolved marker | yes | Separates publication from experimental dataset |
| `shared_dataset_risk` | `NONE_IDENTIFIED`, `POSSIBLE`, `CONFIRMED`, `UNCERTAIN` | yes | Lopes/Costa-type risk retained |
| `independence_cluster` | future cluster placeholder | conditional | Used for evidence-count independence |
| `source_internal_consistency_flag` | controlled value | yes | `NONE_IDENTIFIED`, localized non-fatal, fatal, unresolved |
| `source_internal_consistency_note` | string | conditional | Required when flag is not none |
| `duplicate_resolution_status` | controlled value | yes | Unique, merged alias, unresolved duplicate |
| `supersedes_source_id` | future ID or `NOT_APPLICABLE` | conditional | Never erase superseded provenance |
| `created_from_artifacts` | array of artifact hashes/versions | yes | Frozen input lineage |
| `created_by_process` | process/version | yes | Admission workflow version |
| `created_at` / `updated_at` | timestamp | yes after materialization | Audit metadata only |

### 2.2 Source invariants

- A DOI cannot be used as an evidence locator by itself.
- Two publications using one dataset remain two source records but share a dataset-family/independence cluster.
- Duplicate bibliographic identities resolve to one active source record plus aliases; provenance from either input remains queryable.
- Source identity does not contain the claim text.

## 3. `canonical_claim_record`

### 3.1 Required schema

| Field | Type / controlled values | Required | Rule |
|---|---|---:|---|
| `claim_id` | future formal ID | yes after admission | Not assigned in this stage |
| `source_id` | foreign key | yes | One claim has one primary source in v1 |
| `record_version` | semantic version | yes | Claim semantics determine identity |
| `record_status` | controlled value | yes | No `ACTIVE` record created in Stage2F |
| `relation_arity` | fixed `BINARY_FACTOR_OUTCOME` | yes | `ONE_RELATION_ONE_CLAIM` |
| `factor_identity` | canonical controlled term | yes | Composite factor remains composite |
| `factor_source_term` | verbatim/semantic source term + status | yes | Never discard original wording |
| `factor_level_or_range` | structured value | yes | Units explicit; unknown state allowed |
| `outcome_identity` | canonical controlled term | yes | Measurement distinctions retained |
| `outcome_source_term` | source wording + status | yes | No silent normalization |
| `outcome_measurement_method` | string/controlled term | yes | Direct, proxy, calculation, model output |
| `feeding_measurement_level` | controlled F-level or `NOT_APPLICABLE` | yes | Prevents feed-input/intake collapse |
| `polarity` | controlled value | yes | Positive, negative, mixed, NULL, descriptive pattern, conflicted |
| `result_direction` | controlled/text pair | yes | Must match support type |
| `support_statement_type` | controlled value | yes | Primary result, descriptive only, model, boundary, etc. |
| `inferential_status` | `TEST_LOCATED`, `DESCRIPTIVE_ONLY`, `NOT_LOCATED`, `NOT_APPLICABLE` | yes | Separate from polarity |
| `inferential_null_claim_allowed` | boolean | yes | True only with located compatible test |
| `conditions` | structured object | yes | Comparator, treatment context, exposure pattern |
| `comparison_group` | structured value | yes | Explicit reference group |
| `species` | controlled term | yes | No cross-species extrapolation |
| `life_stage_or_size` | structured value | yes | Unknown state allowed |
| `culture_system` | controlled term | yes | Component/whole-system scope separate |
| `system_scope` | controlled value | yes | organism, tank, component, whole RAS, model |
| `duration_or_exposure_pattern` | structured value | yes | Sequential/time-dependent state explicit |
| `experimental_unit_structure` | structured object | yes | Unit, n, nesting, repeated measures, shared loop |
| `causal_isolation` | `YES`, `PARTIAL`, `NO`, `NOT_ASSIGNABLE` | yes | Controls claim language |
| `evidence_directness` | controlled value | yes | Direct, proxy, association, prediction |
| `variable_identity_status` | controlled value | yes | Verified, bounded conflict, blocked conflict |
| `source_internal_consistency_flag` | controlled value | yes | Claim-level projection of source conflict |
| `dataset_family_id` | foreign-key placeholder | yes | Required for independence accounting |
| `shared_dataset_risk` | controlled value | yes | Never inferred away |
| `allowed_conclusion` | bounded text | yes | Publication-safe maximum |
| `forbidden_extrapolation` | array/text | yes | Machine-checkable negative constraints |
| `semantic_fingerprint` | normalized future hash input | yes | Used for duplicate-claim resolution |
| `admission_basis` | pre-admission audit reference | yes after admission | Must point to passed audit |
| `created_from_verification_objects` | array of object references | yes | Object IDs are historical references, not formal claim IDs |

### 3.2 Claim invariants

- Exactly one factor identity and one outcome identity.
- A NULL claim cannot be created from `DESCRIPTIVE_ONLY` or `NOT_LOCATED` support.
- A proxy outcome cannot be rewritten as direct intake.
- `causal_isolation != YES` prohibits an independent causal predicate.
- A composite treatment cannot be decomposed into component claims without a new, authorized atomic decomposition gate.
- A component claim cannot use a whole-system predicate.

## 4. `evidence_support_record`

### 4.1 Required schema

| Field | Type / controlled values | Required | Rule |
|---|---|---:|---|
| `evidence_record_id` | future formal ID | yes after admission | Not assigned in this stage |
| `source_id` | foreign key | yes | Must match source of locator |
| `claim_id` | foreign key | yes | One supported claim per record in v1 |
| `record_version` | semantic version | yes | Locator/result corrections versioned |
| `record_status` | controlled value | yes | No active record created here |
| `pdf_artifact_identity` | path/hash/version | yes | Exact source artifact |
| `page_locator` | page number/range | yes | PDF page basis declared |
| `section_locator` | section/subsection | conditional | At least one locator dimension beyond page |
| `table_locator` | table/cell/row | conditional | Preserve table label exactly |
| `figure_locator` | figure/panel | conditional | Preserve figure label exactly |
| `text_span_locator` | bounded quote hash or line/span coordinates | conditional | Does not require storing long verbatim text |
| `locator_resolution_status` | `DIRECT`, `COMPOSITE`, `NOT_LOCATED` | yes | `NOT_LOCATED` blocks admission |
| `result_summary` | bounded semantic summary | yes | No broader than located result |
| `support_type` | controlled value | yes | Inferential, descriptive, method, model, boundary |
| `inferential_or_descriptive_status` | controlled value | yes | Hard separation |
| `statistical_support` | structured object | yes | Test, statistic, df, p/CI/effect size or explicit not applicable |
| `comparison_support_type` | controlled value | yes | Exact design/support class |
| `experimental_conditions` | structured value | yes | Locator-specific context |
| `experimental_unit_structure` | structured value | yes | Locator-specific unit evidence |
| `provenance` | structured object | yes | Extraction/recovery chain and artifact hashes |
| `adjudication_authority` | exact controlled value | yes | No authority flattening |
| `historical_text_recovery_status` | exact controlled value | yes | Semantic-only cannot become verbatim |
| `verbatim_text_status` | `RECOVERED`, `NOT_RECOVERED`, `NOT_APPLICABLE` | yes | Separate from semantic summary |
| `shared_locator_group` | future group placeholder | conditional | Records sharing one locator declare it |
| `dataset_family_id` | foreign-key placeholder | yes | Prevents evidence inflation |
| `source_internal_consistency_flag` | controlled value | yes | Locator-specific conflict note required |
| `allowed_conclusion_at_locator` | bounded text | yes | Must fit claim envelope |
| `forbidden_extrapolation_at_locator` | array/text | yes | Negative constraints retained |

### 4.2 Evidence invariants

- The locator must point to Methods/Results/Table/Figure support, not discussion-only inference for a primary result claim.
- A method locator and a result locator may be separate records linked to the same claim.
- Multiple statistical outcomes or locators may generate multiple evidence records without multiplying the claim.
- Evidence-record count is not independent-evidence count; independence uses dataset family and experimental-unit structure.

## 5. Provenance bridge tables

### 5.1 `verification_object_claim_candidate_mapping`

| Field | Rule |
|---|---|
| `verification_object_id` | Exact frozen Stage2E object ID |
| `claim_id` | Future nullable foreign key; absent before admission |
| `mapping_role` | `PRIMARY_CANDIDATE`, `SUPPORTS_EXISTING_CLAIM`, `DUPLICATE_SEMANTIC_CANDIDATE`, `BLOCKED` |
| `mapping_cardinality` | one-to-one, one-to-many, many-to-one |
| `adjudication_authority` | Preserve exact Stage2E value |
| `historical_text_recovery_status` | Preserve exact value |
| `mapping_version` | Immutable audit version |

### 5.2 `working_candidate_claim_mapping`

| Field | Rule |
|---|---|
| `working_candidate_reference` | Existing working reference or `NO_BASELINE_ROW` |
| `claim_id` | Future nullable foreign key |
| `mapping_role` | Candidate origin, partial origin, none |
| `coverage_status_at_stage2e_close` | Frozen 39/6/42/0 ledger value |
| `mapping_note` | Preserves splits, merges, and absent-row cases |

## 6. Special mapping examples without ID assignment

- `S2E-B3-06A` and `S2E-B3-06B`: one future source record; two claim candidates because ammonia and nitrite removal are different outcomes; separate evidence records or a declared shared locator group; both descriptive-only and component-scoped.
- `S2E-B3-07A` and `S2E-B3-07B`: one future source record; two claim candidates for latency and feeding duration; neither outcome is intake; both retain sequential/shared-loop confounding.
- `S2E-B2-10`: `working_candidate_reference = NO_BASELINE_ROW`; object provenance remains sufficient to enter the future audit, but not to bypass source/locator gates.
- All HOLD objects: represented only in audit/exclusion provenance; no canonical claim or evidence-support record.

## 7. Validation constraints

Future validators must enforce:

1. foreign-key integrity across all three canonical layers;
2. no claim without a source and at least one admitted evidence-support record;
3. no evidence record without an exact locator;
4. no `ADMITTED` record whose audit is not `READY_FOR_ADMISSION`;
5. no HOLD-origin claim;
6. no semantic-only record marked verbatim;
7. no descriptive-only record marked inferential NULL;
8. no duplicate independent-evidence count inside one dataset family;
9. no blank required boundary or provenance fields;
10. no formal identifier materialization during schema-design stage.

## 8. Current-stage invariant

```text
CANONICAL_SOURCE_RECORDS_CREATED = 0
CANONICAL_CLAIM_RECORDS_CREATED = 0
EVIDENCE_SUPPORT_RECORDS_CREATED = 0
FORMAL_IDS_ASSIGNED = NO
```
