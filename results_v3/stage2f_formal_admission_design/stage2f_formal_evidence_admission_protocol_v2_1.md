# Stage 2F formal evidence admission protocol v2.1

## 0. Status and bounded-correction scope

```text
STAGE = STAGE2F_ARCHITECTURE_V2_1_SUPPORT_SEMANTICS_NORMALIZATION_ONLY
ARCHITECTURE_VERSION = v2.1
INPUT_VERIFICATION_OBJECTS = 46
INPUT_VERIFIED = 40
INPUT_HOLD = 6
PRE_ADMISSION_AUDIT_PERFORMED = NO
OBJECT_READINESS_STATUSES_ASSIGNED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

This v2.1 inherits the v2 architecture unchanged and applies only the final cross-document support-semantics normalization for `INFERENTIAL_NULL` and `MODEL_OR_PREDICTION`. It performs no object audit, formal materialization, or academic reinterpretation.

## 1. Common normative contract

The following block is identical in all four v2.1 architecture documents.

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

`DESCRIPTIVE_ONLY` is never an `inferential_status` value. `INFERENTIAL_NULL` is a polarity/result class, not an inferential-status value.

## 2. Formal layers and claim scope

Formal admission spans separate records:

1. `canonical_source_record` — publication/full-text identity and provenance.
2. `canonical_claim_record` — exactly one source-scoped factor–outcome relation.
3. `evidence_support_record` — exact locator and support for one claim.

A formal claim has exactly one primary canonical source. Multiple verification objects may map to one claim candidate only when all conditions hold:

- same canonical source;
- same atomic factor and outcome;
- same polarity/result class and `support_statement_type`;
- compatible critical conditions and methodological boundaries.

Different publications always produce different source-scoped claims, even when their relation semantics are similar. A future `claim_family` or `relation_family` may cluster claims across sources, but v2 defines no such entity and assigns no family ID.

## 3. Eligibility and object states

| Frozen Stage2E verdict | Future audit eligibility | Object state |
|---|---|---|
| VERIFIED | Eligible for audit only | begins at `PRE_ADMISSION`; later READY or specific BLOCKED |
| HOLD | Not admissible | `HOLD_EXCLUDED` |
| NARROWING_REQUIRED / REJECTED | Not admissible | excluded unless later separately authorized adjudication exists |

Coverage status is never an admission gate.

Future object-level states are:

```text
PRE_ADMISSION
READY_FOR_ADMISSION
BLOCKED_LOCATOR
BLOCKED_SOURCE_IDENTITY
BLOCKED_VARIABLE_IDENTITY
BLOCKED_PROVENANCE
BLOCKED_ATOMICITY
BLOCKED_METHOD_BOUNDARY
HOLD_EXCLUDED
ADMITTED
```

`ADMITTED` is defined only for a separately authorized future admission stage and is unreachable here.

## 4. Object blockers versus audit-level failure

A missing locator, unresolved source identity, variable conflict, provenance defect, non-atomic candidate, or method-boundary defect is a normal object-level `BLOCKED_*` result. One blocked object does not make the 40-object audit fail closed.

Future audit-level states:

- `COMPLETED`: all 40 objects receive structurally valid results and none is blocked.
- `COMPLETED_WITH_BLOCKERS`: all 40 objects receive structurally valid results and at least one is `BLOCKED_*`.
- `FAILED_CLOSED`: global audit integrity is invalid; results cannot be relied upon.

`FAILED_CLOSED` is restricted to global faults such as 46/40/6 mismatch, missing/duplicate objects, HOLD entering the population, input hash/version drift, schema-version mismatch, lost provenance, mutation of frozen inputs, or accidental formal-ID/formal-record creation.

## 5. Mandatory object gates

Every future VERIFIED object receives PASS/BLOCK for each gate. Unknown or blank required values block the object; they do not automatically fail the global audit.

| Gate | PASS requirement | Object blocker |
|---|---|---|
| Verdict | Frozen verdict exactly VERIFIED | otherwise population error or HOLD exclusion |
| Source identity | One canonical source resolved and basis recorded | `BLOCKED_SOURCE_IDENTITY` |
| Atomicity | One factor, one outcome, one source-scoped relation | `BLOCKED_ATOMICITY` |
| Locator | Direct source support page plus section/table/figure/span | `BLOCKED_LOCATOR` |
| Variable identity | Source and canonical terms reconciled without meaning change | `BLOCKED_VARIABLE_IDENTITY` |
| Support semantics | Orthogonal statement type, inferential status, polarity, NULL permission | `BLOCKED_VARIABLE_IDENTITY` or `BLOCKED_METHOD_BOUNDARY` |
| Method boundary | Conditions, unit structure, confounding, system scope retained | `BLOCKED_METHOD_BOUNDARY` |
| Causal isolation | Causal language compatible with design | `BLOCKED_METHOD_BOUNDARY` |
| Provenance | Object/working/reverse-map/artifact/authority/recovery lineage complete | `BLOCKED_PROVENANCE` |
| Dataset independence | Family/risk/eligibility explicit or conservatively unresolved | object may pass; unresolved cannot count independent |
| Internal consistency | Target result conflict absent or bounded non-fatally | `BLOCKED_METHOD_BOUNDARY` when unresolved/fatal |
| Conclusion envelope | Allowed conclusion and forbidden extrapolation preserved | `BLOCKED_METHOD_BOUNDARY` |

## 6. Unified support semantics

Canonical `support_statement_type` accepts exactly the five values in the common contract. Historical Stage2E wording remains in an original-value provenance field and may be normalized without changing the frozen ledger.

Required combinations:

| Result class | support_statement_type | inferential_status | inferential_null_claim_allowed |
|---|---|---|---|
| inferential positive/negative/mixed | `PRIMARY_RESULT` | `TEST_LOCATED` | `NO` |
| inferential NULL | `PRIMARY_RESULT` | `TEST_LOCATED` | `YES` |
| descriptive-only pattern | `DESCRIPTIVE_ONLY` | `NO_TEST_LOCATED` or `NOT_APPLICABLE` | `NO` |
| model/prediction | `MODEL_OR_PREDICTION` | `TEST_LOCATED`, `NO_TEST_LOCATED`, or `NOT_APPLICABLE` as applicable | `NO` |
| constraint/boundary | `CONSTRAINT_ONLY` | `NOT_APPLICABLE` | `NO` |
| method-only | `METHOD_ONLY` | `NOT_APPLICABLE` | `NO` |

Absence of a reported difference or absence of a test is not an inferential NULL. Descriptive survival above 99% cannot become a survival NULL.

If the same source separately and directly supports an inferential NULL relation, a future authorized stage must create an independent `SOURCE_SCOPED_ATOMIC_CLAIM` candidate with `support_statement_type = PRIMARY_RESULT`, `polarity_or_result_class = INFERENTIAL_NULL`, `inferential_status = TEST_LOCATED`, and `inferential_null_claim_allowed = YES`. This specification creates no claim. NULL semantics must never be attached to a `MODEL_OR_PREDICTION` claim.

Future protocol validation must reject all of the following combinations:

- `polarity_or_result_class = INFERENTIAL_NULL` and `support_statement_type != PRIMARY_RESULT`;
- `INFERENTIAL_NULL` and `inferential_status != TEST_LOCATED`;
- `INFERENTIAL_NULL` and `inferential_null_claim_allowed != YES`;
- `DESCRIPTIVE_ONLY` and `inferential_status = TEST_LOCATED`;
- `DESCRIPTIVE_ONLY` and `inferential_null_claim_allowed = YES`;
- `MODEL_OR_PREDICTION` and `inferential_null_claim_allowed = YES`;
- absence of a test treated as evidence for inferential NULL.

## 7. Boundary protections

- feed input is not feed intake;
- FCR is not direct intake;
- PAM/click activity is not intake itself;
- alpha diversity is not community composition;
- TAN, NO2-N, and NO3-N remain distinct;
- component evidence is not whole-RAS evidence;
- prediction/association is not causality;
- composite treatment remains composite absent separately authorized factor isolation.

Meaning-changing terminology conflict blocks variable identity. Both source and canonical terms remain stored.

## 8. Source identity stability

At first future source materialization, choose and freeze exactly one:

```text
source_identity_basis = DOI
or
source_identity_basis = BIBLIOGRAPHIC_FINGERPRINT
```

If identity was first based on a bibliographic fingerprint and a matching DOI is later verified, the DOI is added as a verified alias/metadata value and the existing `source_id` remains unchanged. More complete metadata alone never changes source identity.

Only an identity-bearing conflict, reviewed through an authorized correction, may create a replacement source and `supersedes` relation. Until resolved, the affected object is `BLOCKED_SOURCE_IDENTITY`.

## 9. Historical final text versus source evidence text

The two axes are independent:

- `historical_final_text_status`: whether the actual historical Stage2E final wording was recovered.
- `source_evidence_text_status`: whether supporting source text was directly located in the source artifact.

An object may have `historical_final_text_status = NOT_RECOVERED` and `source_evidence_text_status = DIRECTLY_LOCATED`. A later PDF locator must never change `SEMANTICALLY_RECOVERED_ONLY` into historical verbatim recovery.

## 10. Dataset independence

`dataset_family_id`, `shared_dataset_risk`, and `independence_count_eligibility` are separate. If dataset family is unresolved, the claim may still pass other admission gates, but its eligibility is `UNRESOLVED_DO_NOT_COUNT`. Evidence summaries report record count and conservative independent-evidence count separately.

## 11. Admission transaction granularity

The future transaction unit is exactly the common-contract unit: one source-scoped atomic claim candidate, source upsert/reuse, every evidence-support record required for that claim, and all contributing verification provenance.

Within one transaction, partial admission is prohibited. Failure rolls back that claim transaction only. Other READY claim transactions may proceed independently. The protocol does not require all 40 objects or all claim candidates to succeed before one valid transaction can be admitted. Source upsert/reuse must be deterministic and concurrency-safe.

## 12. Special-object invariants retained

- `S2E-B3-06A` / `S2E-B3-06B`: same source, distinct ammonia/nitrite component outcomes; separate descriptive-only claim candidates.
- `S2E-B3-07A` / `S2E-B3-07B`: same source, distinct latency/feeding-time outcomes; neither is intake; confounding retained.
- `S2E-B2-10`: verified object with `NO_BASELINE_ROW`; no synthetic working row.
- Six HOLD objects (`S2E-B1-05`, `HOLD-H1`, `HOLD-H2`, `S2E-B2-02`, `S2E-B2-05`, `S2E-B3-05`): `HOLD_EXCLUDED`; no formal claim.

## 13. Stop-state invariant

```text
SUPPORT_SEMANTICS_NORMALIZATION = PASS
V2_1_CROSS_DOCUMENT_CONSISTENCY = PASS
PRE_ADMISSION_AUDIT_PERFORMED = NO
OBJECT_READINESS_STATUSES_ASSIGNED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
ARCHITECTURE_V2_1_STATUS = NORMALIZED_PENDING_GPT_FINAL_FREEZE_REVIEW
NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_V2_1_FINAL_FREEZE_REVIEW_ONLY
```
