# Stage 2F formal identity and provenance contract v2.1

## 0. Scope

This v2.1 contract inherits the v2 identity and provenance architecture unchanged and applies only the final support-semantics normalization. It assigns no source, claim, evidence, family, or relation identifier and performs no admission/readiness audit.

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

## 2. Future ID templates only

```text
source:   SRC-{FROZEN_SOURCE_IDENTITY_TOKEN}
claim:    CLM-{SOURCE_TOKEN}-{SOURCE_SCOPED_ATOMIC_CLAIM_TOKEN}
evidence: EVR-{SOURCE_TOKEN}-{CLAIM_TOKEN}-{LOCATOR_RESULT_TOKEN}
```

These are non-instantiated templates. The full cryptographic fingerprints are stored for collision detection; visible tokens may be deterministic truncations. Row order, filename, path, and timestamp are excluded from semantic identity.

## 3. Frozen source-identity basis

At first authorized source materialization, the process records exactly one basis:

- `DOI`: a verified DOI is the source-identity basis; or
- `BIBLIOGRAPHIC_FINGERPRINT`: normalized ordered authors, title, year, venue, and compatible artifact/bibliographic evidence form the basis.

The basis and full fingerprint are immutable for that source identity.

### Later compatible DOI discovery

When a source first materialized from a bibliographic fingerprint later gains a DOI that is verified to identify the same source:

```text
doi_alias_status = VERIFIED_ALIAS
source_identity_basis = BIBLIOGRAPHIC_FINGERPRINT  # unchanged
source_id = unchanged
```

The DOI is metadata/alias enrichment, not an identity migration.

### Identity-bearing conflict

A DOI or metadata conflict that suggests a genuinely different source sets `BLOCKED_SOURCE_IDENTITY`. Only an authorized correction may materialize a replacement and `supersedes` relation. Greater metadata completeness alone never replaces an ID.

## 4. Source-scoped claim identity

The atomic claim fingerprint includes the immutable primary source identity plus factor, outcome, polarity/result class, statement type, inferential status, conditions, species/life stage, culture system, duration, unit structure, causal isolation, and critical boundaries.

Different sources always produce different claim identities, even for semantically similar relations. Multiple verification objects may share one claim candidate only when they share:

1. canonical source;
2. atomic factor and outcome;
3. polarity/result class and support statement type;
4. compatible conditions and methodological boundaries.

A future claim/relation family may cluster across sources, but v2 defines no family record or ID.

## 5. Versioning

- PATCH: presentation/non-semantic metadata correction.
- MINOR: additional locator/provenance detail without changing identity.
- MAJOR: schema migration preserving the full semantic fingerprint.
- replacement/new ID: authorized correction of identity-bearing semantics.

Old versions remain append-only and queryable. No correction silently overwrites provenance.

## 6. Duplicate-source and dataset rules

Duplicate-source resolution considers frozen basis, DOI aliases, bibliographic/full-text compatibility, and conflicts. Compatible duplicates become aliases of one active source. Different publications using the same dataset remain separate source identities.

Dataset identity uses `dataset_family_id` and `independence_cluster`; evidence-count eligibility uses the common enum:

- independent, resolved data: `COUNT_AS_INDEPENDENT`;
- confirmed shared/duplicate data: `DO_NOT_COUNT_AS_INDEPENDENT`;
- unresolved dataset family/cluster: `UNRESOLVED_DO_NOT_COUNT`.

Unresolved dataset family does not automatically block claim admission, but it can never be optimistically counted as independent.

## 7. Provenance event model

Each future transaction records:

| Field | Contract |
|---|---|
| `origin_stage` | Stage2C/2D, Stage2E, or authorized future stage |
| `origin_artifact` | filename, version, SHA-256 |
| `origin_row_reference` | verification object and working row/`NO_BASELINE_ROW` |
| `transformation_type` | copy, normalization, mapping, split, merge, correction |
| `transformation_rule_version` | exact protocol/schema version |
| `adjudication_authority` | exact common-contract value |
| `semantic_recovery_status` | preserves `SEMANTICALLY_RECOVERED_ONLY` |
| `historical_final_text_status` | historical final-wording axis |
| `source_evidence_text_status` | direct source-text locator axis |
| `input_hashes` / `output_hash` | immutable integrity |
| `transaction_reference` | future per-claim transaction reference |
| `timestamp` | event time, excluded from identity |

Authority values are never flattened or ranked. `GPT_DELEGATED_BY_USER` remains delegated and retains the delegation basis; it never becomes `USER_DIRECT` through materialization.

## 8. Historical versus source text

`historical_final_text_status` answers only whether the actual historical Stage2E final text was recovered. `source_evidence_text_status` answers only whether relevant text was directly located in the source artifact.

Valid combination for current semantic-only provenance:

```text
semantic_recovery_status = SEMANTICALLY_RECOVERED_ONLY
historical_final_text_status = NOT_RECOVERED
source_evidence_text_status = DIRECTLY_LOCATED
```

Locating a PDF/source passage cannot change historical recovery to `RECOVERED`. A reconstructed semantic summary is never labeled historical verbatim.

## 9. Admission transaction identity

The transaction key is derived from one source-scoped atomic claim candidate plus audit/version inputs. It includes:

- deterministic source upsert/reuse;
- required evidence-support records;
- all contributing verification provenance.

One transaction failure rolls back only its own source/claim/evidence/provenance changes. Other READY claim transactions do not depend on all 40 objects succeeding. Reused source records are referenced deterministically; failed transactions do not delete a pre-existing source.

A specific object blocker is a normal audit result. It does not trigger global `FAILED_CLOSED`; that status is reserved for population/input/schema/provenance integrity failure or accidental ID/record/admission creation.

## 10. Support semantics in identity

`support_statement_type`, `inferential_status`, and `inferential_null_claim_allowed` are separate fingerprint inputs. `DESCRIPTIVE_ONLY` appears only in statement type. `INFERENTIAL_NULL` appears in polarity/result class and requires `PRIMARY_RESULT`, `TEST_LOCATED`, and NULL permission `YES`. `MODEL_OR_PREDICTION` always requires NULL permission `NO` and cannot carry `INFERENTIAL_NULL` semantics.

If the same source separately and directly supports an inferential NULL relation, a future authorized stage must create an independent `SOURCE_SCOPED_ATOMIC_CLAIM` candidate whose identity inputs include `support_statement_type = PRIMARY_RESULT`, `polarity_or_result_class = INFERENTIAL_NULL`, `inferential_status = TEST_LOCATED`, and `inferential_null_claim_allowed = YES`. This contract creates no claim or identifier, and the NULL semantics are never attached to the `MODEL_OR_PREDICTION` claim.

Changing any of these identity-bearing values changes the claim fingerprint and cannot be treated as a presentation-only version edit.

## 11. Cardinality and special provenance

- One source may have many source-scoped claims.
- One working row may map to multiple claims only when an already authorized verification split supports different atomic outcomes.
- Multiple objects may map to one claim only under the same-source rule.
- One object normally contributes to one claim candidate and one or more evidence records; unauthorized bundled relations are blocked for atomicity.
- `S2E-B2-10` retains `NO_BASELINE_ROW`; no fictitious working row.
- `S2E-B3-06A/06B` and `S2E-B3-07A/07B` remain separate outcome claims within their respective shared sources.
- All six HOLD objects remain in exclusion history and receive no formal IDs.

## 12. Negative constraints and stop state

Reject any future transaction that changes frozen object provenance, relabels authority, equates semantic recovery with historical verbatim, merges claims across sources, weakens boundaries, counts unresolved/shared datasets independently, changes source ID merely after DOI enrichment, or uses global audit completion as a requirement for an unrelated claim transaction.

```text
IDENTITY_FORMATS_DESIGNED = YES
IDENTIFIERS_INSTANTIATED = 0
OBJECT_READINESS_STATUSES_ASSIGNED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
SUPPORT_SEMANTICS_NORMALIZATION = PASS
V2_1_CROSS_DOCUMENT_CONSISTENCY = PASS
PRE_ADMISSION_AUDIT_PERFORMED = NO
ARCHITECTURE_V2_1_STATUS = NORMALIZED_PENDING_GPT_FINAL_FREEZE_REVIEW
NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_V2_1_FINAL_FREEZE_REVIEW_ONLY
```
