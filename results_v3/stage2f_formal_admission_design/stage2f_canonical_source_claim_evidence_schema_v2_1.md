# Stage 2F canonical source–claim–evidence schema v2.1

## 0. Scope

This self-contained v2.1 schema inherits the v2 record architecture unchanged and applies only the final support-semantics normalization. It defines future record shapes but creates no canonical record or identifier and assigns no readiness state.

## 1. Common normative contract

```text
VERIFIED != READY_FOR_ADMISSION != ADMITTED
HOLD = HOLD_EXCLUDED
ONE_RELATION_ONE_CLAIM = REQUIRED
CANONICAL_CLAIM_SCOPE = SOURCE_SCOPED_ATOMIC_CLAIM

support_statement_type =
  PRIMARY_RESULT |
  DESCRIPTIVE_ONLY |
  MODEL_OR_PREDICTION |
  CONSTRAINT_ONLY |
  METHOD_ONLY

inferential_status =
  TEST_LOCATED |
  NO_TEST_LOCATED |
  NOT_APPLICABLE

DESCRIPTIVE_ONLY -> inferential_status in {NO_TEST_LOCATED, NOT_APPLICABLE}
DESCRIPTIVE_ONLY -> inferential_null_claim_allowed = NO
INFERENTIAL_NULL -> support_statement_type = PRIMARY_RESULT
INFERENTIAL_NULL -> inferential_status = TEST_LOCATED
INFERENTIAL_NULL -> inferential_null_claim_allowed = YES
MODEL_OR_PREDICTION -> inferential_null_claim_allowed = NO

SEPARATELY_SUPPORTED_INFERENTIAL_NULL ->
  FUTURE_INDEPENDENT_SOURCE_SCOPED_ATOMIC_CLAIM_CANDIDATE
  + support_statement_type = PRIMARY_RESULT
  + polarity_or_result_class = INFERENTIAL_NULL
  + inferential_status = TEST_LOCATED
  + inferential_null_claim_allowed = YES

MODEL_OR_PREDICTION_CLAIM -> INFERENTIAL_NULL_SEMANTICS_ATTACHED = PROHIBITED

OBJECT_RESULT = READY_FOR_ADMISSION | specific BLOCKED_*
AUDIT_LEVEL_STATUS = COMPLETED | COMPLETED_WITH_BLOCKERS | FAILED_CLOSED

ADMISSION_TRANSACTION_UNIT = ONE_SOURCE_SCOPED_ATOMIC_CLAIM_CANDIDATE
  + SOURCE_UPSERT_OR_REUSE
  + REQUIRED_EVIDENCE_SUPPORT_RECORDS
  + CONTRIBUTING_VERIFICATION_PROVENANCE

source_identity_basis = DOI | BIBLIOGRAPHIC_FINGERPRINT

historical_final_text_status = RECOVERED | NOT_RECOVERED
source_evidence_text_status = DIRECTLY_LOCATED | NOT_LOCATED | NOT_APPLICABLE

adjudication_authority =
  USER_DIRECT |
  USER_DIRECT_PRIOR_FROZEN |
  GPT_DELEGATED_BY_USER

SEMANTICALLY_RECOVERED_ONLY != historical verbatim recovered

independence_count_eligibility =
  COUNT_AS_INDEPENDENT |
  DO_NOT_COUNT_AS_INDEPENDENT |
  UNRESOLVED_DO_NOT_COUNT
```

## 2. Entity separation and cardinality

```text
canonical_source_record 1 ---- N canonical_claim_record
canonical_source_record 1 ---- N evidence_support_record
canonical_claim_record  1 ---- N evidence_support_record
```

Each claim has exactly one primary `source_id`. Each evidence record has exactly one `source_id` and one `claim_id`, and its source must equal the claim's primary source. Cross-source semantic grouping is outside the canonical claim layer; v2 creates no `claim_family`/`relation_family` entity or ID.

## 3. `canonical_source_record`

| Field | Type / controlled values | Required | Normative rule |
|---|---|---:|---|
| `source_id` | future formal ID | after admission | Not assigned here |
| `record_version` / `record_status` | version + status | yes | No ACTIVE record here |
| `source_identity_basis` | `DOI`, `BIBLIOGRAPHIC_FINGERPRINT` | yes at first materialization | Frozen for lifetime of identity |
| `source_identity_basis_frozen_at` | timestamp/event reference | yes at first materialization | Proves basis freeze |
| `source_identity_fingerprint_full` | full future hash | yes | Collision verification |
| `bibliographic_identity_key` | normalized bibliographic fingerprint | yes | Stored even when DOI is basis |
| `title` / `authors` / `publication_year` / `venue` | structured bibliographic metadata | yes | Identity-bearing fields |
| `volume_issue_pages` | structured value | conditional | Explicit missing state |
| `doi` | DOI or `NOT_REPORTED` | yes | Metadata and possible basis |
| `doi_alias_status` | `BASIS`, `VERIFIED_ALIAS`, `UNVERIFIED`, `NOT_APPLICABLE` | yes | Later DOI can be alias without ID change |
| `species_or_system` | controlled array | yes | Source scope |
| `source_role` | controlled array | yes | Primary experiment/model/method/component |
| `fulltext_availability` | controlled value | yes | Availability only |
| `fulltext_provenance` | path/hash/version | yes | Source artifact provenance |
| `dataset_family_id` | future value or `UNRESOLVED` | yes | Dataset identity separate from publication |
| `shared_dataset_risk` | `NONE_IDENTIFIED`, `POSSIBLE`, `CONFIRMED`, `UNCERTAIN` | yes | Preserved |
| `independence_cluster` | future placeholder or `UNRESOLVED` | yes | Evidence-count grouping |
| `independence_count_eligibility` | common-contract enum | yes | Unresolved uses conservative no-count |
| `source_internal_consistency_flag` / `note` | controlled flag + text | yes | Conflict retained |
| `duplicate_resolution_status` | unique/alias/unresolved | yes | No silent merge |
| `verified_aliases` | array | conditional | Later compatible DOI belongs here |
| `supersedes_source_id` | future ID or N/A | conditional | Only authorized identity correction |
| `created_from_artifacts` / `created_by_process` | provenance | yes | Frozen inputs and process |

Source identity stability rules:

1. First materialization freezes `source_identity_basis`.
2. A later compatible DOI supplements a bibliographic-basis source as `VERIFIED_ALIAS`; `source_id` is unchanged.
3. More complete compatible metadata never changes `source_id`.
4. Only authorized correction of a genuine identity-bearing conflict may create replacement/supersedes.

## 4. `canonical_claim_record`

| Field | Type / controlled values | Required | Normative rule |
|---|---|---:|---|
| `claim_id` | future formal ID | after admission | Not assigned here |
| `source_id` | one foreign key | yes | Exactly one primary canonical source |
| `claim_scope` | fixed `SOURCE_SCOPED_ATOMIC_CLAIM` | yes | Cannot be source-less or cross-source |
| `record_version` / `record_status` | version + status | yes | No ACTIVE record here |
| `relation_arity` | fixed `BINARY_FACTOR_OUTCOME` | yes | ONE_RELATION_ONE_CLAIM |
| `factor_identity` / `factor_source_term` | canonical + source term | yes | Composite stays composite |
| `factor_level_or_range` | structured value | yes | Units explicit |
| `outcome_identity` / `outcome_source_term` | canonical + source term | yes | No surrogate collapse |
| `outcome_measurement_method` | controlled/text | yes | Direct/proxy/calculated/model |
| `feeding_measurement_level` | F-level or N/A | yes | Feed-input/intake protection |
| `polarity_or_result_class` | controlled value including `INFERENTIAL_NULL` | yes | Independent of support/inferential status |
| `result_direction` | controlled/text | yes | Boundary-compatible |
| `support_statement_type` | common-contract enum | yes | `DESCRIPTIVE_ONLY` occurs only here |
| `support_statement_type_original` | frozen Stage2E value | yes | Preserves historical wording |
| `inferential_status` | common-contract enum | yes | Never `DESCRIPTIVE_ONLY` |
| `inferential_null_claim_allowed` | `YES`, `NO` | yes | Combination constraints enforced |
| `conditions` / `comparison_group` | structured values | yes | Critical context |
| `species` / `life_stage_or_size` | controlled values | yes | Scope retained |
| `culture_system` / `system_scope` | controlled values | yes | Component versus whole system |
| `duration_or_exposure_pattern` | structured value | yes | Sequential/time-dependent retained |
| `experimental_unit_structure` | structured object | yes | Unit, replication, nesting, shared loop |
| `causal_isolation` | `YES`, `PARTIAL`, `NO`, `NOT_ASSIGNABLE` | yes | Controls predicate |
| `evidence_directness` | direct/proxy/association/prediction | yes | No causal inflation |
| `variable_identity_status` | verified/bounded conflict/blocking conflict | yes | Conflict explicit |
| `dataset_family_id` / `shared_dataset_risk` | controlled values | yes | Inherited with provenance |
| `independence_count_eligibility` | common-contract enum | yes | Claim may admit while unresolved is no-count |
| `source_internal_consistency_flag` | controlled value | yes | Claim-level projection |
| `allowed_conclusion` / `forbidden_extrapolation` | bounded constraints | yes | Publication envelope |
| `semantic_fingerprint` | future source-scoped fingerprint | yes | Includes primary source identity |
| `created_from_verification_objects` | array | yes | Contributing provenance |

Claim constraints:

- Many verification objects may consolidate only if source, atomic relation, polarity/statement type, conditions, and boundaries match.
- Different canonical sources always produce different claims.
- `DESCRIPTIVE_ONLY` requires `NO_TEST_LOCATED` or `NOT_APPLICABLE` and NULL permission `NO`.
- `INFERENTIAL_NULL` requires `PRIMARY_RESULT`, `TEST_LOCATED`, and NULL permission `YES`.
- `MODEL_OR_PREDICTION` always requires NULL permission `NO` and cannot carry `INFERENTIAL_NULL` semantics.
- If the same source separately and directly supports an inferential NULL relation, a future authorized stage must create an independent `SOURCE_SCOPED_ATOMIC_CLAIM` candidate with `PRIMARY_RESULT`, `INFERENTIAL_NULL`, `TEST_LOCATED`, and NULL permission `YES`; this schema creates no claim.
- Composite treatments, proxy/direct distinctions, chemical-variable distinctions, component scope, and causal-isolation limits are invariant.

## 5. `evidence_support_record`

| Field | Type / controlled values | Required | Normative rule |
|---|---|---:|---|
| `evidence_record_id` | future formal ID | after admission | Not assigned here |
| `source_id` / `claim_id` | foreign keys | yes | Source equals claim primary source |
| `record_version` / `record_status` | version + status | yes | No ACTIVE record here |
| `pdf_artifact_identity` | path/hash/version | yes | Exact source artifact |
| `page_locator` | page/range | yes | Direct locator basis |
| `section_locator` / `table_locator` / `figure_locator` / `text_span_locator` | structured anchors | conditional | At least one beyond page |
| `source_evidence_text_status` | common-contract enum | yes | PDF/source-text axis only |
| `historical_final_text_status` | `RECOVERED`, `NOT_RECOVERED` | yes | Historical final-wording axis only |
| `semantic_recovery_status` | includes `SEMANTICALLY_RECOVERED_ONLY` | yes | Immutable origin constraint |
| `result_summary` | bounded semantic summary | yes | Not historical verbatim text |
| `support_statement_type` | common-contract enum | yes | Same semantics as claim |
| `support_statement_type_original` | frozen Stage2E value | yes | Provenance |
| `inferential_status` | common-contract enum | yes | Orthogonal to statement type |
| `inferential_null_claim_allowed` | `YES`, `NO` | yes | Same combination rules |
| `statistical_support` | structured value | yes | Test/statistic/df/p/CI/effect or N/A |
| `comparison_support_type` | controlled value | yes | Exact design support |
| `experimental_conditions` / `experimental_unit_structure` | structured values | yes | Locator context |
| `adjudication_authority` | common-contract enum | yes | Exact value retained |
| `provenance` | artifact/object/transformation chain | yes | Lossless |
| `shared_locator_group` | future placeholder | conditional | Shared locator without claim merge |
| `dataset_family_id` / `shared_dataset_risk` | controlled values | yes | Dataset provenance |
| `independence_count_eligibility` | common-contract enum | yes | Conservative counting |
| `source_internal_consistency_flag` | controlled value | yes | Locator conflict |
| `allowed_conclusion_at_locator` / `forbidden_extrapolation_at_locator` | constraints | yes | Must fit claim envelope |

The source-text field never changes historical final-text recovery. For current `SEMANTICALLY_RECOVERED_ONLY` objects, a future directly located source passage is compatible with `historical_final_text_status = NOT_RECOVERED`.

## 6. Provenance mappings

`verification_object_claim_candidate_mapping` must contain object reference, future nullable claim reference, source identity candidate, mapping role/cardinality, exact authority, `historical_final_text_status`, `source_evidence_text_status`, `semantic_recovery_status`, and mapping version.

Many-to-one is legal only within one canonical source and one identical atomic semantic boundary. `working_candidate_claim_mapping` preserves an existing working reference or `NO_BASELINE_ROW`, frozen coverage, and split/merge notes.

## 7. Admission transaction schema

A future transaction manifest contains:

- one `SOURCE_SCOPED_ATOMIC_CLAIM` candidate;
- one deterministic source upsert/reuse operation;
- every required evidence-support record;
- all contributing verification-object and working-row provenance;
- gate/audit version and hashes;
- transaction outcome and rollback event.

Transaction failure rolls back only this claim transaction. No partial record set within it may persist. Other claim transactions are independent.

An object-level `BLOCKED_*` value is a valid readiness result and does not invalidate other rows or transactions. `FAILED_CLOSED` applies only when global audit structure, frozen inputs, population, provenance, versioning, or the no-ID/no-admission boundary is compromised.

## 8. Dataset-independence rules

| Dataset state | independence_count_eligibility | Claim admission implication |
|---|---|---|
| independently resolved | `COUNT_AS_INDEPENDENT` | may count if all gates pass |
| shared/duplicate dataset | `DO_NOT_COUNT_AS_INDEPENDENT` | may admit but not add an independent evidence unit |
| unresolved family/cluster | `UNRESOLVED_DO_NOT_COUNT` | may admit if other gates pass; conservatively no-count |

Record count and independent-evidence count are always reported separately.

## 9. Validation and stop state

Future validators enforce foreign keys, one primary source per claim, atomicity, support/inferential combinations, distinct historical/source text statuses, conservative dataset counts, provenance/authority preservation, and per-claim transaction atomicity.

The support-semantics validator must reject:

- `polarity_or_result_class = INFERENTIAL_NULL` and `support_statement_type != PRIMARY_RESULT`;
- `INFERENTIAL_NULL` and `inferential_status != TEST_LOCATED`;
- `INFERENTIAL_NULL` and `inferential_null_claim_allowed != YES`;
- `DESCRIPTIVE_ONLY` and `inferential_status = TEST_LOCATED`;
- `DESCRIPTIVE_ONLY` and `inferential_null_claim_allowed = YES`;
- `MODEL_OR_PREDICTION` and `inferential_null_claim_allowed = YES`;
- absence of a test treated as evidence for inferential NULL.

```text
CANONICAL_SOURCE_RECORDS_CREATED = 0
CANONICAL_CLAIM_RECORDS_CREATED = 0
EVIDENCE_SUPPORT_RECORDS_CREATED = 0
OBJECT_READINESS_STATUSES_ASSIGNED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
SUPPORT_SEMANTICS_NORMALIZATION = PASS
V2_1_CROSS_DOCUMENT_CONSISTENCY = PASS
PRE_ADMISSION_AUDIT_PERFORMED = NO
ARCHITECTURE_V2_1_STATUS = NORMALIZED_PENDING_GPT_FINAL_FREEZE_REVIEW
NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_V2_1_FINAL_FREEZE_REVIEW_ONLY
```
